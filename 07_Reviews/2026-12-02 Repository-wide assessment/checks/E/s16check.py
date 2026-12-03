# Independent check of S16 formulas: build full (x,h,r) chain, compare.
import numpy as np, itertools
rng=np.random.default_rng(1)
def stat(Q):
    n=Q.shape[0]; A=np.vstack([Q.T,np.ones(n)]); b=np.zeros(n+1); b[-1]=1
    return np.linalg.lstsq(A,b,rcond=None)[0]
nx,nh,m,nr=2,4,3,2
QX=rng.random((nx,nx)); np.fill_diagonal(QX,0); np.fill_diagonal(QX,-QX.sum(1))
kh=rng.random((nx,nh,nh)); 
for x in range(nx): np.fill_diagonal(kh[x],0)
g=np.array([0,1,2,2])  # symbol Z=g(h), m=3
K=rng.random((m,nr))+0.2; K/=K.sum(1,keepdims=True)
lam=1.7
# upstream generator on (x,h)
idx=lambda x,h: x*nh+h
N=nx*nh; Q=np.zeros((N,N))
for x in range(nx):
  for h in range(nh):
    for y in range(nx):
      if y!=x: Q[idx(x,h),idx(y,h)]+=QX[x,y]
    for h2 in range(nh):
      if h2!=h: Q[idx(x,h),idx(x,h2)]+=kh[x,h,h2]
np.fill_diagonal(Q,0); np.fill_diagonal(Q,-Q.sum(1))
p=stat(Q)
C=np.zeros((N,m))
for x in range(nx):
  for h in range(nh): C[idx(x,h),g[h]]=1
Cx=np.zeros((N,nx))
for x in range(nx):
  for h in range(nh): Cx[idx(x,h),x]=1
U=Cx.T@np.diag(p)@C
def T(a): return C.T@np.diag(p)@(a*np.linalg.inv(a*np.eye(N)-Q))@C
# full chain with reader
M=N*nr; F=np.zeros((M,M)); fi=lambda s,r: s*nr+r
for s in range(N):
  for r in range(nr):
    for s2 in range(N):
      if s2!=s: F[fi(s,r),fi(s2,r)]+=Q[s,s2]   # compensated: upstream rates unchanged
    z=g[s%nh]
    for r2 in range(nr):
      if r2!=r: F[fi(s,r),fi(s,r2)]+=lam*K[z,r2]
np.fill_diagonal(F,0); np.fill_diagonal(F,-F.sum(1))
P=stat(F)
Cxr=np.zeros((M,nx*nr)); 
for s in range(N):
  for r in range(nr): Cxr[fi(s,r),(s//nh)*nr+r]=1
UR=(P@Cxr).reshape(nx,nr)
UR_formula=lam*np.linalg.inv(lam*np.eye(nx)-QX.T)@U@K
print("U_R err",abs(UR-UR_formula).max())
# activity of reader & heat
A=0;Wh=0
for s in range(N):
  z=g[s%nh]
  for r in range(nr):
    for r2 in range(nr):
      if r2!=r:
        rate=P[fi(s,r)]*lam*K[z,r2]; A+=rate
        Wh+=rate*(np.log(K[z,r2])-np.log(K[z,r]))  # heat/theta = -dE/theta, E=-log K
Tl=T(lam)
KL=np.array([[np.sum(K[i]*np.log(K[i]/K[j])) for j in range(m)] for i in range(m)])
print("A_R",A, lam*(1-np.sum(Tl*(K@K.T))))
print("W_R",Wh, lam*np.sum(Tl*KL))
# compensation work equals heat: compute work from upstream transitions
Wc=0
for s in range(N):
  for r in range(nr):
    for s2 in range(N):
      if s2!=s and F[fi(s,r),fi(s2,r)]>0:
        Wc+=P[fi(s,r)]*Q[s,s2]*(-np.log(K[g[s2%nh],r])+np.log(K[g[s%nh],r]))
print("W_comp",Wc)
# transfer rule
CR=np.zeros((M,nr))
for s in range(N):
  for r in range(nr): CR[fi(s,r),r]=1
def TR(mu): return CR.T@np.diag(P)@(mu*np.linalg.inv(mu*np.eye(M)-F))@CR
pR=K.T@P@ (np.kron(np.eye(N),np.ones((nr,1))) if False else 0) if False else K.T@(p@C)
for mu in [0.5,1.7,3.0]:
  if abs(mu-lam)>1e-12: D=(lam*T(mu)-mu*T(lam))/(lam-mu)
  else:
    h=1e-5; Tp=(T(lam+h)-T(lam-h))/(2*h); D=T(lam)-lam*Tp
  form=mu/(mu+lam)*np.diag(pR)+lam/(mu+lam)*K.T@D@K
  print("T_R mu",mu,abs(TR(mu)-form).max())
