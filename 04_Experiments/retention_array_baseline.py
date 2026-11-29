"""Passive baseline: N identical independent direct bits, lumped to the (N+1)-state count chain.
Maximizes J_h/(4 G b) over rate and coupling at b >= b_min. Floating-point evidence only."""
import sys, math, warnings, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
warnings.filterwarnings("ignore")
import retention_falsification as rf
from scipy.optimize import minimize
def arr(N,g,eta):
    K=np.zeros((2,N+1,N+1))
    for x,xs in ((0,1),(1,-1)):
        for k in range(N+1):
            if k<N: K[x,k,k+1]=(N-k)*g*(1+eta*xs)/2
            if k>0: K[x,k,k-1]=k*g*(1-eta*xs)/2
    return K
pts=[(4.0,3.0),(2.0,3.0),(4.0,1.0),(1.0,3.0),(0.5,3.0)]
for h,bm in pts:
    Gh=rf.G(h); out=[]
    for N in [1,2,4,8,16,32,64]:
        def obj(v):
            g=math.exp(max(-15,min(15,v[0]))); eta=0.999*math.tanh(math.exp(max(-15,min(5,v[1]))))
            try: s=rf.stats(arr(N,g,eta),h)
            except Exception: return 10.0
            b=s["b"]
            if not (b>1e-12 and np.isfinite(s["J4"])): return 10.0
            return -s["J4"]/(Gh*b)+1e3*max(0,math.log(bm/b))**2
        best=min((minimize(obj,[a,c],method="Nelder-Mead") for a in [-2,-1,0] for c in [-2,-1,0]),key=lambda r:r.fun)
        out.append(f"{N}:{-best.fun:.3f}")
    print(f"h={h} b>={bm} array:", " ".join(out), flush=True)
