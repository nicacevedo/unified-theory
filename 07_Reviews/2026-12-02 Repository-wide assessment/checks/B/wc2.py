from core import *

import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]))
n=int(sys.argv[2]); u=float(sys.argv[3]); Gu=G(u)[0]
iu=np.triu_indices(n,1); m=len(iu[0])
def unpack(th):
    E0=th[:n]; phi=th[n:2*n]
    kp=np.zeros((n,n)); km=np.zeros((n,n))
    kp[iu]=np.exp(np.clip(th[2*n:2*n+m],-8,8)); km[iu]=np.exp(np.clip(th[2*n+m:2*n+2*m],-8,8))
    return E0,phi,[kp,km]
def obj(th):
    E0,phi,kap=unpack(th)
    try:
        s=stats(passive(n,E0,phi,kap,1e-3),u)
        R=s['J4']/(Gu*s['b'])
        return -R if np.isfinite(R) else 0
    except Exception: return 0
best=0;t0=time.time()
while time.time()-t0<25:
    th0=rng.normal(size=2*n+2*m)*2
    res=minimize(obj,th0,method='Nelder-Mead',options={'maxiter':3000,'xatol':1e-6,'fatol':1e-10})
    if -res.fun>best: best=-res.fun; bth=res.x
print(n,u,'best ratio',best)
np.save(f'best_{sys.argv[1]}.npy',bth)
E0,phi,kap=unpack(bth)
for eps in [1e-3,1e-2,1e-1]:
    s=stats(passive(n,E0,phi,kap,eps),u); print(eps,s['J4'],s['b'],s['J4']/(Gu*s['b']))
print('E0',E0,'phi',phi,'kap+',kap[0][iu],'kap-',kap[1][iu])
