import mpmath as mp
mp.mp.dps=50
def stats_mp(K,h):
    n=len(K[0]); N=2*n
    Q=mp.zeros(N,N)
    for a in range(2):
        for i in range(n):
            for j in range(n):
                if i!=j: Q[a*n+i,a*n+j]=K[a][i][j]
            Q[a*n+i,(1-a)*n+i]+=mp.mpf(1)/2
    for i in range(N):
        Q[i,i]=-sum(Q[i,j] for j in range(N) if j!=i)
    A=Q.T.copy()
    for j in range(N): A[N-1,j]=1
    rhs=mp.zeros(N,1); rhs[N-1]=1
    p=mp.lu_solve(A,rhs)
    sig=0
    for a in range(2):
        for i in range(n):
            for j in range(n):
                if i!=j: sig+=p[a*n+i]*K[a][i][j]*mp.log(K[a][i][j]/K[a][j][i])
    P=mp.expm(Q*h)
    pz=[]
    for a in range(2):
        end=[sum(2*p[a*n+i]*P[a*n+i,c] for i in range(n)) for c in range(N)]
        pz.append([end[z]+end[n+z] for z in range(n)])
    J4=sum((pz[0][z]-pz[1][z])*mp.log(pz[0][z]/pz[1][z]) for z in range(n))/4
    return sig,J4
