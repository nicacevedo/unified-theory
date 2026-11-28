#!/usr/bin/env python3
"""Numerical ideal tracking frontier; work and activity are dimensionless.

This evaluates the analytical finite-state stationary model in
03_Theory/Thermodynamic tracking bound.md. It is not a device simulator,
certified optimizer, or complete physical energy calculation.
"""
import argparse
import math


def objective(capacity, confidence, activity):
    """Minimum ideal work at fixed C, v=E|m|, and A/r."""
    if capacity >= confidence or confidence >= 2*activity:
        return math.inf
    return confidence*(math.atanh(capacity/confidence)
                       + math.atanh(confidence/(2*activity)))


def optimal_confidence(capacity, activity):
    """Unique minimizer in v; capacity and activity must be positive."""
    lower = capacity
    upper = min(math.sqrt(capacity), 2*activity)
    if not lower < upper:
        raise ValueError("capacity is outside the finite-work feasible range")

    def derivative(v):
        a, z = capacity/v, v/(2*activity)
        if a >= 1:
            return -math.inf
        if z >= 1:
            return math.inf
        return (math.atanh(a)-a/(1-a*a)
                + math.atanh(z)+z/(1-z*z))

    if upper == math.sqrt(capacity) and upper < 2*activity and derivative(upper) <= 0:
        return upper
    for _ in range(160):
        middle = (lower+upper)/2
        if middle == lower or middle == upper:
            break
        if derivative(middle) < 0:
            lower = middle
        else:
            upper = middle
    return (lower+upper)/2


def mse_frontier(work, activity):
    """Capacity, posterior magnitude mean and gated-bit parameters."""
    if work <= 0 or activity <= 0:
        raise ValueError("work and activity must be strictly positive")
    low, high = 0.0, min(1.0, 2*activity)
    for _ in range(160):
        c = (low+high)/2
        if c == low or c == high:
            break
        v = optimal_confidence(c, activity)
        if objective(c, v, activity) <= work:
            low = c
        else:
            high = c
    c = low
    if c == 0:
        raise ArithmeticError("budget is below floating-point resolution")
    v = optimal_confidence(c, activity)
    actual = objective(c, v, activity)
    if not math.isfinite(actual) or abs(work-actual) > max(1e-10, 1e-7*work):
        raise ArithmeticError("frontier is too close to a floating-point boundary")
    p, a = v*v/c, c/v
    gamma_over_r = (2*activity/p+a*a)/(1-a*a)
    q = gamma_over_r/(1+gamma_over_r)
    eta = a/q
    if not (0 < p <= 1+1e-12 and 0 < eta < 1 and math.isfinite(gamma_over_r)):
        raise ArithmeticError("construction is too close to a floating-point boundary")
    return c, v, p, gamma_over_r, eta


def classification_frontier(work, activity):
    """Optimal posterior magnitude and corresponding error probability."""
    low, high = 0.0, min(1.0, 2*activity)
    for _ in range(160):
        v = (low+high)/2
        if v == low or v == high:
            break
        cost = (math.inf if v >= 1 or v >= 2*activity else
                v*(math.atanh(v)+math.atanh(v/(2*activity))))
        if cost <= work:
            low = v
        else:
            high = v
    actual = low*(math.atanh(low)+math.atanh(low/(2*activity))) if low else 0.0
    if abs(work-actual) > max(1e-10, 1e-7*work):
        raise ArithmeticError("classification frontier is too close to a floating-point boundary")
    return low, (1-low)/2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work', type=float, required=True, help='modeled work rate W/(r k_B T)')
    parser.add_argument('--activity', type=float, required=True, help='resolved activity A/r')
    args = parser.parse_args()
    if not math.isfinite(args.work) or not math.isfinite(args.activity):
        parser.error('budgets must be finite')
    if args.work < 0 or args.activity < 0:
        parser.error('budgets must be nonnegative')
    if args.work == 0 or args.activity == 0:
        print('MSE optimum: capacity=0, error=1; classification error=0.5')
        print('Stationary ideal model; no informative tracking is feasible at zero budget.')
        return
    try:
        c, v, p, gamma, eta = mse_frontier(args.work, args.activity)
        v_class, error = classification_frontier(args.work, args.activity)
    except (ValueError, ArithmeticError) as exc:
        parser.error(f'numerical range failure: {exc}')
    print(f'MSE optimum: capacity={c:.9g}, error={1-c:.9g}, mean |posterior|={v:.9g}')
    print(f'Gated construction: active fraction={p:.9g}, gamma/r={gamma:.9g}, eta={eta:.9g}')
    print(f'Classification optimum: mean |posterior|={v_class:.9g}, error={error:.9g}')
    print('Stationary ideal model; gated points may require preparation or slow mixing.')


if __name__ == '__main__':
    main()
