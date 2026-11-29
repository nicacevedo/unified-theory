"""Temporal change detection: work-limited capacity for the target Y = X_t X_{t-h}.

Model, units and accounting are the frozen specification of
03_Theory/Thermodynamic tracking bound.md (r = 1, theta = 1): symmetric telegraph
input, finite bipartite device, b = total Schnakenberg entropy production rate.

Capacity: D_h = Var(E[Y | Z_t]) / (1 - rho^2), rho = e^{-h}.

Families
  * graph families (two, complete, ring, ladder, cascade) in passive or driven mode,
    re-using retention_falsification.Family;
  * "pop": populations of passive direct bits with fields, lumped exactly to the
    product of count chains. Population i has (N_i, gamma_i, a_i, beta_i):
    energy -(a_i x + beta_i) s per bit, flip rates gamma_i * logistic(+-2(a_i x+beta_i)).
    Examples: pop1 = one population (N bits); pop2 = two populations (fast + slow).

Modes
  run   CFGFILE TASK NTASKS OUT   one config per task (round robin), JSON lines out
  cfgs  OUT                       write the default config list
  check                           self-tests (symmetry, lumping, brute force joint law)
Optimization: maximize D subject to b <= B and optionally activity <= A (mean total
device jump rate; soft log penalties, then SLSQP hard polish),
or maximize D/b with no budget (mode "ratio"). Floating point evidence, not proof.
"""
import itertools
import json
import math
import sys
import time

import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

import retention_falsification as rf

SIGN = np.array([1.0, -1.0])  # index 0 <-> X = +1


# ---------------------------------------------------------------- statistics
def joint_law(K, h):
    """P(X_{t-h}=y, X_t=x, Z_t=z) as array [y, x, z]; also stationary p[x, z]."""
    n = K.shape[1]
    Q = rf.joint_generator(K)
    p = rf.stationary(Q)
    if p.min() < -1e-10:
        raise FloatingPointError("negative stationary law")
    p = np.clip(p, 0, None)
    p /= p.sum()
    pw = p.reshape(2, n)
    P = expm(Q * h).reshape(2, n, 2, n)
    J = np.einsum("yw,ywxz->yxz", pw, P)
    return J, pw


def work(K, pw):
    b = 0.0
    for x in range(2):
        Kx = K[x]
        m = Kx > 0
        lr = np.zeros_like(Kx)
        lr[m] = np.log(Kx[m] / Kx.T[m])
        b += np.sum(pw[x][:, None] * Kx * lr)
    return float(b)


def stats(K, h):
    J, pw = joint_law(K, h)
    pz = J.sum((0, 1))
    ok = pz > 0
    rho = math.exp(-h)
    EY = np.einsum("y,x,yxz->z", SIGN, SIGN, J)[ok] / pz[ok]
    m0 = np.einsum("x,yxz->z", SIGN, J)[ok] / pz[ok]
    mh = np.einsum("y,yxz->z", SIGN, J)[ok] / pz[ok]
    w = pz[ok]
    act = float(sum(np.sum(pw[x][:, None] * K[x]) for x in range(2)))
    return dict(b=work(K, pw), D=float(np.sum(w * (EY - rho) ** 2) / (1 - rho ** 2)),
                C0=float(np.sum(w * m0 ** 2)), Ch=float(np.sum(w * mh ** 2)), act=act,
                EYmin=float(EY.min()), EYmax=float(EY.max()))


# ---------------------------------------------------------------- bit populations
def logistic(u):
    return 0.5 * (1.0 + math.tanh(u / 2.0))


def pop_rates(Ns, params):
    """params rows (log gamma, a, beta). Lumped chain on prod_i {0..N_i} (k_i = # up bits)."""
    shapes = [N + 1 for N in Ns]
    states = list(itertools.product(*[range(s) for s in shapes]))
    idx = {s: i for i, s in enumerate(states)}
    n = len(states)
    K = np.zeros((2, n, n))
    for xi, x in enumerate((1.0, -1.0)):
        for s in states:
            i = idx[s]
            for p, (N, (lg, a, be)) in enumerate(zip(Ns, params)):
                g = math.exp(lg)
                u = 2.0 * (a * x + be)
                up, dn = g * logistic(u), g * logistic(-u)
                k = s[p]
                if k < N:
                    t = list(s); t[p] += 1
                    K[xi, i, idx[tuple(t)]] = (N - k) * up
                if k > 0:
                    t = list(s); t[p] -= 1
                    K[xi, i, idx[tuple(t)]] = k * dn
    return K


class Pop:
    def __init__(self, Ns, symmetric=False):
        self.Ns, self.sym = list(Ns), symmetric
        self.n = int(np.prod([N + 1 for N in Ns]))
        self.dim = (2 if symmetric else 3) * len(Ns)

    def rates(self, th):
        th = np.asarray(th)
        rows = []
        for i in range(len(self.Ns)):
            if self.sym:
                lg, a = th[2 * i], th[2 * i + 1]
                rows.append((8 * math.tanh(lg / 8), 6 * math.tanh(a / 6), 0.0))
            else:
                lg, a, be = th[3 * i: 3 * i + 3]
                rows.append((8 * math.tanh(lg / 8), 6 * math.tanh(a / 6), 6 * math.tanh(be / 6)))
        return pop_rates(self.Ns, rows)


def family(cfg):
    if cfg["mask"] == "pop":
        return Pop(cfg["Ns"], cfg.get("sym", False))
    return rf.Family(cfg["mask"], cfg["mode"], cfg["n"])


# ---------------------------------------------------------------- optimization
def make_obj(fam, h, B, goal, A=None):
    def obj(th):
        try:
            s = stats(fam.rates(th), h)
        except Exception:
            return 10.0
        b = s["b"]
        if not (np.isfinite(b) and np.isfinite(s["D"])) or b <= 1e-14:
            return 10.0
        pen = 1000.0 * max(0.0, math.log(s["act"] / A)) ** 2 if A else 0.0
        if goal == "ratio":
            return -s["D"] / b + pen
        return -s["D"] + 1000.0 * max(0.0, math.log(b / B)) ** 2 + pen
    return obj


def polish(fam, th, h, B, A=None):
    """SLSQP with the hard constraints b <= B (and activity <= A if given)."""
    def f(t):
        try:
            return -stats(fam.rates(t), h)["D"]
        except Exception:
            return 10.0

    def c(t):
        try:
            return math.log(B) - math.log(max(stats(fam.rates(t), h)["b"], 1e-300))
        except Exception:
            return -10.0
    def ca(t):
        try:
            return math.log(A) - math.log(max(stats(fam.rates(t), h)["act"], 1e-300))
        except Exception:
            return -10.0
    cons = [{"type": "ineq", "fun": c}] + ([{"type": "ineq", "fun": ca}] if A else [])
    r = minimize(f, th, method="SLSQP", constraints=cons, options={"maxiter": 300, "ftol": 1e-12})
    if c(r.x) >= -1e-9 and (not A or ca(r.x) >= -1e-9) and f(r.x) <= f(th):
        return r.x
    return th


def run_config(cfg, seed, restarts=6, budget_s=600.0):
    fam = family(cfg)
    h, B, goal = cfg["h"], cfg.get("B", 1.0), cfg.get("goal", "budget")
    A = cfg.get("A")
    obj = make_obj(fam, h, B, goal, A)
    rng = np.random.default_rng(seed)
    t0, best, bestv = time.time(), None, np.inf
    for k in range(restarts):
        th = rng.normal(0.0, [1.0, 3.0, 6.0][k % 3], fam.dim)
        r = minimize(obj, th, method="L-BFGS-B", options={"maxiter": 1500})
        th, v = r.x, r.fun
        hops = 0
        while time.time() - t0 < budget_s * (k + 1) / restarts and hops < 200:
            hops += 1
            r2 = minimize(obj, th + rng.normal(0, [0.1, 0.4, 1.2][hops % 3], th.size),
                          method="L-BFGS-B", options={"maxiter": 400})
            if r2.fun < v:
                th, v = r2.x, r2.fun
        if v < bestv:
            best, bestv = th, v
    if goal == "budget":
        best = polish(fam, best, h, B, A)
    s = stats(fam.rates(best), h)
    return dict(cfg, **s, ratio=s["D"] / s["b"], theta=[float(t) for t in best],
                K=fam.rates(best).tolist(), seconds=time.time() - t0)


def default_cfgs():
    fams = [dict(mask="two", mode=m, n=2) for m in ("passive", "driven")]
    fams += [dict(mask="complete", mode=m, n=n) for n in (3, 4, 5, 6) for m in ("passive", "driven")]
    fams += [dict(mask="ring", mode=m, n=n) for n in (4, 6, 8) for m in ("passive", "driven")]
    fams += [dict(mask="cascade", mode=m, n=n) for n in (4, 6, 8) for m in ("passive", "driven")]
    fams += [dict(mask="ladder", mode=m, n=n) for n in (6, 8) for m in ("passive", "driven")]
    fams += [dict(mask="pop", mode="passive", Ns=[N], sym=True, n=N + 1) for N in (2, 4, 8, 16, 32)]
    fams += [dict(mask="pop", mode="passive", Ns=[1, 1], sym=False, n=4),
             dict(mask="pop", mode="passive", Ns=[1, 1], sym=True, n=4),
             dict(mask="pop", mode="passive", Ns=[4, 4], sym=True, n=25),
             dict(mask="pop", mode="passive", Ns=[8, 8], sym=True, n=81)]
    out = []
    for f in fams:
        for h in (0.5, 1.0, 2.0, 4.0):
            for B in (0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0):
                out.append(dict(f, h=h, B=B, goal="budget"))
            out.append(dict(f, h=h, goal="ratio"))
    return out


# ---------------------------------------------------------------- self tests
def check():
    rng = np.random.default_rng(1)
    # 1. symmetric direct bit: D = 0 exactly
    K = pop_rates([1], [(0.3, 0.8, 0.0)])
    assert stats(K, 1.0)["D"] < 1e-24, stats(K, 1.0)
    # 2. lumping: two identical bits as a product (4 states) vs count chain (3 states)
    pars = (0.2, 0.7, 0.1)
    Kp, Kl = pop_rates([1, 1], [pars, pars]), pop_rates([2], [pars])
    s1, s2 = stats(Kp, 0.8), stats(Kl, 0.8)
    for k in ("b", "D", "C0", "Ch"):
        assert abs(s1[k] - s2[k]) < 1e-10 * max(1, abs(s1[k])), (k, s1[k], s2[k])
    # 3. joint law vs brute force path sum on a random driven 3-state device
    K = np.exp(rng.normal(0, 1, (2, 3, 3)))
    for x in range(2):
        np.fill_diagonal(K[x], 0)
    h = 0.7
    J, pw = joint_law(K, h)
    Q = rf.joint_generator(K)
    P = expm(Q * h)
    J2 = np.zeros((2, 2, 3))
    for y in range(2):
        for w in range(3):
            for x in range(2):
                for z in range(3):
                    J2[y, x, z] += pw[y, w] * P[y * 3 + w, x * 3 + z]
    assert np.allclose(J, J2, atol=1e-14)
    # 4. Y independent of X_t alone and X_{t-h} alone in the prior
    Pyx = J.sum(2)
    assert np.allclose(Pyx, np.array([[1 + math.exp(-h), 1 - math.exp(-h)],
                                      [1 - math.exp(-h), 1 + math.exp(-h)]]) / 4, atol=1e-12)
    print("checks passed")


def verify_mp(K, h, dps=50):
    """Recompute b and D at `dps` digits (LU stationary solve, mpmath.expm)."""
    import mpmath as mp
    mp.mp.dps = dps
    n = len(K[0])
    N = 2 * n
    Q = mp.zeros(N, N)
    for x in range(2):
        for i in range(n):
            for j in range(n):
                if i != j and K[x][i][j] > 0:
                    Q[x * n + i, x * n + j] = mp.mpf(K[x][i][j])
            Q[x * n + i, (1 - x) * n + i] = mp.mpf(1) / 2
    for i in range(N):
        Q[i, i] = -sum(Q[i, j] for j in range(N) if j != i)
    A = Q.T.copy()
    for j in range(N):
        A[N - 1, j] = 1
    rhs = mp.zeros(N, 1)
    rhs[N - 1] = 1
    p = mp.lu_solve(A, rhs)
    P = mp.expm(Q * h)
    sg = [1, -1]
    pz = [mp.mpf(0)] * n
    ey = [mp.mpf(0)] * n
    for y in range(2):
        for w in range(n):
            for x in range(2):
                for z in range(n):
                    v = p[y * n + w] * P[y * n + w, x * n + z]
                    pz[z] += v
                    ey[z] += sg[y] * sg[x] * v
    rho = mp.e ** (-h)
    D = sum((ey[z] - rho * pz[z]) ** 2 / pz[z] for z in range(n) if pz[z] > 0) / (1 - rho ** 2)
    b = mp.mpf(0)
    for x in range(2):
        for i in range(n):
            for j in range(n):
                if i != j and K[x][i][j] > 0:
                    b += p[x * n + i] * K[x][i][j] * mp.log(mp.mpf(K[x][i][j]) / mp.mpf(K[x][j][i]))
    return dict(b_mp=float(b), D_mp=float(D), ratio_mp=float(D / b), pmin_mp=float(min(p)))


def main():
    mode = sys.argv[1]
    if mode == "check":
        check()
    elif mode == "verify":  # verify IN_JSONL OUT_JSONL
        with open(sys.argv[3], "w") as fh:
            for l in open(sys.argv[2]):
                r = json.loads(l)
                r.update(verify_mp(r["K"], r["h"]))
                r.pop("theta", None)
                fh.write(json.dumps(r) + "\n")
    elif mode == "cfgs":
        with open(sys.argv[2], "w") as fh:
            for c in default_cfgs():
                fh.write(json.dumps(c) + "\n")
        print(len(default_cfgs()))
    elif mode == "run":
        cfgfile, task, ntasks, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        budget = float(sys.argv[6]) if len(sys.argv) > 6 else 600.0
        cfgs = [json.loads(l) for l in open(cfgfile)]
        with open(out, "a") as fh:
            for i in range(task, len(cfgs), ntasks):
                rec = run_config(cfgs[i], seed=1000 + i, budget_s=budget)
                rec["cfg_index"] = i
                fh.write(json.dumps(rec) + "\n")
                fh.flush()


if __name__ == "__main__":
    main()
