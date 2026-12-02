# Round 680: surround-type obstructions for Lemma F. Supports (tight, value degree <= 2, smallest factor = a)
# with an SDR of distinct b- and c-values (one cell per a-value) but no induced one. Check fullness (F2 format SAT)
# and collect the smallest examples.
import sys, random, itertools, time
from collections import Counter
import r663_claw as R
from r666_lin import tight_lp
from r675_gadget import Q_format
from r678_strong import induced
def sdrs(H, d):
    groups = [[x for x in H if x[0] == p] for p in range(d)]
    for S in itertools.product(*groups):
        if all(len({x[f] for x in S}) == d for f in (1, 2)): yield S
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter(); ex = {}
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 7); m = rng.randint(4, min(14, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    f = min(range(3), key=lambda k: dims[k]); H = [tuple(x[k] for k in [f] + [k for k in range(3) if k != f]) for x in H]
    if not tight_lp(H): continue
    d = 1 + max(x[0] for x in H); S = list(sdrs(H, d))
    if not S: st['Hall obstruction'] += 1; continue
    if any(induced(list(s), H) for s in S): st['induced SDR exists'] += 1; continue
    full = Q_format(H); st[('surround obstruction', 'full', full)] += 1
    key = len(H)
    if key not in ex or len(ex[key]) < 2: ex.setdefault(key, []).append(H)
print('STATS', dict(st))
for k in sorted(ex)[:3]: print('size', k, ex[k])
