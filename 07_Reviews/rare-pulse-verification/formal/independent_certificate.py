"""Independent reconstruction of Appendix D; no imports from the paper scripts.
Uses separate marginal/signed 3x3 resolvents by Cramer's rule and a wider
Taylor tail (as in Mathlib's log_div_le_sum_range_add).
Run python -I -S independent_certificate.py; --emit writes WitnessData.lean.
"""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import sys

B, S, X = F(1, 10000), 20, F(1, 200000)
UC = (F(474251, 10**12), F(483425, 10**12))
UG = (F(249336, 10**12), F(254146, 10**12))

def series(v):
    assert 1 <= v <= 2
    u = (v-1)/(v+1)
    power = u
    lower = F(0)
    for i in range(10):
        lower += 2*power/(2*i+1)
        power *= u*u
    return lower, lower + 2*power/(1-u*u)

def enclosure(v):
    assert v > 0
    inverted = v < 1
    if inverted:
        v = 1/v
    k = 0
    while v > 2:
        v /= 2
        k += 1
    assert k < 64
    lo, hi = series(v)
    a, b = series(F(2))
    result = lo+k*a, hi+k*b
    return (-result[1],-result[0]) if inverted else result

def cell(i, collision):
    l,h=F(i,100),F(i+1,100)
    t=max(F(1),2*l/(X*(1-l*l)))
    loglo=enclosure(t)[0]
    psi=max(F(0), loglo-1+1/t) if collision else (1-1/t)*loglo
    p=min(F(1,2),X*(1-l)/(2*l)) if l else F(1,2)
    m=F(1,4) if l<=F(1,2)<=h else max(l*(1-l),h*(1-h))
    d=2*S+(1-h)*enclosure((1+l)/(1-l))[0]/2+psi
    assert d>0 and 1-p>0
    c=min(X*h/(2*(1+X)*(1-p)),B*m/((1-p)*d))
    ratio=F(1,2)+h*h/12+h**4/30+h**6*(F(694,1000)-F(1,2)-F(1,12)-F(1,30))
    return c,c*ratio

def determinant(A):
    return sum(((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
                *A[0][p[0]]*A[1][p[1]]*A[2][p[2]]
                for p in permutations(range(3))), F(0))

def cramer(A,rhs):
    d=determinant(A)
    assert d
    return [determinant([[rhs[i] if j==k else A[i][j] for j in range(3)]
                         for i in range(3)])/d for k in range(3)]

# x, d1, d2, delta, lambda, epsilon, eta, extra, collision?
PARAMS=[
    (F(3026,10**9),F(186,100),F(1047,1000),F(24,1000),F(24,1000),F(83,10000),F(1),F(0),False),
    (F(333,10**8),F(1858,1000),F(1053,1000),F(27,1000),F(264,10000),F(1,100000),F(1),F(0),True),
    (F(325,10**8),F(1858,1000),F(1053,1000),F(27,1000),F(264,10000),F(1,100000),F(99,100),F(7,10),True),
]
GAPS=[F(347,10**11), F(264,10**10),F(147,10**10)]

def witness(params,j):
    x,d1,d2,delta,lam,eps,eta,extra,col=params
    W=[[-x*lam,F(0),x*lam],[F(0),-d1,d1],[d2,delta*d1,-d2-delta*d1]]
    k0=[1-2*eps/3,eps/3,eps/3]
    k1=[eps/3,1-2*eps/3,eps/3]
    # p(xI-W)=x(k_+ + k_-)/2; b((x+1)I-W)=x eta(k_+-k_-)/2.
    def matrix(rate):
        return [[(rate if i==j else F(0))-W[j][i] for j in range(3)] for i in range(3)]
    p=cramer(matrix(x),[x*(a+b)/2 for a,b in zip(k0,k1)])
    b=cramer(matrix(1+x),[x*eta*(b-a)/2 for a,b in zip(k0,k1)])
    U=[[(p[i]-b[i])/2 for i in range(3)],[(p[i]+b[i])/2 for i in range(3)]]
    assert all(u>0 for row in U for u in row)
    assert all(sum(row)==F(1,2) for row in U)
    assert all(sum(k)==1 and min(k)>0 for k in (k0,k1))
    for y in range(2):
        k=[((1-eta)*k0[i]+(1+eta)*k1[i])/2 if y else ((1+eta)*k0[i]+(1-eta)*k1[i])/2 for i in range(3)]
        for i in range(3):
            assert sum(U[y][j]*W[j][i] for j in range(3))+x*(k[i]/2-U[y][i])+(U[1-y][i]-U[y][i])/2==0
    assert all(W[i][j]>=0 and (W[i][j]>0)==(W[j][i]>0) for i in range(3) for j in range(3) if i!=j)
    assert max(-W[i][i] for i in range(3))+x<2
    mu=[F(1),delta*x*lam/d2,x*lam/d2]
    mu=[a/sum(mu) for a in mu]
    assert all(mu[i]*W[i][j]==mu[j]*W[j][i] for i in range(3) for j in range(3))
    if col:
        upper=x*(S+extra)+x/2*sum(k[i]*enclosure(k[i]/mu[i])[1] for k in (k0,k1) for i in range(3))
    else:
        def upper_flux(v,ratio):
            lo,hi=enclosure(ratio)
            return max(v*lo,v*hi)
        upper=x*(S+extra)
        for i,jj in ((0,2),(1,2)):
            upper+=upper_flux(p[i]*W[i][jj]-p[jj]*W[jj][i],W[i][jj]/W[jj][i])
        for y,k in enumerate((k0,k1)):
            for i,jj in ((0,1),(0,2),(1,2)):
                upper+=x*upper_flux(U[y][i]*k[jj]-U[y][jj]*k[i],k[jj]/k[i])
    a1=sum(b[i]**2/p[i] for i in range(3))/2
    a2=sum(b[i]**4/p[i]**3 for i in range(3))/12
    assert upper<B and a1-UC[col]/2>=GAPS[j] and a1+a2-UG[col]>=GAPS[j]
    print(f"witness {j}: Pupper={float(upper):.12g} C={float(2*a1):.12g} G0lower={float(a1+a2):.12g} gap>={float(GAPS[j]):.12g}")
    return U

def lit(x):
    return f"({x.numerator} / {x.denominator} : ℚ)"

def emit(us):
    lines=['-- Generated from the independent signed/unsigned resolvent; checked, not trusted.',
           'import RarePulse.Arithmetic','namespace RarePulse','set_option maxRecDepth 20000','set_option maxHeartbeats 0']
    for j,U in enumerate(us):
        lines.append(f'def u{j} : Fin 2 → Fin 3 → ℚ := !['+','.join('!['+','.join(map(lit,row))+']' for row in U)+']')
        lines.append(f'theorem witness{j}_certificate : witnessOK params{j} u{j} {lit(GAPS[j])} := by')
        lines.append(f'  norm_num [witnessOK, Fin.forall_fin_succ, Fin.forall_fin_zero, params{j}, u{j}, W, K, Arr, sum3, marginal, signed, mu, muRaw, costUpper, background, jump, fluxUpper, a1, a2, logDomain, logBounds, reduced, logSeries, Finset.sum_range_succ, max_def, min_def, budget, upperC, upperG]')
        lines.append(f'#print axioms witness{j}_certificate')
    lines.append('end RarePulse')
    Path(__file__).with_name('RarePulse').joinpath('WitnessData.lean').write_text('\n'.join(lines)+'\n')

def main():
    if not __debug__: raise RuntimeError("assertions disabled")
    assert enclosure(F(2))[1]<F(694,1000)
    for col in (False,True):
        results=[cell(i,col) for i in range(100)]
        assert max(a for a,b in results)<UC[col]
        assert max(b for a,b in results)<UG[col]
        print(f"{'C' if col else 'R'}: 100 cells; C<={float(UC[col]):.12g}, G0<={float(UG[col]):.12g}")
    us=[witness(p,j) for j,p in enumerate(PARAMS)]
    if sys.argv[1:]==['--emit']: emit(us)
    elif sys.argv[1:]: raise SystemExit('usage: independent_certificate.py [--emit]')
    print('PASS: independent exact arithmetic (conditional on analytical envelope/log bounds).')

if __name__=='__main__': main()
