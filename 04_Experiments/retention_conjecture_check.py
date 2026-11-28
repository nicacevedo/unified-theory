#!/usr/bin/env python3
"""Numerical check of a candidate retention-bound counterexample.

The projection lower bound is evaluated from exact moment ODEs with RK4;
the comparison frontier is searched on a finite grid. Neither is certified.
"""
import math


def moments(degree=9, steps=20000):
    """E[X_0 Y_1^k], stationary telegraph RC with r=gamma=1."""
    def equilibrium(k):
        return math.comb(k, k//2)/2**k if k % 2 == 0 else 0.0

    n = degree + 1
    state = [equilibrium(k+1) for k in range(n)] + [equilibrium(k) for k in range(n)]

    def derivative(v):
        a, b = v[:n], v[n:]
        return ([0.0] + [k*(b[k-1]-a[k]) for k in range(1, n)]
                + [-b[0]] + [k*a[k-1]-(k+1)*b[k] for k in range(1, n)])

    def add(a, b, scale):
        return [x+scale*y for x, y in zip(a, b)]

    step = 1/steps
    for _ in range(steps):
        k1 = derivative(state)
        k2 = derivative(add(state, k1, step/2))
        k3 = derivative(add(state, k2, step/2))
        k4 = derivative(add(state, k3, step))
        state = [v+step*(a+2*b+2*c+d)/6
                 for v, a, b, c, d in zip(state, k1, k2, k3, k4)]
    return state[:n]


def projection(degree, steps):
    a = moments(degree, steps)
    t0, t1 = [1]+[0]*degree, [0, 1]+[0]*(degree-1)
    score = 0.0
    for k in range(1, degree+1):
        if k % 2:
            correlation = sum(x*y for x, y in zip(t1, a))
            score += 2*correlation**2  # arcsine-law orthogonality
        t2 = [2*(t1[j-1] if j else 0)-t0[j] for j in range(degree+1)]
        t0, t1 = t1, t2
    return score


def kernel(gamma):
    if abs(gamma-1) < 1e-8:
        return 1.5/math.e
    return gamma*((math.exp(-1)-math.exp(-gamma))/(gamma-1)
                  + math.exp(-gamma)/(gamma+1))


def main():
    for steps in (5000, 10000, 20000):
        print(f"RK4 steps={steps}: degree-9 projection≈{projection(9, steps):.9f}")
    points = 100000
    values = []
    for i in range(points+1):
        gamma = 10**(-3+6*i/points)
        q = gamma/(1+gamma)
        values.append((kernel(gamma)**2/q, gamma))
    value, rate = max(values)
    print(f"grid maximum G(1)≈{value:.9f} at gamma/r≈{rate:.6f}")
    print("Numerical evidence only: neither the ODE errors nor the global maximum are certified.")


if __name__ == '__main__':
    main()
