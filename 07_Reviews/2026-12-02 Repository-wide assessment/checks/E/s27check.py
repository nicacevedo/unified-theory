import numpy as np, itertools
rng=np.random.default_rng(7)
def esym_tail(a,k):
    e=np.zeros(len(a)+1); e[0]=1
    for ai in a: e[1:]=e[1:]+ai*e[:-1]
    return e[k+1:].sum()
worst=0
for trial in range(300):
    n=rng.integers(2,5); k=rng.integers(1,n); nx=2; nz=rng.integers(2,4); nv=rng.integers(2,4)
    shape=(nx,)+(nz,)*n
    B=rng.random(shape)+0.5; B/=B.sum()
    # perturbation orthogonal to all <=k reader marginals (with x): products over subsets S with |S|>k
    D=np.zeros(shape)
    for S in itertools.chain.from_iterable(itertools.combinations(range(n),s) for s in range(k+1,n+1)):
        term=rng.standard_normal(nx)
        for j in range(n):
            if j in S:
                h=rng.standard_normal(nz); h-=h.mean()
            else: h=np.ones(nz)
            term=np.multiply.outer(term,h)
        D+=term
    t=0.99*B.min()/np.abs(D).max(); A=B+t*D
    assert A.min()>0
    Ks=[];a=[]
    for j in range(n):
        K=rng.random((nz,nv))**3+1e-3; K/=K.sum(1,keepdims=True); Ks.append(K)
        pi=B.sum(axis=tuple(i for i in range(n+1) if i!=j+1)); q=pi@K
        Mx=np.sqrt(pi)[:,None]*K/np.sqrt(q)[None,:]
        Uu,s,Vt=np.linalg.svd(Mx)
        # phi_i = Uu[:,i]/sqrt(pi)
        aj=sum(s[i]**2*np.max(np.abs(Uu[:,i]/np.sqrt(pi)))**2 for i in range(1,len(s)))
        a.append(aj)
    def push(P):
        out=P
        for j in range(n): out=np.tensordot(out,Ks[j],axes=([1],[0]))
        return out
    tv=0.5*np.abs(push(A)-push(B)).sum(); bd=np.sqrt(esym_tail(a,k))
    worst=max(worst,tv/bd)
print('max TV/bound',worst)
