# Round 700: larger Lemma K test. r = nu_ind < d (= Q on these supports by C642 data). If the first optimal
# restriction already has a zero A-column, Lemma K holds; otherwise test Q(Z - G_p) >= r for some p by SAT.
import sys, random, time
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r698_pure import model
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 6); m = rng.randint(4, min(10, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    if not tight_lp(H): continue
    r = R.nuind(H)
    if r < 1 or r >= dims[0]: continue
    out = model(dims, H, r)
    if out is None: st['no restriction at nu_ind'] += 1; continue
    A = out[0]
    if any(not A[:, p].any() for p in range(dims[0])): st['zero column in first solution'] += 1; continue
    ok = any(R.Qge([x for x in H if x[0] != p], r) for p in range(dims[0]))
    st[('Lemma K via SAT', ok)] += 1
    if not ok: print('LEMMA K FAILS?', H, r, flush=True)
print('STATS', dict(st))
