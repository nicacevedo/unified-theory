#!/usr/bin/env python3
"""Exact rational enclosures for the December 22 follow-through.
Requires Python 3 and SymPy (via check_priority_claims.py).
All rounding displayed below is for readability; assertions use rational bounds.
"""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "2026-12-22 Claim completion"))
from check_priority_claims import *
from math import log, exp
def sub(a,b):return add(a,scale(-1,b))
def div(a,b):
    assert b[0]>0
    return mul(a,(1/b[1],1/b[0]))
G=10**36
def grid(a):
    return F((a[0]*G).__floor__(),G), F((a[1]*G).__ceil__(),G)
def lnI(a):
    a=grid(a); assert a[0]>0
    return grid((ln(a[0])[0],ln(a[1])[1]))
def expI(a):
    # Only used for 0<=a<=1; exp(-a) monotone, alternating series.
    assert 0<=a[0]<=a[1]<=1
    a=grid(a); return grid(div(point(1),(em(a[1])[0],em(a[0])[1])))
def phiI(a):
    a=grid(a);return grid(add(sub(point(1),a),mul(a,lnI(a))))
def optimal_b(R):return expI(sub(point(1),scale(1/(R-1),ln(R))))
def optimal_phi(R):
    b=optimal_b(R)
    return phiI(b)

def bern_kl(p,q):
    # p and q are interval probabilities in (0,1).
    return add(mul(p,lnI(div(p,q))),mul(sub(point(1),p),lnI(div(sub(point(1),p),sub(point(1),q)))))

def gate():
    eps=F(1,200);d=scale(F(1,2),ln(1/(4*eps*(1-eps))))
    for R,allowed in [(q('2.4923'),False),(q('2.4924'),True)]:
        lhs=scale(20,optimal_phi(R))
        assert (lhs[1]<d[0] if not allowed else lhs[0]>d[1])
    print("PASS certified KT=20, epsilon=.005 threshold R in (2.4923, 2.4924); entropy target",show(d))
    rng=random.Random(371); w=[F(1),F(2,3),F(1,3)]; E={(0,1):F(1,7),(0,2):F(1,9),(1,2):F(1,4)}
    for it in range(12):
        P=eye(3);P0=eye(3);e=e0=F(0);path_upper=F(0)
        for j in range(3):
            g1,g2,m=[F(rng.randint(1,8),rng.randint(1,8)) for k in range(3)]
            R=max(g1/g2,g2/g1)
            # Rational common reference gate; nearly optimal b, but use exact endpoint bound.
            b=F(1) if R==1 else F(round(exp(1-log(float(R))/(float(R)-1))*10**7),10**7)
            b=max(F(1),min(R,b));g=min(g1,g2)*b
            Q=generator(w,{(0,1):E[0,1]*g1,(0,2):E[0,2]*g2,(1,2):E[1,2]},m)
            Q0=generator(w,{(0,1):E[0,1]*g,(0,2):E[0,2]*g,(1,2):E[1,2]},m)
            K=max(-Q[i][i] for i in range(3))
            B=max(phiI(point(b))[1],phiI(point(b/R))[1])
            # Direct row instantaneous KL envelope; log rate ratios rigorously enclosed.
            for i in range(3):
                cost=point(0)
                for l in range(3):
                    if i!=l and Q[i][l]>0: cost=add(cost,scale(Q[i][l],phiI(point(Q0[i][l]/Q[i][l]))))
                assert cost[1]<=K*B+F(1,10**31)
            path_upper+=K*B/3
            A,u=exp_cert(Q,F(1,3));P=mm(P,A);e+=u
            A,u=exp_cert(Q0,F(1,3));P0=mm(P0,A);e0+=u
        def fail(P):return (P[0][0]+1-F(2,3)*P[1][0]-F(1,3)*P[2][0])/2
        x,y=fail(P0),fail(P);p=grid((x-e0/2,x+e0/2));qv=grid((y-e/2,y+e/2))
        assert p[0]>=F(1,2)
        assert bern_kl(p,qv)[1] <= path_upper+F(1,10**30)
    print("PASS 12 rational gate schedules, exact endpoint KL and pointwise reference-path rate envelope.")

def singleton():
    wc=q('0.000000765368');ws=q('.00424388');w=[F(1),1-wc-ws,wc,ws]
    E={(0,2):q('.00000885088'),(0,1):q('.00000000841768'),(2,3):q('.0671997'),(3,1):q('.0391319')}
    Q=generator(w,E);ka=-Q[0][0];km=max(Q[i][0] for i in range(1,4));r=w[0]/sum(w[1:]);chi=km/(r*ka)
    L=ln(200);ell=scale(-1,ln(F(199,200)));lb=sub(scale(1+chi,L),ell)
    assert lb[0]>6916000 and lb[1]<6916004
    print("PASS four-state witness-specific concentration chi =",float(chi),"KT lower",show(lb))
    # Exact elementary inequality m/A+1/(mB)<=1+1/(AB), random bounded rationals.
    rng=random.Random(55)
    for i in range(200):
        A,B=F(rng.randint(1,25)),F(rng.randint(1,25))
        m=1/B+(A-1/B)*F(rng.randint(0,100),100)
        assert m/A+1/(m*B)<=1+1/(A*B)
    print("PASS chord envelope for 200 rational field multipliers.")

def slew():
    # x1 ramps 2→3, holds, ramps 3→1, holds, ramps 1→2; x2=2.
    # y=2*d1, y'=(x1-2)/2 - 3*y/4. D=1/2 int ln(x1/2) y dt.
    S=F(10); h1=F(16,100);h2=F(11,100); k=F(3,4);a=F(1,2)
    stages=[(F(0),F(1),1/S),(F(1),F(1),h1),(F(1),F(-1),2/S),(F(-1),F(-1),h2),(F(-1),F(0),1/S)]
    N=64;y=point(0);D=point(0);err=F(0)
    for p0,p1,t in stages:
        slope=(p1-p0)/t;s=abs(slope)
        def Y(z):
            E=em(k*z);om=sub(point(1),E)
            return add(mul(y,E),scale(a,add(scale(p0/k,om),scale(slope,sub(point(z/k),scale(1/k**2,om))))))
        for j in range(N):
            z=t*F(2*j+1,2*N)
            x=2+p0+slope*z
            D=add(D,scale(t/(2*N),mul(ln(x/2),Y(z))))
        # Composite midpoint error; |y|<=2/3, |y'|<=1, |y''|<=s/2+3/4,
        # |ln(x/2)|<1, |ln'(x/2)|<=s, |ln''(x/2)|<=s^2.
        second=F(1,2)*(F(2,3)*s*s+2*s+s/2+F(3,4))
        err+=second*t**3/(24*N*N)
        y=grid(Y(t))
    cert=(D[0]-err,D[1]+err)
    assert cert[1]<q('-.00027')
    print("PASS finite-slew log work",show(cert),"midpoint error",float(err),"max slew",float(S),"duration",float(sum(t for _,_,t in stages)))
    print("Terminal added-mode state y",show(y),"not equal to zero: zero differential drive/effort afterward relaxes it without changing modeled D.")

def gap():
    k=F(3,4);m1=ln(F(3,2));m2=ln(2);c=add(point(1),div(m1,m2))
    d=scale(1/k,lnI(div(point(2),c)))
    assert q('.3101152')<d[0]<=d[1]<q('.3101153')
    print("PASS uniform gap threshold",show(d))

if __name__=='__main__':
    gate();singleton();slew();gap()
