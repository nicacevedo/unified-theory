"""Finite-memory and finite-power behaviour of the reciprocal pulse coefficient.

Review addition (1 Dec 2026). Numerical exploration, NOT proofs. Units r=theta=1.
Achievable values only: every number is a lower bound for the stated family, not an optimum
over all memories of that size.
(1) Directed-limit (delta->0, f->0) coefficient of m-stage chains with optimized stage rates:
    c_m = max_d sum_j Phi(q prod_{l<=j} d_l/(d_l+r)) / d_j.
(2) One-sided records (blank encodes the unrecorded sign) give the same leading coefficient
    with m+1 states instead of 2m+1; checked with exact f->0 limit formulas.
(3) Next order in L=ln(r/f) for the regularized two-sided chain: coefficient
    g1*L/(alpha*L+c1), c1 = O(1) medium entropy per recorded pulse (stage affinities,
    exit affinity ln(d/delta), pulse write heat). Shows slow (~L^{-1/2}) approach.
"""
import math, warnings
import numpy as np
from scipy.optimize import minimize
warnings.filterwarnings('ignore')

def phi(x):
    x=np.clip(x,-1+1e-16,1-1e-16); return ((1+x)*np.log1p(x)+(1-x)*np.log1p(-x))/2
def I(q): return sum(q**(2*j)/(4*j*j*(2*j-1)) for j in range(1,20000))
def directed(d,q=1.0): return float(np.sum(phi(q*np.cumprod(d/(d+1)))/d))
def optrates(m,q=1.0):
    best=None
    for t in range(5):
        o=minimize(lambda x:-directed(np.exp(x),q),np.log(np.linspace(m,1,m)*(0.5+0.4*t)),method='L-BFGS-B')
        if best is None or o.fun<best.fun: best=o
    return np.exp(best.x), -best.fun

def limit_chain(d,delta,sides=2,q=1.0):
    """Exact f->0 limits (a=p_R/f, z=b_R/f, alpha, c1) for a regularized stage chain.
    sides=2: chains for both signs; sides=1: chain for +, pulse with y=-1 resets to blank."""
    m=len(d); N=sides*m; Ntot=N+1
    T=np.zeros((N,N)); c=np.zeros(N); out=np.zeros(N)
    for s0 in range(0,N,m):
        for j in range(m-1): T[s0+j,s0+j+1]=d[j]; T[s0+j+1,s0+j]=delta*d[j]
        c[s0+m-1]=delta; out[s0+m-1]=d[-1]
    for i in range(N): T[i,i]=-(T[i].sum()+out[i])
    w=delta/Ntot
    kp=np.full(Ntot,w); kp[1]+=1-delta            # index 0 = blank
    km=np.full(Ntot,w); km[1+m if sides==2 else 0]+=1-delta
    uR=(kp+km)[1:]/2; vR=(kp-km)[1:]/2; alpha=uR.sum()
    a=(uR+c)@np.linalg.inv(-T); z=vR@np.linalg.inv(np.eye(N)-T)
    g1=float(np.sum(a*phi(q*z/a)))
    ent=sum(a[i]*T[i,j]*math.log(T[i,j]/T[j,i]) for i in range(N) for j in range(N) if i!=j and T[i,j]>0)
    ent+=alpha*math.log(d[-1]/delta)
    for k in (kp,km): ent+=0.5*float(np.sum(k*np.log(k/k[0])))
    return g1,alpha,ent

I0=I(1.0); assert abs(I0-(math.log(2)-math.pi**2/24))<1e-9
print("(1) optimized directed m-stage coefficient, q=1 (sharp limit %.6f)"%I0)
R={}
for m in (1,2,3,4,8,16,32,64):
    d,c=optrates(m); R[m]=d
    print(f"  m={m:2d}  one-sided states={m+1:2d}  c_m={c:.6f}  fraction={c/I0:.3f}  m*(I0-c_m)={m*(I0-c):.3f}")
# two-state pulse memory of the earlier note: (1/d)Phi(d/(1+d)) at a->0, eta->1 equals c_1
c1=max(phi(d/(1+d))/d for d in np.linspace(0.05,10,20000)); assert abs(c1-directed(R[1]))<1e-6
print("(2) one-sided vs two-sided limits at delta=1e-9:")
for m in (1,2,4):
    g2,a2,_=limit_chain(R[m],1e-9,2); g1_,a1,_=limit_chain(R[m],1e-9,1)
    assert abs(g2/a2-g1_/a1)<1e-6 and abs(g2/a2-directed(R[m]))<1e-5
    print(f"  m={m}: two-sided {g2/a2:.6f} ({2*m+1} states), one-sided {g1_/a1:.6f} ({m+1} states)")
print("(3) best regularized two-sided chain at finite L=ln(r/f) (next-order formula):")
for L in (10,14,20,30,50,100,300,1000,10000):
    best=(0,0,0)
    for m in (1,2,3,4,6,8,12,16,24,32):
        if m not in R: R[m]=optrates(m)[0]
        for delta in np.exp(np.linspace(math.log(1e-10),math.log(0.6),150)):
            g,al,e=limit_chain(R[m],delta,2); v=g*L/(al*L+e)
            if np.isfinite(v) and v>best[0]: best=(v,m,delta)
    print(f"  L={L:6d}  coef={best[0]:.4f}  fraction={best[0]/I0:.3f}  (I0-coef)*sqrt(L)={(I0-best[0])*math.sqrt(L):.2f}  m*={best[1]}  delta*={best[2]:.1e}")
print("All checks passed (numerical exploration; not a proof of optimality).")
