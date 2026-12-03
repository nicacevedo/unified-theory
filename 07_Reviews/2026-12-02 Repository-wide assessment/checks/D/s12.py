import numpy as np, itertools
from fractions import Fraction as Fr
def full(u,v,eps):
    S=[-1,1]; st=[(x1,x2,z1,z2) for x1 in S for x2 in S for z1 in S for z2 in S]; ix={s:i for i,s in enumerate(st)}
    Q=np.zeros((16,16)); dev=[]
    for s in st:
        x1,x2,z1,z2=s
        Q[ix[s],ix[(-x1,x2,z1,z2)]]+=.5; Q[ix[s],ix[(x1,-x2,z1,z2)]]+=.5
        for k in (0,1):
            other_mis = (s[3-k]!=s[1-k])  # other bit mismatch
            m = s[2+k]!=s[k]
            rate=(u if m else v)*(eps if other_mis else 1)
            t=list(s); t[2+k]=-t[2+k]; t=tuple(t)
            if rate>0: Q[ix[s],ix[t]]+=rate; dev.append((ix[s],ix[t],rate,m))
    np.fill_diagonal(Q,-Q.sum(1))
    A=np.vstack([Q.T,np.ones(16)]); b=np.zeros(17); b[-1]=1
    p=np.linalg.lstsq(A,b,rcond=None)[0]
    def cap(fn):
        tot=0
        for z in itertools.product(S,S):
            w=[p[ix[x+z]] for x in itertools.product(S,S)]
            m=sum(wi*fn(*x) for wi,x in zip(w,itertools.product(S,S)))/sum(w); tot+=sum(w)*m*m
        return tot
    act=sum(p[i]*r for i,j,r,m in dev)
    work=sum(p[i]*r*(np.log(u/v) if m else -np.log(u/v)) for i,j,r,m in dev)
    return cap(lambda a,b:a),cap(lambda a,b:a*b),act,work
for eps in [0,1e-4,1e-3,0.01,0.1,1]:
    u,v=38,7.1
    t=(.5+v)/(.5+u); h=(.5+eps*v)/(.5+eps*u); N=1+2*t+t*h
    a=(1-t*h)/N; c=(1-2*t+t*h)/N
    actf=(2*v+2*t*(u+eps*v)+2*t*h*eps*u)/N
    print(eps, full(u,v,eps), 'formula', a*a, c*c, actf, a*np.log(u/v), 'c-a2',c-a*a, 4*t*(h-t)/N**2)
