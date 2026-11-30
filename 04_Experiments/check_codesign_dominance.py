"""Review check for S22 (commit 5b86f25): asymmetric relaxation is dominated once upstream
activity is a budget rather than an equality.

Claim (S22'): in the S22 class (fair input flipping at r/2, binary memory with fixed joint law
U=(1+a x z)/4, rates gamma_x=G+d x, compensated binary refresh readout at rate lambda, alignment
beta), for every feasible (G,d) with d!=0 the symmetric device

    G' = G - d^2/(G+lambda+r),  d'=0

is feasible (G'>m=a r/(1-a)), has the same exponential autocorrelation P, hence the same final
capacity, readout work and readout activity, and has strictly lower upstream work and activity.
Proof of the upstream inequality: 2 f(G') < f(G+d)+f(G-d), f(g)=log((g+a r/(1+a))/(g-m)),
reduces to a polynomial whose numerator, after a=p/(1+p), y=s^2 q/(1+q), s=G-m, has only
nonnegative coefficients in p,q,s,lambda>0 (checked exactly below; scale r=1 by homogeneity).
Python 3.9+, SymPy.
"""
import sympy as sp


def dominance_certificate():
    a, s, t, e, p, q = sp.symbols('a s t e p q', positive=True)
    r = 1
    m = a*r/(1-a); al = a*r/(1+a)
    G = m+s; y = s**2*t
    Gp = G - y/(G+e+r)
    # feasibility G'-m = s(1 - s t/(G+e+r)) > 0 since s t < s < G+e+r
    feas = sp.factor(sp.together(Gp-m))
    # P equality: lambda+G' == (C-y)/H0
    H0 = e+G+r; C = (e+G)*H0
    assert sp.simplify((e+Gp) - (C-y)/H0) == 0
    expr = ((G+al)**2-y)*(Gp-m)**2 - ((G-m)**2-y)*(Gp+al)**2
    num, den = sp.fraction(sp.together(sp.factor(expr)))
    num = sp.factor(num)
    core = sp.cancel(num/(4*a*s**2*t))
    sub = sp.together(core.subs({a: p/(1+p), t: q/(1+q)}))
    n2, d2 = sp.fraction(sub)
    co = sp.Poly(sp.expand(n2), p, q, s, e).coeffs()
    assert all(c >= 0 for c in co) and any(c > 0 for c in co)
    assert sp.factor(d2) == (p+1)**4*(q+1)
    print('Feasibility G\'-m =', feas)
    print('Dominance numerator: %d coefficients, all nonnegative; denominator' % len(co), sp.factor(den))


def example():
    # Author example r=1,a=1/2,G=3,lambda=2,beta=19/20, d=1 vs dominating symmetric device.
    a, r, G, lam, d = sp.Rational(1, 2), 1, 3, 2, 1
    Gp = G - sp.Rational(d*d)/(G+lam+r)
    m = a*r/(1-a)
    b = a*a*lam/(lam+r); N = lam+b*(r-lam)
    P = lambda G, y: b + N*(lam+G+r)/((lam+G)*(lam+G+r)-y)
    assert P(G, d*d) == P(Gp, 0) == sp.Rational(95, 174)
    up = lambda G, d: sum(r*a/4*sp.log(((1+a)*(G+d*x)+a*r)/((1-a)*(G+d*x)-a*r)) for x in (-1, 1))
    AZ = lambda G: ((1-a*a)*G-a*a*r)/2
    print("Example: G'=%s, A_Z %s -> %s, upstream work %.6f (d=1) -> %.6f (symmetric), same P=95/174"
          % (Gp, AZ(G), AZ(Gp), float(up(G, d)), float(up(Gp, 0))))
    assert up(Gp, 0) < up(G, d) and AZ(Gp) < AZ(G) and Gp > m


if __name__ == '__main__':
    dominance_certificate(); example()
