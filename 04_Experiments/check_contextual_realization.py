"""Exact checks for finite-state contextual realization; numerical probes illustrative."""
from fractions import Fraction as F
from math import log, factorial
import numpy as np
from scipy.linalg import expm

def generator(q):
    return [[-sum(row[j] for j in range(len(q)) if j!=i) if i==j else row[j] for j in range(len(q))] for i,row in enumerate(q)]
def stat(p,q):
    return [sum(p[i]*q[i][j] for i in range(len(p))) for j in range(len(p))]
p = [[F(1,2),F(1,3),F(1,6)],[F(1,6),F(1,3),F(1,2)]]
rho = [[F(7,12),F(1,3),F(1,12)],[F(1,12),F(1,3),F(7,12)]]
q = [generator([[4*r[j] for j in range(3)] for i in range(3)]) for r in rho]
qd = [[row[:] for row in a] for a in q]
for i in range(3):
    j=(i+1)%3
    qd[0][i][j]+=F(1,12)/p[0][i]
    qd[0][j][i]-=F(1,12)/p[0][j]
qd[0]=generator(qd[0])
def activity(k):
    return -sum(p[x][i]*k[x][i][i] for x in range(2) for i in range(3))/2
def work(k):
    return sum(float((p[x][i]*k[x][i][j]-p[x][j]*k[x][j][i])/2)*log(float(k[x][i][j]/k[x][j][i])) for x in range(2) for i in range(3) for j in range(i+1,3))
for k in [q,qd]:
    for x in range(2):
        assert stat(p[x],k[x])==[p[x][j]-p[1-x][j] for j in range(3)]
        assert all(k[x][i][j]>0 for i in range(3) for j in range(3) if i!=j)
assert activity(q)==activity(qd)==F(7,3)
assert all(rho[x][i]*q[x][i][j]==rho[x][j]*q[x][j][i] for x in range(2) for i in range(3) for j in range(3))
cyc = qd[0][0][1]*qd[0][1][2]*qd[0][2][0]/(qd[0][1][0]*qd[0][2][1]*qd[0][0][2])
assert cyc==F(1071,125)
post=[p[0][i]/(p[0][i]+p[1][i]) for i in range(3)]
capacity=sum((p[0][i]+p[1][i])/2*(2*post[i]-1)**2 for i in range(3))
assert capacity==F(1,6)
assert abs(work(q)-log(7)/3)<1e-12
print('activity:',activity(q),'capacity:',capacity,'cycle ratio:',cyc,'work:',work(q),work(qd),'coupling span:',2*log(7))
w=[[F(1,4),F(3,4)],[F(2,5),F(3,5)],[F(1,3),F(2,3)]]
for x in range(2):
    Q=generator([[F(1)*w[i//2][j%2] if i//2==j//2 else q[x][i//2][j//2]*w[j//2][j%2] for j in range(6)] for i in range(6)])
    eq=[rho[x][i//2]*w[i//2][i%2] for i in range(6)]
    assert all(eq[i]*Q[i][j]==eq[j]*Q[j][i] for i in range(6) for j in range(6))
    for r in range(3):
        M=[[F(1) if i==j else F(1+r+j,1+r+i) for j in range(3)] for i in range(3)]
        QL=generator([[Q[i][j]*M[i//2][j//2] for j in range(6)] for i in range(6)])
        qL=generator([[q[x][i][j]*M[i][j] for j in range(3)] for i in range(3)])
        assert all(sum(QL[i][j] for j in range(6) if j//2==b)==qL[i//2][b] for i in range(6) for b in range(3))
k=np.array(qd[0],float); A=k.T.copy(); A[-1,:]=1; b=np.array([0,0,1]); r=np.linalg.solve(A,b)
for s in [0.05,0.1,0.25,0.5]:
    J=r[:,None]*expm(s*k); a=np.abs(J-J.T).sum()/4
    print('clamped lag',s,'TV distance from reversibility at least',a)
Q=np.full((4,4),.5); Q[0,1]=Q[1,0]=Q[2,3]=Q[3,2]=1; np.fill_diagonal(Q,0); Q-=np.diag(Q.sum(1))
QL=Q.copy(); QL[0,2]+=.5; QL[2,0]+=.5; QL[0,0]-=.5; QL[2,2]-=.5
assert QL[0,2:].sum()==1.5 and QL[1,2:].sum()==1
rng=np.random.default_rng(20261202); count=0; worst=0.
for _ in range(200):
    n=8; m=4; p_eq=rng.random(n)+.1; p_eq/=p_eq.sum()
    flux=rng.random((n,n)); flux=(flux+flux.T)/2; np.fill_diagonal(flux,0)
    flux*=10**rng.uniform(-2,1)
    Q=flux/p_eq[:,None]; Q-=np.diag(Q.sum(1)); K=max(-Q.diagonal())
    H=np.sqrt(p_eq)[:,None]*Q/np.sqrt(p_eq)[None,:]
    block=np.arange(n)//2; mass=np.bincount(block,weights=p_eq)
    V=np.zeros((n,m)); V[np.arange(n),block]=np.sqrt(p_eq/mass[block]); Pi=V@V.T
    L=(np.eye(n)-Pi)@H@V; leak=np.linalg.norm(L,2)
    residual=0.
    for a in range(m):
        i=np.where(block==a)[0]
        for b in range(m):
            if a==b: continue
            rates=Q[np.ix_(i,np.where(block==b)[0])].sum(1)
            mean=np.dot(p_eq[i],rates)/mass[a]
            residual+=np.dot(p_eq[i],rates*np.log(rates/mean)-rates+mean)
    assert residual<=np.sqrt(m)*leak+1e-8
    for t in [.05/K,.5/K,1/K]:
        P=expm(t*H); T=V.T@P@V; D=V.T@expm(2*t*H)@V-T@T
        B=(np.eye(n)-Pi)@P@V; d=np.linalg.norm(D,2)
        assert np.allclose(D,B.T@B,atol=1e-12)
        lower=np.sqrt(d)/t; upper=np.exp(2*K*t)*lower
        assert lower<=leak+1e-7 and leak<=upper+1e-7
        assert residual<=np.sqrt(m)*upper+1e-7
        worst=max(worst,residual/(np.sqrt(m)*upper)); count+=1
print('random equilibrium bounds:',count,'largest residual / guaranteed upper bound:',worst)
rho_d=[F(669,1170),F(406,1170),F(95,1170)]
assert stat(rho_d,qd[0])==[0,0,0]
K=max(-qd[0][i][i] for i in range(3)); u=K/4
R=[[F(i==j)+qd[0][i][j]/K for j in range(3)] for i in range(3)]
P=[[F(i==j) for j in range(3)] for i in range(3)]
S=[[F(0) for j in range(3)] for i in range(3)]
for n in range(13):
    for i in range(3):
        for j in range(3): S[i][j]+=u**n/factorial(n)*P[i][j]
    P=[[sum(P[i][k]*R[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
elo=sum((-u)**n/factorial(n) for n in range(14))
tail=u**13/factorial(13)/(1-u/14)
diff=abs(rho_d[0]*S[0][1]-rho_d[1]*S[1][0])
cert=F(3,2)*elo*(diff-tail*(rho_d[0]+rho_d[1]))
assert cert>F(185,10000)
print('certified clamped TV lower bound >',float(F(185,10000)))
