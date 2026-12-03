from core import *
import numpy as np
rng=np.random.default_rng(7)
def triple(K,h):
    n=K[0].shape[0]; Q=joint(K); p=stat(Q); P=expm(Q*h)
    T=np.zeros((2,2,n))  # x0,x1,z1
    for a in range(2):
        st=np.zeros(2*n); st[a*n:(a+1)*n]=p[a*n:(a+1)*n]
        e=st@P
        T[a,0]=e[:n]; T[a,1]=e[n:]
    return T,p
def MI(Pxy):
    px=Pxy.sum(1,keepdims=True); py=Pxy.sum(0,keepdims=True)
    msk=Pxy>0; return np.sum(Pxy[msk]*np.log(Pxy[msk]/(px@py)[msk]))
worst6=0; worstP2=0; worstA=0
for t in range(3000):
    n=rng.integers(2,7); s=rng.uniform(0.5,4)
    K=[np.exp(rng.normal(size=(n,n))*s) for _ in range(2)]
    for k in K: np.fill_diagonal(k,0)
    h=rng.choice([0.1,0.5,1,2,4])
    st=stats(K,h); b=st['b']
    T,p=triple(K,h)
    PY=np.stack([T[0,0]+T[1,1], T[0,1]+T[1,0]])  # Y=+1, Y=-1
    I=MI(PY); worst6=max(worst6,I/(h*b))
    # P2 weaker check: I(X_t,X_{t-h};Z_t) <= (1+h)b
    I2=MI(T.reshape(4,n)); worstP2=max(worstP2,I2/((1+h)*b))
    worstA=max(worstA, st['J4']/(G(h)[0]*b))
print('max I(Y;Z)/(h sigma)',worst6,' max I(X0,X1;Z)/((1+h)b)',worstP2,' max J4/(G b) random driven',worstA)
