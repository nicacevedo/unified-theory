"""Exact interface certificates. Python 3.9+, SymPy, NumPy. No float assertions."""
from fractions import Fraction as F
from math import comb, lcm
from itertools import product
import sympy as s
import numpy as np


def log_bounds_inv(x, n=20):
    """Lower and upper bounds on -log(x), for rational 0<x<=1."""
    assert 0<x<=1
    m=0
    while x<F(1,2): x*=2; m+=1
    def bounds(z):
        y=(1-z)/(1+z)
        lo=2*sum((y**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
        return lo,lo+2*y**(2*n+1)/(F(2*n+1)*(1-y*y))
    a,b=bounds(F(1,2)); c,d=bounds(x)
    return m*a+c,m*b+d


def kinetic_witness():
    u,v,e=F(38),F(71,10),F(1,1000)
    t=(F(1,2)+v)/(F(1,2)+u); h=(F(1,2)+e*v)/(F(1,2)+e*u); N=1+2*t+t*h
    p=[1/N,t/N,t/N,t*h/N]
    a=(1-t*h)/N; c=(1-2*t+t*h)/N
    A=(2*v+2*t*(u+e*v)+2*t*h*e*u)/N; w=a*log_bounds_inv(v/u)[1]
    assert (1-t)/(1+3*t)>F(1,2) and c>F(1,2) and w<F(865,1000)
    assert (2*v+2*t*(u+e*v)+2*t*e*u)/N<20
    # Full (input,memory) generator and source energy increments in units g.
    st=list(product(range(4),repeat=2)); Q=[[F(0) for _ in st] for _ in st]; mass=[p[x^z]/4 for x,z in st]
    E=lambda x,z:F((x^z).bit_count()-1) if hasattr(int,'bit_count') else F(bin(x^z).count('1')-1)
    gross_plus=gross_minus=act=F(0)
    for i,(x,z) in enumerate(st):
        for k in (1,2):
            Q[i][st.index((x^k,z))]=F(1,2); d=E(x^k,z)-E(x,z)
            gross_plus+=mass[i]*max(d,0)/2; gross_minus+=mass[i]*max(-d,0)/2
            rate=(u if (x^z)&k else v)*(e if (x^z)&(3^k) else 1)
            Q[i][st.index((x,z^k))]=rate; act+=mass[i]*rate
        Q[i][i]=-sum(Q[i])
    assert sum(mass)==1 and all(sum(mass[i]*Q[i][j] for i in range(16))==0 for j in range(16))
    assert act==A and gross_plus-gross_minus==a
    for i,(x,z) in enumerate(st):
        for k in (1,2):
            j=st.index((x,z^k)); assert Q[i][j]/Q[j][i]==(u/v)**int(E(x,z)-E(x,z^k))
    # Hard-gate landscape family: change isolated state's energy only.
    for kappa in (F(-1),F(0),F(1),F(2)):
        En=lambda x,z: -1 if x==z else kappa if x^z==3 else 0
        pp=[F(5 if x==z else 1,32) for x,z in st]; gp=gm=F(0)
        for i,(x,z) in enumerate(st):
            for k in (1,2):
                d=En(x^k,z)-En(x,z);gp+=pp[i]*max(d,0)/2;gm+=pp[i]*max(-d,0)/2
                if not (x^z)&(3^k):assert abs(En(x,z^k)-En(x,z))==1
        assert gp==F(5,8)+abs(kappa)/8 and gm==F(1,8)+abs(kappa)/8
    print('Kinetic witness: C1=C2, C12, activity, work upper:',*[float(z) for z in (a*a,c*c,A,w)])


def common_readout_witness():
    B=F(19,20);L=F(20);p=F(30883,100000);q=F(3398,100000)
    K=L*B*log_bounds_inv(F(1,77))[1]
    atten=lambda k:(B*L/(L+k))**2
    def bit(g,eta,k):
        a=eta*g/(g+k);w=k*a*log_bounds_inv((1-eta)/(1+eta))[1]/2;A=g*(1-eta*a)/2
        h=g*eta*a/(g-k)
        return a,w,A,[(1-h,g),(h,F(k))]
    def acavg(terms):return sum((v*L/(L+k) for v,k in terms),F(0))
    def read(H,A):return K*(1-H),A+L*(1-(1-B)/4-B*((1-B)/4+B*H))
    a,w,A,terms=bit(F(4800),F(99466,100000),1)
    H=(1+2*acavg(terms)+acavg([(v*w,k+l) for v,k in terms for w,l in terms]))/4
    rw,al=read(H,2*A);b,z,D,terms=bit(F(3600),F(98876,100000),2);H3=(1+acavg(terms))/2;rw3,ap=read(H3,D)
    C1=p*a*a*atten(1);C12=(p*a**4+q*b*b)*atten(2);work=p*(2*w+rw)+q*(z+rw3);act=p*al+q*ap+(1-p-q)*read(F(1),F(0))[1]
    assert C1>F(1,4) and C12>F(1,4) and act<20 and work<F(3586,1000)
    assert F(3586,1000)<F(1071,100)*F(121,361)
    print('Common readout P: C1=C2, C12, work upper, total activity:',*[float(z) for z in (C1,C12,work,act)])


def common_readout_lower():
    u,v,t,q=s.symbols('u v t q',positive=True)
    B1=20*(u**3+u**2*v+44*u**2+2*u*v**2+88*u*v+527*u+130*v**2+1451*v+924)/((u+3*v+2)*(21*u**2+42*u*v+881*u+881*v+9240))
    B3=10*(21*u**2-64*u*v+462*u+131*v**2+1430*v+924)/(11*(u+3*v+2)*(21*u+41*v+420))
    h=(s.Rational(1,2)+v)/(s.Rational(1,2)+u);p=s.Matrix([[1,h,h,h]])/(1+3*h)
    for T,B in ((1,B1),(3,B3)):
        Q=s.zeros(4)
        for e in range(4):
            for k in (1,2):
                rate=(u if e&k else v) if not e&(3^k) else 0
                Q[e,e^k]=s.Rational(1,2)+(-rate if T&k else rate);Q[e,e]-=s.Rational(1,2)+rate
        assert s.cancel((p*(20*s.eye(4)-Q).inv()*s.ones(4,1)*20)[0]-B)==0
    # t=(1-s_conf)/(1+3*s_conf), q=s_conf/alpha; substitute positive rate expressions.
    subst={u:(1-t)*(1+q)/(4*t*q),v:(1-t)*(1-q)/(4*q)}
    HH=s.factor((1-(1+2*B1+B3)/4).subs(subst));D=s.factor(s.denom(HH));N=s.factor(s.numer(HH));Nbar=s.cancel(N/(1-t));assert s.denom(Nbar)==1
    expected=44*(3*t+1)*s.cancel((21*u+41*v+420).subs(subst)*4*t*q)*s.cancel((21*u*u+42*u*v+881*u+881*v+9240).subs(subst)*16*t*t*q*q)
    assert s.cancel(D-expected)==0
    # Strict positivity on 0<t,q<1 by positive-orthant homogenization.
    for expr in (D,D*(1+3*t),Nbar):
        poly=s.Poly(expr,t,q); m,n=poly.degree(t),poly.degree(q)
        lifted=s.Poly(sum(c*u**i*v**j*(1+u)**(m-i)*(1+v)**(n-j)
                          for (i,j),c in poly.terms()),u,v)
        assert lifted.coeffs() and all(c>0 for c in lifted.coeffs())
    R=lambda x:s.Rational(x.numerator,x.denominator)
    K=19*log_bounds_inv(F(1,77),16)[0];kap=F(1071,100)
    base=s.Poly(2*(q+q**3/3+q**5/5)*D*(1+3*t)+R(K)*(1+3*t)**2*Nbar-R(kap)*(1-t)*D,t,q)
    A=s.Poly(D*(1+3*t),t,q);B=s.Poly(t*A.as_expr(),t,q);polys=[base,A,B]
    n=max(p.degree(t) for p in polys);m=max(p.degree(q) for p in polys);assert (n,m)==(8,8)
    den=lcm(*(int(c.q) for p in polys for _,c in p.terms()));Bt=lcm(*(comb(n,i) for i in range(n+1)));Bq=lcm(*(comb(m,i) for i in range(m+1)))
    T=lambda n,B:np.array([[comb(i,j)*(B//comb(n,j)) if i>=j else 0 for j in range(n+1)]for i in range(n+1)],dtype=object)
    vals=[]
    for p in polys:
        c=np.zeros((n+1,m+1),dtype=object)
        for (i,j),v in p.terms():c[i,j]=int(v*den)
        vals.append(T(n,Bt)@c@T(m,Bq).T)
    def split(v,axis):
        v=np.moveaxis(v,axis+1,1);d=v.shape[1]-1;l=np.empty_like(v);r=np.empty_like(v)
        l[:,0]=v[:,0]*2**d;r[:,d]=v[:,d]*2**d
        for j in range(1,d+1):
            v=v[:,:-1]+v[:,1:];l[:,j]=v[:,0]*2**(d-j);r[:,d-j]=v[:,-1]*2**(d-j)
        return np.moveaxis(l,1,axis+1),np.moveaxis(r,1,axis+1)
    stack=[(np.stack(vals),F(0),F(1),'')];leaves=[]
    while stack:
        v,l,h,path=stack.pop();mid=(l+h)/2
        for x in ([F(1),mid] if h==1 else [mid]):
            intercept=log_bounds_inv(x,16)[0]+1;slope=1/x;zz=lcm(intercept.denominator,slope.denominator)
            C=zz*v[0]+int(intercept*zz)*v[1]-int(slope*zz)*v[2]
            if min(C.flat)>=0:break
        else:
            assert len(path)<50,('unresolved',path)
            ax=len(path)%2;lo,hi=split(v,ax)
            if ax==0:stack.extend([(lo,l,mid,path+'0'),(hi,mid,h,path+'1')])
            else:stack.extend([(lo,l,h,path+'0'),(hi,l,h,path+'1')])
            continue
        leaves.append(path)
    assert len(leaves)==691 and max(map(len,leaves))==19
    print('Common readout J-orbit bound:',len(leaves),'exact Bernstein boxes, depth',max(map(len,leaves)), '; mixture lower',float(kap*F(121,361)))


def flag_example():
    r=s.Rational;st=list(product(range(4),repeat=2));Q=s.zeros(16)
    beta=r(499,500);mu=r(10**6);u=r(38)*2/(1+beta);v=r(71,10)*2/(1+beta)
    match=lambda e,f,k:1 if bool(e&k)==bool(f&k) else -1
    mem=lambda e,f,k:(u if e&k else v) if not f&(3^k) else 0
    fr=lambda e,f,k:mu*(1-beta*match(e,f,k))/2
    for i,(e,f) in enumerate(st):
        for k in (1,2):
            Q[i,st.index((e^k,f))]=r(1,2)+mem(e,f,k);Q[i,st.index((e,f^k))]=fr(e,f,k)
        Q[i,i]=-sum(Q[i,j] for j in range(16))
    M=Q.T;M[15,:]=s.ones(1,16);p=M.inv()*s.Matrix([0]*15+[1]);assert p.T*Q==s.zeros(1,16) and min(p)>0
    a=sum(p[i]*(1 if not e&1 else -1) for i,(e,f) in enumerate(st));c=sum(p[i]*(1 if e in (0,3) else -1) for i,(e,f) in enumerate(st))
    act=sum(p[i]*mem(e,f,k) for i,(e,f) in enumerate(st) for k in (1,2));fa=sum(p[i]*fr(e,f,k) for i,(e,f) in enumerate(st) for k in (1,2))
    flux=sum(mu*(beta-sum(p[i]*match(e,f,k) for i,(e,f) in enumerate(st))) for k in (1,2))
    assert flux==2*sum(p[i]*match(e,f,k)*(r(1,2)+mem(e,f,k)) for i,(e,f) in enumerate(st) for k in (1,2))
    f=lambda x:F(int(x.p),int(x.q))
    fw=f(flux)*log_bounds_inv(f((1-beta)/(1+beta)))[0]/2
    assert a>r(1,2) and c>r(1,2) and act<20 and fw>134
    print('Explicit flags: C1=C2,C12, memory activity, flag activity, flag work lower:',float(a*a),float(c*c),float(act),float(fa),float(fw))

if __name__=='__main__':
    kinetic_witness();common_readout_witness();common_readout_lower();flag_example()
