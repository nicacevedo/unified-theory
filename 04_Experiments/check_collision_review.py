"""Checks of stationary convex-score and classical collision entropy balances.
Exact rational stationary laws; logarithms/entropy balances floating point.
Not a formal proof or an independent referee.
"""
import random, math, itertools as it
import sympy as S
R=S.Rational
random.seed(41)

def gen(A):
    return A-S.diag(*[sum(A[i,:]) for i in range(A.rows)])

def stationary(Q):
    A=Q.T.copy(); A[-1,:]=S.ones(1,Q.rows); v=S.zeros(Q.rows,1);v[-1]=1
    U=A.inv()*v
    assert U.T*Q==S.zeros(1,Q.rows) and min(U)>0 and sum(U)==1
    return U

def joint(W,Kp,Km,r,f):
    n=W.rows; Q=S.diag(W+f*(Kp-S.eye(n)),W+f*(Km-S.eye(n)))
    for i in range(n):
        Q[i,i]-=r/2;Q[i+n,i+n]-=r/2;Q[i,i+n]=r/2;Q[i+n,i]=r/2
    return stationary(Q)

def rand_gen(n):
    return gen(S.Matrix(n,n,lambda i,j:R(random.randint(1,9),random.randint(1,9)) if i!=j else 0))

ncheck=0
for n in range(2,6):
    for z in range(12):
        W=rand_gen(n); K=[]
        for _ in range(2):
            L=rand_gen(n);K.append(S.eye(n)+L/(2*max(-L[i,i] for i in range(n))))
        r=R(random.randint(1,5),random.randint(1,5)); f=R(1,10**(z%4));eta=R(z%5+1,5)
        Kp=((1+eta)*K[0]+(1-eta)*K[1])/2;Km=((1-eta)*K[0]+(1+eta)*K[1])/2
        U=joint(W,Kp,Km,r,f);p=[U[i]+U[n+i] for i in range(n)];m=[(U[i]-U[n+i])/p[i] for i in range(n)]
        C=sum(p[i]*m[i]**2 for i in range(n)); gain=sum(p[i]*eta**2*(1-m[i]**2)**2/(1-eta**2*m[i]**2) for i in range(n))
        assert 2*r*C<=f*gain<=f*eta**2*(1-C)
        for t in [R(0),R(1,10),R(1,2),R(9,10),*m]:
            loss=r*sum(p[i]*m[i] for i in range(n) if m[i]>t)
            old=sum(p[i]*max(m[i]-t,0) for i in range(n)); new=0
            for i in range(n):
                for o in [-1,1]:
                    w=(1+o*eta*m[i])/2;post=(m[i]+o*eta)/(1+o*eta*m[i]);new+=p[i]*w*max(post-t,0)
            assert loss<=f*(new-old)
        ncheck+=1
print(ncheck,'exact stationary convex-score checks passed')

def H(p):return -sum(float(x)*math.log(float(x)) for x in p if x)
def D(p,q):return sum(float(x)*math.log(float(x/y)) for x,y in zip(p,q) if x)

# Collision laws from actual permutations of memory x a finite incoming unit.
for n,j in it.product((2,3,4),range(8)):
    a=3; r=R(1);f=R(1,10**(j%4)); W=rand_gen(n)
    # Fixed memory and ancilla energies in units kBT; arbitrary background drive.
    em=list(range(n)); eu=list(range(a)); O=S.Matrix([[R(3,4),R(1,4)],[R(1,5),R(4,5)]])
    K=[]; perms=[]; units=[]
    for o in range(2):
        perm=list(range(n*a));random.shuffle(perm);perms.append(perm)
        v=[R(random.randint(1,5)) for _ in range(a)];v=[u/sum(v) for u in v];units.append(v)
        K0=S.zeros(n)
        for i,l in it.product(range(n),range(a)):
            k,b=divmod(perm[i*a+l],a);K0[i,k]+=v[l]
        K.append(K0)
    Kp=O[0,0]*K[0]+O[0,1]*K[1];Km=O[1,0]*K[0]+O[1,1]*K[1]
    U=joint(W,Kp,Km,r,f); q=[2*U[:n,:].T,2*U[n:,:].T]; p=(q[0]+q[1])/2
    J=[q[0]*Kp/2,q[1]*Km/2]; u=J[0]+J[1]; Jflat=list(J[0])+list(J[1]);
    dpulse=du_entropy=klavg=miavg=0.; work_collision=de_units=R(0)
    for y,o in it.product(range(2),repeat=2):
        w=O[y,o]/2; v=units[o]; perm=perms[o]; post=S.zeros(n,a)
        for i,l in it.product(range(n),range(a)):
            k,b=divmod(perm[i*a+l],a);post[k,b]+=q[y][i]*v[l]
        m2=post*S.ones(a,1);a2=post.T*S.ones(n,1)
        assert m2.T==q[y]*K[o]
        dpulse+=float(w)*(H(m2)-H(q[y])+D(m2,q[y]));du_entropy+=float(w)*(H(a2)-H(v))
        klavg+=float(w)*D(m2,q[y]);miavg+=float(w)*(H(m2)+H(a2)-H(list(post)))
        deM=sum(em[i]*(m2[i]-q[y][i]) for i in range(n));deU=sum(eu[l]*(a2[l]-v[l]) for l in range(a))
        work_collision+=w*(deM+deU);de_units+=w*deU
    heat=0.;drive=0.
    for i,k in it.permutations(range(n),2):
        h=math.log(float(W[i,k]/W[k,i]));flow=float(p[i]*W[i,k]);heat+=flow*h;drive+=flow*(em[k]-em[i]+h)
    ell=-sum(float(r*(U[n+i]-U[i])/2)*math.log(float(U[i]/U[n+i])) for i in range(n))
    dsW=-sum(float((q[y]*W)[i]/2)*math.log(float(q[y][i])) for y,i in it.product(range(2),range(n)))
    sigmaW=dsW+heat; P=drive+float(f*(work_collision-de_units))+float(f)*du_entropy
    assert abs(ell+dsW+float(f)*dpulse)<1e-9
    assert abs(P-(ell+sigmaW+float(f)*(klavg+miavg)))<1e-9
    assert P+1e-10>=float(f)*klavg>=float(f)*D(Jflat,list(U))-1e-10
    assert D(Jflat,list(U))+1e-10>=D(u,p)
print('24 collision-permutation stationary models passed; entropy and energy logs numerical')
