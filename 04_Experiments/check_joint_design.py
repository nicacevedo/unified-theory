"""Exact rational/symbolic checks for binary co-design and tagged transport.
Python 3.9+, SymPy. No floating-point assertions.
"""
import sympy as s
from itertools import product
from fractions import Fraction as F
from random import Random
R=s.Rational
from check_dynamical_interface import gen, stationary, indicator, B

def binary(r,a,G,d,L):
    st=list(product((-1,1),repeat=2)); edges=[]
    for i,(x,z) in enumerate(st):
        gamma=G+d*x; b=a*(gamma+r)
        edges.extend([(i,st.index((-x,z)),r/2),(i,st.index((x,-z)),(gamma-b*x*z)/2)])
    Q=gen(4,edges); p=s.Matrix([(1+a*x*z)/4 for x,z in st]); assert min(p)>0 and p.T*Q==s.zeros(1,4)
    Z=s.Matrix([z for x,z in st]); X=s.Matrix([x for x,z in st]); H=s.Matrix([x*z-a for x,z in st]); ones=s.ones(4,1)
    assert Q*Z==-G*Z-d*H+a*(G+r)*X
    assert Q*H==-(G+r)*H-d*Z+a*d*X
    act=sum(p[i]*Q[i,st.index((x,-z))] for i,(x,z) in enumerate(st))
    assert act==((1-a*a)*G-a*a*r)/2
    P=(Z.T*s.diag(*p)*L*(L*s.eye(4)-Q).inv()*Z)[0]
    b=a*a*L/(L+r); N=L+b*(r-L); H0=L+G+r; C=(L+G)*H0
    assert P==b+N*H0/(C-d*d)
    # Signed stationary memory current for each input.
    for x in (-1,1):
        i=st.index((x,-x));j=st.index((x,x));assert p[i]*Q[i,j]-p[j]*Q[j,i]==r*a/4
    return Q,p,P,act

def logs_inv(z,n=30):
    assert 0<z<=1
    m=0
    while z<F(1,2):z*=2;m+=1
    def f(v):
        t=(1-v)/(1+v); lo=2*sum((t**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
        return lo,lo+2*t**(2*n+1)/(F(2*n+1)*(1-t*t))
    l,h=f(z);a,b=f(F(1,2));return l+m*a,h+m*b

def co_design():
    rng=Random(6471)
    for _ in range(60):
        r=R(rng.randrange(1,10),rng.randrange(1,10));a=R(rng.randrange(1,9),10);m=a*r/(1-a)
        G=m+R(rng.randrange(1,15),2);d=(G-m)*R(rng.randrange(-9,10),10);L=R(rng.randrange(1,20),3)
        binary(r,a,G,d,L)
    _,_,p0,A0=binary(R(1),R(1,2),R(3),R(0),R(2))
    _,_,p1,A1=binary(R(1),R(1,2),R(3),R(1),R(2))
    assert p0==R(8,15) and p1==R(95,174) and p1-p0==R(11,870) and A0==A1==1
    # Strict improvement with beta=19/20: upstream work increase vs readout saving.
    inc_lo,inc_hi=logs_inv(F(75,91)); log39lo,log39hi=logs_inv(F(1,39));
    inc_hi/=8; saving_lo=F(19,20)*F(11,870)*log39lo
    assert saving_lo-inc_hi>F(19,1000)
    # Check global derivative algebra for the fixed activity problem.
    y,A,B0,C,c,K,N,H=s.symbols('y A B C c K N H',positive=True)
    upstream=c*s.log((A-y)/(B0-y)); downstream=-K*N*H/(C-y)
    rat=c*(A-B0)*(C-y)**2/(K*N*H*(A-y)*(B0-y))
    assert s.cancel(s.diff(upstream,y)/(-s.diff(downstream,y))-rat)==0
    print('60 exact binary generator cases; explicit readout benefit >0.019; derivative ratio identity verified.')

def tagged():
    U=s.Matrix([[R(3,8),R(1,8)],[R(1,8),R(3,8)]])
    Q,p,_,_=binary(R(1),R(1,2),R(3),R(0),R(2));st=list(product((-1,1),repeat=2));L=R(2);P=L*(L*s.eye(4)-Q).inv()
    Gamma=[s.zeros(2) for _ in range(2)];flows=[s.zeros(2) for _ in range(2)]
    for i,(x,z) in enumerate(st):
        for j,(v,w) in enumerate(st):Gamma[(v+1)//2][(z+1)//2,(w+1)//2]+=p[i]*P[i,j]
    for x in range(2):
        for i in range(2):
            for j in range(2):
                idx=2*x+j; dst=2*x+1-j;flows[x][i,j]=Gamma[x][i,j]*Q[idx,dst]
        d=(Gamma[1-x]-Gamma[x])/2+L*(s.diag(*list(U.row(x)))-Gamma[x])
        for i in range(2):
            for j in range(2):
                assert d[i,j]==flows[x][i,j]-flows[x][i,1-j]
                assert flows[x][i,j]<=R(5,2)*Gamma[x][i,j]
    assert sum(sum(M) for M in flows)==1
    x,y,K=s.symbols('x y K', nonnegative=True)
    G=[s.Matrix([[R(1,3)-x,x],[R(1,24)+x,R(1,8)-x]]),s.Matrix([[R(1,8)-y,R(1,24)+y],[y,R(1,3)-y]])]
    d=[(G[1-i]-G[i])/2+2*(s.diag(*list(U.row(i)))-G[i]) for i in range(2)]
    assert s.expand(d[0][0,1]+d[1][1,0]-K*(x+y))==s.expand(R(1,24)-(K+2)*(x+y))
    assert s.expand(sum(M[0,1]+M[1,0] for M in G))==R(1,12)+2*(x+y)
    print('Exact tagged-flow balances and rate-cap strengthening verified.')

if __name__=='__main__':
    co_design();tagged()
