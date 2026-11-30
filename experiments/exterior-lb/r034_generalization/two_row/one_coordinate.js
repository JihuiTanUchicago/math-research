function test(p, lam) {
  const rows = [0,1].map(a => Array.from({length:p}, (_,b) =>
    [b,p+(a+b)%p,2*p+(a+lam*b)%p]));
  const mask = row => row.reduce((choices, triple) =>
    choices.flatMap(m => triple.map(v => m | (1<<v))), [0]);
  const has = (m,v) => Boolean(m & (1<<v));
  const transversal = (m,row) => row.every(t => t.filter(v => has(m,v)).length === 1);
  const block = v => rows[0].findIndex(t => t.includes(v));
  let common = 0, projected = 0, pass = 0;
  for (const A of mask(rows[0])) {
    if (!transversal(A,rows[1])) continue;
    common++;
    for (const H of mask(rows[0].map(t => t.filter(v => !has(A,v))))) {
      if (!transversal(H,rows[1])) continue;
      projected++;
      const ok = rows[1].every(t => {
        const j = block(t.find(v => has(A,v)));
        const i = block(t.find(v => has(H,v)));
        const k = block(t.find(v => !has(A|H,v)));
        return j===i || j===k || i===k;
      });
      if (ok) pass++;
    }
  }
  return {p,lambda:lam,firstCovers:3**p,common,projected,pass};
}
console.log(JSON.stringify([test(5,3),test(7,3)],null,2));
