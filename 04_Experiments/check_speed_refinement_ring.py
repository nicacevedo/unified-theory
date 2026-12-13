"""Checks of Hellinger finite-speed refinement and D5 upper-stage cost.
Floating checks only; not proof of D4 lifting or fixed-cap optimum.
"""
import numpy as np
from scipy.optimize import brentq, minimize_scalar

rng=np.random.default_rng(20261212)
max_ratio=0.
for _ in range(5000):
    mu=rng.dirichlet(np.ones(rng.integers(2,17)))
    a,b=rng.lognormal(0,2,(2,len(mu)))
    a/=mu@a; b/=mu@b
    H2=mu@((np.sqrt(a)-np.sqrt(b))**2)
    M=mu@(a*b)
    rhs=np.sqrt(H2)+np.sqrt(max(0,H2+M-1))
    lhs=max(mu@abs(a-1),mu@abs(b-1))
    assert lhs<=rhs+1e-10
    max_ratio=max(max_ratio,lhs/rhs)
print('5000 Hellinger checks; maximum lhs/rhs',max_ratio)
# Uninformative ring, same type as the D3 example. Both input layers
# have clockwise rate 2 and counterclockwise rate 1.
n=3
g=np.zeros((2,n,n))
for x in range(2):
    for z in range(n):g[x,z,(z+1)%n]=2.;g[x,z,(z-1)%n]=1.
Q=np.zeros((2*n,2*n))
for x in range(2):
    for z in range(n):
        i=n*x+z
        Q[i,n*(1-x)+z]=1
        Q[i,n*x:n*(x+1)]=g[x,z]
        Q[i,i]=-Q[i].sum()
A=Q.T.copy();A[-1]=1;rhs=np.zeros(2*n);rhs[-1]=1;U=np.linalg.solve(A,rhs).reshape(2,n)
assert np.max(abs(U.ravel()@Q))<1e-12
P=U*2; J=.5
w=sum((U[x,z]*g[x,z,j]-U[x,j]*g[x,j,z])*np.log(g[x,z,j]/g[x,j,z]) for x in range(2) for z in range(n) for j in range(z+1,n))
s=(P[0]+P[1])/2;m=(P[0]-P[1])/(P[0]+P[1]);t0=s@abs(m)
F=lambda a: a*np.arctanh(a)
def D(t,return_a=False):
    lam=brentq(lambda l:s@np.maximum(abs(m),l)-t,0,1) if t>t0+1e-14 else 0
    a=np.maximum(abs(m),lam)
    return a if return_a else 4*J*(s@(F(a)-F(abs(m))))
bmin=minimize_scalar(lambda t:(w+D(t))/(J*t),bounds=(max(t0,1e-12),1-1e-10),method='bounded')
Bcrit=np.inf; B=1.2*bmin.fun
print('target U',U,'w',w,'t0',t0,'Bmin',bmin.fun,'Bcrit',Bcrit,'B',B)
if not Bcrit>bmin.fun+1e-7: raise RuntimeError('no intermediate region for this target')
h=lambda t:B*J*t-w-D(t)
tstar=brentq(h,t0,bmin.x)
Wrel=w+D(tstar)
# Construct D5 refinement; compute exact-form reset contribution and stationarity
# using floating arithmetic. For upper estimate choose t= tstar + c/K.
def augmented(t,gamma):
    aa=D(t,True); rr=[]
    for z in range(n):
        a=aa[z]; omega=np.array([(1+m[z]/a)/2,(1-m[z]/a)/2]) if a else np.array([1.])
        mm=np.array([a,-a]) if a else np.array([0.])
        keep=omega>1e-14;omega=omega[keep];mm=mm[keep]
        r=np.vstack([s[z]*omega*(1+mm)/P[0,z],s[z]*omega*(1-mm)/P[1,z]])
        rr.append(r)
    idx=[(x,z,j) for x in range(2) for z in range(n) for j in range(rr[z].shape[1])]
    lookup={k:i for i,k in enumerate(idx)}; V=np.array([U[x,z]*rr[z][x,j] for x,z,j in idx]); G=np.zeros((len(idx),len(idx)))
    dev_internal=0.
    for i,(x,z,j) in enumerate(idx):
        r=rr[z][x]; r_other=rr[z][1-x]
        rho=r-U[1-x,z]*(r_other-r)/(gamma*U[x,z]);assert np.all(rho>0)
        G[i,lookup[1-x,z,j]]=1
        for zz in range(n):
            if zz!=z:
                for jj,val in enumerate(rr[zz][x]):G[i,lookup[x,zz,jj]]=g[x,z,zz]*val
        for jj,val in enumerate(rho):
            if jj!=j:G[i,lookup[x,z,jj]]=gamma*val
        G[i,i]=-G[i].sum()
    assert np.max(abs(V@G))<1e-9
    for i,(x,z,j) in enumerate(idx):
        for jj in range(j+1,rr[z].shape[1]):
            k=lookup[x,z,jj]; f=V[i]*G[i,k];r=V[k]*G[k,i]
            dev_internal+=(f-r)*np.log(f/r)
    return dev_internal,max(-np.diag(G)-1)
# choose a coefficient adaptively, once, from finite upper-stage checks
for c in [1,2,4,8,16,32,64]:
    valid=True
    for K in [1000,2000,4000,8000]:
        t=tstar+c/K
        if t>=bmin.x:valid=False;break
        de,exitcap=augmented(t,K/2)
        if not (h(t)>de and exitcap<K):valid=False;break
    if valid:break
else: raise RuntimeError('no chosen c')
print('tstar',tstar,'Wrel',Wrel,'c',c)
for K in [1000,2000,4000,8000,16000]:
    t=tstar+c/K; de,exitcap=augmented(t,K/2); excess=D(t)-D(tstar)+de
    print('K',K,'K*excess',K*excess,'K*reset_EP',K*de,'strict slack',h(t)-de,'aug exit',exitcap)
    assert h(t)>de and exitcap<K
