"""Planning diagnostic for the finite-budget witnesses. Requires check_reduced_certificate.py.
Assumes known stationary law/decoder, continuous observation, known exact model and power.
Uses a normal CLT approximation, not a finite-sample confidence guarantee.
"""
from fractions import Fraction as F
from pathlib import Path
import runpy
import sys
ns=runpy.run_path(str(Path(sys.argv[1])))
solve=ns['solve'];stationary=ns['stationary'];bounds=ns['bounds']
for kind,f,rev,leak,noise,d1,d2,eta,extra in (
    ('R',F(3026,10**9),F(24,1000),F(24,1000),F(83,10000),F(186,100),F(1047,1000),F(1),F(0)),
    ('C',F(333,10**8),F(27,1000),F(264,10000),F(1,100000),F(1858,1000),F(1053,1000),F(1),F(0)),
    ('C',F(325,10**8),F(27,1000),F(264,10000),F(1,100000),F(1858,1000),F(1053,1000),F(99,100),F(7,10)),
):
    W=[[F(0),F(0),f*leak],[F(0),F(0),d1],[d2,rev*d1,F(0)]]
    for i in range(3):W[i][i]=-sum(W[i])
    km=[noise/3]*3;kp=km.copy();km[0]+=1-noise;kp[1]+=1-noise
    U=stationary(W,km,kp,f,eta);pi=U[0]+U[1]
    p=[U[0][i]+U[1][i] for i in range(3)]
    m=[(U[1][i]-U[0][i])/p[i] for i in range(3)]
    Q=[[F(0) for j in range(6)] for i in range(6)]
    for y in range(2):
        o=(1+(2*y-1)*eta)/2;k=[(1-o)*a+o*b for a,b in zip(km,kp)]
        for i in range(3):
            for j in range(3):
                if i!=j:Q[3*y+i][3*y+j]=W[i][j]+f*k[j]
            Q[3*y+i][3*(1-y)+i]=F(1,2);Q[3*y+i][3*y+i]=-sum(Q[3*y+i])
    s=[2*(2*y-1)*m[i]-m[i]**2 for y in range(2) for i in range(3)]
    C=sum(v*m0 for v,m0 in zip(pi,s));assert C==sum(p[i]*m[i]**2 for i in range(3))
    v=[z-C for z in s];var=sum(pi[i]*v[i]**2 for i in range(6))
    A=[[-x for x in row] for row in Q];A[-1]=pi.copy();rhs=v.copy();rhs[-1]=F(0);g=solve(A,rhs)
    assert sum(pi[i]*g[i] for i in range(6))==0 and all(-sum(Q[i][j]*g[j] for j in range(6))==v[i] for i in range(6))
    asymvar=2*sum(pi[i]*v[i]*g[i] for i in range(6));gap=C-bounds[kind][0];assert gap>0 and asymvar>0
    z2=F(196,100)**2;T=z2*asymvar/gap**2;N=z2*var/gap**2
    print(kind,'eta',float(eta),'rare mass',float(p[1]+p[2]),'instant variance',float(var),'time asymvar',float(asymvar),'independent snapshots',float(N),'rT',float(T),'attempts fT',float(f*T))
