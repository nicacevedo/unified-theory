// Independent deterministic floating-point checks. Run: node 04_Experiments/track_ii_unification_check.js
function verifyTrackII(){
  let seed=18491,count=0,maxResidual=0;
  const rand=()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
  const check=(a,b,tol=5e-10)=>{const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));maxResidual=Math.max(maxResidual,e);if(e>tol)throw Error(`${a} != ${b} (${e})`)};
  const assert=(p,msg)=>{if(!p)throw Error(msg)};
  const sum=a=>a.reduce((s,v)=>s+v,0);
  const mat=(n,m)=>Array.from({length:n},()=>Array(m).fill(0));
  function generator(Q){for(let i=0;i<Q.length;i++)Q[i][i]=-sum(Q[i].filter((_,j)=>i!==j));return Q}
  function stationary(Q){
    const n=Q.length,L=Array.from({length:n},(_,i)=>[...Q.map(r=>r[i]),0]);L[n-1]=[...Array(n).fill(1),1];
    for(let j=0;j<n;j++){let p=j;for(let i=j+1;i<n;i++)if(Math.abs(L[i][j])>Math.abs(L[p][j]))p=i;[L[j],L[p]]=[L[p],L[j]];const v=L[j][j];assert(Math.abs(v)>1e-13,"singular");for(let k=j;k<=n;k++)L[j][k]/=v;for(let i=0;i<n;i++)if(i!==j){const a=L[i][j];for(let k=j;k<=n;k++)L[i][k]-=a*L[j][k]}}
    const p=L.map(r=>r[n]);check(sum(p),1);for(let j=0;j<n;j++)check(sum(p.map((v,i)=>v*Q[i][j])),0);return p;
  }
  const sign=(x,i)=>((x>>i)&1)?1:-1;
  const parity=(x,n)=>Array.from({length:n},(_,i)=>sign(x,i)).reduce((a,b)=>a*b,1);
  function binaryDevice(n,r,gamma,eta,kind){
    const nx=2**n,nz=kind==="joint"?2:nx,N=nx*nz,Q=mat(N,N);
    const E=(x,z)=>kind==="joint"?-Math.atanh(eta)*parity(x,n)*sign(z,0):-Math.atanh(eta)*sum(Array.from({length:n},(_,i)=>sign(x,i)*sign(z,i)));
    for(let x=0;x<nx;x++)for(let z=0;z<nz;z++){
      const i=x*nz+z;
      for(let k=0;k<n;k++)Q[i][(x^(1<<k))*nz+z]=r/2;
      if(kind==="joint")Q[i][x*nz+(z^1)]=gamma*(1-eta*parity(x,n)*sign(z,0))/2;
      else for(let k=0;k<n;k++)Q[i][x*nz+(z^(1<<k))]=gamma*(1-eta*sign(x,k)*sign(z,k))/2;
    }
    generator(Q);const p=stationary(Q),mass=Array(nz).fill(0),moment=Array(nz).fill(0);let work=0,A=0,heat=0;
    for(let x=0;x<nx;x++)for(let z=0;z<nz;z++){
      const i=x*nz+z;mass[z]+=p[i];moment[z]+=p[i]*parity(x,n);
      for(let k=0;k<n;k++)work+=p[i]*(r/2)*(E(x^(1<<k),z)-E(x,z));
      for(let zp=0;zp<nz;zp++)if(zp!==z&&Q[i][x*nz+zp]>0){
        const k=Q[i][x*nz+zp],rev=Q[x*nz+zp][i];check(Math.log(k/rev),E(x,z)-E(x,zp));A+=p[i]*k;heat+=p[i]*k*Math.log(k/rev);
      }
    }
    check(work,heat);return {C:sum(moment.map((v,i)=>v*v/mass[i])),w:work/r,A:A/r};
  }
  for(let i=0;i<30;i++){
    const n=2+i%2,r=.5+rand(),eta=.1+.8*rand(),gamma=.5+8*rand();
    const a=binaryDevice(n,r,gamma,eta,"joint"),q=gamma/(gamma+n*r);
    check(a.C,(eta*q)**2);check(a.w,n*q*eta*Math.atanh(eta));check(a.A,gamma*(1-eta*eta*q)/(2*r));count++;
    const b=binaryDevice(n,r,gamma,eta,"local"),q0=gamma/(gamma+r),c=(eta*q0)**2;
    check(b.C,c**n);check(b.w,n*q0*eta*Math.atanh(eta));check(b.A,n*gamma*(1-eta*eta*q0)/(2*r));assert(b.C<=3*b.w/(4*n)+1e-12,"local efficiency");count++;
  }
  // Full-support posterior ensembles under a reversible strongly lumpable Q
  // (two classes of two input states with uniform stationary distribution).
  const phi=(s,t)=>s*Math.log(s/t)-s+t;
  function terms(Q,pi,U){
    let ell=0,V=0;
    for(let i=0;i<U[0].length;i++)for(let x=0;x<Q.length;x++){
      const dx=sum(U.map((row,y)=>row[i]*Q[y][x]));V+=Math.abs(dx);
      for(let y=0;y<Q.length;y++)if(x!==y&&Q[x][y]>0)ell+=pi[x]*Q[x][y]*phi(U[x][i]/pi[x],U[y][i]/pi[y]);
    }return {ell,V};
  }
  for(let i=0;i<100;i++){
    const a=.1+rand(),b=.1+rand(),k=.1+rand(),l=.1+rand(),Q=generator([[0,a,k,l],[a,0,l,k],[k,l,0,b],[l,k,b,0]]),qb=generator([[0,k+l],[k+l,0]]),pi=[.25,.25,.25,.25],pib=[.5,.5];
    const U=pi.map(p=>{let v=Array.from({length:2+i%3},()=>.1+rand());return v.map(x=>p*x/sum(v))});
    const Ub=[U[0].map((v,j)=>v+U[1][j]),U[2].map((v,j)=>v+U[3][j])],t=terms(Q,pi,U),u=terms(qb,pib,Ub);
    assert(t.ell+1e-12>=u.ell&&t.V+1e-12>=u.V,"quotient lower bound");
    const lift=[Ub[0],Ub[0],Ub[1],Ub[1]].map(row=>row.map(v=>v/2)),v=terms(Q,pi,lift);
    check(v.ell,u.ell);check(v.V,u.V);count++;
  }
  // Finite explicit strict separation, not a global search.
  const witness=binaryDevice(2,1,20,.2,"joint");
  check(witness.C,4/121);check(witness.w,2*Math.log(1.5)/11);check(witness.A,106/11);
  const localUpper=3*witness.w/8;
  assert(witness.C>localUpper,"strict separation");
  count++;
  // Same MSE operator but different classification risk, full-support finite posteriors.
  check(.4**2,.25*.8**2);assert((1-.4)/2<(1-.25*.8)/2,"operator insufficient");count++;
  return {checks:count,maxScaledResidual:maxResidual,witness:{...witness,localUpper,strictGap:witness.C-localUpper}};
}
console.log(JSON.stringify(verifyTrackII(),null,2));
