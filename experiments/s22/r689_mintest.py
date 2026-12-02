# Round 689: are minimum-weight full restrictions clean (no genuine cancellation group)?  Also: is the minimum
# weight equal to 2d (monomial) exactly when a perfect induced matching exists?
import sys, random, time
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r675_gadget import Q_format
from r689_minw import Q_format_minweight
from r689_moves import analyse
from r683_pim import twosat
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 6); m = rng.randint(4, min(12, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    f = min(range(3), key=lambda k: dims[k]); H = [tuple(x[k] for k in [f] + [k for k in range(3) if k != f]) for x in H]
    if not tight_lp(H) or not Q_format(H): continue
    Hp, Bm, Cm, w = Q_format_minweight(H); d = len(Bm)
    D, canc = analyse(Hp, np.array(Bm), np.array(Cm), d)
    st[('min weight clean', not canc)] += 1; st[('min weight == 2d', w == 2 * d)] += 1
print('STATS', dict(st))
