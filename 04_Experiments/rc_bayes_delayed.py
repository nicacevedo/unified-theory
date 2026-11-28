#!/usr/bin/env python3
"""Finite-volume approximation of delayed-target RC posterior, gamma=r=1."""
import math
import runpy
from pathlib import Path


def density_at_horizon(n, h):
    # Four probability-mass arrays indexed by target sign and present input sign.
    dx = 2/n
    cells = [-1+(i+.5)*dx for i in range(n)]
    arrays = [[[0.]*n for _ in range(2)] for _ in range(2)]
    for i in range(n):
        a, b = -1+i*dx, -1+(i+1)*dx
        mass = (math.asin(b)-math.asin(a))/math.pi
        moment = (math.sqrt(max(0., 1-a*a))-math.sqrt(max(0., 1-b*b)))/math.pi
        for z in range(2):
            sign = 2*z-1
            # At time t-h, current input equals the delayed target.
            arrays[z][z][i] = (mass+sign*moment)/2
    if h == 0:
        return cells, arrays
    # Explicit upwind Markov approximation; max exit rate bounded by n+1/2.
    steps = math.ceil(2*h*(n+.5))
    dt = h/steps
    for _ in range(steps):
        nxt = [[[0.]*n for _ in range(2)] for _ in range(2)]
        for z in range(2):
            for x in range(2):
                sign = 2*x-1
                for i, y in enumerate(cells):
                    val = arrays[z][x][i]
                    # gamma=1, lambda=1/2. At boundary the outward flux is zero.
                    drift = (sign-y)/dx
                    move = abs(drift)*dt if 0 <= i+(1 if drift>0 else -1) < n else 0.
                    flip = .5*dt
                    nxt[z][x][i] += val*(1-move-flip)
                    nxt[z][1-x][i] += val*flip
                    if move:
                        nxt[z][x][i+(1 if drift>0 else -1)] += val*move
        arrays = nxt
    assert min(v for pair in arrays for row in pair for v in row) >= 0
    assert abs(sum(v for pair in arrays for row in pair for v in row)-1) < 1e-10
    return cells, arrays


def capacity(cells, arrays, eta, n_voltage=800):
    s = eta*math.atanh(eta)
    sigma = 1/math.sqrt(s)
    extent = 1+8*sigma
    dv = 2*extent/n_voltage
    sign_mass = [[sum(arrays[z][x][i] for x in range(2)) for i in range(len(cells))]
                 for z in range(2)]
    factor = dv/(sigma*math.sqrt(2*math.pi))
    total = mass = 0.
    for j in range(n_voltage):
        v = -extent+(j+.5)*dv
        w = [math.exp(-.5*((v-y)/sigma)**2) for y in cells]
        minus, plus = [sum(p*g for p, g in zip(row, w)) for row in sign_mass]
        den = minus+plus
        total += factor*(plus-minus)**2/den
        mass += factor*den
    return total, mass


def sign_capacity(cells, arrays, eta):
    sigma = 1/math.sqrt(eta*math.atanh(eta))
    # E[Z sign(Y+N)] = E[Z erf(Y/(sqrt(2)*sigma))].
    correlation = sum(
        sum(arrays[1][x][i]-arrays[0][x][i] for x in range(2))
        * math.erf(y/(math.sqrt(2)*sigma))
        for i, y in enumerate(cells)
    )
    return correlation*correlation


def main():
    current = runpy.run_path(str(Path(__file__).with_name("rc_bayes_current.py")))
    cells, initial = density_at_horizon(400, 0.)
    for eta in (.5, .95):
        actual, _ = capacity(cells, initial, eta)
        reference, _, _, _ = current["capacity"](eta, 300, 600)
        assert abs(actual-reference) < 5e-5
    print("Initial-state result agrees with independent h=0 quadrature within 5e-5.")
    print("h=1, gamma=r=1; midpoint-voltage quadrature, upwind approximation")
    for n in (100, 200, 400, 800):
        cells, arrays = density_at_horizon(n, 1.)
        print(f"cells={n}: ", end="")
        for eta in (.5, .95):
            c, mass = capacity(cells, arrays, eta)
            assert abs(mass-1) < 1e-9
            sign = sign_capacity(cells, arrays, eta)
            assert c + 1e-10 >= sign
            print(f"eta={eta:.2f}: RC Bayes≈{c:.9f}, sign≈{sign:.9f}; ", end="")
        print()
    print("Refinement is a diagnostic, not a certified numerical error bound.")


if __name__ == "__main__":
    main()
