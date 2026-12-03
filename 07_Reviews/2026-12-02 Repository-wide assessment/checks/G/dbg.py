import numpy as np
exec(open('G_check.py').read().split('# ---------- 3.')[0].split('# ---------- 1.')[0])
from scipy.linalg import expm
q = 1.0; g2 = {0: np.array([[0, 2.], [1., 0]]), 1: np.array([[0, 1.], [3., 0]])}
G2 = np.zeros((4, 4))
for x in range(2):
    G2[2*x:2*x+2, 2*x:2*x+2] = g2[x]
    for z in range(2): G2[2*x+z, 2*(1-x)+z] = q
G2 -= np.diag(G2.sum(1)); U2 = stat(G2); w2 = ep(G2, U2)
P2 = U2.reshape(2, 2)/U2.reshape(2, 2).sum(1)[:, None]
print(U2, P2, w2)
ecoarse = np.array([[0, 0], np.sign(P2[0]-P2[1])/2]); print(ecoarse)
# drift check mu(b)=w-bc
J2=.5; t02=0.5*abs(P2[0]-P2[1]).sum(); c2=J2*t02
for b in [0,1,2]:
    mu=0
    for x in range(2):
        f,r=g2[x][0,1],g2[x][1,0]; a=np.log(f/r)+b*(ecoarse[x,1]-ecoarse[x,0])
        mu+=(U2[2*x]*f-U2[2*x+1]*r)*a
    print('b',b,'mu',mu,'w-bc',w2-b*c2)
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve
b0=w2/c2; eta,delta,L,Rl=.5,.25,400,.1
lev = np.arange(-L, L+1); M = len(lev); N = 4*M
idx = lambda x, z, l: (2*x+z)*M+l
bn = np.where(lev < 0, b0-eta, b0+eta)
En = lambda x, z, l: -delta*lev[l]+bn[l]*ecoarse[x, z]
Q = lil_matrix((N, N))
for x in range(2):
    for z in range(2):
        for l in range(M):
            Q[idx(x, z, l), idx(1-x, z, l)] = q
            if l+1 < M:
                Q[idx(x, z, l), idx(x, z, l+1)] = Rl
                Q[idx(x, z, l+1), idx(x, z, l)] = Rl*np.exp(En(x, z, l+1)-En(x, z, l))
    i, j = 0, 1; fr, rv = g2[x][0, 1], g2[x][1, 0]
    for l in range(M):
        a = np.log(fr/rv)+bn[l]*(ecoarse[x, j]-ecoarse[x, i])
        k = int(np.floor(a/delta)); a0, a1 = k*delta, (k+1)*delta
        th = (np.exp(a1)-np.exp(a))/(np.exp(a1)-np.exp(a0))
        for sh, wt in [(k, th), (k+1, 1-th)]:
            if wt <= 0 or not (0 <= l+sh < M): continue
            fw = fr*wt*np.exp(sh*delta-a)
            Q[idx(x, i, l), idx(x, j, l+sh)] += fw
            Q[idx(x, j, l+sh), idx(x, i, l)] += fw*np.exp(En(x, j, l+sh)-En(x, i, l))
Q=Q.toarray()
vis=np.repeat(np.arange(4),M)
for x in range(2):
  for z in range(2):
    rows=[idx(x,z,l) for l in [5,L-50,L-2,L,L+3,L+50,M-5]]
    print(x,z,[round(Q[r][vis==2*x+1-z].sum(),4) for r in rows],'target',g2[x][z,1-z])
Qd=Q-np.diag(Q.sum(1))
p=stat(Qd); print('resid',abs(p@Qd).max(), p.min())
print('vis marg',[p[vis==y].sum() for y in range(4)],'target',U2)
pn=p.reshape(4,M).sum(0); 
print('n mean, sd', (pn*lev).sum(), np.sqrt((pn*lev**2).sum()-(pn*lev).sum()**2))
tgt=G2.copy(); np.fill_diagonal(tgt,0)
haz=sum(p[h]*abs(Q[h][vis==yp].sum()-tgt[vis[h],yp]) for h in range(N) for yp in range(4) if yp!=vis[h])
print('stationary mismatch hazard',haz)
