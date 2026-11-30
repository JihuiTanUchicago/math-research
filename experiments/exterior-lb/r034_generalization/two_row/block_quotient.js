// Each column maps a coordinate axis into F2^3 / line.
function columns(line) {
  const axes = [1,2,4];
  const pivot = axes.find(v => v & line);
  const rest = axes.filter(v => v !== pivot);
  return axes.map(v => {
    const reduced = (v & pivot) ? v ^ line : v;
    return Number(Boolean(reduced & rest[0])) + 2*Number(Boolean(reduced & rest[1]));
  });
}
function tensor(x,y,z) {
  let bits = 0;
  for (let i=0;i<2;i++) for (let j=0;j<2;j++) for (let k=0;k<2;k++)
    if ((x>>i & 1) && (y>>j & 1) && (z>>k & 1)) bits |= 1<<(4*i+2*j+k);
  return bits;
}
function check(p,lambda) {
  const inv = Array.from({length:p},(_,i)=>i).find(i=>lambda*i%p===1);
  const labels = new Map();
  const triples = Array.from({length:p},(_,b)=>{
    const entries = [b,(b+1)%p,(b+inv)%p].map((block,axis)=>({block,axis}))
      .sort((a,b)=>a.block-b.block);
    const key=entries.map(e=>e.block).join(',');
    if (!labels.has(key)) labels.set(key,labels.size);
    return {entries,slot:labels.get(key)};
  });
  const maps=Array.from({length:7},(_,i)=>columns(i+1));
  const products=Array.from({length:64},(_,i)=>tensor(i>>4,(i>>2)&3,i&3));
  const lines=Array(p).fill(0), components=new Uint8Array(labels.size);
  let zero=0,mixedZero=0;
  for (let n=0;n<7**p;n++) {
    components.fill(0);
    for (const {entries,slot} of triples) {
      let index=0;
      for (const {block,axis} of entries) index=4*index+maps[lines[block]][axis];
      components[slot]^=products[index];
    }
    if (components.every(v=>v===0)) {
      zero++;
      if (lines.some(i=>((i+1)&i)!==0)) mixedZero++;
    }
    for (let i=0;i<p;i++) {if (++lines[i]<7) break; lines[i]=0;}
  }
  return {p,lambda,supports:labels.size,covers:7**p,zero,mixedZero};
}
console.log(JSON.stringify([check(3,2),check(5,3),check(7,2),check(7,3)],null,2));
