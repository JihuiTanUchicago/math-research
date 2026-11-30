function experiment(p, lambda) {
  const rows = [0,1].map(a => Array.from({length:p}, (_,b) =>
    [b, p+(a+b)%p, 2*p+(a+lambda*b)%p]));
  const covers = rows.map(row => row.reduce((masks, triple) =>
    masks.flatMap(mask => triple.map(v => mask | (1 << v))), [0]));
  const hits = (mask, triple) => triple.filter(v => mask & (1 << v));
  let quotient = 0, compatible = 0;
  for (const A of covers[0]) {
    for (const B of covers[1]) {
      if (A & B) continue;
      if (!rows[0].every(t => hits(B,t).length === 1) ||
          !rows[1].every(t => hits(A,t).length === 1)) continue;
      quotient++;
      if (rows[0].every(t => rows[1].some(s =>
        hits(A,t)[0] === hits(A,s)[0] && hits(B,t)[0] === hits(B,s)[0]))) compatible++;
    }
  }
  console.log({p, lambda, pairs:covers[0].length*covers[1].length, quotient, compatible});
}
experiment(5,3);
experiment(7,3);
