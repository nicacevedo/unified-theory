"""EXPLORATORY (floating point, local optimizers; not a certificate). Review of 5e3e44e, 29 Nov 2026.
Part A: J symmetric orbit (confidence s, activity alpha) + continuous 4-state readout (S10 model),
        alone and mixed with a visible idle branch.
Part B: P portfolio (local pair + parity bit) with one continuous binary readout register per bit,
        same readout physics (copy at rate L with fidelity beta, compensated back-action).
No activity cap; total work = memory work + readout work. Units r=theta=1.
"""
import numpy as np, itertools
from scipy.optimize import minimize
st=list(itertools.product(range(4),repeat=2))
def total(params):
    s,al,b,L=params
    if not(0<s<1 and al>s and 0<=b<1 and L>0): return 1e9,None
    Q=np.zeros((16,16)); p=np.zeros(16)
    for i,(x,z) in enumerate(st):
        p[i]=(1+3*s)/16 if x==z else (1-s)/16
        for bit in (1,2): Q[i,st.index((x^bit,z))]=0.5
        for v in range(4):
            if x==z and (x^v) in (1,2): Q[i,st.index((x,v))]=(al-s)/(1+3*s)
            if v==x and (x^z) in (1,2): Q[i,st.index((x,v))]=(al+s)/(1-s)
        Q[i,i]=-Q[i].sum()
    Bm=L*np.linalg.inv(L*np.eye(16)-Q)
    H=sum(p[i]*Bm[i,j] for i,(x,z) in enumerate(st) for j,(y,v) in enumerate(st) if z==v)
    gR=np.log((1+3*b)/(1-b))
    wZ=s*np.log((1+3*s)/(1-s))+2*s*np.arctanh(s/al)
    w=wZ+L*gR*b*(1-H)
    C=[(s*b*L/(L+k))**2 for k in (1,1,2)]
    return w,(C,wZ,H)
def obj(v):
    w,info=total(v)
    if info is None: return 1e9
    pen=sum(max(0,0.25-c)*1e4 for c in info[0])
    return w+pen
best=None
rng=np.random.default_rng(0)
for t in range(60):
    v0=[rng.uniform(.55,.95),rng.uniform(1,30),rng.uniform(.6,.99),rng.uniform(2,60)]
    r=minimize(obj,v0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-8,'fatol':1e-10})
    if best is None or r.fun<best.fun: best=r
print('optimized (s,alpha,beta,L)=',best.x.round(4),' total w=',best.fun, total(best.x))
def obj2(v):
    th=v[0]
    if not 0<th<=1: return 1e9
    w,info=total(v[1:])
    if info is None: return 1e9
    return th*w+sum(max(0,0.25-th*c)*1e4 for c in info[0])
best=None
for t in range(150):
    v0=[rng.uniform(.3,1),rng.uniform(.55,.99),rng.uniform(.6,30),rng.uniform(.6,.999),rng.uniform(2,300)]
    r=minimize(obj2,v0,method='Nelder-Mead',options={'maxiter':8000,'xatol':1e-9,'fatol':1e-11})
    if best is None or r.fun<best.fun: best=r
print('J-orbit + idle mixture + 4-state readout: (theta,s,alpha,beta,L)=',best.x.round(4),' total w=',best.fun)

# ---------------- Part B
from scipy.optimize import minimize
def bit(g,eta,beta,L,k):
    q=eta*g/(g+k)
    rho=beta*q*L/(L+k)
    ac=L/(L+g)+g*eta*q*L/((L+k)*(L+g))       # E[M(0)M(-tau)]
    H=(1+ac)/2
    gR=2*np.arctanh(beta)
    w=k*q*np.arctanh(eta)+L*gR*beta*(1-H)
    return rho,w
# numeric check of autocorrelation formula vs 4-state chain
def chk(g,eta,L,k):
    st=list(itertools.product([1,-1],repeat=2)); Q=np.zeros((4,4))
    for i,(x,m) in enumerate(st):
        Q[i,st.index((-x,m))]=k/2; Q[i,st.index((x,-m))]=g*(1-eta*m*x)/2; Q[i,i]=-Q[i].sum()
    p=np.array([(1+eta*g/(g+k)*x*m)/4 for x,m in st]); assert abs(p@Q).max()<1e-12
    B=L*np.linalg.inv(L*np.eye(4)-Q); M=np.array([m for x,m in st])
    return p@(M*(B@M))
g,eta,L=3.,0.7,5.
for k in (1,2): print('autocorr check',chk(g,eta,L,k), L/(L+g)+g*eta*(eta*g/(g+k))*L/((L+k)*(L+g)))
def total(v):
    th,g,eta,b,L,g3,e3,b3,L3=v
    if not(0<th<1 and min(g,g3,L,L3)>0 and 0<=eta<1 and 0<=e3<1 and 0<=b<1 and 0<=b3<1): return 1e9
    r,w=bit(g,eta,b,L,1); r3,w3=bit(g3,e3,b3,L3,2)
    C1=th*r*r; C12=th*r**4+(1-th)*r3*r3
    pen=1e4*(max(0,.25-C1)+max(0,.25-C12))
    return th*2*w+(1-th)*w3+pen
rng=np.random.default_rng(2); best=None
for t in range(300):
    v0=[rng.uniform(.3,.9),rng.uniform(.5,50),rng.uniform(.5,.99),rng.uniform(.5,.99),rng.uniform(1,100),
        rng.uniform(.5,50),rng.uniform(.3,.99),rng.uniform(.5,.99),rng.uniform(1,100)]
    r=minimize(total,v0,method='Nelder-Mead',options={'maxiter':20000,'maxfev':20000,'xatol':1e-9,'fatol':1e-11})
    if best is None or r.fun<best.fun: best=r
print('P+R best total w =',best.fun,'params',best.x.round(4))
