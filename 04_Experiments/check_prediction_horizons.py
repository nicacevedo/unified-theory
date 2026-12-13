"""All finite horizons: rational cell cover and three reset witnesses.
Units r=theta=1. Python 3 + SymPy. Decimal display only.
"""
from fractions import Fraction as F
import sympy as S

B=F(1,10000); s=20; fmax=B/s

def series(y,n):
    t=(y-1)/(y+1)
    a=2*sum((t**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
    return a,a+2*t**(2*n+1)/(F(2*n+1)*(1-t*t))

def logbounds(x,n=10):
    x=F(x)
    if x<1:
        a,b=logbounds(1/x,n); return -b,-a
    k=x.numerator.bit_length()-x.denominator.bit_length()
    if x<2**k:k-=1
    a,b=series(x/2**k,n); c,d=series(F(2),n)
    return a+k*c,b+k*d

def cover(kind):
    goalC,goalG=(F(48,10**8),F(253,10**9)) if kind=='R' else (F(51,10**8),F(275,10**9))
    stack=[]
    for octave in range(10):
        a=fmax/2**(octave+1)
        for j in range(16):
            for i in range(100):
                stack.append((a*(1+F(j,16)),a*(1+F(j+1,16)),F(i,100),F(i+1,100),0))
    assert logbounds(2)[1]<F(694,1000)
    UC=fmax/1024; UG=UC*F(694,1000); count=0
    while stack:
        fl,fh,zl,zh,depth=stack.pop(); count+=1
        c=zl/(fh*(1-zl)); p=F(1,2)
        if c:
            p=min(p,1/(2*c),fh/(2*(1+fh)*zl))
            t=2*c/(1+zl)
            h=zl/(2*fh)*logbounds((1+zl)/(1-zl),4)[0]
            if t>1:
                l=logbounds(t,4)[0]
                h+=(1+zl)/2*((t-1)*l if kind=='R' else max(F(0),t*l-t+1))
            if h:p=min(p,(B/fl-s)/h)
        v=min(p*zh**2/(1-p),fh*zh/(2*(1+fh)*(1-p)))
        R=F(1,2)+zh**2/12+zh**4/30+zh**6*(F(694,1000)-F(1,2)-F(1,12)-F(1,30))
        g=v*R
        if v<=goalC and g<=goalG:
            UC=max(UC,v); UG=max(UG,g); continue
        assert depth<10
        fm=(fl+fh)/2; zm=(zl+zh)/2
        for a,b in ((fl,fm),(fm,fh)):
            for c,d in ((zl,zm),(zm,zh)):stack.append((a,b,c,d,depth+1))
    print(kind,'cells',count,'upper C,G',float(UC),float(UG))
    return UC,UG

R=S.Rational
bounds={k:cover(k) for k in ('R','C')}
for kind,f,rev,leak,noise,d1,d2,eta,extra in (
    ('R',R(3026,10**9),R(24,1000),R(24,1000),R(83,10000),R(186,100),R(1047,1000),1,0),
    ('C',R(333,10**8),R(27,1000),R(264,10000),R(1,100000),R(1858,1000),R(1053,1000),1,0),
    ('C',R(325,10**8),R(27,1000),R(264,10000),R(1,100000),R(1858,1000),R(1053,1000),R(99,100),R(7,10)),
):
    W=S.Matrix([[0,0,f*leak],[0,0,d1],[d2,rev*d1,0]])
    for i in range(3):W[i,i]=-sum(W[i,j] for j in range(3) if i!=j)
    km=S.ones(1,3)*noise/3; kp=km.copy(); km[0]+=1-noise; kp[1]+=1-noise
    u=(km+kp)/2; v=eta*(kp-km)/2
    p=f*u*(f*S.eye(3)-W).inv(); b=f*v*((1+f)*S.eye(3)-W).inv()
    U=S.Matrix.vstack((p-b)/2,(p+b)/2); J=S.Matrix.vstack((u-v)/2,(u+v)/2)
    Q=S.Matrix([[-R(1,2),R(1,2)],[R(1,2),-R(1,2)]])
    assert min(U)>0 and sum(U)==1 and Q.T*U+U*W+f*(J-U)==S.zeros(2,3)
    assert max(-W[i,i] for i in range(3))+f<2
    P=F(f)*(s+F(extra))
    if kind=='R':
        assert eta==1
        for i in range(3):
            for j in range(i+1,3):
                if W[i,j]:
                    flow=F(p[i]*W[i,j]-p[j]*W[j,i]); l,h=logbounds(W[i,j]/W[j,i]); P+=max(flow*l,flow*h)
                for x,k in enumerate((km,kp)):
                    flow=F(f*(U[x,i]*k[j]-U[x,j]*k[i])); l,h=logbounds(k[j]/k[i]); P+=max(flow*l,flow*h)
    else:
        mu=S.Matrix([[1,rev*f*leak/d2,f*leak/d2]]); mu/=sum(mu)
        assert all(mu[i]*W[i,j]==mu[j]*W[j,i] for i in range(3) for j in range(3))
        for k in (km,kp):
            for i in range(3):P+=F(f*k[i]/2)*logbounds(k[i]/mu[i])[1]
    assert P<B
    A1=F(sum(b[i]**2/p[i] for i in range(3))/2)
    A2=F(sum(b[i]**4/p[i]**3 for i in range(3))/12)
    UC,UG=bounds[kind]; e0=A1-UC/2; e1=A1+A2-UG
    assert e0>0 and e1>0
    print(kind,'eta',float(eta),'power upper',float(P),'horizon gap/q^2 >=',float(min(e0,e1)),'endpoint gaps',float(e0),float(e1))
