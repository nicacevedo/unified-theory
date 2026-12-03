from core import *
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def passive(n,E0,phi,kap,eps):
    K=[]
    for a,x in enumerate([1,-1]):
        E=E0-eps*x*phi
        k=np.zeros((n,n))
        for i in range(n):
            for j in range(n):
                if i!=j: k[i,j]=kap[a][min(i,j),max(i,j)]*np.exp(-(E[j]-E[i])/2)
        K.append(k)
    return K
# (1) check R1 formula on x-independent barriers
n=3
E0=rng.normal(size=n); phi=rng.normal(size=n)
kap0=np.exp(rng.normal(size=(n,n))); kap=[kap0,kap0]
h=1.0
eps=1e-3
s=stats(passive(n,E0,phi,kap,eps),h)
# theory
p0=np.exp(-E0);p0/=p0.sum()
L=np.zeros((n,n))
for i in range(n):
    for j in range(n):
        if i!=j: L[i,j]=kap0[min(i,j),max(i,j)]*np.exp(-(E0[j]-E0[i])/2)
L-=np.diag(L.sum(1))
D=np.diag(np.sqrt(p0)); S=D@L@np.linalg.inv(D); S=(S+S.T)/2
w,V=np.linalg.eigh(S)
idx=np.argsort(w)[:-1]
bt=0;Ct=0
for k in idx:
    lam=-w[k]; v=V[:,k]/np.sqrt(p0)  # p0-orthonormal
    c=np.sum(p0*phi*v)
    q=lam/(lam+1); bt+=c**2*q; Ct+=c**2*fh(lam,h)**2
print('R1 check b/eps^2',s['b']/eps**2,bt,' C/eps^2',s['C']/eps**2,Ct)
# (2) O(1) x-dependent barriers, weak energy coupling: random search for J4/(G b)
Gh={u:G(u)[0] for u in [0.25,0.5,1,2]}
best={u:0 for u in Gh}
for trial in range(400):
    n=rng.integers(2,5)
    E0=rng.normal(size=n)*2; phi=rng.normal(size=n)
    kap=[np.exp(rng.normal(size=(n,n))*3), np.exp(rng.normal(size=(n,n))*3)]
    for u in Gh:
        try:
            s=stats(passive(n,E0,phi,kap,1e-3),u)
            R=s['J4']/(Gh[u]*s['b'])
            if R>best[u]: best[u]=R
        except Exception as e: pass
print('random O(1)-barrier weak-coupling max ratio',best)
