"""Finite-budget three-state separation for squared benefit and mutual information.
Run Python 3 with SymPy. Floating values printed for readability only.
"""
from fractions import Fraction as F
import sympy as S
B=F(1,10000); s=20; fmax=B/s; target=F(48,10**8); targetG=F(253,10**9)

def series(y,n):
 t=(y-1)/(y+1)
 lo=2*sum((t**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
 return lo,lo+2*t**(2*n+1)/(F(2*n+1)*(1-t*t))

def ln_bounds(x,n=10):
 x=F(x)
 if x<1:
  l,h=ln_bounds(1/x,n);return -h,-l
 k=x.numerator.bit_length()-x.denominator.bit_length()
 if x<2**k:k-=1
 l,h=series(x/2**k,n);l2,h2=series(F(2),n)
 return l+k*l2,h+k*h2

def cell(fl,fh,zl,zh):
 D=B/fl-s; c=zl/(fh*(1-zl));q=F(1,2)
 if c:
  q=min(q,1/(2*c),fh/(2*(1+fh)*zl))
  t=2*c/(1+zl)
  h=zl/(2*fh)*ln_bounds((1+zl)/(1-zl),4)[0]
  if t>1:h+=(1+zl)/2*(t-1)*ln_bounds(t,4)[0]
  if h:q=min(q,D/h)
 return min(q*zh**2/(1-q),fh*zh/(2*(1+fh)*(1-q)))

# Adaptive exact cover. Each unresolved rectangle subdivided in both coordinates.
# Small-f tail C<=f/(1+f). No numeric optimization used in the converse.
assert fmax/1024<target
stack=[]
for octave in range(10):
 base=fmax/2**(octave+1)
 for j in range(16):
  for i in range(100):stack.append((base*(1+F(j,16)),base*(1+F(j+1,16)),F(i,100),F(i+1,100),0))
count=0;max_depth=0;upper=fmax/1024;upperG=upper*F(694,1000)
assert ln_bounds(2)[1]<F(694,1000)
while stack:
 fl,fh,zl,zh,dep=stack.pop();count+=1;v=cell(fl,fh,zl,zh);max_depth=max(dep,max_depth)
 ratio=F(1,2)+zh**2/12+zh**4/30+zh**6*(F(694,1000)-F(1,2)-F(1,12)-F(1,30))
 G=v*ratio
 if v<=target and G<=targetG:
  upper=max(upper,v);upperG=max(upperG,G);continue
 assert dep<10, (fl,fh,zl,zh,v)
 fm=(fl+fh)/2;zm=(zl+zh)/2
 for a,b in ((fl,fm),(fm,fh)):
  for c,d in ((zl,zm),(zm,zh)):stack.append((a,b,c,d,dep+1))
assert upper<=target and upperG<=targetG
print('cells',count,'max depth',max_depth,'upper',float(upper),'MI upper',float(upperG))

# Rounded-down f from numerical candidate; other parameters rounded rationally.
K=3;f=S.Rational(3026,10**9);rev=S.Rational(24,1000);leak=S.Rational(24,1000);noise=S.Rational(83,10000);d1=S.Rational(186,100);d2=S.Rational(1047,1000)
W=S.Matrix([[0,0,f*leak],[0,0,d1],[d2,rev*d1,0]])
for i in range(K):W[i,i]=-sum(W[i,j] for j in range(K) if i!=j)
km=S.ones(1,K)*noise/K;kp=km.copy();km[0]+=1-noise;kp[1]+=1-noise
u=(km+kp)/2;v=(kp-km)/2
p=f*u*(f*S.eye(K)-W).inv();b=f*v*((1+f)*S.eye(K)-W).inv();U=S.Matrix.vstack((p-b)/2,(p+b)/2)
Q=S.Matrix([[-S.Rational(1,2),S.Rational(1,2)],[S.Rational(1,2),-S.Rational(1,2)]])
J=S.Matrix.vstack(km/2,kp/2)
assert min(U)>0 and sum(U)==1 and Q.T*U+U*W+f*(J-U)==S.zeros(2,K)
C=sum(b[i]**2/p[i] for i in range(K));assert C>S.Rational(48,10**8)
Glo=sum(p[i]*sum((b[i]/p[i])**(2*j)/S.Rational(2*j*(2*j-1)) for j in range(1,7)) for i in range(K))
assert Glo>S.Rational(254,10**9)
P=F(f)*s
for i in range(K):
 for j in range(i+1,K):
  if W[i,j]:
   flow=F(p[i]*W[i,j]-p[j]*W[j,i]);l,h=ln_bounds(W[i,j]/W[j,i]);P+=max(flow*l,flow*h)
  for x,row in enumerate((km,kp)):
   flow=F(f*(U[x,i]*row[j]-U[x,j]*row[i]));l,h=ln_bounds(row[j]/row[i]);P+=max(flow*l,flow*h)
assert P<B
assert max(-W[i,i] for i in range(K))+f<2
print('three states: C',float(C),'power upper',float(P),'rate cap',float(max(-W[i,i] for i in range(K))+f),'ratio',float(F(C)/upper),'MI lower',float(Glo),'MI ratio',float(F(Glo)/upperG))

# Stronger witness: strictly positive symmetric state-dependent kernels.
K=3;f=S.Rational(333,10**8);d1=S.Rational(1858,1000);d2=S.Rational(1053,1000);rev=S.Rational(27,1000);leak=S.Rational(264,10000);eps=S.Rational(1,1000);s=20;B=F(1,10000)
W=S.Matrix([[0,0,f*leak],[0,0,d1],[d2,rev*d1,0]])
for i in range(K):W[i,i]=-sum(W[i,j] for j in range(K) if i!=j)
km=(1-eps)*S.eye(K)+eps*S.ones(K)/K
kp=(1-eps)*S.Matrix([[0,1,0],[1,0,0],[0,0,1]])+eps*S.ones(K)/K
assert km==km.T and kp==kp.T and min(km)>0 and min(kp)>0
assert kp.det()<0  # not a continuous-time Markov propagator on these same labels
Q=S.kronecker_product(S.Matrix([[-S.Rational(1,2),S.Rational(1,2)],[S.Rational(1,2),-S.Rational(1,2)]]),S.eye(K))+S.diag(W+f*(km-S.eye(K)), W+f*(kp-S.eye(K)))
A=S.Matrix(Q.T);A[-1,:]=S.ones(1,2*K);rhs=S.zeros(2*K,1);rhs[-1]=1;u=A.inv()*rhs;assert min(u)>0 and sum(u)==1 and Q.T*u==S.zeros(2*K,1)
U=S.Matrix(2,K,list(u));p=U[0,:]+U[1,:];b=U[1,:]-U[0,:];C=sum(b[i]**2/p[i] for i in range(K));Glo=sum(p[i]*sum((b[i]/p[i])**(2*j)/S.Rational(2*j*(2*j-1)) for j in range(1,7)) for i in range(K))
P=F(f)*s
for i in range(K):
 for j in range(i+1,K):
  if W[i,j]:
   flow=F(p[i]*W[i,j]-p[j]*W[j,i]);l,h=ln_bounds(W[i,j]/W[j,i]);P+=max(flow*l,flow*h)
assert P<B and C>S.Rational(535,10**9) and Glo>S.Rational(283,10**9)
assert max(-W[i,i] for i in range(K))+f<2
print('symmetric pulse witness',float(C),float(Glo),float(P),float(max(-W[i,i] for i in range(K))+f))
