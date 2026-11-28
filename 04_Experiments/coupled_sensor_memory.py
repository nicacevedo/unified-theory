#!/usr/bin/env python3
"""Stationary joint Markov model with a one-way driven memory; stdlib only."""
import math
import runpy
from fractions import Fraction as F
from pathlib import Path

solver = runpy.run_path(str(Path(__file__).with_name("molecular_stationary.py")))["solve"]


def analyze(relaxation):
    # State (input sign, sensor bit, memory bit), all indices 0 or 1.
    states = [(u, p, m) for u in range(2) for p in range(2) for m in range(2)]
    index = {state: i for i, state in enumerate(states)}
    q = [[F(0) for _ in states] for _ in states]
    for i, (u, p, m) in enumerate(states):
        sensor_rate = F(1) if p else (F(1, 2) if u == 0 else F(3, 2))
        memory_rate = relaxation * (F(1, 10) if p == m else F(9, 10))
        jumps = [((1-u, p, m), F(1)), ((u, 1-p, m), sensor_rate),
                 ((u, p, 1-m), memory_rate)]
        for state, rate in jumps:
            q[i][index[state]] += rate
            q[i][i] -= rate
    matrix = [[q[j][i] for j in range(8)] for i in range(8)]
    matrix[-1] = [F(1)] * 8
    pi = solver(matrix, [F(0)] * 7 + [F(1)])
    assert min(pi) > 0 and sum(pi) == 1
    assert all(sum(pi[i] * q[i][j] for i in range(8)) == 0 for j in range(8))
    joint = [[[F(0) for _ in range(2)] for _ in range(2)] for _ in range(2)]
    for prob, (u, p, m) in zip(pi, states):
        joint[p][m][u] += prob
    both = sum((v[1]-v[0])**2 / sum(v) for row in joint for v in row)
    sensor = sum((sum(joint[p][m][1]-joint[p][m][0] for m in range(2)))**2
                 / sum(joint[p][m][u] for m in range(2) for u in range(2))
                 for p in range(2))
    # U is fair. Mutual information is in nats, evaluated from exact probabilities.
    information = sum(float(v) * math.log(float(2*v/sum(joint[p][m])))
                      for p in range(2) for m in range(2) for v in joint[p][m] if v)
    assert float(both) / 2 - 1e-12 <= information <= math.log(2) * float(both) + 1e-12
    mismatch = sum(pi[i] for i, (_, p, m) in enumerate(states) if p != m)
    switching_work_factor = sum(pi[i] * (F(1) if p else (F(1, 2) if u == 0 else F(3, 2)))
                                * (1 if p == m else -1)
                                for i, (u, p, m) in enumerate(states))
    assert sensor == F(1, 60) and both >= sensor
    return sensor, both, mismatch, switching_work_factor, information


def main():
    print("rate    sensor       sensor+memory  gain        mismatch    work/kBT/time")
    for rate in (F(1, 5), F(1), F(2), F(10), F(100)):
        sensor, both, mismatch, work, information = analyze(rate)
        print(f"{float(rate):5.1f}   {float(sensor):.9f}  {float(both):.9f}    "
              f"{float(both-sensor):.9f}  {float(mismatch):.9f}  {float(work)*math.log(9):.9f}")
        if rate == 2:
            print(f"        instantaneous I(U; P,M) = {information:.9f} nats")
    print("All eight-state stationary equations verified exactly.")


if __name__ == "__main__":
    main()
