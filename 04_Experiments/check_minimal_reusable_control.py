"""Independent algebraic and numerical cross-check of the four-state minimum.

Exact symbolic three-state reduction, randomized floating checks, and a
rational uniformization/scaling/squaring certificate of the constructive
four-state family, including a genuine reversible two-state load.
No empirical or novelty certification. Python 3, sympy, numpy, scipy.
"""
from fractions import Fraction as F
from math import factorial
import sympy as sp
import numpy as np
from scipy.linalg import expm

# Relative density x at singleton a and w=y1-y2 on the two B states.
p, p1, p2, k1, k2, a, b, r12, r21, x, w = sp.symbols(
    'p p1 p2 k1 k2 a b r12 r21 x w', positive=True)
s = p1+p2
q = (p1*k1+p2*k2)/p
y1=(-p*x+p2*w)/s; y2=(-p*x-p1*w)/s
xd=-a*q*x+b*(p1*k1*y1+p2*k2*y2)/p
wd=-(r12+r21)*w+a*(k1-k2)*x-b*(k1*y1-k2*y2)
A=sp.Matrix([[-a*q-b*(p1*k1+p2*k2)/s,b*p1*p2*(k1-k2)/(p*s)],
             [(k1-k2)*(a+b*p/s),-r12-r21-b*(p2*k1+p1*k2)/s]])
assert all(sp.simplify(z)==0 for z in sp.Matrix([xd,wd])-A*sp.Matrix([x,w]))
print('PASS exact symbolic two-dimensional reduction')

# Compare the reduced signed-density ODE against full transition matrices,
# including absent edges, arbitrary positive cross multipliers, and varying
# common internal-edge clock. No physical inference from random tests alone.
rng=np.random.default_rng(20261212)
max_res=0.; min_margin=1.; count=0
for _ in range(500):
    pi=rng.uniform(.1,3,3); pi/=pi.sum()
    C=rng.uniform(.02,1,(3,3)); C=(C+C.T)/2; np.fill_diagonal(C,0.)
    if rng.random()<.5:
        i,j=((0,1),(0,2),(1,2))[int(rng.integers(3))]; C[i,j]=C[j,i]=0
    Q=C/pi[:,None]; Q-=np.diag(Q.sum(1)); Q/=max(-Q.diagonal())
    if Q[1,0]<Q[2,0]:
        ix=[0,2,1]; Q=Q[np.ix_(ix,ix)]; pi=pi[ix]
    p0,p1n,p2n=pi; s0=p1n+p2n; k1n,k2n=Q[1:,0]; qa=-Q[0,0]
    v=np.array([1.,-p1n/s0,-p2n/s0]); h=np.array([1/p0,0.])
    for j in range(10):
        al,be,ga=np.exp(rng.uniform(-4,4,3)); t=np.exp(rng.uniform(-5,1))
        G=Q.copy(); G[0,1:]*=al; G[1:,0]*=be
        G[1,2]*=ga; G[2,1]*=ga
        np.fill_diagonal(G,0); G-=np.diag(G.sum(1))
        M=np.array([[-al*qa-be*(p1n*k1n+p2n*k2n)/s0,be*p1n*p2n*(k1n-k2n)/(p0*s0)],
             [(k1n-k2n)*(al+be*p0/s0),-ga*(Q[1,2]+Q[2,1])-be*(p2n*k1n+p1n*k2n)/s0]])
        assert min(M[0,1],M[1,0])>=0
        v=v@expm(t*G); h=expm(t*M)@h
        derived=np.array([v[0]/p0,v[1]/p1n-v[2]/p2n])
        max_res=max(max_res,np.max(abs(derived-h))); min_margin=min(min_margin,h[0]*p0)
        assert np.max(abs(derived-h))<1e-9 and min(h)>=-1e-12
        count+=1
print('PASS',count,'prefixes: max full/reduced discrepancy',max_res,'min computed margin',min_margin)

# A second, independent endpoint certification method (normalized truncated
# Poisson uniformization rather than the preceding note's Taylor polynomial).
GRID=10**100; DEG=80

def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def mm(A,B): return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def rounded(P):
    out=[]
    for row in P:
        assert min(row)>=0 and sum(row)==1
        r=[F((a*GRID).__floor__(),GRID) for a in row[:-1]]
        out.append(r+[1-sum(r)])
    return out

def semigroup(Q,t):
    n=len(Q); lam=max(-Q[i][i] for i in range(n))
    if not lam: return eye(n),F(0)
    R=[[F(i==j)+Q[i][j]/lam for j in range(n)] for i in range(n)]
    assert all(min(r)>=0 and sum(r)==1 for r in R)
    u=lam*t; s=0
    while u>1: u/=2; s+=1
    term=eye(n); P=eye(n); weight=F(1); total=F(1)
    for k in range(1,DEG+1):
        term=mm(term,R); weight*=u/k; total+=weight
        P=[[v+weight*z for v,z in zip(row,rr)] for row,rr in zip(P,term)]
    P=rounded([[v/total for v in row] for row in P])
    # Truncating and conditioning a Poisson mixture costs at most twice the
    # omitted probability in row L1. With u<=1, omitted mass <= this series.
    tail=F(1,factorial(DEG+1))/(1-F(1,DEG+2)); rounding=F(2*(n-1),GRID)
    error=2*tail+rounding
    for _ in range(s): P=rounded(mm(P,P)); error=2*error+rounding
    return P,error

def generator(d,h,loaded):
    wt=[F(1),F(1),d**6,d**2]; C=[[F(0)]*4 for _ in range(4)]
    for i,j,c in [(0,2,d**4),(0,1,d**5),(2,3,d**3),(3,1,d**2)]: C[i][j]=C[j][i]=c
    m=2 if loaded else 1; n=4*m
    fac=[h*(2 if r==1 else 1) if i==0 else F(1) for i in range(4) for r in range(m)]
    Q=[[F(0)]*n for _ in range(n)]
    for i in range(4):
        for r in range(m):
            for j in range(4):
                for s in range(m):
                    q=C[i][j]/wt[i] if i!=j and r==s else F(1) if i==j and r!=s else F(0)
                    Q[m*i+r][m*j+s]=q*fac[m*i+r]/fac[m*j+s]
    for i in range(n): Q[i][i]=-sum(Q[i])
    eq=[wt[i//m]/fac[i]**2 for i in range(n)]
    assert all(eq[i]*Q[i][j]==eq[j]*Q[j][i] for i in range(n) for j in range(n))
    return Q

def tv(p,q): return sum(abs(a-b) for a,b in zip(p,q))/2
def verify(d,T,loaded):
    m=2 if loaded else 1; H=2*d+T
    mu=[[F(1),F(0),F(0),F(0)],[F(0),F(1),d**6,d**2]]
    mu[1]=[v/sum(mu[1]) for v in mu[1]]
    P=eye(4*m); err=F(0); stages=[]
    for h,t in [(d**-8,d),(d**8,d),(F(1),F(T))]:
        E,e=semigroup(generator(d,h,loaded),t); P=mm(P,E); err+=e; stages.append(P)
    hold,eh=semigroup(generator(d,F(1),loaded),H)
    logical=F(0); reuse=F(0); hold_reset=F(0); work=[]
    for z in range(2):
        for r in range(m):
            ini=[p*F(k==r) for p in mu[z] for k in range(m)]
            def reset(v,target):
                rho=[sum(v[k::m]) for k in range(m)]
                return tv(v,[p*s for p in target for s in rho])
            v=mm([ini],P)[0]; pa=sum(v[:m]); logical=max(logical,pa if z==0 else 1-pa)
            reuse=max(reuse,reset(v,mu[1-z])); hold_reset=max(hold_reset,reset(mm([ini],hold)[0],mu[z]))
            p1=sum(mm([ini],stages[0])[0][:m]);p2=sum(mm([ini],stages[1])[0][:m]);work.append(sum(ini[:m])-2*p1+p2)
    assert logical+err/2<F(1,2) and reuse+err<7*d and hold_reset+eh<7*d
    print('CERTIFIED', 'loaded' if loaded else 'unloaded', 'delta',float(d),'H',float(H),'logical',float(logical), 'reuse',float(reuse),'hold',float(hold_reset),'work/M',[float(w) for w in work], 'reset uncertainty <=',float(max(err,eh)))
    return logical,reuse,err

for d,T in [(F(1,10),3),(F(1,100),5),(F(1,1000),7)]:verify(d,T,False)
for d,T in [(F(1,100),5),(F(1,1000),7)]:verify(d,T,True)

# Matched three-state benchmark with independently adjustable barriers.
# Same equilibrium-conditional encoding, positive finite rates throughout.
def gated_gen(d,h,active=None):
    wt=[F(1),F(1),d**2]; fac=[h,F(1),F(1)]
    Q=[[F(0)]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i!=j:
                c=F(1) if tuple(sorted((i,j)))==active else d**8
                Q[i][j]=c/wt[i]*fac[i]/fac[j]
        Q[i][i]=-sum(Q[i])
    eq=[wt[i]/fac[i]**2 for i in range(3)]
    assert all(eq[i]*Q[i][j]==eq[j]*Q[j][i] for i in range(3) for j in range(3))
    return Q

for d in [F(1,10),F(1,100),F(1,1000)]:
    mu=[[F(1),F(0),F(0)],[F(0),1/(1+d**2),d**2/(1+d**2)]]
    P=eye(3); err=F(0)
    for h,e in [(d**-2,(0,2)),(d**2,(0,1)),(F(1),(1,2))]:
        E,bound=semigroup(gated_gen(d,h,e),F(1)); P=mm(P,E); err+=bound
    v=mm(mu,P); logical=max(v[0][0],1-v[1][0]); reuse=max(tv(v[z],mu[1-z]) for z in range(2))
    hold,eh=semigroup(gated_gen(d,F(1)),F(3)); hv=mm(mu,hold)
    hr=max(tv(hv[z],mu[z]) for z in range(2))
    assert reuse+err/2<6*d**2 and hr+eh/2<=6*d**6
    print('CERTIFIED gated 3-state delta',float(d),'logical',float(logical),'reuse',float(reuse),'hold',float(hr),'endpoint uncertainty <=',float(max(err,eh)/2))
