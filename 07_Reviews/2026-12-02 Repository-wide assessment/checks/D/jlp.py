import numpy as np
from scipy.optimize import linprog
F=lambda s: np.sqrt(s)*np.arctanh(np.sqrt(s))
s=np.linspace(1e-4,0.9999,100000); print('min (F-.7s-s^2) on (0,1)', (F(s)-.7*s-s**2).min())
# g(s) tangent check
g=lambda s: sum(s**j/(2*j+1) for j in range(6))-s
print('min g', g(s).min(), s[np.argmin(g(s))])
def LD(a,b,c):
    xs=[(1,1),(1,-1),(-1,1),(-1,-1)]
    p={x:(1+a*x[0]+b*x[1]+c*x[0]*x[1])/4 for x in xs}
    L=0
    for x in xs:
        for y in [(-x[0],x[1]),(x[0],-x[1])]:
            if x<y: L+=0.5*(p[x]-p[y])*np.log(p[x]/p[y])
    D=max(abs(a),abs(b),2*abs(c),(abs(a)+abs(b)+2*abs(c))/2)
    return L,D
N=41
pts=[];Ls=[];Ds=[]
for a in np.linspace(0,0.98,N):
  for b in np.linspace(0,0.98,N):
    for c in np.linspace(-0.98,0.98,2*N-1):
      ps=[1+a+b+c,1+a-b-c,1-a+b-c,1-a-b+c]
      if min(ps)<=1e-3: continue
      L,D=LD(a,b,c); pts.append((a*a,b*b,c*c)); Ls.append(L); Ds.append(D)
K=np.array(pts).T; Ls=np.array(Ls); Ds=np.array(Ds)
res=linprog(Ls,A_ub=-K,b_ub=-np.array([.25]*3),A_eq=np.ones((1,len(Ls))),b_eq=[1],bounds=(0,None),method='highs')
print('J work-only approx',res.fun)
for i in np.where(res.x>1e-6)[0]: print(res.x[i],np.sqrt(K[:,i]),Ls[i],Ds[i])
print('witness L',0.5*np.log(5))
# finite alpha=20: objective E L + H(E D); solve by scanning t: minimize E L + t E D then
def H(v,al=20): return v*np.arctanh(v/(2*al))
best=1e9
for Dbar in np.linspace(0,3,301):
    A_eq=np.vstack([np.ones(len(Ls)),Ds]); r=linprog(Ls,A_ub=-K,b_ub=-np.array([.25]*3),A_eq=A_eq,b_eq=[1,Dbar],bounds=(0,None),method='highs')
    if r.status==0: best=min(best,r.fun+H(Dbar))
print('J alpha=20 approx',best)
