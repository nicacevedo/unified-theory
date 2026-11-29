"""Passive baseline for question C: two populations of independent direct bits.

Population a has N_a bits with rate g_a and coupling eta_a (bit flips to s at
rate g(1 + eta*s*x)/2). By exchangeability within each population, the count
pair (k_1, k_2) is a sufficient statistic; the lumped chain is a passive
finite-state device. Maximizes R = J_h/(4 G b) at b >= b_min (Nelder-Mead,
several starts). Floating-point evidence only.
Usage: python3 retention_hetero_array.py h bmin N1 N2
"""
import json
import math
import sys
import warnings

import numpy as np
from scipy.optimize import minimize

import retention_falsification as rf

warnings.filterwarnings("ignore")


def rates(N1, N2, g, eta):
    n = (N1 + 1) * (N2 + 1)
    idx = lambda a, b: a * (N2 + 1) + b
    K = np.zeros((2, n, n))
    for x, xs in ((0, 1), (1, -1)):
        for a in range(N1 + 1):
            for c in range(N2 + 1):
                i = idx(a, c)
                for pop, k, N in ((0, a, N1), (1, c, N2)):
                    up = (N - k) * g[pop] * (1 + eta[pop] * xs) / 2
                    dn = k * g[pop] * (1 - eta[pop] * xs) / 2
                    if k < N:
                        K[x, i, idx(a + 1, c) if pop == 0 else idx(a, c + 1)] += up
                    if k > 0:
                        K[x, i, idx(a - 1, c) if pop == 0 else idx(a, c - 1)] += dn
    return K


def main():
    h, bmin, N1, N2 = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    Gh = rf.G(h)

    def unpack(v):
        v = np.clip(v, -12, 12)
        return [math.exp(v[0]), math.exp(v[1])], [0.999 * math.tanh(math.exp(min(v[2], 4))),
                                                    0.999 * math.tanh(math.exp(min(v[3], 4)))]

    def obj(v):
        g, eta = unpack(v)
        try:
            s = rf.stats(rates(N1, N2, g, eta), h)
        except Exception:
            return 10.0
        b = s["b"]
        if not (b > 1e-12 and np.isfinite(s["J4"])):
            return 10.0
        return -s["J4"] / (Gh * b) + 1e3 * max(0.0, math.log(bmin / b)) ** 2

    best = None
    rng = np.random.default_rng(N1 * 1000 + N2)
    for k in range(8):
        x0 = rng.normal([-1, 1, -1, -1], 1.5)
        r = minimize(obj, x0, method="Nelder-Mead", options={"maxiter": 1500, "xatol": 1e-6, "fatol": 1e-9})
        if best is None or r.fun < best.fun:
            best = r
    g, eta = unpack(best.x)
    s = rf.stats(rates(N1, N2, g, eta), h)
    print(json.dumps(dict(h=h, bmin=bmin, N1=N1, N2=N2, gamma=g, eta=eta, R=s["J4"] / (Gh * s["b"]), **s)))


if __name__ == "__main__":
    main()
