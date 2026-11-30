function count(p,lambda) {
  const rows=[0,1].map(a=>Array.from({length:p},(_,b)=>
    [b,p+(a+b)%p,2*p+(a+lambda*b)%p]));
  const masks=row=>row.reduce((ms,t)=>ms.flatMap(m=>t.map(v=>m|(1<<v))),[0]);
  const hits=(m,t)=>t.filter(v=>m&(1<<v)).length;
  const common=masks(rows[0]).filter(m=>rows[1].every(t=>hits(m,t)===1));
  let pairs=0, survivors=0;
  for(const a of common) for(const b of common) {
    const s=a&b;
    if (!s || (s & (s-1))) continue;
    pairs++;
    const signatures=rows.map(row=>row.filter(t=>hits(s,t)===0).map(t=>{
      if(hits(a,t)!==1 || hits(b,t)!==1) throw Error("transversal");
      return t.find(v=>a&(1<<v)) + "," + t.find(v=>b&(1<<v));
    }).sort().join(" "));
    if(signatures[0]===signatures[1]) survivors++;
  }
  return {p,lambda,common:common.length,orderedPairs:pairs,survivors};
}
console.log(JSON.stringify([count(5,3),count(7,2),count(7,3)]));
