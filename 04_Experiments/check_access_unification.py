"""Author-side checks for access-constrained computational equivalence.
Requires Python 3, SymPy, NumPy and SciPy. Algebraic checks are exact;
logarithms, finite-power numbers and quadrature optimization are numerical.
"""
import itertools as it
import math
import random
import numpy as np
import sympy as s
from scipy.optimize import minimize
from scipy.linalg import solve_sylvester
R=s.Rational

def l1(A): return sum(abs(x) for x in A)
def norm_rows(A): return s.diag(*[1/sum(A[i,:]) for i in range(A.rows)])*A
def generator(A): return A-s.diag(*[sum(A[i,:]) for i in range(A.rows)])
def stationary(Q):
    A=s.Matrix(Q.T); A[-1,:]=s.ones(1,Q.rows); b=s.zeros(Q.rows,1); b[-1]=1
    p=A.inv()*b
    assert (p.T*Q).is_zero_matrix and sum(p)==1 and all(v>0 for v in p)
    return p

def effective(O,K):
    return [sum((O[x,o]*K[o] for o in range(O.cols)),s.zeros(K[0].rows)) for x in range(O.rows)]
def joint_gen(Q,W,Kx,f):
    n,m=Q.rows,W.rows
    return s.kronecker_product(Q,s.eye(m))+s.diag(*[W+f*(K-s.eye(m)) for K in Kx])
def reshape(p,n,m): return s.Matrix(n,m,list(p))
def arr(U,Kx): return s.Matrix.vstack(*[U[x,:]*Kx[x] for x in range(U.rows)])
def entropy(U,O,K,f):
    ep=heat=0.
    for x,i,j,o in it.product(range(U.rows),range(U.cols),range(U.cols),range(O.cols)):
        if i==j or O[x,o]==0 or K[o][i,j]==0: continue
        F=f*U[x,i]*O[x,o]*K[o][i,j]; G=f*U[x,j]*O[x,o]*K[o][j,i]
        ep+=float(F)*math.log(float(F/G))
        heat+=float(F)*math.log(float(K[o][i,j]/K[o][j,i]))
    return ep,heat

def coupling(u0,u):
    # Column probabilities. Transition maps u0 to u, retaining common mass.
    m=u.rows; J=s.diag(*[min(u0[i],u[i]) for i in range(m)])
    surplus=[max(R(0),u0[i]-u[i]) for i in range(m)]
    deficit=[max(R(0),u[i]-u0[i]) for i in range(m)]
    for i,j in it.product(range(m),repeat=2):
        v=min(surplus[i],deficit[j]); J[i,j]+=v; surplus[i]-=v; deficit[j]-=v
    assert J*s.ones(m,1)==u0 and J.T*s.ones(m,1)==u
    T=s.zeros(m)
    for i in range(m):
        T[i,:]=J[i,:]/u0[i] if u0[i]>0 else s.ones(1,m)/m
    return T

def kl(A,B): return sum(float(a)*math.log(float(a/b)) for a,b in zip(A,B) if a>0)

random.seed(401)
for case in range(36):
    n=2+case%3; m=2+case%2; oa=3; ob=2
    rand=lambda nr,nc:s.Matrix(nr,nc,[R(random.randrange(1,10),random.randrange(1,5)) for _ in range(nr*nc)])
    Q=generator(rand(n,n)); pi=stationary(Q)
    W=generator(rand(m,m))*R(10)**random.randint(-3,3)
    Oa=norm_rows(rand(n,oa)); D=norm_rows(rand(oa,ob)); Ob=Oa*D
    Kb=[norm_rows(rand(m,m)) for _ in range(ob)]
    Ka=[sum((D[o,j]*Kb[j] for j in range(ob)),s.zeros(m)) for o in range(oa)]
    Kx=effective(Ob,Kb); f=R(1,10**(1+case%5))
    G=joint_gen(Q,W,Kx,f)
    assert G==joint_gen(Q,W,effective(Oa,Ka),f)
    U=reshape(stationary(G),n,m); p=U.T*s.ones(n,1)
    assert U*s.ones(m,1)==pi
    eb,hb=entropy(U,Ob,Kb,f); ea,ha=entropy(U,Oa,Ka,f)
    assert ea<=eb+1e-12 and ha<=hb+1e-12 and abs((eb-ea)-(hb-ha))<1e-11
    ew,hw=entropy(U,s.ones(n,1),[s.eye(m)+W/max(-W[i,i] for i in range(m))],max(-W[i,i] for i in range(m)))
    ell=-sum(float((Q.T*U)[x,i])*math.log(float(U[x,i]/(pi[x]*p[i]))) for x,i in it.product(range(n),range(m)))
    assert ell>=-1e-10 and abs(hb+hw-ell-eb-ew)<1e-8*max(1.,abs(hb+hw))
    J=arr(U,Kx); u=J.T*s.ones(n,1)
    assert kl(J,U)<=eb/float(f)+1e-10 and kl(u,p)<=kl(J,U)+1e-10
    assert Q.T*U+U*W+f*(J-U)==s.zeros(n,m)
    J0=arr(pi*p.T,Kx); u0=J0.T*s.ones(n,1)
    T=coupling(u0,u); Jbar=J0*T
    assert Jbar*s.ones(m,1)==pi and Jbar.T*s.ones(n,1)==u
    assert l1(J-Jbar)<=2*l1(U-pi*p.T)
    # Reset to Jbar(x,.)/pi[x] at each pulse: exact garbling of the observation.
    Kreset=[s.ones(m,1)*Jbar[x,:]/pi[x] for x in range(n)]
    Ubar=reshape(stationary(joint_gen(Q,W,Kreset,f)),n,m)
    assert Ubar.T*s.ones(n,1)==p and Ubar*s.ones(m,1)==pi
    assert Q.T*Ubar+Ubar*W+f*(Jbar-Ubar)==s.zeros(n,m)
    # All Q here have a stationary-reset component at rate g.
    # Its centered-vector L1 contraction is exp(-g*t), exactly.
    g=min(Q[i,j]/pi[j] for i in range(n) for j in range(n) if i!=j)
    assert l1(U-pi*p.T)<=2*f/(f+g)
    assert l1(U-Ubar)<=4*(f/(f+g))**2
print('36 exact access simulations, stationary/garbling identities and mixing bounds; entropy checks (floating logs) passed')

# Explicit directed rare-stage limit, arbitrary source: matrix resolvent identity.
for n in (2,3,4):
    Q=generator(s.Matrix(n,n,[R(1+(i+2*j)%5) for i in range(n) for j in range(n)]))
    pi=stationary(Q)
    for m,d in ((1,R(2)),(3,R(7)),(5,R(1,2))):
        v=s.zeros(1,n); v[0]=1; alpha=pi[0]
        H=d*(d*s.eye(n)-Q).inv(); cols=[]
        for j in range(m):
            v=v*H; cols.append(alpha*v.T/d)
        L=s.Matrix.hstack(*cols); T=-d*s.eye(m)
        for j in range(m-1): T[j,j+1]=d
        J=s.zeros(n,m); J[0,0]=alpha
        assert Q.T*L+L*T+J==s.zeros(n,m)
        assert all(sum(L[:,j])==alpha/d for j in range(m))
print('9 exact nonreversible-source rare-stage resolvent checks passed')

# Two independent bits with distinct mixing rates, sensor selects one bit.
# The two coordinates of the theoretical normalized frontier are 1/(2*r1), 1/(2*r2).
for d in (R(4),R(16),R(64)):
    m=int(8*d); vals=[]
    for r in (R(1),R(2)):
        h=d/(d+r); c=h*h*(1-h**(2*m))/(d*(1-h*h)); vals.append(c)
        assert 0<c<1/(2*r)
    w=R(1,4); z1=w*vals[0]; z2=(1-w)*vals[1]
    assert 2*z1+4*z2<1
    print('stage rate',d,'two-task limit point',float(z1),float(z2),'frontier score',float(2*z1+4*z2))

# Full finite-f positive-reverse chain with noisy access, computed via Sylvester
# equation for the entire stationary joint mass (reset rows independent of M).
def finite_reset(Q,pi,O,rows,W,f,Es):
    Kx=O@rows; J=pi[:,None]*Kx
    # Eliminate the blank column using the known source marginal to avoid
    # an ill-conditioned full solve as f approaches zero.
    T=W[1:,1:]-f*np.eye(W.shape[0]-1)-np.ones((W.shape[0]-1,1))*W[0,1:]
    UR=solve_sylvester(Q.T,T,-(f*J[:,1:]+pi[:,None]*W[0,1:]))
    U=np.column_stack((pi-UR.sum(axis=1),UR))
    assert np.max(np.abs(Q.T@U+U@W+f*(J-U)))<1e-9
    assert abs(U.sum()-1)<1e-8 and U.min()>0
    p=U.sum(axis=0)
    heat=0.
    for i,j in it.product(range(len(p)),repeat=2):
        if i!=j and W[i,j]>0: heat+=p[i]*W[i,j]*math.log(W[i,j]/W[j,i])
    for x,o in it.product(range(len(pi)),range(O.shape[1])):
        if O[x,o]>0:
            # log ratio for a reset is ln(row[j]/row[i]).
            heat+=f*O[x,o]*(pi[x]*np.dot(rows[o],np.log(rows[o]))-np.dot(U[x],np.log(rows[o])))
    return U,f*Es+heat

bits=np.array(list(it.product((-1,1),repeat=2)))
Q=np.zeros((4,4))
for i,j in it.product(range(4),repeat=2):
    diff=np.where(bits[i]!=bits[j])[0]
    if len(diff)==1: Q[i,j]=(1.,2.)[diff[0]]/2
for i in range(4): Q[i,i]=-Q[i].sum()
O=np.array([[float(x[0]==1)/3,float(x[0]==-1)/3,2*float(x[1]==1)/3,2*float(x[1]==-1)/3] for x in bits])
# Select only positive observations, acceptance weights chosen to give 1/4, 3/4.
# pi_o=(1/6,1/6,1/3,1/3); acceptance (1/2,0,3/4,0) -> alpha=1/3.
m=4; d=4.; delta=1e-4; N=1+2*m
rows=np.full((4,N),delta/N); rows[0,1]+=(1-delta)*.5; rows[0,0]+=(1-delta)*.5
rows[1,0]+=1-delta; rows[2,1+m]+=(1-delta)*.75; rows[2,0]+=(1-delta)*.25; rows[3,0]+=1-delta
assert np.allclose(rows.sum(axis=1),1)
for f in (1e-3,1e-5,1e-7,1e-9):
    W=np.zeros((N,N))
    for start in (1,1+m):
        for j in range(start,start+m-1): W[j,j+1]=d; W[j+1,j]=delta*d
        W[start+m-1,0]=d; W[0,start+m-1]=f*delta
    W-=np.diag(W.sum(axis=1)); U,P=finite_reset(Q,np.ones(4)/4,O,rows,W,f,20.)
    p=U.sum(axis=0); cap=np.sum((bits.T@U)**2/p,axis=1)
    z=cap*math.log(1/P)/P
    print('finite-f two-task example f=',f,'P=',P,'scaled benefits',z,'support score',2*z[0]+4*z[1])
    assert P>=20*f and np.all(cap>=0)

# Directed-stage quadrature bounds (numerical optimization is corroboration only).
def phi(z):
    if abs(z)>=1: return math.log(2)
    return ((1+z)*math.log1p(z)+(1-z)*math.log1p(-z))/2
I0=math.log(2)-math.pi**2/24
for K in (2,3,5,9,17):
    m=K-1
    def score(logd):
        d=np.exp(logd); p=np.cumprod(d/(d+1)); return sum(phi(float(v))/a for v,a in zip(p,d))
    opt=minimize(lambda z:-score(z),np.log(np.arange(m,0,-1)*1.),method='L-BFGS-B')
    c=-opt.fun; deficit=I0-c
    assert 1/(4*K)-1e-7<=deficit<=math.log(2)/K+1e-7
    print('one-sided K=',K,'optimized directed fraction',c/I0,'deficit*K',deficit*K)
print('All checks passed; numerical checks do not establish the universal proofs.')
