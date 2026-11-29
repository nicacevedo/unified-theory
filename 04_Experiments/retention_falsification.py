"""Targeted falsification search for the Jeffreys retention conjecture (question A)

    J_h / 4  <=  G(r h) * b ,

see "03_Theory/Nonlinear retention conjecture.md" (frozen specification).
Units: r = 1, theta = 1. Signal: symmetric telegraph, flip rate 1/2 each way.

Device families (graph mask x mode):
  masks   complete | ring | ladder (2 x L delay line: chain edges along each
          rail plus rungs) | cascade (sensor bit x memory chain, one unit
          jumps at a time) | two (two states)
  modes   passive: rates k_x(i->j) = exp(E_x(i) - B_x(ij)), x-dependent energies
                   E and x-dependent symmetric barriers B (signal-dependent
                   kinetic barriers allowed). Local detailed balance, no extra
                   work channel.
          driven:  every masked rate log k_x(i->j) free (any positive rates are
                   admissible with suitable extra work channels).
Objective: maximize R = J_h/(4 G b) subject to b >= b_min (soft log penalty),
L-BFGS-B from random starts (wide log-rate spread to seed metastable and
rare-state designs) followed by short basin hopping.

Usage
  python3 retention_falsification.py configs            # list config count
  python3 retention_falsification.py run TASK NTASKS OUT # run a slice
  python3 retention_falsification.py verify IN OUT       # mpmath re-check of best
  python3 retention_falsification.py summary IN          # table of maxima

Floating-point optimization is evidence, not proof. Candidates with R close
to or above 1 are recomputed at 50 digits by an independent mpmath path
(stationary law by LU solve, transition matrix by mpmath.expm).
"""
import itertools
import json
import math
import sys
import time

import numpy as np
from scipy.linalg import expm, solve
from scipy.optimize import minimize, minimize_scalar

LOGCAP = 10.0  # each parameter |theta| <= LOGCAP. Driven: |log rate| < 10. Passive: energy
#                differences and barriers are capped separately, so |log rate| can reach ~20
#                (the two bounded families are not nested; see the experiment note).


# ---------------------------------------------------------------- G(rh)
def f_h(g, u):
    if abs(1.0 - g) > 1e-7:
        a = g * (math.exp(-g * u) - math.exp(-u)) / (1.0 - g)
    else:
        a = g * u * math.exp(-u)
    return a + g * math.exp(-g * u) / (g + 1.0)


def G(u):
    if u <= 0:
        return 1.0
    obj = lambda lg: -(f_h(math.exp(lg), u) ** 2) * (math.exp(lg) + 1.0) / math.exp(lg)
    grid = np.linspace(-12, 12, 2401)
    i = int(np.argmin([obj(x) for x in grid]))
    res = minimize_scalar(obj, bounds=(grid[max(i - 1, 0)], grid[min(i + 1, 2400)]),
                          method="bounded", options={"xatol": 1e-12})
    return -res.fun


# ---------------------------------------------------------------- graphs
def mask_edges(mask, n):
    """Undirected device edges (i<j)."""
    if mask == "complete" or mask == "two":
        return [(i, j) for i in range(n) for j in range(i + 1, n)]
    if mask == "ring":
        return sorted({tuple(sorted((i, (i + 1) % n))) for i in range(n)})
    if mask == "ladder":  # n = 2L, state (rail s, position k) -> s*L + k
        L = n // 2
        e = [(s * L + k, s * L + k + 1) for s in range(2) for k in range(L - 1)]
        e += [(k, L + k) for k in range(L)]
        return e
    if mask == "cascade":  # sensor bit a in {0,1} x memory m in {0..M-1}; idx a*M + m
        M = n // 2
        e = [(m, M + m) for m in range(M)]                       # sensor flips
        e += [(a * M + m, a * M + m + 1) for a in range(2) for m in range(M - 1)]  # memory steps
        return e
    raise ValueError(mask)


class Family:
    def __init__(self, mask, mode, n):
        self.mask, self.mode, self.n = mask, mode, n
        self.edges = mask_edges(mask, n)
        ne = len(self.edges)
        self.dim = 2 * n + 2 * ne if mode == "passive" else 4 * ne

    def rates(self, th):
        """Return K[x] (2 x n x n), x index 0 <-> X=+1, 1 <-> X=-1."""
        n, E = self.n, self.edges
        th = LOGCAP * np.tanh(np.asarray(th) / LOGCAP)
        K = np.zeros((2, n, n))
        if self.mode == "passive":
            en = th[: 2 * n].reshape(2, n) / 2.0
            bar = th[2 * n:].reshape(2, len(E))
            for x in range(2):
                for e, (i, j) in enumerate(E):
                    # energy E_x(i) = 2 en[x, i]; detailed balance k_ij/k_ji = e^{E_i - E_j}
                    K[x, i, j] = math.exp((en[x, i] - en[x, j]) - bar[x, e])
                    K[x, j, i] = math.exp((en[x, j] - en[x, i]) - bar[x, e])
        else:
            lk = th.reshape(2, len(E), 2)
            for x in range(2):
                for e, (i, j) in enumerate(E):
                    K[x, i, j] = math.exp(lk[x, e, 0])
                    K[x, j, i] = math.exp(lk[x, e, 1])
        return K


# ---------------------------------------------------------------- statistics
def joint_generator(K):
    n = K.shape[1]
    Q = np.zeros((2 * n, 2 * n))
    for x in range(2):
        Q[x * n:(x + 1) * n, x * n:(x + 1) * n] = K[x]
        Q[x * n + np.arange(n), (1 - x) * n + np.arange(n)] = 0.5
    Q[np.diag_indices(2 * n)] = -Q.sum(axis=1)
    return Q


def stationary(Q):
    N = Q.shape[0]
    A = Q.T.copy()
    A[-1, :] = 1.0
    rhs = np.zeros(N)
    rhs[-1] = 1.0
    p = solve(A, rhs)
    return p


def stats(K, h):
    """Return dict(b, J4, C) for device rates K and delay h (r = 1)."""
    n = K.shape[1]
    Q = joint_generator(K)
    p = stationary(Q)
    if p.min() < -1e-12:
        raise FloatingPointError("negative stationary law")
    p = np.clip(p, 0, None)
    P = expm(Q * h)
    pw = p.reshape(2, n)
    Pr = P.reshape(2, n, 2, n).sum(axis=2)            # (y,w) -> z, summing x
    joint = np.einsum("yw,ywz->yz", pw, Pr)            # P(X_{t-h}=y, Z_t=z)
    a, c = joint[0], joint[1]
    ok = (a > 0) & (c > 0)
    J4 = 0.5 * np.sum((a[ok] - c[ok]) * np.log(a[ok] / c[ok]))
    C = np.sum((a - c) ** 2 / np.maximum(a + c, 1e-300))
    b = 0.0
    for x in range(2):
        Kx = K[x]
        m = Kx > 0
        lr = np.zeros_like(Kx)
        lr[m] = np.log(Kx[m] / Kx.T[m])
        b += np.sum(pw[x][:, None] * Kx * lr)
    return {"b": float(b), "J4": float(J4), "C": float(C)}


def Ffun(v):
    if v <= 0:
        return 0.0
    s = math.sqrt(min(v, 1 - 1e-16))
    return s * math.atanh(s)


# ---------------------------------------------------------------- search
def configs():
    fams = []
    for n in range(3, 9):
        fams += [("complete", "passive", n), ("complete", "driven", n)]
    for n in range(4, 11):
        fams += [("ring", "passive", n), ("ring", "driven", n)]
    for L in range(2, 6):
        fams += [("ladder", "passive", 2 * L), ("ladder", "driven", 2 * L)]
    for M in range(2, 5):
        fams += [("cascade", "passive", 2 * M), ("cascade", "driven", 2 * M)]
    fams += [("two", "passive", 2)]
    hs = [0.25, 0.5, 1.0, 2.0, 4.0]
    bmins = [0.03, 0.3, 1.0, 3.0]
    return [dict(mask=m, mode=o, n=n, h=h, bmin=bm)
            for (m, o, n) in fams for h in hs for bm in bmins]


def objective_factory(fam, h, Gh, bmin):
    def obj(th):
        try:
            s = stats(fam.rates(th), h)
        except Exception:
            return 10.0
        b = s["b"]
        if not np.isfinite(b) or b <= 1e-14 or not np.isfinite(s["J4"]):
            return 10.0
        R = s["J4"] / (Gh * b)
        pen = 1000.0 * max(0.0, math.log(bmin / b)) ** 2
        return -R + pen
    return obj


def run_config(cfg, seed, restarts=6, budget_s=None):
    if budget_s is None:
        budget_s = 240.0 if cfg["n"] <= 5 else 420.0
    rng = np.random.default_rng(seed)
    fam = Family(cfg["mask"], cfg["mode"], cfg["n"])
    h, bmin = cfg["h"], cfg["bmin"]
    Gh = G(h)
    obj = objective_factory(fam, h, Gh, bmin)
    best = None
    t0 = time.time()
    for k in range(restarts):
        spread = [1.0, 3.0, 6.0][k % 3]
        th = rng.normal(0, spread, fam.dim)
        res = minimize(obj, th, method="L-BFGS-B", options={"maxiter": 400})
        th, val = res.x, res.fun
        for _ in range(15):  # short basin hopping
            if time.time() - t0 > budget_s:
                break
            trial = th + rng.normal(0, 0.7, fam.dim)
            r2 = minimize(obj, trial, method="L-BFGS-B", options={"maxiter": 200})
            if r2.fun < val:
                th, val = r2.x, r2.fun
        s = stats(fam.rates(th), h)
        R = s["J4"] / (Gh * s["b"])
        rec = dict(cfg, seed=seed, restart=k, G=Gh, R=R, **s, FC=Ffun(s["C"]),
                   feasible=bool(s["b"] >= 0.9 * bmin), theta=[float(v) for v in th])
        if rec["feasible"] and (best is None or R > best["R"]):
            best = rec
        if time.time() - t0 > budget_s:
            break
    return best


# ---------------------------------------------------------------- mpmath verification
def verify_record(rec, dps=50):
    import mpmath as mp
    mp.mp.dps = dps
    if "K" in rec:
        K = np.array(rec["K"])
    else:
        K = Family(rec["mask"], rec["mode"], rec["n"]).rates(np.array(rec["theta"]))
    n = K.shape[1]
    N = 2 * n
    Kmp = [[[mp.mpf(repr(float(K[x, i, j]))) for j in range(n)] for i in range(n)] for x in range(2)]
    # recompute passive rates exactly from detailed-balance form is unnecessary: the
    # float rates themselves define the device that is checked.
    Q = mp.zeros(N, N)
    for x in range(2):
        for i in range(n):
            Q[x * n + i, (1 - x) * n + i] = mp.mpf(1) / 2
            for j in range(n):
                if i != j:
                    Q[x * n + i, x * n + j] = Kmp[x][i][j]
    for i in range(N):
        Q[i, i] = -mp.fsum(Q[i, j] for j in range(N) if j != i)
    A = Q.T
    A = mp.matrix(A)
    for j in range(N):
        A[N - 1, j] = 1
    rhs = mp.zeros(N, 1)
    rhs[N - 1] = 1
    p = mp.lu_solve(A, rhs)
    P = mp.expm(Q * mp.mpf(repr(rec["h"])))
    a = [mp.fsum(p[w] * P[w, x * n + z] for w in range(n) for x in range(2)) for z in range(n)]
    c = [mp.fsum(p[n + w] * P[n + w, x * n + z] for w in range(n) for x in range(2)) for z in range(n)]
    J4 = mp.fsum((a[z] - c[z]) * mp.log(a[z] / c[z]) for z in range(n)) / 2
    b = mp.mpf(0)
    for x in range(2):
        for i in range(n):
            for j in range(n):
                if i != j and Kmp[x][i][j] > 0:
                    b += p[x * n + i] * Kmp[x][i][j] * mp.log(Kmp[x][i][j] / Kmp[x][j][i])
    # G at high precision
    u = mp.mpf(repr(rec["h"]))

    def fh(g):
        return g * (mp.e ** (-g * u) - mp.e ** (-u)) / (1 - g) + g * mp.e ** (-g * u) / (g + 1)

    obj = lambda lg: fh(mp.e ** lg) ** 2 * (mp.e ** lg + 1) / mp.e ** lg
    lg = mp.findroot(lambda t: mp.diff(obj, t), mp.log(_argmax_gamma(rec["h"])))
    Gh = obj(lg)
    R = J4 / (Gh * b)
    return {"R_mp": float(R), "J4_mp": float(J4), "b_mp": float(b), "G_mp": float(Gh),
            "pmin": float(min(p)), "margin_mp": mp.nstr(Gh * b - J4, 15)}


def _argmax_gamma(u):
    gs = np.exp(np.linspace(-12, 12, 4801))
    vals = [f_h(g, u) ** 2 * (g + 1) / g for g in gs]
    return float(gs[int(np.argmax(vals))])


# ---------------------------------------------------------------- CLI
def main():
    cmd = sys.argv[1]
    if cmd == "configs":
        print(len(configs()))
    elif cmd == "run":
        task, ntasks, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        cs = configs()
        with open(out, "a") as fh:
            for idx in range(task, len(cs), ntasks):
                best = run_config(cs[idx], seed=1000 * idx + 20261129)
                if best is not None:
                    fh.write(json.dumps(best) + "\n")
                    fh.flush()
    elif cmd == "run2":
        cfgfile, task, ntasks, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        restarts, budget = int(sys.argv[6]), float(sys.argv[7])
        cs = json.load(open(cfgfile))
        with open(out, "a") as fh:
            for idx in range(task, len(cs), ntasks):
                best = run_config(cs[idx], seed=7919 * idx + cs[idx].get("seed", 0) + 1,
                                  restarts=restarts, budget_s=budget)
                if best is not None:
                    fh.write(json.dumps(best) + "\n")
                    fh.flush()
    elif cmd == "verify":
        recs = [json.loads(l) for l in open(sys.argv[2])]
        recs.sort(key=lambda r: -r["R"])
        top = int(sys.argv[4]) if len(sys.argv) > 4 else 40
        with open(sys.argv[3], "w") as fh:
            for r in recs[:top]:
                r.update(verify_record(r))
                fh.write(json.dumps(r) + "\n")
                print(f"{r['mask']:8s} {r['mode']:7s} n={r['n']:2d} h={r['h']:<4} bmin={r['bmin']:<4} "
                      f"R={r['R']:.6f} R_mp={r['R_mp']:.12f} b={r['b_mp']:.4g} pmin={r['pmin']:.2e}")
    elif cmd == "summary":
        recs = [json.loads(l) for l in open(sys.argv[2])]
        print(f"{len(recs)} configs")
        keyf = lambda r: (r["mode"], r["h"], r["bmin"])
        tab = {}
        for r in recs:
            k = keyf(r)
            if k not in tab or r["R"] > tab[k]["R"]:
                tab[k] = r
        for k in sorted(tab):
            r = tab[k]
            print(f"{k[0]:7s} h={k[1]:<4} bmin={k[2]:<4}  maxR={r['R']:.4f}  ({r['mask']} n={r['n']}, "
                  f"b={r['b']:.3g}, J4/b={r['J4']/r['b']:.3f}, F(C)/b={r['FC']/r['b']:.3f})")
        print("overall max R:", max(r["R"] for r in recs))


if __name__ == "__main__":
    main()
