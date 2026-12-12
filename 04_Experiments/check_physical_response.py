"""Exact rational counterexample and numerical checks of physical response.
SymPy, NumPy, SciPy. Floating checks are not interval certificates.
"""
import sympy as s
import numpy as np
from scipy.linalg import expm
from scipy.special import i0,i1
R=s.Rational

def tilt(Q,h):
    H=s.diag(*h); A=H.inv()*Q*H
    return A-s.diag(*(A*s.ones(Q.rows,1)))

def exact_interval(A,B,mu,f,t,n=80):
    def poly(M):
        v=f; acc=(mu*v)[0]
        for k in range(1,n+1):
            v=t*M*v/k; acc+=(mu*v)[0]
        return acc
    def error(M):
        a=t*max(sum(abs(M[i,j]) for j in range(M.cols)) for i in range(M.rows))
        assert a<n+2 and max(abs(x) for x in f)<=1 and sum(abs(x) for x in mu)==1
        return a**(n+1)/s.factorial(n+1)/(1-a/(n+2))
    d=poly(A)-poly(B); e=error(A)+error(B)
    return d-e,d+e

Q=s.Matrix([[-7,3,3,1],[3,-8,3,2],[3,3,-10,4],[1,2,4,-7]])
S=s.diag(R(2,3)*s.ones(3)-s.eye(3),s.eye(1)); P=s.diag(1,1,1,0); f=s.Matrix([1,1,1,0]); one=s.ones(4,1); Q2=S*Q*S
assert S*S==s.eye(4) and S*one==one and S*P==P*S
for M in (Q,Q2):
    assert M==M.T and M*one==s.zeros(4,1) and all(M[i,j]>0 for i in range(4) for j in range(4) if i!=j)
print('Q2:',Q2)
mu=s.Matrix([[R(1,3)]*3+[0]])
A,B=[tilt(M,s.Matrix([1,1,1,2])) for M in (Q,Q2)]
assert [(mu*(A**k-B**k)*f)[0] for k in range(4)]==[0,0,0,-R(160,27)]
h=s.Matrix([1,1,1,10]); p=s.Matrix([v**2/sum(a*a for a in h) for v in h]); A,B=[tilt(M,h) for M in (Q,Q2)]
for M in (A,B): assert s.diag(*p)*M==M.T*s.diag(*p)
lo,hi=exact_interval(A,B,mu,f,R(1,8)); assert -R(160,10000)<lo<hi<-R(159,10000)
print('static difference certified in (-.0160,-.0159):',float((lo+hi)/2))
# Fixed-clock, single-label field h_B=2: certified difference with weaker field.
lo,hi=exact_interval(*[tilt(M,s.Matrix([1,1,1,2])) for M in (Q,Q2)],mu,f,R(1,8))
assert hi<0
print('single-label field, fixed lag 1/8, certified sign negative:',float((lo+hi)/2))
C=s.Matrix([[-R(1,1000),R(1,1000)],[R(1,1000),-R(1,1000)]])
hj=s.Matrix([10 if i==3 and a==1 else 1 for i in range(4) for a in range(2)])
J=[tilt(s.kronecker_product(M,s.eye(2))+s.kronecker_product(s.eye(4),C),hj) for M in (Q,Q2)]
pj=s.diag(*[v*v for v in hj]); assert all(pj*M==M.T*pj for M in J)
mu_j=s.kronecker_product(mu,s.Matrix([[0,1]])); f_j=s.kronecker_product(f,s.ones(2,1))
lo,hi=exact_interval(*J,mu_j,f_j,R(1,8)); assert -R(160,10000)<lo<hi<-R(158,10000)
print('autonomous bidirectional load certified in (-.0160,-.0158):',float((lo+hi)/2))
for M in (Q,Q2):
    D=s.diag(*[M[i,3] if i<3 else 0 for i in range(4)])
    assert s.Matrix.hstack(one,f,D*f,D**2*f).rank()==4
    assert P*(tilt(M,s.Matrix([1,1,1,2]))-M)*P==-D
print('PASS exact similarity, detailed balance, certificates and response algebra')

rng=np.random.default_rng(20261205); ratios=[]
for _ in range(100):
    n,m,nr=6,3,3; z=np.arange(n)%m; p0=rng.uniform(.3,2,n); p0/=p0.sum(); rho=rng.uniform(.3,2,nr); rho/=rho.sum()
    def gen(p):
        a=rng.uniform(.01,.2,(len(p),len(p))); a=(a+a.T)/2; np.fill_diagonal(a,0); a=a/p[:,None]; return a-np.diag(a.sum(1))
    q=gen(p0); r0=gen(rho); ind=np.eye(m)[z]; pm=p0@ind; U=np.sqrt(p0)[:,None]*ind/np.sqrt(pm); Qs=np.sqrt(p0)[:,None]*q/np.sqrt(p0)[None,:]
    pr=U@U.T; residual=(np.eye(n)-pr)@Qs@U; norm=np.linalg.norm(residual,2); K=max(-np.diag(q)); tau=1/(2*K)
    T=U.T@expm(tau*Qs)@U; T2=U.T@expm(2*tau*Qs)@U; D=T2-T@T
    assert np.linalg.eigvalsh(D).min()>-1e-12
    sd=np.sqrt(np.linalg.norm(D,2)); upper=np.exp(2*K*tau)*sd/tau
    assert sd/tau<=norm+1e-10 and norm<=upper+1e-10
    coarse=(ind.T*p0)@q@ind/pm[:,None]
    base=np.kron(q,np.eye(nr))+np.kron(np.eye(n),r0); base_p=np.kron(p0,rho)
    vis=np.repeat(z,nr)*nr+np.tile(np.arange(nr),n); visind=np.eye(m*nr)[vis]
    cb=np.kron(coarse,np.eye(nr))+np.kron(np.eye(m),r0)
    prev=np.zeros(m*nr); initial=base_p.copy(); variation=0.
    for j in range(3):
        V=rng.uniform(-.6,.6,m*nr); osc=np.ptp(V); variation+=np.ptp(V-prev); prev=V
        h=np.exp(-V[vis]/2); g=base*h[None,:]/h[:,None]; np.fill_diagonal(g,0); g-=np.diag(g.sum(1))
        hc=np.exp(-V/2); cg=cb*hc[None,:]/hc[:,None]; np.fill_diagonal(cg,0); cg-=np.diag(cg.sum(1))
        eq=base_p*h*h; eq/=eq.sum(); assert np.max(abs(eq@g))<1e-10
        assert np.max(initial/eq)<=np.exp(variation)+1e-9
        delta=g@visind-cg[vis]; delta[np.arange(n*nr),vis]=0; hazard=abs(delta).sum(1)
        assert eq@hazard<=np.exp(osc)*np.sqrt(m)*norm+1e-9
        dt=.2; end=initial@expm(dt*g); assert np.max(end/eq)<=np.exp(variation)+1e-9
        tv=np.sum(abs(end@visind-(initial@visind)@expm(dt*cg)))/2
        bound=dt*np.exp(osc+variation)*np.sqrt(m)*upper
        assert tv<=bound+1e-9
        ratios.append(tv/bound); initial=end
print('PASS 100 two-lag checks, 300 switched physical-load checks; max endpoint/bound',max(ratios))

a=.3; grid=(np.arange(512)+.5)*2*np.pi/512; z=grid[:,None]; y=grid[None,:]
p=np.exp(-a*np.cos(z)*np.cos(y)); p/=p.sum(); b=a*np.sin(z)*np.cos(y)
bbar=-a*np.sin(z)*i1(a*np.cos(z))/i0(a*np.cos(z)); assert np.max(abs((p*b).sum(1)/p.sum(1)-bbar[:,0]))<1e-12
R2=(p*(b-bbar)**2/2).sum(); assert R2<=a*a/2
print('diffusion residual squared',R2,'illustrative path-TV bound',.5*np.sqrt(np.e*R2))
for _ in range(100):
    P=np.eye(2); integ=0.
    for j in range(5):
        f,r=rng.uniform(.01,3,2); dt=rng.uniform(.01,1); integ+=dt*(f+r)
        P=P@expm(dt*np.array([[-f,f],[r,-r]]))
    assert abs(np.linalg.det(P)-np.exp(-integ))<1e-12
    assert P[0,1]+P[1,0]<1+1e-12
print('PASS 100 open-loop two-state command schedules')
