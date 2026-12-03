"""Numerical stationary recharge and midpoint tests. Requires numpy/scipy.
All calculations are floating-point; analytical bounds are in companion note.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.sparse.csgraph import connected_components
from scipy.linalg import expm
from math import log, exp, ceil, floor, pi, cos, sin

p=np.array([[1/2,1/3,1/6],[1/6,1/3,1/2]])
rho=np.array([[7/12,1/3,1/12],[1/12,1/3,7/12]])
g=np.array([np.tile(4*r,(3,1)) for r in rho])
for x in range(2): np.fill_diagonal(g[x],0)
for i in range(3):
    j=(i+1)%3; g[0,i,j]+=1/(12*p[0,i]); g[0,j,i]-=1/(12*p[0,j])
K=max(g.sum(axis=2).ravel()); G=np.zeros((6,6))
for x in range(2):
    G[3*x:3*x+3,3*x:3*x+3]=g[x]
    for z in range(3): G[3*x+z,3*(1-x)+z]=1
G-=np.diag(G.sum(1)); U=p.ravel()/2
assert np.allclose(U@G,0)

# Negative autocorrelation of a time-reversible observable on a biased cycle.
n=12; f=4.; r=1.; Q=np.zeros((n,n));
for i in range(n): Q[i,(i+1)%n]=f; Q[i,(i-1)%n]=r; Q[i,i]=-f-r
u=np.ones(n)/n; o=np.cos(2*pi*np.arange(n)/n)
alpha=(f+r)*(1-cos(2*pi/n)); omega=(f-r)*sin(2*pi/n); tau=pi/(2*omega)
C=o@(np.diag(u)@expm(2*tau*Q))@o; expected=-.5*exp(-2*tau*alpha)
assert abs(C-expected)<1e-12
perm=(-np.arange(n))%n
assert np.allclose(Q[np.ix_(perm,perm)],Q.T) and np.allclose(o[perm],o)
print('time-symmetric ring: tau',tau,'C(2tau)',C,'floor',-2*C/tau,'actual EP',(f-r)*log(f/r))
# Verify conditional KL identity and bound for arbitrary nonstationary initial laws.
rng=np.random.default_rng(20261202)
for _ in range(100):
    n=5; W=rng.uniform(.1,2,(n,n)); np.fill_diagonal(W,0); Q=W-np.diag(W.sum(1))
    P=expm(.1*Q); p=rng.random(n); p/=p.sum(); mid=p@P
    past=(p[:,None]*P).T/mid[:,None]; future=P
    kl=np.sum(mid[:,None]*past*np.log(past/future))
    ref=(mid[:,None]*future).T@future
    pair=(mid[:,None]*past).T@future
    d=np.sum(pair*np.log(pair/ref)); assert d<=kl+1e-12
    v=rng.uniform(-1,1,n); corr=v@pair@v
    assert kl>=max(0,-2*corr)-1e-12
    assert np.linalg.eigvalsh(ref).min()>-1e-12
print('PASS: 100 midpoint inequalities and ring witness.')

# Improved single ledger, with a bounded-energy input-controlled charger.
def charged_ledger(L,delta=.5,k=6,R0=2.,u=8.,v=.02):
    B=delta*k+log(u/v); levels=2*L+1
    states=[(x,a,z,n) for x in range(2) for a in range(2) for z in range(3) for n in range(-L,L+1)]
    ix={s:i for i,s in enumerate(states)}; N=len(states); edges={}
    E=np.array([-delta*n+B*(a!=x) for x,a,z,n in states]); visible=np.array([3*x+z for x,a,z,n in states])
    def add(s,t,r):
        if r>0: edges[ix[s],ix[t]]=edges.get((ix[s],ix[t]),0)+r
    for x,a,z,n in states:
        s=(x,a,z,n); add(s,(1-x,a,z,n),1.)
        if n<L:
            t=(x,a,z,n+1); add(s,t,R0); add(t,s,R0*exp(-delta))
        if a!=x:
            if n>=k:
                t=(x,x,z,n-k); add(s,t,u); add(t,s,v)
            if n<k:
                t=(x,x,z,n); add(s,t,u); add(t,s,u*exp(-B))
    for x in range(2):
        for i in range(3):
            for j in range(i+1,3):
                f,r=g[x,i,j],g[x,j,i]; l=floor(log(f/r)/delta)
                lo,hi=exp(l*delta),exp((l+1)*delta)
                t=np.clip((hi-f/r)/(hi-lo),0,1)
                for shift,rev in [(l,r*t),(l+1,r*(1-t))]:
                    for a in range(2):
                        for n in range(-L,L+1):
                            if -L<=n+shift<=L:
                                s=(x,a,i,n); w=(x,a,j,n+shift)
                                add(s,w,rev*exp(delta*shift)); add(w,s,rev)
    rows=[]; cols=[]; vals=[]; exits=np.zeros(N); projected=np.zeros((N,6)); maxerr=0.
    for (i,j),r in edges.items():
        rows.append(i); cols.append(j); vals.append(r); exits[i]+=r
        if states[i][0]==states[j][0]:
            maxerr=max(maxerr,abs(log(r/edges[j,i])-(E[i]-E[j])))
        if visible[i]!=visible[j]: projected[i,visible[j]]+=r
    assert maxerr<1e-11
    Q=coo_matrix((vals+list(-exits),(rows+list(range(N)),cols+list(range(N)))),shape=(N,N)).tocsr()
    assert connected_components(Q,directed=True,connection='strong',return_labels=False)==1
    A=Q.T.tolil(); A[-1,:]=np.ones(N); rhs=np.zeros(N); rhs[-1]=1
    s=spsolve(A.tocsc(),rhs)
    assert min(s)>-1e-10 and abs(s.sum()-1)<1e-10 and np.max(abs(s@Q))<1e-8
    marg=np.bincount(visible,weights=s,minlength=6); assert np.allclose(marg.reshape(2,3).sum(1),.5)
    target=G[visible].copy(); target[np.arange(N),visible]=0
    rate=s@np.abs(projected-target).sum(1); init_tv=abs(marg-U).sum()/2
    work=sum(s[i]*(E[ix[1-x,a,z,n]]-E[i]) for i,(x,a,z,n) in enumerate(states))
    assert -1e-8<=work<=B+1e-8
    return (N//2,B, max(exits)-1,init_tv,rate,min(1,init_tv+rate),work,maxerr)
print('SINGLE CHARGED LEDGER: L states B maxDeviceExit marginalTV mismatchRate H=1bound work/kBT LDBerr')
for L in [8,16,32,64,128]:
    print(L,*['%.10g'%v for v in charged_ledger(L)])
# Verify the conservative analytical Lyapunov conditions independently of a large matrix.
qmin=qmax=1.; m=2; delta=.5; shifts=[floor(log(g[x,i,j]/g[x,j,i])/delta)+a for x in range(2) for i in range(3) for j in range(i+1,3) for a in (0,1)]
d=max(1,max(map(abs,shifts))); R0=2*(np.e*K*d+1)/(1-exp(-delta/2))
lam=min(delta/2,1/d,1,qmin/(8*np.e*(K*d+R0))); k=ceil(log(4)/lam); u=4*(qmax+qmin+1); v=qmin/(4*(m-1)*exp(lam*k))
D=(1-exp(-lam))*(1-exp(lam-delta))
assert K*(exp(lam*d)-1)-R0*D <= -lam+1e-9
pos=K*(exp(lam*d)-1)+R0*(exp(lam)-1)
assert pos-qmin/2+(m-1)*v*(exp(lam*k)/2-1)<=-qmin/4+1e-9
assert pos+qmax+u*(2*exp(-lam*k)-1)<=-qmin/4+1e-9
print('PASS: 5 bounded-modulation stationary ledger cases; analytic drift constants verified, k=',k,'lambda=',lam)
