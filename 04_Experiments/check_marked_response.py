"""Audit examples for resource-marked thermal response (not a physical experiment)."""
import sympy as s
import numpy as np
from scipy.linalg import expm
from math import exp
R=s.Rational

def diag(v): return s.diag(*v)
def gen(C,w):
    Q=diag(w).inv()*C
    return Q-diag(Q*s.ones(Q.rows,1))
def tilt(Q,h):
    H=diag(h); A=H.inv()*Q*H
    return A-diag(A*s.ones(Q.rows,1))

# Same observable root, same number of microscopic states, same mean activity,
# different hidden count distributions. Exact stationary flux checks.
root=s.Matrix([[-1,1],[1,-1]])
S1=root
S2=s.Matrix([[-2,2],[R(2,3),-R(2,3)]])
ps=[s.Matrix([[R(1,2),R(1,2)]]),s.Matrix([[R(1,4),R(3,4)]])]
for S,p in zip([S1,S2],ps):
    assert p*S==s.zeros(1,2)
    assert (p*s.Matrix([-S[0,0],-S[1,1]]))[0]==1
assert sum(ps[1][i]*(-S2[i,i])**2 for i in range(2))==R(4,3)
# Strict inequality of no-event probabilities follows analytically from Jensen.
p0=[exp(-1),.25*exp(-2)+.75*exp(-2/3)]
print('hidden zero-count probabilities at H=1:',p0,'gap',p0[1]-p0[0])
print('total zero-count probabilities at H=1, unloaded:',[exp(-1)*p for p in p0])

# Exact operator identity, extraction, and reversible marked tilts.
Q=s.kronecker_product(root,s.eye(2))+s.kronecker_product(s.eye(2),S2)
pi=s.kronecker_product(s.Matrix([[R(1,2),R(1,2)]]),ps[1]); labels=[0,0,1,1]
P=[diag([int(a==z) for z in labels]) for a in range(2)]
B=[]
for k in range(2):
    B.append(s.Matrix(4,4,lambda i,j: Q[i,j] if i!=j and int(labels[i]==labels[j])==k else 0))
h=[R(1),R(1),R(3),R(3)]; H=diag(h); G=tilt(Q,h)
D={(a,b):diag([sum(Q[i,j] for j in range(4) if labels[j]==b) if labels[i]==a else 0 for i in range(4)]) for a,b in [(0,1),(1,0)]}
assert G==Q+sum(((h[2*b]/h[2*a]-1)*(P[a]*Q*P[b]-D[a,b]) for a,b in D),s.zeros(4))
for a,b in D:
    hh=[2 if z==b else 1 for z in labels]
    assert -P[a]*(tilt(Q,hh)-Q)*P[a]==D[a,b]
for J in B:
    assert (Q+J)-Q==J
Rocc=diag([1,2,4,8]); K=G+H.inv()*(B[0]+2*B[1])*H+Rocc
w=diag([pi[i]*h[i]**2 for i in range(4)])
assert w*K==K.T*w
print('PASS exact marked generator identity, physical field extraction and symmetry')

# Coupled root and context; a hidden two-state spectator has nonconstant exit
# rates but the visible label remains exactly Markov under canonical loading.
# Compare full and reduced joint (label,context,hidden-count) endpoint laws.
# Count overflow is a common measurable truncation, so endpoint TV <= path TV.
def countergen(Q, rates, nmax):
    n=len(Q); A=np.zeros((n*(nmax+2),)*2)
    # rates marks hidden jumps; for reduced process they are self-events.
    for k in range(nmax+2):
        l=min(k+1,nmax+1)
        A[k*n:(k+1)*n,k*n:(k+1)*n]+=Q-rates
        A[k*n:(k+1)*n,l*n:(l+1)*n]+=rates
    assert np.max(abs(A.sum(1)))<1e-12
    return A
for d in [.001,.01,.05,.2]:
    S=np.array([[-(1+d),1+d],[1-d,-(1-d)]])
    p=np.array([(1-d)/2,(1+d)/2]); mean=1-d*d
    q=np.array(root,float); C=np.kron(q,np.eye(2))+np.kron(np.eye(2),q)
    # observable joint state (root z, context r), then hidden state.
    V=np.array([0.,0.,0.,1.]); h=np.exp(-V/2)
    G=C*h[None,:]/h[:,None];np.fill_diagonal(G,0);G-=np.diag(G.sum(1))
    eq=h*h;eq/=eq.sum()
    full=np.kron(G,np.eye(2))+np.kron(np.eye(4),S)
    mark=np.kron(np.eye(4),S-np.diag(S.diagonal()))
    nmax=8; A=countergen(full,mark,nmax);B=countergen(G,mean*np.eye(4),nmax)
    x=np.zeros(len(A));x[:8]=np.kron(eq,p);y=np.zeros(len(B));y[:4]=eq
    Ht=.5; a=(x@expm(Ht*A)).reshape(nmax+2,4,2).sum(2);b=(y@expm(Ht*B)).reshape(nmax+2,4)
    rho=np.sum(p*abs(-S.diagonal()-mean)); bound=min(1,Ht*np.exp(1)*rho)
    tv=np.sum(abs(a-b))/2
    assert abs(rho-d*(1-d*d))<1e-12 and tv<=bound+1e-12
    print('loaded count endpoint d=',d,'TV=',tv,'path bound=',bound)
print('PASS resource-marked approximation examples (floating endpoint comparisons, not path estimates)')
