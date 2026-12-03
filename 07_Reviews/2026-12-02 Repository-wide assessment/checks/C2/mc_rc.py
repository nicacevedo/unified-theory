import numpy as np
rng=np.random.default_rng(1)
# units theta=1, R=1; gamma=1/(RC); C=1/gamma
gam=1.0; r=1.0; R=1.0; C=1/(gam*R); A=0.6; theta=1.0
dt=2e-3; T=4000.0; n=int(T/dt); M=200
X=np.ones(M); V=A*X*gam/(gam+r)+np.sqrt(theta/C)*rng.standard_normal(M)
W=np.zeros(M); Q=np.zeros(M); V0=V.copy()
for i in range(n):
    flip = rng.random(M) < (r/2)*dt
    X=np.where(flip,-X,X)
    U=A*X
    dW=np.sqrt(dt)*rng.standard_normal(M)
    Vn = V + (U-V)/(R*C)*dt + np.sqrt(2*theta/(R*C*C))*dW
    Vm = 0.5*(V+Vn)   # Stratonovich midpoint for work U dq
    W += U*C*(Vn-V)    # source work = U * dq, q=C V  (U const over step)
    V=Vn
q=gam/(gam+r)
print("MC mean source work rate", W.mean()/T, "+-", W.std()/T/np.sqrt(M), " theory A^2(1-q)/R", A*A*(1-q)/R)
print("var V", V.var(), "theory A^2 q + theta/C", A*A*q+theta/C)
