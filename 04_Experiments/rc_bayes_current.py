#!/usr/bin/env python3
"""Stationary Bayes decoder for the RC telegraph benchmark at gamma=r."""
import math


def capacity(eta, n_angle, n_voltage, cutoff=8.):
    # Equal ideal-work comparison: s=A²C/(kBT)=eta*atanh(eta).
    s = eta * math.atanh(eta)
    sigma = 1 / math.sqrt(s)
    # For lambda/gamma=1/2, the filtered signal has the arcsine law.
    signal = [math.cos(math.pi * (i + .5) / n_angle) for i in range(n_angle)]
    extent = 1 + cutoff * sigma
    dv = 2 * extent / n_voltage
    normalizer = dv / (n_angle * sigma * math.sqrt(2 * math.pi))
    total, mass = 0., 0.
    for j in range(n_voltage):
        v = -extent + (j + .5) * dv
        weights = [math.exp(-.5 * ((v - x) / sigma)**2) for x in signal]
        den = sum(weights)
        num = sum(w*x for w, x in zip(weights, signal))
        mass += normalizer * den
        total += normalizer * num*num/den
    linear = .25 / (.5 + 1/s)
    memory = .25 * eta*eta
    return total, linear, memory, mass


def main():
    for eta in (.5, .95):
        coarse = capacity(eta, 300, 600)
        fine = capacity(eta, 600, 1200)
        assert abs(coarse[0]-fine[0]) < 1e-7
        assert abs(1-fine[3]) < 1e-10
        assert fine[0] + 1e-12 >= fine[1]
        # Independent numerical sanity check of the all-rate information bound.
        q = .5
        b = q * eta * math.atanh(eta)
        root_capacity = math.sqrt(fine[0])
        affinity = root_capacity * math.atanh(root_capacity)
        assert affinity <= 2 * b * q / (1 + q) + 1e-10
        print(f"eta={eta:.2f}: RC affine={fine[1]:.9f}, RC Bayes≈{fine[0]:.9f}, "
              f"memory Bayes={fine[2]:.9f}, captured mass≈{fine[3]:.12f}")
    print("Midpoint refinement checked; no rigorous quadrature error bound claimed.")


if __name__ == "__main__":
    main()
