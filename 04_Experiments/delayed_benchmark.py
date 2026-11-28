#!/usr/bin/env python3
"""Independent checks of the delayed RC/binary-memory benchmark."""
import math
import runpy
from fractions import Fraction as F
from pathlib import Path

solve = runpy.run_path(str(Path(__file__).with_name("molecular_stationary.py")))["solve"]


def kernel(gamma, r, h):
    if gamma == r:
        return math.exp(-gamma*h) * (gamma*h + .5)
    return gamma * ((math.exp(-r*h)-math.exp(-gamma*h))/(gamma-r)
                    + math.exp(-gamma*h)/(gamma+r))


def quadrature(gamma, r, h):
    # Midpoint quadrature of the original convolution; omitted tail < exp(-40).
    end = h + 40/min(gamma, r)
    n = 80000
    ds = end/n
    return sum(gamma * math.exp(-gamma*(i+.5)*ds-r*abs(h-(i+.5)*ds))
               for i in range(n))*ds


def stationary_correlation(gamma, r, eta):
    # States (X,M) = (-1,-1),(-1,+1),(+1,-1),(+1,+1).
    states = [(x, m) for x in (-1, 1) for m in (-1, 1)]
    lookup = {s: i for i, s in enumerate(states)}
    q = [[F(0) for _ in states] for _ in states]
    for i, (x, m) in enumerate(states):
        for nxt, rate in (((-x, m), r/2), ((x, -m), gamma*(1-eta*m*x)/2)):
            q[i][lookup[nxt]] += rate
            q[i][i] -= rate
    a = [[q[j][i] for j in range(4)] for i in range(4)]
    a[-1] = [F(1)]*4
    pi = solve(a, [F(0)]*3+[F(1)])
    assert all(sum(pi[i]*q[i][j] for i in range(4)) == 0 for j in range(4))
    corr = sum(pi[i]*x*m for i, (x, m) in enumerate(states))
    flips = sum(pi[i]*gamma*(1-eta*m*x)/2 for i, (x, m) in enumerate(states))
    assert flips == gamma*(1-eta*eta*gamma/(gamma+r))/2
    sigma = 0.
    for i in range(4):
        for j in range(i+1, 4):
            forward, reverse = pi[i]*q[i][j], pi[j]*q[j][i]
            if forward and reverse:
                sigma += float(forward-reverse)*math.log(float(forward/reverse))
    expected = float(r*eta*gamma/(gamma+r))*math.atanh(float(eta))
    assert abs(sigma-expected) < 1e-12
    return corr


def main():
    for gamma, r, h in ((1., 1., 0.), (1., 1., .7), (2., 1., .7), (.5, 2., 1.)):
        exact = kernel(gamma, r, h)
        numeric = quadrature(gamma, r, h)
        assert abs(exact-numeric) < 2e-6
        print(f"gamma={gamma:g}, r={r:g}, h={h:g}: kernel={exact:.9f}, quadrature={numeric:.9f}")
    assert stationary_correlation(F(1), F(1), F(1, 2)) == F(1, 4)
    print("Four-state stationary correlation, flip rate and ideal entropy rate checked.")
    for eta in (.5, .95):
        q = .5
        s = eta*math.atanh(eta)
        work = .5*s
        rc = .25/(q+1/s)
        mem = .25*eta*eta
        print(f"eta={eta:.2f}: equal modeled work={work:.9f}, RC={rc:.9f}, memory={mem:.9f}")
    assert .25/(.5+1/(.5*math.atanh(.5))) < .25*.5**2
    assert .25/(.5+1/(.95*math.atanh(.95))) > .25*.95**2
    eta_min = math.sqrt(.2)
    required_work = .5*eta_min*math.atanh(eta_min)
    assert required_work > .10 and required_work < .11
    assert abs((1-eta_min*eta_min*.5)/2-.45) < 1e-12
    print(f"Joint constraint example: minimum eta={eta_min:.9f}, work/theta={required_work:.9f}")
    scores = {}
    for gamma in (.2, 2.):
        q = gamma/(gamma+1)
        s = .14/(gamma*(1-q))
        lo, hi = 0., 1.-1e-15
        for _ in range(80):
            mid = (lo+hi)/2
            if mid*math.atanh(mid) < s:
                lo = mid
            else:
                hi = mid
        eta = (lo+hi)/2
        scores[gamma] = [(kernel(gamma, 1., h)**2/(q+1/s),
                          eta*eta*kernel(gamma, 1., h)**2) for h in (0., 3.)]
        print(f"gamma={gamma:g}, eta={eta:.9f}: RC/M at h=0 {scores[gamma][0]}, h=3 {scores[gamma][1]}")
    assert all(scores[2.][0][i] > scores[.2][0][i] and
               scores[.2][1][i] > scores[2.][1][i] for i in (0, 1))

    def memory_at(gamma):
        q = gamma/(gamma+1.)
        budget = .14/q
        lo, hi = 0., 1.-1e-15
        for _ in range(80):
            eta = (lo+hi)/2
            if eta*math.atanh(eta) < budget:
                lo = eta
            else:
                hi = eta
        eta = (lo+hi)/2
        return eta, gamma*(1-q*eta*eta)/2, (eta*q)**2

    lo, hi = .2, 2.
    for _ in range(80):
        gamma = (lo+hi)/2
        if memory_at(gamma)[1] < .2:
            lo = gamma
        else:
            hi = gamma
    gamma = (lo+hi)/2
    eta, flips, capacity0 = memory_at(gamma)
    assert abs(flips-.2) < 1e-12
    print(f"work and flip budgets: gamma={gamma:.9f}, eta={eta:.9f}, capacity={capacity0:.9f}")

    # A single RC realization exceeds a rate-independent upper bound on the
    # delayed score of every direct binary-memory realization in the model.
    h, gamma, b = 10., .05, 3.
    q = gamma/(gamma+1.)
    s = b/q
    f = kernel(gamma, 1., h)
    assert abs(f-quadrature(gamma, 1., h)) < 2e-6
    rc_capacity = f*f/(q+1/s)
    memory_bound = (math.exp(-h/2)+4/(math.e*h))**2
    assert rc_capacity > memory_bound
    print(f"delayed task: RC affine={rc_capacity:.9f}, "
          f"all direct-memory upper bound={memory_bound:.9f}")

    # Many weak, conditionally independent bit memories at fixed modeled work.
    q, f, scale = .5, .5, 1.
    limiting_rc = f*f/(q+1/scale)
    scores = []
    for n in (1, 10, 100, 1000):
        lo, hi = 0., 1.-1e-15
        for _ in range(80):
            eta = (lo+hi)/2
            if n*eta*math.atanh(eta) < scale:
                lo = eta
            else:
                hi = eta
        eta = (lo+hi)/2
        score = n*eta*eta*f*f/(1+(n-1)*eta*eta*q)
        scores.append(score)
        assert abs(n*eta*math.atanh(eta)-scale) < 1e-12
    assert abs(scores[-1]-limiting_rc) < 2e-5
    print(f"memory-array affine scores={scores}; RC limit={limiting_rc:.9f}")


if __name__ == "__main__":
    main()
