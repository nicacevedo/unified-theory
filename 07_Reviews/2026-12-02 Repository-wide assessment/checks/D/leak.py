import numpy as np
def ev(u,v,eps):
    t=(.5+v)/(.5+u); h=(.5+eps*v)/(.5+eps*u); N=1+2*t+t*h
    a=(1-t*h)/N; c=(1-2*t+t*h)/N
    A=(2*v+2*t*(u+eps*v)+2*t*h*eps*u)/N
    return a,c,A,a*np.log(u/v)
for eps in [0.001,0.003,0.005,0.01,0.02,0.05]:
    best=None
    for u in np.linspace(1,200,800):
        for v in np.linspace(0.01,u,400):
            a,c,A,w=ev(u,v,eps)
            if a>=.5 and c>=.5 and A<=20 and (best is None or w<best[0]): best=(w,u,v,a,c,A)
    print(eps,best)
