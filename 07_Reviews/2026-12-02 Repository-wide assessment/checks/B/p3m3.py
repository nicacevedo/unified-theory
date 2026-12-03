from core import *
from d6 import triple
import numpy as np
Kp=np.ones((3,3)); np.fill_diagonal(Kp,0); Kp[0,1]=2
Km=np.ones((3,3)); np.fill_diagonal(Km,0)
K=[Kp,Km]; h=0.5
s=stats(K,h); print('b',s['b'],5/93*np.log(2))
Q=joint(K); p=s['p']; A=sum(p[a*3+i]*K[a][i,j] for a in range(2) for i in range(3) for j in range(3) if i!=j); print('A',A,66/31)
T,_=triple(K,h); PY=np.stack([T[0,0]+T[1,1], T[0,1]+T[1,0]]); pz=PY.sum(0); EY=(PY[0]-PY[1])/pz; rho=np.exp(-h)
print('D',np.sum(pz*(EY-rho)**2)/(1-rho**2))
# M3 two bits
def bitsK(g1,e1,g2,e2):
    # states (s1,s2) in {+,-}^2 ; bit i flips to s at rate g(1+ s x e)/2
    st=[(1,1),(1,-1),(-1,1),(-1,-1)]; K=[]
    for x in [1,-1]:
        k=np.zeros((4,4))
        for i,(a,b) in enumerate(st):
            for j,(c,d) in enumerate(st):
                if a!=c and b==d: k[i,j]=g1*(1+c*x*e1)/2
                if b!=d and a==c: k[i,j]=g2*(1+d*x*e2)/2
        K.append(k)
    return K
K=bitsK(200,0.95,0.3926,0.95)
for hh in [1e-9,3]:
    s=stats(K,hh); print('h',hh,'C',s['C'],'b',s['b'])
