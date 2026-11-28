#!/usr/bin/env python3
"""Effect of an independently flipped retained molecular snapshot."""
import math
import runpy
from fractions import Fraction as F
from pathlib import Path

here = Path(__file__).parent
sensor = runpy.run_path(str(here / "molecular_stationary.py"))
history = runpy.run_path(str(here / "molecular_history.py"))


def capacity(error, lag=1.):
    if not 0 <= error <= 1:
        raise ValueError("error must be a probability")
    pi = [float(x) for x in sensor["stationary"](1, F(1), F(1), F(1, 2), F(1), F(1))]
    transition = history["transition"](lag)
    # joint[retained bit][current molecule][current input sign]
    joint = [[[0., 0.] for _ in range(2)] for _ in range(2)]
    for old in range(4):
        for now in range(4):
            weight = pi[old] * transition[old][now]
            for retained in range(2):
                flip = error if retained != old % 2 else 1 - error
                joint[retained][now % 2][now // 2] += weight * flip
    return sum((v[1] - v[0]) ** 2 / sum(v)
               for row in joint for v in row if sum(v) > 0)


def main():
    last = None
    print("flip probability    capacity        gain over current only")
    for e in (0., .1, .25, .5):
        c = capacity(e)
        assert c >= 1 / 60 - 1e-12
        if last is not None:
            assert c <= last + 1e-12
        assert abs(c - capacity(1 - e)) < 1e-12
        print(f"{e:4.2f}                {c:.9f}     {c - 1 / 60:.9f}")
        last = c
    assert abs(last - 1 / 60) < 1e-12
    print("\nSymmetric memory: flip rate 0.2 per time unit")
    print("hold time    flip probability    capacity       gain")
    for h in (.1, .5, 1., 2.):
        e = -math.expm1(-.4 * h) / 2
        c = capacity(e, h)
        print(f"{h:4.1f}         {e:.9f}       {c:.9f}    {c - 1 / 60:.9f}")


if __name__ == "__main__":
    main()
