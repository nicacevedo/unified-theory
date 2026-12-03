import numpy as np
from scipy.optimize import minimize_scalar, minimize
Phi=lambda s: 0.5*((1+s)*np.log1p(s)+(1-s)*np.log1p(-s))
F=lambda z: Phi(z)/z
res=minimize_scalar(lambda z: -(1-z)*F(z),bounds=(1e-6,1-1e-9),method='bounded')
I0=np.log(2)-np.pi**2/24
print("K=2 z*",res.x,"coef",-res.fun,"frac",-res.fun/I0)
# general K lower sum best partition for log score
for K in [2,3,5,10,20,50]:
    m=K-1
    def neg(y):
        z=np.sort(1/(1+np.exp(-y)))[::-1]; zz=np.concatenate([[1.0],z])
        return -sum((zz[j-1]-zz[j])*F(zz[j]) for j in range(1,m+1))
    best=min((minimize(neg,np.random.default_rng(s).normal(0,2,m),method='Nelder-Mead' if m<4 else 'BFGS') for s in range(5)),key=lambda r:r.fun)
    print(K,-best.fun/I0, "squared 1-1/K check:")
# squared: brute check K=3 for F(z)=z
from itertools import product
g=np.linspace(0,1,401); b=0
for z1 in g:
    for z2 in g[g<=z1]:
        b=max(b,(1-z1)*z1+(z1-z2)*z2)
print("squared K=3 best lower sum",b," theory (1/2)(1-1/3)=",(1/2)*(2/3))
# pulse two-state exact formulas
r=1.;d=1.;a=1.;eta=0.6
for f in [1e-3,1e-5,1e-7]:
    eps=a*f
    Q=np.zeros((4,4)) # states (y,m) idx y in{+,-}*2+m
    idx=lambda y,m:(0 if y>0 else 2)+m
    for y in (1,-1):
        for m in (0,1):
            i=idx(y,m); Q[i,idx(-y,m)]+=r/2
            Q[i,idx(y,1-m)]+= (d*eps if m==0 else d)
            k1=(1+eta*y)/2
            # pulse: to 1 w.p. k1, to 0 w.p. 1-k1
            if m==0: Q[i,idx(y,1)]+=f*k1
            else: Q[i,idx(y,0)]+=f*(1-k1)
    np.fill_diagonal(Q,-Q.sum(1))
    A=np.vstack([Q.T,np.ones(4)]);bb=np.zeros(5);bb[-1]=1
    pi=np.linalg.lstsq(A,bb,rcond=None)[0]
    s=pi[idx(1,1)]+pi[idx(-1,1)]; t=pi[idx(1,1)]-pi[idx(-1,1)]
    s_th=(d*eps+f/2)/(d*(1+eps)+f); t_th=f*eta/(2*(r+d*(1+eps)+f))
    print(f, s/s_th, t/t_th, (t**2/(s*(1-s)))/f, eta**2/(4*(a+1/(2*d))*(r+d)**2))
