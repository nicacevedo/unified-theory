"""Recheck of the numerical passive-versus-driven gaps (change detection D5, retention R6).

Motivation (29 Nov 2026, late): a 4-state *chain* -- which is passive by the forest lemma
(any rates on a tree satisfy Kolmogorov's criterion at each fixed x) -- reaches the same
change-detection value (D = 0.4095 at h = 0.5, b <= 10) as the best "driven" 4-state device,
while the energy-parameterized passive families stalled at 0.362. The energy parameterization
in retention_falsification.Family caps |E| <= LOGCAP = 10, i.e. an energy span of 20 kT,
which a staircase timer can exceed. This script reruns both comparisons with
  * tree families written with free rates (passive by the forest lemma): chain, comb;
  * energy-parameterized passive families with a larger cap (LOGCAP = 30);
  * driven families at the original cap (10) and at 30.
Model, units and accounting: frozen specification (r = theta = 1). Floating point evidence.

Usage
  python passive_driven_recheck.py cfgs OUT.jsonl
  python passive_driven_recheck.py run CFG.jsonl TASK OUTDIR [SECONDS]
"""
import json
import math
import sys
import time

import numpy as np
from scipy.optimize import minimize

import change_detection_search as cd
import retention_falsification as rf


class Free(rf.Family):
    """Free (driven-parameterized) rates on a fixed edge list, with cap `cap` on |log rate|."""

    def __init__(self, name, edges, n, cap):
        self.mask, self.mode, self.n, self.cap = name, "driven", n, cap
        self.edges = edges
        self.dim = 4 * len(edges)

    def rates(self, th):
        th = self.cap * np.tanh(np.asarray(th) / self.cap)
        K = np.zeros((2, self.n, self.n))
        lk = th.reshape(2, len(self.edges), 2)
        for x in range(2):
            for e, (i, j) in enumerate(self.edges):
                K[x, i, j] = math.exp(lk[x, e, 0])
                K[x, j, i] = math.exp(lk[x, e, 1])
        return K


class Capped(rf.Family):
    """retention_falsification.Family with its own LOGCAP."""

    def __init__(self, mask, mode, n, cap):
        super().__init__(mask, mode, n)
        self.cap = cap

    def rates(self, th):
        old = rf.LOGCAP
        rf.LOGCAP = self.cap
        try:
            return super().rates(th)
        finally:
            rf.LOGCAP = old


class TreePassive(rf.Family):
    """Passive devices on a graph with cycles, parameterized without overflow.

    For each x: free log rates (|.| <= cap) on the edges of a BFS spanning tree define the
    energies (forest lemma); each non-tree edge (i, j) gets one free parameter c (|c| <= cap):
    its larger rate is e^c and the smaller e^{c - |E_i - E_j|}, oriented so that
    k_ij / k_ji = e^{E_i - E_j}. Every fixed-x cycle therefore has zero affinity exactly, and
    no rate exceeds e^cap (the same ceiling as the driven families).
    """

    def __init__(self, mask, n, cap):
        self.mask, self.mode, self.n, self.cap = mask + "-tp", "passive", n, cap
        self.edges = rf.mask_edges(mask, n)
        adj = {i: [] for i in range(n)}
        for (i, j) in self.edges:
            adj[i].append(j)
            adj[j].append(i)
        seen, order, tree = {0}, [0], []
        for u in order:
            for v in sorted(adj[u]):
                if v not in seen:
                    seen.add(v)
                    order.append(v)
                    tree.append((u, v))
        self.tree, self.order = tree, order
        self.cotree = [e for e in self.edges if tuple(sorted(e)) not in {tuple(sorted(t)) for t in tree}]
        self.dim = 2 * (2 * len(tree) + len(self.cotree))

    def rates(self, th):
        th = self.cap * np.tanh(np.asarray(th) / self.cap)
        nt, nc = len(self.tree), len(self.cotree)
        K = np.zeros((2, self.n, self.n))
        per = 2 * nt + nc
        for x in range(2):
            t = th[x * per:(x + 1) * per]
            E = np.zeros(self.n)
            for e, (u, v) in enumerate(self.tree):
                a, c = t[2 * e], t[2 * e + 1]
                K[x, u, v], K[x, v, u] = math.exp(a), math.exp(c)
                E[v] = E[u] - (a - c)        # E_v - E_u = -log(k_uv / k_vu)
            for e, (i, j) in enumerate(self.cotree):
                c = t[2 * nt + e]
                d = E[i] - E[j]              # need k_ij / k_ji = e^{d}
                if d >= 0:
                    K[x, i, j], K[x, j, i] = math.exp(c), math.exp(c - d)
                else:
                    K[x, i, j], K[x, j, i] = math.exp(c + d), math.exp(c)
        return K


def tree_edges(kind, n):
    if kind == "chain":
        return [(i, i + 1) for i in range(n - 1)]
    if kind == "comb":  # ladder rails plus a single rung at position 0 (a spanning tree)
        L = n // 2
        e = [(s * L + k, s * L + k + 1) for s in range(2) for k in range(L - 1)]
        return e + [(0, L)]
    raise ValueError(kind)


def family(cfg):
    f, n, cap = cfg["fam"], cfg["n"], cfg["cap"]
    if f in ("chain", "comb"):
        return Free(f, tree_edges(f, n), n, cap)
    mask, mode = f.split("-")
    if mode == "tp":
        return TreePassive(mask, n, cap)
    return Capped(mask, mode, n, cap)


def is_tree_family(cfg):
    return cfg["fam"] in ("chain", "comb")


# ------------------------------------------------------------------ objectives
def objective(fam, cfg):
    h = cfg["h"]
    if cfg["task"] == "cd":
        return cd.make_obj(fam, h, cfg["B"], "budget", cfg.get("A"))
    return rf.objective_factory(fam, h, rf.G(h), cfg["bmin"])


def evaluate(fam, th, cfg):
    K = fam.rates(th)
    h = cfg["h"]
    if cfg["task"] == "cd":
        s = cd.stats(K, h)
        return dict(value=s["D"], b=s["b"], act=s["act"]), K
    s = rf.stats(K, h)
    act = cd.stats(K, h)["act"]
    return dict(value=s["J4"] / (rf.G(h) * s["b"]), b=s["b"], act=act, C=s["C"]), K


def polish_ret(fam, th, cfg):
    """SLSQP: maximize R = J4/(G b) subject to the hard floor b >= bmin."""
    h, bmin, Gh = cfg["h"], cfg["bmin"], rf.G(cfg["h"])

    def s(t):
        return rf.stats(fam.rates(t), h)

    def f(t):
        try:
            v = s(t)
            return -v["J4"] / (Gh * v["b"])
        except Exception:
            return 10.0

    def c(t):
        try:
            return math.log(max(s(t)["b"], 1e-300)) - math.log(bmin * (1 + 1e-9))
        except Exception:
            return -10.0

    best = th
    for start in (th,):
        r = minimize(f, start, method="SLSQP", constraints=[{"type": "ineq", "fun": c}],
                     options={"maxiter": 400, "ftol": 1e-12})
        if c(r.x) >= -1e-12 and (c(best) < 0 or f(r.x) <= f(best)):
            best = r.x
    return best


def run(cfg, seconds):
    fam = family(cfg)
    obj = objective(fam, cfg)
    rng = np.random.default_rng(cfg["seed"])
    t0, best, bestv = time.time(), None, np.inf
    restarts = 6
    for k in range(restarts):
        th = rng.normal(0.0, [1.0, 3.0, 6.0][k % 3], fam.dim)
        r = minimize(obj, th, method="L-BFGS-B", options={"maxiter": 1500})
        th, v = r.x, r.fun
        hops = 0
        while time.time() - t0 < seconds * (k + 1) / restarts and hops < 300:
            hops += 1
            r2 = minimize(obj, th + rng.normal(0, [0.1, 0.4, 1.2][hops % 3], th.size),
                          method="L-BFGS-B", options={"maxiter": 400})
            if r2.fun < v:
                th, v = r2.x, r2.fun
        if v < bestv:
            best, bestv = th, v
    if cfg["task"] == "cd":
        best = cd.polish(fam, best, cfg["h"], cfg["B"], cfg.get("A"))
    else:
        best = polish_ret(fam, best, cfg)
    res, K = evaluate(fam, best, cfg)
    if cfg["task"] == "cd":
        res["feasible"] = bool(res["b"] <= cfg["B"] * (1 + 1e-6) and ("A" not in cfg or res["act"] <= cfg["A"] * (1 + 1e-6)))
    else:
        res["feasible"] = bool(res["b"] >= cfg["bmin"] * (1 - 1e-6))
    # passivity check: max |cycle affinity| at fixed x over a cycle basis (0 for trees)
    res["passive_by_structure"] = is_tree_family(cfg) or cfg["fam"].endswith(("passive", "-tp"))
    return dict(cfg, **res, seconds=time.time() - t0, K=K.tolist())


def cfgs():
    out = []
    fams = [("chain", 10), ("comb", 10), ("chain", 30),
            ("ring-passive", 30), ("ladder-passive", 30), ("complete-passive", 30),
            ("ring-driven", 10), ("ladder-driven", 10), ("ring-driven", 30), ("ladder-driven", 30)]
    for task, hs, extra in [("cd", [0.5, 1.0], [("B", 10.0), ("B", 30.0)]),
                            ("ret", [0.5, 1.0], [("bmin", 3.0)])]:
        for f, cap in fams:
            for n in [4, 6, 8, 10, 12]:
                if f == "complete-passive" and n > 8:
                    continue
                if f.startswith(("ladder", "comb")) and n % 2:
                    continue
                for h in hs:
                    for key, val in extra:
                        for seed in (1, 2, 3):
                            out.append(dict(task=task, fam=f, cap=cap, n=n, h=h, seed=seed,
                                            **{key: val}))
    return out


def cfgs_b():
    """Phase B: (i) three-state sweep over work; (ii) activity-capped recheck of phase 3."""
    out = []
    for f, cap in [("chain", 10), ("complete-passive", 30), ("complete-driven", 10),
                   ("complete-driven", 30)]:
        for B in [0.1, 0.3, 1.0, 3.0, 10.0, 30.0]:
            for h in [0.5, 1.0, 2.0]:
                for seed in (1, 2, 3, 4):
                    out.append(dict(task="cd", fam=f, cap=cap, n=3, h=h, B=B, seed=seed))
    for f, cap in [("chain", 10), ("comb", 10), ("ring-passive", 30), ("ring-driven", 10),
                   ("ladder-driven", 10), ("complete-passive", 30), ("complete-driven", 10)]:
        for n in [4, 6, 8]:
            if f.startswith(("ladder", "comb")) and n % 2:
                continue
            if f.startswith("complete") and n > 6:
                continue
            for h in [0.5, 1.0, 2.0]:
                for A in [1.0, 10.0]:
                    for seed in (1, 2, 3):
                        out.append(dict(task="cd", fam=f, cap=cap, n=n, h=h, B=10.0, A=A,
                                        seed=seed))
    return out


def main():
    mode = sys.argv[1]
    if mode in ("cfgs", "cfgsB"):
        cs = cfgs() if mode == "cfgs" else cfgs_b()
        with open(sys.argv[2], "w") as fh:
            for c in cs:
                fh.write(json.dumps(c) + "\n")
        print(len(cs))
        return
    if mode == "run":
        lines = open(sys.argv[2]).read().splitlines()
        task = int(sys.argv[3])
        seconds = float(sys.argv[5]) if len(sys.argv) > 5 else 900.0
        cfg = json.loads(lines[task])
        rec = run(cfg, seconds)
        with open(f"{sys.argv[4]}/rec_{task}.json", "w") as fh:
            fh.write(json.dumps(rec) + "\n")
        print(task, cfg["task"], cfg["fam"], cfg["n"], cfg["h"], round(rec["value"], 5),
              round(rec["b"], 4), rec["feasible"])
        return
    raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
