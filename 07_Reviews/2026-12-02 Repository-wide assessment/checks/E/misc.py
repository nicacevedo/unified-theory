import numpy as np, mpmath as mp
# S20 example: states (x,z), x flips rate 1/2; z->x rate 5/2, z->-x rate 1/2
S=[(x,z) for x in (0,1) for z in (0,1)]; Q=np.zeros((4,4))
for i,(x,z) in enumerate(S):
    Q[i,S.index((1-x,z))]+=0.5
    Q[i,S.index((x,1-z))]+= 2.5 if (1-z)==x else 0.5
np.fill_diagonal(Q,-Q.sum(1))
A=np.vstack([Q.T,np.ones(4)]);b=np.zeros(5);b[-1]=1;p=np.linalg.lstsq(A,b,rcond=None)[0]
print('p',p)
C=np.array([[1,0],[0,1],[1,0],[0,1]]);lam=2
T=C.T@np.diag(p)@(lam*np.linalg.inv(lam*np.eye(4)-Q))@C; print('T',T*60)
# B4 sigma_min check
mp.mp.dps=60
for n in [2,3,4,6]:
    al=[mp.mpf(256)**(i-(n-1)) for i in range(n)]
    mu=al; nu=[2*a for a in al]
    P=lambda l: sum(l/(l+a) for a in al)/n
    L=mp.matrix(n,n)
    for i in range(n):
        for j in range(n): L[i,j]=mp.sqrt(mu[i]*nu[j])*(P(nu[j])-P(mu[i]))/(nu[j]-mu[i])
    s=mp.svd_r(L,compute_uv=False); print(n,'sigma_min',mp.nstr(min(s),5),'claimed >',mp.nstr(1/(12*n),5))
