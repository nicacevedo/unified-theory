import numpy as np, mpmath as mp
from scipy.integrate import quad
# I_0 check
Phi=lambda s: 0.5*((1+s)*np.log1p(s)+(1-s)*np.log1p(-s)) if s<1 else np.log(2)
print("I0 numeric", quad(lambda t: Phi(np.exp(-t)),0,60,limit=200)[0], "closed", np.log(2)-np.pi**2/24)
# RO1 random search: two-state memory, held sensor, states (Y,Z,M) 8 states
rng=np.random.default_rng(1)
def stat(r,f,eta,W):  # W[z] 2x2 generator for z in (+1,-1)
    idx=lambda y,z,m: ((y>0)*4+(z>0)*2+m)
    Q=np.zeros((8,8))
    for y in (1,-1):
      for z in (1,-1):
        for m in (0,1):
          i=idx(y,z,m)
          Q[i,idx(-y,z,m)]+=r/2
          Q[i,idx(y,-z,m)]+=f*(1-eta*y*z)/2
          Wz=W[0] if z>0 else W[1]
          Q[i,idx(y,z,1-m)]+=Wz[m,1-m]
    np.fill_diagonal(Q,-Q.sum(1))
    A=np.vstack([Q.T,np.ones(8)]); bb=np.zeros(9); bb[-1]=1
    pi=np.linalg.lstsq(A,bb,rcond=None)[0]
    s=[]
    for m in (0,1):
        pm=sum(pi[idx(y,z,m)] for y in (1,-1) for z in (1,-1))
        ym=sum(y*pi[idx(y,z,m)] for y in (1,-1) for z in (1,-1))
        s.append(abs(ym/pm))
    return max(s)
worst=0;worst2=0
for k in range(20000):
    r=1; x=10**rng.uniform(-4,0.5); f=x; eta=1 if rng.random()<0.5 else rng.uniform(0.1,1)
    W=[]
    for z in range(2):
        a,b=10**rng.uniform(-4,5,2)
        W.append(np.array([[0,a],[b,0]]))
    try: s=stat(r,f,eta,W)
    except Exception: continue
    worst=max(worst,s/(eta*x*(1+x))); worst2=max(worst2,s/(eta*x/(1+x)))
print("max ratio to upper ηx(1+x):",worst," to ηx/(1+x):",worst2)
