// Node >=18; pinned network or offline reproduction of public trace diagnostics.
const fs = require("node:fs/promises");
const pathUtil = require("node:path");
// Statistical routines executed on GitHub connector file contents; this HTTP wrapper
// was not executed in the restricted research runtime. No third-party packages.
// Descriptive diagnostics, not formal goodness-of-fit p-values.
const crypto = require("node:crypto");
function dwellStats(t){const a=t.split(/\r?\n/).map(x=>x.trim()).filter(x=>x&&!x.startsWith("%")).map(Number);if(a.some(x=>!Number.isFinite(x)||x<=0))throw Error("invalid dwell");const n=a.length,mean=a.reduce((s,x)=>s+x,0)/n,cv=Math.sqrt(a.reduce((s,x)=>s+(x-mean)**2,0)/n)/mean;const sorted=[...a].sort((x,y)=>x-y);let D=0;for(let i=0;i<n;i++){const F=1-Math.exp(-sorted[i]/mean);D=Math.max(D,Math.abs(i/n-F),Math.abs((i+1)/n-F))}return {n,mean,cv,rate:1/mean,descriptiveKS:D}}
function traceStats(t){const a=t.replace(/^\uFEFF/,"").trim().split(/\r?\n/).map(Number);if(a.some(x=>!Number.isFinite(x)))throw Error("invalid trace");const sorted=[...a].sort((x,y)=>x-y);return [.25,.5,.75].map(q=>{const threshold=sorted[Math.floor(q*(a.length-1))],v=a.map(x=>+(x>threshold)),p=v.reduce((s,x)=>s+x,0)/v.length;function ac(k){let num=0,den=0;for(let i=0;i<v.length-k;i++){num+=(v[i]-p)*(v[i+k]-p);den+=(v[i]-p)**2}return num/den}const r=ac(1);return {n:a.length,q,threshold,p,r,lags:[10,20,50,100].map(k=>({k,observed:ac(k),markov:r**k}))}})}
const inputs=[
  [
    "ChristianGebhardt/Hidden-Markury",
    "examples/sim_190628_100337_level1/dwellTimes_state_1.txt",
    "eb04016617f2129be795481d8809d935bf588cce"
  ],
  [
    "ChristianGebhardt/Hidden-Markury",
    "examples/sim_190628_100337_level1/dwellTimes_state_2.txt",
    "062db4b76f43acae7d471fb08bdd83f4674a32d9"
  ],
  [
    "RichardBJ/Deep-Channel",
    "Random datasets/raw unseen biological data.csv",
    "1c8f61500b04691074869028805cbb13fe474f76"
  ]
];
function verifyBlob(b,sha){
  const hash=crypto.createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex");
  if(hash!==sha)throw Error("blob mismatch: "+sha);
  return b;
}
async function loadBlob(repo,sha,offlineDir){
  if(offlineDir)return verifyBlob(await fs.readFile(pathUtil.join(offlineDir,sha)),sha);
  const r=await fetch("https://api.github.com/repos/"+repo+"/git/blobs/"+sha,{headers:{Accept:"application/vnd.github+json"}});
  if(!r.ok)throw Error("GitHub "+r.status);
  const blob=await r.json();
  return verifyBlob(Buffer.from(blob.content,"base64"),sha);
}
async function main(){
  const args=process.argv.slice(2);
  if(args.length!==0 && (args.length!==2 || args[0]!=="--offline-dir"))throw Error("usage: node analyze_public_pulse_traces.js [--offline-dir DIRECTORY]");
  const offlineDir=args.length?args[1]:null;
  for(let i=0;i<inputs.length;i++){
    const [repo,path,sha]=inputs[i];const b=await loadBlob(repo,sha,offlineDir);
    console.log(repo,path,JSON.stringify(i<2?dwellStats(b.toString("utf8")):traceStats(b.toString("utf8")),null,2));
  }
}
if(require.main===module)main().catch(e=>{console.error(e);process.exitCode=1});
module.exports={loadBlob,verifyBlob,dwellStats,traceStats,inputs};
