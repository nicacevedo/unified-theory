"""Task-specific Gaussian precision and RC compensation; rational prior certificate, floating checks."""
import numpy as np
from scipy.linalg import expm, cholesky, solve_triangular
from scipy.optimize import linprog, minimize
from scipy.special import ndtri, ndtr
from math import ceil, factorial
from fractions import Fraction as F


def circuit(p,e,times,C=4.,CL=2.,G=2.,g=1.,ell=.25):
    p=np.asarray(p);e=np.asarray(e);m=len(p);c=np.r_[C*p,CL];L=np.diag(np.r_[G*p,ell])
    for j in range(m):
        v=np.eye(m+1)[j]-np.eye(m+1)[m];L+=g*p[j]*(1+e[j])*np.outer(v,v)
    A=-L/c[:,None]; B=np.vstack([np.diag(G*p),np.zeros(m)])/c[:,None]
    def F(t):return np.linalg.solve(A,(expm(t*A)-np.eye(m+1))@B)
    M=np.array([F(t)[-1] for t in times]); S=np.array([[expm(abs(t-u)*A)[-1,-1]/CL for u in times] for t in times])
    I=np.linalg.solve(A,F(times[-1])-times[-1]*B)
    return M,S,I

def work(p,x,I,H=6.,G=2.):
    return G*(H*np.dot(p,x*x)-np.dot(p*x,(I@x)[:-1]))

def whiten(M,S):return solve_triangular(cholesky(S,lower=True),M,lower=True)

def d_two(M,S,delta):
    # x=(z,2delta-z), with both inputs in [-1,1]. Equality sufficient by homogeneity.
    A=whiten(M,S); b=A@np.array([0.,2*delta]);v=A[:,0]-A[:,1]
    t=np.clip(-np.dot(v,b)/np.dot(v,v),max(-1,2*delta-1),min(1,2*delta+1)) if v@v>1e-24 else delta
    z=np.array([t,2*delta-t]);return np.linalg.norm(A@z),z

def dual_check(A,p,z,delta,d):
    # Supporting unit normal u=Az/d. Look for scalar c>=0 giving decoder c*u in whitened coordinates.
    u=A@z/d; v=A.T@u; n=len(p)
    C=np.column_stack([v,np.eye(n)]); D=np.column_stack([-v,np.eye(n)])
    # |p-cv| <= slack, objective d*c + sum slack
    opt=linprog(np.r_[d,np.ones(n)], A_ub=-np.vstack([C,D]), b_ub=np.r_[-p,p],bounds=[(0,None)]*(n+1),method='highs')
    assert opt.success and abs(opt.fun-delta)<2e-5,(opt.fun,delta)
    return opt.x[0]*u

# Rational prior certificate independent of the unknown conserved-total mismatch.
# For e in each interval, compare the augmented affine drift elementwise to a
# Metzler lower matrix. Shift by I, use positive Taylor terms, and upper bound exp(6).
exp_upper=sum(F(6**k,factorial(k)) for k in range(49))+F(6**49,factorial(49))/(1-F(6,50))
prior=F(1)
for j in range(-200,200):
    a,b=F(j,1000),F(j+1,1000)
    L=[[1-(3+b)/4,F(0),(1+a)/4,F(1,2)],
       [F(0),1-(3-a)/4,(1-b)/4,F(0)],
       [(1+a)/4,(1-b)/4,F(3,8),F(0)],
       [F(0),F(0),F(0),F(1)]]
    assert min(min(row) for row in L)>=0
    v=[F(0),F(0),F(0),F(1)];u=F(0)
    for k in range(1,37):
        v=[sum(x*y for x,y in zip(row,v))*F(6,k) for row in L];u+=v[2]
    prior=min(prior,u/exp_upper)
assert prior>F(2466,10000)
lam0=F(32846,100000)
assert F(3,4)>lam0 and (F(3,4)-lam0)*(F(5,8)-lam0)>F(1,8)
k_lower=.2466
print('PASS exact rational prior certificate for both transfer coefficients on |eta|<=.2; lower bound',float(prior))

rng=np.random.default_rng(20261212); maxgap=0.
for j in range(120):
    n=int(rng.integers(2,8));m=int(rng.integers(1,n+3));A=rng.normal(size=(m,n));p=rng.uniform(.1,1,n);p/=p.sum()
    r=linprog(-p,A_eq=A,b_eq=np.zeros(m),bounds=[(-1,1)]*n,method='highs');assert r.success
    delta=(-r.fun+1)/2
    fit=minimize(lambda z:.5*np.linalg.norm(A@z)**2,np.full(n,delta),jac=lambda z:A.T@(A@z),bounds=[(-1,1)]*n,constraints=[{'type':'eq','fun':lambda z:p@z-delta,'jac':lambda z:p}],method='SLSQP',options={'ftol':1e-14,'maxiter':500})
    assert fit.success,fit.message;d=np.linalg.norm(A@fit.x);assert d>0
    a=dual_check(A,p,fit.x,delta,d);gap=abs(np.sum(abs(p-A.T@a))+d*np.linalg.norm(a)-delta);maxgap=max(maxgap,gap)
print('PASS 120 Gaussian distinguishability primal/dual checks; max residual',maxgap)

# Temporal rank test: repeated link ratios form indistinguishable classes.
for j in range(80):
    p=rng.uniform(.2,1,4);p/=p.sum();e=np.array([-.2,-.2,.3,.3]);M,_,_=circuit(p,e,[1.,3.,6.]);N=M/p[None,:]
    assert np.max(abs(N[:,0]-N[:,1]))<1e-12 and np.max(abs(N[:,2]-N[:,3]))<1e-12
    assert np.linalg.matrix_rank(N,tol=1e-10)==2
print('PASS 80 repeated-ratio temporal rank checks')

p=np.array([.5,.5]);delta=.1;eps=.01;qlo=ndtri(1-eps);qhi=ndtri(1-eps/2)
workload=np.eye(2) # equiprobable axis inputs, worst error over full cube
Mc,Sc,Ic=circuit([1.],[0.],[6.]);gc=Mc[0,0];central_scale=qhi**2/(2*gc**2*delta**2)
wc=2*(6*.5-.5*(Ic@np.array([.5]))[0]);print('central one sample: sufficient scale',central_scale,'mean work',central_scale*wc)
# Same two-readout budget for the central reference.
best_c=max((np.linalg.norm(whiten(*circuit([1.],[0.],[t,6.])[:2])[:,0])*delta,t) for t in np.linspace(.1,5.9,117))
cs2=qhi*qhi/best_c[0]**2
print('central two samples: first time',best_c[1],'sufficient scale',cs2,'mean work',cs2*wc)
for eta in [0.,.01,.05,.1,.2,.4,.8]:
    M,S,I=circuit(p,[eta,-eta],[6.]); k=M[0];gamma=min(k/p);b=gamma*p/k
    W=np.mean([work(p,x,I) for x in workload]);Wcomp=np.mean([work(p,b*x,I) for x in workload]);sa=qhi*qhi/(2*gamma*gamma*delta**2)
    # Common gain cancels from the source-work cost under uniform precision scaling.
    assert abs(sa*Wcomp-4*sa*np.mean([work(p,b*x/2,I) for x in workload]))<1e-8
    d,z=d_two(M,S,delta);slo=qlo*qlo/d**2 if d>1e-12 else np.inf;shi=qhi*qhi/d**2 if d>1e-12 else np.inf
    # 2 samples: grid search for first sample, H fixed. Correlations retained.
    best=None
    for t in np.linspace(.1,5.9,117):
        Mt,St,_=circuit(p,[eta,-eta],[t,6.]);dt,zt=d_two(Mt,St,delta)
        if best is None or dt>best[0]:best=(dt,t,Mt,St,zt)
    dt,t,Mt,St,zt=best; st=qhi*qhi/dt**2
    ad=dual_check(whiten(Mt,St),p,zt,delta,dt)
    if eta>0:
        unbiased=np.linalg.solve(Mt.T,p);uv=unbiased@St@unbiased
    else:uv=np.nan
    print(f'eta={eta:.2f} one_scale=[{slo:.6g},{shi:.6g}] two_t={t:.2f} two_scale={st:.6g} two_work={st*W:.6g} unbiased_two_variance={uv:.6g} attenuation={b} atten_scale={sa:.6g} atten_work={sa*Wcomp:.6g}')
    if eta==.2:
        # Calibrate at the design scale chosen for uniform conditional reliability.
        rho=.01; alpha=.001; eop=.008; gmin=2*k_lower*(1-rho); margin=delta-rho/(1-rho)
        sc=ceil(ndtri(1-eop/2)**2/(2*gmin*gmin*margin*margin))
        reps=ceil((ndtri(1-alpha/(2*len(p)))/(rho*k_lower))**2/(2*sc))
        # Conservative gains/energy bound: for each axis, source work is quadratic in gain.
        bmax=np.minimum(1,b*(1+rho)/(1-rho));op= sc*np.mean([work(p,bmax*x,I) for x in workload]);cal=sc*reps*sum(work(p,x,I) for x in workload)
        # On bad calibration, clip/fallback gains to [0,1]; axis-input work <= sc*W.
        unconditional=op+alpha*sc*W
        # Gain selection and all calibration counts use only the certified prior, not k.
        print('  finite calibration: rho',rho,'alpha',alpha,'scale',sc,'reps per basis',reps,'upper mean operation work',unconditional,'calibration work',cal,'break_even_ops',ceil(cal/(central_scale*wc-unconditional)) if unconditional<central_scale*wc else 'none')
        # Uniform hybrid reset estimate for finite sequences (success only).
        nr=2*reps+30000; lam=.8*.32846; tr=85.; a=np.exp(-2*lam*tr)
        reset=.5*np.sqrt(a*sc*6-3*np.log1p(-a))
        print('  reset hybrid bound',nr*reset,'for',nr,'resets of duration',tr)
        assert nr*reset<.001
        def residual_work(s,m,lam):
            return np.exp(-lam*tr)*np.sqrt(s)*(2/np.sqrt(4))*min(6,1/lam)*(np.sqrt(6*s)+np.sqrt(m+1))
        er=residual_work(sc,2,lam);erc=residual_work(central_scale,1,.32846)
        op_actual=op+(alpha+2*reps*reset)*sc*W+er
        cal_actual=cal+2*reps*er
        central_lower=central_scale*wc-erc
        cs=986.; ac=np.exp(-2*.32846*tr); rc=.5*np.sqrt(ac*cs*6-2*np.log1p(-ac))
        cf=2*ndtr(-delta*gc*np.sqrt(2*cs))+30000*rc
        assert cf<.01
        print('  central feasible rounded scale',cs,'failure bound with resets',cf,'nominal mean work',cs*wc)
        print('  reset-aware cost bounds: per-op residual',er,'central residual',erc,'fine operation upper',op_actual,'calibration upper',cal_actual,'break_even_ops',ceil(cal_actual/(central_lower-op_actual)))
# A fixed pair of sample times has a finite but discontinuous exact-unbiased variance at symmetry.
for eta in [1e-2,1e-3,1e-4,1e-5]:
    Mt,St,_=circuit(p,[eta,-eta],[2.4,6.]);a=np.linalg.solve(Mt.T,p)
    print('near symmetry eta',eta,'unbiased two-sample variance',a@St@a,'decoder',a)
print('PASS all checks (floating computations, not physical measurements)')
