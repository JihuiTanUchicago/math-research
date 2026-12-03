# Round 755: purely combinatorial test. Supports with d groups of two cells, b- and c-values shared only between
# cyclically adjacent groups (t, t+1 mod d), each value used at most twice, no two cells sharing both values,
# connected. Question: tight => PIM?
import sys, random, itertools, time
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d
grp = lambda x: x // 2
def rand_match():
    pts = list(range(n)); rng.shuffle(pts); m = []
    used = set()
    for a in pts:
        if a in used or rng.random() > 0.8: continue
        cand = [b for b in pts if b not in used and b != a and (grp(b) - grp(a)) % d in (1, d - 1) and grp(b) != grp(a)]
        if cand:
            b = rng.choice(cand); used |= {a, b}; m.append((a, b))
    return m
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(n):
        if x not in lab: lab[x] = v; v += 1
    return lab
def connected(H):
    par = list(range(len(H)))
    def f(u):
        while par[u] != u: par[u] = par[par[u]]; u = par[u]
        return u
    for k in range(3):
        first = {}
        for i, x in enumerate(H):
            if x[k] in first: par[f(i)] = f(first[x[k]])
            else: first[x[k]] = i
    return len({f(i) for i in range(len(H))}) == 1
st = Counter(); t0 = time.time(); seen = set(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_match(), rand_match()
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H): continue
    seen.add(key)
    t = tight_lp(H); p = twosat_fast(H, d)
    st[('tight', t, 'PIM', bool(p))] += 1
    if t and not p and shown < 3: shown += 1; print('TIGHT NO PIM', H, flush=True)
print('d', d, 'supports', len(seen), dict(st))
