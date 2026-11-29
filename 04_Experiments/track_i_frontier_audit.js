// Deterministic floating-point checks; independent of existing Python code.
// Run: node 04_Experiments/track_i_frontier_audit.js
function runChecks() {
  let seed=991,count=0,maxerr=0;
  const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
  const check=(a,b)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));maxerr=Math.max(maxerr,e);if(e>2e-10)throw Error(`${a} != ${b}`)};
  const zero=n=>Array(n).fill(0),mat=(n,m)=>Array.from({length:n},()=>zero(m)),sum=a=>a.reduce((s,x)=>s+x,0);
  const generator=Q=>{for(let i=0;i<Q.length;i++)Q[i][i]=-sum(Q[i].filter((_,j)=>j!==i));return Q};
  function solve(Q){
    const n=Q.length,A=Array.from({length:n},(_,i)=>[...Q.map(row=>row[i]),0]);A[n-1]=[...Array(n).fill(1),1];
    for(let j=0;j<n;j++){let p=j;for(let i=j+1;i<n;i++)if(Math.abs(A[i][j])>Math.abs(A[p][j]))p=i;[A[j],A[p]]=[A[p],A[j]];const x=A[j][j];if(Math.abs(x)<1e-13)throw Error("singular");for(let k=j;k<=n;k++)A[j][k]/=x;for(let i=0;i<n;i++)if(i!==j){const q=A[i][j];for(let k=j;k<=n;k++)A[i][k]-=q*A[j][k];}}
    return A.map(row=>row[n]);
  }
  function verify(Q,P,K,E,expectedA,expectedW,unique=true) {
    const d=Q.length,n=P[0].length,N=d*n,J=mat(N,N);
    let activity=0,work=0,heat=0;
    for(let x=0;x<d;x++)for(let i=0;i<n;i++){
      for(let y=0;y<d;y++)if(y!==x){J[x*n+i][y*n+i]=Q[x][y];work+=P[x][i]*Q[x][y]*(E[y][i]-E[x][i]);}
      for(let j=0;j<n;j++)if(j!==i&&K[x][i][j]>0){const k=K[x][i][j],rev=K[x][j][i];J[x*n+i][x*n+j]=k;check(Math.log(k/rev),E[x][i]-E[x][j]);activity+=P[x][i]*k;heat+=P[x][i]*k*Math.log(k/rev);}
    }
    generator(J);const p=P.flat();
    for(let j=0;j<N;j++)check(sum(p.map((v,i)=>v*J[i][j])),0);
    if(unique){const ps=solve(J);ps.forEach((v,i)=>check(v,p[i]));}
    check(sum(p),1);check(activity,expectedA);check(work,expectedW);check(heat,expectedW);count++;
  }
  // Arbitrary irreducible, generally nonreversible signals and positive posterior ensembles.
  for(let trial=0;trial<120;trial++){
    const d=2+trial%4,n=2+trial%5,Q=generator(Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>i===j?0:.2+rand()*2)));
    const pi=solve(Q),P=pi.map(v=>{let w=Array.from({length:n},()=>.2+rand());return w.map(x=>v*x/sum(w))});
    const div=Array.from({length:d},(_,x)=>Array.from({length:n},(_,i)=>sum(P.map((row,y)=>row[i]*Q[y][x]))));
    const V=sum(div.flat().map(Math.abs)),z=.1+.7*rand(),A=V/(2*z),g=Math.atanh(z);
    const K=Array.from({length:d},()=>mat(n,n)),E=P.map((row,x)=>row.map((p,i)=>-Math.log(p)+g*Math.sign(div[x][i])));
    let ell=0;for(let x=0;x<d;x++)for(let i=0;i<n;i++)ell-=div[x][i]*Math.log(P[x][i]/pi[x]);
    for(let x=0;x<d;x++){const S=sum(div[x].map(v=>Math.max(v,0)));for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(div[x][i]>0&&div[x][j]<0){const f=div[x][i]*(-div[x][j])/S;K[x][i][j]=f*(1/z+1)/(2*P[x][i]);K[x][j][i]=f*(1/z-1)/(2*P[x][j]);}}
    verify(Q,P,K,E,A,ell+V*g);
  }
  // Prepared gates: verify actual rates, signal work and exact modulation span.
  for(let trial=0;trial<160;trial++){
    const r=.2+2*rand(),p=.05+.9*rand(),a=.05+.85*rand(),v=p*a,C=p*a*a,z=.05+.85*rand(),A=r*v/(2*z);
    const eta=(a+z)/(1+a*z),g=Math.atanh(eta),gamma=r*a/(eta-a);
    const Q=[[-r/2,r/2],[r/2,-r/2]],P=[],K=[],E=[];
    for(const x of [-1,1]){P.push([p*(1-a*x)/4,(1-p)/2,p*(1+a*x)/4]);const k=mat(3,3);k[0][2]=gamma*(1+eta*x)/2;k[2][0]=gamma*(1-eta*x)/2;K.push(k);E.push([g*x,0,-g*x]);}
    const w=v*(Math.atanh(a)+Math.atanh(z));verify(Q,P,K,E,A,r*w,false);
    const gs=E[0].map((e,i)=>e-E[1][i]);check(Math.max(...gs)-Math.min(...gs),4*w/v);check(C,v*a);
  }
  // Regression for the factor-of-two feasibility typo in the rate-capped d-state frontier.
  const d=3,k=1,t=.5,A=1.5,Kcap=10,uplus=(1+(d-1)*t)/d**2,uminus=(1-t)/d**2,j=k*t/d;
  const B=Math.min((A/(d*(d-1))-j)/2,Kcap*uminus-j,Kcap*uplus/(d-1));
  if(!(B>0&&A>k*(d-1)*t&&A<2*k*(d-1)*t))throw Error("threshold regression");
  const P=Array.from({length:d},(_,x)=>Array.from({length:d},(_,i)=>x===i?uplus:uminus));
  const Q=generator(Array.from({length:d},(_,x)=>Array.from({length:d},(_,y)=>x===y?0:k)));
  const E=P.map((row,x)=>row.map((_,i)=>i===x?-Math.log((j+B)*uplus/(B*uminus)):0));
  const K=Array.from({length:d},(_,x)=>{let q=mat(d,d);for(let i=0;i<d;i++)if(i!==x){q[i][x]=(j+B)/uminus;q[x][i]=B/uplus;}return q;});
  const actualA=d*(d-1)*(j+2*B),w=k*(d-1)*t*Math.log(uplus/uminus)+d*(d-1)*j*Math.log((j+B)/B);
  verify(Q,P,K,E,actualA,w);
  for(const q of K)for(const row of q)if(sum(row)>Kcap+1e-12)throw Error("rate cap");
  return {checks:count,max_relative_or_absolute_residual:maxerr,threshold_regression:{B,activity:actualA,work:w}};
}
console.log(JSON.stringify(runChecks(), null, 2));
