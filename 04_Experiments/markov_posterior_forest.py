#!/usr/bin/env python3
"""Check passive posterior realizations for a three-state Markov signal.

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
    flow_entropy = 0.0
    for x in range(3):
        for i in range(3):
            for j in range(3):
                if rates[x][i][j] > 0:
                    fwd = pi[index(x,i)]*rates[x][i][j]
                    rev = pi[index(x,j)]*rates[x][j][i]
                    flow_entropy += fwd*math.log(fwd/rev)
    assert abs(work-learning-flow_entropy) < 1e-12
    # Independently evaluate the convex action-mass formulation, including
    # its nonreversible-signal divergence and a convex-mixture check.
    def objective(mass, budget=activity):  # rows are signal states; columns are actions
        columns = len(mass[0])
        dissipation = sum(prior[x]*Q[x][y]*(
            (mass[x][i]/prior[x])*math.log((mass[x][i]/prior[x])/(mass[y][i]/prior[y]))
            - mass[x][i]/prior[x] + mass[y][i]/prior[y])
            for i in range(columns) for x in range(3) for y in range(3) if x != y)
        velocity = sum(abs(sum(mass[y][i]*Q[y][x] for y in range(3)))
                       for i in range(columns) for x in range(3))
        assert velocity < 2*budget
        return dissipation + velocity*math.atanh(velocity/(2*budget))
    mass = [[weights[i]*posteriors[i][x] for i in range(3)] for x in range(3)]
    swapped = [[row[1], row[0], row[2]] for row in mass]
    mixture = [[.37*mass[x][i]+.63*swapped[x][i] for i in range(3)] for x in range(3)]
    assert abs(objective(mass)-work) < 1e-12
    assert objective(mixture) <= .37*objective(mass)+.63*objective(swapped)+1e-12
    A1, A2 = .8*activity, 1.3*activity
    assert objective(mixture, .37*A1+.63*A2) <= (
        .37*objective(mass, A1)+.63*objective(swapped, A2)+1e-12)
    print('Convex action-mass objective matches constructed work for nonreversible input.')
    inverse_activity = V/(2*math.tanh((work-learning)/V))
    assert abs(inverse_activity-activity) < 1e-12
    merged_weight = weights[0]+weights[1]
    merged = tuple((weights[0]*posteriors[0][x]+weights[1]*posteriors[1][x])/merged_weight
                   for x in range(3))
    coarse = (merged, posteriors[2])
    coarse_weights = (merged_weight, weights[2])
    coarse_d = [[coarse_weights[i]*sum(coarse[i][y]*Q[y][x] for y in range(3))
                 for x in range(3)] for i in range(2)]
    coarse_V = sum(abs(value) for row in coarse_d for value in row)
    coarse_learning = -sum(coarse_weights[i]*sum(
        sum(coarse[i][y]*Q[y][x] for y in range(3))*math.log(coarse[i][x]/prior[x])
        for x in range(3)) for i in range(2))
    coarse_work = coarse_learning+coarse_V*math.atanh(coarse_V/(2*activity))
    assert coarse_V <= V+1e-12 and coarse_learning < learning and coarse_work < work
    print(f'Passive 3-by-3 forest: V={V:.9f}, A={activity:.9f}, work/theta={work:.9f}')
    print(f'Coarsened posterior ensemble: minimum work/theta={coarse_work:.9f}')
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

    # Four device states produce a genuine fixed-input K2,2 cycle. The common
    # source/sink potential should make every edge passive even on the cycle.
    weights_c = (.25,)*4
    post_c = ((1/3+.1, 1/3-.1, 1/3),
              (1/3+.05, 1/3-.1, 1/3+.05),
              (1/3-.08, 1/3+.05, 1/3+.03),
              (1/3-.07, 1/3+.15, 1/3-.08))
    assert max(abs(sum(weights_c[i]*post_c[i][x] for i in range(4))-1/3)
               for x in range(3)) < 1e-12
    d_c = [[weights_c[i]*sum(post_c[i][y]*Q[y][x] for y in range(3))
            for x in range(3)] for i in range(4)]
    V_c = sum(abs(value) for row in d_c for value in row)
    A_c, z_c = V_c, .5
    energy_c = [[-math.log(weights_c[i]*post_c[i][x])
                 + math.atanh(z_c)*((d_c[i][x] > 0)-(d_c[i][x] < 0))
                 for i in range(4)] for x in range(3)]
    rates_c = [[[0.0]*4 for _ in range(4)] for _ in range(3)]
    for x in range(3):
        supply = sum(max(d_c[i][x], 0) for i in range(4))
        for i in range(4):
            for j in range(4):
                if d_c[i][x] > 0 and d_c[j][x] < 0:
                    current = d_c[i][x]*(-d_c[j][x])/supply
                    traffic = current/z_c
                    forward = (traffic+current)/(2*weights_c[i]*post_c[i][x])
                    reverse = (traffic-current)/(2*weights_c[j]*post_c[j][x])
                    rates_c[x][i][j], rates_c[x][j][i] = forward, reverse
                    assert abs(math.log(forward/reverse)+(energy_c[x][j]-energy_c[x][i])) < 1e-12
    assert sum(rates_c[0][i][j] > 0 for i in range(4) for j in range(i+1, 4)) == 4
    idx_c = lambda x, i: 4*x+i
    joint_c = [[0.0]*12 for _ in range(12)]
    for x in range(3):
        for i in range(4):
            for y in range(3):
                if y != x:
                    joint_c[idx_c(x, i)][idx_c(y, i)] = Q[x][y]
            for j in range(4):
                if j != i:
                    joint_c[idx_c(x, i)][idx_c(x, j)] = rates_c[x][i][j]
    for k in range(12):
        joint_c[k][k] = -sum(joint_c[k])
    reachable, pending = {0}, [0]
    while pending:
        i = pending.pop()
        for j in range(12):
            if i != j and joint_c[i][j] > 0 and j not in reachable:
                reachable.add(j)
                pending.append(j)
    assert len(reachable) == 12
    pi_c = stationary(joint_c)
    assert max(abs(pi_c[idx_c(x, i)]-weights_c[i]*post_c[i][x])
               for x in range(3) for i in range(4)) < 1e-12
    A_check = sum(pi_c[idx_c(x, i)]*rates_c[x][i][j]
                  for x in range(3) for i in range(4) for j in range(4) if i != j)
    W_check = sum(pi_c[idx_c(x, i)]*Q[x][y]*(energy_c[y][i]-energy_c[x][i])
                  for x in range(3) for y in range(3) if x != y for i in range(4))
    l_c = -sum(weights_c[i]*sum(
        sum(post_c[i][y]*Q[y][x] for y in range(3))*math.log(3*post_c[i][x])
        for x in range(3)) for i in range(4))
    assert abs(A_check-A_c) < 1e-12
    assert abs(W_check-l_c-V_c*math.atanh(z_c)) < 1e-12
    print('Cyclic passive compatibility graph saturates the bound.')


def symmetric_classifier_check():
    d, k, advantage, budget = 3, .7, .4, 1.2
    Q = [[k if x != y else -(d-1)*k for y in range(d)] for x in range(d)]
    mass = [[(1-advantage)/(d*d)+(advantage/d if x == a else 0)
             for a in range(d)] for x in range(d)]
    V = 2*k*(d-1)*advantage
    z = V/(2*budget)
    div = [[sum(mass[y][a]*Q[y][x] for y in range(d))
            for a in range(d)] for x in range(d)]
    energy = [[-math.log(mass[x][a])+math.atanh(z)*(1 if div[x][a] > 0 else -1)
               for a in range(d)] for x in range(d)]
    rate = [[[0.0]*d for _ in range(d)] for _ in range(d)]
    for x in range(d):
        for a in range(d):
            if a == x:
                continue
            current = div[x][a]
            rate[x][a][x] = current*(1/z+1)/(2*mass[x][a])
            rate[x][x][a] = current*(1/z-1)/(2*mass[x][x])
    idx = lambda x, a: d*x+a
    joint = [[0.0]*(d*d) for _ in range(d*d)]
    for x in range(d):
        for a in range(d):
            for y in range(d):
                if x != y:
                    joint[idx(x,a)][idx(y,a)] = Q[x][y]
            for b in range(d):
                if a != b:
                    joint[idx(x,a)][idx(x,b)] = rate[x][a][b]
    for i, row in enumerate(joint):
        row[i] = -sum(row)
    distribution = stationary(joint)
    assert max(abs(distribution[idx(x,a)]-mass[x][a])
               for x in range(d) for a in range(d)) < 1e-12
    measured_A = sum(mass[x][a]*rate[x][a][b]
                     for x in range(d) for a in range(d) for b in range(d) if a != b)
    work = sum(mass[x][a]*Q[x][y]*(energy[y][a]-energy[x][a])
               for x in range(d) for y in range(d) for a in range(d) if x != y)
    expected = (k*(d-1)*advantage*math.log((1+(d-1)*advantage)/(1-advantage))
                + V*math.atanh(z))
    assert abs(measured_A-budget) < 1e-12 and abs(work-expected) < 1e-12
    print('Three-state symmetric classifier realizes the exact work–activity frontier.')


def rate_cap_check():
    d, k, cap = 3, .7, .8
    for beta in (.1, .01, .001):
        idx = lambda x, a: d*x+a
        Q = [[0.0]*(d*d) for _ in range(d*d)]
        for x in range(d):
            for a in range(d):
                for y in range(d):
                    if x != y:
                        Q[idx(x,a)][idx(y,a)] = k
                for b in range(d):
                    if a != b:
                        Q[idx(x,a)][idx(x,b)] = beta if x == a else (cap if x == b else 0)
        for i, row in enumerate(Q):
            row[i] = -sum(row)
        p = stationary(Q)
        accuracy = sum(p[idx(x,x)] for x in range(d))
        expected = (k+cap)/(d*k+cap+(d-1)*beta)
        assert abs(accuracy-expected) < 1e-12
        assert 1-accuracy >= k*(d-1)/(d*k+cap)-1e-12
        for x in range(d):
            for a in range(d):
                signal_flow = sum(p[idx(y,a)]*(k if y != x else -(d-1)*k)
                                  for y in range(d))
                outgoing = sum(p[idx(x,a)]*Q[idx(x,a)][idx(x,b)]
                               for b in range(d) if b != a)
                incoming = sum(p[idx(x,b)]*Q[idx(x,b)][idx(x,a)]
                               for b in range(d) if b != a)
                assert outgoing <= cap*p[idx(x,a)]+1e-12
                assert abs(signal_flow+incoming-outgoing) < 1e-12
    print('Rate-capped classifier approaches the universal error floor.')


def joint_cap_check():
    d, k, t, activity, cap = 3, .7, .4, 1.2, 1.8
    matched, mismatched, j = (1+(d-1)*t)/d**2, (1-t)/d**2, k*t/d
    reverse = min((activity/(d*(d-1))-j)/2,
                  cap*mismatched-j, cap*matched/(d-1))
    assert reverse > 0 and abs((j+reverse)/mismatched-cap) < 1e-12
    alpha, beta = (j+reverse)/mismatched, reverse/matched
    idx = lambda x, a: d*x+a
    Q = [[0.0]*(d*d) for _ in range(d*d)]
    for x in range(d):
        for a in range(d):
            for y in range(d):
                if x != y:
                    Q[idx(x,a)][idx(y,a)] = k
            for b in range(d):
                if a != b:
                    Q[idx(x,a)][idx(x,b)] = beta if x == a else (alpha if x == b else 0)
    for i, row in enumerate(Q):
        row[i] = -sum(row)
    p = stationary(Q)
    assert max(abs(p[idx(x,a)]-(matched if x == a else mismatched))
               for x in range(d) for a in range(d)) < 1e-12
    measured_activity = sum(p[idx(x,a)]*Q[idx(x,a)][idx(x,b)]
                            for x in range(d) for a in range(d)
                            for b in range(d) if a != b)
    assert measured_activity <= activity+1e-12
    assert max(sum(Q[idx(x,a)][idx(x,b)] for b in range(d) if b != a)
               for x in range(d) for a in range(d)) <= cap+1e-12
    work = k*(d-1)*t*math.log(alpha/beta)
    expected = (k*(d-1)*t*math.log((1+(d-1)*t)/(1-t))
                + d*(d-1)*j*math.log((j+reverse)/reverse))
    assert abs(work-expected) < 1e-12
    print('Joint activity–rate frontier checked with binding rate cap.')


if __name__ == '__main__':
    main()
    symmetric_classifier_check()
    rate_cap_check()
    joint_cap_check()
