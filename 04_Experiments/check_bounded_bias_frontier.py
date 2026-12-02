"""Checks of stationary concentration and bounded-bias ladder.
Exact rational tests with SymPy; numerical illustrations with SciPy.
The uniform two-sided theorem is analytical, not inferred from these tests.
"""
import itertools as it
import math
import random
import sympy as s
import numpy as np
from scipy.linalg import solve
R=s.Rational

def gen(M):
    return M-s.diag(*[sum(M[i,:]) for i in range(M.rows)])

def stationary(Q):
    T=Q.T.copy(); T[-1,:]=s.ones(1,Q.rows); b=s.zeros(Q.rows,1); b[-1]=1
    p=T.inv()*b
    assert (p.T*Q).is_zero_matrix and sum(p)==1 and min(p)>0
    return p

def check_model(W,K,x):
    n=W.rows; I=s.eye(n); Q=s.diag(W+x*(K[0]-I),W+x*(K[1]-I))
    for j in range(n):
        Q[j,j]-=R(1,2); Q[j+n,j+n]-=R(1,2); Q[j,j+n]=Q[j+n,j]=R(1,2)
    z=stationary(Q); pp=z[:n,:].T; pm=z[n:,:].T
    p=pp+pm; b=pp-pm; u=pp*K[0]+pm*K[1]; v=pp*K[0]-pm*K[1]
    assert p*W==x*(p-u) and (1+x)*b==b*W+x*v
    assert sum(abs(a) for a in b)<=x/(1+x)
    return p,b,u,pp,pm

random.seed(901)
count=0
for n,Aexp,x in it.product((2,3,4,5),(R(2),R(4)),(R(1,100),R(1,10**6))):
    for rep in range(2):
        def offdiag():
            M=s.zeros(n)
            # Connected ring plus random edges. Each used pair is reciprocal.
            for i in range(n):
                for j in range(i+1,n):
                    if j==i+1 or random.random()<.6:
                        a=R(random.randint(1,9),random.randint(1,9))*R(10)**random.randint(-3,3)
                        ratio=random.choice([1,Aexp,1/Aexp]); M[i,j]=a; M[j,i]=a/ratio
            return M
        W=gen(offdiag()); Ks=[]
        for y in range(2):
            A=offdiag(); scale=max(sum(A[i,:]) for i in range(n)); Ks.append(s.eye(n)+gen(A)/(2*scale))
        p,b,u,pp,pm=check_model(W,Ks,x)
        P=sorted(p); eps=x/(1+x); T=(1+Aexp)*eps
        assert all(P[i+1]<=Aexp*P[i]+T for i in range(n-1))
        assert P[0]>=(Aexp-1)/(Aexp**n-1)-T/(Aexp-1)
        # More general exact sorted cut inequality: any envelope |b_i|<=e p_i+t.
        e=R(1,50); t=max(R(0),max(abs(b[i])-e*p[i] for i in range(n)))
        Rr=Aexp*(1+e)/(1-e); Tr=(1+Aexp)*t/(1-e)
        assert all(P[i+1]<=Rr*P[i]+Tr for i in range(n-1))
        assert P[0]>=(Rr-1)/(Rr**n-1)-Tr/(Rr-1)
        # Log-sum and L2 resolvent contraction checked numerically on exact stationary rows.
        D=sum(float(u[i])*math.log(float(u[i]/p[i])) for i in range(n) if u[i]>0)
        heat=0.
        for i,j in it.product(range(n),repeat=2):
            if i!=j and W[i,j]>0: heat+=float(p[i]*W[i,j])*math.log(float(W[i,j]/W[j,i]))
            for block,K in zip((pp,pm),Ks):
                if i!=j and K[i,j]>0: heat+=float(x*block[i]*K[i,j])*math.log(float(K[i,j]/K[j,i]))
        assert heat+1e-8>=float(x)*D
        assert sum(b[i]**2/p[i] for i in range(n)) <= (x/(1+x/2))**2*sum(u[i]**2/p[i] for i in range(n))
        count+=1
print(count,'exact stationary cut, mass and weighted resolvent checks; floating entropy checks passed')

# Exact full-generator ladder comparison, including noisy observations.
for m,q,x,obs in it.product((1,2,4),(R(1,2),R(1,4)),(R(1,100),R(1,10**6)),((R(1),R(0)),(R(3,4),R(1,4)))):
    n=m+1; d=R(1,2); W=s.zeros(n)
    for i in range(1,n): W[i,i-1]=d; W[i-1,i]=q*d
    W=gen(W); S=s.eye(n); S[0,0]=S[m,m]=0; S[0,m]=S[m,0]=1
    Ks=[s.eye(n)+a*(S-s.eye(n)) for a in obs]
    p,b,u,pp,pm=check_model(W,Ks,x)
    J=obs[0]*(pp[0]-pp[m])+obs[1]*(pm[0]-pm[m])
    Js=obs[0]*(pp[0]-pp[m])-obs[1]*(pm[0]-pm[m])
    delta=s.zeros(1,n); delta[0]=-1; delta[m]=1
    assert p*W==-x*J*delta and b==x*Js*delta*(s.eye(n)-W).inv()
    assert all(d*p[i]-q*d*p[i-1]==x*J for i in range(1,n))
    assert all(p[i]==q**i*p[0]+x*J/d*(1-q**i)/(1-q) for i in range(1,n))
    assert Js>0 and J>0
    # Each background edge contributes x J ln(1/q); observation swaps have ratio one.
    assert sum(d*p[i]-q*d*p[i-1] for i in range(1,n))==m*x*J
print('24 exact ladder generators, noisy pulse identities and current/heat checks passed')

# Stable ladder solve at very small budgets: use one background resolvent and two
# scalar currents rather than an ill-conditioned joint stationary linear solve.
def ladder(m,q,x,d=.5,a_plus=1.,a_minus=0.):
    n=m+1; W=np.zeros((n,n))
    for i in range(1,n): W[i,i-1]=d; W[i-1,i]=q*d
    W-=np.diag(W.sum(1)); delta=np.zeros(n); delta[-1]=1; delta[0]=-1
    g=solve((np.eye(n)-W).T,delta)
    geom=q**np.arange(n); S=(1-geom)/(1-q); base=geom/geom.sum()
    # p=base+x J k, b=x Js g. Solve the two current definitions exactly in floating arithmetic.
    k=(S-geom*S.sum()/geom.sum())/d
    ap=(a_plus+a_minus)/2; am=(a_plus-a_minus)/2
    B=base[0]-base[-1]; dp=k[0]-k[-1]; db=g[0]-g[-1]
    J,Js=solve(np.array([[1-x*ap*dp,-x*am*db],[-x*am*dp,1-x*ap*db]]),np.array([ap*B,am*B]))
    p=base+x*J*k; b=x*Js*g
    assert np.min(p)>0 and np.max(np.abs(b)/p)<=1+1e-9
    assert np.max(np.abs(p@W+x*J*delta))<1e-10
    assert np.max(np.abs(b-b@W-x*Js*delta))<1e-10
    return np.sum(b*b/p), x*m*J*math.log(1/q), J, p[-1]

# Matched total budget; fixed rate d=.5, q=.5 (total background ceiling .75).
# Use exact actual power, including sensing; the analytic conservative choice
# x=B/(s+Am/2) fits the budget without a numerical optimizer.
for B in (1e-4,1e-8,1e-16,1e-32):
    L=math.log(1/B); A=math.log(2); Es=20.; mcap=math.ceil((L+math.log(L))/A)
    for m in sorted(set([1,2,max(1,mcap//2),max(1,mcap-3),mcap])):
        x=B/(Es+A*m/2); C,W,J,ptop=ladder(m,.5,x)
        assert Es*x+W<=B*(1+1e-10) and J>0
        T=min(B/L,B*B*math.exp(A*m)/(1+A*m)**2)
        assert C>0
        print(f'B={B:g} K={m+1:3d} C={C:.6g} P={Es*x+W:.6g} C/scale={C/T:.4g}')
print('Matched-budget ladder illustrations completed; not finite-budget optimality certificates.')
