import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const p7=[3,5,7,11,13,17,19], p10=[...p7,23,29,31];
const mod=(x,p)=>((x%p)+p)%p;
const pow=(x,n,p)=>{let a=1;while(n--)a=a*x%p;return a};
const alphabets=(p,k,L)=>{
 const out=[];
 function rec(a,s){if(a.length)out.push(a);if(a.length<L)for(let x=s;x<Math.min(p,k);x++)rec([...a,x],x)}
 rec([],0);return out;
};
const B=(A,m,q,p)=>A.flatMap(x=>Array.from({length:m},(_,a)=>x*pow(q,a,p)%p));
const D=(A,m,q,p)=>A.map(x=>x*Array.from({length:m},(_,a)=>pow(q,a,p)).reduce((a,b)=>(a+b)%p,0)%p);
const product=(A,B,p)=>A.flatMap(x=>B.map(y=>x*y%p));
function den(A,p){
 const d=[1];for(const x of A){d.push(0);for(let i=d.length-1;i;i--)d[i]=mod(d[i]-x*d[i-1],p);}
 while(d.length>1&&!d.at(-1))d.pop();return d;
}
const diff=(x,y)=>{for(let i=0;i<Math.max(x.length,y.length);i++)if((x[i]??0)!==(y[i]??0))return i;return -1;};
const ex={cases:0,hist:[0,0,0,0,0],rows:[],witnesses:{}};
for(const p of p10)for(let m=2;m<=12;m++){
 if(m!==p&&(p-1)%m)continue;
 const hist=[0,0,0,0,0];
 for(const a of alphabets(p,p,4)){
  const v=a.map(x=>pow(x,m,p)), d=den(v,p);
  const j=Math.max(0,d.findIndex((x,i)=>i>0&&x!==0));
  assert.equal(j===0,a.every(x=>x===0));
  let c=0;
  for(let mask=0;mask<1<<v.length;mask++){
   let k=0,w=1;for(let i=0;i<v.length;i++)if(mask>>i&1){k++;w=w*v[i]%p}
   if(k===j)c=mod(c+(j%2?-w:w),p);
  }
  assert.equal(c,d[j]);
  ex.cases++;hist[j]++;ex.hist[j]++;
  if(j>1&&!ex.witnesses[j])ex.witnesses[j]={p,m,alphabet:a,firstWeight:m*j,firstB:mod(-c,p)};
 }
 ex.rows.push({p,m,hist});
}
const empty=()=>({cases:0,pass:0,faultWrong:0,hiddenAtWeightOne:0,witness:null,rows:[]});
const comp={B:empty(),D:empty()},ten={B:empty(),D:empty()};
for(const p of p7)for(const [name,F] of Object.entries({B,D})){
 const C=Array.from({length:p-1},(_,i)=>i+1);
 const stat=(r,bad,x)=>{r.cases++;r.pass++;if(bad>0)r.faultWrong++;if(bad>1){r.hiddenAtWeightOne++;if(!r.witness)r.witness=x;}};
 const record=(out,p,run)=>{
  const r=empty();run(r);const {rows,witness,...counts}=r;
  out.rows.push({p,...counts});for(const k in counts)out[k]+=counts[k];out.witness??=witness;
 };
 const a6=alphabets(p,6,2),a4=alphabets(p,4,2);
 record(comp[name],p,r=>{
  for(const q of C)for(let m=2;m<=5;m++)for(let n=2;n<=5;n++)for(const A of a6){
   const qAfter=pow(q,m,p);
   const direct=den(F(A,m*n,q,p),p);
   const extended=den(F(F(A,n,qAfter,p),m,q,p),p);
   const wrong=den(F(F(A,n,q,p),m,q,p),p);
   assert.deepEqual(extended,direct);
   const d=diff(direct,wrong);stat(r,d,{p,q,m,n,qAfter,A,firstWeight:d,direct,wrong});
  }
 });
 record(ten[name],p,r=>{
  for(const q of C)for(let m=2;m<=5;m++)for(const A of a4)for(const C of a4){
   const U=F(A,m,q,p),V=F(C,m,q,p);
   const direct=den(F(product(A,C,p),m,q,p),p);
   assert.deepEqual(den(product(U,C,p),p),direct);
   assert.deepEqual(den(product(A,V,p),p),direct);
   const wrong=den(product(U,V,p),p); const d=diff(direct,wrong);
   stat(r,d,{p,q,m,A,C,firstWeight:d,direct,wrong});
  }
 });
}
assert.deepEqual(ex.hist,[140,462752,23095,3370,2771]);
assert.deepEqual([comp.B.pass,comp.D.pass,comp.B.faultWrong,comp.D.faultWrong,comp.B.hiddenAtWeightOne,comp.D.hiddenAtWeightOne],[28352,28352,17180,16878,382,80]);
assert.deepEqual([ten.B.pass,ten.D.pass,ten.B.faultWrong,ten.D.faultWrong,ten.B.hiddenAtWeightOne,ten.D.hiddenAtWeightOne],[52392,52392,38408,30390,8113,95]);
const result={version:1,model:'CP103-W, exact finite-field formulas, no ATG equivalence test',
 ranges:{exhaustion:{primes:p10,alphabetLengths:[1,4],mRange:[2,12],qRule:'primitive mth root or q=1 when m=p'},
 composition:{primes:p7,alphabetLengths:[1,2],alphabetBoundExclusive:6,mRange:[2,5],nRange:[2,5],qRule:'all nonzero'},
 product:{primes:p7,alphabetLengths:[1,2],alphabetBoundExclusive:4,mRange:[2,5],qRule:'all nonzero'}},
 exhaustion:ex,composition:comp,product:ten};
if(process.argv.length===2)process.stdout.write(JSON.stringify(result,null,2)+'\n');
else if(process.argv[2]==='--verify'&&process.argv[3]){assert.deepEqual(JSON.parse(readFileSync(process.argv[3],'utf8')),result);console.log('Exact replay matches: exhaustion, composition, product, and all negative controls.');}
else throw Error('Usage: node graph-state-witt-replay.mjs [--verify graph-state-witt-results.json]');

