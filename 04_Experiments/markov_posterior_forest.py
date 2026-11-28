#!/usr/bin/env python3
"""Check a passive forest realization for a three-state Markov signal.

The finite example illustrates the construction in Thermodynamic tracking
bound.md. Energies are measured in θ; rates use one common time unit.
Input-dependent topology and signal control are idealized.
"""
import math
import runpy
from pathlib import Path

stationary = runpy.run_path(str(Path(__file__).with_name('tracking_bound.py')))['stationary']


def main():
    Q = [[-2.5, 2.0, .5], [.5, -2.5, 2.0], [2.0, .5, -2.5]]
    weights = (.2, .3, .5)
    posteriors = ((.5, .3, .2), (.2, .5, .3), (26/75, 37/150, 61/150))
    prior = [sum(weights[i]*posteriors[i][x] for i in range(3)) for x in range(3)]
    assert max(abs(p-1/3) for p in prior) < 1e-12
    divergence = [[weights[i]*sum(posteriors[i][y]*Q[y][x] for y in range(3))
                   for x in range(3)] for i in range(3)]
    compatibility = {(i, j) for i in range(3) for j in range(i+1, 3)
                     if any(divergence[i][x]*divergence[j][x] < -1e-14 for x in range(3))}
    assert compatibility == {(0, 1), (0, 2), (1, 2)}
    V = sum(abs(value) for row in divergence for value in row)
    activity = V  # z = V/(2A) = 1/2
    z = V/(2*activity)
    rates = [[[0.0]*3 for _ in range(3)] for _ in range(3)]  # signal, source, target
    energy = [[None]*3 for _ in range(3)]
    for x in range(3):
        sources = [[i, divergence[i][x]] for i in range(3) if divergence[i][x] > 1e-14]
        sinks = [[i, -divergence[i][x]] for i in range(3) if divergence[i][x] < -1e-14]
        edges = []
        while sources and sinks:
            i, available = sources[0]
            j, needed = sinks[0]
            current = min(available, needed)
            traffic = current/z
            forward = (traffic+current)/(2*weights[i]*posteriors[i][x])
            reverse = (traffic-current)/(2*weights[j]*posteriors[j][x])
            rates[x][i][j], rates[x][j][i] = forward, reverse
            edges.append((i, j, -math.log(forward/reverse)))
            sources[0][1] -= current
            sinks[0][1] -= current
            if sources[0][1] < 1e-14:
                sources.pop(0)
            if sinks[0][1] < 1e-14:
                sinks.pop(0)
        assert not sources and not sinks and len(edges) <= 2
        # Integrate rate ratios on each forest component.
        for root in range(3):
            if energy[x][root] is not None:
                continue
            energy[x][root] = 0.0
            stack = [root]
            while stack:
                node = stack.pop()
                for i, j, delta in edges:
                    if node == i and energy[x][j] is None:
                        energy[x][j] = energy[x][i]+delta
                        stack.append(j)
                    elif node == j and energy[x][i] is None:
                        energy[x][i] = energy[x][j]-delta
                        stack.append(i)
        for i, j, delta in edges:
            assert abs(energy[x][j]-energy[x][i]-delta) < 1e-12

    joint = [[0.0]*9 for _ in range(9)]
    index = lambda x, i: 3*x+i
    for x in range(3):
        for i in range(3):
            for y in range(3):
                if y != x:
                    joint[index(x, i)][index(y, i)] = Q[x][y]
            for j in range(3):
                if j != i:
                    joint[index(x, i)][index(x, j)] = rates[x][i][j]
    for k in range(9):
        joint[k][k] = -sum(joint[k])
    pi = stationary(joint)
    assert max(abs(pi[index(x, i)]-weights[i]*posteriors[i][x])
               for x in range(3) for i in range(3)) < 1e-12
    learning = -sum(weights[i]*sum(
        sum(posteriors[i][y]*Q[y][x] for y in range(3))*math.log(posteriors[i][x]/prior[x])
        for x in range(3)) for i in range(3))
    actual_activity = sum(pi[index(x, i)]*rates[x][i][j]
                          for x in range(3) for i in range(3) for j in range(3) if i != j)
    work = sum(pi[index(x, i)]*Q[x][y]*(energy[y][i]-energy[x][i])
               for x in range(3) for y in range(3) if x != y for i in range(3))
    assert abs(actual_activity-activity) < 1e-12
    assert abs(work-learning-V*math.atanh(z)) < 1e-12
    print(f'Passive 3-by-3 forest: V={V:.9f}, A={activity:.9f}, work/theta={work:.9f}')
    print('Stationary posterior ensemble and work–activity equality verified numerically.')

    # A separate ensemble with an isolated prior-posterior state; a reversible
    # bridge makes its joint chain irreducible without changing the ensemble.
    weights_b = (.25, .25, .5)
    post_b = (posteriors[0], (1/6, 11/30, 7/15), (1/3, 1/3, 1/3))
    d_b = [[weights_b[i]*sum(post_b[i][y]*Q[y][x] for y in range(3))
            for x in range(3)] for i in range(3)]
    assert max(abs(value) for value in d_b[2]) < 1e-14  # isolated compatibility vertex
    V_b = sum(abs(value) for row in d_b for value in row)
    A_b = 1.0
    l_b = -sum(weights_b[i]*sum(
        sum(post_b[i][y]*Q[y][x] for y in range(3))*math.log(3*post_b[i][x])
        for x in range(3)) for i in range(3))
    limit = l_b+V_b*math.atanh(V_b/(2*A_b))
    gaps = []
    for delta in (.01, .001):
        main_activity = A_b-2*delta
        ratio = V_b/(2*main_activity)
        rates_b = [[[0.0]*3 for _ in range(3)] for _ in range(3)]
        energy_b = [[0.0]*3 for _ in range(3)]
        for x in range(3):
            current = d_b[0][x]  # state 0 -> state 1, signed
            traffic = abs(current)/ratio
            k01 = (traffic+current)/(2*weights_b[0]*post_b[0][x])
            k10 = (traffic-current)/(2*weights_b[1]*post_b[1][x])
            rates_b[x][0][1], rates_b[x][1][0] = k01, k10
            energy_b[x][1] = -math.log(k01/k10)
        k02 = delta/(weights_b[0]*post_b[0][0])
        k20 = delta/(weights_b[2]*post_b[2][0])
        rates_b[0][0][2], rates_b[0][2][0] = k02, k20
        energy_b[0][2] = -math.log(k02/k20)
        joint_b = [[0.0]*9 for _ in range(9)]
        for x in range(3):
            for i in range(3):
                for y in range(3):
                    if y != x:
                        joint_b[index(x, i)][index(y, i)] = Q[x][y]
                for j in range(3):
                    if j != i:
                        joint_b[index(x, i)][index(x, j)] = rates_b[x][i][j]
        for k in range(9):
            joint_b[k][k] = -sum(joint_b[k])
        reachable, pending = {0}, [0]
        while pending:
            i = pending.pop()
            for j in range(9):
                if i != j and joint_b[i][j] > 0 and j not in reachable:
                    reachable.add(j)
                    pending.append(j)
        assert len(reachable) == 9
        pi_b = stationary(joint_b)
        assert max(abs(pi_b[index(x, i)]-weights_b[i]*post_b[i][x])
                   for x in range(3) for i in range(3)) < 1e-11
        A_check = sum(pi_b[index(x, i)]*rates_b[x][i][j]
                      for x in range(3) for i in range(3) for j in range(3) if i != j)
        W_check = sum(pi_b[index(x, i)]*Q[x][y]*(energy_b[y][i]-energy_b[x][i])
                      for x in range(3) for y in range(3) if x != y for i in range(3))
        assert abs(A_check-A_b) < 1e-11
        assert abs(W_check-(l_b+V_b*math.atanh(ratio))) < 1e-11
        gaps.append(W_check-limit)
    assert 0 < gaps[1] < gaps[0]
    print(f'Irreducible bridges preserve the ensemble; work gaps={gaps}')


if __name__ == '__main__':
    main()
