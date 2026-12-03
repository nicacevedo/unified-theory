import numpy as np
from scipy.optimize import minimize
def ev(x,eps):
    u,v=np.exp(x)
    t=(.5+v)/(.5+u); h=(.5+eps*v)/(.5+eps*u); N=1+2*t+t*h
    a=(1-t*h)/N; c=(1-2*t+t*h)/N
    A=(2*v+2*t*(u+eps*v)+2*t*h*eps*u)/N
    return a,c,A,a*np.log(u/v)
for eps in [0.001,0.0015,0.002,0.0025]:
    best=9
    for x0 in [(np.log(u),np.log(v)) for u in [10,20,30,40] for v in [2,4,6,8]]:
        r=minimize(lambda x:ev(x,eps)[3],x0,constraints=[{'type':'ineq','fun':lambda x:ev(x,eps)[0]-.5},{'type':'ineq','fun':lambda x:ev(x,eps)[1]-.5},{'type':'ineq','fun':lambda x:20-ev(x,eps)[2]}],method='SLSQP')
        if r.success: best=min(best,r.fun)
    print(eps,best)
