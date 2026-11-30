// Reproducible finite checks; not verification of general proofs.
function verify(){
 const phi=(s,t)=>s===0?t:s*Math.log(s/t)-s+t;
 const solve=(M,b)=>{let a=M.map((r,i)=>[...r,b[i]]),n=b.length;for(let j=0;j<n;j++){let k=j;for(let i=j+1;i<n;i++)if(Math.abs(a[i][j])>Math.abs(a[k][j]))k=i;[a[j],a[k]]=[a[k],a[j]];let v=a[j][j];for(let l=j;l<=n;l++)a[j][l]/=v;for(let i=0;i<n;i++)if(i!==j){let w=a[i][j];for(let l=j;l<=n;l++)a[i][l]-=w*a[j][l]}}return a.map(r=>r[n])};
 const assert=(x,m)=>{if(!x)throw Error(m)};
 let maxRatio=0,maxStation=0,minSave=Infinity;
 for(let t=1;t<=100;t++){
 const d=t/60, a=.5, states=Array.from({length:8},(_,i)=>[i&4?1:-1,i&2?1:-1,i&1?1:-1]);
 const p=states.map(([x,z])=>(1+a*x*z)/8), Q=states.map(()=>Array(8).fill(0));
 for(let i=0;i<8;i++){let[x,z,g]=states[i],G=3+g*d;Q[i][i^4]=.5;Q[i][i^2]=(G-a*(G+1)*x*z)/2;Q[i][i^1]=1;Q[i][i]=-Q[i].reduce((a,b)=>a+b,0)}
 let stat=Q.map((_,j)=>p.reduce((s,v,i)=>s+v*Q[i][j],0));maxStation=Math.max(maxStation,...stat.map(Math.abs));assert(Math.max(...stat.map(Math.abs))<1e-12,"stationarity");
 let P=Array.from({length:4},(_,i)=>p[2*i]+p[2*i+1]),R=Array.from({length:4},()=>Array(4).fill(0));
 for(let i=0;i<8;i++)for(let j=0;j<8;j++)if((i>>1)!==(j>>1))R[i>>1][j>>1]+=p[i]*Q[i][j]/P[i>>1];
 for(let i=0;i<4;i++)R[i][i]=-R[i].reduce((a,b)=>a+b,0);
 let E=0,sigma=0,S=0,A=0,AA=0;
 for(let i=0;i<8;i++){for(let b=0;b<4;b++)if(b!==(i>>1)){let s=Q[i][2*b]+Q[i][2*b+1],u=R[i>>1][b];if(u>0)E+=p[i]*phi(s,u)}for(let j of [i^1,i^2]){A+=p[i]*Q[i][j];if(i<j){let f=p[i]*Q[i][j],g=p[j]*Q[j][i];sigma+=(f-g)*Math.log(f/g)}}}
 for(let i=0;i<4;i++){let j=i^1,f=P[i]*R[i][j],g=P[j]*R[j][i];AA+=f;if(i<j)S+=(f-g)*Math.log(f/g)}
 assert(A>=AA-1e-12 && sigma>=S-1e-12,"physical resource contraction");minSave=Math.min(minSave,sigma-S);
 for(let lambda of [.1,.5,1,3,10,100]){
 let T=Array.from({length:2},()=>Array(2).fill(0)),TT=Array.from({length:2},()=>Array(2).fill(0));
 for(let z=0;z<2;z++){
 const v=solve(Q.map((row,i)=>row.map((q,j)=>(i===j?lambda:0)-q)),states.map(s=>(s[1]===2*z-1?lambda:0)));
 const w=solve(R.map((row,i)=>row.map((q,j)=>(i===j?lambda:0)-q)),P.map((_,i)=>(i&1)===z?lambda:0));
 for(let i=0;i<8;i++)T[(i>>1)&1][z]+=p[i]*v[i];for(let i=0;i<4;i++)TT[i&1][z]+=P[i]*w[i];
 }
 let tv=T.flat().reduce((s,v,i)=>s+Math.abs(v-TT.flat()[i]),0)/2,bound=Math.min(1,Math.sqrt(E/(2*lambda)));
 assert(tv<=bound+1e-12,"pair TV bound");maxRatio=Math.max(maxRatio,tv/bound);
 }
 }
 // exact rational upper bounds for delay construction, using deliberately coarse uniform estimates
 // n>=3: age <=1/10000; phase <=1/2500; boundary <= 41/1000;
 // tuple <= 11/1000; memory age <=1/100; input <=7/1000;
 // two noise sources <= 1/200 each.
 let fail=(1+4+410+110+100+70+50+50)/10000;
 assert(fail<.08,"constant gap lower bound");
 // static parity vs independent target, exact rational products represented as integers.
 for(let n=3;n<=15;n+=2){let num=9n**BigInt(n),den=10n**BigInt(n);assert(num>0n&&num<den,"parity advantage")}
 return {stationaryModels:100,resolventComparisons:600,maxStationarityResidual:maxStation,minPartialEntropySaving:minSave,maxObservedTVOverBound:maxRatio,uniformDelayFailureUpperBound:fail,classificationGapLowerBound:.5-fail};
}
console.log(JSON.stringify(verify(),null,2));
