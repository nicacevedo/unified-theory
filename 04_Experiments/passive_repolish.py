"""Phase E: re-polish passive candidates (from passive_projection / forest_pruning outputs) that
end marginally outside the work budget, using a slightly tightened budget, so every reported
passive value is feasible. Floating point evidence, not proof.

Usage: python passive_repolish.py run LIST.jsonl TASK OUTDIR [SECONDS]
LIST lines: outputs of passive_projection.py (proj_*.json) or forest_pruning.py (prune_*.json).
"""
import json
import sys
import time

import numpy as np
from scipy.optimize import minimize

import change_detection_search as cd
import retention_falsification as rf
from forest_pruning import ForestFree
from passive_driven_recheck import TreePassive, polish_ret
from passive_projection import theta_from_rates


def run(rec, seconds, seed=1):
    K = np.array(rec["K"])
    n = K.shape[1]
    if "forests" in rec:
        fam = ForestFree([[tuple(e) for e in f] for f in rec["forests"]], n)
        th = fam.theta(K)
    else:
        fam = TreePassive(rec["mask"], n, 10.0)
        th = theta_from_rates(fam, K)
    h, task = rec["h"], rec["task"]
    tight = dict(rec)
    if task == "cd":
        tight["B"] = rec["B"] * (1 - 1e-5)
        A = rec.get("A")
        tight["A"] = A * (1 - 1e-4) if A else None
        obj = cd.make_obj(fam, h, tight["B"], "budget", tight["A"])
    else:
        tight["bmin"] = rec["bmin"] * (1 + 1e-5)
        obj = rf.objective_factory(fam, h, rf.G(h), tight["bmin"])

    def finish(t):
        if task == "cd":
            t = cd.polish(fam, t, h, tight["B"], tight["A"])
            s = cd.stats(fam.rates(t), h)
            ok = s["b"] <= rec["B"] and (not rec.get("A") or s["act"] <= rec["A"])
            return t, s["D"], s["b"], ok
        t = polish_ret(fam, t, tight)
        s = rf.stats(fam.rates(t), h)
        return t, s["J4"] / (rf.G(h) * s["b"]), s["b"], s["b"] >= rec["bmin"]

    best = None
    t0 = time.time()
    rng = np.random.default_rng(seed)
    cur, v = th, obj(th)
    while True:
        tt, val, b, ok = finish(cur)
        if ok and (best is None or val > best[1]):
            best = (tt, val, b)
        if time.time() - t0 > seconds:
            break
        r = minimize(obj, cur + rng.normal(0, 0.05, cur.size), method="L-BFGS-B",
                     options={"maxiter": 400})
        if r.fun < v:
            cur, v = r.x, r.fun
    out = {k: rec[k] for k in ("task", "h", "n", "mask", "driven_value") if k in rec}
    out.update({"B": rec.get("B"), "bmin": rec.get("bmin"), "A": rec.get("A"), "source": rec.get("source")})
    if best is None:
        out.update(feasible=False)
    else:
        out.update(feasible=True, passive_value=best[1], passive_b=best[2],
                   K=fam.rates(best[0]).tolist(),
                   **({"forests": rec["forests"]} if "forests" in rec else {}))
    return out


def main():
    if sys.argv[1] != "run":
        raise SystemExit(__doc__)
    lines = open(sys.argv[2]).read().splitlines()
    t = int(sys.argv[3])
    rec = json.loads(lines[t])
    out = run(rec, float(sys.argv[5]) if len(sys.argv) > 5 else 600.0)
    with open(f"{sys.argv[4]}/repol_{t}.json", "w") as fh:
        fh.write(json.dumps(out) + "\n")
    print(t, out.get("task"), out.get("mask"), out.get("n"), out.get("h"), out.get("driven_value"),
          out.get("passive_value"), out["feasible"])


if __name__ == "__main__":
    main()
