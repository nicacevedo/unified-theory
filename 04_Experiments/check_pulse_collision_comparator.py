"""Audit of the common pulse identities with actual finite bijective collisions.
Floating consistency checks only, no physical realization or proof by sampling.
Also checks the analytic Gibbs weights for the external benchmark chains.
"""
import numpy as np
from scipy.linalg import solve, solve_sylvester, expm
from scipy.special import xlogy

rng = np.random.default_rng(20261213)

def stat(A):
    a=A.T.copy(); a[-1]=1; b=np.zeros(len(A)); b[-1]=1
    p=solve(a,b)
    assert min(p)>0 and abs(p.sum()-1)<1e-12
    assert np.max(abs(p@A))<1e-9
    return p

def entropy(p):
    return -np.sum(xlogy(p,p))

def kl(p,q):
    return np.sum(xlogy(p,p/q))

def generator(n):
    A=rng.lognormal(0,1,(n,n));np.fill_diagonal(A,0)
    return A-np.diag(A.sum(1))

# Fixed source, varying memory rates and actual bijections, each used at 4 f.
# Dobrushin contraction tau(P)=max_row_pair L1/2. Integrated source
# contraction M <= 1/(1-tau(exp(Q))) in the chosen time units.
max_ratio=max_energy=max_entropy=max_marginal=0.
min_slack=np.inf; count=0; nonreciprocal=0
for n in (2,3,4):
    Q=generator(n);pi=stat(Q);S=expm(Q)
    tau=max(np.sum(abs(a-b))/2 for a in S for b in S)
    M=1/(1-tau)
    for k in (2,3,5):
        for trial in range(5):
            W=generator(k)*10**rng.uniform(-2,2)
            O=rng.dirichlet(np.ones(3),n)
            unit_size=3
            K=np.zeros((3,k,k)); laws=rng.dirichlet(np.ones(unit_size),3)
            perms=[rng.permutation(k*unit_size) for _ in range(3)]
            em=rng.normal(size=k); eu=rng.normal(size=(3,unit_size))
            for o in range(3):
                for i in range(k):
                    for a in range(unit_size):
                        j=perms[o][i*unit_size+a]//unit_size
                        K[o,i,j]+=laws[o,a]
            assert np.max(abs(K.sum(2)-1))<1e-14
            nonreciprocal+=int(np.any((K>0)!=(K.transpose(0,2,1)>0)))
            for f in (1e-1,1e-2,1e-4,1e-6):
                A=np.kron(Q,np.eye(k))+np.kron(np.eye(n),W)
                for x in range(n):
                    A[x*k:(x+1)*k,x*k:(x+1)*k]+=f*(np.einsum('o,oij->ij',O[x],K)-np.eye(k))
                U=stat(A).reshape(n,k);p=U.sum(0)
                J=np.einsum('xi,xo,oij->xj',U,O,K);u=J.sum(0)
                J0=np.einsum('xi,xo,oij->xj',pi[:,None]*p,O,K);u0=J0.sum(0)
                common=np.minimum(u0,u);loss=u0-common;gain=u-common
                # Rescale the residual transport to avoid floating total-mass mismatch.
                F=np.diag(common)
                if loss.sum()>0 and gain.sum()>0:
                    F+=np.outer(loss,gain/gain.sum())
                T=F/u0[:,None]
                Jbar=J0@T
                V=solve_sylvester(Q.T,W-f*np.eye(k),-f*(Jbar-pi[:,None]*u))
                Ubar=pi[:,None]*p+V
                err=max(np.max(abs(T.sum(1)-1)),np.max(abs(Jbar.sum(0)-u)),np.max(abs(Ubar.sum(0)-p)),np.max(abs(Ubar.sum(1)-pi)))
                max_marginal=max(max_marginal,err)
                assert err<1e-10 and np.min(Jbar)>0 and np.min(Ubar)>0
                e=np.sum(abs(U-Ubar));bound=4*f*f*M*M
                assert e<=bound+1e-12
                max_ratio=max(max_ratio,e/bound)
                ell=-np.sum((Q.T@U)*np.log(U/(pi[:,None]*p)))
                sigmaW=0.;heatW=0.;workW=0.
                for i in range(k):
                    for j in range(i+1,k):
                        for x in range(n):
                            Fij=U[x,i]*W[i,j];Fji=U[x,j]*W[j,i]
                            sigmaW+=(Fij-Fji)*np.log(Fij/Fji)
                        flux=p[i]*W[i,j]-p[j]*W[j,i]
                        heatW+=flux*np.log(W[i,j]/W[j,i])
                        workW+=flux*(np.log(W[i,j]/W[j,i])+em[j]-em[i])
                unitFE=0.;workcol=0.;dunit=0.;condKL=0.;mi=0.;charge=0.
                for x in range(n):
                    q=U[x]/pi[x]
                    for o in range(3):
                        w=pi[x]*O[x,o];kin=laws[o];out=np.zeros(k*unit_size)
                        inp=np.outer(q,kin).ravel();out[perms[o]]=inp;out=out.reshape(k,unit_size)
                        qp=out.sum(1);a=out.sum(0)
                        assert np.max(abs(qp-q@K[o]))<1e-12
                        I=kl(out,qp[:,None]*a)
                        ent=entropy(qp)-entropy(q)+entropy(a)-entropy(kin)-I
                        max_entropy=max(max_entropy,abs(ent));assert abs(ent)<1e-12
                        de=(a-kin)@eu[o]
                        workcol+=f*w*((qp-q)@em+de)
                        unitFE+=f*w*(-de+entropy(a)-entropy(kin))
                        dunit+=f*w*de
                        condKL+=f*w*kl(qp,q);mi+=f*w*I
                        mu=np.exp(-eu[o]);mu/=mu.sum();charge+=f*w*kl(a,mu)
                P=workW+workcol+unitFE;rhs=ell+sigmaW+condKL+mi
                err=abs(P-rhs);max_energy=max(max_energy,err)
                assert abs(workW+workcol-dunit-heatW)<1e-9
                assert err<1e-9
                arrival=f*kl(J,U);marg=f*kl(u,p)
                assert P+1e-9>=arrival and arrival+1e-12>=marg and charge>=-1e-12
                min_slack=min(min_slack,(condKL-arrival)/f)
                count+=1
print('collision cases',count,'permutation-kernel sets with nonreciprocal support',nonreciprocal)
print('maximum comparator error / explicit bound',max_ratio,'maximum marginal error',max_marginal)
print('maximum conditional entropy identity residual',max_entropy,'maximum energy identity residual',max_energy,'minimum conditional-arrival KL slack/attempt',min_slack)

# For the fixed 24-stage external family the exact relative equilibrium weights
# are mu_0=1/Z, mu_j=(f*delta/d)*delta**(N-j)/Z.
max_rel=0.;min_mu=1.
for d in (1.68,3.6,4*.05743322843381638):
    for f in (1e-4,1e-6,1e-8,1e-10):
        N=24;delta=.002;W=np.zeros((N+1,N+1))
        for j in range(1,N):W[j,j+1]=d;W[j+1,j]=delta*d
        W[N,0]=d;W[0,N]=f*delta;W-=np.diag(W.sum(1))
        mu=np.r_[1,(f*delta/d)*delta**np.arange(N-1,-1,-1)];mu/=sum(mu)
        fitted=stat(W);max_rel=max(max_rel,np.max(abs(fitted/mu-1)));min_mu=min(min_mu,min(mu))
        assert np.max(abs(fitted/mu-1))<1e-10
print('12 external tree Gibbs checks; max relative error',max_rel,'smallest Gibbs mass',min_mu,'fixed first-stage bias term',24*np.log(1/.002))
