# Round 698: Lemma K test: if Q(T_Z) < d_a (number of a-values), is Q(Z) = max_p Q(Z - G_p) (delete one a-group)?
# F2 SAT; tight value-degree-2 supports; also test with b and c in the role of a.
import sys, random, time
from collections import Counter
import r663_claw as R
from r666_lin import tight_lp
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 6); m = rng.randint(4, min(9, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    if not tight_lp(H): continue
    q = R.Q(H, R.nuind(H))
    for f in range(3):
        if q >= dims[f]: continue
        ok = any(R.Qge([x for x in H if x[f] != v], q) for v in range(dims[f]))
        st[('factor', f, 'Lemma K holds', ok)] += 1
        if not ok: print('LEMMA K FAILS', H, f, q, flush=True)
print('STATS', dict(sorted(st.items(), key=str)))
