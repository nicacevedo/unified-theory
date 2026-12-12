"""RC weighted sum: conserved-total load mismatch, task ambiguity, work bounds.
Floating tests of analytic bounds; no measurement or interval certification.
"""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.special import ndtr, ndtri
import sympy as sp

# Charge-projection covariance and residual precision coefficient.
G,g,l=sp.symbols('G g ell', positive=True)
M=sp.Matrix([[G+g,-g],[-g,g+l]]); v=sp.Matrix([-1,1]);
assert sp.simplify((v.T*M.inv()*v)[0]-(G+l)/(G*g+G*l+g*l))==0
print('PASS exact projected covariance inverse identity')

def circuit(p,e,C,CL,G,g,l,H):
    p=np.asarray(p); e=np.asarray(e); m=len(p); caps=np.r_[C*p,CL]; gs=g*p*(1+e)
    L=np.diag(np.r_[G*p,l]);
    for j in range(m):
        z=np.eye(m+1)[j]-np.eye(m+1)[m]; L+=gs[j]*np.outer(z,z)
    A=-L/caps[:,None]; B=np.vstack([np.diag(G*p),np.zeros(m)])/caps[:,None]
    # Mean response F and integrated mean response I from zero.
    F=np.linalg.solve(A,(expm(H*A)-np.eye(m+1))@B)
    I=np.linalg.solve(A,F-H*B)
    return F,I,L

def work(p,x,I,G,H):return G*(H*np.dot(p,x*x)-np.dot(p*x,(I@x)[:-1]))

def ambiguity(p,k,X=1.):
    # Weighted L1 regression: optimal slope at one of p_i/k_i.
    a=min(p/k,key=lambda a:np.sum(abs(p-a*k)))
    radius=X*np.sum(abs(p-a*k))
    opt=linprog(-p,A_eq=k[None,:],b_eq=[0],bounds=[(-X,X)]*len(p),method='highs')
    assert opt.success and abs(radius+opt.fun)<1e-9
    return radius,a,opt.x

rng=np.random.default_rng(20261212); worst=0.; max_work_ratio=0.; max_bias_ratio=0.
for j in range(250):
    m=int(rng.integers(2,9));p=rng.uniform(.1,1,m);p/=p.sum();x=rng.uniform(-1,1,m)
    C,CL,G,g,l,H=np.exp(rng.uniform(-1,1,6));eta=rng.uniform(.001,.4)
    e=rng.uniform(-1,1,m);e-=p@e;e*=eta/max(abs(e))
    F,I,L=circuit(p,e,C,CL,G,g,l,H);F0,I0,L0=circuit(p,np.zeros(m),C,CL,G,g,l,H)
    assert np.linalg.eigvalsh(L-(1-eta)*L0).min()>-1e-10
    assert np.linalg.eigvalsh((1+eta)*L0-L).min()>-1e-10
    W=work(p,x,I,G,H); W0=work(p,x,I0,G,H);bound=eta/(1-eta)*G*H*np.dot(p,x*x)
    assert abs(W-W0)<=bound+1e-9;max_work_ratio=max(max_work_ratio,abs(W-W0)/bound)
    k=F[-1]; a0=sum(F0[-1]);a=sum(k);r,cal,z=ambiguity(p,k)
    assert abs(k@z)<1e-9 and abs(p@z-r)<1e-9
    bias=sum(abs(k/a-p)); assert r<=bias+1e-10
    # Common-input gain shift bound using hidden-to-common leakage twice.
    # Endpoint bound via full path TV inequality at theta=1.
    rms2=p@(e*e); d=abs((F[-1]-F0[-1])@x);tv=2*ndtr(d*np.sqrt(CL)/2)-1
    path=np.sqrt(H*g*rms2*(1+1/C)/8)
    assert tv<=path+1e-10;worst=max(worst,tv/path)
    max_bias_ratio=max(max_bias_ratio,bias/eta)
print('PASS 250 random circuits and LP duality checks; max work error/bound',max_work_ratio,'max endpoint TV/path bound',worst,'max scalar bias/eta',max_bias_ratio)

p=np.array([.5,.5]); C=4.;CL=2.;G=2.;g=1.;l=.25;H=6.;x=np.array([1.,0.]);scale=1000.
F0,I0,_=circuit(p,np.zeros(2),C,CL,G,g,l,H);gain=sum(F0[-1]);
Fc,Ic,_=circuit(np.array([1.]),np.zeros(1),C,CL,G,g,l,H)
# Central source work retains individual source voltage squares, even for one node.
Wc=G*(H*np.dot(p,x*x)-.5*(Ic@np.array([.5]))[0]);Wf=work(p,x,I0,G,H);saving=Wc-Wf
for eta in [.001,.01,.05,.1,.2]:
    e=np.array([eta,-eta]);F,I,_=circuit(p,e,C,CL,G,g,l,H); k=F[-1];a=sum(k);r,cal,z=ambiguity(p,k)
    b=sum(abs(k/a-p));sd=1/(a*np.sqrt(scale*CL));delta=.1
    failure=ndtr((-delta-b)/sd)+ndtr((b-delta)/sd)
    W=work(p,x,I,G,H);cb=eta/(1-eta)*G*H*np.dot(p,x*x)
    safe=scale*(saving-cb);actual=scale*(Wc-W)
    print(f'eta={eta:.3f} gain={a:.9f} scalar_bias={b:.9f} ambiguity={r:.9f} worst_failure={failure:.8g} actual_work_saving={actual:.6f} certified_overhead_margin={safe:.6f}')
print('nominal gain',gain,'central work',Wc,'fine work',Wf,'saving',saving)
print('PASS all checks')
