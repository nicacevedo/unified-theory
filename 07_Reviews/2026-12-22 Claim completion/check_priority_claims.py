#!/usr/bin/env python3
"""Separate 2026-12-22 audit. Exact rational probability/log enclosures.

Requires SymPy only for stationary solves and symbolic check; no historical
scripts imported. The finite toggle point was found numerically and rounded;
this script verifies the *rounded rational model*, not optimizer accuracy.
"""
from fractions import Fraction as F
from math import factorial
import random
import sympy as sp


def q(x): return F(str(x))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def scale(c,a): return (min(c*a[0],c*a[1]),max(c*a[0],c*a[1]))
def mul(a,b):
    t=[x*y for x in a for y in b];return min(t),max(t)
def point(x): return (F(x),F(x))
def show(a): return '[%.15g, %.15g]' % tuple(float(x) for x in a)

# log interval via range reduction and positive atanh series, exact Fractions

def ln_small(x,n=50):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    s=2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
    e=2*z**(2*n+1)/(F(2*n+1)*(1-z*z))
    return s,s+e
LN2=ln_small(F(2))
def ln(x):
    x=F(x); assert x>0
    if x<1:return scale(-1,ln(1/x))
    k=0
    while x>2:x/=2;k+=1
    return add(ln_small(x),scale(F(k),LN2))

# exact-matrix stochastic uniformization with rational rounding
GRID=10**65; NTERMS=80

def eye(n):return [[F(i==j) for j in range(n)]for i in range(n)]
def mm(a,b):return [[sum((v*b[k][j] for k,v in enumerate(row)),F(0)) for j in range(len(b[0]))]for row in a]
def mv(a,b):return mm([a],b)[0]
def round_stochastic(a):
    n=len(a[0]);out=[]
    for row in a:
        assert sum(row)==1 and min(row)>=0
        r=[F((v*GRID).__floor__(),GRID) for v in row[:-1]]
        out.append(r+[1-sum(r)])
    return out,F(2*(n-1),GRID)
def generator(w,edges,mult=F(1)):
    n=len(w); Q=[[F(0) for _ in range(n)] for _ in range(n)]
    for (i,j),c in edges.items():
        a,b=c/w[i],c/w[j]
        if i==0:a*=mult;b/=mult
        elif j==0:a/=mult;b*=mult
        Q[i][j]=a;Q[j][i]=b
    for i in range(n):Q[i][i]=-sum(Q[i])
    return Q

def exp_cert(Q,t):
    n=len(Q);assert all(sum(row)==0 for row in Q)
    K=max(-Q[i][i] for i in range(n));
    if K==0:return eye(n),F(0)
    R=[[F(i==j)+Q[i][j]/K for j in range(n)]for i in range(n)]
    assert all(min(row)>=0 and sum(row)==1 for row in R)
    u=t*K;s=0
    while u>1:u/=2;s+=1
    term=eye(n);p=F(1);S=[row.copy() for row in term];total=p
    rounding=F(2*(n-1),GRID)
    for k in range(1,NTERMS+1):
        term,_=round_stochastic(mm(term,R));p*=u/k;total+=p
        for i in range(n):
            for j in range(n):S[i][j]+=p*term[i][j]
    P,rounding=round_stochastic([[v/total for v in row]for row in S]);
    # row-L1 conditional Poisson truncation (tail <= geometric series),
    # rounding at every term contributes <= NTERMS*rounding, plus final rounding.
    err=2*F(1,factorial(NTERMS+1))/ (1-F(1,NTERMS+2)) +(NTERMS+1)*rounding
    for _ in range(s):
        P,_=round_stochastic(mm(P,P));err=2*err+rounding
    return P,err

def tv(a,b):return sum(abs(x-y) for x,y in zip(a,b))/2

def hold_path_fail(Q,t,mu,z):
    # add absorbing failure state for exiting the initial logical block
    n=len(Q); block=[i for i in range(n) if (i==0)==(z==0)]
    R=[[F(0)]*(len(block)+1) for i in range(len(block)+1)]
    for ii,i in enumerate(block):
        for jj,j in enumerate(block):R[ii][jj]=Q[i][j]
        R[ii][-1]=-sum(R[ii])
    initial=[mu[i] for i in block]+[F(0)]
    P,err=exp_cert(R,t);p=mv(initial,P)[-1]
    return p,err/2

def cert_toggle(name,w,hold_edges,stages):
    n=len(w);muA=[F(1)]+[F(0)]*(n-1);muB=[F(0)]+[x/sum(w[1:]) for x in w[1:]]
    init=[muA,muB];Q0=generator(w,hold_edges);H=sum(t for _,_,t in stages)
    assert H==1
    P=eye(n);err=F(0);prob=[init];err_by=[F(0)];rates=[Q0];fields=[]
    for edges,m,t in stages:
        Q=generator(w,edges,m);rates.append(Q)
        # detailed balance under the actual field V_A=2 ln(m)
        ww=[w[0]/m**2]+w[1:]
        assert all(ww[i]*Q[i][j]==ww[j]*Q[j][i] for i in range(n) for j in range(n))
        A,e=exp_cert(Q,t);P,e_round=round_stochastic(mm(P,A));err+=e+e_round
        prob.append([mv(a,P) for a in init]);err_by.append(err/2);fields.append(scale(F(2),ln(m)))
    reuse=max(tv(prob[-1][z],init[1-z]) for z in [0,1]);logical=max(prob[-1][0][0],1-prob[-1][1][0]);
    holdP,eh=exp_cert(Q0,H);hold_reset=max(tv(mv(a,holdP),a) for a in init)
    path=[hold_path_fail(Q0,H,a,z) for z,a in enumerate(init)]
    hp=max(v+e for v,e in path)
    # switch work integral; final field zero; log enclosures and prob intervals.
    works=[];zero=point(0);allfields=[zero]+fields+[zero]
    for z in [0,1]:
        work=zero
        for j in range(len(stages)+1):
            change=add(allfields[j+1],scale(-1,allfields[j])); v=prob[j][z][0];e=err_by[j]
            work=add(work,mul(change,(max(0,v-e),min(1,v+e))))
        works.append(work)
    peak=max(-Q[i][i] for Q in rates for i in range(n))
    span=ln(max(w)/min(w));field_max=max(max(abs(l),abs(h)) for l,h in fields)
    eps=q('.005')
    assert reuse+err/2<eps and logical+err/2<eps and hold_reset+eh/2<eps and hp<eps
    meanwork=scale(F(1,2),add(*works))
    print(f'{name}: K*T={float(peak):.12g}, reuse<={float(reuse+err/2):.12g}, logical<={float(logical+err/2):.12g}, hold_reset<={float(hold_reset+eh/2):.12g}, hold_path<={float(hp):.12g}')
    print('  field_max upper',float(field_max),'base span',show(span),'fair mean modeled field work',show(meanwork),'conditional works',*[show(v) for v in works],'endpoint TV numerical err <=',float(err/2))
    # Certificate tags and frozen upper bounds, beyond displayed rounding
    if name=='fixed_reactivity_4':
        assert peak<q('1.1e14') and field_max<60 and span[1]<15 and meanwork[1]<55 and max(v[1] for v in works)<60
        assert reuse+err/2<q('.0049') and hp<q('.00001')
    else:
        assert peak<q('1.3e3') and field_max<12 and span[1]<6 and meanwork[1]<13
    return peak, reuse+err/2, hp

def toggle_checks():
    wc=q('0.000000765368'); ws=q('0.00424388');w=[F(1),1-wc-ws,wc,ws]
    E={(0,2):q('.00000885088'),(0,1):q('.00000000841768'),(2,3):q('.0671997'),(3,1):q('.0391319')}
    t1=q('.00011173112');t2=q('.00009648110');fp=q('41149059000');fm=q('9422790500000')
    k4,*_=cert_toggle('fixed_reactivity_4',w,E,[(E,fp,t1),(E,1/fm,t2),(E,F(1),1-t1-t2)])
    # inherited 3-state type, with a unit deadline by scaling all conductances by 3
    # Costs of independent edge gates NOT modeled. Fair workload; conditional equilibrium encoding.
    d=F(1,20); w3=[F(1),F(1),d*d];links=[(0,1),(0,2),(1,2)];E3={e:3*d**8 for e in links}
    stages=[]
    for edge,m in [((0,2),1/d**2),((0,1),d**2),((1,2),F(1))]:
        e=E3.copy();e[edge]=F(3);stages.append((e,m,F(1,3)))
    cert_toggle('independently_gated_3',w3,E3,stages)
    assert q('3.8426976e16')/k4>349
    print('PASS finite rounded four-state certificate; >349x lower K*T than reported kinetic example at common .005 tolerances; no global optimum or hardware cost ranking.')


def symbolic_three_state():
    p,p1,p2,k1,k2,a,b,c,l12,l21,x,w=sp.symbols('p p1 p2 k1 k2 alpha beta gamma l12 l21 x w',positive=True)
    s=p1+p2; y1=(-p*x+p2*w)/s;y2=(-p*x-p1*w)/s
    dx=-a*(p1*k1+p2*k2)*x/p+b*(p1*k1*y1+p2*k2*y2)/p
    dw=-c*(l12+l21)*w+a*(k1-k2)*x-b*(k1*y1-k2*y2)
    expectdx=-(a*(p1*k1+p2*k2)/p+b*(p1*k1+p2*k2)/s)*x+b*p1*p2*(k1-k2)/(p*s)*w
    expectdw=(k1-k2)*(a+b*p/s)*x-(c*(l12+l21)+b*(p2*k1+p1*k2)/s)*w
    assert sp.simplify(dx-expectdx)==0 and sp.simplify(dw-expectdw)==0
    print('PASS symbolic three-state common-multiplier signed-density reduction; positivity proof in report.')

# alternating e^-x bounds for 0<=x<=1

def em(x,n=40):
    assert 0<=x<=1 and n%2==0
    s=sum(((-x)**j/F(factorial(j)) for j in range(n+1)),F(0))
    return s-x**(n+1)/factorial(n+1),s

def effort_checks():
    C,G,g,h=F(4),F(2),F(1),F(1,10);k=(G+g)/C;z=k*h
    e=em(z);one_minus=add(point(1),scale(-1,e))
    J=scale(G*G/C,add(point(h/k),scale(-1/k**2,one_minus)))
    K=scale(G*G/C/k**2,mul(one_minus,one_minus))
    m1=ln(F(3,2));m2=ln(F(2))
    D=scale(F(1,4),add(mul(add(m1,m2),J),scale(-1,mul(m2,K))))
    assert q('-.000269')<D[0]<=D[1]<q('-.000268')
    # With zero differential drive in a gap, first pulse memory decays exponentially.
    # At gap=.1, still negative; gap=.3 positive. Exact signs via same enclosures.
    for gap,negative in [(F(1,10),True),(F(3,10),False)]:
        dgap=scale(F(1,4),add(mul(add(m1,m2),J),scale(-1,mul(mul(m2,K),em(k*gap)))))
        assert (dgap[1]<0 if negative else dgap[0]>0)
        print('gap',float(gap),'D',show(dgap))
    # Lipschitz smoothing, including start/end reference: integral input perturbation <=2 ell,
    # physical [1,3] box -> M_x<=1, M_f<=1, L_f<=1.
    ell=F(1,100000);bound=G*G/(G+g)*2*(2*ell)
    assert D[1]+bound<q('-.00021')
    print('PASS exact nonlinear-work sign',show(D),'finite-slew witness upper',float(D[1]+bound),'max slope',float(F(2)/ell))

# Full stationary law, independently assembled in order (Y,Z,M), exact SymPy solve.

def stationary(f,eta,W,r=F(1)):
    n=len(W[0]);states=[(y,z,i) for y in [-1,1] for z in [-1,1] for i in range(n)];index={s:i for i,s in enumerate(states)}
    Q=[[F(0)]*len(states) for _ in states]
    def edge(i,t,v): Q[i][index[t]]+=v
    for k,(y,z,i) in enumerate(states):
        edge(k,(-y,z,i),r/2);edge(k,(y,-z,i),f*(1-eta*y*z)/2)
        for j in range(n):
            if j!=i:edge(k,(y,z,j),W[int(z==1)][i][j])
        Q[k][k]=-sum(Q[k])
    T=sp.Matrix(Q).T;T[-1,:]=sp.ones(1,len(states));target=sp.zeros(len(states),1);target[-1]=1
    sol=T.inv()*target; p=[F(int(v.p),int(v.q)) for v in sol]
    assert min(p)>0 and sum(p)==1 and all(sum(p[i]*Q[i][j] for i in range(len(p)))==0 for j in range(len(p)))
    return states,p

def entropy_interval(states,p,W):
    n=len(W[0]);a=[[F(0)]*n for _ in [0,1]];b=[[F(0)]*n for _ in [0,1]]
    for (y,z,i),v in zip(states,p):a[int(z==1)][i]+=v;b[int(z==1)][i]+=y*v
    heat=point(0)
    for z in [0,1]:
        for i in range(n):
            for j in range(i+1,n):
                u,v=W[z][i][j],W[z][j][i]
                if u==v==0:continue
                assert u>0 and v>0
                heat=add(heat,scale(a[z][i]*u-a[z][j]*v,ln(u/v)))
    return a,b,heat

def rare_checks():
    rng=random.Random(406);ratios=[0.,0.];N=0
    for n in [2,3,4]:
        for j in range(8):
            f=F(1,10**(5+j%4));eta=F(1) if j%2==0 else F(3,5)
            W=[]
            for z in [0,1]:
                w=[[F(0)]*n for _ in range(n)]
                for i in range(n):
                    for k in range(n):
                        if i!=k:w[i][k]=F(rng.randint(1,7))*F(10)**rng.randint(-7,8)
                W.append(w)
            st,p=stationary(f,eta,W);a,b,heat=entropy_interval(st,p,W)
            pm=[a[0][i]+a[1][i] for i in range(n)];c=[b[0][i]+b[1][i] for i in range(n)]
            CM=sum(c[i]**2/pm[i] for i in range(n));CJ=sum(b[z][i]**2/a[z][i] for z in [0,1] for i in range(n));
            assert heat[0]>=0 and CM<=CJ and sum(abs(v) for row in b for v in row)<=eta*f
            if n==2:
                assert all(abs(c[i])<=pm[i]*eta*f*(1+f) for i in range(n));ratios[0]=max(ratios[0],float(CM/(eta*f*(1+f))**2))
            L=ln(1/f);rhs=eta*(7*f+4*heat[0]);assert CJ*L[1]<=rhs
            ratios[1]=max(ratios[1],float(CJ*L[1]/rhs));N+=1
    # S9 source model, check leading exact rational marginal and bias, logs by interval.
    for eta in [F(1),F(3,5)]:
        f=F(1,10**8);u,d,a0=F(7),F(3),F(1,100);e=a0*f
        W=[[[F(0),e*d,e*u],[d,F(0),F(0)],[u,F(0),F(0)]],[[F(0),u,F(0)],[e*u,F(0),d],[F(0),e*d,F(0)]]]
        st,p=stationary(f,eta,W);a,b,heat=entropy_interval(st,p,W)
        pmB=(a[0][1]+a[1][1])/f; cB=(b[0][1]+b[1][1])/f
        pm_limit=F(1,4)/d+a0;c_limit=eta*u/(4*(1+u)*(1+d))
        assert abs(pmB-pm_limit)<q('1e-6') and abs(cB-c_limit)<q('1e-6')
        loge=ln(1/e);ratio=(heat[0]/(f*loge[1]),heat[1]/(f*loge[0]));assert ratio[0]>q('.74999') and ratio[1]<q('.75001')
        print('S9 independent perturbation check eta=',float(eta),'p_B/f=',float(pmB),'c_B/f=',float(cB),'P_m/(f log(1/e))=',show(ratio))
    print(f'PASS {N} independent full-generator rational models, extreme reciprocal rates; max ratios RO1, RO2 {ratios}; all logs interval enclosed.')

def gate_contrast_checks():
    rng=random.Random(204)
    w=[F(1),F(2,3),F(1,3)]; E={(0,1):F(1,7),(0,2):F(1,9),(1,2):F(1,4)}
    for _ in range(12):
        P=eye(3); P0=eye(3); ep=F(0); e0=F(0); D=F(0); K=F(0); R=F(1)
        for j in range(3):
            g1,g2,m=[F(rng.randint(1,8),rng.randint(1,8)) for k in range(3)]
            g=min(g1,g2); R=max(R,g1/g2,g2/g1)
            Q=generator(w,{(0,1):E[0,1]*g1,(0,2):E[0,2]*g2,(1,2):E[1,2]},m)
            Q0=generator(w,{(0,1):E[0,1]*g,(0,2):E[0,2]*g,(1,2):E[1,2]},m)
            D+=max(Q0[i][i]-Q[i][i] for i in range(3))/3
            K=max(K,max(-Q[i][i] for i in range(3)))
            A,e=exp_cert(Q,F(1,3)); P=mm(P,A); ep+=e
            A,e=exp_cert(Q0,F(1,3)); P0=mm(P0,A); e0+=e
        def fail(P): return (P[0][0]+1-F(2,3)*P[1][0]-F(1,3)*P[2][0])/2
        assert fail(P0)-e0/2>=F(1,2)
        low=fail(P)-ep/2
        assert D<=K*(1-1/R) and low>0
        assert low>=F(1,2) or D>=ln(1/(2*low))[1]
    print('PASS 12 rational independent-gate schedules: path-domination contrast bound and common-gate comparison.')

if __name__=='__main__':
    symbolic_three_state();toggle_checks();effort_checks();rare_checks();gate_contrast_checks()
