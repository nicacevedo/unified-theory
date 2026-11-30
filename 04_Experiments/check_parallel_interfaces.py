"""Exact rational checks for the parallel-readout counterexample (SymPy)."""
from itertools import product
import sympy as s
from sympy.polys.matrices import DomainMatrix
R=s.Rational

def gen(n,edges):
    Q=s.zeros(n)
    for i,j,v in edges:
        if i!=j: Q[i,j]+=v
    for i in range(n): Q[i,i]=-sum(Q[i,j] for j in range(n) if i!=j)
    return Q

def model(parity):
    bits=[(a,b,a*b) for a,b in product((-1,1),repeat=2)] if parity else list(product((-1,1),repeat=3))
    st=list(product(range(3),range(len(bits))))
    edges=[]
    for i,(ph,k) in enumerate(st):
        for step in (-1,1):
            j=(ph+step)%3
            if {ph,j}=={0,2}:
                for l in range(len(bits)): edges.append((i,st.index((j,l)),R(1,2*len(bits))))
            else: edges.append((i,st.index((j,k)),R(1,2)))
    Q=gen(len(st),edges); v=s.Matrix([bits[k][ph] for ph,k in st])
    assert Q==Q.T and all(Q[i,i]==-1 for i in range(Q.rows))
    return Q,v

def solve(A,b):
    num,den=DomainMatrix.from_Matrix(A).solve_den(DomainMatrix.from_Matrix(b))
    ans=num.to_Matrix()/s.sympify(den); assert A*ans==b
    return ans

def check(parity):
    Qy,Y=model(parity); m=Qy.rows
    st=list(product((-1,1),repeat=2))
    Qm=gen(4,[(i,st.index((-x,z)),R(1,2)) for i,(x,z) in enumerate(st)]+[(i,st.index((x,-z)),R(2-x*z,2)) for i,(x,z) in enumerate(st)])
    pm=s.Matrix([(1+R(1,3)*x*z)/4 for x,z in st]); assert pm.T*Qm==s.zeros(1,4)
    Q=s.kronecker_product(Qm,s.eye(m))+s.kronecker_product(s.eye(4),Qy)
    p=s.kronecker_product(pm,s.ones(m,1)/m)
    Z=s.kronecker_product(s.Matrix([z for x,z in st]),Y)
    X=s.kronecker_product(s.Matrix([x for x,z in st]),s.ones(m,1))
    assert p.T*Q==s.zeros(1,Q.rows) and (X.T*s.diag(*Z)*p)[0]==0
    assert (s.ones(1,Q.rows)*s.diag(*Z)*p)[0]==0
    beta=R(1,2); lam=R(1); v=p; mom=[]; P=None
    for k in range(1,4):
        v=solve(k*lam*s.eye(Q.rows)-Q.T,k*lam*beta*s.diag(*Z)*v)
        mom.append(((s.ones(1,Q.rows)*v)[0],(X.T*v)[0]))
        if k==1: P=(Z.T*v)[0]/beta
    return mom,P

if __name__=='__main__':
    a,P=check(True); b,Q=check(False)
    c=R(8131,113832); t=R(40031,274790448)
    assert a==[(0,0),(c,0),(0,t)] and b==[(0,0),(c,0),(0,0)] and P==Q
    C=t*t*(1/(4*(1+3*c))+3/(4*(1-c)))
    assert C==R(104236579070167,4845901663391994003600)>0
    print('Identical readout return statistic P=',P,'; joint capacity',C,'vs 0')
    # S22 prime simplification and variable-G derivative check.
    G,m,l,L,r,y=s.symbols('G m l L r y',positive=True)
    assert s.cancel(1/(G+l-y/(G+L+r))-1/(G+l-y/(G+l)) + y*(L+r-l)/((G+l)*(G+L+r)*(G+l-y/(G+L+r))*(G+l-y/(G+l))))==0
    print('Integral comparison identity checked.')
