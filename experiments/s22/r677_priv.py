# Round 677: structure tests for Lemma F (full case). For full tight supports (Q = #a-values d):
# (1) every private-a cell lies in some induced matching of size d?  (2) its b- and c-neighbours y, w have
#     a-groups of size 2 (proved);  (3) Z - {x, y, w} is full with d - 1 a-values (proved).
import sys, random, itertools, time
from collections import Counter
import r663_claw as R
from r676_model import Q_format_model
from r666_lin import tight_lp
def induced_full(H, d):
    groups = [[x for x in H if x[0] == p] for p in range(d)]
    res = []
    for S in itertools.product(*groups):
        if any(len({x[f] for x in S}) < d for f in (1, 2)): continue
        vals = [{x[f] for x in S} for f in range(3)]
        if any(y not in S and all(y[f] in vals[f] for f in range(3)) for y in H): continue
        res.append(set(S))
    return res
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 7); m = rng.randint(4, min(13, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    if not tight_lp(H): continue
    out = Q_format_model(H)
    if out is None: continue
    Hp = out[0]; d = len(out[1]); IMs = induced_full(Hp, d)
    st['full'] += 1; st['has size-d induced matching'] += bool(IMs)
    for x in Hp:
        if sum(1 for y in Hp if y[0] == x[0]) == 1:
            st[('private-a cell in some size-d IM', any(x in I for I in IMs))] += 1
print('STATS', dict(st))
