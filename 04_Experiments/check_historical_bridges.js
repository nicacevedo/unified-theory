// Historical theory bridge: exact rational checks for loaded vs insulated thermal readers and Loewner identities; floating-point quantile sanity checks. Node 18+.
function verify(){
 const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
 const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
 const gt=(a,b)=>a[0]*b[1]>b[0]*a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],val=a=>Number(a[0]*1000000000000000n/a[1])/1e15,sum=xs=>xs.reduce(add,Q(0)),sq=a=>mul(a,a), one=Q(1),zero=Q(0);
 const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 const atanh=x=>{let p=x,lo=zero;for(let j=0;j<40;j++){lo=add(lo,div(p,Q(2*j+1)));p=mul(p,sq(x))}return [lo,add(lo,div(p,mul(Q(81),sub(one,sq(x)))))]};
 const out=[];
 for(const L of [Q(1,10),Q(2)]){
  const r=one,G=Q(3),e=Q(4,5),B=Q(3,5),q=div(G,add(G,r)),s=div(L,add(L,r)),den=sub(one,mul(sq(e),sq(B)));
  const u=div(mul(e,sub(one,sq(B))),den),v=div(mul(B,sub(one,sq(e))),den);
  const a=div(mul(q,u),sub(one,mul(mul(q,v),mul(s,B)))),b=mul(mul(s,B),a),ec=div(a,q);
  const cp=div(add(mul(G,add(mul(u,b),v)),mul(L,B)),add(G,L)),cc=div(add(mul(G,mul(ec,b)),mul(L,B)),add(G,L));
  const rows=[];
  for(const [U,V,C] of [[u,v,cp],[ec,zero,cc]]){
   const st=Array.from({length:8},(_,i)=>[i&4?1:-1,i&2?1:-1,i&1?1:-1]);
   const p=st.map(([x,z,h])=>div(sum([one,mul(Q(x*z),a),mul(Q(x*h),b),mul(Q(z*h),C)]),Q(8)));
   assert(p.every(y=>gt(y,zero))&&eq(sum(p),one),"positive stationary mass");
   let d=Array(8).fill(zero),act=zero,comp=zero;
   for(let i=0;i<8;i++){let [x,z,h]=st[i];let rates=[div(r,Q(2)),mul(div(G,Q(2)),sub(one,add(mul(Q(x*z),U),mul(Q(z*h),V)))),mul(div(L,Q(2)),sub(one,mul(Q(z*h),B)))];
    for(let j=0;j<3;j++){let f=mul(p[i],rates[j]),dest=i^(4>>j);d[i]=sub(d[i],f);d[dest]=add(d[dest],f);if(j>0)act=add(act,f);if(j===1)comp=add(comp,mul(Q(2*z*h),f));}
   }
   assert(d.every(y=>eq(y,zero)),"exact stationarity");
   let expected=add(mul(div(G,Q(2)),sub(one,add(mul(U,a),mul(V,C)))),mul(div(L,Q(2)),sub(one,mul(B,C))));
   assert(eq(act,expected),"activity");
   if(eq(V,zero))assert(eq(comp,mul(L,sub(B,cc))),"compensation heat balance");
   rows.push({activity:act});
  }
  assert(gt(rows[1].activity,rows[0].activity),"passive activity dominance");
  const [jl,jh]=atanh(e),[kl,kh]=atanh(B),[ml,mh]=atanh(ec),c=mul(L,sub(B,cc));
  const lo=sub(add(mul(a,ml),mul(c,kl)),mul(a,jh)),hi=sub(add(mul(a,mh),mul(c,kh)),mul(a,jl));
  if(eq(L,Q(2)))assert(gt(lo,Q(27,100)),"strict passive work advantage");else assert(gt(Q(-1,10),hi),"strict insulated work advantage");
  out.push({lambda:val(L),a:val(a),b:val(b),capacity:val(sq(b)),passiveActivity:val(rows[0].activity),insulatedActivity:val(rows[1].activity),workDifferenceEnclosure:[val(lo),val(hi)]});
 }
 let checks=0;
 for(let n=1;n<=8;n++){
  const alpha=Array.from({length:n},(_,i)=>Q(256n**BigInt(i)));
  const P=t=>div(sum(alpha.map(a=>div(t,add(t,a)))),Q(n));
  for(let i=0;i<n;i++)for(let j=0;j<n;j++){
   let m=alpha[i],v=mul(Q(2),alpha[j]);
   let l=div(sub(P(v),P(m)),sub(v,m));
   let rhs=div(sum(alpha.map(a=>div(a,mul(add(m,a),add(v,a))))),Q(n));
   assert(eq(l,rhs),"exact Loewner divided difference");checks++;
  }
 }
 // Geometric-series bounds used in the lower bound: sqrt(256)=16;
 // sqrt(2)<3/2 and sqrt(2)>7/5.
 assert(gt(sub(Q(1,2),Q(2,15)),Q(1,3)),"first factor");
 assert(gt(sub(Q(7,15),Q(3,15)),Q(1,4)),"second factor");
 assert(gt(Q(2),add(Q(3,2),Q(2,5))),"error norm");
 let seed=38429;const rand=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/4294967296};let maxError=0;
 for(let j=0;j<100;j++){
  const rates=Array.from({length:30},()=>Math.exp(16*rand()-8)).sort((a,b)=>a-b),w=rates.map(()=>rand()),tot=w.reduce((a,b)=>a+b,0);for(let i=0;i<w.length;i++)w[i]/=tot;
  const m=5+j%20,low=[];let t=0,i=0;for(let k=0;k<m;k++){while(i<rates.length-1&&t+w[i]<=k/m){t+=w[i];i++}low.push(rates[i])}
  let mean=rates.reduce((s,x,i)=>s+x*w[i],0),reduced=low.reduce((a,b)=>a+b,0)/m;assert(reduced<=mean+1e-10,"mean rate contraction");
  for(let k=0;k<80;k++){let x=Math.exp(20*rand()-10);for(const f of [a=>x/(x+a),a=>Math.exp(-x*a)]){
   let p=rates.reduce((s,a,i)=>s+w[i]*f(a),0),q=low.reduce((s,a)=>s+f(a),0)/m;assert(q>=p-1e-12&&q-p<=1/m+1e-12,"quantile bound");maxError=Math.max(maxError,(q-p)*m);
  }}
 }
 return {exactLoadedWitnesses:out,exactLoewnerIdentities:checks,quantileCases:100,quantileEvaluations:16000,maxErrorOverBound:maxError};
}
console.log(JSON.stringify(verify(),null,2));
