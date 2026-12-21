import {readFileSync} from "node:fs";
import assert from "node:assert/strict";
const primes=[3,5,7,11,13,17,19];
function pow(q,n,p){let z=1;for(let j=0;j<n;j++)z=z*q%p;return z}
function endpointGuard(p,q,m,observed){
 let a=q,e=m,z=1;while(e>0){if(e&1)z=z*a%p;a=a*a%p;e>>=1;}
 return z===observed;
}
const B=(A,m,q,p)=>A.flatMap(x=>Array.from({length:m},(_,i)=>x*pow(q,i,p)%p));
const D=(A,m,q,p)=>A.map(x=>x*Array.from({length:m},(_,i)=>pow(q,i,p)).reduce((a,b)=>a+b,0)%p);
function denominator(A,p){
 const d=[1];for(const x of A){d.push(0);for(let j=d.length-1;j>0;j--)d[j]=(d[j]+p-x*d[j-1]%p)%p;}
 while(d.length>1&&d.at(-1)===0)d.pop();return d;
}
const equal=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
const checkNames=["first_order","full_output","endpoint"];
const summary=()=>({nominal_controls:0,reuse_attempts:0,valid_reuse:0,endpoint_mismatches:0,
 check:Object.fromEntries(checkNames.map(name=>[name,{caught:0,missed:0,invalid_rejections:0}]))});
const totals=summary(), rows=[], witnesses={};
for(const p of primes)for(const [map,F] of Object.entries({B,D})){
 const row=summary(), alph=[];
 for(let x=0;x<Math.min(p,6);x++){alph.push([x]);for(let y=x;y<Math.min(p,6);y++)alph.push([x,y]);}
 for(let q=1;q<p;q++)for(let m=2;m<=5;m++)for(let n=2;n<=5;n++)for(const A of alph){
  const expected=pow(q,m,p);
  const direct=denominator(F(A,m*n,q,p),p);
  const staged=denominator(F(F(A,n,expected,p),m,q,p),p);
  assert(equal(direct,staged));
  assert(endpointGuard(p,q,m,expected));
  row.nominal_controls++;row.reuse_attempts++;
  const observed=q;
  const fault=observed!==expected;
  if(fault)row.endpoint_mismatches++;else row.valid_reuse++;
  const actual=denominator(F(F(A,n,observed,p),m,q,p),p);
  const c={first_order:(direct[1]??0)!==(actual[1]??0),full_output:!equal(direct,actual),endpoint:!endpointGuard(p,q,m,observed)};
  for(const k of checkNames){
   if(fault)row.check[k][c[k]?"caught":"missed"]++;
   else if(c[k])row.check[k].invalid_rejections++;
  }
  if(fault&&A.some(x=>x)){
   const k=!c.full_output?"same_full_output":!c.first_order?"same_first_order":"first_order_sees";
   witnesses[k]??={p,map,m,n,q,expected,observed,A,direct,actual,checks:c};
  }
 }
 rows.push({p,map,...row});
 for(const key of ["nominal_controls","reuse_attempts","valid_reuse","endpoint_mismatches"])totals[key]+=row[key];
 for(const k of checkNames)for(const j of ["caught","missed","invalid_rejections"])totals.check[k][j]+=row.check[k][j];
}
assert.deepEqual([totals.nominal_controls,totals.reuse_attempts,totals.valid_reuse,totals.endpoint_mismatches],
 [56704,56704,10352,46352]);
assert.deepEqual(checkNames.map(k=>totals.check[k]),[
 {caught:33596,missed:12756,invalid_rejections:0},
 {caught:34058,missed:12294,invalid_rejections:0},
 {caught:46352,missed:0,invalid_rejections:0}
]);
const report={scope:"Published CP103-W finite-field formulas; no global ATG translation or third-party tool benchmark",
 inputs:{primes,alphabets:"all multisets of length 1 or 2 from 0 through min(p,6)-1",m:[2,3,4,5],n:[2,3,4,5],q:"every nonzero element",operations:["B","D"]},
 groundTruth:"The recorded start of step two equals q^m in the field. Reuse isn't inherently invalid.",
 totals,rows,witnesses};
if(process.argv.length===2)process.stdout.write(JSON.stringify(report,null,2)+"\n");
else if(process.argv[2]==="--verify"&&process.argv[3]){
 assert.deepEqual(report,JSON.parse(readFileSync(process.argv[3],"utf8")));
 console.log("Endpoint ablation exactly reproduced, including all false accepts and correct controls.");
}else throw Error("Usage: node witt-endpoint-ablation.mjs [--verify witt-endpoint-results.json]");

