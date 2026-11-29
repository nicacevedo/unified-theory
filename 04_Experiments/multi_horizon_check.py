"""Multi-horizon capability per unit work: one timescale versus two.

Checks the claims in 03_Theory/Multi-horizon capability.md (r = theta = 1):

1. Weak coupling. Per unit work, the achievable (C_0, C_h) of passive devices is
   the convex hull of the single-mode curve g(gamma) = (q, f_h^2/q). For h = 3,
   the requirement direction (0.996, 0.087) needs about 1.53 times more work
   from the best single mode on this grid than from a two-mode combination
   (a finer independent computation gives a maximum of about 1.515).
2. Finite coupling. Exact two-bit devices (a fast and a slow direct bit
   observing the same telegraph signal) meet requirements C_0 >= 0.80 b0 and
   C_3 >= 0.0702 b0 with much less work than the best single direct bit; and
   the requirement C_0 >= 0.8, C_3 >= 0.05, which no single direct bit meets at
   any work, is met by two bits at finite work.

Standard library only; floating point; parameter values were found by scratch
hill-climbing and are not certified optima. Runs in a few seconds.
"""
import math

from retention_jeffreys_check import delayed_stats, generator, heat_rate, f_h

H = 3.0


def single_mode_point(g, h):
    q = g / (g + 1.0)
    return (q, f_h(g, h) ** 2 / q)


def weak_coupling_ratio(direction, h, n=281):
    gs = [math.exp(-6 + 14 * k / (n - 1)) for k in range(n)]
    P = [single_mode_point(g, h) for g in gs]
    single = min(max(d / p for d, p in zip(direction, pk)) for pk in P)
    best = single
    for i in range(n):
        for j in range(i + 1, n):
            a, b = P[i], P[j]
            det = a[0] * b[1] - a[1] * b[0]
            if abs(det) < 1e-15:
                continue
            w1 = (direction[0] * b[1] - direction[1] * b[0]) / det
            w2 = (a[0] * direction[1] - a[1] * direction[0]) / det
            if w1 >= 0 and w2 >= 0:
                best = min(best, w1 + w2)
    return single / best


def bits_device(params):
    n = len(params)
    N = 2 ** n
    rates = {}
    for x, xs in ((0, 1), (1, -1)):
        for s in range(N):
            for i, (g, e) in enumerate(params):
                si = 1 if (s >> i) & 1 == 0 else -1
                rates[(x, s, s ^ (1 << i))] = g * (1 - e * si * xs) / 2
    return rates, N


def evaluate(params):
    rates, N = bits_device(params)
    Q = generator(rates, N)
    p, _, C0 = delayed_stats(Q, N, 0.0)
    _, _, Ch = delayed_stats(Q, N, H)
    return C0, Ch, heat_rate(rates, p, N)


def min_work_single_bit(alpha, beta):
    """Exact for a single direct bit: C_0 = eta^2 q^2, C_h = eta^2 f_h^2, b = q eta atanh eta."""
    best = math.inf
    for k in range(-300, 601):
        g = math.exp(k / 100)
        q = g / (g + 1)
        e2 = max(alpha / q ** 2, beta / f_h(g, H) ** 2)
        if e2 < 1:
            e = math.sqrt(e2)
            best = min(best, q * e * math.atanh(e))
    return best


def main():
    r = weak_coupling_ratio((0.996, 0.087), H)
    print(f"weak coupling, h = 3: single-mode / two-mode work ratio = {r:.3f}")
    assert r > 1.4

    designs = {  # b0: [(gamma, |eta|), (gamma, |eta|)] from scratch hill-climbing
        0.02: [(327.856, 0.123), (0.308, 0.155)],
        0.10: [(907.814, 0.275), (0.261, 0.358)],
        0.30: [(824.925, 0.48), (0.299, 0.59)],
    }
    for b0, params in designs.items():
        alpha, beta = 0.80 * b0, 0.0702 * b0
        C0, Ch, b = evaluate(params)
        single = min_work_single_bit(alpha, beta)
        ok = C0 >= alpha * 0.999 and Ch >= beta * 0.999
        print(f"b0 = {b0:4.2f}: two bits C0 = {C0:.4f}, C3 = {Ch:.5f}, b = {b:.4f}; "
              f"best single bit b = {single:.4f}; ratio = {single / b:.2f}; meets requirement: {ok}")
        assert ok and single > b

    # Qualitative separation: C_0 >= 0.8 and C_3 >= 0.05.
    # One bit: C_0 = eta^2 q^2 >= 0.8 forces q^2 > 0.8 (gamma > 8.47), where f_3^2 < 0.0033 < 0.05.
    alpha, beta = 0.80, 0.05
    print("single direct bit meets (0.80, 0.05) at any work:", min_work_single_bit(alpha, beta) < math.inf)
    assert min_work_single_bit(alpha, beta) == math.inf
    print("max f_3^2 over gamma with q^2 >= 0.8:",
          round(max(f_h(math.exp(k / 100), H) ** 2 for k in range(214, 900)), 4))
    C0, Ch, b = evaluate([(200.0, 0.95), (0.3926, 0.95)])
    print(f"fast + slow bits: C0 = {C0:.4f}, C3 = {Ch:.4f}, finite b = {b:.3f}")
    assert C0 >= alpha and Ch >= beta

if __name__ == "__main__":
    main()
