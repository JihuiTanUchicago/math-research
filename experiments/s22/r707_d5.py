# Round 707b: random connected tight all-pairs linear supports with d a-values (2d cells): does 'some case survives
# propagation' (r707_prop2.alive_case) coincide with 'has a perfect induced matching'?
import sys, random, time, itertools
from collections import Counter
import networkx as nx
from r683_pim import twosat
from r666_lin import tight_lp
from r707_prop2 import alive_case
d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d
grp = lambda x: x // 2
def rand_matching():
    pts = list(range(n)); rng.shuffle(pts); m = []
    while len(pts) >= 2:
        a = pts.pop()
        if rng.random() < 0.85:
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
    mb, mc = rand_matching(), rand_matching()
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    G = nx.Graph([(('c', i), (f, x[f])) for i, x in enumerate(H) for f in range(3)])
    if not nx.is_connected(G) or not tight_lp(H): continue
    pim = twosat(H, d); al = alive_case(H)
    st[('PIM', pim, 'alive case', al)] += 1
    if al and not pim: print('ALIVE WITHOUT PIM', H, flush=True)
print('d', d, 'STATS', dict(st))
