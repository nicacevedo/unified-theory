"""Exact conditional temporal transport example (SymPy)."""
from itertools import product
import sympy as s
from check_dynamical_interface import gen, stationary, indicator, B
R=s.Rational
st=list(product(range(2),repeat=2))
Q=gen(4,[(i,st.index((1-x,z)),R(1,2)) for i,(x,z) in enumerate(st)]+[(i,st.index((x,1-z)),R(1,2) if x==z else R(5,2)) for i,(x,z) in enumerate(st)])
p=stationary(Q);C=indicator([z for x,z in st]);X=indicator([x for x,z in st])
U=X.T*s.diag(*p)*C;Qx=gen(2,[(0,1,R(1,2)),(1,0,R(1,2))]);L=R(2)
K=s.Matrix([[R(3,4),R(1,4)],[R(1,4),R(3,4)]])
V=L*(L*s.eye(2)-Qx.T).inv()*U;T=B(Q,p,C,L)
TV=sum(abs(x) for x in U-V)/2;diff=1-s.trace(T);A=L*(1-s.trace(K.T*T*K))
assert TV==R(1,12) and diff==R(7,30) and A==R(13,15)
P=L*(L*s.eye(4)-Q).inv();Gamma=[s.zeros(2) for _ in range(2)]
for i,(x,z) in enumerate(st):
    for j,(y,v) in enumerate(st):Gamma[y][z,v]+=p[i]*P[i,j]
assert sum(Gamma,s.zeros(2))==T
for x,G in enumerate(Gamma):
    assert G*s.ones(2,1)==V.row(x).T and G.T*s.ones(2,1)==U.row(x).T
assert L*(R(1,2)*(1-R(1,4))+R(1,4)*TV)==R(19,24)
print('Exact conditional transport margins, TV and activity bounds verified.')
