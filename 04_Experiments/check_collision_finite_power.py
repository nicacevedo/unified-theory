"""Charged-collision finite-budget separation; exact bounds for two scores.
Run Python 3 with SymPy. Floating values printed for readability only.
"""
from fractions import Fraction as F
import sympy as S
B=F(1,10000); s=20; fmax=B/s; target=F(51,10**8); targetG=F(275,10**9)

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
  if t>1:h+=(1+zl)/2*max(F(0),t*ln_bounds(t,4)[0]-t+1)
  if h:q=min(q,D/h)
 return min(q*zh**2/(1-q),fh*zh/(2*(1+fh)*(1-q)))

# Adaptive exact cover using the collision-specific KL + source-loss bound.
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
 assert dep<8, (fl,fh,zl,zh,v)
 fm=(fl+fh)/2;zm=(zl+zh)/2
 for a,b in ((fl,fm),(fm,fh)):
  for c,d in ((zl,zm),(zm,zh)):stack.append((a,b,c,d,dep+1))
assert upper<=target and upperG<=targetG
print('cells',count,'max depth',max_depth,'upper',float(upper),'MI upper',float(upperG))

# Test perfect access and a simultaneous noisy-mark/extra-overhead witness.
for f,eta,overhead in ((S.Rational(333,10**8),S.Integer(1),F(0)),(S.Rational(325,10**8),S.Rational(99,100),F(7,10))):
 # Thermal tree and identical-spectrum fresh units, full swap, no outgoing credit.
 K=3;d1=S.Rational(1858,1000);d2=S.Rational(1053,1000);rev=S.Rational(27,1000);leak=S.Rational(264,10000);noise=S.Rational(1,100000)
 W=S.Matrix([[0,0,f*leak],[0,0,d1],[d2,rev*d1,0]])
 for i in range(K):W[i,i]=-sum(W[i,j] for j in range(K) if i!=j)
 mu=S.Matrix([[1,rev*f*leak/d2,f*leak/d2]]);mu/=sum(mu)
 assert mu*W==S.zeros(1,K)
 assert all(mu[i]*W[i,j]==mu[j]*W[j,i] for i in range(K) for j in range(K))
 km=S.ones(1,K)*noise/K;kp=km.copy();km[0]+=1-noise;kp[1]+=1-noise
 u=(km+kp)/2;v=eta*(kp-km)/2
 p=f*u*(f*S.eye(K)-W).inv();b=f*v*((1+f)*S.eye(K)-W).inv();U=S.Matrix.vstack((p-b)/2,(p+b)/2)
 Q=S.Matrix([[-S.Rational(1,2),S.Rational(1,2)],[S.Rational(1,2),-S.Rational(1,2)]])
 J=S.Matrix.vstack((u-v)/2,(u+v)/2)
 assert min(U)>0 and sum(U)==1 and Q.T*U+U*W+f*(J-U)==S.zeros(2,K)
 C=sum(b[i]**2/p[i] for i in range(K));Glo=sum(p[i]*sum((b[i]/p[i])**(2*j)/S.Rational(2*j*(2*j-1)) for j in range(1,7)) for i in range(K))
 P=F(f)*(s+overhead)
 for k in (km,kp):
  for i in range(K):
   P+=F(f*k[i]/2)*ln_bounds(k[i]/mu[i])[1]
 assert P<B and F(C)>upper and F(Glo)>upperG
 assert max(-W[i,i] for i in range(K))+f<2
 print('collision no credit',float(eta),float(overhead),float(C),float(Glo),float(P),float((B-P)/F(f)))
