import numpy as np, itertools
r,gam,eta,beta=1.,3.,0.8,0.6
j=np.arctanh(eta);k=np.arctanh(beta)
def stat(Q):
    N=Q.shape[0]; A=np.vstack([Q.T,np.ones(N)]); b=np.zeros(N+1); b[-1]=1
    return np.linalg.lstsq(A,b,rcond=None)[0]
S=list(itertools.product([1,-1],repeat=3))
def run(lam,loaded,etac=None):
    Q=np.zeros((8,8)); 
    for i,(x,z,R) in enumerate(S):
        Q[i,S.index((-x,z,R))]+=r/2
        zr = gam/2*(1-z*np.tanh(j*x+k*R)) if loaded else gam/2*(1-etac*x*z)
        Q[i,S.index((x,-z,R))]+=zr
        Q[i,S.index((x,z,-R))]+=lam/2*(1-beta*z*R)
    np.fill_diagonal(Q,-Q.sum(1)); p=stat(Q)
    E=lambda f: sum(p[i]*f(*s) for i,s in enumerate(S))
    a=E(lambda x,z,R:x*z); b=E(lambda x,z,R:x*R); c=E(lambda x,z,R:z*R)
    # work: source flips change input coupling energy; compensation on Z jumps for insulated
    jj = j if loaded else np.arctanh(etac)
    W = r*a*jj  # r/2 * E[2 jj x z]
    act=0
    for i,(x,z,R) in enumerate(S):
        act+=p[i]*(Q[i,S.index((x,-z,R))]+Q[i,S.index((x,z,-R))])
    if not loaded:
        # compensation work for ZR energy changes on Z jumps: dE = 2 k z R (z->-z): E=-k z R -> +k z R
        W+= sum(p[i]*Q[i,S.index((x,-z,R))]*2*k*z*R for i,(x,z,R) in enumerate(S))
    return a,b,c,W,act
for lam in [2,0.1]:
    a,b,c,W,A=run(lam,True); etac=a/(gam/(gam+r))
    a2,b2,c2,W2,A2=run(lam,False,etac)
    print(lam,'loaded a,b',a,b,'W',W,'A',A,'| insul a,b',a2,b2,'W',W2,'A',A2,'etac',etac)
print(480/881,192/881,10560/20921,576/20921)
