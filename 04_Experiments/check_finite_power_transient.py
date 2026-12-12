"""Finite-horizon diagnostics for the certified K8 witness (float illustrations).
No preparation charge or transient resource optimum is asserted.
"""
import numpy as np
from scipy.linalg import expm, solve
from scipy.optimize import brentq
from sweep_finite_power import reset
K=8;f=2.82e-6;par=[.2,.01,.2,1.];B=1e-4;s=20.
C,h,p,b,ds=reset(f,K,None,par);C*=f
rev,noise,leak,scale=par
W=np.zeros((K,K))
for j in range(1,K-1):W[j,j+1]=ds[j-1];W[j+1,j]=rev*ds[j-1]
W[-1,0]=ds[-1];W[0,-1]=f*leak;W-=np.diag(W.sum(1))
km=np.full(K,noise/K);km[0]+=1-noise;kp=np.full(K,noise/K);kp[1]+=1-noise
Q=np.kron([[-.5,.5],[.5,-.5]],np.eye(K))
for i,k in enumerate((km,kp)):Q[i*K:(i+1)*K,i*K:(i+1)*K]+=W+f*(k[None,:]-np.eye(K))
U0=np.zeros(2*K);U0[[0,K]]=.5
for t in [.1,1,3,5,10,20]:
 U=(U0@expm(t*Q)).reshape(2,K);pt=U.sum(0);bt=U[1]-U[0]
 Ct=np.sum(bt*bt/pt);assert np.all(U>=0);print('blank horizon',t,'C/Cstat',Ct/C,'rare mass',pt[1:].sum())
# Kill process on first entry into a nonblank memory label.
A=np.array([[-.5,.5],[.5,-.5]])-np.diag(f*np.array([leak+km[1:].sum(),leak+kp[1:].sum()]))
init=np.array([.5,.5]);ones=np.ones(2)
mean=float(init@solve(-A,ones));quant=brentq(lambda t:init@expm(t*A)@ones-.05,0,10*mean)
print('stationary rare mass',p[1:].sum(),'mean first nonblank time',mean,'95% first entry time',quant)
for eta in (1,.8,.5,.2,0):
 def res(lf):
  ft=np.exp(lf);return ft*(s+reset(ft,K,None,par,eta)[1])-B
 ft=np.exp(brentq(res,np.log(B/s)-30,np.log(B/s)));c,heat,*_=reset(ft,K,None,par,eta)
 c0=reset(ft,K,None,par,1)[0];assert abs(c-eta*eta*c0)<1e-12
 print('accuracy',eta,'f',ft,'C',ft*c,'P',ft*(s+heat))
