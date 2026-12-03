# Independent check of U2 witness and U1 Jensen step, and U3 completeness counterexample sanity.
import numpy as np, itertools
from scipy.linalg import null_space
from scipy.optimize import brentq
np.random.seed(0)
th=1.0; r=1.0
def stationary(Qm):
    ns=null_space(Qm.T); p=np.abs(ns[:,0]); return p/p.sum()
# ---- U2 witness: n=2 inputs each flipping at r/2, joint bit M with energy E=-th*atanh(eta)*M*X1*X2, rates gamma(1-eta*M*Y)/2
gamma=20.; eta=0.2
states=list(itertools.product([-1,1],[-1,1],[-1,1]))  # x1,x2,m
idx={s:i for i,s in enumerate(states)}
N=len(states); Qm=np.zeros((N,N))
E=lambda x1,x2,m: -th*np.arctanh(eta)*m*x1*x2
for s in states:
    x1,x2,m=s; i=idx[s]
    for t in [(-x1,x2,m),(x1,-x2,m)]: Qm[i,idx[t]]+=r/2
    Qm[i,idx[(x1,x2,-m)]]+=gamma*(1-eta*m*x1*x2)/2
np.fill_diagonal(Qm,-Qm.sum(1))
p=stationary(Qm)
# check LDB for M jumps
for s in states:
    x1,x2,m=s; k=gamma*(1-eta*m*x1*x2)/2; kr=gamma*(1+eta*m*x1*x2)/2
    assert abs(np.log(k/kr)-(E(x1,x2,m)-E(x1,x2,-m))/th)<1e-12
# capacity for Y=x1x2
C=0
for m in [-1,1]:
    pm=sum(p[idx[s]] for s in states if s[2]==m)
    ey=sum(p[idx[s]]*s[0]*s[1] for s in states if s[2]==m)/pm
    C+=pm*ey**2
# work: signal work at input flips
W=0
for s in states:
    x1,x2,m=s
    for t in [(-x1,x2,m),(x1,-x2,m)]: W+=p[idx[s]]*(r/2)*(E(*t)-E(*s))
A=sum(p[idx[s]]*gamma*(1-eta*s[2]*s[0]*s[1])/2 for s in states)
print("C",C,4/121,"w",W/(r*th),(2/11)*np.log(1.5),"A",A,106/11)
F=lambda c: np.sqrt(c)*np.arctanh(np.sqrt(c))
Finv=lambda y: brentq(lambda c:F(c)-y,0,1-1e-15)
w=W/(r*th)
print("joint sup F^-1(w/2)",Finv(w/2),"local single-branch [F^-1(w/2)]^2",Finv(w/2)**2,"local mixture bound 3w/8",3*w/8)
# exact local mixture sup: concave envelope slope sup s^n/(nF(s))
ss=np.linspace(1e-6,1-1e-9,200000); print("max eff n=2",max(ss**2/(2*F(ss))),"bound 3/8")
# ---- random local factorized devices: each local 2-3 state device coupled to its own X_i, check C_i<=F^-1(w_i) and product
def random_local(K):
    # states (x,z); random energies E(z,x), random rates sym part, plus random driving w
    E=np.random.randn(K,2)*2; S=np.random.rand(K,K)*5; S=S+S.T; drv=np.random.randn(K,K); drv=drv-drv.T
    xs=[-1,1]; st=[(x,z) for x in xs for z in range(K)]; id_={s:i for i,s in enumerate(st)}
    Qm=np.zeros((2*K,2*K))
    for (x,z) in st:
        Qm[id_[(x,z)],id_[(-x,z)]]+=r/2
        for z2 in range(K):
            if z2==z: continue
            xi=xs.index(x)
            a=(drv[z,z2]-E[z2,xi]+E[z,xi])/th
            Qm[id_[(x,z)],id_[(x,z2)]]=S[z,z2]*np.exp(a/2)
    np.fill_diagonal(Qm,-Qm.sum(1)); p=stationary(Qm)
    W=0
    for (x,z) in st:
        xi=xs.index(x); W+=p[id_[(x,z)]]*(r/2)*(E[z,1-xi]-E[z,xi])
        for z2 in range(K):
            if z2!=z: W+=p[id_[(x,z)]]*Qm[id_[(x,z)],id_[(x,z2)]]*drv[z,z2]
    C=0
    for z in range(K):
        pz=p[id_[(-1,z)]]+p[id_[(1,z)]]; m=(p[id_[(1,z)]]-p[id_[(-1,z)]])/pz; C+=pz*m*m
    return C,W/(r*th)
worst=0
for trial in range(300):
    c1,w1=random_local(np.random.randint(2,5)); c2,w2=random_local(np.random.randint(2,5))
    assert w1>=F(c1)-1e-10 and w2>=F(c2)-1e-10
    ratio=c1*c2/(w1+w2); worst=max(worst,ratio)
    assert c1*c2 <= Finv((w1+w2)/2)**2+1e-12
print("max C_local/w over random local pairs",worst,"<= 3/8")
# ---- U1 Jensen step numeric: random reversible lumpable chain (product of two telegraphs with different rates is lumpable to X1? use 3x2 product lumped to first factor)
def rand_rev(k):
    pi=np.random.rand(k); pi/=pi.sum(); S=np.random.rand(k,k); S=S+S.T
    Q=S/pi[:,None]; np.fill_diagonal(Q,0); np.fill_diagonal(Q,-Q.sum(1)); return Q,pi
Qa,pa=rand_rev(3); Qb,pb=rand_rev(2)
Q=np.kron(Qa,np.eye(2))+np.kron(np.eye(3),Qb); pi=np.kron(pa,pb)
blocks=[[0,1],[2,3],[4,5]]
def ell(Q,pi,U):
    tot=0
    for i in range(U.shape[1]):
        u=U[:,i]/pi
        for x in range(len(pi)):
            for y in range(len(pi)):
                if x!=y and Q[x,y]>0: tot+=pi[x]*Q[x,y]*(u[x]*np.log(u[x]/u[y])-u[x]+u[y])
    return tot
for t in range(50):
    K=3; L=np.random.rand(6,K); L/=L.sum(1,keepdims=True); U=pi[:,None]*L
    Ub=np.array([U[b].sum(0) for b in blocks])
    assert ell(Q,pi,U)>=ell(Qa,pa,Ub)-1e-12
print("U1 Jensen step ok")
