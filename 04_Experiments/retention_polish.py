"""Re-optimize stored candidates under a HARD work floor b >= b_min (SLSQP).

Addresses the soft-penalty issue found in the Codex audit of 29 November 2026:
phase 1-2 optima sit at b slightly below b_min. Usage:
  python3 retention_polish.py IN_JSONL [IN_JSONL ...] --h H --bmin B --top K OUT
Floating-point evidence only.
"""
import argparse
import json
import math

import numpy as np
from scipy.optimize import minimize

import retention_falsification as rf


def polish(rec, h, bmin):
    fam = rf.Family(rec["mask"], rec["mode"], rec["n"])
    Gh = rf.G(h)
    th0 = np.array(rec["theta"])

    def st(th):
        return rf.stats(fam.rates(th), h)

    def f(th):
        s = st(th)
        return -s["J4"] / (Gh * s["b"])

    cons = [{"type": "ineq", "fun": lambda th: math.log(st(th)["b"] / bmin)}]
    res = minimize(f, th0, method="SLSQP", constraints=cons, options={"maxiter": 500, "ftol": 1e-12})
    s = st(res.x)
    return dict(mask=rec["mask"], mode=rec["mode"], n=rec["n"], h=h, bmin=bmin,
                R_before=rec["R"], b_before=rec["b"], R=s["J4"] / (Gh * s["b"]), b=s["b"],
                J4=s["J4"], C=s["C"], theta=[float(v) for v in res.x])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--h", type=float)
    ap.add_argument("--bmin", type=float)
    ap.add_argument("--top", type=int, default=3)
    a = ap.parse_intermixed_args()
    *ins, out = a.inputs
    recs = [json.loads(l) for p in ins for l in open(p)]
    recs = [r for r in recs if r["h"] == a.h and r["bmin"] == a.bmin and "theta" in r]
    with open(out, "w") as fh:
        for mode in ("passive", "driven"):
            for r in sorted([r for r in recs if r["mode"] == mode], key=lambda r: -r["R"])[: a.top]:
                p = polish(r, a.h, a.bmin)
                fh.write(json.dumps(p) + "\n")
                print(f"{mode:7s} {r['mask']:8s} n={r['n']:2d} R {p['R_before']:.5f} (b={p['b_before']:.5f}) -> "
                      f"{p['R']:.5f} (b={p['b']:.6f})", flush=True)


if __name__ == "__main__":
    main()
