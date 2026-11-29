"""Phase C of the passive-versus-driven recheck: start passive optimization at the passive
projection of each top driven device.

Projection (for each fixed x): fit energies E by least squares to the driven log rate-ratios,
log k_ij - log k_ji ~ E_i - E_j, keep each edge's geometric-mean rate, and set
log k_ij = s_e + (E_i - E_j)/2. The result is exactly passive (forest lemma / Kolmogorov).
It is then mapped into the overflow-safe TreePassive family on the same graph and optimized
locally (basin hopping from the projection). Floating point evidence, not proof.

Usage
  python passive_projection.py list OUT.jsonl RECORDFILE...    # collect top driven records
  python passive_projection.py run LIST.jsonl TASK OUTDIR [SECONDS]
"""
import json
import math
import sys
import time

import numpy as np
from scipy.optimize import minimize

import change_detection_search as cd
import retention_falsification as rf
from passive_driven_recheck import TreePassive, polish_ret


def project(K, edges):
    n = K.shape[1]
    KP = np.zeros_like(K)
    for x in range(2):
        A, l = [], []
        for (i, j) in edges:
            row = np.zeros(n)
            row[i], row[j] = 1.0, -1.0
            A.append(row)
            l.append(math.log(K[x, i, j] / K[x, j, i]))
        E = np.linalg.lstsq(np.array(A), np.array(l), rcond=None)[0]
        for (i, j) in edges:
            s = 0.5 * (math.log(K[x, i, j]) + math.log(K[x, j, i]))
            d = E[i] - E[j]
            KP[x, i, j], KP[x, j, i] = math.exp(s + d / 2), math.exp(s - d / 2)
    return KP


def theta_from_rates(fam, K):
    """Invert TreePassive.rates (up to the cap) for a passive K on fam's graph."""
    cap = fam.cap
    inv = lambda v: cap * math.atanh(max(-0.999999, min(0.999999, v / cap)))
    nt, nc = len(fam.tree), len(fam.cotree)
    per = 2 * nt + nc
    th = np.zeros(2 * per)
    for x in range(2):
        for e, (u, v) in enumerate(fam.tree):
            th[x * per + 2 * e] = inv(math.log(K[x, u, v]))
            th[x * per + 2 * e + 1] = inv(math.log(K[x, v, u]))
        for e, (i, j) in enumerate(fam.cotree):
            th[x * per + 2 * nt + e] = inv(max(math.log(K[x, i, j]), math.log(K[x, j, i])))
    return th


def collect(out, files):
    """Top driven record per (task, h, budget, n, mask) from recheck outputs or phase-2 data."""
    best = {}
    for f in files:
        for line in open(f):
            r = json.loads(line)
            fam = r.get("fam") or f'{r.get("mask")}-{r.get("mode")}'
            if "driven" not in fam or "K" not in r or not r.get("feasible", True):
                continue
            task = r.get("task", "cd")
            mask = fam.split("-")[0]
            if mask not in ("ring", "ladder", "complete", "cascade"):
                continue
            val = r.get("value", r.get("D"))
            bud = r.get("B", r.get("bmin"))
            if task == "cd" and r.get("goal", "budget") != "budget":
                continue
            key = (task, r["h"], bud, r["n"], mask)
            if key not in best or val > best[key]["value"]:
                best[key] = dict(task=task, h=r["h"], n=r["n"], mask=mask, value=val,
                                 **({"B": bud} if task == "cd" else {"bmin": bud}), K=r["K"])
    with open(out, "w") as fh:
        for k in sorted(best, key=str):
            if best[k]["n"] >= 6:
                fh.write(json.dumps(best[k]) + "\n")
    print(sum(1 for k in best if best[k]["n"] >= 6))


def run(rec, seconds, seed=0):
    K = np.array(rec["K"])
    fam = TreePassive(rec["mask"], rec["n"], 10.0)
    KP = project(K, fam.edges)
    th0 = theta_from_rates(fam, KP)
    h = rec["h"]
    if rec["task"] == "cd":
        obj = cd.make_obj(fam, h, rec["B"], "budget", rec.get("A"))
    else:
        obj = rf.objective_factory(fam, h, rf.G(h), rec["bmin"])
    def value(th):
        Kx = fam.rates(th)
        if rec["task"] == "cd":
            s = cd.stats(Kx, h)
            return s["D"], s["b"]
        s = rf.stats(Kx, h)
        return s["J4"] / (rf.G(h) * s["b"]), s["b"]
    v_proj, b_proj = value(th0)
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
    if rec["task"] == "cd":
        th = cd.polish(fam, th, h, rec["B"], rec.get("A"))
    else:
        th = polish_ret(fam, th, rec)
    val, b = value(th)
    feas = b <= rec["B"] * (1 + 1e-6) if rec["task"] == "cd" else b >= rec["bmin"] * (1 - 1e-6)
    if rec["task"] == "cd" and rec.get("A"):
        feas = feas and cd.stats(fam.rates(th), h)["act"] <= rec["A"] * (1 + 1e-6)
    return dict({k: v for k, v in rec.items() if k != "K"}, driven_value=rec["value"],
                proj_value=v_proj, proj_b=b_proj, passive_value=val, passive_b=b,
                feasible=bool(feas), hops=hops, K=fam.rates(th).tolist())


def main():
    if sys.argv[1] == "list":
        collect(sys.argv[2], sys.argv[3:])
        return
    if sys.argv[1] == "run":
        lines = open(sys.argv[2]).read().splitlines()
        t = int(sys.argv[3])
        rec = json.loads(lines[t])
        out = run(rec, float(sys.argv[5]) if len(sys.argv) > 5 else 900.0)
        with open(f"{sys.argv[4]}/proj_{t}.json", "w") as fh:
            fh.write(json.dumps(out) + "\n")
        print(t, rec["task"], rec["mask"], rec["n"], rec["h"], round(rec["value"], 4),
              "proj", round(out["proj_value"], 4), "passive", round(out["passive_value"], 4),
              out["feasible"])
        return
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
