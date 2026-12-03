import sympy as sp, itertools
r=sp.Integer(1)
S=[-1,1]
states=[(x1,x2,z1,z2) for x1 in S for x2 in S for z1 in S for z2 in S]
idx={s:i for i,s in enumerate(states)}
n=16
kf,kb=sp.Integer(41),sp.Rational(39,5)
Q=sp.zeros(n,n)
dev=[] # device edges (i,j,rate)
for s in states:
    x1,x2,z1,z2=s
    # input flips rate r/2 each
    Q[idx[s],idx[(-x1,x2,z1,z2)]]+=r/2
    Q[idx[s],idx[(x1,-x2,z1,z2)]]+=r/2
    mism=(z1!=x1)+(z2!=x2)
    if mism==1:
        t=(x1,x2,x1,x2); Q[idx[s],idx[t]]+=kf; dev.append((idx[s],idx[t],kf))
    if mism==0:
        for t in [(x1,x2,-z1,z2),(x1,x2,z1,-z2)]:
            Q[idx[s],idx[t]]+=kb; dev.append((idx[s],idx[t],kb))
for i in range(n): Q[i,i]=-sum(Q[i,j] for j in range(n) if j!=i)
pi=sp.symbols('p0:16')
eqs=list(sp.Matrix([pi]).__mul__(Q))+[sum(pi)-1]
sol=sp.solve(eqs,pi,dict=True)[0]
p=[sol[v] for v in pi]
print('stationary',set(p))
for s in states:
    pass
# posterior given z=(1,1)
z=(1,1)
pz=sum(p[idx[(x1,x2)+z]] for x1 in S for x2 in S)
post={ (x1,x2):p[idx[(x1,x2)+z]]/pz for x1 in S for x2 in S}
print('post',post)
a=sum(post[x]*x[0] for x in post)*z[0]; b=sum(post[x]*x[1] for x in post)*z[1]; c=sum(post[x]*x[0]*x[1] for x in post)*z[0]*z[1]
print('a,b,c',a,b,c)
# capacities: E[E(F|Z)^2]
def cap(fn):
    tot=0
    for zz in itertools.product(S,S):
        pzz=sum(p[idx[(x1,x2)+zz]] for x1 in S for x2 in S)
        m=sum(p[idx[(x1,x2)+zz]]*fn(x1,x2) for x1 in S for x2 in S)/pzz
        tot+=pzz*m**2
    return sp.nsimplify(tot)
print('caps',cap(lambda a,b:a),cap(lambda a,b:b),cap(lambda a,b:a*b))
# activity and heat: heat = sum flux * ln(k_ij/k_ji)? For device edges, heat to bath = flux*(E_i-E_j); entropy production of device edges
A=sum(p[i]*k for i,j,k in dev)
print('activity',A, float(A))
# energy E(x,z)=-g 1{x=z}, g=ln(205/39); heat released = E_i-E_j per jump
g=sp.log(sp.Rational(205,39))
E=[-g if (s[0]==s[2] and s[1]==s[3]) else 0 for s in states]
Wheat=sum(p[i]*k*(E[i]-E[j]) for i,j,k in dev)
# check detailed balance energy: kf/kb = exp(E_i - E_j)? from mism1 to match: E_i=0,E_j=-g -> ratio exp(g)
print('rate ratio',kf/kb, sp.Rational(205,39))
# source work: input jump energy change
Wsrc=0
for s in states:
    x1,x2,z1,z2=s
    for t in [(-x1,x2,z1,z2),(x1,-x2,z1,z2)]:
        Wsrc+=p[idx[s]]*r/2*(E[idx[t]]-E[idx[s]])
print('W heat',sp.simplify(Wheat),float(Wheat),' W source',sp.simplify(Wsrc),float(Wsrc))
target=sp.log(5)/2+sp.atanh(sp.Rational(1,40))
print('target',float(target), sp.N(Wheat-target,30))
# Total entropy prod of device edges
sig=sum(p[i]*k*sp.log((p[i]*k)/(p[j]*[kk for (ii,jj,kk) in dev if ii==j and jj==i][0])) for i,j,k in dev)
print('sigmaZ', float(sig), float(sp.atanh(sp.Rational(1,40))))
