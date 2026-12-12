"""Temporal effort ordering: exact rational witness and independent moment checks."""
from fractions import Fraction as F
from math import factorial, log
import numpy as np
from scipy.linalg import expm

# Two equally weighted sources: (3,2) then (1,2), h=1/10, C=4,G=2,g=1.
# Alternating Taylor bounds for exp(-3/40); log via atanh series.
z=F(3,40)
e0=sum((-z)**i/F(factorial(i)) for i in range(14))
e1=e0+z**14/F(factorial(14))
assert 0<e0<e1<1

def log_bounds(x):
    t=(x-1)/(x+1); assert 0<t<1
    lo=2*sum(t**(2*j+1)/F(2*j+1) for j in range(16))
    hi=lo+2*t**33/(33*(1-t*t))
    return lo,hi

l1,u1=log_bounds(F(3,2)); l2,u2=log_bounds(F(2))
k=F(3,4); h=F(1,10)
Jlo=h/k-(1-e0)/k**2; Jhi=h/k-(1-e1)/k**2
Klo=((1-e1)/k)**2; Khi=((1-e0)/k)**2
lo=((l1+l2)*Jlo-u2*Khi)/4
hi=((u1+u2)*Jhi-l2*Klo)/4
assert Jlo>0 and hi<0
print('CERTIFIED chemical coarse-minus-singletons work enclosure:',float(lo),float(hi))

# Independent full mean propagation and integrated input-source work.
def simulate(p,groups,stages,C,CL,G,g,ell,effort):
    w=np.array([sum(p[a]) for a in groups]); m=len(w); n=m+1
    A=np.zeros((n,n)); A[:m,:m]=-(G+g)/C*np.eye(m); A[:m,m]=g/C
    A[m,:m]=g*w/CL; A[m,m]=-(g+ell)/CL
    v=np.ones(n); W=0.
    for h,x in stages:
        f=np.r_[[G*(p[a]@x[a])/w[j]/C for j,a in enumerate(groups)],ell/CL]
        B=np.zeros((2*n+1,2*n+1)); B[:n,:n]=A; B[:n,-1]=f; B[n:2*n,:n]=np.eye(n)
        u=expm(h*B)@np.r_[v,np.zeros(n),1.]
        v=u[:n]; I=u[n:2*n]
        W+=G*sum(np.sum(p[a]*effort(x[a])*(h*x[a]-I[j])) for j,a in enumerate(groups))
    return W,np.r_[w@v[:m],v[m]]

p=np.array([.5,.5]); coarse=[[0,1]]; fine=[[0],[1]]
stages=[(.1,np.array([3.,2.])),(.1,np.array([1.,2.]))]
args=(4.,2.,2.,1.,.25)
w0,y0=simulate(p,coarse,stages,*args,np.log); w1,y1=simulate(p,fine,stages,*args,np.log)
assert abs(w0-w1-float((lo+hi)/2))<1e-13 and np.max(abs(y0-y1))<1e-12
print('two-pulse chemical witness: coarse',w0,'fine',w1,'common means',y0.tolist())

# Independent scalar differential-mode integration, arbitrary waveforms.
rng=np.random.default_rng(20261212); worst=0.; curve=0.
for _ in range(200):
    p=rng.uniform(.1,1,4); p/=p.sum(); coarse=[[0,1,2,3]]; fine=[[0,1],[2,3]]
    C,CL,G,g,ell=np.exp(rng.uniform(-1,1,5)); k=(G+g)/C
    a=rng.uniform(.001,.5); stages=[(rng.uniform(.03,.6),1+rng.uniform(-a,a,4)) for j in range(4)]
    def proj(x):
        return np.array([p[:2]@x[:2]/sum(p[:2])]*2+[p[2:]@x[2:]/sum(p[2:])]*2)-p@x
    d=np.zeros(4); gap=0.; E=0.; B=0.
    for h,x in stages:
        R=proj(x); t=-np.expm1(-k*h)/k; eq=G/(G+g)*R
        integ=eq*h+(d-eq)*t
        gap+=G*np.dot(p*proj(np.log(x)),integ)
        E+=G*np.dot(p*R,integ)
        B+=h*G**2/(G+g)*(a*a/(2*(1-a)**2))**2
        d=eq+(d-eq)*np.exp(-k*h)
    w0,y0=simulate(p,coarse,stages,C,CL,G,g,ell,np.log)
    w1,y1=simulate(p,fine,stages,C,CL,G,g,ell,np.log)
    assert abs(w0-w1-gap)<1e-10 and np.max(abs(y0-y1))<1e-10
    assert E>=-1e-12 and gap>=E-np.sqrt(B*max(E,0))-1e-12 and gap>=-B/4-1e-12
    worst=max(worst,abs(w0-w1-gap)); curve=max(curve,abs(gap-E)/np.sqrt(B*E) if E>0 else 0.)
print('PASS 200 switched nonlinear-work comparisons: max residual',worst,'max curvature error/bound',curve)
