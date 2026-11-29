// No dependencies. Run: node 04_Experiments/multitask_architecture_check.js
// BigInt rational arithmetic certifies the inherited witness; floating-point checks are separate.
function checkResearch(){
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t}return a||1n};
  const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}if(!b)throw Error("zero denominator");const g=gcd(a,b);return [a/g,b/g]};
  const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), neg=a=>F(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
  const lt=(a,b)=>a[0]*b[1]<b[0]*a[1], eq=(a,b)=>a[0]*b[1]===b[0]*a[1], num=a=>Number(a[0])/Number(a[1]),sum=a=>a.reduce(add,F(0)),assert=(q,m)=>{if(!q)throw Error(m)};
  const point=a=>[a,a],plus=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],minus=(a,b)=>[sub(a[0],b[1]),sub(a[1],b[0])],scale=(a,b)=>lt(b,F(0))?[mul(a[1],b),mul(a[0],b)]:[mul(a[0],b),mul(a[1],b)];
  const square=a=>{let x=mul(a[0],a[0]),y=mul(a[1],a[1]);return [!lt(F(0),a[0])&&!lt(a[1],F(0))?F(0):lt(x,y)?x:y,lt(x,y)?y:x]};
  function expMinus(x,N=36){let t=F(1),s=t;for(let k=1;k<=N;k++){t=div(mul(t,x),F(k));s=add(s,t)}let next=div(mul(t,x),F(N+1)),tail=div(next,sub(F(1),div(x,F(N+2))));return {bounds:[div(F(1),add(s,tail)),div(F(1),s)],tail}}
  // Exact rational verification of the inherited kinetic-only witness.
  const p=[F(5,31),F(16,93),F(1,6),F(4,31),F(19,93),F(1,6)];
  const q2=[[-5,2,2,1,0,0],[2,-5,2,0,1,0],[2,2,-5,0,0,1],[1,0,0,-7,4,2],[0,1,0,2,-5,2],[0,0,1,2,2,-5]].map(r=>r.map(BigInt));
  assert(eq(sum(p),F(1)),"mass");for(let j=0;j<6;j++)assert(eq(sum(p.map((v,i)=>mul(v,F(q2[i][j],2)))),F(0)),"stationarity");
  let activity=F(0);for(let i=0;i<6;i++)for(let j=0;j<6;j++)if(i!==j&&Math.floor(i/3)===Math.floor(j/3))activity=add(activity,mul(p[i],F(q2[i][j],2)));
  assert(eq(activity,F(66,31)),"activity");assert(eq(sub(mul(p[3],F(2)),p[4]),F(5,93)),"fuel current");
  // P=I+Q/4, h=1/2: uniformization with Poisson parameter 2.
  const B=q2.map((row,i)=>row.map((v,j)=>v+(i===j?8n:0n)));
  const N=36,ex=expMinus(F(2),N);
  let Bk=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>i===j?1n:0n)),fact=1n,den=1n;
  let accum=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>F(i===j?1:0)));
  for(let k=1;k<=N;k++){Bk=Bk.map(row=>Array.from({length:6},(_,j)=>row.reduce((s,v,i)=>s+v*B[i][j],0n)));fact*=BigInt(k);den*=4n;for(let i=0;i<6;i++)for(let j=0;j<6;j++)accum[i][j]=add(accum[i][j],F(Bk[i][j],den*fact))}
  const transition=accum.map(row=>row.map(v=>[mul(v,ex.bounds[0]),add(mul(v,ex.bounds[1]),ex.tail)]));
  const rho=expMinus(F(1,2)).bounds, rho2=expMinus(F(1)).bounds;
  let numerator=point(F(0));
  for(let z=0;z<3;z++){let e=point(F(0)),mass=add(p[z],p[z+3]);for(let i=0;i<6;i++)for(const j of [z,z+3])e=plus(e,scale(transition[i][j],mul(p[i],F((i<3)===(j<3)?1:-1))));
    numerator=plus(numerator,scale(square(minus(e,scale(rho,mass))),div(F(1),mass)))}
  const D=[div(numerator[0],sub(F(1),rho2[0])),div(numerator[1],sub(F(1),rho2[1]))];
  assert(lt(F(90675238118855n,10000000000000000000n),D[0])&&lt(D[1],F(90675238118857n,10000000000000000000n)),"exact history enclosure");
  // Rational supporting inequality F(s)>=0.7s+s^2: convex polynomial tangent at 2/3.
  let x=F(2,3),pow=F(1),g=neg(x),slope=F(-1);
  for(let k=0;k<6;k++){g=add(g,div(pow,F(2*k+1)));if(k>0)slope=add(slope,div(mul(F(k),div(pow,x)),F(2*k+1)));pow=mul(pow,x)}
  assert(lt(F(7,10),sub(g,mul(slope,x)))&&lt(F(7,10),add(g,mul(slope,sub(F(1),x)))),"supporting polynomial tangent");
  // e^(13/8)>5 by 6 positive Taylor terms; atanh(1/40) <= (1/40)/(1-1/1600).
  let term=F(1),esum=term;for(let k=1;k<=5;k++){term=div(mul(term,F(13,8)),F(k));esum=add(esum,term)}
  const workUpper=add(F(13,16),F(40,1599));
  assert(lt(F(5),esum)&&lt(workUpper,F(17,20)),"integrated strict separation");
  // Explicit 4x4 posterior device with rates 41 and 39/5.
  let w=0,act=0,heat=0,maxResidual=0,cs=[0,0,0],mom=Array.from({length:4},()=>[0,0,0]),mass=Array(4).fill(0),Q=Array.from({length:16},()=>Array(16).fill(0)),pr=[];
  const energy=(x,z)=>x===z?-Math.log(205/39):0, sign=(x,k)=>x&(1<<k)?1:-1;
  for(let x=0;x<4;x++)for(let z=0;z<4;z++){let i=4*x+z,p0=x===z?5/32:1/32;pr.push(p0);mass[z]+=p0;for(let k=0;k<2;k++){let xp=x^(1<<k);Q[i][4*xp+z]=.5;w+=p0*.5*(energy(xp,z)-energy(x,z));mom[z][k]+=p0*sign(x,k)}mom[z][2]+=p0*sign(x,0)*sign(x,1);
    if(x===z){for(let k=0;k<2;k++)Q[i][4*x+(z^(1<<k))]=39/5}else if((x^z)===1||(x^z)===2)Q[i][4*x+x]=41;
    Q[i][i]=-Q[i].reduce((a,b)=>a+b,0)}
  const check=(a,b)=>{let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));maxResidual=Math.max(maxResidual,e);assert(e<1e-10,`${a} != ${b}`)};
  for(let j=0;j<16;j++)check(pr.reduce((s,p0,i)=>s+p0*Q[i][j],0),0);
  for(let i=0;i<16;i++)for(let j=0;j<16;j++)if(i!==j&&Math.floor(i/4)===Math.floor(j/4)&&Q[i][j]){act+=pr[i]*Q[i][j];heat+=pr[i]*Q[i][j]*Math.log(Q[i][j]/Q[j][i]);check(Math.log(Q[i][j]/Q[j][i]),energy(Math.floor(i/4),i%4)-energy(Math.floor(j/4),j%4))}
  for(let z=0;z<4;z++)for(let k=0;k<3;k++)cs[k]+=mom[z][k]**2/mass[z];
  cs.forEach(c=>check(c,.25));check(w,.5*Math.log(5)+Math.atanh(1/40));check(heat,w);check(act,20);
  // General orbit formulas: independent edge enumeration and conditional KL, 200 positive posteriors.
  let seed=18931,rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
  for(let t=0;t<200;t++){let p=Array.from({length:4},()=>.01+rand());let S=p.reduce((a,b)=>a+b);p=p.map(v=>v/S);let a=0,b=0,c=0,l=0,V=0;
    for(let x=0;x<4;x++){a+=p[x]*sign(x,0);b+=p[x]*sign(x,1);c+=p[x]*sign(x,0)*sign(x,1);V+=Math.abs((p[x^1]+p[x^2]-2*p[x])/2);for(let k=0;k<2;k++)if(x<(x^(1<<k))){let y=x^(1<<k);l+=.5*(p[x]-p[y])*Math.log(p[x]/p[y])}}
    check(V,Math.max(Math.abs(a),Math.abs(b),2*Math.abs(c),(Math.abs(a)+Math.abs(b)+2*Math.abs(c))/2));
    let lc=0;for(let k=0;k<2;k++)for(let x=0;x<4;x++)if(x<(x^(1<<k))){let y=x^(1<<k),m=(p[x]-p[y])/(p[x]+p[y]);lc+=(p[x]+p[y])*m*Math.atanh(m)}check(l,lc);
    assert(l+1e-12>=a*Math.atanh(a)+b*Math.atanh(b),"marginal learning");
  }
  return {rational_history_witness:{proven_decimal_interval:["0.0000090675238118855","0.0000090675238118857"],activity:"66/31",work:"(5/93) ln 2"},integrated:{capacities:cs,work:w,activity:act,portfolio_lower:.85,work_upper_rational:num(workUpper),gap:.85-w},orbitChecks:200,maxScaledResidual:maxResidual,rationalChecks:"passed"};
}
console.log(JSON.stringify(checkResearch(),null,2));

function verifyHybrid(){
 const pop=x=>(x&1)+((x>>1)&1),sign=(x,t)=>pop(x&t)%2?-1:1,chars=[1,2,3],N=32;
 let seed=61991,rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296),maxResidual=0;
 function check(a,b){let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));maxResidual=Math.max(maxResidual,e);if(e>1e-10)throw Error(`${a} != ${b}`)}
 function calc(g,eta){
  const q=[1],xor=[0];for(let s=1;s<8;s++){let t=0,num=0,den=0;for(let i=0;i<3;i++)if(s&(1<<i)){t^=chars[i];num+=g[i]*eta[i]*q[s^(1<<i)];den+=g[i]}xor[s]=t;q[s]=num/(den+pop(t))}
  const C=chars.map((_,i)=>{let a=q[1<<i],b=q[7^(1<<i)],d=q[7];return (a*a+b*b-2*a*b*d)/(1-d*d)});
  const w=g.reduce((s,_,i)=>s+pop(chars[i])*q[1<<i]*Math.atanh(eta[i]),0),A=g.reduce((s,v,i)=>s+v*(1-eta[i]*q[1<<i])/2,0);
  const Q=Array.from({length:N},()=>Array(N).fill(0)),E=(x,z)=>-g.reduce((s,_,i)=>s+Math.atanh(eta[i])*sign(x,chars[i])*(((z>>i)&1)?-1:1),0);
  for(let x=0;x<4;x++)for(let z=0;z<8;z++){let j=8*x+z;for(let i=0;i<2;i++)Q[j][8*(x^(1<<i))+z]=.5;for(let i=0;i<3;i++)Q[j][8*x+(z^(1<<i))]=g[i]*(1-eta[i]*sign(x,chars[i])*(((z>>i)&1)?-1:1))/2;Q[j][j]=-Q[j].reduce((s,v)=>s+v)}
  const L=Array.from({length:N},(_,i)=>[...Q.map(row=>row[i]),0]);L[N-1]=[...Array(N).fill(1),1];
  for(let j=0;j<N;j++){let k=j;for(let i=j+1;i<N;i++)if(Math.abs(L[i][j])>Math.abs(L[k][j]))k=i;[L[k],L[j]]=[L[j],L[k]];let v=L[j][j];if(Math.abs(v)<1e-13)throw Error("singular");for(let t=j;t<=N;t++)L[j][t]/=v;for(let i=0;i<N;i++)if(i!==j){let a=L[i][j];for(let t=j;t<=N;t++)L[i][t]-=a*L[j][t]}}
  let p=L.map(row=>row[N]),mass=Array(8).fill(0),mom=Array.from({length:8},()=>Array(3).fill(0)),w0=0,A0=0;
  for(let x=0;x<4;x++)for(let z=0;z<8;z++){let j=8*x+z;mass[z]+=p[j];for(let i=0;i<3;i++){mom[z][i]+=p[j]*sign(x,chars[i]);A0+=p[j]*Q[j][8*x+(z^(1<<i))]}for(let i=0;i<2;i++)w0+=.5*p[j]*(E(x^(1<<i),z)-E(x,z))}
  C.forEach((v,i)=>check(v,mom.reduce((s,m,z)=>s+m[i]**2/mass[z],0)));check(w,w0);check(A,A0);
  return {C,w,A};
 }
 for(let t=0;t<40;t++)calc(Array.from({length:3},()=>.2+20*rand()),Array.from({length:3},()=>.02+.94*rand()));
 return {cases:41,maxResidual,candidate:calc([16,16,17],[.5,.5,.53])};
}
console.log(JSON.stringify(verifyHybrid(),null,2));
