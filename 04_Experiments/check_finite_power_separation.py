"""Exact rational finite-budget separation (r=theta=1, Es=20, B=1/10000).
No optimizer or floating-point arithmetic in assertions. Python + SymPy.
"""
from fractions import Fraction as F
import sympy as S
B=F(1,10000); s=20; fmax=B/s
# ln c >= (k+y-1)*693/1000, c=2**k*y, 1<=y<2; concavity + ln 2 > .693.
ln2lo=F(693,1000)
assert 2*sum((F(1,3)**(2*j+1)/ (2*j+1) for j in range(3)),F(0))>ln2lo

def Hlo(c):
 if c<=1:return F(0)
 k=c.numerator.bit_length()-c.denominator.bit_length()
 if c<2**k:k-=1
 y=c/2**k
 assert 1<=y<2
 return max(F(0),c*(k+y-1)*ln2lo-c+1)

# exact rectangular mesh, each octave split into 32 equal pieces, z into 200.
# Bound each cell by monotonic necessary inequalities; tiny-f tail by C<=f.
maxC=fmax/2**10; cells=0
for octave in range(10):
 base=fmax/2**(octave+1)
 for j in range(32):
  fl=base*(1+F(j,32));fh=base*(1+F(j+1,32));D=B/fl-s
  for i in range(200):
   zl=F(i,200);zh=F(i+1,200);c=zl/(fh*(1-zl));q=F(1,2)
   if c:
    q=min(q,1/(2*c),fh/(2*(1+fh)*zl))
    h=Hlo(c)
    if h:q=min(q,D/h)
    h=Hlo(2*c/(1+zl))
    if h:q=min(q,2*D/((1+zl)*h))
   val=min(q*zh*zh/(1-q),fh*zh/(2*(1+fh)*(1-q)))
   maxC=max(maxC,val);cells+=1
assert maxC<F(5,10**7)  # C<5e-7 for every two-state device
print('upper cells',cells,'C upper',float(maxC))
# Rigorous log interval by atanh series with geometric tail, binary range reduction.
def series(y):
 t=(y-1)/(y+1);n=10
 a=2*sum((t**(2*j+1)/(2*j+1) for j in range(n)),F(0))
 e=2*t**(2*n+1)/((2*n+1)*(1-t*t))
 return a,a+e
l2,h2=series(F(2))
def ln_bounds(x):
 x=F(x)
 if x<1:
  l,h=ln_bounds(1/x);return -h,-l
 k=x.numerator.bit_length()-x.denominator.bit_length()
 if x<2**k:k-=1
 l,h=series(x/2**k);return l+k*l2,h+k*h2
# Explicit K=4 and K=8 reset models, rational stationary probabilities.
for K,cap,f,rev,noise,leak,threshold in (
 (4,None,S.Rational(295,10**8),S.Rational(1,20),S.Rational(1,100),S.Rational(1,20),51),
 (8,None,S.Rational(282,10**8),S.Rational(1,5),S.Rational(1,100),S.Rational(1,5),54),
 (8,4,S.Rational(282,10**8),S.Rational(1,5),S.Rational(1,100),S.Rational(1,5),53),
):
 m=K-1;W=S.zeros(K)
 ds=[S.Rational(K-j) for j in range(1,K)]
 if cap:ds=[min(d,(cap-f)/(1+rev)) for d in ds]
 for j in range(1,m):W[j,j+1]=ds[j-1];W[j+1,j]=rev*ds[j-1]
 W[m,0]=ds[-1];W[0,m]=f*leak
 for i in range(K):W[i,i]=-sum(W[i,j] for j in range(K) if i!=j)
 if cap:assert max(-W[i,i] for i in range(K))+f<=cap
 km=S.ones(1,K)*noise/K;kp=km.copy();km[0]+=1-noise;kp[1]+=1-noise
 u=(km+kp)/2;v=(kp-km)/2
 p=f*u*(f*S.eye(K)-W).inv();b=f*v*((1+f)*S.eye(K)-W).inv();U=S.Matrix.vstack((p-b)/2,(p+b)/2)
 assert min(U)>0 and sum(U)==1
 Q=S.Matrix([[-S.Rational(1,2),S.Rational(1,2)],[S.Rational(1,2),-S.Rational(1,2)]])
 J=S.Matrix.vstack(km/2,kp/2);assert Q.T*U+U*W+f*(J-U)==S.zeros(2,K)
 C=sum(b[i]**2/p[i] for i in range(K));assert C>S.Rational(threshold,10**8)
 P=F(f)*s
 for i in range(K):
  for j in range(i+1,K):
   if W[i,j]:
    flow=F(p[i]*W[i,j]-p[j]*W[j,i]);l,h=ln_bounds(W[i,j]/W[j,i]);P+=max(flow*l,flow*h)
   for x,row in enumerate((km,kp)):
    flow=F(f*(U[x,i]*row[j]-U[x,j]*row[i]));l,h=ln_bounds(row[j]/row[i]);P+=max(flow*l,flow*h)
 assert P<B
 print('K',K,'cap',cap,'C',float(C),'power upper',float(P),'strict separation ratio',float(F(C)/maxC))
