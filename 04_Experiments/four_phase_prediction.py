#!/usr/bin/env python3
"""Exact stationary four-phase memory check; floating-point future functions."""
import math
import runpy
from fractions import Fraction as F
from pathlib import Path

solve = runpy.run_path(str(Path(__file__).with_name("molecular_stationary.py")))["solve"]


def check(eta):
    # k=gamma=1. X=+1 in phases 0,1 and -1 in phases 2,3.
    states = [(phase, m) for phase in range(4) for m in (-1, 1)]
    index = {v: i for i, v in enumerate(states)}
    qmat = [[F(0) for _ in states] for _ in states]
    for i, (phase, m) in enumerate(states):
        x = 1 if phase < 2 else -1
        for dest, rate in (((phase+1) % 4, F(1)), ((phase, -m), (1-eta*m*x)/2)):
            state = (dest, m) if isinstance(dest, int) else dest
            qmat[i][index[state]] += rate
            qmat[i][i] -= rate
    a = [[qmat[j][i] for j in range(8)] for i in range(8)]
    a[-1] = [F(1)]*8
    pi = solve(a, [F(0)]*7+[F(1)])
    assert min(pi) > 0 and sum(pi) == 1
    assert all(sum(pi[i]*qmat[i][j] for i in range(8)) == 0 for j in range(8))
    corr = sum(pi[i]*m*(1 if phase < 2 else -1) for i, (phase, m) in enumerate(states))
    assert corr == eta*F(2, 5)
    # Future sign expectation at u=pi/2: e^(-u) times [1,-1,-1,1].
    future = [1, -1, -1, 1]
    cov = sum(float(pi[i])*m*future[phase] for i, (phase, m) in enumerate(states))*math.exp(-math.pi/2)
    expected = -float(eta)*math.exp(-math.pi/2)/5
    assert abs(cov-expected) < 1e-12
    work = .6*float(eta)*math.atanh(float(eta))
    print(f"eta={float(eta):.2f}, q={float(corr/eta):.3f}, future covariance={cov:.9f}, "
          f"memory capacity={cov*cov:.9f}, modeled work/theta={work:.9f}")


if __name__ == "__main__":
    check(F(1, 2))
    check(F(19, 20))
    print("Eight-state stationary probabilities and current covariance checked exactly.")
