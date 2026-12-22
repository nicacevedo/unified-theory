"""Exploratory deterministic normalized slew search. Not a global optimum."""
import math,json
from scipy.integrate import quad
from scipy.optimize import minimize_scalar, differential_evolution

def work(S,h1,h2,amp1=1.,amp2=1.):
    # x2=2 throughout. x1 starts and ends at 2, visits 2+amp1, 2-amp2.
    # y=2*d_1, y'=.5*(x1-2)-.75*y, D=.5 int ln(x1/2)*y.
    y=0.;D=0.;k=.75;a=.5
    segments=[(0.,amp1,amp1/S),(amp1,amp1,h1),(amp1,-amp2,(amp1+amp2)/S),(-amp2,-amp2,h2),(-amp2,0.,amp2/S)]
    for p0,p1,t in segments:
        if t<=0:continue
        v=(p1-p0)/t; y0=y
        def Y(s):
            E=-math.expm1(-k*s)
            return y0*(1-E)+a*(p0*E/k+v*(s/k-E/k**2))
        D+=.5*quad(lambda s: math.log1p((p0+v*s)/2)*Y(s),0,t,epsabs=1e-12)[0]
        y=Y(t)
    return D
def main():
    out=[]
    for S in [5,10,15,20,30,50,100,200,500]:
        r=differential_evolution(lambda h:work(S,*h),[(0.,.6),(0.,.6)],seed=12,popsize=7,maxiter=70,tol=1e-9,polish=True)
        out.append(dict(slew=S,h1=float(r.x[0]),h2=float(r.x[1]),D=float(r.fun),duration=4/S+sum(r.x)))
        print(out[-1],flush=True)
    with open("slew_search.json","w") as f:json.dump(out,f,indent=2)
if __name__=="__main__":main()
