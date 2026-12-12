"""Thermal binary toggle: exact-rational endpoint certificates and numerical checks.
Rational scaling/squaring with an explicit infinity-norm error bound.
No empirical validation; theoretical proofs are in companion note.
"""
from fractions import Fraction as F
from math import factorial, ceil, log
import numpy as np
from scipy.linalg import expm

N=4; GRID=10**100; DEG=80

def mm(A,B):
    return [[sum((x*y for x,y in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def add(A,B): return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
def sc(A,k): return [[a*k for a in x] for x in A]
def rnd(A):
    """Nonnegative row rounding on grid. Row sum exactly one."""
    B=[]
    for row in A:
        assert min(row)>=0 and sum(row)==1
        vals=[F((x*GRID).__floor__(),GRID) for x in row[:-1]]
        B.append(vals+[1-sum(vals)])
    return B

def certified_exp(Q,t):
    """Return stochastic rational P and rigorous max row L1 error <= E."""
    n=len(Q); A=sc(Q,t); norm=max(sum(abs(v) for v in row) for row in A); s=0
    while norm>1:
        A=sc(A,F(1,2)); norm/=2; s+=1
    T=eye(n); P=T
    for k in range(1,DEG+1):
        T=sc(mm(T,A),F(1,k)); P=add(P,T)
    tail=F(1,factorial(DEG+1))/(1-F(1,DEG+2))
    # Clip and normalize: clipping does not increase distance to a nonnegative
    # stochastic target; normalization adds at most the initial row error.
    P=[[max(x,F(0)) for x in row] for row in P]
    P=[[x/sum(row) for x in row] for row in P]; P=rnd(P)
    r=F(2*(n-1),GRID); err=2*tail+r
    for _ in range(s):
        P=rnd(mm(P,P)); err=2*err+r
    assert all(min(row)>=0 and sum(row)==1 for row in P)
    return P,err

def base(d):
    w=[F(1),F(1),d**6,d**2]; C=[[F(0) for _ in w] for _ in w]
    for i,j,v in [(0,2,d**4),(0,1,d**5),(2,3,d**3),(3,1,d**2)]: C[i][j]=C[j][i]=v
    return w,C

def gen(w,C,h,mode='reactivity'):
    # h=exp(V_A/2), V_B=0; all rates rational.
    fac=[h,F(1),F(1),F(1)]; Q=[]
    for i in range(4):
        row=[C[i][j]/w[i]*(fac[i]/fac[j] if mode=='reactivity' else fac[i]**2) for j in range(4)]
        row[i]=-sum(row);Q.append(row)
    W=[w[i]/fac[i]**2 for i in range(4)]
    assert all(W[i]*Q[i][j]==W[j]*Q[j][i] for i in range(4) for j in range(4))
    return Q

def tv(p,q):return sum(abs(a-b) for a,b in zip(p,q))/2

def event_bound(d,T):
    # For d<=.1, exponential waiting tails <= d^2; all at zero load.
    # A->b: two failed first-jump races, two short holds in d, final d->b
    # race and hold b. B initial non-b mass <= d^2+d^6.
    ea=d+2*d*d+d**9+2*d*(1+d)+2*d+T*(d*d+d**5)
    eb=d*d+d**6+d*(d*d+d**13)+d**5+d*d+d*(d**12+d**13)+T*(d**4+d**5)
    reuse=max(ea+d*d+d**6,eb)
    hold=max((T+2*d)*(d**4+d**5),2*(d*d+d**6)+(T+2*d)*(d*d+d**5))
    return reuse,hold

def run(d):
    # integer relaxation duration >= ln(1/d), exact rational time for all stages.
    T=F(ceil(log(float(1/d)))); H=T+2*d; w,C=base(d)
    muA=[F(1),F(0),F(0),F(0)]; muB=[F(0)]+[v/sum(w[1:]) for v in w[1:]]
    Ps=[]; errs=[]
    for h,t in [(d**-8,d),(d**8,d),(F(1),T)]:
        P,E=certified_exp(gen(w,C,h),t);Ps.append(P);errs.append(E)
    P12=mm(Ps[0],Ps[1]); P=mm(P12,Ps[2]); E=sum(errs)
    vA,vB=mm([muA,muB],P); logical=max(vA[0],1-vB[0]); reuse=max(tv(vA,muB),tv(vB,muA))
    # Total variation of each final law <= E/2. Work / M uses switch-time probabilities.
    holdmat,Ehold=certified_exp(gen(w,C,F(1)),H);ha,hb=mm([muA,muB],holdmat)
    hold=max(tv(ha,muA),tv(hb,muB))
    work=[]
    for mu in [muA,muB]:work.append(mu[0]-2*mm([mu],Ps[0])[0][0]+mm([mu],P12)[0][0])
    rb,hbnd=event_bound(d,T)
    assert reuse+E/2<=rb and hold+Ehold/2<=hbnd
    assert rb<=7*d and hbnd<=7*d
    assert max(E,Ehold)<F(1,10**30)
    # certified sign margin: correct flip probabilities each exceed 1/2.
    assert logical+E/2<F(1,2)
    print(f'delta={float(d):.5g} T={int(T)} H={float(H):.6g} logical={float(logical):.10g} reuse={float(reuse):.10g} hold={float(hold):.10g} work/M={[float(x) for x in work]} endpoint_error<={float(max(E,Ehold)/2):.3g} event_bounds={[float(rb),float(hbnd)]}')
    return float(reuse)

for n in [10,20,50,100,1000]:run(F(1,n))

# Random stress tests of singleton no-go for fixed barriers, with arbitrary
# piecewise constant visible clocks. These are supplementary floats, not proof.
rng=np.random.default_rng(20261211); max_success=0.; min_margin=1.
for trial in range(250):
    n=int(rng.integers(2,10));pi=rng.uniform(.2,2,n);pi/=pi.sum();C=rng.uniform(.01,1,(n,n));C=(C+C.T)/2;np.fill_diagonal(C,0);Q=C/pi[:,None];Q-=np.diag(Q.sum(1));Q/=max(-Q.diagonal())
    mu=np.zeros((2,n));mu[0,0]=1;mu[1,1:]=pi[1:]/sum(pi[1:]);P=np.eye(n)
    # common H^{-1} contraction under even independently modulated microscopic wells
    C=-np.diag(pi)@Q;inv=np.linalg.pinv(C,hermitian=True);v0=mu[0]-mu[1];v=v0.copy();energy=v@inv@v
    for _ in range(8):
        a,b=np.exp(rng.uniform(-3,3,2));t=rng.uniform(.005,2);G=np.r_[a,np.full(n-1,b)][:,None]*Q;P=P@expm(t*G)
        out=mu@P; margin=out[0,0]-out[1,0];min_margin=min(min_margin,margin);assert margin>=-1e-11;max_success=max(max_success,(1-margin)/2)
        D=np.exp(rng.uniform(-3,3,n));v=v@expm(t*D[:,None]*Q);new=v@inv@v;assert new<=energy+1e-10;energy=new
print('PASS: 2000 random singleton fixed-barrier prefixes and 2000 arbitrary-clock contraction checks; max average success',max_success,'min signed margin',min_margin)

# Actual autonomous bidirectional context: two states, symmetric base rate 1.
# U(A,r=1)=2 ln2, otherwise zero. B=2 ln2 and L=2.
def coupled_gen(w,C,h):
    baseq=gen(w,C,F(1)); fac=[h*(2 if r==1 else 1) if i==0 else F(1) for i in range(4) for r in range(2)]
    Q=[]
    for i in range(4):
        for r in range(2):
            a=2*i+r; row=[]
            for j in range(4):
                for s in range(2):
                    b=2*j+s
                    q=baseq[i][j] if i!=j and r==s else F(1) if i==j and r!=s else F(0)
                    row.append(q*fac[a]/fac[b])
            row[a]=-sum(row);Q.append(row)
    ww=[w[i]/fac[2*i+r]**2 for i in range(4) for r in range(2)]
    assert all(ww[i]*Q[i][j]==ww[j]*Q[j][i] for i in range(8) for j in range(8))
    return Q

def coupled_run(d):
    T=F(ceil(log(float(1/d))));w,C=base(d);L=2
    Ps=[];errs=[]
    for h,t in [(d**-8,d),(d**8,d),(F(1),T)]:
        P,E=certified_exp(coupled_gen(w,C,h),t);Ps.append(P);errs.append(E)
    P=mm(mm(Ps[0],Ps[1]),Ps[2]); E=sum(errs)
    muA=[F(1),F(0),F(0),F(0)];muB=[F(0)]+[v/sum(w[1:]) for v in w[1:]]
    errlog=F(0);errreset=F(0)
    for z in [0,1]:
        mu=[muA,muB][z];target=[muB,muA][z]
        for r in [0,1]:
            init=[x*F(s==r) for x in mu for s in [0,1]]
            end=mm([init],P)[0];rho=[sum(end[s::2]) for s in [0,1]]
            er=tv(end,[x*y for x in target for y in rho]);errreset=max(er,errreset)
            errlog=max(errlog,sum(end[:2]) if z==0 else 1-sum(end[:2]))
    ea=d+2*d*d+L*d**9+2*d*(1+d)+2*d+T*(d*d+L*d**5)
    eb=d*d+d**6+d*(d*d+L*d**13)+L*d**5+d*d+L*d*(d**12+d**13)+L*T*(d**4+d**5)
    rb=max(ea+d*d+d**6,eb)
    # The comparison product contains the actual context marginal. Its
    # TV approximation error from numerical rounding is at most E/2 too.
    assert errreset+E<=rb and rb<=7*d and errlog+E/2<F(1,2)
    assert E<F(1,10**30)
    print(f'loaded delta={float(d):.5g} max logical={float(errlog):.10g} joint reset={float(errreset):.10g} bound={float(rb):.10g} joint reset numerical uncertainty<={float(E):.3g}')
for n in [100,1000]:coupled_run(F(1,n))

# Exact minimality of the 4-state family's unloaded positive realization.
import sympy as sp
d=sp.symbols('d',positive=True)
L=sp.Matrix([[d**2+d**5,0,-d**2],[0,d**-2+d**-3,-d**-3],[-1,-d,1+d]])
one=sp.ones(3,1);det=sp.factor(sp.Matrix.hstack(one,L*one,L**2*one).det())
assert det==(d-1)*(d**2+1)*(d**10+d**9-d**8-d**7+d**6-d**4-d**3+d+1)/d**3
# On 0<d<=.1 the bracket polynomial is >=1-(.1^8+.1^7+.1^4+.1^3)>0.
print('Exact cyclic-vector determinant:',det)

# Verify the positive star construction on random reversible graphs, including
# controlled cylinders under fixed-barrier fields (not fixed-reactivity fields).
maxdiff=0.
for trial in range(100):
    n=int(rng.integers(3,9));pi=rng.uniform(.1,2,n);pi/=pi.sum();C=rng.uniform(.02,1,(n,n));C=(C+C.T)/2;np.fill_diagonal(C,0);Q=C/pi[:,None];Q-=np.diag(Q.sum(1));Q/=max(-Q.diagonal())
    pb=pi[1:];D=np.sqrt(pb); lam,U=np.linalg.eigh(-D[:,None]*Q[1:,1:]/D[None,:]);omega=(U.T@D)**2
    assert min(lam)>0 and abs(omega.sum()-sum(pb))<1e-11 and abs(lam@omega/pi[0]+Q[0,0])<1e-11
    star=np.zeros((n,n));star[0,1:]=lam*omega/pi[0];star[1:,0]=lam;star-=np.diag(star.sum(1))
    rho=np.r_[pi[0],omega];assert max(abs(rho@star))<1e-11
    p1=pi.copy();p2=rho.copy()
    for j in range(6):
        a,b=np.exp(rng.uniform(-2,2,2));dt=rng.uniform(.05,2);clock=np.r_[a,np.full(n-1,b)]
        p1=p1@expm(dt*clock[:,None]*Q);p2=p2@expm(dt*clock[:,None]*star)
        z=int(rng.integers(2));p1[1:]=p1[1:] if z else 0;p2[1:]=p2[1:] if z else 0
        if z:p1[0]=p2[0]=0
        maxdiff=max(maxdiff,abs(p1.sum()-p2.sum()));assert abs(p1.sum()-p2.sum())<1e-10
print('PASS 600 randomized controlled-cylinder comparisons with positive star; max absolute discrepancy',maxdiff)
