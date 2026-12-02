"""Exact checks of RO4 closure and T1/T3 examples; Python 3 + SymPy."""
from itertools import product
import sympy as s
from sympy.polys.matrices import DomainMatrix
R = s.Rational

def solve(A,b):
    num,den=DomainMatrix.from_Matrix(A).solve_den(DomainMatrix.from_Matrix(b))
    v=num.to_Matrix()/s.sympify(den)
    assert A*v==b
    return v

def generator(states,edges):
    Q=s.zeros(len(states)); ix={v:i for i,v in enumerate(states)}
    for u,v,w in edges:
        if u!=v: Q[ix[u],ix[v]]+=w
    for i in range(Q.rows): Q[i,i]=-sum(Q[i,j] for j in range(Q.cols) if i!=j)
    return Q

def lag(r,f,eta,d,e):
    states=list(product((-1,1),repeat=3)); edges=[]
    for y,z,m in states:
        u=(y,z,m)
        edges.extend([(u,(-y,z,m),r/2),(u,(y,-z,m),f*(1-eta*y*z)/2),(u,(y,z,-m),d*(1+e-(1-e)*z*m)/2)])
    Q=generator(states,edges); L=Q.T; L[-1,:]=s.ones(1,8); rhs=s.zeros(8,1); rhs[-1]=1
    p=solve(L,rhs); assert all(v>0 for v in p) and (p.T*Q).is_zero_matrix
    A=eta*f/(r+f); B=d*(1-e)*A/(r+d*(1+e)); D=(f*eta*B+d*(1-e))/(f+d*(1+e))
    assert all(p[i]==(1+y*z*A+y*m*B+z*m*D)/8 for i,(y,z,m) in enumerate(states))
    cap=sum((z*A+m*B)**2/(4*(1+z*m*D)) for z,m in product((-1,1),repeat=2))
    assert cap==(A+B)**2/(2*(1+D))+(A-B)**2/(2*(1-D))
    assert d*(1-D-e*(1+D))==f*(D-eta*B)

for r,d,eta,a,f in product((R(1),R(2)),(R(1,3),R(3)),(R(1),R(3,5)),(R(1,2),R(2)),(R(1,10),R(1,10000))):
    lag(r,f,eta,d,a*f)
f,r,d,a,eta=s.symbols('f r d a eta',positive=True)
e=a*f; A=eta*f/(r+f); B=d*(1-e)*A/(r+d*(1+e)); D=(f*eta*B+d*(1-e))/(f+d*(1+e))
assert s.simplify(s.limit((1-D)/f,f,0)-1/d-2*a)==0
assert s.simplify(s.limit((A-B)/f,f,0)-eta/(r+d))==0
assert s.simplify(s.limit((D-eta*B)/2,f,0)-R(1,2))==0
print('32 exact lag generators and 3 symbolic limits passed')

# Reconstruct the S24 upstream model and reader moments independently.
def witness(parity):
    bits=[(u,v,u*v) for u,v in product((-1,1),repeat=2)] if parity else list(product((-1,1),repeat=3))
    phase=list(product(range(3),range(len(bits)))); edges=[]
    for h,j in phase:
        for t in ((h+1)%3,(h-1)%3):
            if {h,t}=={0,2}:
                edges.extend([((h,j),(t,l),R(1,2*len(bits))) for l in range(len(bits))])
            else: edges.append(((h,j),(t,j),R(1,2)))
    Qy=generator(phase,edges); Y=s.Matrix([bits[j][h] for h,j in phase]); n=len(phase)
    xm=list(product((-1,1),repeat=2)); edges=[]
    for x,m in xm: edges.extend([((x,m),(-x,m),R(1,2)),((x,m),(x,-m),R(2-x*m,2))])
    Qm=generator(xm,edges); Q=s.kronecker_product(Qm,s.eye(n))+s.kronecker_product(s.eye(4),Qy)
    p=s.kronecker_product(s.Matrix([(1+R(1,3)*x*m)/4 for x,m in xm]),s.ones(n,1)/n)
    X=s.kronecker_product(s.Matrix([x for x,m in xm]),s.ones(n,1)); Z=s.kronecker_product(s.Matrix([m for x,m in xm]),Y)
    assert Q*X==-X and (p.T*Q).is_zero_matrix
    v=p; moments=[]
    for k in range(1,4):
        v=solve(k*s.eye(Q.rows)-Q.T,R(k,2)*s.diag(*Z)*v)
        moments.append((sum(v),(X.T*v)[0]))
    return moments

u,v=witness(True),witness(False); c=R(8131,113832); t=R(40031,274790448)
assert u==[(0,0),(c,0),(0,t)] and v==[(0,0),(c,0),(0,0)]
# Actual unobserved-age fair binary classification risk gap and T1 bound.
assert t/2<R(3,32)
# A positive thermal parity merger (alignment 1/2, rate 1), same autonomous input r=1.
# Stationary dE[XU]/dt=-(r+mu)E[XU]+mu*alpha*E[X R1 R2 R3].
assert t/4==R(40031,1099161792)>0
print('S24 moments reproduced; T1 risk gap',t/2,'<',R(3,32),'; T3 merger moment',t/4)

# T2: every possible sample-phase/reset pattern for orders 3 and 4.
# A tuple drawn uniformly at even parity; B is fully independent.
# A nonzero moment needs empty odd support or full odd support in each epoch.
for n in (3,4):
    tuples=list(product((-1,1),repeat=n)); even=[b for b in tuples if s.prod(b)==1]
    def moment(bits,idx): return sum(s.prod(b[i] for i in idx) for b in bits)/R(len(bits))
    ma={idx:moment(even,idx) for length in range(n+1) for idx in product(range(n),repeat=length)}
    mb={idx:moment(tuples,idx) for idx in ma}
    for phases in product(range(n),repeat=n):
        for cuts in product((0,1),repeat=n-1):
            epochs=[[phases[0]]]
            for cut,ph in zip(cuts,phases[1:]):
                if cut: epochs.append([])
                epochs[-1].append(ph)
            x=s.prod(ma[tuple(e)] for e in epochs)-s.prod(mb[tuple(e)] for e in epochs)
            assert x==int(not any(cuts) and len(set(phases))==n)
    for length in range(n):
        assert all(ma[idx]==mb[idx] for idx in ma if len(idx)==length)
    m=128*n
    assert 16*(m+2)*(n-1)/R(m*m)<R(1,7)
print('T2: all 3- and 4-sample phase/reset patterns and probability bounds passed')
