import numpy as np, itertools
rng=np.random.default_rng(1)
S=[-1,1]
st=list(itertools.product(S,S,S,S,S)); ix={s:i for i,s in enumerate(st)}
chi=[lambda x1,x2:x1, lambda x1,x2:x2, lambda x1,x2:x1*x2]
def run(g,eta):
    Q=np.zeros((32,32)); act=0
    for s in st:
        x1,x2,m=s[0],s[1],s[2:]
        Q[ix[s],ix[(-x1,x2)+m]]+=.5; Q[ix[s],ix[(x1,-x2)+m]]+=.5
        for i in range(3):
            mm=list(m); mm[i]=-mm[i]
            Q[ix[s],ix[(x1,x2)+tuple(mm)]]+=g[i]*(1-eta[i]*m[i]*chi[i](x1,x2))/2
    np.fill_diagonal(Q,-Q.sum(1))
    A=np.vstack([Q.T,np.ones(32)]); b=np.zeros(33); b[-1]=1
    p=np.linalg.lstsq(A,b,rcond=None)[0]
    caps=[]
    for i in range(3):
        tot=0
        for m in itertools.product(S,S,S):
            w=np.array([p[ix[x+m]] for x in itertools.product(S,S)])
            v=np.array([chi[i](*x) for x in itertools.product(S,S)])
            tot+=w.sum()*(w@v/w.sum())**2
        caps.append(tot)
    # work: heat; energy -atanh(eta_i) m_i chi_i
    W=0
    for s in st:
        x1,x2,m=s[0],s[1],s[2:]
        E=lambda x1,x2,m: -sum(np.arctanh(eta[i])*m[i]*chi[i](x1,x2) for i in range(3))
        for y in [(-x1,x2),(x1,-x2)]:
            W+=p[ix[s]]*.5*(E(*y,m)-E(x1,x2,m))
    return np.array(caps),W
def formula(g,eta):
    k=[1,1,2]; x=[g[i]/(g[i]+k[i]) for i in range(3)]
    u=[eta[i]**2*x[i] for i in range(3)]
    Ssum=[]
    P=u[0]*u[1]*u[2]
    for i in range(3):
        j,l=[t for t in range(3) if t!=i]
        Ssum.append((u[i]+u[j]*u[l]-2*P)/(1-P))
    wlb=sum((np.sqrt(ui)*np.arctanh(np.sqrt(ui)))*kk for ui,kk in zip(u,[1,1,2]))
    return np.array(Ssum),wlb
worst=1e9; worstw=1e9
for _ in range(400):
    g=np.exp(rng.uniform(-3,5,3)); eta=rng.uniform(0,0.999,3)
    C,W=run(g,eta); Sv,wlb=formula(g,eta)
    worst=min(worst,(Sv-C).min()); worstw=min(worstw,W-wlb)
print('min S-C',worst,'min W-wlb',worstw)
C,W=run([16,16,17],[.5,.5,.53]); print(C,W)
