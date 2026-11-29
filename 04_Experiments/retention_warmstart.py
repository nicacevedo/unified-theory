"""Phase 2 of the retention falsification search: warm-started driven optimization.

Driven devices (arbitrary positive rates) contain passive devices. For each
(h, b_min) the best passive optimum found by retention_falsification.py is
converted to a driven device with identical rates, and the driven ratio
R = J_h/(4 G b) is then optimized from that start, at the same b_min.

  * If the driven optimum stays at the passive value (up to optimizer noise),
    that is local numerical evidence for question C (passive optimality) at
    finite coupling near that point.
  * A clear increase would be local evidence that driving helps at finite
    coupling (C fails), while still leaving A untouched unless R > 1.

Usage
  python3 retention_warmstart.py run IN_ALL_JSONL TASK OUT   # TASK indexes (h,bmin,rank)
  python3 retention_warmstart.py count IN_ALL_JSONL
Floating-point optimization; evidence only.
"""
import json
import math
import sys
import time

import numpy as np
from scipy.optimize import minimize

import retention_falsification as rf

CAP = 25.0  # wider log-rate cap so that every passive optimum is representable


def driven_rates(th, edges, n):
    th = CAP * np.tanh(np.asarray(th) / CAP)
    lk = th.reshape(2, len(edges), 2)
    K = np.zeros((2, n, n))
    for x in range(2):
        for e, (i, j) in enumerate(edges):
            K[x, i, j] = math.exp(lk[x, e, 0])
            K[x, j, i] = math.exp(lk[x, e, 1])
    return K


def theta_from_K(K, edges):
    out = np.zeros((2, len(edges), 2))
    for x in range(2):
        for e, (i, j) in enumerate(edges):
            out[x, e, 0] = math.log(K[x, i, j])
            out[x, e, 1] = math.log(K[x, j, i])
    v = out.ravel() / CAP
    assert np.all(np.abs(v) < 1), "rate outside cap"
    return CAP * np.arctanh(v)


def tasks(path, top=3):
    recs = [json.loads(l) for l in open(path)]
    groups = {}
    for r in recs:
        if r["mode"] == "passive":
            groups.setdefault((r["h"], r["bmin"]), []).append(r)
    out = []
    for k in sorted(groups):
        out += sorted(groups[k], key=lambda r: -r["R"])[:top]
    return out


def run(rec, seed, budget_s=900.0):
    fam = rf.Family(rec["mask"], "passive", rec["n"])
    K0 = fam.rates(np.array(rec["theta"]))
    edges, n, h, bmin = fam.edges, fam.n, rec["h"], rec["bmin"]
    Gh = rf.G(h)
    th0 = theta_from_K(K0, edges)

    def obj(th):
        try:
            s = rf.stats(driven_rates(th, edges, n), h)
        except Exception:
            return 10.0
        b = s["b"]
        if not np.isfinite(b) or b <= 1e-14 or not np.isfinite(s["J4"]):
            return 10.0
        return -s["J4"] / (Gh * b) + 1000.0 * max(0.0, math.log(bmin / b)) ** 2

    rng = np.random.default_rng(seed)
    t0 = time.time()
    start_val = obj(th0)
    res = minimize(obj, th0, method="L-BFGS-B", options={"maxiter": 1000})
    th, val = res.x, res.fun
    hops = 0
    while time.time() - t0 < budget_s:
        hops += 1
        trial = th + rng.normal(0, [0.05, 0.2, 0.6][hops % 3], th.size)
        r2 = minimize(obj, trial, method="L-BFGS-B", options={"maxiter": 300})
        if r2.fun < val:
            th, val = r2.x, r2.fun
    K = driven_rates(th, edges, n)
    s = rf.stats(K, h)
    # departure from detailed balance: max |cycle affinity| over triangles, per x
    aff = 0.0
    for x in range(2):
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if len({i, j, k}) == 3 and K[x, i, j] > 0 and K[x, j, k] > 0 and K[x, k, i] > 0:
                        a = math.log(K[x, i, j] * K[x, j, k] * K[x, k, i] / (K[x, j, i] * K[x, k, j] * K[x, i, k]))
                        aff = max(aff, abs(a))
    return dict(mask=rec["mask"], n=n, h=h, bmin=bmin, G=Gh, R_passive=rec["R"],
                R_start=-start_val, R=s["J4"] / (Gh * s["b"]), **s, hops=hops,
                max_cycle_affinity=aff, logK=[float(v) for v in np.log(K[K > 0])],
                K=K.tolist())


def main():
    if sys.argv[1] == "count":
        print(len(tasks(sys.argv[2])))
        return
    _, _, path, task, out = sys.argv
    ts = tasks(path)
    rec = ts[int(task)]
    r = run(rec, seed=int(task) + 777)
    with open(out, "w") as fh:
        fh.write(json.dumps(r) + "\n")


if __name__ == "__main__":
    main()
