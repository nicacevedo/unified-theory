// Exact rational stationarity and posterior-bias checks; entropy/log bounds checked in floating point. Node 18+.
function verifyRare(){
 const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
 const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>F(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),abs=a=>a[0]<0n?neg(a):a;
 const le=(a,b)=>a[0]*b[1]<=b[0]*a[1],sum=a=>a.reduce(add,F(0)),zero=F(0),one=F(1),two=F(2);
 const val=a=>{if(!a[0])return 0;let n=a[0]<0n?-a[0]:a[0],d=a[1],s=n.toString(),t=d.toString();return (a[0]<0n?-1:1)*Number(s.slice(0,16))/Number(t.slice(0,16))*10**(Math.max(0,s.length-16)-Math.max(0,t.length-16))};
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const solve=(M,b)=>{let a=M.map((r,i)=>[...r,b[i]]),n=b.length;for(let i=0;i<n;i++){let k=i;while(k<n&&!a[k][i][0])k++;assert(k<n,"singular");[a[i],a[k]]=[a[k],a[i]];let v=a[i][i];for(let l=i;l<=n;l++)a[i][l]=div(a[i][l],v);for(let j=0;j<n;j++)if(j!==i&&a[j][i][0]){let v=a[j][i];for(let l=i;l<=n;l++)a[j][l]=sub(a[j][l],mul(v,a[i][l]))}}return a.map(r=>r[n])};
 let seed=481901;const rand=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296};
 const pow10=k=>k>=0?F(10n**BigInt(k)):F(1,10n**BigInt(-k));
 const rate=()=>mul(F(1+Math.floor(rand()*9)),pow10(Math.floor(rand()*19)-9));
 let cases=0,exactTwo=0,perfect=0,maxRatio=0,maxCratio=0,maxEntropyResidual=0;
 function check(n,f,eta,W){
  let N=4*n,Q=Array.from({length:N},()=>Array(N).fill(zero));
  for(let i=0;i<N;i++){
   let y=i>=2*n?1:-1,z=(Math.floor(i/n)&1)?1:-1,m=i%n;
   Q[i][(i+2*n)%N]=F(1,2);
   Q[i][(i^0)+ (z===1?-n:n)]=mul(div(f,two),sub(one,mul(eta,F(y*z))));
   for(let j=0;j<n;j++)if(j!==m)Q[i][i-m+j]=W[(z+1)/2][m][j];
   Q[i][i]=neg(sum(Q[i]));
  }
  let M=Q.map((_,j)=>Q.map(r=>r[j]));M[N-1]=Array(N).fill(one);
  const p=solve(M,Array.from({length:N},(_,i)=>i===N-1?one:zero));
  assert(p.every(v=>v[0]>0n)&&le(sum(p),one)&&le(one,sum(p)),"positive normalized stationary");
  for(let j=0;j<N;j++)assert(!sum(p.map((v,i)=>mul(v,Q[i][j])))[0],"stationary identity");
  const a=Array.from({length:2},(_,z)=>Array.from({length:n},(_,i)=>add(p[z*n+i],p[(z+2)*n+i])));
  const b=Array.from({length:2},(_,z)=>Array.from({length:n},(_,i)=>sub(p[(z+2)*n+i],p[z*n+i])));
  const pm=a[0].map((v,i)=>add(v,a[1][i])),c=b[0].map((v,i)=>add(v,b[1][i]));
  assert(a.every(v=>le(sum(v),F(1,2))&&le(F(1,2),sum(v))),"fair held sensor");
  assert(le(sum(b.flat().map(abs)),mul(eta,f)),"exact bias budget");
  if(n===2){for(let i=0;i<2;i++){
   let v=div(abs(c[i]),pm[i]),bound=mul(mul(eta,f),add(one,f));assert(le(v,bound),"cap-free two-state");
   maxRatio=Math.max(maxRatio,val(div(v,bound)));
   for(let z=0;z<2;z++){let u=W[z][1-i][i],k=add(u,W[z][i][1-i]);assert(le(u,mul(mul(two,pm[i]),add(k,f))),"entry rate");}
  }exactTwo++;}
  const C=val(sum(b.flat().map((v,j)=>div(mul(v,v),a.flat()[j]))));
  let work=0;for(let z=0;z<2;z++)for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
   let u=W[z][i][j],v=W[z][j][i];if(!u[0]&&!v[0])continue;
   work+=val(sub(mul(a[z][i],u),mul(a[z][j],v)))*Math.log(val(div(u,v)));
  }
  let Hd=0,Jt=0;const L=Math.log(1/val(f)),T=L/2;
  for(let i=0;i<n;i++){let l=Math.log(val(div(a[1][i],a[0][i])));Hd+=val(mul(div(f,two),sub(sub(a[1][i],a[0][i]),mul(eta,c[i]))))*l;Jt+=2*val(sub(a[1][i],a[0][i]))*Math.max(-T,Math.min(T,l));}
  const low=val(f)*(Jt/4-val(eta)*T*val(sum(c.map(abs)))/2-1/Math.E);
  assert(work>=Hd-1e-10&&Hd>=low-1e-10,"clipped entropy");
  maxEntropyResidual=Math.max(maxEntropyResidual,Math.max(0,Hd-work));
  if(L>=10){let bound=val(eta)*(7*val(f)+4*work)/L;assert(C<=bound+1e-12,"uniform joint task bound");maxCratio=Math.max(maxCratio,C/bound);}
  cases++;if(le(one,eta))perfect++;
 }
 for(let i=0;i<80;i++){let n=i<48?2:3+i%2,f=pow10(-(1+i%9)),eta=i%2?one:F(3,5);
  let W=Array.from({length:2},()=>Array.from({length:n},(_,j)=>Array.from({length:n},(_,k)=>j===k?zero:rate())));check(n,f,eta,W);
 }
 // Independent reproduction of the preprint's rare-state mechanism, with perfect observations.
 for(let k=2;k<=9;k++){let f=pow10(-k),W=Array.from({length:2},()=>Array.from({length:3},()=>Array(3).fill(zero)));
  for(const [z,i,j,v] of [[1,0,1,7],[1,1,2,3],[0,2,0,7],[0,1,0,3]]){W[z][i][j]=F(v);W[z][j][i]=mul(F(v,100),f)}check(3,f,one,W);
 }
 return {stationaryModels:cases,exactTwoStateModels:exactTwo,perfectSensorModels:perfect,maxTwoStateBiasOverBound:maxRatio,maxJointCapacityOverBound:maxCratio,maxEntropyResidual};
}
console.log(JSON.stringify(verifyRare(),null,2));
