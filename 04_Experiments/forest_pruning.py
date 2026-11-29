"""Phase D of the passive-versus-driven recheck: is each driven optimum effectively passive?

For each top driven device, keep, for each fixed input x, a maximum-traffic spanning forest of
its support (edge weight p(x,i)k_x(i->j) + p(x,j)k_x(j->i)) and delete every other edge.
By the forest lemma the pruned device is passive, whatever its rates. Report its capacity
before and after a local re-optimization of the forest rates (|log rate| <= 10, as for the
driven families). Floating point evidence, not proof.

Usage
  python forest_pruning.py run LIST.jsonl TASK OUTDIR [SECONDS]   (LIST from passive_projection.py)
"""
import json
import math
import sys
import time

import numpy as np
from scipy.optimize import minimize

import change_detection_search as cd
import retention_falsification as rf
from passive_driven_recheck import polish_ret


class ForestFree:
    """Free rates on a separate forest for each input value x."""

    def __init__(self, forests, n, cap=10.0):
        self.forests, self.n, self.cap = forests, n, cap
        self.mask, self.mode = "forest", "passive"
        self.dim = 2 * (len(forests[0]) + len(forests[1]))

    def rates(self, th):
        th = self.cap * np.tanh(np.asarray(th) / self.cap)
        K = np.zeros((2, self.n, self.n))
        k = 0
        for x in range(2):
            for (i, j) in self.forests[x]:
                K[x, i, j], K[x, j, i] = math.exp(th[k]), math.exp(th[k + 1])
                k += 2
        return K

    def theta(self, K):
        inv = lambda v: self.cap * math.atanh(max(-0.999999, min(0.999999, v / self.cap)))
        th = []
        for x in range(2):
            for (i, j) in self.forests[x]:
                th += [inv(math.log(K[x, i, j])), inv(math.log(K[x, j, i]))]
        return np.array(th)


def max_traffic_forest(K, p, x):
    n = K.shape[1]
    edges = [(p[x, i] * K[x, i, j] + p[x, j] * K[x, j, i], i, j)
             for i in range(n) for j in range(i + 1, n) if K[x, i, j] > 0]
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    forest = []
    for w, i, j in sorted(edges, reverse=True):
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj
            forest.append((i, j))
    return forest


def evaluate(K, rec):
    h = rec["h"]
    if rec["task"] == "cd":
        s = cd.stats(K, h)
        return s["D"], s["b"]
    s = rf.stats(K, h)
    return s["J4"] / (rf.G(h) * s["b"]), s["b"]


def run(rec, seconds, seed=0):
    K = np.array(rec["K"])
    n = K.shape[1]
    p = rf.stationary(rf.joint_generator(K)).reshape(2, n)
    forests = [max_traffic_forest(K, p, x) for x in range(2)]
    fam = ForestFree(forests, n)
    th0 = fam.theta(K)
    v_pruned, b_pruned = evaluate(fam.rates(th0), rec)
    h = rec["h"]
    obj = (cd.make_obj(fam, h, rec["B"], "budget", rec.get("A")) if rec["task"] == "cd"
           else rf.objective_factory(fam, h, rf.G(h), rec["bmin"]))
    rng = np.random.default_rng(seed)
    t0 = time.time()
    r = minimize(obj, th0, method="L-BFGS-B", options={"maxiter": 2000})
    th, v = r.x, r.fun
    hops = 0
    while time.time() - t0 < seconds:
        hops += 1
        r2 = minimize(obj, th + rng.normal(0, [0.05, 0.2, 0.8][hops % 3], th.size),
                      method="L-BFGS-B", options={"maxiter": 400})
        if r2.fun < v:
            th, v = r2.x, r2.fun
    th = cd.polish(fam, th, h, rec["B"], rec.get("A")) if rec["task"] == "cd" else polish_ret(fam, th, rec)
    val, b = evaluate(fam.rates(th), rec)
    feas = b <= rec["B"] * (1 + 1e-6) if rec["task"] == "cd" else b >= rec["bmin"] * (1 - 1e-6)
    if rec["task"] == "cd" and rec.get("A"):
        feas = feas and cd.stats(fam.rates(th), h)["act"] <= rec["A"] * (1 + 1e-6)
    # share of the driven device's traffic carried by the dropped (cycle-closing) edges
    tot = drop = 0.0
    for x in range(2):
        fs = {tuple(sorted(e)) for e in forests[x]}
        for i in range(n):
            for j in range(i + 1, n):
                if K[x, i, j] > 0:
                    w = p[x, i] * K[x, i, j] + p[x, j] * K[x, j, i]
                    tot += w
                    drop += 0.0 if (i, j) in fs else w
    return dict({k: v for k, v in rec.items() if k != "K"}, driven_value=rec["value"],
                pruned_value=v_pruned, pruned_b=b_pruned, dropped_traffic_share=drop / tot,
                passive_value=val, passive_b=b, feasible=bool(feas), hops=hops,
                forests=forests, K=fam.rates(th).tolist())


def main():
    if sys.argv[1] == "run":
        lines = open(sys.argv[2]).read().splitlines()
        t = int(sys.argv[3])
        rec = json.loads(lines[t])
        out = run(rec, float(sys.argv[5]) if len(sys.argv) > 5 else 600.0)
        with open(f"{sys.argv[4]}/prune_{t}.json", "w") as fh:
            fh.write(json.dumps(out) + "\n")
        print(t, rec["task"], rec["mask"], rec["n"], rec["h"], round(rec["value"], 4),
              "pruned", round(out["pruned_value"], 4), "passive", round(out["passive_value"], 4),
              out["feasible"])
        return
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
