import numpy as np, sys
from scipy.linalg import null_space, expm
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve, expm_multiply
def stat(Q):
    v = null_space(Q.T)[:, 0]; return v/v.sum()
def ep(Q, p):
    s=0.
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if Q[i,j]>0: F,R=p[i]*Q[i,j],p[j]*Q[j,i]; s+=(F-R)*np.log(F/R)
    return s
def make_target(g, q01, q10):
    nz=g.shape[1]; G=np.zeros((2*nz,2*nz))
    for x in range(2):
        G[nz*x:nz*x+nz,nz*x:nz*x+nz]=g[x]
        for z in range(nz): G[nz*x+z,nz*(1-x)+z]=q01 if x==0 else q10
    G-=np.diag(G.sum(1)); return G
def lift(g,q01,q10,eta,delta,L,Rl=.1,tau=.5):
    nz=g.shape[1]; G=make_target(g,q01,q10); U=stat(G); w=ep(G,U)
    pi=U.reshape(2,nz).sum(1); P=U.reshape(2,nz)/pi[:,None]; J=pi[0]*q01; t0=.5*abs(P[0]-P[1]).sum()
    e=np.array([np.zeros(nz),np.sign(P[0]-P[1])/2]); c=J*t0; b0=w/c
    lev=np.arange(-L,L+1); M=len(lev); N=2*nz*M; idx=lambda x,z,l:(nz*x+z)*M+l
    bn=np.where(lev<0,b0-eta,b0+eta); En=lambda x,z,l:-delta*lev[l]+bn[l]*e[x,z]
    Q=lil_matrix((N,N))
    for x in range(2):
        for z in range(nz):
            for l in range(M):
                Q[idx(x,z,l),idx(1-x,z,l)]=q01 if x==0 else q10
                if l+1<M:
                    Q[idx(x,z,l),idx(x,z,l+1)]+=Rl; Q[idx(x,z,l+1),idx(x,z,l)]+=Rl*np.exp(En(x,z,l+1)-En(x,z,l))
        for i in range(nz):
            for j in range(i+1,nz):
                fr,rv=g[x][i,j],g[x][j,i]
                if fr==0: continue
                for l in range(M):
                    a=np.log(fr/rv)+bn[l]*(e[x,j]-e[x,i]); k=int(np.floor(a/delta)); a0,a1=k*delta,(k+1)*delta
                    th=(np.exp(a1)-np.exp(a))/(np.exp(a1)-np.exp(a0))
                    for sh,wt in [(k,th),(k+1,1-th)]:
                        if wt<=0 or not (0<=l+sh<M): continue
                        fw=fr*wt*np.exp(sh*delta-a)
                        Q[idx(x,i,l),idx(x,j,l+sh)]+=fw; Q[idx(x,j,l+sh),idx(x,i,l)]+=fw*np.exp(En(x,j,l+sh)-En(x,i,l))
    Q=csr_matrix(Q); Q=Q-csr_matrix((np.asarray(Q.sum(1)).ravel(),(range(N),range(N))),shape=(N,N))
    A=Q.T.tolil(); A[M//2,:]=0; A[M//2,M//2]=1; rhs=np.zeros(N); rhs[M//2]=1
    p=spsolve(A.tocsc(),rhs); p/=p.sum(); res=abs(p@Q).max()
    vis=np.repeat(np.arange(2*nz),M)
    work=sum(p[idx(x,z,l)]*(q01 if x==0 else q10)*bn[l]*(e[1-x,z]-e[x,z]) for x in range(2) for z in range(nz) for l in range(M))
    pair=np.zeros((2*nz,2*nz)); tp=np.diag(U)@expm(tau*G)
    for yp in range(2*nz):
        ev=expm_multiply(Q*tau,(vis==yp).astype(float))
        for y in range(2*nz): pair[y,yp]=p[vis==y]@ev[vis==y]
    pn=p.reshape(2*nz,M).sum(0)
    return dict(w=w,b0=b0,N=N,work=work,margTV=.5*abs(np.array([p[vis==y].sum() for y in range(2*nz)])-U).sum(),pairTV=.5*abs(pair-tp).sum(),nsd=np.sqrt(pn@lev**2-(pn@lev)**2),res=res,pmin=p.min())
if __name__=='__main__':
    which=sys.argv[1]
    if which=='A5':
        p0=np.array([1/2,1/3,1/6]); rho=np.array([7/12,1/3,1/12])
        g=np.zeros((2,3,3))
        for x,r in enumerate([rho,rho[::-1]]):
            for i in range(3):
                for j in range(3):
                    if i!=j: g[x,i,j]=4*r[j]
        for i in range(3):
            j=(i+1)%3; g[0,i,j]+=(1/12)/p0[i]; g[0,j,i]-=(1/12)/p0[j]
        q=(1.,1.)
    else:
        g=np.array([[[0,2.],[1.,0]],[[0,1.],[3.,0]]]); q=(1.,1.)
    for eta,delta,L in [(1,.5,256),(.5,.25,512),(.25,.125,1500),(.125,.08,3000)]:
        print(which,eta,delta,L,{k:round(float(v),6) for k,v in lift(g,*q,eta,delta,L).items()},flush=True)
