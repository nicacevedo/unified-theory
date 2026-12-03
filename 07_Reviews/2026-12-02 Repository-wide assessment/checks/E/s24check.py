import numpy as np, itertools
from fractions import Fraction
n=3; r=1.0; gam=2.0; eta=0.5; lam=1.0; beta=0.5
def build(model):
    signs=list(itertools.product([1,-1],repeat=n))
    tuples=[t for t in signs if np.prod(t)==1] if model=='A' else signs
    states=[(ph,ti,x,m) for ph in range(n) for ti in range(len(tuples)) for x in (1,-1) for m in (1,-1)]
    ix={s:i for i,s in enumerate(states)}; N=len(states); Q=np.zeros((N,N))
    for (ph,ti,x,m) in states:
        i=ix[(ph,ti,x,m)]
        for d in (1,-1):
            ph2=(ph+d)%n
            if {ph,ph2}=={n-1,0}:
                for tj in range(len(tuples)): Q[i,ix[(ph2,tj,x,m)]]+=0.5/len(tuples)
            else: Q[i,ix[(ph2,ti,x,m)]]+=0.5
        Q[i,ix[(ph,ti,-x,m)]]+=r/2
        Q[i,ix[(ph,ti,x,-m)]]+=gam*(1-eta*x*m)/2
    Z=np.array([s[3]*tuples[s[1]][s[0]] for s in states]); X=np.array([s[2] for s in states])
    np.fill_diagonal(Q,0); np.fill_diagonal(Q,-Q.sum(1))
    return Q,Z,X
def stat(Q):
    N=Q.shape[0]; A=np.vstack([Q.T,np.ones(N)]); b=np.zeros(N+1); b[-1]=1
    return np.linalg.lstsq(A,b,rcond=None)[0]
res={}
for model in 'AB':
    Q,Z,X=build(model); N=len(Z)
    # full chain with 3 readers
    R=list(itertools.product([1,-1],repeat=3)); M=N*8
    F=np.zeros((M,M))
    for s in range(N):
        for ri,rv in enumerate(R):
            a=s*8+ri
            for s2 in np.nonzero(Q[s])[0]:
                if s2!=s: F[a,s2*8+ri]+=Q[s,s2]
            for j in range(3):
                rv2=list(rv); rv2[j]=-rv[j]; F[a,s*8+R.index(tuple(rv2))]+=lam*(1-beta*Z[s]*rv[j])/2
    np.fill_diagonal(F,0); np.fill_diagonal(F,-F.sum(1))
    P=stat(F)
    Xf=np.repeat(X,8); Rf=np.array([R[i%8] for i in range(M)])
    tau=np.sum(P*Xf*Rf[:,0]*Rf[:,1]*Rf[:,2]); c=np.sum(P*Rf[:,0]*Rf[:,1])
    # pair-law transform P(lambda)
    p=stat(Q); Pz=(p*Z)@(lam*np.linalg.solve(lam*np.eye(N)-Q,Z))
    res[model]=(tau,c,Pz,N)
    print(model,N,'tau',tau,'c',c,'P',Pz, 'E[X R1]',np.sum(P*Xf*Rf[:,0]),'E[XR1R2]',np.sum(P*Xf*Rf[:,0]*Rf[:,1]))
print('claimed tau',40031/274790448,'c',8131/113832,'P',8131/28458)
tau,c=res['A'][0],res['A'][1]
print('capacity',tau**2*(1/(4*(1+3*c))+3/(4*(1-c))))
