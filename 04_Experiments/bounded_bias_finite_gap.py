"""Finite-budget gap: optimized bounded-bias ladder (feasible lower bound, irreducible) versus the note's
all-f outer certificate (§6), and the prepared-mode ladder. Perfect observation, fair telegraph, r=theta=1.
CAUTION: outer_cert samples x on a finite grid; its return value is a numerical estimate,
not a certified upper bound over the continuous admissible interval. Rate search and
floating-point budget solves also do not certify a global ladder optimum.
"""
import numpy as np, math
from scipy.optimize import brentq

def ladder_C(m, q, d, x):
    """Exact stationary score C and current J of the reciprocal ladder 0..m with 0<->m swap at perfect observation."""
    n = m + 1; W = np.zeros((n, n))
    for i in range(1, n): W[i, i - 1] = d; W[i - 1, i] = q * d
    W -= np.diag(W.sum(1))
    Delta = np.zeros(n); Delta[m] = 1; Delta[0] = -1
    g = np.linalg.solve((np.eye(n) - W).T, Delta)          # Delta (I-W)^{-1}
    i = np.arange(n); geo = q ** i; S = (1 - geo) / (1 - q)
    # p_i = q^i p0 + (xJ/d) S_i,  sum p = 1  ->  p0 = (1 - (xJ/d) sum S)/sum geo
    # p = a0 + J a1
    a0 = geo / geo.sum(); a1 = (x / d) * (S - geo * S.sum() / geo.sum())
    # w = x Js g.  J = .5(p0-pm) + .5(w0-wm);  Js = .5(p0-pm) + .5(w0-wm)  => J = Js at perfect observation
    # J = .5[(a0[0]-a0[m]) + J (a1[0]-a1[m])] + .5 x J (g[0]-g[m])
    J = 0.5 * (a0[0] - a0[m]) / (1 - 0.5 * (a1[0] - a1[m]) - 0.5 * x * (g[0] - g[m]))
    p = a0 + J * a1; w = x * J * g
    assert p.min() > 0 and np.all(np.abs(w) <= p * (1 + 1e-9))
    return float(np.sum(w * w / p)), J, p, w

def best_ladder(b, K, A, s, gam, prepared=False):
    q = math.exp(-A); best = (0, None)
    for m in range(1, K if not prepared else K - 1):
        for d in (gam / (1 + q) * f for f in (0.25, 0.5, 0.9)):
            if not prepared:
                # actual power x(s + A m J(x)) = b; J(x) <= 1/2
                Pw = lambda x: x * (s + A * m * ladder_C(m, q, d, x)[1]) - b
                xhi = min(b / s, gam - d * (1 + q))
                if xhi <= 0: continue
                x = xhi if Pw(xhi) <= 0 else brentq(Pw, b / (s + A * m), xhi, xtol=1e-14 * b)
                C = ladder_C(m, q, d, x)[0]
                if C > best[0]: best = (C, (m, d, x))
            else:
                # common x for all components; active ladder weight lam; frozen state; sum states m+2 <= K
                for frac in np.linspace(0.05, 0.95, 19):
                    x = frac * b / s
                    if x > gam - d * (1 + q): continue
                    Cact, J, _, _ = ladder_C(m, q, d, x)
                    lam = min(1.0, (b - s * x) / (x * A * m * J))
                    if lam * Cact > best[0]: best = (lam * Cact, (m, d, x, lam))
    return best

def outer_cert(b, K, A, s, gam, perfect=True):
    """Sampled estimate of the supremum; NOT a certified continuous-domain upper bound."""
    eA = math.exp(A); best = 0.0
    for x in np.geomspace(b / s * 1e-6, b / s, 400):
        H = (b - s * x) / x
        cs = [x / (1 + x), x * (gam + x) / ((gam + x) * (x + 2) + 1)]
        if perfect: cs.append(0.5 * x * (1 - 1 / K))
        if math.log(1 / x) >= 10: cs.append((5 * x + 2 * (b - s * x)) / math.log(1 / x))
        crude = 2 * (eA - 1) / math.expm1(min(2 * K * A, 700))
        envs = [(0.0, x / (1 + x))]
        for lh in np.linspace(0.5, 300, 300):
            h = math.exp(-lh)
            e = x / ((1 + x) * h)
            if e >= 1: continue
            t0 = x / (1 + x) * (2 * (H + math.log(2)) / lh + math.exp(-min(700, (1 + x) * lh / (2 * x))))
            envs.append((e, t0))
        dbest = crude
        for e, t0 in envs:
            R = eA * (1 + e) / (1 - e); T = (1 + eA) * t0 / (1 - e)
            lr = K * math.log(R)
            first = (R - 1) * math.exp(-lr) / (1 - math.exp(-lr)) if lr < 700 else 0.0
            dbest = max(dbest, first - T / (R - 1))
        pre = (x / (1 + x / 2)) ** 2
        r3 = min(pre * (a + min(1.0, (H + 1) / math.log(a)) ** 2 / dbest) for a in np.geomspace(1.01, max(2.0, 4 / dbest), 200))
        cs.append(r3)
        best = max(best, min(cs))
    return best

if __name__ == '__main__':
    gam = 1.0
    for s, A in ((1.0, 1.0), (20.0, 1.0), (1.0, 3.0)):
        print(f'\n=== s=E_s/theta={s}, A={A}, total exit ceiling gamma={gam} ===')
        print(f'{"b":>7} {"K":>4} {"ladder C":>11} {"m*":>4} {"prep C":>11} {"grid upper":>11} {"est. ratio":>11}  {"b/L":>9}')
        for b in (1e-4, 1e-8, 1e-12):
            L = math.log(1 / b)
            for K in (2, 3, 5, 9, 17, 33):
                C, par = best_ladder(b, K, A, s, gam)
                Cp = best_ladder(b, K, A, s, gam, prepared=True)[0] if K >= 3 else float('nan')
                U = outer_cert(b, K, A, s, gam)
                print(f'{b:7.0e} {K:4d} {C:11.3e} {par[0]:4d} {Cp:11.3e} {U:11.3e} {U / C:11.3g}  {b / L:9.2e}')
