"""Chemical weighted sums: exact rational lumping checks and floating mean-work comparisons.
No hardware data or interval certification. Python, NumPy, SciPy.
"""
from fractions import Fraction as F
from math import log, exp, ceil
import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson

# Exact rate aggregation for arbitrary microscopic counts, including reverse load flux.
p=[F(1,6),F(1,3),F(1,2)]; x=[F(1,4),F(3),F(1)]
C,CL,G,g,l,x0=map(F,[4,2,2,1,1,1]); y=sum(a*b for a,b in zip(p,x))
for n1 in range(5):
    for n2 in range(5):
        for n3 in range(5):
            for u in range(4):
                n=[n1,n2,n3]; N=sum(n)
                assert sum(G*a*b for a,b in zip(p,x))==G*y
                assert sum(G*a*v/(C*a) for a,v in zip(p,n))==G*N/C
                assert sum(g*a*v/(C*a) for a,v in zip(p,n))==g*N/C
                assert sum(g*a*u/CL for a in p)==g*u/CL
                # Product-Poisson detailed balance ratios at reference concentration.
                for a,v in zip(p,n):
                    assert G*a*x0/(G*(v+1)/C)==C*a*x0/(v+1)
                    if v:
                        assert (g*v/C)/(g*a*(u+1)/CL)==F(v,1)*CL/(C*a*(u+1))
print('PASS exact rational aggregate rates and reference detailed balance (500 count configurations)')

# Solve full physical concentration means and integrated mean by augmented exponential.
def means(p,x,groups,H=6.,C=4.,CL=2.,G=2.,g=1.,ell=.25,x0=1.):
    p=np.asarray(p);x=np.asarray(x);m=len(groups)
    w=np.array([p[a].sum() for a in groups]); b=np.array([p[a]@x[a]/p[a].sum() for a in groups]);n=m+1
    A=np.zeros((n,n));A[:m,:m]=-(G+g)/C*np.eye(m);A[:m,m]=g/C;A[m,:m]=g*w/CL;A[m,m]=-(g+ell)/CL
    f=np.r_[G*(b-x0)/C,0.]
    M=np.zeros((2*n+1,2*n+1));M[:n,:n]=A;M[:n,-1]=f;M[n:2*n,:n]=np.eye(n)
    v=expm(H*M)[:2*n,-1]; V=x0+v[:n]; I=x0*H+v[n:]
    W=G*sum(np.sum(p[a]*np.log(x[a]/x0)*(H*x[a]-I[j])) for j,a in enumerate(groups))
    out=np.array([w@V[:m],V[-1]])
    return W,out

def project(p,x,groups):
    q=np.zeros(len(p))
    for a in groups:q[a]=p[a]@x[a]/p[a].sum()
    return q

def J(H,C,G,g):
    k=(G+g)/C;return G*G/(G+g)*(H+np.expm1(-k*H)/k)

rng=np.random.default_rng(20261212);maxgap=0.;maxresp=0.;minimum=1.
coarse=[list(range(4))]; mid=[[0,1],[2,3]]; full=[[i] for i in range(4)]
for _ in range(250):
    p=rng.uniform(.1,1,4);p/=sum(p);x=np.exp(rng.uniform(-3,2,4));H,C,CL,G,g,ell=np.exp(rng.uniform(-1,1,6));j=J(H,C,G,g)
    v=[means(p,x,P,H,C,CL,G,g,ell) for P in [coarse,mid,full]]
    for k,P,Q in [(0,coarse,mid),(1,mid,full),(0,coarse,full)]:
        t={0:0,1:1}[k];u=1 if Q==mid else 2
        dx=project(p,x,Q)-project(p,x,P); dl=project(p,np.log(x),Q)-project(p,np.log(x),P)
        expect=j*np.dot(p*dx,dl);actual=v[t][0]-v[u][0]
        maxgap=max(maxgap,abs(expect-actual));maxresp=max(maxresp,np.max(abs(v[t][1]-v[u][1])))
        assert abs(expect-actual)<1e-9 and np.max(abs(v[t][1]-v[u][1]))<1e-10
        if Q==full: minimum=min(minimum,actual);assert actual>=-1e-10
    assert min(W for W,_ in v)>=-1e-10
print('PASS 250 randomized constant-input systems, 750 comparisons; max work residual',maxgap,'max output mean discrepancy',maxresp,'min singleton refinement saving',minimum)

p=np.ones(4)/4;x=np.array([.25,3.,1.,1.]);j=J(6,4,2,1)
print('Witness x=',x.tolist(),'J=',j,'analytic coarse-minus-intermediate work=',j*5/64*log(.75))
for label,P in [('central',coarse),('intermediate',mid),('singleton',full)]:
    W,v=means(p,x,P);print(label,'mean work/kBT',W,'common means',v.tolist())
    assert abs(v[-1]-means(p,x,coarse)[1][-1])<1e-12
print('Near-equilibrium reversals: t, exact analytic saving/J, saving/(J*t^4)')
for t in [.2,.1,.05,.01,.001]:
    gap=t*t/16*(.5*np.log1p(-t*t)-np.log1p(-t*t/4));assert gap<0
    print(t,gap,gap/t**4)
# Uniform precision sufficient by Poisson Chernoff/Bernstein; readout ideal.
_,v1=means(p,np.full(4,2.),coarse);a=v1[-1]-1
CL=2.;delta=.1;eps=.01;xmax=3.;s=ceil(2*(xmax+a*delta/3)*log(2/eps)/(CL*a*a*delta*delta))
for y in np.linspace(.25,3.,501):
    mu=s*CL*(1+a*(y-1));t=s*CL*a*delta
    fail=poisson.cdf(ceil(mu-t)-1,mu)+poisson.sf(np.floor(mu+t),mu)
    assert fail<=eps+1e-12
tr=ceil(log(s*(4+CL)*(xmax+1)/1e-4)/min(2/4,.25/CL))
reset=s*(4+CL)*(xmax+1)*exp(-min(2/4,.25/CL)*tr)
print('Poisson service: gain',a,'scale',s,'reset duration',tr,'joint reset bound',reset)
print('PASS all checks (exact rational structural checks; floating mean and probability calculations)')
