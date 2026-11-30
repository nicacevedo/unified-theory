"""Exact proof checks for the three-character hybrid and refresh-register notes.
Requires Python 3.10+, SymPy, NumPy (integer-object arrays only).
No floating-point arithmetic enters any assertion. Decimal summaries are illustrative.
"""
from fractions import Fraction as F
from math import comb, lcm
from itertools import product
import sympy as s
import numpy as np


def static_domination():
    syms = s.symbols('g h k')
    P = lambda v: s.Poly(v, *syms)
    g, h, k = map(P, syms)
    d1, d2, d3 = g+1, h+1, k+2
    f1, f2, T = h+k+1, g+k+1, g+h+k
    M = d1*d2*d3*f1*f2*T
    xs = [g*d2*d3*f1*f2*T, h*d1*d3*f1*f2*T, k*d1*d2*f1*f2*T]
    bs = [h*k*d1*f1*f2*T, g*k*d2*f1*f2*T, g*h*d3*f1*f2*T]
    hs = [h*k*d1*(f1+2)*f2*T, g*k*d2*(f2+2)*f1*T, bs[2]]
    R = g*h*k*(d1*(f1+2)*f2+d2*(f2+2)*f1+d3*f1*f2)
    M2, M3 = M*M, M*M*M
    counts = []
    for i in (0, 2):
        A, B, H = xs[i], bs[i], hs[i]
        # (static numerator)*(hybrid denominator) minus the reverse,
        # multiplied by M**5; e=eta_i**2, f=product of other eta**2.
        terms = {(1,0):(A*M-A*A)*M3, (0,1):(B*M-H*H)*M3,
                 (1,1):2*(A*H*R-A*B*M)*M2,
                 (2,1):(A**3*B-A*R*R*M)*M,
                 (1,2):(A*B*H*H-B*R*R*M)*M,
                 (2,2):2*(A*B*R*R*M-A*B*A*H*R)}
        for m,n in product(range(3), repeat=2):
            b = P(0)
            for (a,c), v in terms.items():
                if a<=m and c<=n:
                    b += s.Rational(comb(m,a)*comb(n,c),comb(2,a)*comb(2,c))*v
            cs = b.coeffs()
            assert all(v>=0 for v in cs), (i,m,n)
            counts.append(sum(v!=0 for v in cs))
    assert sum(counts)==48000
    print('Static domination: 18 Bernstein coefficient polynomials,',sum(counts),'nonzero monomials, all nonnegative.')


def static_support():
    x,y,z=s.symbols('x y z'); U=x*y*z; N=8; n=N+1
    p=lambda t: sum(t**j/s.Integer(2*j-1) for j in range(1,N+1))
    poly=s.Poly((p(x)+p(y)+2*p(z)+s.Rational(1,25))*(1-U)
                -s.Rational(13,20)*(x+y+y*z+x*z-4*U)
                -s.Rational(23,10)*(z+x*y-2*U),x,y,z)
    terms=poly.terms(); den=lcm(*(int(c.q) for m,c in terms))
    B=lcm(*(comb(n,i) for i in range(n+1)))
    c=np.zeros((n+1,)*3,dtype=object)
    for (i,j,k),v in terms: c[i,j,k]=int(v*den)
    T=np.array([[comb(i,j)*(B//comb(n,j)) if i>=j else 0
                 for j in range(n+1)] for i in range(n+1)],dtype=object)
    for ax in range(3):
        v=np.moveaxis(c,ax,0);v=(T@v.reshape(n+1,-1)).reshape(v.shape)
        c=np.moveaxis(v,0,ax)
    def split(c,ax):
        v=np.moveaxis(c,ax,0);left=np.empty_like(v);right=np.empty_like(v)
        left[0]=v[0]*2**n;right[n]=v[n]*2**n
        for j in range(1,n+1):
            v=v[:-1]+v[1:];left[j]=v[0]*2**(n-j);right[n-j]=v[-1]*2**(n-j)
        return np.moveaxis(left,0,ax),np.moveaxis(right,0,ax)
    stack=[(c,'')];leaves=[]
    while stack:
        v,path=stack.pop()
        if min(v.flat)>=0:
            leaves.append(path);continue
        assert len(path)<10, 'unresolved Bernstein box'
        a,b=split(v,len(path)%3);stack.extend(((a,path+'0'),(b,path+'1')))
    assert len(leaves)==8 and max(map(len,leaves))==5
    print('Static support: all 8 dyadic boxes certified, max depth 5;',sorted(leaves))
    assert (F(13,20)*2+F(23,10))/4-F(1,25)==F(43,50)


def atanh_upper(x, N=80):
    assert 0<=x<1
    return sum((x**(2*j+1)/F(2*j+1) for j in range(N)),F(0))+x**(2*N+1)/(F(2*N+1)*(1-x*x))


def mixture_witness():
    p,q=F(38,100),F(61,100)
    g1,g2,g3=map(F,(65,115,30)); e1,e2,e3=F(802,1000),F(846,1000),F(2,5)
    a,b,c=e1*g1/(g1+1),e2*g2/(g2+1),e3*g3/(g3+2)
    C1=p*(a*a+b*b)/2; C12=p*a*a*b*b+q*c*c
    alpha=(p*(g1*(1-e1*a)+g2*(1-e2*b))+q*g3*(1-e3*c))/2+(p+2*q+3*(1-p-q))/200
    w=p*(a*atanh_upper(e1)+b*atanh_upper(e2))+2*q*c*atanh_upper(e3)
    assert C1>F(1,4) and C12>F(1,4) and alpha<20 and w<F(461,500)
    assert F(13,16)+F(40,1599)<F(43,50)
    print('Hybrid mixture: C1=C2=',float(C1),'C12=',float(C12),'alpha=',float(alpha),'w<0.922 (exact).')


def source_and_refresh():
    states=list(product(range(4),repeat=2)); mass=[F(5 if x==z else 1,32) for x,z in states]
    Q=[[F(0) for _ in states] for _ in states]
    Jfuel=F(0); activity=F(0); heat_coeff=F(0)
    for i,(x,z) in enumerate(states):
        for b in (1,2):
            y=x^b; j=states.index((y,z)); Q[i][j]=F(1,2)
            Jfuel+=mass[i]*Q[i][j]*((x==z)-(y==z))
        for y in range(4):
            if x==z and (x^y) in (1,2): rate=F(39,5)
            elif y==x and (x^z) in (1,2): rate=F(41)
            else: continue
            Q[i][states.index((x,y))]=rate;activity+=mass[i]*rate
            heat_coeff+=mass[i]*rate*((x==y)-(x==z))
        Q[i][i]=-sum(Q[i])
    assert sum(mass)==1 and all(sum(mass[i]*Q[i][j] for i in range(16))==0 for j in range(16))
    assert Jfuel==heat_coeff==F(1,2) and activity==20
    eta=[F(3,5),F(4,5)]; l=F(7,2)
    q=[F(1),eta[0]*l/(l+1),eta[1]*l/(l+1),eta[0]*eta[1]*l/(l+2)]
    chi=lambda x,t: (-1)**((x&t).bit_count())
    p=[sum(q[t]*chi(x^z,t) for t in range(4))/16 for x,z in states]
    G=[[F(0) for _ in states] for _ in states]
    for i,(x,z) in enumerate(states):
        for b in (1,2):G[i][states.index((x^b,z))]=F(1,2)
        for y in range(4):
            if y!=z:G[i][states.index((x,y))]=l*(1+eta[0]*chi(x^y,1))*(1+eta[1]*chi(x^y,2))/4
        G[i][i]=-sum(G[i])
    assert min(p)>0 and sum(p)==1 and all(sum(p[i]*G[i][j] for i in range(16))==0 for j in range(16))
    act=sum(p[i]*G[i][j] for i,(x,z) in enumerate(states) for j,(y,v) in enumerate(states) if x==y and z!=v)
    assert act==l*(3-eta[0]*q[1]-eta[1]*q[2]-eta[0]*eta[1]*q[3])/4
    u=[eta[i]*q[i+1] for i in range(2)]
    assert q[1]**2<=u[0] and q[2]**2<=u[1] and q[3]**2<=u[0]*u[1]
    print('Chemical source: exact flux r/2, activity 20r. Shared refresh: exact stationarity and activity verified.')

def readout_example():
    # Exact resolvent for the readout-copy model. Units r=theta=1.
    t=s.Rational(3,5); alpha=20; beta=s.Rational(19,20); l=20
    states=list(product(range(4),repeat=2)); Q=s.zeros(16); p=[]
    for i,(x,z) in enumerate(states):
        p.append((1+3*t)/16 if x==z else (1-t)/16)
        for bit in (1,2):Q[i,states.index((x^bit,z))]=s.Rational(1,2)
        for v in range(4):
            if x==z and (x^v) in (1,2):Q[i,states.index((x,v))]=(alpha-t)/(1+3*t)
            if v==x and (x^z) in (1,2):Q[i,states.index((x,v))]=(alpha+t)/(1-t)
        Q[i,i]=-sum(Q[i,j] for j in range(16))
    assert sum(p)==1 and all(sum(p[i]*Q[i,j] for i in range(16))==0 for j in range(16))
    B=l*(l*s.eye(16)-Q).inv()
    H=sum(p[i]*B[i,j] for i,(x,z) in enumerate(states) for j,(y,v) in enumerate(states) if z==v)
    assert H==s.Rational(135640625649,183944333276)
    assert (t*beta*l/(l+2))**2>s.Rational(1,4)
    print('Readout resolvent: exact match probability integral',H)

if __name__=='__main__':
    static_domination();static_support();mixture_witness();source_and_refresh();readout_example()
