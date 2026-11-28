#!/usr/bin/env python3
"""Uniformization of a four-state molecular sensor for two observation times."""
import math
import runpy
from fractions import Fraction as F
from pathlib import Path

sensor = runpy.run_path(str(Path(__file__).with_name("molecular_stationary.py")))


def transition(lag):
    # States: (U=-1,P=0), (-1,1), (+1,0), (+1,1).
    q = [[-1.5, .5, 1., 0.], [1., -2., 0., 1.],
         [1., 0., -2.5, 1.5], [0., 1., 1., -2.]]
    rate = 2.5
    step = [[float(i == j) + q[i][j] / rate for j in range(4)] for i in range(4)]
    power = [[float(i == j) for j in range(4)] for i in range(4)]
    result = [[0.] * 4 for _ in range(4)]
    weight = math.exp(-rate * lag)
    cumulative = 0.
    for k in range(60):
        cumulative += weight
        for i in range(4):
            for j in range(4):
                result[i][j] += weight * power[i][j]
        power = [[sum(power[i][h] * step[h][j] for h in range(4))
                  for j in range(4)] for i in range(4)]
        weight *= rate * lag / (k + 1)
    assert abs(1 - cumulative) < 1e-12
    assert max(abs(sum(row) - 1) for row in result) < 1e-12
    return result


def evaluate(lag):
    p = sensor["stationary"](1, F(1), F(1), F(1, 2), F(1), F(1))
    pi = [float(x) for x in p]
    trans = transition(lag)
    # Joint distribution of previous P, current P, current U.
    joint = [[[0., 0.] for _ in range(2)] for _ in range(2)]
    for i in range(4):
        for j in range(4):
            joint[i % 2][j % 2][j // 2] += pi[i] * trans[i][j]
    old_new = sum((v[1] - v[0]) ** 2 / sum(v) for row in joint for v in row)
    current = sum((sum(joint[a][b][1] - joint[a][b][0] for a in range(2))) ** 2
                  / sum(joint[a][b][c] for a in range(2) for c in range(2))
                  for b in range(2))
    assert abs(current - 1 / 60) < 1e-12 and old_new >= current
    return current, old_new


def main():
    print("lag    current       two snapshots  gain")
    for lag in (0.1, 0.5, 1.0, 2.0, 5.0):
        current, old_new = evaluate(lag)
        print(f"{lag:3.1f}    {current:.9f}   {old_new:.9f}    {old_new-current:.9f}")
    print("Finite uniformization series: probability residual below 1e-12.")


if __name__ == "__main__":
    main()
