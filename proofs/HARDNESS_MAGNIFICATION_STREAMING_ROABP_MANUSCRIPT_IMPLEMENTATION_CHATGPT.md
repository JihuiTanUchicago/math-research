# Deterministic One-Pass Reconstruction of Unknown-Order Constant-Width Read-Once Algebraic Branching Programs

Todd Tan · December 6, 2026 · Round 62 · English research draft

**Status.** Self-contained theorem and executable reference implementation over F2. This is an algorithmic contribution, not a separation of P from NP. Prior rounds 53 and 61 established the proof; this round validates the complete pipeline and consolidates the manuscript. No independent peer review or exhaustive priority certification.

## Abstract

Let f be a multilinear n-variate polynomial over a fixed finite field, promised to admit a width-w read-once oblivious algebraic branching program (ROABP) in some unknown order, where w is constant. Given its 2^n Boolean-grid evaluations in lexicographic order, we construct an exact compact evaluator in one deterministic pass, with total time 2^n poly(n) and working space poly(n). The output is a sum of at most w^2 width-w ROABPs, whose orders may differ. The approach combines whitebox identity testing of constantly many ROABPs, truncated flattening-rank computation, and balanced skeleton factorization. A polynomial-space order search is applied only to half-size restrictions; this is essential for near-linear total time. We give a self-contained proof of the required special-case identity test and an executable F2 reference implementation. As an application, disjointness of two sequential Boolean truth tables, each admitting an unknown-order constant-width OBDD, is solvable with the same resources.

## 1. Model and contribution

Write N=2^n. A width-w program on variables in order pi is a row vector times a product of n univariate matrix polynomials of individual degree at most one times a column vector. Its dimensions are at most w. The input is a single read-once sequential stream in a fixed, known lexicographic order, independent of the hidden program's order. Space is measured in bits; the field is fixed. The output is an exact evaluator, not necessarily an OBDD and not necessarily a single program of optimal width. The algorithm is promised that the input has a single width-w representation. It need not recognize that promise on arbitrary input. The worst individual update and final merge can be exponential in n; only the total time is near-linear in N.

An OBDD is a special case by interpolating its deterministic transition matrices at 0 and 1. Restricting variables in any order preserves width by replacing their matrices with constants and absorbing those matrices. Disjoint-variable products concatenate using a boundary outer product, without width growth. Sums of programs with a common order combine by block direct sum. The Boolean-grid interpolation map is invertible for multilinear polynomials over every field, including F2.

Related work: Gurjar--Korwar--Saxena--Thierauf, Deterministic Identity Testing for Sum of Read-Once Oblivious Arithmetic Branching Programs, CCC 2015, https://doi.org/10.4230/LIPIcs.CCC.2015.323, supplies the general whitebox PIT tool. Agrawal--Gurjar--Korwar--Saxena, https://arxiv.org/abs/1406.7535, addresses blackbox identity testing. Gurjar--Korwar--Saxena, https://arxiv.org/abs/1601.08031, studies constant-width known-order and any-order PIT. Bhargava et al., The Complexity of Order-Finding for ROABPs, https://arxiv.org/abs/2411.18981, studies the distinct task of order optimization. On Closure Properties of Read-Once Oblivious Algebraic Branching Programs, ITCS 2026, https://doi.org/10.4230/LIPIcs.ITCS.2026.9, discusses evaluation dimension and closure. Current search results for a 2026 affine-orbit PIT manuscript were not used as a premise or independently verified. The known PIT theorem, flattening ranks, Gaussian elimination, and skeleton factorization are not claimed as new. The contribution is their balanced compression and streaming composition. We did not find an identical streaming theorem in the limited search, but do not assert priority.

## 2. A self-contained whitebox identity test

Lemma 1. For fixed c,w, identity testing a sum of c explicitly supplied width-w multilinear ROABPs, with independent orders, takes polynomial time and space in n.

Proof. For one program, propagate bases of reachable row vectors. At each variable multiply each basis vector by the two transition matrices and retain a basis indexed by actual prefix assignments. At the final layer the program vanishes iff its terminal column annihilates this span.

For c>1, write the sum as A-B, where A is one program. Handle A=0 by recursion. In A's order, construct bases as above. For each layer record the dependence of every one-step extension of the preceding basis on the new basis. These are identities among residual functions of A. Check the corresponding identities for B. Each is a sum of c-1 programs: within each original summand of B, combine at most w+1 restrictions in its own induced order via direct sum, increasing width to at most w(w+1). Apply recursion on c. At the terminal basis addresses, directly check A=B. By induction on prefix length, the same dependence expansions then express the residual of either function at every prefix in terms of its basis residuals. Thus the final equalities imply A=B at every address, hence formally. Conversely equality forces every recorded identity. The recursion has O(nw) calls per node, decreases c, and increases width only as a function of c,w. Depth-first storage and fixed field arithmetic give polynomial bit space and time. QED.

This is the Boolean-grid specialization of the known GKST dependency method, not a novel identity-testing result. No large-field hypothesis or blackbox hitting set is needed.

## 3. Truncated ranks and a constructive skeleton

For S subset of the variables, let B be its complement and F_S(a,b)=f(a,b) the evaluation flattening. Its rank equals coefficient flattening rank. For any prefix of a width-w order this rank is at most w.

Lemma 2. Given f as a sum of c width-w programs, with c,w fixed, compute min(rank(F_S),w+1) in polynomial time and space. If rank<=w, also find an invertible full-rank minor P.

Proof. Start with the empty minor, and maintain r rows a_i and columns b_j with invertible matrix P. Put L(x_S)=(f(x_S,b_j)) as a row, R(x_B)=(f(a_i,x_B)) as a column. The residual E=f-L P^{-1} R is a sum of at most c+r^2 c^2 width-w programs: every factor is a restriction, and the paired factors have disjoint variable sets. Apply Lemma 1. If E is zero, the rank is r and the exact skeleton identity f=L P^{-1}R holds. Otherwise find a nonzero Boolean evaluation by restricting variables one at a time and testing identity of the zero branch; multilinearity ensures at least one branch survives. The residual vanishes on all existing pivot rows and columns, so its nonzero evaluation supplies new indices. The Schur complement of the enlarged minor is this nonzero scalar; its determinant is nonzero. Stop at rank w+1. For r<=w every operation, including the identity calls, is polynomial. QED.

## 4. Polynomial-space order search

Lemma 3. Suppose f on k variables is given by a constant sum of constant-width programs and promised to have one width-w order. One such program can be reconstructed in 4^k poly(n) time and poly(n) space.

Proof. Call a cut good when its flattening rank is <=w. A path of good cuts from empty to all variables, adding one variable per step, is exactly a valid width-w order: necessity follows from cutting the matrix product; sufficiency follows by taking bases of evaluation residual functions at every prefix. For comparable good cuts U,V, find a path by enumerating every middle cut W, |W-U|=floor(|V-U|/2), and recursing on both halves whenever W is good. Return the concatenation of successful paths or failure. Correctness follows from the middle cut of any valid path. At recursion depth j the remaining dimension is <=ceil(k/2^j); the branching factor per node is at most 2^(ceil(k/2^j)+1). Charging also the enumeration and rank tests at the current depth, the sum of all exponents is <=2k+O(log(k+2)). Thus time <=4^k poly(n). Use a depth-first stack rather than a stored subset table. For a found order, the pivot rows from Lemma 2 form bases of residual functions; fixing the next variable to either bit expresses each previous basis element as a linear combination of the next basis. Evaluate at next pivot columns and solve the invertible minor for these coefficients. These are the transition matrices. Initial and final vectors give the original empty-prefix residual and the final scalar evaluations. Handle the zero function separately. QED.

## 5. Balanced compression

Theorem 4. Given f on k variables as a constant sum of width-w programs, promised to have one width-w representation, output a sum of at most w^2 width-w programs in 2^k poly(n) time and poly(n) space.

Proof. Enumerate balanced cuts and use Lemma 2 to find any good cut S. A middle prefix in the unknown valid order ensures existence. If f=0 output zero. Otherwise take its full-rank skeleton f=L P^{-1}R. Each scalar factor of L,R is a restriction of the ORIGINAL promised width-w function. Hence each admits some width-w induced order on at most ceil(k/2) variables, even if S is not a prefix of ANY valid full order. It also has a given constant-sum representation by restriction of the input. Apply Lemma 3 to each of at most 2w factors. The cost is <=2w 4^ceil(k/2) poly(n)=2^k poly(n), with space reused. Expand the skeleton as at most w^2 products of pairs of reconstructed factors. Since their variable sets are disjoint, every product is a width-w program. This proves the bound, including the initial enumeration of at most 2^k cuts. Handle k<=1 directly. QED.

## 6. Streaming theorem

Theorem 5. For every fixed w and fixed finite field, the promised Boolean-grid stream of a multilinear unknown-order width-w ROABP admits uniform deterministic one-pass exact reconstruction, using total time N poly(n) and space poly(n). Output at most w^2 width-w programs.

Proof. Use a binary merge stack. A leaf stores its evaluation. The parent of two height-(k-1) restrictions f0,f1 is (1-x)f0+xf1, with x the next unfixed lexicographic variable. Multiply by the selector as an extra width-one layer, giving at most 2w^2 width-w programs. The parent is itself a restriction of the original function and so has some single-width-w representation. Apply Theorem 4 to reset the number of terms to w^2. Induction proves the invariant at all nodes. At height k there are N/2^k nodes and each costs 2^k poly(n). Summing over k gives N poly(n). O(n) pending representatives, and one active compression workspace, use polynomial space. The original stream is never reread. All later evaluations are of stored compact programs. QED.

Corollary. For two sequential truth tables of unknown, independently ordered width-w OBDDs, reconstruct both, then enumerate all N addresses and test whether both return 1. This solves DISJ with the same resources. The terminal enumeration is charged in total time; a short terminal-decoder model is not claimed.

## 7. Reproducible tests and limitations

The appendix is the exact JavaScript BigInt implementation executed this round. Matrices are stored as binary row masks; each layer contains its two evaluated matrices. It implements the entire proof pipeline, not a truth-table rank shortcut. The test harness may materialize small truth tables and brute-force ranks ONLY as external validation. The actual stream and compression routines do not do so. The optional forced-cut argument is a test hook, not used by the streaming solver. The implementation is for F2 only; the theorem extends to any fixed finite field. The reference is not performance optimized; hidden constants in c,w can be severe. The displayed counters measure calls, not bit complexity or empirical asymptotic fits. Random test instances are seeded and reproducible; randomness is confined to the tests. Tests are finite and cannot certify the general theorem.

Actual executed results (JSON):
```json
{
  "rows": [
    {
      "n": 3,
      "w": 2,
      "cases": 12,
      "weighted": false,
      "verifiedBits": 96,
      "maxTerms": 3,
      "pit": 1345,
      "rank": 216,
      "merges": 84
    },
    {
      "n": 4,
      "w": 2,
      "cases": 12,
      "weighted": false,
      "verifiedBits": 192,
      "maxTerms": 3,
      "pit": 3426,
      "rank": 549,
      "merges": 180
    },
    {
      "n": 5,
      "w": 2,
      "cases": 8,
      "weighted": false,
      "verifiedBits": 256,
      "maxTerms": 1,
      "pit": 3792,
      "rank": 586,
      "merges": 248
    },
    {
      "n": 6,
      "w": 2,
      "cases": 5,
      "weighted": false,
      "verifiedBits": 320,
      "maxTerms": 2,
      "pit": 3836,
      "rank": 546,
      "merges": 315
    },
    {
      "n": 4,
      "w": 3,
      "cases": 8,
      "weighted": false,
      "verifiedBits": 128,
      "maxTerms": 5,
      "pit": 2351,
      "rank": 362,
      "merges": 120
    },
    {
      "n": 5,
      "w": 3,
      "cases": 5,
      "weighted": false,
      "verifiedBits": 160,
      "maxTerms": 5,
      "pit": 5786,
      "rank": 817,
      "merges": 155
    },
    {
      "n": 6,
      "w": 3,
      "cases": 3,
      "weighted": false,
      "verifiedBits": 192,
      "maxTerms": 3,
      "pit": 3272,
      "rank": 399,
      "merges": 189
    },
    {
      "n": 7,
      "w": 3,
      "cases": 2,
      "weighted": false,
      "verifiedBits": 256,
      "maxTerms": 6,
      "pit": 12684,
      "rank": 1455,
      "merges": 254
    },
    {
      "n": 4,
      "w": 2,
      "cases": 8,
      "weighted": true,
      "verifiedBits": 128,
      "maxTerms": 3,
      "pit": 1390,
      "rank": 213,
      "merges": 120
    },
    {
      "n": 5,
      "w": 3,
      "cases": 5,
      "weighted": true,
      "verifiedBits": 160,
      "maxTerms": 3,
      "pit": 5761,
      "rank": 714,
      "merges": 155
    },
    {
      "n": 6,
      "w": 3,
      "cases": 2,
      "weighted": true,
      "verifiedBits": 128,
      "maxTerms": 1,
      "pit": 1765,
      "rank": 256,
      "merges": 126
    }
  ],
  "pitTests": 41,
  "rankTests": 240,
  "adversarial": {
    "ranks": [
      3,
      4,
      4,
      4,
      4
    ],
    "forcedTerms": 7,
    "verifiedBits": 256,
    "streamTerms": 5,
    "streamStats": {
      "pit": 14057,
      "rank": 1715,
      "merges": 255,
      "maxTerms": 10,
      "maxWidth": 3
    }
  },
  "total": 70,
  "bits": 2016
}
```

The forced cut is the R53 example S={4,5,6,8} in 1-based indexing. Rank is 3, all four immediate predecessors have rank 4. The forced compression explicitly uses that nonextendible balanced cut. The same example is also tested through the full streaming algorithm. The rank tests use a separately coded exhaustive flattening and Gaussian elimination, not the skeleton algorithm. The PIT tests include identities with reversed variable order. The tests do not cover large n, arbitrary field implementations, all fixed widths, the randomized jet result in R53, or off-promise recognition. No claim of practical performance at large widths.

## 8. Audit and decision

A: this is an unconditional upper bound on a restricted promise, not a P vs NP result. B: the nonextendible cut and cross-order parity tests are controls. C: no PH oracle or free raw-input reread. D: no unproved PIT or P=NP assumption; Lemma 1 is self-contained. E: cited prior art and 2026 related literature; exhaustive priority remains open. F: field, width, output representation, total time, update latency, and promise membership distinguished. G: the new work is consolidation and implementation, not parameter optimization. R53/R61 proofs survive the new finite tests. Next: prioritize independent review or genuinely nonrelativizing separation mechanisms rather than further routine benchmark enlargement. No formal status promotion, no changes to Claude files, registry, or automation.

## Appendix: executable reference (JavaScript, Node.js)

Copy the following code into a .js file and run with Node.js. The solver is exposed by implementation(); the tests are called explicitly below. No external dependencies.

```javascript
function implementation(){
  const bit=i=>1n<<BigInt(i);
  function parity(x){let r=0n;while(x){x&=x-1n;r^=1n;}return r;}
  function rowmul(x,M){let y=0n;for(let i=0;i<M.length;i++)if(x&bit(i))y^=M[i];return y;}
  const matmul=(A,B)=>A.map(x=>rowmul(x,B));
  const scalar=b=>({o:[],u:1n,v:BigInt(b),m:[],w:1});
  function pad(p,w){if(p.w===w)return p;return {...p,w,m:p.m.map(L=>L.map(M=>[...M,...Array(w-p.w).fill(0n)]))};}
  function evaluate(p,x){let a=p.u;for(let i=0;i<p.o.length;i++)a=rowmul(a,p.m[i][Number((x>>BigInt(p.o[i]))&1n)]);return parity(a&p.v);}
  function val(P,x){let z=0n;for(const p of P)z^=evaluate(p,x);return z;}
  function restrict(p,S,x){let u=p.u,o=[],m=[];for(let i=0;i<p.o.length;i++){let j=p.o[i];if(S&bit(j)){const M=p.m[i][Number((x>>BigInt(j))&1n)];if(m.length)m[m.length-1]=m[m.length-1].map(A=>matmul(A,M));else u=rowmul(u,M);}else{o.push(j);m.push(p.m[i]);}}return {o,u,v:p.v,m,w:p.w};}
  const restr=(P,S,x)=>P.map(p=>restrict(p,S,x));
  function product(p,q){if(!p.o.length)return evaluate(p,0n)?q:{...q,u:0n};if(!q.o.length)return evaluate(q,0n)?p:{...p,u:0n};let w=Math.max(p.w,q.w);p=pad(p,w);q=pad(q,w);let J=Array.from({length:w},(_,i)=>(p.v&bit(i))?q.u:0n);let m=p.m.slice();m[m.length-1]=m[m.length-1].map(A=>matmul(A,J));return {o:[...p.o,...q.o],u:p.u,v:q.v,m:[...m,...q.m],w};}
  function sumSame(P){if(P.length===1)return P[0];let o=P[0].o,w=0,u=0n,v=0n,m=o.map(()=>[[],[]]);for(const p of P){if(String(o)!==String(p.o))throw Error("order mismatch");let sh=BigInt(w);u|=p.u<<sh;v|=p.v<<sh;for(let i=0;i<o.length;i++)for(let b=0;b<2;b++)for(const row of p.m[i][b])m[i][b].push(row<<sh);w+=p.w;}return {o,u,v,m,w};}
  function basis(rows){let B=[],out=[];for(let i=0;i<rows.length;i++){let x=rows[i],c=bit(i);for(const [r,k] of B){let hi=1n<<BigInt(r.toString(2).length-1);if(x&hi){x^=r;c^=k;}}if(x){B.push([x,c]);out.push(i);}}return {B,out};}
  function solve(rows,x){let c=0n;for(const [r,k] of basis(rows).B){let hi=1n<<BigInt(r.toString(2).length-1);if(x&hi){x^=r;c^=k;}}if(x)throw Error("not in span");return c;}
  function reachable(p){let R=[p.u];for(const L of p.m){let V=R.flatMap(r=>L.map(M=>rowmul(r,M)));R=basis(V).out.map(i=>V[i]);}return R;}
  function zero(p){return reachable(p).every(r=>parity(r&p.v)===0n);}
  let stats={pit:0,rank:0,merges:0,maxTerms:0,maxWidth:0};
  function reset(){stats={pit:0,rank:0,merges:0,maxTerms:0,maxWidth:0};}
  function pit(P){
    stats.pit++;P=P.filter(p=>!zero(p));
    if(!P.length)return true;if(P.length===1)return false;
    let groups=new Map();for(const p of P){let k=String(p.o);if(!groups.has(k))groups.set(k,[]);groups.get(k).push(p);}
    if(groups.size<P.length)return pit([...groups.values()].map(sumSame));
    const A=P[0],B=P.slice(1);let R=[A.u],X=[0n],S=0n;
    for(let i=0;i<A.o.length;i++){const j=A.o[i];S|=bit(j);let V=[],Y=[];for(let k=0;k<R.length;k++)for(let b=0;b<2;b++){V.push(rowmul(R[k],A.m[i][b]));Y.push(X[k]|(b?bit(j):0n));}const idx=basis(V).out,NR=idx.map(k=>V[k]),NX=idx.map(k=>Y[k]);for(let k=0;k<V.length;k++){if(idx.includes(k))continue;let c=solve(NR,V[k]);let assignments=[Y[k],...NX.filter((_,l)=>c&bit(l))];const terms=B.map(p=>sumSame(assignments.map(x=>restrict(p,S,x))));if(!pit(terms))return false;}R=NR;X=NX;}
    return X.every((x,i)=>parity(R[i]&A.v)===val(B,x));
  }
  function nonzero(P,vars){if(pit(P))return null;let x=0n;for(const j of vars){let Z=restr(P,bit(j),0n);if(pit(Z)){x|=bit(j);P=restr(P,bit(j),bit(j));}else P=Z;}return x;}
  const mask=vs=>vs.reduce((s,j)=>s|bit(j),0n);
  function rank(P,vars,S,w){stats.rank++;let B=vars.filter(j=>!S.includes(j)),sm=mask(S),bm=mask(B),a=[],b=[];
    for(;;){let r=a.length,rows=a.map(x=>b.reduce((z,y,j)=>z|(val(P,x|y)<<BigInt(j)),0n));let L=b.map(y=>restr(P,bm,y)),R=a.map(x=>restr(P,sm,x)),coeff=[];let E=P.slice();
      for(let j=0;j<r;j++){let c=solve(rows,bit(j));coeff.push(c);for(let i=0;i<r;i++)if(c&bit(i))for(const p of L[j])for(const q of R[i])E.push(product(p,q));}
      let x=nonzero(E,vars);if(x===null)return {r,a,b,L,R,coeff};if(r===w)return {r:w+1};a.push(x&sm);b.push(x&bm);
    }
  }
  function* choose(a,k,i=0,pre=[]){if(k===0){yield pre;return;}for(let j=i;j<=a.length-k;j++)yield*choose(a,k-1,j+1,[...pre,a[j]]);}
  function order(P,vars,w){function path(U,R){if(R.length<=1)return R;for(const H of choose(R,Math.floor(R.length/2))){let h=new Set(H);if(rank(P,vars,[...U,...H],w).r>w)continue;let l=path(U,H);if(l===null)continue;let r=path([...U,...H],R.filter(x=>!h.has(x)));if(r!==null)return [...l,...r];}return null;}return path([],vars);}
  function rebuild(P,vars,w){if(pit(P)){let z=scalar(0);for(const j of vars)z=product(z,{o:[j],u:1n,v:1n,m:[[[1n],[1n]]],w:1});return z;}let o=order(P,vars,w);if(o===null)throw Error("no width-w order");let prev=rank(P,vars,[],w),m=[];
    for(let i=0;i<o.length;i++){let j=o[i],cur=rank(P,vars,o.slice(0,i+1),w);let rows=cur.a.map(x=>cur.b.reduce((z,y,k)=>z|(val(P,x|y)<<BigInt(k)),0n));let L=[0,1].map(b=>{let M=prev.a.map(x=>solve(rows,cur.b.reduce((z,y,k)=>z|(val(P,x|y|(b?bit(j):0n))<<BigInt(k)),0n)));return [...M,...Array(w-M.length).fill(0n)];});m.push(L);prev=cur;}let v=prev.a.reduce((z,x,k)=>z|(val(P,x)<<BigInt(k)),0n);return {o,u:1n,v,m,w};
  }
  function compress(P,vars,w,forced=null){stats.merges++;stats.maxTerms=Math.max(stats.maxTerms,P.length);if(pit(P))return [];if(vars.length<=1)return [rebuild(P,vars,w)];
    let K=null,S=null;for(const H of forced?[forced]:choose(vars,Math.floor(vars.length/2))){let p=rank(P,vars,H,w);if(p.r<=w){K=p;S=H;break;}}if(!K)throw Error("no balanced cut");let sm=mask(S),B=vars.filter(j=>!(sm&bit(j)));let L=K.L.map(p=>rebuild(p,S,w)),R=K.R.map(p=>rebuild(p,B,w)),out=[];for(let j=0;j<K.r;j++)for(let i=0;i<K.r;i++)if(K.coeff[j]&bit(i))out.push(product(L[j],R[i]));stats.maxWidth=Math.max(stats.maxWidth,...out.map(p=>p.w));return out;
  }
  function selector(j,b){return {o:[j],u:1n,v:1n,m:[[[b?0n:1n],[b?1n:0n]]],w:1};}
  function stream(bits,n,w){let stack=[],count=0n;for(const b of bits){if(count>=bit(n))throw Error("stream too long");if(b!==0&&b!==1)throw Error("nonbinary input");let P=b?[scalar(1)]:[],k=0;while(stack[k]!==undefined){let left=stack[k];stack[k]=undefined;let j=n-k-1;P=compress([...left.map(p=>product(selector(j,0),p)),...P.map(p=>product(selector(j,1),p))],Array.from({length:k+1},(_,i)=>j+i),w);k++;}stack[k]=P;count++;}if(count!==bit(n))throw Error("wrong stream length");return stack[n];}
  function address(i,n){let x=0n;for(let j=0;j<n;j++)if((BigInt(i)>>BigInt(n-j-1))&1n)x|=bit(j);return x;}
  function* table(P,n){for(let i=0n;i<bit(n);i++)yield Number(val(P,address(i,n)));}
  return {bit,val,pit,rank,stream,table,reset,getStats:()=>({...stats}),address,basis,restrict,compress};
}

function tests(implementation){
 const a=implementation();
 let seed=1741;function rnd(k){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*k);}
 const vars=n=>Array.from({length:n},(_,i)=>i);
 function randomProgram(n,w,weighted=false){let o=vars(n);for(let i=n-1;i>0;i--){let j=rnd(i+1);[o[i],o[j]]=[o[j],o[i]];}return {o,u:weighted?BigInt(rnd(2**w)):1n,v:BigInt(rnd(2**w)),w,m:o.map(()=>[0,1].map(()=>Array.from({length:w},()=>weighted?BigInt(rnd(2**w)):a.bit(rnd(w)))))};}
 function equal(P,Q,n){for(let x=0n;x<a.bit(n);x++)if(a.val(P,x)!==a.val(Q,x))throw Error("mismatch");}
 let rows=[];
 for(const [n,w,cases,weighted] of [[3,2,12,false],[4,2,12,false],[5,2,8,false],[6,2,5,false],[4,3,8,false],[5,3,5,false],[6,3,3,false],[7,3,2,false],[4,2,8,true],[5,3,5,true],[6,3,2,true]]){
  let stats={pit:0,rank:0,merges:0},maxTerms=0;
  for(let i=0;i<cases;i++){let p=randomProgram(n,w,weighted);a.reset();let q=a.stream(a.table([p],n),n,w);equal([p],q,n);if(q.length>w*w||q.some(p=>p.w>w))throw Error("cap");let t=a.getStats();for(const k in stats)stats[k]+=t[k];maxTerms=Math.max(maxTerms,q.length);}
  rows.push({n,w,cases,weighted,verifiedBits:cases*2**n,maxTerms,...stats});
 }
 // Test PIT and rank against independent exhaustive evaluation, including zero identities.
 function bruteRank(P,n,S){let B=vars(n).filter(j=>!S.includes(j));const ass=(i,V)=>V.reduce((x,j,k)=>x|((i>>BigInt(k)&1n)?a.bit(j):0n),0n);let rows=[];for(let i=0n;i<a.bit(S.length);i++){let row=0n;for(let j=0n;j<a.bit(B.length);j++)row|=a.val(P,ass(i,S)|ass(j,B))<<j;rows.push(row);}let r=0;for(let j=0n;j<a.bit(B.length);j++){let i=rows.findIndex((x,k)=>k>=r&&(x&a.bit(j)));if(i<0)continue;[rows[i],rows[r]]=[rows[r],rows[i]];for(let k=r+1;k<rows.length;k++)if(rows[k]&a.bit(j))rows[k]^=rows[r];r++;}return r;}
 let pitTests=0,rankTests=0;
 for(let i=0;i<40;i++){const n=4,w=2;let P=[randomProgram(n,w,true),randomProgram(n,w,true),randomProgram(n,w,true)];if(i%4===0)P=[P[0],P[1],P[0],P[1]];let truth=[...a.table(P,n)].every(x=>x===0);if(a.pit(P)!==truth)throw Error("PIT test");pitTests++;for(let m=0;m<16;m+=3){let S=vars(n).filter(j=>(m>>j)&1);if(a.rank(P,vars(n),S,w).r!==Math.min(w+1,bruteRank(P,n,S)))throw Error("rank test");rankTests++;}}
 // Cross-order identity: parity in reversed orders.
 const parityProgram=o=>({o,u:1n,v:2n,w:2,m:o.map(()=>[[1n,2n],[2n,1n]])});
 if(!a.pit([parityProgram(vars(6)),parityProgram(vars(6).reverse())]))throw Error("cross-order identity");pitTests++;
 const transitions=[[[0,2],[0,2],[2,0]],[[0,1],[1,1],[2,0]],[[0,1],[2,0],[2,2]],[[1,1],[1,1],[0,2]],[[1,2],[2,0],[2,2]],[[1,0],[1,2],[0,1]],[[2,2],[1,1],[2,1]],[[0,1],[0,0],[0,2]]];
 const p={o:vars(8),u:1n,v:1n,w:3,m:transitions.map(L=>[0,1].map(b=>L.map(r=>a.bit(r[b]))))};
 const S=[3,4,5,7],cuts=[S,...S.map(j=>S.filter(k=>k!==j))];
 const ranks=cuts.map(C=>a.rank([p],vars(8),C,3).r);
 if(String(ranks)!=="3,4,4,4,4")throw Error("bad cut ranks");
 const q=a.compress([p],vars(8),3,S);equal([p],q,8);
 const adversarial={ranks,forcedTerms:q.length,verifiedBits:256};
 // Full streaming of the same counterexample.
 a.reset();const z=a.stream(a.table([p],8),8,3);equal([p],z,8);adversarial.streamTerms=z.length;adversarial.streamStats=a.getStats();
 return {rows,pitTests,rankTests,adversarial,total:rows.reduce((s,r)=>s+r.cases,0),bits:rows.reduce((s,r)=>s+r.verifiedBits,0)};
}

console.log(JSON.stringify(tests(implementation),null,2));
```

## Auditor revision (2026-12-18, second AI audit, run 262)

Added by the recurring audit session (an AI of the Claude family; not an independent human review). Nothing
above this section was changed. Verdict: second AI audit: no gap found; no GAP, no ERROR, six remarks. Details,
tests and outputs: [audits/AUDIT_HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION_CHATGPT.md](../audits/AUDIT_HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION_CHATGPT.md).

1. Lemma 1: "Handle A=0 by recursion" is not a separate case. The recorded identities come from dependencies
   among reachable row vectors of A, and the induction is valid for every A; if the initial vector is zero,
   the single identity "A = 0" is recorded at the empty prefix.
2. Constants: the width recursion of Lemma 1 is W -> W(W+1) per level, and in Theorem 5 the identity tests
   receive up to 2w^2 + 4w^6 summands with independent orders, so poly(n) in Theorems 4 and 5 is n^(O(w^6))
   with a constant that is a tower in w. Correct for fixed w, as stated.
3. Lemma 3: the search must backtrack over the middle cut (the text does; this is what the 4^k count pays
   for). In the Section 7 example 2 of the 8 good balanced cuts lie on no width-3 order.
4. A slightly stronger statement holds: on any input stream the algorithm either fails or outputs an exact
   evaluator, because every output is certified by exact identities. Failure proves that the promise is
   violated; success does not prove the promise (observed on 45 of 80 off-promise test functions).
5. Test coverage: 37 of the 70 stream cases in the JSON are constant functions (21 zero, 16 one), so 33 cases
   are nontrivial.
6. Test coverage: the 10 planted zero sums [P0, P1, P0, P1] are removed by same-order merging; the only
   cross-order identity in the tests above is the parity pair. The audit script adds 60 planted cross-order
   identities with controls.

The JSON block was reproduced byte for byte with node v22.23.5, and an independent Python implementation of
Lemmas 1 to 3 and Theorems 4, 5 agrees with brute force on all tests (audits/scripts/audit_streaming_roabp_manuscript_pass1.py).
