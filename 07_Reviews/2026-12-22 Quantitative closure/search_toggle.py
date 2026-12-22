import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
import json,time
from pathlib import Path
Path("outputs").mkdir(exist_ok=True)
# States a,b,c,s; equal visible reference weight; log10 parameters
# wc, ws, C_ac, C_ab, C_cs, C_sb, Fp, Fm, t1, t2, peak K
# row generator; at positive field outgoing a scaled F; incoming divided F

def evaluate(x, details=False):
    wc,ws,cac,cab,ccs,csb,fp,fm,t1,t2,K=10.**np.array(x)
    wb=1-wc-ws;t3=1-t1-t2
    if wb<=0 or t3<=0: return None
    w=np.array([1,wb,wc,ws]);q0=np.zeros((4,4))
    for i,j,c in [(0,2,cac),(0,1,cab),(2,3,ccs),(3,1,csb)]:q0[i,j]=c/w[i];q0[j,i]=c/w[j]
    def g(f):
        q=q0.copy();q[0,1:]*=f;q[1:,0]/=f
        q[np.diag_indices(4)]=-q.sum(1);return q
    q=g(1);qs=[g(fp),g(1/fm),q]; ts=[t1,t2,t3]
    a=np.array([1.,0,0,0]);b=np.array([0.,wb,wc,ws]);init=np.array([a,b]);
    P=np.eye(4);ps=[]
    for Q,t in zip(qs,ts):
        P=P@expm(Q*t);ps.append(P.copy())
    reuse=np.max(np.sum(abs(init@P-init[::-1]),axis=1)/2)
    logical=np.max(np.array([(a@P)[0],(b@P)[1:].sum()]))
    holdP=expm(q);hold_reuse=np.max(np.sum(abs(init@holdP-init),axis=1)/2)
    hold_path=max(-np.expm1(q[0,0]),1-b[1:]@expm(q[1:,1:])@np.ones(3))
    peak=max(-np.diag(Q).min() for Q in qs)
    limits=np.array([reuse,hold_path,hold_reuse]);
    m=2*np.log(fm);mp=2*np.log(fp); p1=init@ps[0];p2=init@ps[1];work=mp*(init[:,0]-p1[:,0])+m*(p2[:,0]-p1[:,0]);
    if details: return dict(x=x.tolist(),weights=w.tolist(),conductances=[cac,cab,ccs,csb],multipliers=[fp,fm],times=ts,peak=peak,reuse=reuse,logical=logical,hold_path=hold_path,hold_reuse=hold_reuse,field=max(m,mp),stable_span=-np.log(min(w)),work=work.tolist(),K=K)
    return limits,peak

def run():
    rng=np.random.default_rng(123)
    target=.0047
    def cons(x):
        r=evaluate(x)
        if r is None:return np.array([-100]*4)
        lim,peak=r
        return np.r_[1-lim/target,x[-1]-np.log10(peak)]
    # broad bounds and several physical scales, unconstrained finite exploration.
    bounds=[(-13,-1.7),(-5,-1.7),(-9,-1.8),(-9,-1.8),(-8,2),(-6,1), (2,13),(2,13),(-6,-.4),(-6,-.4),(3,18)]
    # inherited kinetic construction starting point d=.001 normalized H; use empirical start + heuristic
    d=.0008;T=8;H=T+2*d
    inherited=np.log10([d*d/(4*T*T),d/T,d*d/T**2*H,d**3/T**2*H,d/T*H,d/T*H,4*T**3/d**3,4*T**3/d**4,d/H,d/H,1e18]);
    starts=[np.log10([1e-7,.002,.001,.0002,.02,.02,1e7,5e7,2e-3,2e-3,5e12]),np.log10([2e-7,.003,.002,.001,.03,.02,1e7,5e7,.001,.001,1e12]),inherited]
    # Evaluate feasibility with 5% additional slack for numerical certification. SLSQP objective log10 peak (unused extra K variable bounds rates).
    best=None
    for i in range(12):
        x0=starts[i] if i<len(starts) else (best.copy() if best is not None else starts[0])+rng.normal(0,.25,11)
        x0=np.array([np.clip(v,l,u) for v,(l,u) in zip(x0,bounds)])
        print('initial',i,evaluate(x0,True),flush=True)
        sol=minimize(lambda x:x[-1],x0,method='SLSQP',bounds=bounds,constraints=[{'type':'ineq','fun':cons}], options={'maxiter':450,'ftol':1e-9,'eps':3e-6})
        dct=evaluate(sol.x,True);viol=min(cons(sol.x));print('END',i,sol.success,sol.message,viol,dct,flush=True)
        if dct and viol>=-1e-3 and (best is None or dct['peak']<evaluate(best,True)['peak']):
            best=sol.x.copy();open('outputs/toggle_search.json','w').write(json.dumps(dct,indent=2));print('BEST SAVED',flush=True)
    print('FINAL', evaluate(best,True) if best is not None else 'none',flush=True)
if __name__=='__main__':run()
