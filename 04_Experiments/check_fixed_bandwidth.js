// Exact finite checks for fixed-bandwidth theorem.
function check(){
 const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
 const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(!b)throw Error("division by zero");if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]),div=(a,b)=>F(a[0]*b[1],a[1]*b[0]),abs=a=>a[0]<0n?neg(a):a;
 const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],ge=(a,b)=>a[0]*b[1]>=b[0]*a[1],pow=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n)),sum=a=>a.reduce(add,F(0)),prod=a=>a.reduce(mul,F(1));
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let inverseChecks=0,responseChecks=0;
 for(let n=2;n<=9;n++){
  const a=Array.from({length:n},(_,i)=>add(F(1),F(i,n-1)));
  for(const off of [3,5]){
   const x=Array.from({length:n},(_,i)=>add(F(off),F(i,n-1)));
   const C=x.map(u=>a.map(v=>div(F(1),add(u,v))));
   const inv=a.map((v,j)=>x.map((u,i)=>{
    let num=mul(prod(a.map(t=>add(u,t))),prod(x.map(t=>add(v,t))));
    let den=mul(add(u,v),mul(prod(x.filter((_,k)=>k!==i).map(t=>sub(u,t))),prod(a.filter((_,k)=>k!==j).map(t=>sub(v,t)))));
    return div(num,den);
   }));
   for(let i=0;i<n;i++)for(let j=0;j<n;j++){
    assert(eq(sum(C[i].map((v,k)=>mul(v,inv[k][j]))),F(i===j?1:0)),"inverse");
    assert(ge(F(48n**BigInt(2*n)),abs(inv[i][j])),"bound");inverseChecks++;
   }
  }
 }
 for(let d=1;d<=12;d++){
  const n=d+1,binom=(n,k)=>{let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);return r};
  const a=Array.from({length:n+1},(_,i)=>add(F(1),F(i,n))),w=a.map((_,i)=>F(binom(n,i),2n**BigInt(n-1)));
  const integ=(f,p)=>sum(a.map((t,i)=>i%2===p?mul(w[i],f(t)):F(0)));
  for(let k=0;k<=d;k++)assert(eq(integ(t=>pow(t,k),0),integ(t=>pow(t,k),1)),"moment equality");
  const b=mul(F(2),pow(F(5,17),d+1));
  for(const l of [F(3),F(7,2),F(4),F(5),F(6)]){
   assert(ge(b,abs(sub(integ(t=>div(l,add(l,t)),0),integ(t=>div(l,add(l,t)),1)))),"response bound");responseChecks++;
  }
 }
 return {inverseChecks,responseChecks};
}
console.log(JSON.stringify(check(),null,2));
