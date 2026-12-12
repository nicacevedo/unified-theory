import math,itertools,json
import numpy as np
from scipy.linalg import solve
from scipy.special import xlogy
from scipy.optimize import brentq
BUDGETS=[1e-2,1e-4,1e-8,1e-16,1e-32,1e-64]
def upper(B,s,step=.025,nz=2000):
 fmax=B/s; f0=fmax*1e-5; E=np.geomspace(f0,fmax,math.ceil(math.log(fmax/f0)/step)+1);lo=E[:-1,None];hi=E[1:,None];zl=np.arange(nz)[None,:]/nz;zh=zl+1/nz;c=zl/(hi*(1-zl));D=np.maximum(0,B/lo-s)
 def ent(c,d):
  h=xlogy(c,c)-c+1;return np.divide(d,h,out=np.full(np.broadcast_shapes(d.shape,h.shape),np.inf),where=(c>1)&(h>0))
 q=np.minimum(.5,np.divide(.5,c,out=np.full_like(c,np.inf),where=c>0));q=np.minimum(q,ent(c,D));q=np.minimum(q,ent(2*c/(1+zl),2*D/(1+zl)));q=np.minimum(q,np.divide(hi/(2*(1+hi)),zl,out=np.full_like(q,np.inf),where=zl>0))
 return max(f0,float(np.max(np.minimum(q*zh**2/(1-q),hi*zh/((1+hi)*2*(1-q))))))
def reset(f,K,cap,par,eta=1.):
 rev,noise,leak,scale=par;m=K-1;ds=scale*np.arange(m,0,-1,dtype=float)
 if cap:ds=np.minimum(ds,(cap-f)/(1+rev))
 T=np.zeros((m,m));c=np.zeros(m);c[-1]=leak
 for j in range(m-1):T[j,j+1]=ds[j];T[j+1,j]=rev*ds[j]
 T-=np.diag(T.sum(1));T[-1,-1]-=ds[-1];km=np.full(K,noise/K);km[0]+=1-noise;kp=np.full(K,noise/K);kp[1]+=1-noise;u=(km+kp)/2;v=eta*(kp-km)/2
 A=f*np.eye(m)-T+f*np.ones((m,1))*c[None,:];a=solve(A.T,u[1:]+c,check_finite=False);z=solve((A+np.eye(m)).T,v[1:],check_finite=False)
 p=np.r_[1-f*a.sum(),f*a];b=np.r_[-f*z.sum(),f*z];assert min(p)>0 and np.all(abs(b)<=p*(1+1e-10))
 heat=(u[1:].sum()-p[1:].sum())*math.log(ds[-1]/(f*leak))
 for j in range(m-1):heat+=(a[j]*ds[j]-a[j+1]*rev*ds[j])*math.log(1/rev)
 for k,sign in [(km,-1),(kp,1)]:heat+=np.dot((p+sign*eta*b)/2,np.dot(k,np.log(k))-np.log(k))
 assert heat>=-1e-8
 if cap:assert max(max(-np.diag(T)),f*leak)+f<=cap*(1+1e-10)
 return np.sum(z*z/a)+f*z.sum()**2/p[0],float(heat),p,b,ds

def general2(f,par):
 leak,d,A0,A1,B0,B1=par;a=f*leak;A=np.array([A0,A1]);B=np.array([B0,B1]);al=a+f*A;be=d+f*B;S=al+be;den=S[0]*S[1]+.5*S.sum();v=(al*S[::-1]+.5*al.sum())/den;q=v.mean();b=(al[1]*S[0]-al[0]*S[1])/(2*den)
 C=b*b/(q*(1-q));heat=((1-q)*leak-q*d/f)*math.log(a/d)+.5*np.sum(((1-v)*A-v*B)*np.log(A/B));assert heat>=-1e-8
 return C/f,float(heat),q,b

def fit(B,s,K,cap,mode):
 grid=[.001,.01,.05,.2]; scales=[.5,1,2]
 if mode=='tied':pars=((d,d,d,v) for d,v in itertools.product(grid,scales))
 elif mode=='general2':pars=((leak,d,A0,A1,B0,B1) for leak,d,A0,A1,B0,B1 in itertools.product(grid,scales,[.001,.05],[.95,.999],[.001,.05,.5],[.001,.05,.5]))
 else:pars=itertools.product(grid,grid,grid,scales)
 best=None
 for par in pars:
  ev=lambda f:general2(f,par) if mode=='general2' else reset(f,K,cap,par)
  hi=math.log(B/s);lo=hi-40
  def res(lf):return lf+math.log(s+ev(math.exp(lf))[1])-math.log(B)
  lf=hi if res(hi)<=0 else brentq(res,lo,hi,xtol=1e-10);f=math.exp(lf);C,h,*_=ev(f);score=f*C*math.log(1/B)/B
  row=dict(B=B,s=s,K=K,cap=cap,mode=mode,f=f,score=score,C=f*C,P=f*(s+h),par=list(par),heat=h)
  assert row['P']<=B*(1+1e-8)
  if best is None or score>best['score']:best=row
 return best

def validate():
 rng=np.random.default_rng(1212);worst=0.
 for j in range(30):
  K=int(rng.integers(2,9));f=10**rng.uniform(-5,-1);par=10**rng.uniform([-3,-3,-3,-.4],[-.5,-.5,-.5,.4]);eta=float(rng.uniform(.1,1));C,heat,p,b,ds=reset(f,K,None,par,eta);rev,noise,leak,scale=par;W=np.zeros((K,K))
  for i in range(1,K-1):W[i,i+1]=ds[i-1];W[i+1,i]=rev*ds[i-1]
  W[-1,0]=ds[-1];W[0,-1]=f*leak;W-=np.diag(W.sum(1));km=np.full(K,noise/K);km[0]+=1-noise;kp=np.full(K,noise/K);kp[1]+=1-noise;Q=np.kron([[-.5,.5],[.5,-.5]],np.eye(K))
  for x in range(2):
   row=(1+(2*x-1)*eta)/2*kp+(1-(2*x-1)*eta)/2*km;Q[x*K:(x+1)*K,x*K:(x+1)*K]+=W+f*(row[None,:]-np.eye(K))
  A=Q.T.copy();A[-1]=1;rhs=np.zeros(2*K);rhs[-1]=1;U=solve(A,rhs).reshape(2,K);err=np.max(abs(U-np.stack([(p-b)/2,(p+b)/2])));worst=max(err,worst);assert err<1e-11
  hb=sum((p[i]*W[i,l]-p[l]*W[l,i])*math.log(W[i,l]/W[l,i])/f for i in range(K) for l in range(i+1,K) if W[i,l]>0);hp=0.
  for mark,k in [(-1,km),(1,kp)]:
   F=np.sum(U*np.array([(1-mark*eta)/2,(1+mark*eta)/2])[:,None],axis=0)[:,None]*k[None,:];hp+=sum((F[i,l]-F[l,i])*math.log(k[l]/k[i]) for i in range(K) for l in range(i+1,K))
  assert abs(heat-hb-hp)<1e-8
 for _ in range(6000):
  f=10**rng.uniform(-10,-1);par=10**rng.uniform([-8,-5,-8,-8,-8,-8],[2,2,0,0,0,0]);C,h,q,b=general2(f,par);p=min(q,1-q);z=abs(b)/p;c=z/(f*(1-z));H=lambda c:c*math.log(c)-c+1;assert c*p<=.5+1e-9
  if c>1:assert p*H(c)<=h+1e-7
  c2=2*c/(1+z)
  if c2>1:assert p*(1+z)*H(c2)/2<=h+1e-7
  assert abs(b)<=f/(2*(1+f))+1e-12
 print('30 full generator comparisons max error',worst,'general K2 inequalities 6000',flush=True)
if __name__=='__main__':
 import sys
 validate();results=[];uppers=[]
 for s,B in itertools.product([1.,20.],BUDGETS):
  U=upper(B,s);Uf=upper(B,s,step=.0125,nz=4000);uppers.append(dict(B=B,s=s,upper=U,upper_fine=Uf,normalized=Uf*math.log(1/B)/B));print('upper',s,B,uppers[-1]['normalized'],flush=True)
  for K,cap,mode in [(2,None,'tied'),(2,None,'split'),(2,None,'general2'),(4,None,'split'),(8,None,'split'),(8,1.,'split'),(8,4.,'split')]:
   row=fit(B,s,K,cap,mode);results.append(row)
   if K==2:assert row['C']<=Uf*(1+1e-8)
   print('lower',s,B,K,cap,mode,round(row['score'],7),flush=True)
  with open(sys.argv[1] if len(sys.argv)>1 else 'results.json','w') as out:json.dump(dict(upper=uppers,lower=results),out,indent=2,allow_nan=False)
