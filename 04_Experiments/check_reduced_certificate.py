"""Independent standard-library rational certificate; r=theta=1.
No numerical optimizer, frequency grid, or external Python dependency.
Run with assertions enabled (python, not python -O).
"""
from fractions import Fraction as F

B=F(1,10000); s=20; fmax=B/s

def log_series(y,n=10):
    assert 1<=y<=2
    w=(y-1)/(y+1)
    lo=2*sum((w**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
    return lo,lo+2*w**(2*n+1)/(F(2*n+1)*(1-w*w))

def logs(x):
    assert x>0
    if x<1:
        lo,hi=logs(1/x); return -hi,-lo
    k=x.numerator.bit_length()-x.denominator.bit_length()
    if x<2**k:k-=1
    y=x/2**k
    lo,hi=log_series(y); a,b=log_series(F(2))
    return lo+k*a,hi+k*b

def cover(kind,n=100):
    assert kind in ('R','C')
    assert logs(F(2))[1]<F(694,1000)
    UC=UG=F(0)
    for i in range(n):
        l=F(i,n); h=F(i+1,n)
        t=max(F(1),2*l/(fmax*(1-l*l)))
        loglo=logs(t)[0]
        L=(1-1/t)*loglo if kind=='R' else max(F(0),loglo-1+1/t)
        pu=min(F(1,2),fmax*(1-l)/(2*l)) if l else F(1,2)
        m=F(1,4) if l<=F(1,2)<=h else max(l*(1-l),h*(1-h))
        den=2*s+(1-h)*logs((1+l)/(1-l))[0]/2+L
        C=min(fmax*h/(2*(1+fmax)*(1-pu)),B*m/((1-pu)*den))
        phi_ratio=F(1,2)+h*h/12+h**4/30+h**6*(F(694,1000)-F(1,2)-F(1,12)-F(1,30))
        UC=max(UC,C);UG=max(UG,C*phi_ratio)
    print(kind,'bias cells',n,'upper C',float(UC),'upper G0',float(UG))
    return UC,UG

def solve(A,b):
    """Gauss-Jordan elimination with exact fractions and row pivoting."""
    n=len(A); M=[list(row)+[v] for row,v in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j])
        M[i],M[j]=M[j],M[i]; d=M[j][j];M[j]=[v/d for v in M[j]]
        for i in range(n):
            if i!=j:
                d=M[i][j]; M[i]=[u-d*v for u,v in zip(M[i],M[j])]
    return [row[-1] for row in M]

def stationary(W,km,kp,f,eta):
    # independently construct full six-state joint row generator
    Q=[[F(0) for j in range(6)] for i in range(6)]
    for y in range(2):
        o=(1+(2*y-1)*eta)/2
        k=[(1-o)*a+o*b for a,b in zip(km,kp)]
        for i in range(3):
            for j in range(3):
                if j!=i:Q[3*y+i][3*y+j]=W[i][j]+f*k[j]
            Q[3*y+i][3*(1-y)+i]=F(1,2)
            Q[3*y+i][3*y+i]=-sum(Q[3*y+i])
    A=[list(row) for row in zip(*Q)]; A[-1]=[F(1)]*6
    U=solve(A,[F(0)]*5+[F(1)])
    assert min(U)>0 and sum(U)==1 and sum(U[:3])==sum(U[3:])==F(1,2)
    assert all(sum(U[i]*Q[i][j] for i in range(6))==0 for j in range(6))
    return [U[:3],U[3:]]

bounds={k:cover(k) for k in ('R','C')}
assert bounds['R'][0]<F(475,10**9) and bounds['R'][1]<F(250,10**9)
assert bounds['C'][0]<F(484,10**9) and bounds['C'][1]<F(255,10**9)
for kind,f,rev,leak,noise,d1,d2,eta,extra in (
    ('R',F(3026,10**9),F(24,1000),F(24,1000),F(83,10000),F(186,100),F(1047,1000),F(1),F(0)),
    ('C',F(333,10**8),F(27,1000),F(264,10000),F(1,100000),F(1858,1000),F(1053,1000),F(1),F(0)),
    ('C',F(325,10**8),F(27,1000),F(264,10000),F(1,100000),F(1858,1000),F(1053,1000),F(99,100),F(7,10)),
):
    W=[[F(0),F(0),f*leak],[F(0),F(0),d1],[d2,rev*d1,F(0)]]
    for i in range(3):W[i][i]=-sum(W[i])
    km=[noise/3]*3;kp=km.copy();km[0]+=1-noise;kp[1]+=1-noise
    assert sum(km)==sum(kp)==1 and min(km+kp)>0
    U=stationary(W,km,kp,f,eta)
    p=[a+b for a,b in zip(*U)]; b=[v-u for u,v in zip(*U)]
    P=f*(s+extra)
    if kind=='R':
        assert eta==1
        for i in range(3):
            for j in range(i+1,3):
                if W[i][j]:
                    v=p[i]*W[i][j]-p[j]*W[j][i];lo,hi=logs(W[i][j]/W[j][i]);P+=max(v*lo,v*hi)
                for y,k in enumerate((km,kp)):
                    v=f*(U[y][i]*k[j]-U[y][j]*k[i]);lo,hi=logs(k[j]/k[i]);P+=max(v*lo,v*hi)
    else:
        mu=[F(1),rev*f*leak/d2,f*leak/d2];mu=[v/sum(mu) for v in mu]
        assert all(mu[i]*W[i][j]==mu[j]*W[j][i] for i in range(3) for j in range(3))
        for k in (km,kp):
            P+=f/2*sum(k[i]*logs(k[i]/mu[i])[1] for i in range(3))
    assert P<B and max(-W[i][i] for i in range(3))+f<2
    A1=sum(b[i]**2/p[i] for i in range(3))/2
    A2=sum(b[i]**4/p[i]**3 for i in range(3))/12
    UC,UG=bounds[kind]; e0=A1-UC/2; e1=A1+A2-UG
    assert e0>0 and e1>0
    print(kind,'eta',float(eta),'P upper',float(P),'square',float(2*A1),'G0 lower',float(A1+A2),'uniform gap',float(min(e0,e1)))
