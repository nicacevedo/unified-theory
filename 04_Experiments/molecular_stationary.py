#!/usr/bin/env python3
"""Exact stationary master equation for the bounded-input sensor; stdlib only."""

from fractions import Fraction as F


def solve(a, b):
    """Gauss-Jordan elimination in rational arithmetic."""
    a = [row[:] + [v] for row, v in zip(a, b)]
    n = len(a)
    for col in range(n):
        pivot = next((i for i in range(col, n) if a[i][col]), None)
        if pivot is None:
            raise ValueError("singular stationary system")
        a[col], a[pivot] = a[pivot], a[col]
        value = a[col][col]
        a[col] = [x / value for x in a[col]]
        for i in range(n):
            if i != col:
                value = a[i][col]
                a[i] = [x - value * y for x, y in zip(a[i], a[col])]
    return [row[-1] for row in a]


def stationary(n, alpha, beta, coupling, amplitude, rate):
    if n < 1 or min(beta, rate, amplitude) <= 0 or alpha <= abs(coupling) * amplitude:
        raise ValueError("parameters must give positive rates and n >= 1")
    size = 2 * (n + 1)
    q = [[F(0) for _ in range(size)] for _ in range(size)]

    def index(sign, count):
        return sign * (n + 1) + count

    for sign in (0, 1):
        u = amplitude if sign else -amplitude
        for k in range(n + 1):
            src = index(sign, k)
            jumps = [(index(1 - sign, k), rate)]
            if k < n:
                jumps.append((index(sign, k + 1), (n - k) * (alpha + coupling * u)))
            if k:
                jumps.append((index(sign, k - 1), k * beta))
            for dest, intensity in jumps:
                q[src][dest] += intensity
                q[src][src] -= intensity
    equations = [[q[j][i] for j in range(size)] for i in range(size)]
    equations[-1] = [F(1)] * size
    probability = solve(equations, [F(0)] * (size - 1) + [F(1)])
    assert min(probability) >= 0 and sum(probability) == 1
    assert all(sum(probability[i] * q[i][j] for i in range(size)) == 0 for j in range(size))
    return probability


def capacities(n, p, amplitude):
    low, high = p[:n + 1], p[n + 1:]
    probs = [low[k] + high[k] for k in range(n + 1)]
    mean = sum(probs[k] * F(k, n) for k in range(n + 1))
    variance = sum(probs[k] * (F(k, n) - mean) ** 2 for k in range(n + 1))
    cov = sum(amplitude * (high[k] - low[k]) * F(k, n) for k in range(n + 1))
    linear = cov * cov / (amplitude * amplitude * variance)
    bayes = sum((high[k] - low[k]) ** 2 / probs[k] for k in range(n + 1))
    return mean, cov, variance, linear, bayes


def main():
    print("N   linear capacity   optimal current-state capacity   difference")
    for n in (1, 2, 5, 10):
        p = stationary(n, F(1), F(1), F(1, 2), F(1), F(1))
        mean, cov, variance, linear, bayes = capacities(n, p, F(1))
        expected_linear = F(23 * n, 47 * n + 1333)
        assert (mean, cov, linear) == (F(15, 31), F(2, 31), expected_linear)
        assert linear <= bayes <= 1
        print(f"{n:<3} {float(linear):.9f}         {float(bayes):.9f}                    {float(bayes-linear):.9f}")
    print("All stationary equations and analytic linear results verified exactly.")
    print("\nN=5 parameter examples: coupling, input rate, linear, optimal, gap")
    for coupling, rate in ((F(1, 2), F(1)), (F(9, 10), F(1, 10))):
        p = stationary(5, F(1), F(1), coupling, F(1), rate)
        _, _, _, linear, bayes = capacities(5, p, F(1))
        assert linear <= bayes <= 1
        print(f"{float(coupling):.1f}  {float(rate):.1f}  {float(linear):.9f}  {float(bayes):.9f}  {float(bayes-linear):.9f}")


if __name__ == "__main__":
    main()
