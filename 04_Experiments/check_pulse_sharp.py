"""Exact finite checks and numerical Riemann sums for sharp rare-pulse asymptotics."""
import itertools as it
import math
import sympy as s
R=s.Rational

def phi(x):
    if x==1 or x==-1: return math.log(2)
    return ((1+x)*math.log1p(x)+(1-x)*math.log1p(-x))/2

def model(m,d,delta,f,r):
    # State 0 blank; two sign-labelled chains 1..m and m+1..2m.
    N=2*m+1; W=s.zeros(N)
    for start in (1,m+1):
        for j in range(start,start+m-1): W[j,j+1]=d; W[j+1,j]=delta*d
        end=start+m-1; W[end,0]=d; W[0,end]=f*delta
    for i in range(N): W[i,i]=-sum(W[i,j] for j in range(N) if j!=i)
    k=[]
    for start in (1,m+1):
        row=s.ones(1,N)*delta/N; row[start]+=1-delta; k.append(row)
    u=(k[0]+k[1])/2; v=(k[1]-k[0])/2; I=s.eye(N)
    p=f*u*(f*I-W).inv(); b=f*v*((r+f)*I-W).inv()
    Q=s.diag(W+f*(s.ones(N,1)*k[0]-I),W+f*(s.ones(N,1)*k[1]-I))
    for i in range(N):
        Q[i,i]-=r/2; Q[i+N,i+N]-=r/2; Q[i,i+N]=Q[i+N,i]=r/2
    A=Q.T; A[-1,:]=s.ones(1,2*N); rhs=s.zeros(2*N,1); rhs[-1]=1
    pi=A.inv()*rhs
    assert pi.T==((p-b)/2).row_join((p+b)/2) and (pi.T*Q).is_zero_matrix
    assert all(z>0 for z in pi) and sum(pi)==1
    T=W[1:,1:]; c=W[0,1:]/f; alpha=sum(u[1:]); pr=p[:,1:]; br=b[:,1:]
    assert pr*(f*s.eye(N-1)-T)==f*(u[:,1:]+p[0]*c)
    assert br*((r+f)*s.eye(N-1)-T)==f*(v[:,1:]+b[0]*c)
    assert sum(p[i]*W[i,0]-p[0]*W[0,i] for i in range(1,N))==f*(alpha-sum(pr))
    pl=(u[:,1:]+c)*(-T).inv(); bl=v[:,1:]*(r*s.eye(N-1)-T).inv()
    return p,b,pl,bl,alpha

for m,d,delta,r,f in it.product((1,2,3),(R(1),R(4)),(R(1,10),R(1,100)),(R(1),),(R(1,100),R(1,100000))):
    model(m,d,delta,f,r)
print('24 exact full-chain and resolvent comparisons; flux identities passed')
# Perturbed-chain coefficient tends to the directed formula, with no infinite
# affinity used at any positive delta. These are numerical corroborations.
for m,d in ((2,3),(4,5),(8,8)):
    q=.8; r=R(1); delta=R(1,10**7); p,b,pl,bl,alpha=model(m,R(d),delta,R(1,100000),r)
    coeff=sum(float(a)*phi(q*float(c/a)) for a,c in zip(pl,bl))/float(alpha)
    ideal=sum(phi(q*(d/(d+1))**j) for j in range(1,m+1))/d
    assert abs(coeff-ideal)<1e-5
print('3 positive-reverse-rate coefficient limits checked numerically')
# Exact directed block algebra: age-bin mass and signed moments.
for m,d,r in it.product((1,2,5,8),(R(2),R(7)),(R(1),R(3))):
    Q=-d*s.eye(m)
    for j in range(m-1): Q[j,j+1]=d
    a=s.zeros(1,m); a[0]=R(1,2)
    p=a*(-Q).inv(); b=a*(r*s.eye(m)-Q).inv()
    assert all(p[j]==1/(2*d) and b[j]/p[j]==(d/(d+r))**(j+1) for j in range(m))
print('16 exact directed-block formula checks passed')
for q in (.5,1.):
    target=sum(q**(2*j)/(4*j*j*(2*j-1)) for j in range(1,100001))
    if q==1: assert abs(target-(math.log(2)-math.pi**2/24))<1e-10
    rows=[]
    for d in (8,32,128,512):
        approx=sum(phi(q*(d/(d+1))**j) for j in range(1,12*d+1))/d
        rows.append(approx)
    assert all(a<b for a,b in zip(rows,rows[1:])) and abs(rows[-1]-target)<.001
    print('q=',q,'Riemann sums=',rows,'integral=',target)
# Constants of anonymous-iid coupling bound: one-bit flip pairs opposite parity.
for n in (3,4,5,6):
    even=[z for z in it.product((-1,1),repeat=n) if math.prod(z)==1]
    counts={z:0 for z in it.product((-1,1),repeat=n) if math.prod(z)==-1}
    for z in even:
        for i in range(n):
            w=z[:i]+(-z[i],)+z[i+1:]; counts[w]+=1
    assert all(t==n for t in counts.values())
print('opposite-parity uniform coupling checked exactly')
