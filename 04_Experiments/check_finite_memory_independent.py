# Independent adversarial tests of the finite-memory and kinetic converses (fair binary telegraph, perfect obs).
import numpy as np, math
from scipy.optimize import minimize
rng=np.random.default_rng(7)
def phi(x):
    x=np.clip(x,-1+1e-15,1-1e-15); return ((1+x)*np.log1p(x)+(1-x)*np.log1p(-x))/2
def stationary(K,W,Ky,f,r):
    # joint generator on (y,i), y in {+1,-1}
    Q=np.zeros((2*K,2*K))
    for a,y in enumerate((1,-1)):
        Q[a*K:(a+1)*K,a*K:(a+1)*K]=W+f*(Ky[a]-np.eye(K))
    Q[:K,K:]+=np.eye(K)*r/2; Q[K:,:K]+=np.eye(K)*r/2
    np.fill_diagonal(Q,0); np.fill_diagonal(Q,-Q.sum(1))
    A=np.vstack([Q.T,np.ones(2*K)]); rhs=np.zeros(2*K+1); rhs[-1]=1
    pi=np.linalg.lstsq(A,rhs,rcond=None)[0]; return pi[:K],pi[K:]
def lower_sum(z,F):  # z decreasing positives, z0=1
    zz=np.concatenate([[1.0],z]); return sum((zz[j-1]-zz[j])*F(zz[j]) for j in range(1,len(zz)))
Fsq=lambda z:z; Fphi=lambda z:phi(z)/z
def best_partition(m,F):
    if m==0: return 0.0
    best=0
    for t in range(4):
        x0=np.linspace(0.9,0.1,m)*(0.8+0.1*t)
        o=minimize(lambda x:-lower_sum(np.sort(np.clip(x,1e-9,1))[::-1],F),x0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-10,'fatol':1e-13})
        best=max(best,-o.fun)
    return best
cstar={(m,n):best_partition(m,F) for m in range(0,7) for n,F in (('sq',Fsq),('phi',Fphi))}
viol1=viol2=0; worst1=worst2=-1; N=0
for trial in range(4000):
    K=rng.integers(2,7); r=1.0; f=10**rng.uniform(-4,1)
    W=np.exp(rng.uniform(-4,4,(K,K)))*(rng.random((K,K))<0.7); np.fill_diagonal(W,0); W-=np.diag(W.sum(1))
    Ky=[]
    for a in range(2):
        M=rng.random((K,K))**3*(rng.random((K,K))<0.6)+1e-12; Ky.append(M/M.sum(1,keepdims=True))
    pp,pm=stationary(K,W,Ky,f,r); p=pp+pm; b=pp-pm
    if p.min()<1e-13: continue
    m=b/p; u=pp@Ky[0]+pm@Ky[1]; N+=1
    for name,g,F in (('sq',lambda x:x*x,Fsq),('phi',phi,Fphi)):
        for s in (1,-1):
            idx=[i for i in range(K) if s*m[i]>1e-14]
            if not idx: continue
            G=sum(p[i]*g(s*m[i]) for i in idx)
            z=np.sort([s*m[i] for i in idx])[::-1]; uA=u[idx].sum()
            bound=f/r*uA*lower_sum(z,F)          # exact cut/Abel inequality
            bound2=f/r*uA*cstar[(len(idx),name)]  # partition optimum of that order
            worst1=max(worst1,(G-bound)/max(G,1e-300)); worst2=max(worst2,(G-bound2)/max(G,1e-300))
            viol1+=G>bound*(1+1e-7)+1e-15; viol2+=G>bound2*(1+1e-5)+1e-15
print(f"Test 1 (posterior-cut + Abel, exact at every f): {N} random memories, violations={viol1}, max rel excess={worst1:.2e}")
print(f"         vs optimal partition of same order: violations={viol2}, max rel excess={worst2:.2e}")
# Test 2: kinetic count-mixture bound C_M <= a rho^2/(1-t rho^2) for exit rates <= Gamma
viol=0; worst=-1; tight=0
for trial in range(4000):
    K=rng.integers(2,9); r=1.0; f=10**rng.uniform(-4,1); Gam=10**rng.uniform(-1.5,1.5)
    W=rng.random((K,K))*(rng.random((K,K))<0.7); np.fill_diagonal(W,0)
    W*= Gam*rng.uniform(0.2,1)/max(W.sum(1).max(),1e-12); W-=np.diag(W.sum(1))
    Ky=[]
    for a in range(2):
        M=rng.random((K,K))**3+1e-12; Ky.append(M/M.sum(1,keepdims=True))
    pp,pm=stationary(K,W,Ky,f,r); p=pp+pm; b=pp-pm
    if p.min()<1e-13: continue
    C=np.sum(b*b/p); rho=(Gam+f)/(Gam+f+r); a=f/(Gam+f); t=Gam/(Gam+f)
    B=a*rho**2/(1-t*rho**2); worst=max(worst,C/B); viol+=C>B*(1+1e-8)
print(f"Test 2 (rate-capped count-mixture bound): violations={viol}, max C_M/bound={worst:.4f}")
# Test 3: closed forms
I0=math.log(2)-math.pi**2/24
for K in (2,3,5,10):
    print(f"  K={K}: squared partition optimum={cstar[(K-1,'sq')] if K-1<7 else 'n/a'} vs (1-1/K)/2={(1-1/K)/2:.6f}" if K-1<7 else "")
print("  K=2 log coefficient", round(cstar[(1,'phi')],9), "fraction", round(cstar[(1,'phi')]/I0,9))
print("  K=5 log partition optimum", round(cstar[(4,'phi')],6), "(my directed-chain rate optimum last review: 0.218217)")
