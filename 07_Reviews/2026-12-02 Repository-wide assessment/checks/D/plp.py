import numpy as np
from scipy.optimize import linprog
F=lambda s: np.sqrt(s)*np.arctanh(np.sqrt(s))
# check F(s)>=0.7s+s^2
s=np.linspace(0,0.999999,200001); print('min F-0.7s-s^2',(F(s)-0.7*s-s**2).min(), s[np.argmin(F(s)-0.7*s-s**2)])
# P work-only LP: local atoms (u,v) grid, parity atoms
g=np.linspace(0,0.97,98)
atoms=[];cost=[]
for u in g:
    for v in g:
        atoms.append((u,v,u*v)); cost.append(F(u)+F(v))
for t in np.linspace(0,0.99,500):
    atoms.append((0,0,t)); cost.append(2*F(t))
A=np.array(atoms).T; c=np.array(cost)
res=linprog(c,A_ub=-A,b_ub=-np.array([.25,.25,.25]),A_eq=np.ones((1,len(c))),b_eq=[1],bounds=(0,None),method='highs')
print('P workonly approx',res.fun)
for i in np.where(res.x>1e-6)[0]: print(res.x[i],atoms[i],cost[i])
# H static: u1,u2,u3 grid
def S(u1,u2,u3):
    p=u1*u2*u3
    return ((u1+u2*u3-2*p)/(1-p),(u2+u1*u3-2*p)/(1-p),(u3+u1*u2-2*p)/(1-p))
gg=np.linspace(0,0.95,40)
U1,U2,U3=np.meshgrid(gg,gg,gg,indexing='ij'); U1=U1.ravel();U2=U2.ravel();U3=U3.ravel()
Sv=np.array(S(U1,U2,U3)); cc=F(U1)+F(U2)+2*F(U3)
res=linprog(cc,A_ub=-Sv,b_ub=-np.array([.25]*3),A_eq=np.ones((1,len(cc))),b_eq=[1],bounds=(0,None),method='highs')
print('H workonly approx',res.fun)
for i in np.where(res.x>1e-6)[0]: print(res.x[i],U1[i],U2[i],U3[i],cc[i])
