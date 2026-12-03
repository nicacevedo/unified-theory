"""Author checks: passive stationary power frontier, not interval certification."""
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
G=np.zeros((6,6)); E=np.array([[0.,0.,0.],[.5,0.,-.5]])
for x in range(2):
    G[3*x:3*x+3,3*x:3*x+3]=g[x]
    for z in range(3): G[3*x+z,3*(1-x)+z]=1
G-=np.diag(G.sum(1)); assert np.allclose(U@G,0)
w=sum(U[3*x+i]*g[x,i,j]*log(g[x,i,j]/g[x,j,i]) for x in range(2) for i in range(3) for j in range(3) if i!=j)
c=sum(U[3*x+i]*(E[1-x,i]-E[x,i]) for x in range(2) for i in range(3)); t0=w/c; K=g.sum(2).max(); A=sum(U[3*x+i]*g[x,i].sum() for x in range(2) for i in range(3))
print('w,c,Bcrit,K,A:',w,c,t0,K,A)
def split(f,r,a,delta):
    k=floor(a/delta); lo=k*delta; hi=lo+delta
    t=np.clip((exp(hi)-exp(a))/(exp(hi)-exp(lo)),0,1)
    return [(k,f*t*exp(lo-a),r*t),(k+1,f*(1-t)*exp(hi-a),r*(1-t))]
def build(eta,delta,L,R=.1):
    m=2*L+1; N=6*m; levels=np.arange(-L,L+1); ts=np.where(levels<0,t0-eta,t0+eta)
    energies=(-delta*levels[None,:]+E.ravel()[:,None]*ts).ravel(); visible=np.repeat(np.arange(6),m)
    edges={}; shifts=[]; drifts=[]
    def add(i,j,r):
        if r>0: edges[i,j]=edges.get((i,j),0.)+r
    for sign in [-1,1]:
        t=t0+sign*eta; drift=delta*R*(1-exp(-delta))
        for x in range(2):
            for i in range(3):
                for j in range(i+1,3):
                    f,r=g[x,i,j],g[x,j,i]; a=log(f/r)+t*(E[x,j]-E[x,i]); ch=split(f,r,a,delta)
                    assert abs(sum(fw for k,fw,rv in ch)-f)<1e-10
                    assert abs(sum(rv for k,fw,rv in ch)-r)<1e-10
                    drift+=sum(delta*k*(U[3*x+i]*fw-U[3*x+j]*rv) for k,fw,rv in ch)
                    shifts.extend(k for k,fw,rv in ch if fw>0)
        excess=drift-(w-t*c)-delta*R*(1-exp(-delta))
        assert -1e-10<=excess<=A*delta**2/8+1e-10
        drifts.append(drift)
    assert drifts[0]>0>drifts[1],drifts
    for y in range(6):
        x,z=divmod(y,3)
        for l,n in enumerate(levels):
            i=y*m+l; add(i,(3*(1-x)+z)*m+l,1.)
            if l+1<m:
                j=i+1; add(i,j,R); add(j,i,R*exp(energies[j]-energies[i]))
            for zz in range(z+1,3):
                f,r=g[x,z,zz],g[x,zz,z]; a=log(f/r)+ts[l]*(E[x,zz]-E[x,z])
                for k,fw,rv in split(f,r,a,delta):
                    if fw>0 and 0<=l+k<m:
                        j=(3*x+zz)*m+l+k; add(i,j,fw); add(j,i,fw*exp(energies[j]-energies[i]))
    rows=[];cols=[];vals=[]; exits=np.zeros(N); projected=np.zeros((N,6)); err=0.
    for (i,j),rate in edges.items():
        rows.append(i);cols.append(j);vals.append(rate);exits[i]+=rate
        if visible[i]//3==visible[j]//3:
            err=max(err,abs(log(rate/edges[j,i])-(energies[i]-energies[j])))
        if visible[i]!=visible[j]: projected[i,visible[j]]+=rate
    Q=coo_matrix((vals+list(-exits),(rows+list(range(N)),cols+list(range(N)))),shape=(N,N)).tocsr(); assert err<1e-10
    # Fix one component to one, solve, then normalize (avoids dense row).
    mat=Q.T.tolil(); mat[L,:]=0.; mat[L,L]=1.; rhs=np.zeros(N); rhs[L]=1.; stat=spsolve(mat.tocsc(),rhs); stat/=stat.sum()
    assert stat.min()>-1e-9 and abs(stat.sum()-1)<1e-9 and max(abs(stat@Q))<1e-8
    marg=stat.reshape(6,m).sum(1); target=G[visible].copy(); target[np.arange(N),visible]=0
    hazard=stat@abs(projected-target).sum(1); tv=abs(marg-U).sum()/2
    work=sum(stat[y*m+l]*(energies[((y+3)%6)*m+l]-energies[y*m+l]) for y in range(6) for l in range(m))
    d=max(map(abs,shifts)); boundary=stat.reshape(6,m)[:,:d].sum()+stat.reshape(6,m)[:,-d:].sum()
    return [N//2,t0+eta,drifts[0],drifts[1],tv,hazard,min(1,tv+hazard),work,max(exits)-1,boundary]
print('eta delta L: N B drift- drift+ marginalTV mismatchRate H1bound work exitcap boundary')
for eta,delta,L in [(1,.5,64),(1,.5,256),(.5,.25,512),(.25,.125,2048),(.125,.08,4096),(.0625,.05,8192)]:
    print(eta,delta,L,*[f'{v:.9g}' for v in build(eta,delta,L)],flush=True)
# Binary input converse, tested for arbitrary positive joint distributions and partitions.
rng=np.random.default_rng(20261202)
for _ in range(1000):
    P=rng.dirichlet(np.ones(16)).reshape(2,4,2); F=P[0].sum(1); G0=P[1].sum(1)
    R=P[0]/F[:,None]; S=P[1]/G0[:,None]; v=abs(R-S).sum(1)/2
    D=sum(F*np.sum(R*np.log(R/S),axis=1)+G0*np.sum(S*np.log(S/R),axis=1))
    C=abs(F-G0).sum()/2; Dcoef=sum(np.minimum(F,G0)**2/(2*(F+G0)))
    fine=abs(P[0]-P[1]).sum()/2
    assert fine<=C+sum(np.minimum(F,G0)*v)+1e-12
    assert fine<=C+np.sqrt(Dcoef*D)+1e-12
print('PASS 1000 random converse inequalities; detailed balance, stationary balances, opposite drifts and split overhead.')
from scipy.optimize import brentq, minimize_scalar

def frontier(P0,P1,w,J):
    s=(P0+P1)/2; m=(P0-P1)/(P0+P1); lo=np.abs(m); t0=s@lo
    f=lambda x:x*np.arctanh(x)
    def calc(lam):
        a=np.maximum(lo,lam); return s@a, 4*J*(s@f(a)-s@f(lo))
    def ratio(lam):
        t,D=calc(lam); return (w+D)/(J*t) if t>0 else np.inf
    z=minimize_scalar(ratio,bounds=(0,1-1e-10),method='bounded',options={'xatol':1e-12}); Bmin=z.fun
    Bcrit=w/(J*t0) if t0>0 else np.inf
    print('frontier: t0,Bmin,Bcrit',t0,Bmin,Bcrit)
    for B in [Bmin*1.001,Bmin*1.05,Bmin*1.2,6.,10.,20.]:
        if B<=Bmin: continue
        lam=0. if B>=Bcrit else brentq(lambda lam: (w+calc(lam)[1])-B*J*calc(lam)[0],0,z.x)
        t,D=calc(lam)
        print(' B,t,extra,total',B,t,D,w+D)
        # Achieve chosen fine posterior by splitting each z into +/- alpha.
        a=np.maximum(lo,lam); weight=np.divide(m,a,out=np.zeros_like(m),where=a>0)
        snew=s[:,None]*np.column_stack(((1+weight)/2,(1-weight)/2))
        Pnew0=snew*(1+np.column_stack((a,-a))); Pnew1=snew*(1-np.column_stack((a,-a)))
        assert np.allclose(Pnew0.sum(1),P0) and np.allclose(Pnew1.sum(1),P1)
        assert abs(abs(Pnew0-Pnew1).sum()/2-t)<1e-12
        mask=snew>0; Jeff=np.sum((Pnew0[mask]-Pnew1[mask])*np.log(Pnew0[mask]/Pnew1[mask]))
        assert abs(J*Jeff-(D+4*J*(s@f(lo))))<1e-10
    return calc
calc=frontier(p[0],p[1],w,.5)
frontier(np.ones(3)/3,np.ones(3)/3,w,.5)
# Check augmented target with input-conditioned fine distributions, z jumps that reset the label.
lam=.3; a=np.maximum(np.abs((p[0]-p[1])/(p[0]+p[1])),lam); m=(p[0]-p[1])/(p[0]+p[1]); s=(p[0]+p[1])/2
# use a slightly strictly positive refinement in all blocks (ensures both labels retained)
a=np.minimum(.99,a+.01); weights=np.column_stack(((1+m/a)/2,(1-m/a)/2)); snew=s[:,None]*weights
fine=np.stack([snew*(1+np.column_stack((a,-a))),snew*(1-np.column_stack((a,-a)))])
Rfine=fine/p[:,:,None]; Uf=fine.ravel()/2
for gamma in [10,100,1000]:
    qf=np.zeros((12,12)); idx=lambda x,z,k:6*x+2*z+k
    for x in range(2):
        for z in range(3):
            rr=Rfine[x,z]; req=rr-p[1-x,z]/p[x,z]*(Rfine[1-x,z]-rr)/gamma
            assert min(req)>0
            for k in range(2):
                i=idx(x,z,k); qf[i,idx(1-x,z,k)]=1.; qf[i,idx(x,z,1-k)]=gamma*req[1-k]
                for zz in range(3):
                    if zz!=z:
                        for kk in range(2): qf[i,idx(x,zz,kk)]=g[x,z,zz]*Rfine[x,zz,kk]
    qf-=np.diag(qf.sum(1)); assert max(abs(Uf@qf))<1e-11
    ep=sum((Uf[i]*qf[i,j]-Uf[j]*qf[j,i])*log(Uf[i]*qf[i,j]/(Uf[j]*qf[j,i])) for i in range(12) for j in range(i+1,12) if qf[i,j]>0)
    D=.5*sum((fine[0]-fine[1]).ravel()*np.log((fine[0]/fine[1]).ravel()))-.5*sum((p[0]-p[1])*np.log(p[0]/p[1]))
    print('augmented gamma, hidden input excess, internal-label EP',gamma,D,ep-w-D)
    assert ep>=w+D-1e-10
