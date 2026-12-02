"""Exact stationary checks for global resolved-cycle-affinity bound.
Cycle enumeration is only for small examples; analytical proof is topology-uniform.
"""
from fractions import Fraction as F
import itertools as it
import random
import sympy as s
R=s.Rational

def model(W, Ks, O, x):
    n=W.rows; Q=s.zeros(2*n); edges=[]
    def pair(i,j,a,b):
        if a==0 and b==0: return
        assert a>0 and b>0
        Q[i,j]+=a; Q[j,i]+=b; edges.append((i,j,a,b))
    for i in range(n): pair(i,n+i,R(1,2),R(1,2))
    for y in range(2):
        for i,j in it.combinations(range(n),2):
            pair(y*n+i,y*n+j,W[i,j],W[j,i])
            for o,K in enumerate(Ks): pair(y*n+i,y*n+j,x*O[y,o]*K[i,j],x*O[y,o]*K[j,i])
    for i in range(2*n): Q[i,i]=-sum(Q[i,j] for j in range(2*n) if j!=i)
    S=Q.T.copy(); S[-1,:]=s.ones(1,2*n); rhs=s.zeros(2*n,1); rhs[-1]=1
    U=S.inv()*rhs; assert (U.T*Q).is_zero_matrix and min(U)>0
    p=U[:n,:].T+U[n:,:].T; w=U[:n,:].T-U[n:,:].T
    u=s.zeros(1,n)
    for y in range(2):
        for o,K in enumerate(Ks): u+=O[y,o]*U[y*n:(y+1)*n,:].T*K
    C=sum(w[i]**2/p[i] for i in range(n))
    return U,p,w,u,C,edges

def max_cycle_ratio(n, edges):
    adj=[[] for _ in range(n)]
    for i,j,a,b in edges:
        adj[i].append((j,a/b)); adj[j].append((i,b/a))
    high=R(1)
    def dfs(root,cur,seen,ratio):
        nonlocal high
        for nxt,v in adj[cur]:
            if nxt==root and len(seen)>=2: high=max(high,ratio*v)
            elif nxt not in seen and nxt>root: dfs(root,nxt,seen|{nxt},ratio*v)
    for root in range(n): dfs(root,root,{root},R(1))
    return high

def gen(A): return A-s.diag(*[sum(A[i,:]) for i in range(A.rows)])
random.seed(51)
for n,rep in it.product((2,3),range(12)):
    def off():
        A=s.zeros(n)
        for i,j in it.combinations(range(n),2):
            A[i,j]=R(random.randint(1,8),random.randint(1,8)); A[j,i]=R(random.randint(1,8),random.randint(1,8))
        return A
    W=gen(off()); Ks=[]
    for _ in range(2):
        T=gen(off()); Ks.append(s.eye(n)+T/(2*max(-T[i,i] for i in range(n))))
    O=s.Matrix([[R(3,4),R(1,4)],[R(1,5),R(4,5)]]) if rep%2 else s.eye(2)
    x=R(1,10**(1+rep%4)); U,p,w,u,C,edges=model(W,Ks,O,x)
    E=max_cycle_ratio(2*n,edges)
    assert all(1/E<=U[i]*a/(U[j]*b)<=E for i,j,a,b in edges)
    assert all(u[i]<=E*p[i] for i in range(n))
    assert C<=(x/(1+x/2))**2*E
print('24 exact random multigraph cycle/flow/score checks passed')

for q,x,eps in it.product((R(1,4),R(1,100),R(1,10**6)),(R(1,100),R(1,10**6)),(R(1,10),R(1,10**8))):
    d=R(1,4); O=s.Matrix([[R(3,4),R(1,4)],[R(1,4),R(3,4)]])
    S=s.Matrix([[0,1],[1,0]]); W=gen(s.Matrix([[0,q*d],[d,0]]))
    U,p,w,u,C,edges=model(W,[S,s.eye(2)],O,x)
    lam=R(1,3); ratio=lam*p[0]/(1-lam)
    W3=gen(s.Matrix([[0,q*d,eps],[d,0,0],[eps*ratio,0,0]]))
    S3=s.diag(S,s.eye(1))
    U3,p3,w3,u3,C3,edges3=model(W3,[S3,s.eye(3)],O,x)
    assert max_cycle_ratio(6,edges3)==1/q
    assert C3<=(x/(1+x/2))**2/q
    assert p3[0]==ratio*p3[2]
    if eps==R(1,10**8):
        assert abs(float(p3[2]-(1-lam)))<1e-3
        assert abs(float(C3/(lam*C)-1))<1e-3
print('12 exact gated-ladder cases, cycle caps and slow-bridge limiting checks passed')
