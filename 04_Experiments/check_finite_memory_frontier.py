"""Exact checks of posterior cuts, optimal finite-memory partitions and access tests.
Python 3 + SymPy; logarithms and displayed finite-budget examples are numerical.
"""
import itertools as it
import math
import random
import sympy as s
R=s.Rational

def gen(A):
    return A-s.diag(*[sum(A[i,:]) for i in range(A.rows)])

def stationary(Q):
    A=s.Matrix(Q.T); A[-1,:]=s.ones(1,Q.rows); b=s.zeros(Q.rows,1); b[-1]=1
    p=A.inv()*b
    assert (p.T*Q).is_zero_matrix and sum(p)==1 and all(t>0 for t in p)
    return p

def rows(A):
    return s.diag(*[1/sum(A[i,:]) for i in range(A.rows)])*A

def effective(O,K):
    return [sum((O[x,o]*K[o] for o in range(O.cols)),s.zeros(K[0].rows)) for x in range(O.rows)]

def joint(Q,W,Kx,f):
    return s.kronecker_product(Q,s.eye(W.rows))+s.diag(*[W+f*(K-s.eye(W.rows)) for K in Kx])

def arr(U,Kx):
    return s.Matrix.vstack(*[U[x,:]*Kx[x] for x in range(U.rows)])

def phi(x):
    x=float(x)
    if abs(x)==1: return math.log(2)
    return ((1+x)*math.log1p(x)+(1-x)*math.log1p(-x))/2

def cut_checks(Q,h,r,O,W,K,f):
    pi=stationary(Q); n,m=Q.rows,W.rows; Kx=effective(O,K)
    U=s.Matrix(n,m,list(stationary(joint(Q,W,Kx,f))))
    J=arr(U,Kx); p=s.ones(1,n)*U; u=s.ones(1,n)*J; b=h.T*U; v=h.T*J
    assert Q*h==-r*h and (pi.T*h)[0]==0
    assert p*W==f*(p-u) and (r+f)*b==b*W+f*v
    assert sum(abs(x) for x in b)<=f/(r+f)*max(abs(x) for x in h)
    J0=arr(pi*p,Kx); e=max(h)-min(h); e*=sum(abs(x) for x in J-J0)
    count=0
    for sign in (1,-1):
        a=max(sign*(h.T*s.diag(*pi)*O)[o]/(pi.T*O)[o] for o in range(O.cols))
        z=[sign*b[i]/p[i] for i in range(m)]
        for t in set(z):
            if t<=0: continue
            S=[i for i in range(m) if z[i]>=t]
            bs=sum(sign*b[i] for i in S); us=sum(u[i] for i in S); ps=sum(p[i] for i in S)
            assert sum(sign*(b*W)[i] for i in S)<=t*sum((p*W)[i] for i in S)
            assert r*bs<=f*(sum(sign*v[i] for i in S)-t*us)-f*(bs-t*ps)
            assert r*bs<=f*((a-t)*us+e)
            count+=1
        high=[i for i in range(m) if z[i]>0]
        valid=sorted([i for i in high if z[i]<=a],key=lambda i:z[i],reverse=True)
        # Abel summation bound for g(z)=z^2 and z^4, using a shared partition.
        for power in (2,4):
            q=sum(p[i]*z[i]**power for i in valid)
            prev=a; c=R(0)
            for i in valid:
                c+=(prev-z[i])*z[i]**(power-1)/r; prev=z[i]
            hmass=sum(u[i] for i in high)
            remainder=f*e/r*(z[valid[0]]**(power-1) if valid else 0)
            assert q<=f*hmass*c+remainder
            assert sum(p[i]*z[i]**power for i in high if z[i]>a)<=f*e/r*max(abs(t) for t in h)**(power-1)
    return count

random.seed(321); count=0
for trial in range(48):
    a,b=R(1+trial%4,3),R(2+trial%3,5); r=a+b
    Q=s.Matrix([[-a,a],[b,-b]]); h=s.Matrix([-a/r,b/r])
    if trial%4==0:
        # Product with a nonreversible 3-state phase, preserving the real eigenmode.
        C=gen(s.Matrix([[0,3,1],[1,0,3],[3,1,0]]))
        Q=s.kronecker_product(Q,s.eye(3))+s.kronecker_product(s.eye(2),C)
        h=s.kronecker_product(h,s.ones(3,1))
    m=2+trial%4; n=Q.rows
    rand=lambda nr,nc:s.Matrix(nr,nc,[R(random.randint(1,9),random.randint(1,7)) for _ in range(nr*nc)])
    W=gen(rand(m,m))*R(10)**random.randint(-3,3)
    O=rows(rand(n,3)); K=[rows(rand(m,m)) for _ in range(3)]
    f=R(1,10**(2+trial%6)); count+=cut_checks(Q,h,r,O,W,K,f)
print('48 exact stationary models; posterior cut checks:',count)

# Directed stage moments and optimal square-score partition.
for K,r,a in it.product((2,3,4,8,16),(R(1),R(3,2)),(R(1),R(2,5))):
    m=K-1; z=[a*R(K-j,K) for j in range(K)]; d=[r*z[j]/(z[j-1]-z[j]) for j in range(1,K)]
    T=s.diag(*[-x for x in d])
    for j in range(m-1): T[j,j+1]=d[j]
    start=s.zeros(1,m); start[0]=1
    p=start*(-T).inv(); b=a*start*(r*s.eye(m)-T).inv()
    assert all(b[j]/p[j]==z[j+1] for j in range(m))
    c=sum(b[j]**2/p[j] for j in range(m))
    assert c==a*a/(2*r)*(1-R(1,K))
print('20 exact directed moment and optimal square-score partition checks')

# Full-support reciprocal memory realizes the observation channel in outgoing rates.
for n,q,k in ((2,2,3),(3,4,5),(4,3,2)):
    Oa=rows(s.Matrix(n,k,[R(random.randint(1,8)) for _ in range(n*k)]))
    D=rows(s.Matrix(k,q,[R(random.randint(1,8)) for _ in range(k*q)])); Ob=Oa*D
    Kb=[]
    for j in range(1,q+1):
        K=s.eye(q+1); K[0,0]=K[j,j]=0; K[0,j]=K[j,0]=1; Kb.append(K)
    Ka=[sum((D[o,j]*Kb[j] for j in range(q)),s.zeros(q+1)) for o in range(k)]
    assert effective(Oa,Ka)==effective(Ob,Kb)
    assert s.Matrix.vstack(*[K[0,1:] for K in effective(Ob,Kb)])==Ob
    assert s.Matrix.vstack(*[K[0,1:] for K in Ka])==D
print('3 exact reciprocal access-witness checks')

# Finite-f approach for one-sided perfect observation, square objective.
# Work includes acquisition at Es=20 theta; r=theta=1, h=sign.
for K in (2,4,8):
    m=K-1; Q=s.Matrix([[-R(1,2),R(1,2)],[R(1,2),-R(1,2)]])
    delta=R(1,10**5); Es=20; ds=[R(K-j) for j in range(1,K)]
    for L in (8,20,60):
        f=R(1,10**L); W=s.zeros(K)
        for j in range(1,m): W[j,j+1]=ds[j-1]; W[j+1,j]=delta*ds[j-1]
        W[m,0]=ds[-1]; W[0,m]=f*delta; W=gen(W)
        km=s.ones(1,K)*delta/K; km[0]+=1-delta
        kp=s.ones(1,K)*delta/K; kp[1]+=1-delta
        pi=s.ones(2,1)/2; J=s.Matrix.vstack(km/2,kp/2)
        # Direct reset resolvents for signed and unsigned stationary masses.
        u=km/2+kp/2; v=(kp-km)/2
        p=f*u*(f*s.eye(K)-W).inv(); b=f*v*((1+f)*s.eye(K)-W).inv()
        U=s.Matrix.vstack((p-b)/2,(p+b)/2)
        assert Q.T*U+U*W+f*(J-U)==s.zeros(2,K)
        # Normalize heat by f to avoid underflow or catastrophic subtraction.
        heat=sum(float(p[i]*W[i,j]/f)*math.log(float(W[i,j]/W[j,i])) for i,j in it.product(range(K),repeat=2) if i!=j and W[i,j]>0)
        heat+=sum(float(U[x,i]*row[j])*math.log(float(row[j]/row[i])) for x,row in enumerate((km,kp)) for i,j in it.product(range(K),repeat=2))
        P_over_f=Es+heat; C_over_f=float(sum(b[i]**2/p[i] for i in range(K))/f)
        z=C_over_f*(L*math.log(10)-math.log(P_over_f))/P_over_f
        assert P_over_f>=Es and 0<z<.5*(1-1/K)
        print('K=',K,'f=1e-'+str(L),'normalized square benefit',round(z,8),'limit',.5*(1-1/K))
print('All checks passed; finite-power examples are not optimizations.')

# Uniformization: exact count-mixture partial sums and resolvent remainder.
for n,m in ((2,3),(3,4),(4,3)):
    rand=lambda nr,nc:s.Matrix(nr,nc,[R(random.randint(1,9),random.randint(1,7)) for _ in range(nr*nc)])
    Q=gen(rand(n,n)); W=gen(rand(m,m)); cap=max(-W[i,i] for i in range(m)); f=R(1,100)
    O=rows(rand(n,3)); K=[rows(rand(m,m)) for _ in range(3)]; Kx=effective(O,K)
    U=s.Matrix(n,m,list(stationary(joint(Q,W,Kx,f)))); J=arr(U,Kx)
    P=s.eye(m)+W/cap; H=(cap+f)*((cap+f)*s.eye(n)-Q).inv()
    a=f/(cap+f); t=cap/(cap+f); p=s.ones(1,n)*U
    assert U==a*H.T*J+t*H.T*U*P
    partial=s.zeros(n,m); left=H.T; right=s.eye(m)
    for k in range(1,9):
        partial+=a*t**(k-1)*left*J*right
        right=right*P
        remainder=t**k*left*U*right
        assert U==partial+remainder
        assert all(x>=0 for x in remainder)
        assert all(x>=0 for x in p-t**k*p*right)
        left=H.T*left
print('24 exact uniformization mixture/remainder checks')
for r,cap,m in it.product((R(1),R(3,2)),(R(1,2),R(2),R(20)),(1,4,10)):
    t=cap/(cap+r); T=-cap*s.eye(m)
    for j in range(m-1): T[j,j+1]=cap
    u=s.zeros(1,m); u[0]=1
    p=u*(-T).inv(); b=u*(r*s.eye(m)-T).inv()
    assert sum(b[j]**2/p[j] for j in range(m))==cap/(r*(2*cap+r))*(1-t**(2*m))
print('18 exact rate-capped stage checks')
