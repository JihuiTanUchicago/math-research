# Round 678: how often do full tight supports have no private-a cell, and what do they look like?
import sys, random, time
from collections import Counter
import r663_claw as R
from r676_model import Q_format_model
from r666_lin import tight_lp
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter(); ex = []
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 7); m = rng.randint(4, min(13, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, d = R.relabel(H)
    if not tight_lp(H): continue
    out = Q_format_model(H)
    if out is None: continue
    Hp = out[0]; r = len(out[1])
    sizes = Counter(Counter(x[0] for x in Hp).values())
    key = 'no private-a cell' if sizes.get(1, 0) == 0 else 'has private-a cell'
    st[key] += 1
    if key == 'no private-a cell' and len(ex) < 3: ex.append((Hp, r))
print('STATS', dict(st)); print('examples', ex)
