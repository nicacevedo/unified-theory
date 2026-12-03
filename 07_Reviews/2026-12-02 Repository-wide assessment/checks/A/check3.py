import numpy as np, scipy.linalg as sl
def stat(G):
    n=G.shape[0]; M=np.vstack([G.T,np.ones(n)]); b=np.zeros(n+1); b[-1]=1
    return np.linalg.lstsq(M,b,rcond=None)[0]
# multiclass explicit realization d=3
for d,k,t,A in [(3,1.0,0.4,2.0),(4,0.7,0.3,5.0)]:
    z=k*(d-1)*t/A
    J=np.log((1+(d-1)*t)/(1-t))+2*np.arctanh(z)
    al=k*t*d*(1/z+1)/(2*(1-t)); be=k*t*d*(1/z-1)/(2*(1+(d-1)*t))
    st=[(x,a) for x in range(d) for a in range(d)]; N=len(st); G=np.zeros((N,N))
    for i,(x,a) in enumerate(st):
        for j,(y,b) in enumerate(st):
            if b==a and y!=x: G[i,j]=k
            if y==x and a!=x and b==x: G[i,j]=al
            if y==x and a==x and b!=x: G[i,j]=be
    np.fill_diagonal(G,-G.sum(1)); P=stat(G)
    u=P.reshape(d,d); target=(1-t)/d**2+t*np.eye(d)/d
    act=sum(P[i]*G[i,j] for i in range(N) for j in range(N) if i!=j and st[i][0]==st[j][0])
    E=lambda x,a:-J*(x==a)
    W=sum(P[i]*G[i,j]*(E(st[j][0],st[j][1])-E(st[i][0],st[i][1])) for i in range(N) for j in range(N) if i!=j and st[i][1]==st[j][1])
    form=k*(d-1)*t*np.log((1+(d-1)*t)/(1-t))+2*k*(d-1)*t*np.arctanh(k*(d-1)*t/A)
    print("multiclass d=%d: law err %.2e act %.6f vs %.6f W %.8f formula %.8f"%(d,abs(u-target).max(),act,A,W,form), "al/be=e^J?",np.log(al/be)-J)
# ring counterexample: direct bits (1,1/2),(3,1/3), past target h=1
def bitcap(g,eta,r=1.0,h=1.0):
    st=[(x,M) for x in (-1,1) for M in (-1,1)]; G=np.zeros((4,4))
    for i,(x,M) in enumerate(st):
        for j,(y,N) in enumerate(st):
            if y==-x and N==M: G[i,j]=r/2
            if y==x and N==-M: G[i,j]=g*(1-eta*M*x)/2
    np.fill_diagonal(G,-G.sum(1)); P=stat(G); T=sl.expm(G*h)
    # joint (X_{t-h}, M_t)
    J={}
    for i,(x,M) in enumerate(st):
        for j,(y,N) in enumerate(st):
            J[(x,N)]=J.get((x,N),0)+P[i]*T[i,j]
    C=0
    for N in (-1,1):
        pn=J[(1,N)]+J[(-1,N)]; m=(J[(1,N)]-J[(-1,N)])/pn; C+=pn*m*m
    return C
print("past caps",bitcap(1,.5),bitcap(3,1/3))
