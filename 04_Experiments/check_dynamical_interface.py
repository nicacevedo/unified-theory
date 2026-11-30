"""Exact symbolic/rational checks for stationary refresh-interface composition.
Python 3.9+, SymPy. No floating-point tolerance enters the assertions.
"""
import sympy as s
from itertools import product
from random import Random
R=s.Rational

def gen(n, edges):
    Q=s.zeros(n)
    for i,j,v in edges:
        if i!=j: Q[i,j]+=v
    for i in range(n): Q[i,i]=-sum(Q[i,j] for j in range(n) if j!=i)
    return Q

def stationary(Q):
    n=Q.rows; A=Q.T.copy(); A[n-1,:]=s.ones(1,n)
    p=A.inv()*s.Matrix([0]*(n-1)+[1]); assert p.T*Q==s.zeros(1,n) and min(p)>0
    return p

def indicator(labels):
    return s.Matrix([[int(z==j) for j in range(max(labels)+1)] for z in labels])

def B(Q,p,C,a):
    return C.T*s.diag(*p)*(a*(a*s.eye(Q.rows)-Q).inv())*C

def refresh(Q,p,C,K,a):
    n,m=Q.rows,K.cols; z=[list(C.row(i)).index(1) for i in range(n)]
    G=gen(n*m,[(i*m+v,j*m+v,Q[i,j]) for i in range(n) for j in range(n) if i!=j for v in range(m)] + [(i*m+v,i*m+w,a*K[z[i],w]) for i in range(n) for v in range(m) for w in range(m) if v!=w])
    U=(a*(a*s.eye(n)-Q.T).inv())*s.diag(*p)*C*K
    pp=s.Matrix(list(U)); assert pp.T*G==s.zeros(1,n*m) and min(pp)>0 and sum(pp)==1
    return G,pp,indicator([v for i in range(n) for v in range(m)]),U

def predict(Q,p,C,K,a,b):
    A=B(Q,p,C,a); D=s.diag(*list(K.T*C.T*p))
    if a==b:
        inv=(a*s.eye(Q.rows)-Q).inv(); L=C.T*s.diag(*p)*(a*a*inv*inv)*C
    else: L=(a*B(Q,p,C,b)-b*A)/(a-b)
    return b/(b+a)*D+a/(b+a)*K.T*L*K

def check_cascades():
    rng=Random(4923); count=0
    for j in range(8):
        n=3; Q=gen(n,[(i,k,R(rng.randrange(1,8),rng.randrange(1,5))) for i in range(n) for k in range(n) if i!=k]); p=stationary(Q)
        C=indicator([0,1,1]); K=s.Matrix([[R(1,5),R(4,5)],[R(2,3),R(1,3)]])
        a=R(j+1,3); G,pp,E,U=refresh(Q,p,C,K,a)
        assert C.T*U==B(Q,p,C,a).T*K
        W=s.zeros(K.rows,K.cols); A=0
        for i in range(n):
            z=list(C.row(i)).index(1)
            for v in range(K.cols):
                for w in range(K.cols):
                    if v==w: continue
                    f=pp[i*K.cols+v]*a*K[z,w]; W[z,w]+=f;W[z,v]-=f;A+=f
        expected=a*(s.diag(*list(C.T*p))*K-B(Q,p,C,a).T*K)
        assert W==expected and A==a*(1-s.trace(K.T*B(Q,p,C,a)*K))
        for b in [a, R(7,2)]:
            assert B(G,pp,E,b)==predict(Q,p,C,K,a,b);count+=1
        K2=s.Matrix([[R(4,7),R(3,7)],[R(1,4),R(3,4)]])
        G2,p2,E2,U2=refresh(G,pp,E,K2,a)
        assert E.T*U2==predict(Q,p,C,K,a,a).T*K2
        assert B(G2,p2,E2,a)==predict(G,pp,E,K2,a,a);count+=1
    print('Exact random nonreversible cascades:',count,'resolvent comparisons, with work coefficients/activity verified.')

def counterexamples():
    Q=gen(3,[(i,j,1) for i in range(3) for j in range(3) if i!=j]);G=gen(3,[(0,1,R(3,2)),(1,0,R(3,2)),(1,2,R(3,2)),(2,1,R(3,2))]);p=s.ones(3,1)/3
    assert -(p.T*Q.diagonal().T)[0]==-(p.T*G.diagonal().T)[0]==2
    assert s.trace(B(Q,p,s.eye(3),1))==R(1,2) and s.trace(B(G,p,s.eye(3),1))==R(29,55)
    perm=[1,0,2];J=G.extract(perm,perm);K=s.Matrix([[R(3,4),R(1,4)],[R(1,2),R(1,2)],[R(1,2),R(1,2)]])
    assert s.trace(B(G,p,s.eye(3),1))==s.trace(B(J,p,s.eye(3),1))
    assert s.trace(K.T*B(G,p,s.eye(3),1)*K)!=s.trace(K.T*B(J,p,s.eye(3),1)*K)
    print('Counterexamples: equal one-time law/work/activity, different readout return probabilities; trace insufficient for arbitrary channel.')

def pair_not_triple():
    def model(parity):
        bits=[(a,b,a*b) for a,b in product((-1,1),repeat=2)] if parity else list(product((-1,1),repeat=3))
        states=list(product(range(3),range(len(bits)))); n=len(states); E=[]
        for i,(ph,k) in enumerate(states):
            for step in [-1,1]:
                y=(ph+step)%3
                if {ph,y}=={0,2}:
                    for l in range(len(bits)):E.append((i,states.index((y,l)),R(1,2*len(bits))))
                else:E.append((i,states.index((y,k)),R(1,2)))
        Q=gen(n,E); p=s.ones(n,1)/n; m=s.Matrix([bits[k][ph] for ph,k in states]); C=indicator([int(v==1) for v in m]); assert Q==Q.T and p.T*Q==s.zeros(1,n)
        return Q,p,m,C
    Q,p,m,C=model(True);G,q,v,E=model(False)
    for k in range(1,Q.rows+G.rows+2): assert B(Q,p,C,R(k))==B(G,q,E,R(k))
    coeff=lambda Q,p,m:(p.T*s.diag(*m)*Q*s.diag(*m)*Q*m)[0]
    assert coeff(Q,p,m)==R(1,6) and coeff(G,q,v)==0
    print('Pair law not full process: 12/24-state reciprocal models, identical rational pair transforms; triple t^2 coefficient 1/6 vs 0.')

if __name__=='__main__':
    check_cascades();counterexamples();pair_not_triple()
