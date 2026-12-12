"""Weighted-sum circuits: exact projection and independent Gaussian moment checks.
Units normalized: theta=kBT=1 unless specified. No hardware experiment.
"""
import numpy as np
import sympy as s
from scipy.linalg import expm
from scipy.special import ndtr
from scipy.integrate import quad

# Exact common-mode projection of a three-group circuit with a capacitive load.
p=s.Matrix([s.Rational(1,6),s.Rational(1,3),s.Rational(1,2)])
C,G,g,CL,l,th=s.symbols('C G g CL l theta',positive=True)
A=s.zeros(4); A[:3,:3]=-(G+g)/C*s.eye(3); A[:3,3]=g/C*s.ones(3,1)
A[3,:3]=g/CL*p.T;A[3,3]=-(g+l)/CL
B=s.zeros(4,3);B[:3,:]=G/C*s.eye(3)
D=s.zeros(4);D[:3,:3]=2*th*(G+g)/C**2*s.diag(*[1/z for z in p]);D[:3,3]=-2*th*g/(C*CL)*s.ones(3,1);D[3,:3]=D[:3,3].T;D[3,3]=2*th*(g+l)/CL**2
P=s.zeros(2,4);P[0,:3]=p.T;P[1,3]=1
Ac=s.Matrix([[-(G+g)/C,g/C],[g/CL,-(g+l)/CL]])
Bc=s.Matrix.vstack(G/C*p.T,s.zeros(1,3))
Dc=2*th*s.Matrix([[(G+g)/C**2,-g/(C*CL)],[-g/(C*CL),(g+l)/CL**2]])
assert (P*A-Ac*P).applyfunc(s.simplify)==s.zeros(2,4)
assert P*B==Bc and (P*D*P.T-Dc).applyfunc(s.simplify)==s.zeros(2)
S=s.diag(*[th/(C*z) for z in p],th/CL)
assert (A*S+S*A.T+D).applyfunc(s.simplify)==s.zeros(4)
print('PASS exact rational/symbolic drift, noise projection and equilibrium covariance')

# Independently integrate means and covariances of all node voltages plus source work.
# Inputs fixed within each stage; stochastic source work = sum x_i dq_i.
def simulate(p,groups,stages,C=4.,CL=2.,theta=1.):
    p=np.array(p); n=len(p); m=len(groups); P=np.array([sum(p[k] for k in a) for a in groups]); cap=np.r_[C*P,CL]; N=m+2
    mean=np.zeros(N); cov=np.diag(np.r_[theta/cap,0.]); out=[]
    for t,G,g,l,x in stages:
        x=np.array(x); A=np.zeros((N,N)); b=np.zeros(N); columns=[]
        for j,ids in enumerate(groups):
            for i in ids:
                a=G*p[i]; A[j,j]-=a/cap[j];b[j]+=a*x[i]/cap[j];A[-1,j]-=a*x[i];b[-1]+=a*x[i]**2
                v=np.zeros(N);v[j]=1/cap[j];v[-1]=x[i];columns.append(np.sqrt(2*theta*a)*v)
            a=g*P[j];A[j,j]-=a/cap[j];A[j,m]+=a/cap[j];A[m,j]+=a/CL;A[m,m]-=a/CL
            v=np.zeros(N);v[j]=-1/cap[j];v[m]=1/CL;columns.append(np.sqrt(2*theta*a)*v)
        A[m,m]-=l/CL;v=np.zeros(N);v[m]=1/CL;columns.append(np.sqrt(2*theta*l)*v)
        L=np.array(columns).T;D=L@L.T
        # Block exponentials for affine mean and Lyapunov covariance.
        U=np.zeros((N+1,N+1));U[:N,:N]=A;U[:N,-1]=b;E=expm(t*U);mean=E[:N,:N]@mean+E[:N,-1]
        V=np.block([[A,D],[np.zeros_like(A),-A.T]]);E=expm(t*V);F=E[:N,:N];cov=F@cov@F.T+E[:N,N:]@F.T;cov=(cov+cov.T)/2
        T=np.zeros((3,N));T[0,:m]=P;T[1,m]=1;T[2,-1]=1
        out.append((T@mean,T@cov@T.T,mean.copy(),cov.copy()))
    return out

def proj(p,groups,x):
    y=np.zeros(len(p));
    for a in groups:y[a]=np.dot(p[a],x[a])/sum(p[a])
    return y

def saving(p,coarse,fine,stages,C=4.):
    d=np.zeros(len(p));delta=0.
    for t,G,g,l,x in stages:
        z=proj(p,fine,x)-proj(p,coarse,x); k=(G+g)/C
        deq=G/(G+g)*z;f=-np.expm1(-k*t)/k
        delta+=G*np.dot(p*z,deq*t+(d-deq)*f)
        d=deq+(d-deq)*np.exp(-k*t)
    return delta

rng=np.random.default_rng(20261212); maxerr=0.; mingap=1.
for _ in range(100):
    p=rng.uniform(.1,1,4);p/=p.sum();a=[[0,1,2,3]];b=[[0,1],[2,3]];c=[[0],[1],[2],[3]]
    stages=[(rng.uniform(.05,.4),rng.uniform(.2,2),rng.uniform(.1,1.5),rng.uniform(0,.5),rng.uniform(-1,1,4)) for j in range(4)]
    o=[simulate(p,k,stages) for k in (a,b,c)]
    for j in range(len(stages)):
        for i in (1,2):
            m0,V0,*_=o[0][j];m1,V1,*_=o[i][j]
            err=max(np.max(abs(m0[:2]-m1[:2])),np.max(abs(V0[:2,:2]-V1[:2,:2])),np.max(abs(V0[:2,2]-V1[:2,2])))
            maxerr=max(maxerr,err);assert err<1e-10
        for i,k0,k1 in [(0,a,b),(1,b,c)]:
            m0,V0,*_=o[i][j];m1,V1,*_=o[i+1][j];gap=m0[2]-m1[2];d=saving(p,k0,k1,stages[:j+1]);mingap=min(mingap,gap)
            assert gap>=-1e-11 and abs(gap-d)<1e-10 and abs(V0[2,2]-V1[2,2]-2*d)<1e-10
print('PASS 100 switched input/load examples, 800 nested refinement comparisons; max projected joint covariance/mean discrepancy',maxerr,'minimum work saving',mingap)

# A loaded, physically read out example, same total C and G and load.
p=np.ones(4)/4; x=np.array([1.,1.,-1.,-1.]); C=4.;CL=2.;G=2.;g=1.;l=.25;H=6.
for label,groups in [('one',[[0,1,2,3]]),('aligned two',[[0,1],[2,3]]),('mixed two',[[0,2],[1,3]]),('four',[[0],[1],[2],[3]])]:
    out=simulate(p,groups,[(H,G,g,l,x)],C,CL)[0];m,V,*_=out
    print(label,'balanced input: output mean',m[1],'variance',V[1,1],'mean work',m[2],'work variance',V[2,2])
# Nonzero common mean; same output with arbitrary input within [-1,1].
x=np.array([1.,1.,0.,0.]);
for label,groups in [('one',[[0,1,2,3]]),('two',[[0,1],[2,3]]),('four',[[0],[1],[2],[3]])]:
    m,V,_,_=simulate(p,groups,[(H,G,g,l,x)],C,CL)[0]
    print(label,'nonzero input: output mean',m[1],'variance',V[1,1],'mean work',m[2],'work variance',V[2,2])
# Reset after source waveforms set to 0, no source work, exact Gaussian reset TV.
for label,groups in [('one',[[0,1,2,3]]),('four',[[0],[1],[2],[3]])]:
    out=simulate(p,groups,[(H,G,g,l,x),(20.,G,g,l,np.zeros(4))],C,CL)[-1]
    m,V,mu,cov=out;cap=np.r_[C*np.array([sum(p[k] for k in a) for a in groups]),CL];dist=np.sqrt(np.dot(cap,mu[:-1]**2)); tv=2*ndtr(dist/2)-1
    print(label,'reset TV after 20 units',tv,'total source work',m[2])
print('PASS all checks; floating moment comparisons, no interval or experimental certification')
