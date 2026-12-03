import numpy as np
from lift2 import lift
g=np.array([[[0,2.],[1.,0]],[[0,1.],[3.,0]]])
for eta,L in [(.06,1500),(.03,3000),(.015,6000)]:
    d=eta**.75
    print(eta,round(d,4),round(eta/d,3),L,{k:round(float(v),6) for k,v in lift(g,1.,1.,eta,d,L).items()},flush=True)
