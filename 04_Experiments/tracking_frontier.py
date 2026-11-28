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
        if a < .01:
            # Avoid cancellation of two O(a) terms when their difference is O(a³).
            a2 = a*a
            first = -a*a2*(2/3+a2*(4/5+a2*(6/7+a2*(8/9))))
        else:
            first = math.atanh(a)-a/(1-a*a)
        return first + math.atanh(z)+z/(1-z*z)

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
    low, high = 0.0, min(1.0, 2*activity, work)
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
    if not math.isfinite(actual) or abs(work-actual) > max(1e-300, 1e-7*work):
        raise ArithmeticError("frontier is too close to a floating-point boundary")
    p, a = v*v/c, c/v
    if 1 < p <= 1+1e-12:
        p = 1.0  # Endpoint roundoff; validate the reconstructed budgets below.
    gamma_over_r = (2*activity/p+a*a)/(1-a*a)
    q = gamma_over_r/(1+gamma_over_r)
    eta = a/q
    if not (0 < p <= 1+1e-12 and 0 < eta < 1 and math.isfinite(gamma_over_r)):
        raise ArithmeticError("construction is too close to a floating-point boundary")
    reconstructed_work = p*q*eta*math.atanh(eta)
    # Avoid subtracting nearly equal values when eta and q approach one.
    reconstructed_activity = (p*gamma_over_r/2
                              * ((1-eta)*(1+eta)+eta*eta/(1+gamma_over_r)))
    if (abs(reconstructed_work-work) > max(1e-300, 1e-7*work)
            or abs(reconstructed_activity-activity) > max(1e-300, 1e-7*activity)):
        raise ArithmeticError("reconstructed design loses precision near the boundary")
    return c, v, p, gamma_over_r, eta


def classification_frontier(work, activity):
    """Optimal posterior magnitude and corresponding error probability."""
    low, high = 0.0, min(1.0, 2*activity, math.sqrt(work))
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
    if abs(work-actual) > max(1e-300, 1e-7*work):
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
    if args.work < 1e-100 or args.activity < 1e-100:
        parser.error('positive budgets below 1e-100 are outside the numerical range')
    try:
        c, v, p, gamma, eta = mse_frontier(args.work, args.activity)
        v_class, error = classification_frontier(args.work, args.activity)
    except (ValueError, ArithmeticError) as exc:
        parser.error(f'numerical range failure: {exc}')
    print(f'MSE optimum: capacity={c:.17g}, error={1-c:.17g}, mean |posterior|={v:.17g}')
    print(f'Boundary design estimate: active fraction={p:.17g}, gamma/r={gamma:.17g}, eta={eta:.17g}')
    print(f'Classification optimum: mean |posterior|={v_class:.17g}, error={error:.17g}')
    print('Floating-point estimates, not certified feasible witnesses; gated points may require slow mixing.')


if __name__ == '__main__':
    main()
