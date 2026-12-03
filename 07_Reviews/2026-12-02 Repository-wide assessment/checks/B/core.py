import numpy as np
from scipy.linalg import expm, null_space
from scipy.optimize import minimize_scalar
r=1.0
def fh(g,h):
    if abs(g-1)<1e-9: g=g+1e-7
    return g*((np.exp(-g*h)-np.exp(-h))/(1-g)+np.exp(-g*h)/(g+1))
def G(u):
    res=minimize_scalar(lambda lg:-fh(np.exp(lg),u)**2*(np.exp(lg)+1)/np.exp(lg),bounds=(-12,12),method='bounded',options={'xatol':1e-12})
    return -res.fun, np.exp(res.x)
def joint(K):
    # K[x][i,j] rate i->j at x (x index 0:+1,1:-1)
    n=K[0].shape[0]; Q=np.zeros((2*n,2*n))
    for a in range(2):
        for i in range(n):
            for j in range(n):
                if i!=j: Q[a*n+i,a*n+j]=K[a][i,j]
        for i in range(n):
            Q[a*n+i,(1-a)*n+i]+=r/2
    Q-=np.diag(Q.sum(1)); return Q
def stat(Q):
    ns=null_space(Q.T); p=ns[:,0]; return p/p.sum()
def stats(K,h):
    n=K[0].shape[0]; Q=joint(K); p=stat(Q)
    # EP device edges
    sig=0
    for a in range(2):
        for i in range(n):
            for j in range(n):
                if i!=j and K[a][i,j]>0:
                    sig+=p[a*n+i]*K[a][i,j]*np.log(K[a][i,j]/K[a][j,i])
    b=sig/r
    P=expm(Q*h)
    # P(Z_t=z | X_{t-h}=x) : start at (x, z0) with p(z0|x)
    pz={}
    for a in range(2):
        start=np.zeros(2*n); start[a*n:(a+1)*n]=p[a*n:(a+1)*n]*2
        end=start@P; pz[a]=end[:n]+end[n:]
    pp,pm=pz[0],pz[1]
    J4=0.25*np.sum((pp-pm)*np.log(pp/pm))
    pzm=(pp+pm)/2; m=(pp-pm)/(pp+pm)
    C=np.sum(pzm*m**2)
    return dict(b=b,J4=J4,C=C,p=p)
def passive(n,E0,phi,kap,eps):
    K=[]
    for a,x in enumerate([1,-1]):
        E=E0-eps*x*phi
        k=np.zeros((n,n))
        for i in range(n):
            for j in range(n):
                if i!=j: k[i,j]=kap[a][min(i,j),max(i,j)]*np.exp(-(E[j]-E[i])/2)
        K.append(k)
    return K
