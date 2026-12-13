"""External synthetic benchmark generators + internal model checks.
Sources: ChristianGebhardt/Hidden-Markury examples config files (see audit).
No physical energy measurements; all costs use manuscript R/C definitions.
"""
import numpy as np
from scipy.linalg import solve, solve_sylvester, expm
from scipy.integrate import quad_vec
from scipy.special import ndtr, xlogy

Q2=np.array([[-.25,.25],[.17,-.17]])
Q3=np.array([[-.74,.32,.42],[.31,-.70,.39],[.06,.40,-.46]])
Q4=np.array([[-.0195,.016,0,.0035],[.144,-.559,.415,0],[0,.692,-.7519,.0599],[.018,0,.048,-.066]])
# Synthetic donor-intensity bins: Gaussian benchmark means/variances, independent instantaneous mark proxy.
# This is NOT the original time-integrated FRET sensor or actual photon measurement.
def channel(means,variances,edges):
    return np.diff(ndtr((np.asarray(edges)[None,:]-np.array(means)[:,None])/np.sqrt(np.array(variances)[:,None])),axis=1)
models=[('level1',Q2,channel([6000,2000],[8e5,5e5],[-np.inf,4000,np.inf])),
 ('level2',Q3,channel([7200,3750,800],[9e5,6e5,5e5],[-np.inf,2275,5475,np.inf])),
 ('level3',Q4,channel([4500,4500,1500,1500],[1e6,1e6,6e5,6e5],[-np.inf,3000,np.inf]))]
def stat(Q):
    A=Q.T.copy();A[-1]=1; b=np.zeros(len(Q));b[-1]=1
    p=solve(A,b);assert min(p)>0 and np.max(abs(p@Q))<1e-9
    return p

def age_coeff(Q,pi,nu):
    def integrand(t):
        d=nu@expm(t*Q);return np.array([np.sum((d-pi)**2/pi),np.sum(xlogy(d,d/pi))])
    # integrate to 50 slow relaxation times (tail numerically negligible, not certified)
    gap=min(-v.real for v in np.linalg.eigvals(Q) if v.real < -1e-10)
    return quad_vec(integrand,0,50/gap,epsabs=1e-10)[0],gap

def chain(Q,O,pi,o,f,N,delta,d):
    # blank 0; N age stages. Reset accepted mark o to stage1, all others blank.
    K=N+1; W=np.zeros((K,K));
    for j in range(1,N):W[j,j+1]=d;W[j+1,j]=delta*d
    W[N,0]=d;W[0,N]=f*delta
    W-=np.diag(W.sum(axis=1)); k=np.full((O.shape[1],K),delta/K);k[:,0]+=1-delta;k[o,0]-=1-delta;k[o,1]+=1-delta
    rho=pi@O; u=rho@k; J=pi[:,None]*(O@k)
    p=solve((f*np.eye(K)-W).T,f*u)
    # exact source centered Sylvester equation: Q^T V + V(W-fI)=-f(J-pi u)
    V=solve_sylvester(Q.T,W-f*np.eye(K),-f*(J-pi[:,None]*u))
    U=pi[:,None]*p+V
    assert np.min(U)>0 and np.max(abs(U.sum(1)-pi))<2e-7
    assert np.max(abs(Q.T@U+U@W-f*U+f*J))<1e-10
    dpost=U/p; scores=np.array([np.sum(p*np.sum((dpost-pi[:,None])**2/pi[:,None],axis=0)),np.sum(xlogy(U,dpost/pi[:,None]))])
    # R resolved heat, W and mark-resolved jumps, all reciprocal.
    R=0.
    for i in range(K):
        for j in range(i+1,K):
            if W[i,j]:R+=(p[i]*W[i,j]-p[j]*W[j,i])*np.log(W[i,j]/W[j,i])
            for m in range(len(rho)):
                R+=f*np.dot(U[:,i]*k[m,j]-U[:,j]*k[m,i],O[:,m])*np.log(k[m,j]/k[m,i])
    mu=stat(W); C=f*np.dot(rho,np.sum(xlogy(k,k/mu),axis=1)); arrival=f*np.sum(xlogy(J,J/U))
    assert R+1e-12>=arrival and C+1e-12>=arrival
    assert R>=0 and C>=0
    out=[]
    for P in [R+20*f,C+20*f]:out.append(scores*np.log(1/P)/P)
    return np.array(out),scores,np.array([R+20*f,C+20*f])

for name,Q,O in models:
    pi=stat(Q);rho=pi@O;nu=(pi[:,None]*O/rho).T
    coeff=np.array([age_coeff(Q,pi,v)[0] for v in nu]);gap=age_coeff(Q,pi,nu[0])[1]
    print(name,'pi',pi,'O',O,'gap',gap,'ideal per mark (chi2,MI)',coeff,sep='\n')
    # pick best squared full-posterior chi2 mark, without optimizing finite power
    o=int(np.argmax(coeff[:,0]));N=24;d=4*gap
    for f in [1e-4,1e-6,1e-8,1e-10]:
        v,scores,powers=chain(Q,O,pi,o,f,N,.002,d)
        print('f',f,'R fractions',v[0]/coeff[o],'C fractions',v[1]/coeff[o],'G/f vs ideal',scores/(f*rho[o]*coeff[o]),'P/f',powers/f)
    # fixed architecture limiting slope: no spurious claim of practical convergence
    print('mark',o,'best tested ideal age coeff',coeff[o])
# Random state-dependent memory kernels and genuinely nonreversible source, not just resets.
rng=np.random.default_rng(20261213);max_ratio=0.;maxerr=0.;maxcomp=0.;minslack=1e9
for n in range(2,6):
 for K in range(2,7):
  for trial in range(10):
   Q=rng.lognormal(0,1,(n,n));np.fill_diagonal(Q,0);Q-=np.diag(Q.sum(1));pi=stat(Q)
   W=rng.lognormal(0,2,(K,K));np.fill_diagonal(W,0);W-=np.diag(W.sum(1));O=rng.dirichlet(np.ones(3),n);ks=rng.dirichlet(np.ones(K),(3,K));f=10**rng.uniform(-6,-1)
   A=np.kron(Q,np.eye(K))+np.kron(np.eye(n),W)
   for x in range(n):A[x*K:(x+1)*K,x*K:(x+1)*K]+=f*(np.einsum('o,oij->ij',O[x],ks)-np.eye(K))
   U=stat(A).reshape(n,K);p=U.sum(0);J=np.einsum('xi,xo,oij->xj',U,O,ks);u=J.sum(0)
   V=solve_sylvester(Q.T,W-f*np.eye(K),-f*(J-pi[:,None]*u));U2=pi[:,None]*p+V
   maxerr=max(maxerr,np.sum(abs(U-U2)))
   J0=np.einsum('xi,xo,oij->xj',pi[:,None]*p,O,ks);u0=J0.sum(0)
   # explicit maximal coupling for marginal correction
   common=np.minimum(u0,u);loss=u0-common;gain=u-common
   flow=np.diag(common)+(np.outer(loss,gain)/loss.sum() if loss.sum()>1e-14 else np.zeros((K,K)))
   T=flow/u0[:,None];Jbar=J0@T
   Vbar=solve_sylvester(Q.T,W-f*np.eye(K),-f*(Jbar-pi[:,None]*u));Ubar=pi[:,None]*p+Vbar
   maxcomp=max(maxcomp,np.sum(abs(U-Ubar))/f**2)
   # exact stationary EP identity numerically, including null events
   F=np.einsum('xi,xo,oij->xoij',U,O,ks);rev=F.swapaxes(2,3)
   pulse=f*np.sum(xlogy(F,F/rev));arrival=f*np.sum(xlogy(J,J/U));minslack=min(minslack,(pulse-arrival)/f)
   assert pulse+1e-12>=arrival and np.max(abs(U-U2))<1e-8
print('200 random generator/kernel cases: max L1 age identity error',maxerr,'max comparator L1/f^2',maxcomp,'min pulse-arrival KL slack per attempt',minslack)
