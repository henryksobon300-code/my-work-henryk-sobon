#!/usr/bin/env node
/**
 * Exhaustive independent check of the classification and complete realizability
 * spectrum for nested linear spaces. Generates one representative per subspace
 * directly from all reduced-row-echelon matrices, then obtains shortened
 * dimensions by counting vectors, not quotient-label ranks.
 *
 * Default: reproduce the manuscript's Table 1 (prime fields).
 * --extensions: additional checks over GF(4), GF(8), and GF(9).
 * --all: both suites.
 * No external dependencies. Node.js >= 18.
 */

const suites = {
  prime: [
    { p: 2, degree: 1, modulus: [0, 1], maxN: 5 },
    { p: 3, degree: 1, modulus: [0, 1], maxN: 4 },
    { p: 5, degree: 1, modulus: [0, 1], maxN: 3 },
  ],
  extension: [
    // polynomial coefficients in ascending order
    { p: 2, degree: 2, modulus: [1, 1, 1], maxN: 4 }, // x²+x+1
    { p: 2, degree: 3, modulus: [1, 1, 0, 1], maxN: 3 }, // x³+x+1
    { p: 3, degree: 2, modulus: [1, 0, 1], maxN: 3 }, // x²+1
  ],
};

function makeField(p, degree, modulus) {
  const q = p ** degree;
  const mod = x => ((x % p) + p) % p;
  const digits = x => Array.from({ length: degree }, (_, i) => Math.floor(x / p ** i) % p);
  const encode = x => x.reduce((v, e, i) => v + mod(e) * p ** i, 0);
  const add = Array.from({length:q},(_,a) => Array.from({length:q},(_,b) =>
    encode(digits(a).map((x,i)=>x+digits(b)[i]))));
  const mul = Array.from({length:q},(_,a) => Array.from({length:q},(_,b)=>{
    let A=digits(a),B=digits(b),C=Array(2*degree-1).fill(0);
    for(let i=0;i<degree;i++)for(let j=0;j<degree;j++)C[i+j]=mod(C[i+j]+A[i]*B[j]);
    for(let k=C.length-1;k>=degree;k--){
      let c=C[k];
      for(let j=0;j<degree;j++)C[k-degree+j]=mod(C[k-degree+j]-c*modulus[j]);
      C[k]=0;
    }
    return encode(C.slice(0,degree));
  }));
  for(let a=0;a<q;a++){
    if(add[a][0]!==a || mul[a][1]!==a)throw Error("Field identity failed");
    if(a && !mul[a].includes(1))throw Error("Element has no multiplicative inverse");
    for(let b=0;b<q;b++)for(let c=0;c<q;c++){
      if(add[add[a][b]][c]!==add[a][add[b][c]] || mul[mul[a][b]][c]!==mul[a][mul[b][c]] ||
         mul[a][add[b][c]]!==add[mul[a][b]][mul[a][c]])throw Error("Field axiom failed");
    }
  }
  return {q,add,mul};
}

function run(field, n) {
  const {q,add,mul}=field;
  const size=q**n,lim=1<<n, V=[],support=[],bit=[];
  for(let a=0;a<size;a++){
    let v=[],k=a,s=0;
    for(let i=0;i<n;i++){let x=k%q;v.push(x);if(x)s|=1<<i;k=Math.floor(k/q)}
    V.push(v);support.push(s);bit.push(1n<<BigInt(a));
  }
  const subspaces=[];
  const dimension=(c)=>{
    let k=0;while(c>1){if(c%q!==0)throw Error("Cardinality not a power of q");c/=q;k++}
    return k;
  };
  function addMultiple(a,b,c){
    let res=0,power=1;
    for(let i=0;i<n;i++,power*=q)res+=power*add[V[a][i]][mul[c][b[i]]];
    return res;
  }
  // Canonical RREF: choose pivot columns, then enumerate all free entries.
  function matrix(pivots){
    let rows=pivots.map(()=>Array(n).fill(0));
    pivots.forEach((p,i)=>rows[i][p]=1);
    let free=[];
    pivots.forEach((p,i)=>{for(let j=p+1;j<n;j++)if(!pivots.includes(j))free.push([i,j])});
    function enumerate(k){
      if(k<free.length){
        let [i,j]=free[k];
        for(let x=0;x<q;x++){rows[i][j]=x;enumerate(k+1)}
        return;
      }
      let values=[0];
      for(let row of rows){
        let old=values.slice();
        for(let c=1;c<q;c++)for(let r of old)values.push(addMultiple(r,row,c));
      }
      let mask=0n,dims=Array(lim).fill(0);
      for(let x of values){mask|=bit[x];dims[support[x]]++;}
      // Subset zeta transform: number of vectors supported within each A.
      for(let k=0;k<n;k++)for(let s=0;s<lim;s++)if(s&(1<<k))dims[s]+=dims[s^(1<<k)];
      dims=dims.map(dimension);
      subspaces.push({mask,dims});
    }
    enumerate(0);
  }
  for(let m=0;m<lim;m++){
    let pivots=[];for(let i=0;i<n;i++)if(m&(1<<i))pivots.push(i);
    matrix(pivots);
  }
  if(new Set(subspaces.map(x=>x.mask)).size!==subspaces.length)throw Error("Duplicate subspace");
  // Graph code uses trits -1,0,+1 encoded as 0,1,2, in lexicographic pair order.
  const backgrounds=Array.from({length:lim},(_,S)=>{
    let T=[];for(let i=0;i<n;i++)if(!(S&(1<<i)))T.push(i);
    let pairs=[];for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++)pairs.push([i,j]);
    return {S,T,pairs,obs:new Map()};
  });
  let nestedPairBackgrounds=0,scores=0;
  for(let B of subspaces)for(let C of subspaces)if((B.mask&C.mask)===B.mask){
    let ell=C.dims.map((d,i)=>d-B.dims[i]),k=ell[lim-1];
    for(let {S,T,pairs,obs} of backgrounds){
      let code=0,power=1;
      for(let [i,j] of pairs){
        let a=1<<T[i],b=1<<T[j];
        let s=ell[S|a|b]-ell[S|a]-ell[S|b]+ell[S];
        if(s < -1||s > 1)throw Error("Pair score outside -1,0,1");
        code+=(s+1)*power;power*=3;scores++;
      }
      let h=k-ell[S];
      obs.set(code,(obs.get(code)||0)|(1<<h));
      nestedPairBackgrounds++;
    }
  }
  // Separately evaluate the theoretical classification from the whole signed
  // graph, with explicit connectivity and complete-multipartite checks.
  function predicted(t,pairs,code){
    let adj=Array.from({length:t},()=>Array(t).fill(0));
    for(let [i,j] of pairs){adj[i][j]=adj[j][i]=(code%3)-1;code=Math.floor(code/3)}
    let p=0,c=0,m=1,N=0,seen=new Set();
    for(let s=0;s<t;s++){
      if(seen.has(s))continue;
      seen.add(s);let comp=[s];
      for(let i=0;i<comp.length;i++)for(let j=0;j<t;j++)
        if(adj[comp[i]][j]!==0&&!seen.has(j)){seen.add(j);comp.push(j)}
      if(comp.length===1){N++;continue;}
      let signs=new Set();
      for(let i of comp)for(let j of comp)if(adj[i][j]!==0)signs.add(adj[i][j]);
      if(signs.size!==1)return 0;
      if(signs.has(-1)){
        for(let i of comp)for(let j of comp)if(i!==j&&adj[i][j]!==-1)return 0;
        c++;N++;continue;
      }
      let parts=[],todo=new Set(comp);
      while(todo.size){
        let i=todo.values().next().value,part=comp.filter(j=>adj[i][j]===0);
        if(part.some(j=>!todo.has(j)))return 0;
        for(let j of part)todo.delete(j);
        parts.push(part);
      }
      for(let x=0;x<parts.length;x++)for(let y=0;y<parts.length;y++)
        for(let i of parts[x])for(let j of parts[y])
          if(adj[i][j]!== (x===y?0:1))return 0;
      p++;N+=parts.length;m=Math.max(m,parts.length);
    }
    function ceilq(a){let exponent=0,v=1;while(v<a){v*=q;exponent++}return exponent}
    const lower=Math.max(ceilq(m),ceilq(1+(q-1)*c)),upper=N-ceilq(1+(q-1)*p);
    let answer=0;
    for(let h=lower;h<=upper;h++)answer|=1<<h;
    return answer;
  }
  let graphBackgrounds=0,realizable=0;
  for(let {T,pairs,obs,S} of backgrounds){
    // Include unrealizable signed graphs in the comparison.
    for(let code=0;code<3**pairs.length;code++){
      let expected=predicted(T.length,pairs,code),actual=obs.get(code)||0;
      if(expected!==actual)throw Error(
        `Discrepancy q=${q} n=${n} S=${S} graph=${code}: expected spectrum bitset ${expected}, actual ${actual}`);
      graphBackgrounds++;if(expected)realizable++;
    }
  }
  return {q,n,subspaces:subspaces.length,nested_pair_backgrounds:nestedPairBackgrounds,pair_scores:scores,graph_backgrounds:graphBackgrounds,realizable,discrepancies:0};
}
const args=process.argv.slice(2);
if(args.some(x=>!["--extensions","--all"].includes(x)))throw Error("Usage: node verify_independent.mjs [--extensions|--all]");
const chosen=args.includes("--all")?["prime","extension"]:args.includes("--extensions")?["extension"]:["prime"];
const data={};
for(let suite of chosen){
  const rows=[];
  for(let config of suites[suite]){
    const field=makeField(config.p,config.degree,config.modulus);
    for(let n=1;n<=config.maxN;n++)rows.push(run(field,n));
  }
  const fields=rows.reduce((stats,r)=>{
    const entry=stats[r.q]||={q:r.q};
    for(let k of ["nested_pair_backgrounds","pair_scores","graph_backgrounds","realizable","discrepancies"])
      entry[k]=(entry[k]||0)+r[k];
    return stats;
  },{});
  const total=rows.reduce((s,x)=>{
    for(let k of ["nested_pair_backgrounds","pair_scores","graph_backgrounds","realizable","discrepancies"])
       s[k]=(s[k]||0)+x[k];
    return s;
  },{});
  data[suite]={rows,fields:Object.values(fields),total};
}
console.log(JSON.stringify({status:"PASS",...data},null,2));
