"""D4 review-compatible schedule and counter-target; floating-point path-coupling bound."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from math import exp, log, floor

p=np.array([[1/2,1/3,1/6],[1/6,1/3,1/2]])
rho=np.array([[7/12,1/3,1/12],[1/12,1/3,7/12]])
g=np.array([np.tile(4*r,(3,1)) for r in rho]); U=p.ravel()/2
for x in range(2): np.fill_diagonal(g[x],0)
for i in range(3):
    j=(i+1)%3; g[0,i,j]+=1/(12*p[0,i]); g[0,j,i]-=1/(12*p[0,j])

import sys
which=sys.argv[1] if len(sys.argv)>1 else 'A5'
if which=='G2': g=np.array([[[0,2.],[1.,0]],[[0,1.],[3.,0]]])
nz=g.shape[1]; nv=2*nz
G=np.zeros((nv,nv))
for x in range(2):
    G[nz*x:nz*(x+1),nz*x:nz*(x+1)]=g[x]
    for z in range(nz): G[nz*x+z,nz*(1-x)+z]=1
G-=np.diag(G.sum(1)); mat=G.T.copy(); mat[-1]=1.; rhs=np.zeros(nv); rhs[-1]=1.; U=np.linalg.solve(mat,rhs)
diff=U[:nz]-U[nz:]; E=np.array([np.zeros(nz),np.where(abs(diff)<1e-14,0.,np.sign(diff))/2])
w=sum(U[nz*x+i]*g[x,i,j]*log(g[x,i,j]/g[x,j,i]) for x in range(2) for i in range(nz) for j in range(nz) if i!=j)
c=sum(U[nz*x+i]*(E[1-x,i]-E[x,i]) for x in range(2) for i in range(nz)); t0=w/c; K=g.sum(2).max(); A=sum(U[nz*x+i]*g[x,i].sum() for x in range(2) for i in range(nz))
print(which,'w,c,Bcrit,K,A:',w,c,t0,K,A,flush=True)
def split(f,r,a,delta):
    k=floor(a/delta); lo=k*delta; hi=lo+delta
    t=np.clip((exp(hi)-exp(a))/(exp(hi)-exp(lo)),0,1)
    return [(k,f*t*exp(lo-a),r*t),(k+1,f*(1-t)*exp(hi-a),r*(1-t))]
def build(eta,delta,L,R=.1):
    m=2*L+1; N=nv*m; levels=np.arange(-L,L+1); ts=np.where(levels<0,t0-eta,t0+eta)
    energies=(-delta*levels[None,:]+E.ravel()[:,None]*ts).ravel(); visible=np.repeat(np.arange(nv),m)
    edges={}; shifts=[]; drifts=[]
    def add(i,j,r):
        if r>0: edges[i,j]=edges.get((i,j),0.)+r
    for sign in [-1,1]:
        t=t0+sign*eta; drift=delta*R*(1-exp(-delta))
        for x in range(2):
            for i in range(nz):
                for j in range(i+1,nz):
                    f,r=g[x,i,j],g[x,j,i]; a=log(f/r)+t*(E[x,j]-E[x,i]); ch=split(f,r,a,delta)
                    assert abs(sum(fw for k,fw,rv in ch)-f)<1e-10
                    assert abs(sum(rv for k,fw,rv in ch)-r)<1e-10
                    drift+=sum(delta*k*(U[nz*x+i]*fw-U[nz*x+j]*rv) for k,fw,rv in ch)
                    shifts.extend(k for k,fw,rv in ch if fw>0)
        excess=drift-(w-t*c)-delta*R*(1-exp(-delta))
        assert -1e-10<=excess<=A*delta**2/8+1e-10
        drifts.append(drift)
    assert drifts[0]>0>drifts[1],drifts
    for y in range(nv):
        x,z=divmod(y,nz)
        for l,n in enumerate(levels):
            i=y*m+l; add(i,(nz*(1-x)+z)*m+l,1.)
            if l+1<m:
                j=i+1; add(i,j,R); add(j,i,R*exp(energies[j]-energies[i]))
            for zz in range(z+1,nz):
                f,r=g[x,z,zz],g[x,zz,z]; a=log(f/r)+ts[l]*(E[x,zz]-E[x,z])
                for k,fw,rv in split(f,r,a,delta):
                    if fw>0 and 0<=l+k<m:
                        j=(nz*x+zz)*m+l+k; add(i,j,fw); add(j,i,fw*exp(energies[j]-energies[i]))
    rows=[];cols=[];vals=[]; exits=np.zeros(N); projected=np.zeros((N,nv)); err=0.
    for (i,j),rate in edges.items():
        rows.append(i);cols.append(j);vals.append(rate);exits[i]+=rate
        if visible[i]//nz==visible[j]//nz:
            err=max(err,abs(log(rate/edges[j,i])-(energies[i]-energies[j])))
        if visible[i]!=visible[j]: projected[i,visible[j]]+=rate
    Q=coo_matrix((vals+list(-exits),(rows+list(range(N)),cols+list(range(N)))),shape=(N,N)).tocsr(); assert err<1e-10
    # Fix one component to one, solve, then normalize (avoids dense row).
    mat=Q.T.tolil(); mat[L,:]=0.; mat[L,L]=1.; rhs=np.zeros(N); rhs[L]=1.; stat=spsolve(mat.tocsc(),rhs); stat/=stat.sum()
    assert stat.min()>-1e-9 and abs(stat.sum()-1)<1e-9 and max(abs(stat@Q))<1e-8
    marg=stat.reshape(nv,m).sum(1); target=G[visible].copy(); target[np.arange(N),visible]=0
    hazard=stat@abs(projected-target).sum(1); tv=abs(marg-U).sum()/2
    work=sum(stat[y*m+l]*(energies[((y+nz)%nv)*m+l]-energies[y*m+l]) for y in range(nv) for l in range(m))
    d=max(map(abs,shifts)); boundary=stat.reshape(nv,m)[:,:d].sum()+stat.reshape(nv,m)[:,-d:].sum()
    return [N//2,t0+eta,drifts[0],drifts[1],tv,hazard,min(1,tv+hazard),work,max(exits)-1,boundary]

print('eta delta L: N B drift- drift+ marginalTV mismatchRate H1bound work exitcap boundary')
for eta,delta,L in [(.125,.08,3000),(.06,.06**.75,1500),(.03,.03**.75,3000),(.015,.015**.75,6000),(.0075,.0075**.75,12000)]:
    print(eta,delta,L,*[f'{v:.9g}' for v in build(eta,delta,L)],flush=True)
if which=='A5':
    print('Wider reservoirs at proof-compatible parameters')
    for eta,L in [(.06,3000),(.03,9000),(.015,18000)]:
        print(eta,eta**.75,L,*[f'{v:.9g}' for v in build(eta,eta**.75,L)],flush=True)
