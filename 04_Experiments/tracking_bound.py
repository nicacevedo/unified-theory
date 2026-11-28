#!/usr/bin/env python3
"""Numerical checks of the thermodynamic tracking bound (standard library only).

Claim checked (see 03_Theory/Thermodynamic tracking bound.md):
    Qdot/theta >= l_Z = r E[m atanh m] >= r F(C),   F(v) = sqrt(v) atanh(sqrt(v)),
for a device Z driven by an exogenous symmetric telegraph X (flip rate r/2 each way),
with Z transitions obeying local detailed balance in one bath.  At stationarity Qdot
equals the total work supplied (signal work plus any declared extra work channels).

These are floating-point checks of model algebra, not physical validation.
"""
import math
import random
import runpy
from pathlib import Path


def F(v):
    return math.sqrt(v) * math.atanh(math.sqrt(v)) if v > 0 else 0.0


def F_inverse(b):
    lo, hi = 0.0, 1.0 - 1e-16
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if F(mid) < b else (lo, mid)
    return lo


def stationary(Q):
    n = len(Q)
    M = [[Q[j][i] for j in range(n)] + [0.0] for i in range(n)]
    M[-1] = [1.0] * n + [1.0]
    for c in range(n):
        piv = max(range(c, n), key=lambda i: abs(M[i][c]))
        M[c], M[piv] = M[piv], M[c]
        for i in range(n):
            if i != c and M[i][c] != 0.0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def analyse(E, rate, work, r, theta=1.0):
    """E[x][z]: energy, x index 0 <-> X=+1, 1 <-> X=-1.
    rate[x][z][z']: Z transition rate at fixed x; work[x][z][z']: extra work on that jump.
    Returns a dictionary of stationary quantities."""
    n = len(E[0])
    idx = lambda x, z: x * n + z
    Q = [[0.0] * (2 * n) for _ in range(2 * n)]
    for x in range(2):
        for z in range(n):
            Q[idx(x, z)][idx(1 - x, z)] += r / 2
            for zp in range(n):
                if zp != z:
                    Q[idx(x, z)][idx(x, zp)] += rate[x][z][zp]
    for i in range(2 * n):
        Q[i][i] = -sum(Q[i][j] for j in range(2 * n) if j != i)
    p = stationary(Q)
    signal_work = sum(p[idx(x, z)] * (r / 2) * (E[1 - x][z] - E[x][z])
                      for x in range(2) for z in range(n))
    extra_work = heat = info_flow = sigma_Z = 0.0
    pz = [p[idx(0, z)] + p[idx(1, z)] for z in range(n)]
    for x in range(2):
        for z in range(n):
            for zp in range(n):
                if zp == z or rate[x][z][zp] == 0.0:
                    continue
                J = p[idx(x, z)] * rate[x][z][zp]
                extra_work += J * work[x][z][zp]
                heat += J * (work[x][z][zp] - (E[x][zp] - E[x][z]))
                info_flow += J * (math.log(p[idx(x, zp)] / pz[zp])
                                  - math.log(p[idx(x, z)] / pz[z]))
                sigma_Z += J * math.log(p[idx(x, z)] * rate[x][z][zp]
                                        / (p[idx(x, zp)] * rate[x][zp][z]))
    m = [(p[idx(0, z)] - p[idx(1, z)]) / pz[z] for z in range(n)]
    activity = weighted_activity = 0.0
    for x in range(2):
        for z in range(n):
            for zp in range(n):
                if zp != z:
                    J = p[idx(x, z)] * rate[x][z][zp]
                    activity += J
                    weighted_activity += J * abs(m[zp] - m[z])
    learning = r * sum(pz[z] * m[z] * math.atanh(m[z]) for z in range(n))
    C = sum(pz[z] * m[z] ** 2 for z in range(n))
    return dict(signal_work=signal_work, extra_work=extra_work, heat=heat,
                info_flow=info_flow, learning=learning, sigma_Z=sigma_Z, C=C, theta=theta, r=r,
                activity=activity, weighted_activity=weighted_activity,
                mean_abs_m=sum(pz[z]*abs(m[z]) for z in range(n)), posterior=m, state_prob=pz)


def check_chain(res, tol=1e-9):
    total = res['signal_work'] + res['extra_work']
    assert abs(total - res['heat']) < tol * max(1.0, abs(total)), "energy balance"
    assert abs(res['info_flow'] - res['learning']) < tol * max(1.0, res['learning']), "l_Z identity"
    lhs = res['heat'] / res['theta']
    assert abs(lhs - res['learning'] - res['sigma_Z']) < 1e-8 * max(1.0, lhs), "decomposition"
    assert res['sigma_Z'] >= -tol and res['learning'] >= res['r'] * F(res['C']) - tol, "chain"
    if res['activity'] > 0:
        traffic = res['r']*res['mean_abs_m']/(2*res['activity'])
        assert traffic < 1, "finite reversible traffic"
        lower = res['learning'] + res['r']*res['mean_abs_m']*math.atanh(traffic)
        assert lhs + 1e-8*max(1.0, lhs) >= lower, "joint work–activity bound"
        explicit = res['r']*(res['C'] + math.sqrt(2*res['r']/(3*res['activity']))*res['C']**1.5)
        assert lhs + 1e-8*max(1.0, lhs) >= explicit, "low-capacity activity bound"
        if res['mean_abs_m'] > 1e-12:
            confidence_ratio = res['C']/res['mean_abs_m']
            assert confidence_ratio < 1, "finite posterior confidence"
            tilted = res['r']*res['mean_abs_m']*(math.atanh(confidence_ratio)+math.atanh(traffic))
            assert lhs + 1e-8*max(1.0, lhs) >= tilted, "optimized-confidence precursor"
    # Kinetic bound (no thermodynamics): r C <= sum J |Delta m| <= 2 A.
    assert res['r'] * res['C'] <= res['weighted_activity'] + tol <= 2 * res['activity'] + 2 * tol, "activity"
    return res['r'] * F(res['C']) / lhs if lhs > 1e-12 else 0.0


def random_devices(trials=2000, seed=1):
    rng = random.Random(seed)
    best = 0.0
    for _ in range(trials):
        n = rng.randint(2, 6)
        r = 10 ** rng.uniform(-2, 2)
        E = [[rng.gauss(0, 2) for _ in range(n)] for _ in range(2)]
        nonconservative = rng.random() < 0.5
        rate = [[[0.0] * n for _ in range(n)] for _ in range(2)]
        work = [[[0.0] * n for _ in range(n)] for _ in range(2)]
        for i in range(n):
            for j in range(i + 1, n):
                if j == i + 1 or rng.random() < 0.6:
                    kappa = 10 ** rng.uniform(-2, 2)
                    for x in range(2):
                        w = rng.gauss(0, 2) if nonconservative else 0.0
                        work[x][i][j], work[x][j][i] = w, -w
                        dE = E[x][j] - E[x][i]
                        rate[x][i][j] = kappa * math.exp((w - dE) / 2)
                        rate[x][j][i] = kappa * math.exp((-w + dE) / 2)
        best = max(best, check_chain(analyse(E, rate, work, r)))
    return best


def binary_memory(gamma, eta, r):
    a = math.atanh(eta)
    E = [[-a, a], [a, -a]]  # z index 0 <-> M=+1, 1 <-> M=-1
    rate = [[[0.0, 0.0], [0.0, 0.0]] for _ in range(2)]
    for x, xv in enumerate((1, -1)):
        for z, mv in enumerate((1, -1)):
            rate[x][z][1 - z] = gamma * (1 - eta * mv * xv) / 2
    zero = [[[0.0, 0.0], [0.0, 0.0]] for _ in range(2)]
    return analyse(E, rate, zero, r)


def eight_state(lam=2.0):
    """Evolving-sensor model: U flips at rate 1 each way (r = 2); declared one-way work."""
    theta, Delta = 1.0, math.log(9)
    states = [(P, M) for P in (0, 1) for M in (0, 1)]
    alpha = {1: 1.5, -1: 0.5}
    E = [[-P * math.log(alpha[u]) + Delta * (P != M) for (P, M) in states] for u in (1, -1)]
    rate = [[[0.0] * 4 for _ in range(4)] for _ in range(2)]
    work = [[[0.0] * 4 for _ in range(4)] for _ in range(2)]
    for x, u in enumerate((1, -1)):
        for i, (P, M) in enumerate(states):
            j = states.index((1 - P, M))
            rate[x][i][j] = alpha[u] if P == 0 else 1.0
            work[x][i][j] = Delta * ((1 - P != M) - (P != M))
            k = states.index((P, 1 - M))
            rate[x][i][k] = lam * (0.9 if P != M else 0.1)
    return analyse(E, rate, work, r=2.0)


def rc_gamma_equal_r(eta, n_angle=600, n_voltage=1200, cutoff=9.0):
    """RC at gamma=r, equal ideal work s = eta atanh(eta); arcsine law of filtered signal."""
    s = eta * math.atanh(eta)
    sigma = 1 / math.sqrt(s)
    signal = [math.cos(math.pi * (i + .5) / n_angle) for i in range(n_angle)]
    extent = 1 + cutoff * sigma
    dv = 2 * extent / n_voltage
    norm = dv / (n_angle * sigma * math.sqrt(2 * math.pi))
    C = learning = 0.0
    for j in range(n_voltage):
        v = -extent + (j + .5) * dv
        w = [math.exp(-.5 * ((v - y) / sigma) ** 2) for y in signal]
        den = sum(w)
        m = sum(a * y for a, y in zip(w, signal)) / den
        C += norm * den * m * m
        learning += norm * den * m * math.atanh(m)
    return C, learning, 0.5 * s  # b = W/(r theta) = q s with q = 1/2


def response_factor(h, g, r=1.0):
    """f_h(gamma) = gamma * int_0^inf exp(-gamma s - r|h-s|) ds."""
    if abs(g - r) < 1e-12:
        return math.exp(-g * h) * (g * h + .5)
    return g * ((math.exp(-r * h) - math.exp(-g * h)) / (g - r) + math.exp(-g * h) / (g + r))


def retention_frontier(h, r=1.0):
    """G(rh) = sup_gamma f_h^2/q on a logarithmic grid (grid maximum, not certified)."""
    if h == 0:
        return 1.0
    return max(response_factor(h, g, r) ** 2 * (g + r) / g
               for g in (10 ** (k / 400) for k in range(-2400, 1600)))


def _matmul(A, B):
    return [[sum(a * B[k][j] for k, a in enumerate(row)) for j in range(len(B[0]))] for row in A]


def _expm(Q, t):
    n = len(Q)
    norm = max(sum(abs(v) for v in row) for row in Q) * t
    s = max(0, int(math.ceil(math.log2(norm + 1e-300))) + 4)
    A = [[v * t / 2 ** s for v in row] for row in Q]
    E = [[float(i == j) for j in range(n)] for i in range(n)]
    term = [row[:] for row in E]
    for k in range(1, 20):
        term = [[v / k for v in row] for row in _matmul(term, A)]
        E = [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(E, term)]
    for _ in range(s):
        E = _matmul(E, E)
    return E


def passive_past(E0, phi, kappa, eps, h, r=1.0):
    """Passive device E = E0 - eps*x*phi; returns (b, C_h) for target X_{t-h}."""
    n = len(E0)
    E = [[E0[z] - eps * xv * phi[z] for z in range(n)] for xv in (1, -1)]
    idx = lambda x, z: x * n + z
    Q = [[0.0] * (2 * n) for _ in range(2 * n)]
    for x in range(2):
        for z in range(n):
            Q[idx(x, z)][idx(1 - x, z)] += r / 2
            for zp in range(n):
                if zp != z and kappa[z][zp] > 0:
                    Q[idx(x, z)][idx(x, zp)] += kappa[z][zp] * math.exp(-(E[x][zp] - E[x][z]) / 2)
    for i in range(2 * n):
        Q[i][i] = -sum(Q[i][j] for j in range(2 * n) if j != i)
    p = stationary(Q)
    b = sum(p[idx(x, z)] * .5 * (E[1 - x][z] - E[x][z]) for x in range(2) for z in range(n))
    P = _expm(Q, h) if h > 0 else [[float(i == j) for j in range(2 * n)] for i in range(2 * n)]
    C = 0.0
    for z in range(n):
        joint = [sum(p[idx(xp, zp)] * P[idx(xp, zp)][idx(x, z)] for zp in range(n) for x in range(2))
                 for xp in range(2)]
        C += (joint[0] - joint[1]) ** 2 / (joint[0] + joint[1])
    return b / r, C


def past_target_checks(seed=3, trials=60):
    rng = random.Random(seed)
    hs = (0.5, 1.0, 2.0)
    G = {h: retention_frontier(h) for h in hs}
    worst_lr = worst_strong = 0.0
    for _ in range(trials):
        n = rng.randint(2, 5)
        E0 = [rng.gauss(0, 2) for _ in range(n)]
        phi = [rng.gauss(0, 1) for _ in range(n)]
        kappa = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if j == i + 1 or rng.random() < .5:
                    kappa[i][j] = kappa[j][i] = 10 ** rng.uniform(-2, 2)
        for h in hs:
            b, C = passive_past(E0, phi, kappa, 1e-3, h)
            worst_lr = max(worst_lr, C / b / G[h])
            b, C = passive_past(E0, phi, kappa, rng.uniform(.5, 3), h)
            worst_strong = max(worst_strong, C / (G[h] * F_inverse(b)))
    assert worst_lr < 1 + 1e-3 and worst_strong < 1 + 1e-6
    # A single relaxation mode at the optimal rate attains G at weak coupling.
    h = 1.0
    g_star = max((10 ** (k / 400) for k in range(-2400, 1600)),
                 key=lambda g: response_factor(h, g) ** 2 * (g + 1) / g)
    b, C = passive_past([0.0, 0.0], [1.0, -1.0], [[0, g_star / 2], [g_star / 2, 0]], 1e-3, h)
    assert abs(C / b / G[h] - 1) < 1e-3
    return G, worst_lr, worst_strong, C / b / G[h]


def quiet_chain(a=7.75, e0=-8.0, k=0.00562, r=1.0):
    """Passive chain -1 <-> 0 <-> +1 with E = -a x s + e0 1{s=0}: activity-limited tracker."""
    S = (-1, 0, 1)
    E = [[-a * xv * s + (e0 if s == 0 else 0.0) for s in S] for xv in (1, -1)]
    rate = [[[0.0] * 3 for _ in range(3)] for _ in range(2)]
    work = [[[0.0] * 3 for _ in range(3)] for _ in range(2)]
    for x in range(2):
        for i, j in ((0, 1), (1, 2)):
            dE = E[x][j] - E[x][i]
            rate[x][i][j], rate[x][j][i] = k * math.exp(-dE / 2), k * math.exp(dE / 2)
    return analyse(E, rate, work, r)


def main():
    best = random_devices()
    print(f"2000 random devices (half with extra work channels): tracking and joint activity bounds hold; "
          f"max tracking efficiency r F(C)/(Qdot/theta) = {best:.6f}")

    # Three-state nonreversible autonomous signal, passive binary device.
    signal_Q = [[0.0]*3 for _ in range(3)]
    for x in range(3):
        signal_Q[x][(x+1)%3], signal_Q[x][(x-1)%3] = 2.0, .5
        signal_Q[x][x] = -2.5
    energy_multi = ( -1.0, 0.0, 1.0 )  # device energy at z=1; z=0 has zero energy
    joint_Q = [[0.0]*6 for _ in range(6)]
    idx_multi = lambda x, z: 2*x+z
    for x in range(3):
        for z in (0, 1):
            for y in range(3):
                if y != x:
                    joint_Q[idx_multi(x, z)][idx_multi(y, z)] = signal_Q[x][y]
            joint_Q[idx_multi(x, z)][idx_multi(x, 1-z)] = math.exp(
                -energy_multi[x]/2 if z == 0 else energy_multi[x]/2)
    for i in range(6):
        joint_Q[i][i] = -sum(joint_Q[i])
    pi_multi = stationary(joint_Q)
    learning_multi = divergence = activity_multi = signal_work_multi = 0.0
    for z in (0, 1):
        pz = sum(pi_multi[idx_multi(x, z)] for x in range(3))
        posterior = [pi_multi[idx_multi(x, z)]/pz for x in range(3)]
        derivative = [sum(posterior[x]*signal_Q[x][y] for x in range(3)) for y in range(3)]
        learning_multi -= pz*sum(derivative[x]*math.log(3*posterior[x]) for x in range(3))
        divergence += pz*sum(abs(d) for d in derivative)
        for x in range(3):
            activity_multi += pi_multi[idx_multi(x, z)]*joint_Q[idx_multi(x, z)][idx_multi(x, 1-z)]
            signal_work_multi += pi_multi[idx_multi(x, z)]*sum(
                signal_Q[x][y]*z*(energy_multi[y]-energy_multi[x]) for y in range(3) if y != x)
    assert 0 < divergence < 2*activity_multi and learning_multi >= 0
    assert signal_work_multi >= learning_multi+divergence*math.atanh(divergence/(2*activity_multi))-1e-12
    print('Nonreversible three-state signal: work–activity inequality checked.')

    # Construct a driven device saturating the same inequality for a chosen
    # two-posterior ensemble; solve its six-state stationary law independently.
    desired = ((.5, .3, .2), (1/6, 11/30, 7/15))
    weights, budget_activity = (.5, .5), 1.0
    d = [[weights[i]*sum(desired[i][y]*signal_Q[y][x] for y in range(3))
          for x in range(3)] for i in range(2)]
    variation = sum(abs(value) for row in d for value in row)
    flow_ratio = variation/(2*budget_activity)
    assert 0 < flow_ratio < 1
    saturated_Q = [[0.0]*6 for _ in range(6)]
    for x in range(3):
        current = d[0][x]  # device current from state 0 to state 1
        traffic = abs(current)/flow_ratio
        forward = (traffic+current)/(2*weights[0]*desired[0][x])
        reverse = (traffic-current)/(2*weights[1]*desired[1][x])
        saturated_Q[idx_multi(x, 0)][idx_multi(x, 1)] = forward
        saturated_Q[idx_multi(x, 1)][idx_multi(x, 0)] = reverse
        for z in (0, 1):
            for y in range(3):
                if y != x:
                    saturated_Q[idx_multi(x, z)][idx_multi(y, z)] = signal_Q[x][y]
    for i in range(6):
        saturated_Q[i][i] = -sum(saturated_Q[i])
    pi_saturated = stationary(saturated_Q)
    for x in range(3):
        for i in (0, 1):
            assert abs(pi_saturated[idx_multi(x, i)]-weights[i]*desired[i][x]) < 1e-12
    learned = -sum(weights[i]*sum(
        sum(desired[i][y]*signal_Q[y][x] for y in range(3))*math.log(3*desired[i][x])
        for x in range(3)) for i in (0, 1))
    observed_A = observed_work = 0.0
    for x in range(3):
        k01 = saturated_Q[idx_multi(x, 0)][idx_multi(x, 1)]
        k10 = saturated_Q[idx_multi(x, 1)][idx_multi(x, 0)]
        forward = pi_saturated[idx_multi(x, 0)]*k01
        reverse = pi_saturated[idx_multi(x, 1)]*k10
        observed_A += forward+reverse
        observed_work += (forward-reverse)*math.log(k01/k10)
    assert abs(observed_A-budget_activity) < 1e-12
    assert abs(observed_work-learned-variation*math.atanh(flow_ratio)) < 1e-12
    # The two-device-state graph is a forest, so the same rates admit passive
    # potentials; their signal-switch work must equal the former driven work.
    passive_energy = [[0.0, -math.log(
        saturated_Q[idx_multi(x, 0)][idx_multi(x, 1)]
        / saturated_Q[idx_multi(x, 1)][idx_multi(x, 0)])] for x in range(3)]
    passive_work = sum(pi_saturated[idx_multi(x, i)]*signal_Q[x][y]
                       *(passive_energy[y][i]-passive_energy[x][i])
                       for x in range(3) for y in range(3) if y != x for i in (0, 1))
    assert abs(passive_work-observed_work) < 1e-12
    print('Driven and passive multi-state posterior realizations saturate the bound.')

    calculator = runpy.run_path(str(Path(__file__).with_name('tracking_frontier.py')))
    for work_budget, activity_budget in ((.1373265360835, .4375), (.1, 100.0)):
        c_star, v_star, p_star, gamma_star, eta_star = calculator['mse_frontier'](
            work_budget, activity_budget)
        bit = binary_memory(gamma_star, eta_star, r=1.0)
        assert abs(p_star*bit['C']-c_star) < 1e-10
        assert abs(p_star*bit['activity']-activity_budget) < 1e-9
        assert abs(p_star*bit['signal_work']-work_budget) < 1e-10
        assert abs(p_star*math.sqrt(bit['C'])-v_star) < 1e-10
    class_v, class_error = calculator['classification_frontier'](.1373265360835, .4375)
    assert abs(class_v-.25) < 1e-10 and abs(class_error-.375) < 1e-10
    tiny_c, tiny_v, _, _, _ = calculator['mse_frontier'](1e-48, 1.0)
    assert abs(tiny_c/1e-48-1) < 1e-10
    assert abs(tiny_v/((2/3)**.25*1e-36)-1) < 1e-8
    _, _, endpoint_p, _, _ = calculator['mse_frontier'](.31948552471789315, 1527.2528339404842)
    assert endpoint_p == 1.0
    try:
        calculator['mse_frontier'](9.111646371038927e-36, 2.8094271343919323e-37)
    except ArithmeticError:
        pass
    else:
        raise AssertionError('near-boundary reconstruction should be rejected')
    print('Frontier calculator reconstruction verified for gated and direct-bit optima.')

    for gamma, eta in ((1, .5), (1, .95), (100, .5), (1e4, .5)):
        res = binary_memory(gamma, eta, r=1.0)
        check_chain(res)
        q = gamma / (gamma + 1)
        assert abs(res['C'] - (eta * q) ** 2) < 1e-12
        assert abs(res['signal_work'] - q * eta * math.atanh(eta)) < 1e-12
        assert abs(res['learning'] - F(res['C'])) < 1e-12  # Jensen equality: |m| constant
        print(f"memory gamma/r={gamma:g}, eta={eta}: W/(r theta)={res['signal_work']:.6f}, "
              f"l/r=F(C)={F(res['C']):.6f}, C={res['C']:.6f}")

    # Prepared mixture: verify the active branch with the independent
    # four-state stationary solver, then include the quiet-branch weight.
    target_c, v, activity_budget = .05, .15, .4
    branch = v*v/target_c
    confidence = target_c/v
    gamma = (2*activity_budget/branch+confidence**2)/(1-confidence**2)
    q = gamma/(gamma+1)
    eta = confidence/q
    active = binary_memory(gamma, eta, r=1.0)
    exact_bound = v*(math.atanh(confidence)+math.atanh(v/(2*activity_budget)))
    assert abs(branch*active['C']-target_c) < 1e-12
    assert abs(branch*active['activity']-activity_budget) < 1e-12
    assert abs(branch*active['signal_work']-exact_bound) < 1e-12
    print(f"prepared gated memory: C={target_c:.6f}, A={activity_budget:.6f}, b={exact_bound:.6f}")

    branches = ((.3, .2), (.4, .7))  # probability, posterior magnitude
    v_law = sum(p*a for p, a in branches)
    law_activity, z = .4, v_law/(2*.4)
    total_activity = total_work = 0.0
    for p, a in branches:
        bit_eta = (a+z)/(1+a*z)
        bit_q = a/bit_eta
        bit_gamma = bit_q/(1-bit_q)
        bit = binary_memory(bit_gamma, bit_eta, r=1.0)
        assert abs(bit['C']-a*a) < 1e-12
        total_activity += p*bit['activity']
        total_work += p*bit['signal_work']
    law_bound = sum(p*a*math.atanh(a) for p, a in branches)+v_law*math.atanh(z)
    assert abs(total_activity-law_activity) < 1e-12
    assert abs(total_work-law_bound) < 1e-12
    print('Two-magnitude confidence-law construction verified.')

    # A concrete three-support compression preserves classification and a
    # cubic posterior score, while lowering the modeled work at fixed activity.
    original = ((.25, .1), (.25, .3), (.25, .6), (.25, .9))
    compressed = ((.3765625, .1), (.4125, .6), (.2109375, .9))
    moment = lambda law, k: sum(weight*x**k for weight, x in law)
    assert abs(moment(original, 1)-moment(compressed, 1)) < 1e-14
    assert abs(moment(original, 3)-moment(compressed, 3)) < 1e-14
    activity = .4
    common_v = moment(original, 1)
    common_z = common_v/(2*activity)
    def modeled_work(law):
        return sum(weight*x*math.atanh(x) for weight, x in law)+common_v*math.atanh(common_z)
    assert modeled_work(compressed) < modeled_work(original)
    new_activity = new_work = 0.0
    for weight, a in compressed:
        eta_c = (a+common_z)/(1+a*common_z)
        q_c = a/eta_c
        bit = binary_memory(q_c/(1-q_c), eta_c, r=1.0)
        new_activity += weight*bit['activity']
        new_work += weight*bit['signal_work']
    assert abs(new_activity-activity) < 1e-12
    assert abs(new_work-modeled_work(compressed)) < 1e-12
    print('Three-magnitude task-specific compression verified.')

    # Signed posterior law with unequal positive and negative confidences.
    pos, neg, target_activity = .7, .2, .4
    w_pos, w_neg = neg/(pos+neg), pos/(pos+neg)
    transport = w_pos*pos
    mean_abs = 2*transport
    flow_ratio = mean_abs/(2*target_activity)
    E, rate = [], []
    for x in (1, -1):
        p_pos = w_pos*(1+x*pos)/2
        p_neg = w_neg*(1-x*neg)/2
        current = x*transport/2
        traffic = abs(current)/flow_ratio
        forward = (traffic+current)/(2*p_neg)  # minus to plus
        reverse = (traffic-current)/(2*p_pos)
        E.append([-math.log(forward/reverse), 0.0])
        rate.append([[0.0, reverse], [forward, 0.0]])
    zero_work = [[[0.0]*2 for _ in range(2)] for _ in range(2)]
    asymmetric = analyse(E, rate, zero_work, r=1.0)
    assert abs(asymmetric['posterior'][0]-pos) < 1e-12
    assert abs(asymmetric['posterior'][1]+neg) < 1e-12
    assert abs(asymmetric['state_prob'][0]-w_pos) < 1e-12
    assert abs(asymmetric['activity']-target_activity) < 1e-12
    expected_work = (w_pos*pos*math.atanh(pos)+w_neg*neg*math.atanh(neg)
                     +mean_abs*math.atanh(flow_ratio))
    assert abs(asymmetric['signal_work']-expected_work) < 1e-12
    print('Asymmetric signed-posterior construction verified.')

    # Same one-time law and mean budgets, but different delayed correlations.
    delayed_scores = []
    for bit_gamma, bit_eta in ((1.0, .5), (3.0, 1/3)):
        bit = binary_memory(bit_gamma, bit_eta, r=1.0)
        bit_q = bit_gamma/(bit_gamma+1)
        assert abs(bit_eta*bit_q-.25) < 1e-12
        ring_activity, extra_work = 2-bit['activity'], .2-bit['signal_work']
        lo, hi = 0.0, 1-1e-15
        for _ in range(100):
            t = (lo+hi)/2
            if 2*ring_activity*t*math.atanh(t) < extra_work:
                lo = t
            else:
                hi = t
        t = (lo+hi)/2
        assert abs(bit['activity']+ring_activity-2) < 1e-12
        assert abs(bit['signal_work']+2*ring_activity*t*math.atanh(t)-.2) < 1e-12
        f = (1.5/math.e if bit_gamma == 1 else
             bit_gamma*((math.exp(-1)-math.exp(-bit_gamma))/(bit_gamma-1)
                        +math.exp(-bit_gamma)/(bit_gamma+1)))
        delayed_scores.append((bit_eta*f)**2)
    assert abs(delayed_scores[0]-.07612609682) < 1e-10
    assert abs(delayed_scores[1]-.02940983310) < 1e-10
    print(f'Matched one-time bit-and-ring models: delayed capacities={delayed_scores}')

    # Unequal signal-switching rates and a non-fair prior: solve the full
    # four-state generator independently of the posterior-law calculation.
    lam_pos, lam_neg = .3, .7
    prior_mean, high_m, low_m = .4, .8, -.2
    w_high, w_low, A = .6, .4, .4
    transported = w_high*(high_m-prior_mean)
    deviation = 2*transported
    ratio = deviation/(2*A)
    Q = [[0.0]*4 for _ in range(4)]
    energy = [[0.0]*2 for _ in range(2)]
    idx = lambda x, z: 2*x+z  # x=0 is +1; z=0 is high posterior
    for i, x in enumerate((1, -1)):
        p_high = w_high*(1+x*high_m)/2
        p_low = w_low*(1+x*low_m)/2
        current = x*transported/2
        traffic = abs(current)/ratio
        forward = (traffic+current)/(2*p_low)
        reverse = (traffic-current)/(2*p_high)
        energy[i][0] = -math.log(forward/reverse)
        Q[idx(i, 1)][idx(i, 0)] = forward
        Q[idx(i, 0)][idx(i, 1)] = reverse
        for z_state in (0, 1):
            Q[idx(i, z_state)][idx(1-i, z_state)] = lam_pos if x == 1 else lam_neg
    for i in range(4):
        Q[i][i] = -sum(Q[i])
    pi = stationary(Q)
    for z_state, expected_m in ((0, high_m), (1, low_m)):
        plus, minus = pi[idx(0, z_state)], pi[idx(1, z_state)]
        assert abs((plus-minus)/(plus+minus)-expected_m) < 1e-12
    actual_A = sum(pi[idx(i, z)]*Q[idx(i, z)][idx(i, 1-z)]
                   for i in (0, 1) for z in (0, 1))
    actual_work = sum(pi[idx(i, z)]*(lam_pos if i == 0 else lam_neg)
                      *(energy[1-i][z]-energy[i][z])
                      for i in (0, 1) for z in (0, 1))
    expected = sum(w*(m-prior_mean)*(math.atanh(m)-math.atanh(prior_mean))
                   for w, m in ((w_high, high_m), (w_low, low_m)))+deviation*math.atanh(ratio)
    assert abs(actual_A-A) < 1e-12 and abs(actual_work-expected) < 1e-12
    bias_capacity = (w_high*(high_m-prior_mean)**2+w_low*(low_m-prior_mean)**2)/(1-prior_mean**2)
    coarse = ((1-prior_mean**2)*bias_capacity+(1-abs(prior_mean))*bias_capacity
              *math.atanh((1-abs(prior_mean))*bias_capacity/(2*A)))
    assert actual_work >= coarse
    print('Non-fair telegraph posterior construction verified.')

    negative_posterior = -.3653356841349783
    bias_slope = .5917517963592878
    errors = []
    for rare in (1e-3, 1e-4, 1e-5):
        high = (prior_mean-rare*negative_posterior)/(1-rare)
        law = ((rare, negative_posterior), (1-rare, high))
        v_bias = sum(w*abs(m-prior_mean) for w, m in law)
        learning = sum(w*(m-prior_mean)*(math.atanh(m)-math.atanh(prior_mean)) for w, m in law)
        work = learning+v_bias*math.atanh(v_bias/(2*A))
        improvement = rare*(-negative_posterior)
        errors.append(abs(improvement/work-bias_slope))
    assert errors[2] < errors[1] < errors[0] and errors[2] < 1e-4
    print('Biased-prior low-work classification slope checked.')

    for exponent in (1.1, 1.5, 2.0):
        score = branch*confidence**exponent
        recovered = (score/v)**(1/(exponent-1))
        assert abs(recovered-confidence) < 1e-12
        assert abs(v*(math.atanh(recovered)+math.atanh(v/(2*activity_budget)))-exact_bound) < 1e-12
        posterior = .3
        def bayes_loss(action):
            sign = (action > 0)-(action < 0)
            return (1+(exponent-1)*abs(action)**exponent
                    -exponent*posterior*sign*abs(action)**(exponent-1))
        assert abs(bayes_loss(posterior)-(1-posterior**exponent)) < 1e-12
        assert all(bayes_loss(j/100) >= bayes_loss(posterior)-1e-12 for j in range(-100, 101))
    print('Posterior-loss family checked for three exponents.')

    a = .25  # sqrt(C) for C = 0.0625
    target = a/(1-a*a)-math.atanh(a)
    lo, hi = 0., a
    for _ in range(80):
        z = (lo+hi)/2
        if math.atanh(z)+z/(1-z*z) < target:
            lo = z
        else:
            hi = z
    critical_activity = a/(lo+hi)
    assert 22.21 < critical_activity < 22.22
    print(f"direct-bit architecture threshold A/r≈{critical_activity:.6f} at C=0.0625")
    target = a/(.5*(1-a*a))-math.atanh(a)  # generalized loss, exponent 1.5
    lo, hi = 0., 1.
    for _ in range(80):
        z = (lo+hi)/2
        if math.atanh(z)+z/(1-z*z) < target:
            lo = z
        else:
            hi = z
    assert .910 < a/(lo+hi) < .912
    a_small = .001
    target = a_small/(.5*(1-a_small*a_small))-math.atanh(a_small)
    lo, hi = 0., 1.
    for _ in range(80):
        z = (lo+hi)/2
        if math.atanh(z)+z/(1-z*z) < target:
            lo = z
        else:
            hi = z
    assert abs(a_small/(lo+hi)-1) < 1e-5  # exponent 1.5: limiting A_crit/r = 1

    c, A = a*a, .4375
    def frontier(v):
        return v*(math.atanh(c/v)+math.atanh(v/(2*A)))
    lo, hi = c+1e-14, a
    for _ in range(100):
        left, right = (2*lo+hi)/3, (lo+2*hi)/3
        if frontier(left) < frontier(right):
            hi = right
        else:
            lo = left
    gated_work, direct_work = frontier((lo+hi)/2), frontier(a)
    assert .08466 < gated_work < .08467 and .13732 < direct_work < .13734
    print(f"at equal C and activity: gated b≈{gated_work:.6f}, bit b≈{direct_work:.6f}")

    # The MSE-optimal gate and classification-optimal bit use the same
    # modeled budgets but have opposite rankings under the two losses.
    gate_c, gate_v, bit_v = .0946355570433, .146418994817, .25
    gate_b = gate_v*(math.atanh(gate_c/gate_v)+math.atanh(gate_v/(2*A)))
    bit_b = bit_v*(math.atanh(bit_v)+math.atanh(bit_v/(2*A)))
    assert abs(gate_b-bit_b) < 1e-10
    assert gate_c > bit_v**2 and (1-gate_v)/2 > (1-bit_v)/2
    print(f"same budgets: gate MSE capacity≈{gate_c:.6f}, classification error≈{(1-gate_v)/2:.6f}; "
          f"bit MSE capacity={bit_v**2:.6f}, classification error={(1-bit_v)/2:.6f}")

    previous_score = 0.0
    for gamma_limit in (10., 100., 1000.):
        eta_limit = math.sqrt(1-1/gamma_limit**2)
        active_limit = binary_memory(gamma_limit, eta_limit, r=1.0)
        assert abs(.5*active_limit['activity']-.25) < 1e-10
        score = .5*active_limit['C']
        assert previous_score < score < .5
        previous_score = score
    print(f"activity-only gated sequence approaches C=0.5: C≈{previous_score:.6f}")

    # Rare passive gates make that mixture irreducible; their stationary
    # limit must agree with the prepared mixture, including gate activity.
    ell = math.atanh(eta)
    alpha = branch*(1-confidence*math.tanh(ell/2))/(2*(1-branch))
    errors = []
    for delta in (.01, .001, .0001):
        E = [[math.log(alpha), -ell*x, ell*x] for x in (1, -1)]
        rate = [[[0.0]*3 for _ in range(3)] for _ in range(2)]
        work = [[[0.0]*3 for _ in range(3)] for _ in range(2)]
        for i, x in enumerate((1, -1)):
            for j, m in ((1, 1), (2, -1)):
                rate[i][0][j] = delta*alpha*math.exp(ell*x*m/2)
                rate[i][j][0] = delta*math.exp(-ell*x*m/2)
                rate[i][j][3-j] = gamma*(1-eta*x*m)/2
        result = analyse(E, rate, work, r=1.0)
        check_chain(result)
        errors.append(max(abs(result['C']-target_c), abs(result['activity']-activity_budget),
                          abs(result['signal_work']-exact_bound)))
    assert errors[2] < errors[1] < errors[0] and errors[2] < 1e-4
    print(f"rare-gate irreducible approximation: max errors={errors}")

    res = eight_state()
    check_chain(res)
    assert abs(res['C'] - 0.018127547) < 1e-8
    assert abs(res['signal_work'] + res['extra_work'] - 0.925594842) < 1e-8
    b = res['heat'] / (res['r'] * res['theta'])
    print(f"eight-state sensor-memory: C={res['C']:.9f}, total work/(r theta)={b:.6f}, "
          f"l/r={res['learning']/res['r']:.6f}, F(C)={F(res['C']):.6f}, efficiency={F(res['C'])/b:.4f}")

    for eta in (.5, .95):
        C, learn, b = rc_gamma_equal_r(eta)
        C2, learn2, _ = rc_gamma_equal_r(eta, 300, 600)
        assert abs(C - C2) < 1e-7 and abs(learn - learn2) < 1e-7
        assert b > learn > F(C)
        mem = binary_memory(1, eta, 1.0)
        print(f"gamma=r, eta={eta}: b={b:.6f} | RC: l/r={learn:.6f}, F(C)={F(C):.6f}, C={C:.6f}"
              f" | memory: l/r={mem['learning']:.6f}, C={mem['C']:.6f} | bound F^-1(b)={F_inverse(b):.6f}")
    print("Quadrature refinement checked; no rigorous numerical error bound is claimed.")

    res = quiet_chain()
    check_chain(res)
    A, C = res['activity'], res['C']
    assert A <= 0.01 and C / A > 0.9 and C > 10 * (2 * A) ** 2
    print(f"quiet three-state chain: activity A={A:.5f}, C={C:.6f}, C/A={C/A:.3f}, "
          f"b={res['heat']:.4f}; direct-memory bound at this activity (2A/r)^2={(2*A)**2:.2e}")

    G, worst_lr, worst_strong, single = past_target_checks()
    print("retention frontier G(rh) (grid maximum):", {h: round(v, 6) for h, v in G.items()})
    print(f"past targets, random passive devices: max (C_h/b)/G at eps=1e-3 = {worst_lr:.6f}; "
          f"max C_h/(G F^-1(b)) at strong coupling = {worst_strong:.6f}; "
          f"single mode at gamma*: (C_h/b)/G = {single:.6f}")


if __name__ == "__main__":
    main()
