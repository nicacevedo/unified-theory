"""Exact comparison of fixed-barrier and fixed-reactivity energy coupling."""
import sympy as s
import numpy as np
from scipy.linalg import expm
R=s.Rational
Q=s.Matrix([[-7,3,3,1],[3,-8,3,2],[3,3,-10,4],[1,2,4,-7]])
S=s.diag(R(2,3)*s.ones(3)-s.eye(3),s.eye(1)); Q2=S*Q*S
P=s.diag(1,1,1,0); mu=s.Matrix([[R(1,3)]*3+[0]]); f=s.Matrix([1,1,1,0])
def loaded(M,h,kind):
    H=s.diag(*h)
    if kind=='fixed barriers': return H**(-2)*M
    A=H.inv()*M*H
    return A-s.diag(*(A*s.ones(M.rows,1)))
for root in [True,False]:
    C=s.Matrix([[-R(1,1000),R(1,1000)],[R(1,1000),-R(1,1000)]])
    matrices=[Q,Q2] if root else [s.kronecker_product(M,s.eye(2))+s.kronecker_product(s.eye(4),C) for M in [Q,Q2]]
    T=S if root else s.kronecker_product(S,s.eye(2))
    init=mu if root else s.kronecker_product(mu,s.Matrix([[0,1]]))
    obs=f if root else s.kronecker_product(f,s.ones(2,1))
    h=[1,1,1,10] if root else [10 if i==3 and r==1 else 1 for i in range(4) for r in range(2)]
    W=s.diag(*[v*v for v in h])
    for kind in ['fixed barriers','fixed reactivities']:
        A,B=[loaded(M,h,kind) for M in matrices]
        assert all(M*s.ones(M.rows,1)==s.zeros(M.rows,1) and W*M==M.T*W for M in [A,B])
        if kind=='fixed barriers':
            assert B==T*A*T and init*T==init and T*obs==obs
        else:
            assert B!=T*A*T
        vals=[(np.array(init,float)@expm(np.array(M,float)/8)@np.array(obs,float)).item() for M in [A,B]]
        print('root' if root else 'autonomous load',kind,vals,'difference',vals[0]-vals[1])
# Gauge is physically anchored: shift all wells without shifting barriers changes clocks.
print('PASS exact similarity and Gibbs detailed balance for fixed-barrier law, and its failure for fixed reactivities.')
