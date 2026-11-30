"""Review checks for S6-S7 (review of 5e3e44e, 29 Nov 2026).

1. Tight H/P work-only lower certificate at d=(1/4,1/4,1/4):  w_H >= 350507/400000 = 0.8762675
   for every S4 hybrid and every visible prepared mixture, with unlimited activity.
   Same method as certify_hybrid.static_support (exact integer Bernstein subdivision), with
   multipliers taken from the exact P portfolio optimum and atanh series truncated at N=20.
2. Negative control: the same certifier refutes a bound above the P optimum (0.8766275).
3. Rational static P witness: work-only H/P infimum < 0.8764 (approached by g -> infinity).
4. Rational finite-rate P witness at alpha <= 20 realized by S4-type direct bits (inactive bits
   included as zero-alignment noise): all demands met and w < 0.907, improving the 0.922 mixture.
Only exact rational/integer arithmetic enters assertions. Python 3.9+, SymPy, NumPy.
"""
from fractions import Fraction as Fr
from math import comb, lcm
import numpy as np
import sympy as s


def bernstein_certify(lam, mu, m, N, max_depth=40):
    """Return (True, leaves) if
       (P_N(x)+P_N(y)+2P_N(z)-m)(1-xyz) - lam(x+y+yz+xz-4xyz) - mu(z+xy-2xyz) >= 0 on [0,1]^3,
       (False, path) if a box-corner value (exact polynomial value) is negative."""
    x, y, z = s.symbols('x y z'); U = x*y*z; n = N+1
    p = lambda t: sum(t**j/s.Integer(2*j-1) for j in range(1, N+1))
    R = lambda q: s.Rational(q.numerator, q.denominator)
    poly = s.Poly((p(x)+p(y)+2*p(z)-R(m))*(1-U) - R(lam)*(x+y+y*z+x*z-4*U)
                  - R(mu)*(z+x*y-2*U), x, y, z)
    terms = poly.terms(); den = lcm(*(int(c.q) for _, c in terms))
    B = lcm(*(comb(n, i) for i in range(n+1)))
    c = np.empty((n+1,)*3, dtype=object); c[...] = 0
    for (i, j, k), v in terms: c[i, j, k] = int(v*den)
    T = np.array([[comb(i, j)*(B//comb(n, j)) if i >= j else 0 for j in range(n+1)]
                  for i in range(n+1)], dtype=object)
    for ax in range(3):
        v = np.moveaxis(c, ax, 0); v = (T @ v.reshape(n+1, -1)).reshape(v.shape)
        c = np.moveaxis(v, 0, ax)

    def split(c, ax):
        v = np.moveaxis(c, ax, 0); left = np.empty_like(v); right = np.empty_like(v)
        left[0] = v[0]*2**n; right[n] = v[n]*2**n
        for j in range(1, n+1):
            v = v[:-1]+v[1:]; left[j] = v[0]*2**(n-j); right[n-j] = v[-1]*2**(n-j)
        return np.moveaxis(left, 0, ax), np.moveaxis(right, 0, ax)

    stack = [(c, '')]; leaves = []
    while stack:
        v, path = stack.pop()
        if min(v.flat) >= 0:
            leaves.append(path); continue
        corners = v[np.ix_([0, -1], [0, -1], [0, -1])]
        if min(corners.flat) < 0:
            return False, path
        assert len(path) < max_depth, 'unresolved box'
        a, b = split(v, len(path) % 3); stack.extend(((a, path+'0'), (b, path+'1')))
    return True, leaves


def atanh_upper(x, N=60):
    assert 0 <= x < 1
    return sum((x**(2*j+1)/Fr(2*j+1) for j in range(N)), Fr(0)) + x**(2*N+1)/(Fr(2*N+1)*(1-x*x))


def tight_certificate():
    lam, mu, m = Fr(67589, 100000), Fr(221873, 100000), Fr(-409, 25000)
    ok, leaves = bernstein_certify(lam, mu, m, 20)
    assert ok
    val = 2*lam/4 + mu/4 + m
    assert val == Fr(350507, 400000)
    print('Tight H/P certificate: w_H >=', val, '=', float(val), '; leaves', len(leaves),
          'max depth', max(map(len, leaves)))
    bad, path = bernstein_certify(lam, mu, Fr(-16, 1000), 20)
    assert not bad
    print('Negative control: bound', float(2*lam/4+mu/4+Fr(-16, 1000)), 'refuted at box', path)


def static_portfolio_witness():
    # theta*(local atom, confidences a,a) + (1-theta)*(parity atom, confidence t); u=a^2, v=t^2.
    a, t, th = Fr(8055, 10000), Fr(378, 1000), Fr(38531, 100000)
    C1 = th*a*a; C12 = th*a**4 + (1-th)*t*t
    w = th*2*a*atanh_upper(a) + (1-th)*2*t*atanh_upper(t)
    assert C1 >= Fr(1, 4) and C12 >= Fr(1, 4) and w < Fr(8764, 10000)
    print('Static P witness: C1=C2=%.7f C12=%.7f, work-only w < 0.8764 (value %.7f)'
          % (C1, C12, w))


def direct_bit(conf, q, k):
    """S4 direct bit with confidence conf for a character decaying at rate k (units r),
       allocation parameter q. Returns (eta, g, conf_check, activity, work_upper)."""
    eta = (conf+q)/(1+conf*q); g = k*conf/(eta-conf)
    c = eta*g/(g+k); assert c == conf
    return eta, g, g*(1-eta*c)/2, k*c*atanh_upper(eta)


def finite_portfolio_witness():
    a, t, th = Fr(41, 50), Fr(181, 500), Fr(372, 1000)
    ED = th*2*a + (1-th)*2*t; q = ED/(2*Fr(1999, 100))
    _, g1, act1, w1 = direct_bit(a, q, 1)
    _, g3, act3, w3 = direct_bit(t, q, 2)
    idle = Fr(1, 100)/2            # inactive zero-alignment bit at rate r/100
    C1 = th*a*a; C12 = th*a**4 + (1-th)*t*t
    alpha = th*(2*act1 + idle) + (1-th)*(act3 + 2*idle)
    w = th*2*w1 + (1-th)*w3
    assert C1 > Fr(1, 4) and C12 > Fr(1, 4) and alpha <= 20 and w < Fr(907, 1000)
    print('Finite P witness: C1=C2=%.6f C12=%.6f alpha=%.6f w<0.907 (value %.6f); rates g=%.3f, %.3f'
          % (C1, C12, alpha, w, g1, g3))


if __name__ == '__main__':
    tight_certificate(); static_portfolio_witness(); finite_portfolio_witness()
