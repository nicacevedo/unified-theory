"""Certified resource comparison for four-state thermal hold/toggle gates.
Exact rational uniformization with explicit row-L1 error; no physical experiment.
"""
from fractions import Fraction as F
from math import factorial, log
import sympy as sp

GRID=10**100; DEG=80

def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def mm(A,B): return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def rounded(P):
    out=[]
    for row in P:
        assert min(row)>=0 and sum(row)==1
        r=[F((a*GRID).__floor__(),GRID) for a in row[:-1]]
        out.append(r+[1-sum(r)])
    return out

def semigroup(Q,t):
    n=len(Q); lam=max(-Q[i][i] for i in range(n))
    if not lam: return eye(n),F(0)
    R=[[F(i==j)+Q[i][j]/lam for j in range(n)] for i in range(n)]
    assert all(min(r)>=0 and sum(r)==1 for r in R)
    u=lam*t; s=0
    while u>1: u/=2; s+=1
    term=eye(n); P=eye(n); weight=F(1); total=F(1)
    for k in range(1,DEG+1):
        term=rounded(mm(term,R)); weight*=u/k; total+=weight
        P=[[v+weight*z for v,z in zip(row,rr)] for row,rr in zip(P,term)]
    P=rounded([[v/total for v in row] for row in P])
    tail=F(1,factorial(DEG+1))/(1-F(1,DEG+2)); rounding=F(2*(n-1),GRID)
    error=2*tail+(DEG+1)*rounding
    for _ in range(s): P=rounded(mm(P,P)); error=2*error+rounding
    return P,error

def design(d,T,mode,L):
    if mode=='original':
        w=[F(1),F(1),d**6,d**2]; ac,ab,cs,sb=d**4,d**5,d**3,d**2
        fp=fm=d**-8
    else:
        if mode=='amplitude': w=[F(1),F(1),d**3/(4*T*T),d/T]; ac,ab,cs,sb=d/T,d*d/T,d*d/T,d/T
        elif mode=='kinetic': w=[F(1),F(1),d*d/(4*T*T),d/T]; ac,ab,cs,sb=d*d/(T*T),d**3/(T*T),d/T,d/T
        else: raise ValueError(mode)
        fp=4*L*T/(d*ac); fm=4*L*T/(d*ab)
    C=[[F(0)]*4 for _ in w]
    for i,j,v in [(0,2,ac),(0,1,ab),(2,3,cs),(3,1,sb)]: C[i][j]=C[j][i]=v
    return w,C,fp,fm

def generator(w,C,h,loaded):
    m=2 if loaded else 1; n=4*m
    fac=[h*(2 if r==1 else 1) if i==0 else F(1) for i in range(4) for r in range(m)]
    Q=[[F(0)]*n for _ in range(n)]
    for i in range(4):
        for r in range(m):
            for j in range(4):
                for s in range(m):
                    q=C[i][j]/w[i] if i!=j and r==s else F(1) if i==j and r!=s else F(0)
                    Q[m*i+r][m*j+s]=q*fac[m*i+r]/fac[m*j+s]
    for i in range(n): Q[i][i]=-sum(Q[i])
    eq=[w[i//m]/fac[i]**2 for i in range(n)]
    assert all(eq[i]*Q[i][j]==eq[j]*Q[j][i] for i in range(n) for j in range(n))
    return Q

def reward_data(Q,eq,reward):
    # Q g = r - pi(r); fix g_last=0. All quantities rational.
    n=len(Q); avg=sum(x*y for x,y in zip(eq,reward))/sum(eq)
    g=list(sp.Matrix([r[:-1] for r in Q[:-1]]).inv()*sp.Matrix([r-avg for r in reward[:-1]]))+[0]
    g=[F(v) for v in g]
    assert all(sum(a*b for a,b in zip(row,g))==r-avg for row,r in zip(Q,reward))
    return avg,g

def tv(p,q):return sum(abs(x-y) for x,y in zip(p,q))/2

def analytic(d,T,mode,L,w,C,fp,fm):
    # T >= log(1/d) for the listed rational inputs; exp(-T) <= d.
    ac,ab=C[0][2],C[0][1]; ka=ac+ab; ca=ac/w[2]; bs=C[1][3]; sc=C[3][2]/w[3]; sb=C[3][1]/w[3]; c_s=C[2][3]/w[2]; m=w[2]+w[3]
    # First two races, protected storage, final recovery, stay in b.
    stage3=2*d if mode=='amplitude' else (F(5,4)+L)*d
    ea=d+2*d*d+(L*ca/fp)/c_s+2*d*(sc+sb)+stage3+T*(bs+L*ab)
    eb=d*(bs+L*ab/fp)+d*d/(4*T*T)+d**4+d*L*ka/fm+T*L*ka
    hold=2*m+(T+2*d)*max(L*ka,bs+L*ab)
    return max(ea+m,eb+m),hold

def run(d,T,mode,loaded):
    L=F(2 if loaded else 1); m=2 if loaded else 1; H=T+2*d
    w,C,fp,fm=design(d,T,mode,L)
    mu=[[F(1),F(0),F(0),F(0)],[F(0),w[1]/sum(w[1:]),w[2]/sum(w[1:]),w[3]/sum(w[1:])]]
    P=eye(4*m); err=F(0); prefix=[]; peak=F(0); rewards=[]
    for h,t in [(fp,d),(1/fm,d),(F(1),F(T))]:
        Q=generator(w,C,h,loaded); peak=max(peak,max(-Q[i][i] for i in range(4*m)))
        fac=[h*(2 if r==1 else 1) if i==0 else F(1) for i in range(4) for r in range(m)]
        eq=[w[i//m]/fac[i]**2 for i in range(4*m)]
        reward=[sum(Q[i][j] for j in range(4*m) if (i<m)!=(j<m)) for i in range(4*m)]
        avg,g=reward_data(Q,eq,reward); before=P; before_err=err
        E,e=semigroup(Q,t); P=mm(P,E);err+=e;prefix.append(P)
        rewards.append((t,avg,g,before,P,before_err,err))
    PH,eh=semigroup(generator(w,C,F(1),loaded),H)
    logic=reuse=hold=F(0); work=[]; counts=[]; count_errors=[]; finals=[]
    Mp,Mm=2*log(float(fp)),2*log(float(fm))
    for z in range(2):
        for r in range(m):
            ini=[p*F(k==r) for p in mu[z] for k in range(m)]
            def reset(v,target):
                rho=[sum(v[k::m]) for k in range(m)]
                return tv(v,[p*s for p in target for s in rho])
            v=mm([ini],P)[0];finals.append(v)
            act=F(0);ae=F(0)
            for dt,avg,g,P0,P1,e0,e1 in rewards:
                diff=[x-y for x,y in zip(mm([ini],P1)[0],mm([ini],P0)[0])]
                act+=dt*avg+sum(x*y for x,y in zip(diff,g))
                ae+=(e0+e1)*(max(g)-min(g))/2
            counts.append(act);count_errors.append(ae)
            pa=sum(v[:m]);logic=max(logic,pa if z==0 else 1-pa)
            reuse=max(reuse,reset(v,mu[1-z]));hold=max(hold,reset(mm([ini],PH)[0],mu[z]))
            p1=sum(mm([ini],prefix[0])[0][:m]);p2=sum(mm([ini],prefix[1])[0][:m]);work.append(Mp*float(sum(ini[:m])-p1)+Mm*float(p2-p1))
    if mode!='original':
        b,hb=analytic(d,T,mode,L,w,C,fp,fm)
        assert reuse+err<=b and hold+eh<=hb
        assert b<=(8+2*L)*d and hb<=(2+2*L)*d
        assert peak<=(20*L*L*T**3/d**(5 if mode=='amplitude' else 4))
    else: b=hb=F(0)
    assert max(err,eh)<F(1,10**30)
    activity=float(sum(counts)/len(counts)); aerr=float(sum(count_errors)/len(counts))
    assert min(counts)>0 and aerr<1e-20
    if not loaded:
        init=[(a+b)/2 for a,b in zip(*mu)];final=[(a+b)/2 for a,b in zip(*finals)];pi=[x/sum(w) for x in w]
        def kl(p,q):return sum(float(x)*log(float(x/y)) for x,y in zip(p,q) if x)
        ep=sum(work)/len(work)-kl(final,pi)+kl(init,pi)
        e=float(logic); D=1-e; ent=-e*log(e)-(1-e)*log(1-e)
        speed_bound=max(0,D*log((activity+D)/(activity-D))-ent)
        assert ep+1e-8>=speed_bound
        print(f'  activity={activity:.10g} EP={ep:.8g} speed_bound={speed_bound:.8g} activity_uncertainty<={aerr:.3g}',flush=True)
    else: print(f'  activity={activity:.10g} activity_uncertainty<={aerr:.3g}',flush=True)
    print(f'{mode:9} loaded={loaded!s:5} d={float(d):.3g} H={float(H):.4g} logical={float(logic):.10g} reuse={float(reuse):.10g} hold={float(hold):.10g} M={max(Mp,Mm):.6g} Espan={log(float(max(w)/min(w))):.6g} meanW={sum(work)/len(work):.6g} peakH={float(peak*H):.8g} bound={float(b):.8g} hold_bound={float(hb):.8g} TV_uncertainty<={float(max(err,eh)):.3g}',flush=True)

if __name__=='__main__':
    for d,T in [(F(1,10),3),(F(1,100),5),(F(1,1000),7)]:
        for mode in ['original','amplitude','kinetic']:run(d,F(T),mode,False)
    for mode in ['amplitude','kinetic']:run(F(1,1000),F(7),mode,True)
    print('PASS all rational probability certificates and resource-bound checks')
