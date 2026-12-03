from core import *
from d6 import triple
from scipy.optimize import minimize
import numpy as np,time
rng=np.random.default_rng(3)
def DB(th,h):
    r_=np.exp(np.clip(th,-14,8))
    K=[np.array([[0,r_[0]],[r_[1],0]]),np.array([[0,r_[2]],[r_[3],0]])]
    s=stats(K,h); T,_=triple(K,h); PY=np.stack([T[0,0]+T[1,1], T[0,1]+T[1,0]]); pz=PY.sum(0); EY=(PY[0]-PY[1])/pz; rho=np.exp(-h)
    D=np.sum(pz*(EY-rho)**2)/(1-rho**2); return D/s['b'], s['b']
for h in [0.5,1,2,4]:
    best=0;t0=time.time()
    while time.time()-t0<30:
        res=minimize(lambda t:(-DB(t,h)[0] if DB(t,h)[1]>1e-4 else 0),rng.normal(size=4)*3,method='Nelder-Mead',options={'maxiter':3000})
        if -res.fun>best: best=-res.fun; bb=DB(res.x,h)[1]
    print(h,best,bb)
