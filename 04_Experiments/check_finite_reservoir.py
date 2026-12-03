"""Checks for finite passive reservoirs; deterministic numerics, not interval certification."""
import numpy as np
from scipy.linalg import expm
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from math import log, ceil, sqrt
from fractions import Fraction as F

def rowgen(a):
    a=np.array(a,dtype=float); np.fill_diagonal(a,0); return a-np.diag(a.sum(1))
def stationary(q):
    a=q.T.copy(); a[-1]=1; b=np.zeros(len(q)); b[-1]=1; return np.linalg.solve(a,b)
def ep(q,p):
    return sum((p[i]*q[i,j]-p[j]*q[j,i])*log(p[i]*q[i,j]/(p[j]*q[j,i])) for i in range(len(q)) for j in range(i+1,len(q)) if q[i,j]>0)
def kl(p,r):
    k=p>0; return np.sum(p[k]*np.log(p[k]/r[k]))
def pair(q,p,t): return p[:,None]*expm(t*q)
p=np.array([[1/2,1/3,1/6],[1/6,1/3,1/2]])
rho=np.array([[7/12,1/3,1/12],[1/12,1/3,7/12]])
g=np.array([rowgen(np.tile(4*r,(3,1))) for r in rho])
for i in range(3):
    j=(i+1)%3; g[0,i,j]+=1/(12*p[0,i]); g[0,j,i]-=1/(12*p[0,j])
g[0]=rowgen(g[0]); q=np.zeros((6,6)); a=np.zeros((6,6))
for x in range(2):
    q[3*x:3*x+3,3*x:3*x+3]=g[x]
    for i in range(3):
        q[3*x+i,3*(1-x)+i]=1
        for j in range(3):
            if i!=j: a[3*x+i,3*x+j]=log(g[x,i,j]/g[x,j,i])
q=rowgen(q); u=p.ravel()/2
assert np.allclose(u@q,0) and np.allclose(stationary(q),u)
sigma=ep(q,u); b=(q*a).sum(1); assert abs(u@b-sigma)<1e-12
print('Informative target stationary cost:',sigma)
for tau in [.01,.05,.1,.25,1.0]:
    J=pair(q,u,tau); f=np.log(J/J.T); D=kl(J,J.T); C=np.ptp(f); R=np.ptp(np.exp(f))
    assert D<=tau*sigma+1e-12
    eps=.0001; low=max(0,D-C*eps-log(1+R*eps))/tau
    print('lag',tau,'observed KL/time',D/tau,'lower at TV 1e-4',low)
rng=np.random.default_rng(8)
for _ in range(50):
    m=5; w=rng.uniform(.2,2,m); w/=w.sum(); F0=rng.uniform(.1,1,(m,m)); F0=(F0+F0.T)/2
    Q=rowgen(F0/w[:,None]); T=expm(.1*Q); p0=rng.random(m); p0/=p0.sum(); p1=p0@T
    assert abs(kl(p0[:,None]*T,(p1[:,None]*T).T)-(kl(p0,w)-kl(p1,w)))<1e-12
M=q.copy(); M[-1]=u; rhs=sigma-b; rhs[-1]=0; v=np.linalg.solve(M,rhs)
assert np.allclose(q@v,sigma-b)
d=a+v[None,:]-v[:,None]; V=max((np.maximum(q,0)*d*d).sum(1)); Jmax=max(abs(d[q>0])); K=max(-q.diagonal())
print('martingale constants K,V,J,osc(v):',K,V,Jmax,np.ptp(v))
ratios=[F(3,2),F(5,4),F(7,3)]
for n in [(0,0,0),(1,-1,2),(-2,2,0)]:
    w=np.prod([r**k for r,k in zip(ratios,n)])
    for k,r in enumerate(ratios):
        nn=list(n); nn[k]+=1; ww=np.prod([s**l for s,l in zip(ratios,nn)])
        assert w*r==ww
print('ring horizon, lower/upper cutoff, exit probability, free energy/H, device states, flat-energy logN/H')
for H in [10,30,100,300,1000]:
    L=ceil(log(2/.05)/log(2)); U=ceil(H+2.6*sqrt(3*H)); N=L+U+1
    killed=diags([np.ones(N-1),-3*np.ones(N),2*np.ones(N-1)],[-1,0,1],format='csr')
    init=np.zeros(N); init[L]=1; survive=expm_multiply(H*killed.T,init).sum(); fail=1-survive
    free=(U+1)*log(2)+np.log1p(-2.**(-N))
    logNflat=log(3)+N*log(2)+np.log1p(-2.**(-N))
    assert fail<.05
    print(H,L,U,round(fail,7),round(free/H,6),3*N,round(logNflat/H,6))
for n in range(10):
    assert F(2,2**(n+1))==F(1,2**n)
print('PASS: stationary balances, entropy identity, Poisson correction, exact ledger LDB, ring coupling checks.')
Adev=sum(u[i]*g[i//3,i%3,j] for i in range(6) for j in range(3) if j!=i%3)
for delta in [1.,.5,.25,.1,.05,.01]:
    drift=0.; excess=0.
    for x in range(2):
        for i in range(3):
            for j in range(i+1,3):
                f,r=g[x,i,j],g[x,j,i]; a0=log(f/r); k=int(np.floor(a0/delta)); l0=k*delta; l1=l0+delta
                t=(np.exp(l1)-np.exp(a0))/(np.exp(l1)-np.exp(l0)); t=np.clip(t,0,1)
                rev=r*np.array([t,1-t]); fw=rev*np.exp([l0,l1]); assert np.isclose(fw.sum(),f) and np.isclose(rev.sum(),r)
                drift+=(u[3*x+i]*fw-u[3*x+j]*rev)@np.array([l0,l1])
                for a,b in zip(fw/f,rev/r):
                    if a>0: excess+=u[3*x+i]*f*a*log(a/b)+u[3*x+j]*r*b*log(b/a)
    assert abs(drift-sigma-excess)<1e-12 and -1e-12<=excess<=Adev*delta**2/8+1e-12
    print('lattice step',delta,'resource rate',round(drift,9),'extra',round(excess,9),'bound',round(Adev*delta**2/8,9))
