import numpy as np, itertools
from scipy.optimize import linprog
S=[-1,1]; X=list(itertools.product(S,S))
def mincur(a,b,c,edges):
    tot=0
    for x in X:
        d=[]
        for z in X:
            U=lambda y: (1+a*y[0]*z[0]+b*y[1]*z[1]+c*y[0]*y[1]*z[0]*z[1])/16
            # d_xz = sum_y U(y,z)Q_yx : neighbours flip at 1/2 each, diag -1
            dd=0.5*U((-x[0],x[1]))+0.5*U((x[0],-x[1]))-U(x)
            d.append(dd)
        # flow LP: variables f_e+ f_e- >=0
        E=len(edges); A=np.zeros((4,2*E))
        for k,(i,j) in enumerate(edges):
            A[i,k]+=1;A[j,k]-=1;A[i,E+k]-=1;A[j,E+k]+=1
        r=linprog(np.ones(2*E),A_eq=A,b_eq=-np.array(d),bounds=(0,None),method='highs')
        tot+=r.fun
    return tot
sq=[(0,1),(0,2),(1,3),(2,3)]; comp=[(i,j) for i in range(4) for j in range(i+1,4)]
for a,b in [(0.6,0.6),(0.5,0.3),(0.8,0.2)]:
    c=a*b
    D=max(a,b,2*c,(a+b+2*c)/2)
    print(a,b,'square 2J',2*mincur(a,b,c,sq),'a+b',a+b,'complete 2J',2*mincur(a,b,c,comp),'D',D)
# also witness posterior on square
print('witness square',2*mincur(.5,.5,.5,sq),'complete',2*mincur(.5,.5,.5,comp))
