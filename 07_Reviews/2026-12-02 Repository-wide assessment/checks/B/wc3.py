from core import *
from mpstats import stats_mp, mp
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]))
n=int(sys.argv[2]); u=float(sys.argv[3]); Gu=G(u)[0]; eps=1e-2
iu=np.triu_indices(n,1); m=len(iu[0])
def unpack(th):
    E0=th[:n]; phi=th[n:2*n].copy()
    p0=np.exp(-E0-np.max(-E0)); p0/=p0.sum()
    phi=phi-np.sum(p0*phi); phi/=np.sqrt(np.sum(p0*phi**2))
    kp=np.zeros((n,n)); km=np.zeros((n,n))
    kp[iu]=np.exp(np.clip(th[2*n:2*n+m],-6,6)); km[iu]=np.exp(np.clip(th[2*n+m:2*n+2*m],-6,6))
    return np.clip(E0,-6,6),phi,[kp,km]
def obj(th):
    E0,phi,kap=unpack(th)
    try:
        s=stats(passive(n,E0,phi,kap,eps),u)
        if s['b']<1e-9: return 0
        R=s['J4']/(Gu*s['b'])
        return -R if np.isfinite(R) else 0
    except Exception: return 0
best=0;t0=time.time()
while time.time()-t0<float(sys.argv[4]):
    th0=rng.normal(size=2*n+2*m)*2
    res=minimize(obj,th0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-7,'fatol':1e-12})
    if -res.fun>best: best=-res.fun; bth=res.x
E0,phi,kap=unpack(bth)
K=passive(n,E0,phi,kap,eps)
Kmp=[[[mp.mpf(float(K[a][i,j])) for j in range(n)] for i in range(n)] for a in range(2)]
sig,J4=stats_mp(Kmp,u)
print(n,u,'float best',best,'mp ratio',J4/(Gu*sig), 'b',sig)
