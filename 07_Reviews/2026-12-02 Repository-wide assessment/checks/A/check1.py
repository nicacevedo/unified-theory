# Independent check of T1, K1, K2, K8 bounds on random bipartite devices (theta=1).
import numpy as np
rng=np.random.default_rng(1)
def stat(G):
    n=G.shape[0]; M=np.vstack([G.T,np.ones(n)]); b=np.zeros(n+1); b[-1]=1
    return np.linalg.lstsq(M,b,rcond=None)[0]
def build(Q,n,driven):
    d=Q.shape[0]
    E=rng.normal(0,2,(d,n))
    # device channels: per x, complete graph, possibly 2 parallel channels each with own work
    chans=[]  # (x,i,j,k_fwd,k_rev,w)
    for x in range(d):
        for i in range(n):
            for j in range(i+1,n):
                if rng.random()<0.3: continue
                nch=2 if driven else 1
                for c in range(nch):
                    w=rng.normal(0,2) if driven else 0.0
                    pref=np.exp(rng.normal(0,1.5))
                    # log kf/kr = w - (E_j - E_i)
                    a=w-(E[x,j]-E[x,i])
                    chans.append((x,i,j,pref*np.exp(a/2),pref*np.exp(-a/2),w))
    N=d*n; G=np.zeros((N,N)); idx=lambda x,i:x*n+i
    for x in range(d):
        for y in range(d):
            if x!=y:
                for i in range(n): G[idx(x,i),idx(y,i)]+=Q[x,y]
    for (x,i,j,kf,kr,w) in chans:
        G[idx(x,i),idx(x,j)]+=kf; G[idx(x,j),idx(x,i)]+=kr
    np.fill_diagonal(G,0); np.fill_diagonal(G,-G.sum(1))
    P=stat(G).reshape(d,n)
    return E,chans,P
worst=[];fails=0
for trial in range(3000):
    d=rng.integers(2,5); n=rng.integers(2,6); driven=rng.random()<0.5
    Q=np.exp(rng.normal(0,1,(d,d)))*(rng.random((d,d))<0.8); np.fill_diagonal(Q,0)
    for x in range(d):
        if Q[x].sum()==0: Q[x,(x+1)%d]=1
    Q[np.arange(d),(np.arange(d)+1)%d]+=0.1  # irreducible
    np.fill_diagonal(Q,-Q.sum(1))
    E,chans,P=build(Q,n,driven)
    if P.min()<1e-12: continue
    pz=P.sum(0); pi=P.sum(1)
    # signal work rate
    W=sum(P[x,i]*Q[x,y]*(E[y,i]-E[x,i]) for x in range(d) for y in range(d) if x!=y for i in range(n))
    A=0;sig=0;Wd=0
    for (x,i,j,kf,kr,w) in chans:
        f=P[x,i]*kf; g=P[x,j]*kr; A+=f+g; sig+=(f-g)*np.log(f/g); Wd+=(f-g)*w
    W+=Wd
    D=P@np.zeros(0) if False else None
    dsig=(P.T@Q).T if False else None
    # signal divergence d[x,i] = sum_y P[y,i]Q[y,x]
    dd=Q.T@P
    V=np.abs(dd).sum()
    post=P/pz
    ell=-np.sum(dd*np.log(post/pi[:,None]))
    bound=ell+V*np.arctanh(min(V/(2*A),1-1e-16))
    assert abs(W-(ell+sig))<1e-8*max(1,abs(W)), (W,ell,sig)
    if A==0: continue
    gap=W-bound
    worst.append(gap)
    if gap< -1e-9: fails+=1
print("K8 random: fails",fails,"min rel gap",min(worst),"n",len(worst))
# binary telegraph special: T1, K1, K2
fails=0
for trial in range(3000):
    r=np.exp(rng.normal()); Q=np.array([[-r/2,r/2],[r/2,-r/2]])
    n=rng.integers(2,6); driven=rng.random()<0.5
    E,chans,P=build(Q,n,driven)
    pz=P.sum(0); m=(P[1]-P[0])/pz  # x index1=+1
    C=np.sum(pz*m*m); v=np.sum(pz*abs(m))
    W=sum(P[x,i]*Q[x,1-x]*(E[1-x,i]-E[x,i]) for x in range(2) for i in range(n))
    A=0;JdM=0
    for (x,i,j,kf,kr,w) in chans:
        f=P[x,i]*kf; g=P[x,j]*kr; A+=f+g; W+=(f-g)*w; JdM+=(f+g)*abs(m[i]-m[j])
    b=W/r
    F=lambda c: np.sqrt(c)*np.arctanh(np.sqrt(c))
    if A==0: continue
    ok1 = b>=F(C)-1e-10
    ok2 = r*C<=JdM+1e-10 and JdM<=2*A+1e-10
    ok3 = rv_ok = (r*v<2*A) and b>= np.sum(pz*m*np.arctanh(m)) + v*np.arctanh(r*v/(2*A))-1e-10
    # K2 optimized
    vs=np.linspace(C*1.000001,min(np.sqrt(C),2*A/r*0.999999),2000)
    if vs[-1]>vs[0]:
        K2=np.min(vs*(np.arctanh(C/vs)+np.arctanh(r*vs/(2*A))))
        ok4=b>=K2-1e-9
    else: ok4=True
    if not(ok1 and ok2 and ok3 and ok4): fails+=1; print(ok1,ok2,ok3,ok4,b,C,v,A)
print("binary: fails",fails)
