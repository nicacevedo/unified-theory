import numpy as np, scipy.optimize as so
rng=np.random.default_rng(7)
def stat(G):
    n=G.shape[0]; M=np.vstack([G.T,np.ones(n)]); b=np.zeros(n+1); b[-1]=1
    return np.linalg.lstsq(M,b,rcond=None)[0]
# (a) product-transport passive attainment of K8 on random nonreversible Q
maxerr=0
for t in range(300):
    d=rng.integers(2,5); n=rng.integers(2,6)
    Q=np.exp(rng.normal(0,1,(d,d))); np.fill_diagonal(Q,0); np.fill_diagonal(Q,-Q.sum(1))
    pi=stat(Q)
    # random ensemble with mean pi: random weights w_i, posteriors p_i ; adjust via mixing
    Pk=rng.dirichlet(np.ones(d),n); w=rng.dirichlet(np.ones(n))
    # force mean pi: U = w_i p_i(x); rescale rows: U[x,i] *= pi[x]/sum_i U[x,i] -> then columns renormalize (Sinkhorn-like)
    U=(w[:,None]*Pk).T
    for _ in range(500):
        U*=(pi/U.sum(1))[:,None]
    dd=Q.T@U; V=abs(dd).sum(); A=V/2*rng.uniform(1.05,5)
    z=V/(2*A); L=np.arctanh(z)
    E=-np.log(U)+L*np.sign(dd)
    N=d*n; G=np.zeros((N,N)); idx=lambda x,i:x*n+i
    for x in range(d):
        for y in range(d):
            if x!=y:
                for i in range(n): G[idx(x,i),idx(y,i)]=Q[x,y]
        S=dd[x][dd[x]>0].sum()
        for i in range(n):
            for j in range(n):
                if dd[x,i]>0 and dd[x,j]<0:
                    jc=dd[x,i]*(-dd[x,j])/S
                    f=(jc/z+jc)/2; g=(jc/z-jc)/2
                    G[idx(x,i),idx(x,j)]+=f/U[x,i]; G[idx(x,j),idx(x,i)]+=g/U[x,j]
                    # detailed balance check vs energies
                    lr=np.log((f/U[x,i])/(g/U[x,j])); assert abs(lr+(E[x,j]-E[x,i]))<1e-9
    np.fill_diagonal(G,-G.sum(1))
    P=stat(G).reshape(d,n)
    err=abs(P-U).max()
    W=sum(P[x,i]*Q[x,y]*(E[y,i]-E[x,i]) for x in range(d) for y in range(d) if x!=y for i in range(n))
    act=sum(P.reshape(-1)[a]*G[a,b] for a in range(N) for b in range(N) if a!=b and a//n==b//n)
    pz=U.sum(0); ell=-np.sum(dd*np.log((U/pz)/pi[:,None]))
    maxerr=max(maxerr,err,abs(W-(ell+V*L)),abs(act-A))
print("K8 passive product-transport attainment max err",maxerr)
# (b) numbers in the notes
r=1.0
def obj(C,v,A): return v*(np.arctanh(C/v)+np.arctanh(r*v/(2*A)))
def Bmin(C,A):
    hi=min(np.sqrt(C),2*A/r)
    res=so.minimize_scalar(lambda v:obj(C,v,A),bounds=(C*(1+1e-12),hi*(1-1e-15)),method='bounded',options={'xatol':1e-14})
    vals=[res.fun]; 
    if np.sqrt(C)<2*A/r: vals.append(obj(C,np.sqrt(C),A))
    return min(vals)
A=0.4375; b=0.0625**.5*(np.arctanh(.25)+np.arctanh(.25/(2*A)))
print("b direct bit",b)
C=so.brentq(lambda c:Bmin(c,A)-b,1e-6,0.2); print("C* gated",C)
F=lambda c: np.sqrt(c)*np.arctanh(np.sqrt(c))
print("F^-1(b)",so.brentq(lambda c:F(c)-b,1e-9,0.99))
print("K2-simple root",so.brentq(lambda c:F(c)+c*np.arctanh(c/(2*A))-b,1e-9,0.5))
print("gated work at C=0.0625",Bmin(0.0625,A))
a=0.25; rhs=a/(1-a*a)-np.arctanh(a)
zc=so.brentq(lambda z:np.arctanh(z)+z/(1-z*z)-rhs,1e-12,0.99); print("A_crit",r*a/(2*zc))
# check gate realization yields b and C: explicit 3-state joint generator
v=so.minimize_scalar(lambda v:obj(C,v,A),bounds=(C*(1+1e-12),min(np.sqrt(C),2*A)*(1-1e-15)),method='bounded').x
p=v*v/C; aa=C/v; z=r*v/(2*A); eta=(aa+z)/(1+aa*z); gam=r*aa/(eta-aa)
# active bit alone
G=np.zeros((4,4)) # states (x,M): x in{-1,1}, M in {-1,1}
st=[(x,M) for x in (-1,1) for M in (-1,1)]
for i,(x,M) in enumerate(st):
    for j,(y,N_) in enumerate(st):
        if y==-x and N_==M: G[i,j]=r/2
        if y==x and N_==-M: G[i,j]=gam*(1-eta*M*x)/2
np.fill_diagonal(G,-G.sum(1)); P=stat(G)
pm=np.array([P[st.index((x,1))] for x in (-1,1)]); m=(pm[1]-pm[0])/pm.sum()
actb=sum(P[i]*G[i,j] for i in range(4) for j in range(4) if i!=j and st[i][0]==st[j][0])
Wb=sum(P[i]*G[i,j]*(-np.arctanh(eta)*st[j][1]*st[j][0]+np.arctanh(eta)*st[i][1]*st[i][0]) for i in range(4) for j in range(4) if st[i][1]==st[j][1] and i!=j)
print("gate: p,a,m,C,act,b:",p,aa,m,p*m*m,p*actb,p*Wb/r," target b",b)
