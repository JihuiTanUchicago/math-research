# Round 723: conjecture C711 (pattern level): for tight connected two-cell-group supports, a feasible zero pattern
# (r722_sat.sat_full_pattern) exists iff a perfect induced matching exists. Random check for given d.
import sys, random, time
from collections import Counter
from r683_pim import twosat
from r666_lin import tight_lp
from r722_sat import sat_full_pattern
d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d
grp = lambda x: x // 2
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
def rand_matching(p):
    pts = list(range(n)); rng.shuffle(pts); m = []
    while len(pts) >= 2:
        a = pts.pop()
        if rng.random() < p:
            cand = [b for b in pts if grp(b) != grp(a)]
            if cand: b = rng.choice(cand); pts.remove(b); m.append((a, b))
    return m
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(n):
        if x not in lab: lab[x] = v; v += 1
    return lab
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    p = rng.choice([0.6, 0.8, 0.95])
    mb, mc = rand_matching(p), rand_matching(p)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not tight_lp(H): continue
    pim = twosat(H, d); pat = sat_full_pattern(H)
    st[('PIM', pim, 'pattern', pat)] += 1
    if pat and not pim: print('C711 FAIL', H, flush=True)
print('d', d, 'STATS', dict(st))
