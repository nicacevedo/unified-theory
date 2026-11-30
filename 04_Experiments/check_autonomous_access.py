"""Exact finite checks for autonomous refresh and reciprocal pulse bounds (SymPy)."""
import itertools as it
import math
import random
import sympy as s
R=s.Rational

def gen(n,edges):
    Q=s.zeros(n)
    for i,j,w in edges:
        if i!=j: Q[i,j]+=w
    for i in range(n): Q[i,i]=-sum(Q[i,j] for j in range(n) if i!=j)
    return Q

def stationary(Q):
    A=Q.T; A[-1,:]=s.ones(1,Q.rows); v=s.zeros(Q.rows,1); v[-1]=1
    p=A.inv()*v
    assert all(t>0 for t in p) and (p.T*Q).is_zero_matrix and sum(p)==1
    return p

def check(r,f,W,K):
    n=W.rows; Q=s.diag(W+f*(K[0]-s.eye(n)),W+f*(K[1]-s.eye(n)))
    for i in range(n):
        Q[i,i]-=r/2; Q[i+n,i+n]-=r/2; Q[i,i+n]=Q[i+n,i]=r/2
    pi=stationary(Q); a=pi[:n,:].T; c=pi[n:,:].T; p=a+c; b=c-a
    u=a*K[0]+c*K[1]; v=c*K[1]-a*K[0]; H=r*(r*s.eye(n)-W).inv(); x=f/r
    assert p*W==f*(p-u) and b*(r*s.eye(n)-W)==f*(v-b)
    assert (1-x)*p*H==p-x*u*H and b==x*(v-b)*H
    assert sum(abs(t) for t in b)<=2*x
    assert all(abs(b[i])<=x*((u+p)*H)[i] for i in range(n))
    pulse=heat=0.
    for block,Kj in zip((a,c),K):
        for i,j in it.product(range(n),repeat=2):
            if i==j: continue
            if Kj[i,j]:
                F=block[i]*Kj[i,j]; G=block[j]*Kj[j,i]
                pulse+=float(f*F)*math.log(float(F/G))
                heat+=float(f*F)*math.log(float(Kj[i,j]/Kj[j,i]))
            if W[i,j]: heat+=float(block[i]*W[i,j])*math.log(float(W[i,j]/W[j,i]))
    KL=sum(float(u[i])*math.log(float(u[i]/p[i])) for i in range(n) if u[i])
    assert heat+1e-10>=pulse>=float(f)*KL-1e-10
    C=sum(b[i]**2/p[i] for i in range(n)); L=math.log(float(r/f))
    if L>=10: assert float(C)<=float(x)/L*(5+2*heat/float(f))+1e-12
    return p,b,C,heat

for r,d,a,eta,f in it.product((R(1),R(2)),(R(1,2),R(3)),(R(1,3),R(2)),(R(1,2),R(9,10)),(R(1,10**5),R(1,10**8))):
    e=a*f; W=gen(2,[(0,1,d*e),(1,0,d)])
    K=[s.Matrix([[1-q,q],[1-q,q]]) for q in ((1-eta)/2,(1+eta)/2)]
    p,b,C,heat=check(r,f,W,K)
    assert p[1]==(d*e+f/2)/(d*(1+e)+f)
    assert b[1]==f*eta/(2*(r+d*(1+e)+f))
    assert C==b[1]**2/(p[1]*(1-p[1]))
    assert d*(p[1]-e*(1-p[1]))==f*(R(1,2)-p[1])
print('32 exact two-state pulse cases passed')
random.seed(14)
for n in (2,3,4,5):
    for trial in range(10):
        rate=lambda: R(random.randint(1,9))*R(10)**random.randint(-6,6)
        W=gen(n,[(i,j,rate()) for i,j in it.product(range(n),repeat=2) if i!=j])
        K=[]
        for y in range(2):
            rows=[[rate() for _ in range(n)] for _ in range(n)]
            K.append(s.Matrix([[t/sum(row) for t in row] for row in rows]))
        check(R(1),R(1,10**random.randint(5,8)),W,K)
print('40 exact random pulse/resolvent cases; floating entropy inequalities passed')

# Uniform-refresh phase: exact exponential-age pair covariance resolvent.
for n in (3,4,5):
    for g,l in ((R(7),R(2)),(R(100),R(1,3))):
        Q=g*(s.ones(n)/n-s.eye(n)); H=l*(l*s.eye(n)-Q).inv()
        for signs in it.product((-1,1),repeat=n):
            v=s.Matrix(signs); mu=sum(v)/n
            assert (v.T*H*v)[0]/n-mu**2==(1-mu**2)*l/(l+g)
    for phases in it.product(range(n),repeat=n-1):
        # A uniform parity tuple and a uniform independent tuple have equal proper projections.
        tuples=list(it.product((-1,1),repeat=n)); even=[v for v in tuples if s.prod(v)==1]
        assert sum(s.prod(v[j] for j in phases) for v in even)/R(len(even))==sum(s.prod(v[j] for j in phases) for v in tuples)/R(len(tuples))
    N=256*n*n; beta=R(1,2); g_over_l=N
    assert (1/R(N)+1/R(1+g_over_l))/(beta/n)**2<R(1,32)
    assert R(1,32)+R(1,16)+R(3,64)+R(1,64)==R(5,32)
print('exact phase resolvents, proper parity moments and error constants passed')
