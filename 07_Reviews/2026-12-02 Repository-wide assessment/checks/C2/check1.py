import numpy as np, mpmath as mp
from scipy.special import roots_jacobi, gammaln
from scipy.optimize import brentq
from fractions import Fraction as Fr
atanh=np.arctanh
# ---- T4: RC Bayes current-target capacity vs bound, general gamma
def rc_bayes(gam, r, s, n=400):
    k = r/(2*gam)              # lambda/gamma, lambda=r/2
    # joint p_x(y) ∝ (1+xy)^k (1-xy)^(k-1); use Jacobi weight (1-y)^(k-1)(1+y)^(k-1) and multiply by (1+xy)
    y,w = roots_jacobi(n, k-1, k-1)
    w = w/np.sum(w)              # density of Y: (1-y^2)^(k-1) normalized
    # P(X=+1|y)=(1+y)/2
    sig = 1/np.sqrt(s)
    v = np.linspace(-1-10*sig, 1+10*sig, 20001); dv=v[1]-v[0]
    phi = np.exp(-(v[:,None]-y[None,:])**2/(2*sig**2))/np.sqrt(2*np.pi)/sig
    D = phi@w; N = phi@(w*y)
    return np.sum(N**2/np.maximum(D,1e-300))*dv, np.sum(D)*dv
F=lambda c: np.sqrt(c)*atanh(np.sqrt(c))
Finv=lambda x: brentq(lambda c: F(c)-x, 0, 1-1e-15)
r=1.0; b=0.14
eta_inf = brentq(lambda e: e*atanh(e)-b, 1e-9, 1-1e-12)
print("eta_inf^2", eta_inf**2)
for gam in [0.1,0.5,1,2,5,20,100]:
    q=gam/(gam+r); s=b/q
    c,mass = rc_bayes(gam,r,s)
    bound = Finv(2*b*q/(1+q))
    aff = q*q/(q+1/s)
    eta=brentq(lambda e: e*atanh(e)-b/q, 1e-12, 1-1e-15); mem=(eta*q)**2
    print(f"gam={gam}: q={q:.4f} RCaff={aff:.5f} RCbayes={c:.5f} T4bound={bound:.5f} mem={mem:.5f} mass={mass:.6f}")
# Gaussian limit
m = lambda u: np.tanh(b*u)
xs,ws = np.polynomial.hermite_e.hermegauss(200); ws=ws/ws.sum()
print("gauss limit E m^2", np.sum(ws*np.tanh(b*(1+xs/np.sqrt(b)))**2))
# certificate example
qR=0.5;qM=0.7
print("cert RC bound", Finv(2*b*qR/(1+qR)))
eM=brentq(lambda e: qM*e*atanh(e)-b,1e-9,1-1e-12); print("cert mem", eM, (qM*eM)**2)
# check RC bayes at qR=0.5 directly
print("RC bayes gamma=1 b=.14", rc_bayes(1,1,b/0.5)[0])
# ---- q_crit tie, crossover
qc=lambda e:(atanh(e)-e)/(e**2*atanh(e))
et=brentq(lambda e: qc(e)-0.5,0.01,0.9999); print("tie eta",et,"W/theta",0.5*et*atanh(et))
ec=brentq(lambda e: atanh(e)/e-1-b,1e-4,0.999); qq=b/(ec*atanh(ec)); print("crossover",ec,qq,qq/(1-qq))
# ---- long-delay example
u=10; h=10; gam=r/20; q=gam/(gam+r); s=63
fh = gam*((np.exp(-r*h)-np.exp(-gam*h))/(gam-r)+np.exp(-gam*h)/(gam+r))
print("f_h",fh,"Caff",fh**2/(q+1/s),"B^2",(np.exp(-u/2)+4/(np.e*u))**2,"work q*s",q*s)
# ---- switching rate numbers
for hh in [0,1]:
    fh=np.exp(-hh)*(hh+0.5); c=0.5*fh
    print("h",hh,"J>=",c/(2*(hh+1)))
    Hs=brentq(lambda H:(1+H)*np.exp(-(H-hh))-c, hh+1e-9, 50); print("  H*",Hs,"J>=",c/(2*(1+Hs)))
# ---- v constant
print("v",mp.quad(lambda z: 0.5*mp.e**(-z)*(1-z)**2/(1+z),[0,mp.inf]))
# ---- chemical
a0=Fr(1);be=Fr(1);g=Fr(1,2);S=Fr(1);rr=Fr(1);lam=a0+be
q=g*S*(1-a0/lam)/(lam+2*rr-g*g*S/lam); mm=(a0-g*q)/lam
print("chem m q cap",mm,q,q*q/(S*mm*(1-mm)))
import sympy as sp
for N in [1,2,10**9]:
    z,t=sp.symbols('z t')
    NN=sp.Rational(N)
    m_=sp.Rational(mm.numerator,mm.denominator); q_=sp.Rational(q.numerator,q.denominator)
    e1=2*1*m_-2*2*z+2*sp.Rational(1,2)*(q_-t)+(1+(1-1)*m_-sp.Rational(1,2)*q_)/NN
    e2=2*1*q_-2*(2+1)*t+2*sp.Rational(1,2)*1*(m_-z)+((1-1)*q_+sp.Rational(1,2)*(1-m_))/NN
    sol=sp.solve([e1,e2],[z,t]); var=sol[z]-m_**2
    print("N",N,sol,var,sp.nsimplify(q_**2/var) if N<100 else float(q_**2/var))
