# Round 688: does every full tight support have a full restriction with all two-cell a-groups of rank 2
# (no cancellation)?  F2.  If yes in all cases, R148 + this existence would give Lemma F.
import sys, random, time
from collections import Counter
import r663_claw as R
from r666_lin import tight_lp
from r675_gadget import Q_format
from r688_clean import Q_format_model_clean as Q_format_model_rank2
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter(); ex = []
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 7); m = rng.randint(4, min(14, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    f = min(range(3), key=lambda k: dims[k]); H = [tuple(x[k] for k in [f] + [k for k in range(3) if k != f]) for x in H]
    if not tight_lp(H) or not Q_format(H): continue
    ok = Q_format_model_rank2(H) is not None; st[('full', 'clean restriction exists', ok)] += 1
    if not ok and len(ex) < 3: ex.append(H); print('NO CLEAN RESTRICTION', H, flush=True)
print('STATS', dict(st))
