# Round 694: all-pairs tight value-degree-2 linear supports with 3 a-values (6 cells) and no perfect induced
# matching; which are not already excluded by a smaller dimension (Q <= min dim < 3)?  Enumerate up to relabelling.
import itertools
from collections import Counter
import networkx as nx
import r663_claw as R
from r683_pim import twosat
from r666_lin import tight_lp
seen = []; stats = Counter()
pool = [(a, b, c) for a in range(3) for b in range(6) for c in range(6)]
def canon(H):
    G = nx.Graph()
    for i, x in enumerate(H):
        G.add_node(('c', i), t='cell')
        for f in range(3): G.add_node((f, x[f]), t=f); G.add_edge(('c', i), (f, x[f]))
    return G
count = 0
for g0 in itertools.combinations([x for x in pool if x[0] == 0], 2):
    if g0 != ((0, 0, 0), (0, 1, 1)): continue          # normalise group 0
    for g1 in itertools.combinations([x for x in pool if x[0] == 1 and x[1] <= 3 and x[2] <= 3], 2):
        for g2 in itertools.combinations([x for x in pool if x[0] == 2 and x[1] <= 5 and x[2] <= 5], 2):
            H = list(g0 + g1 + g2)
            if any(sum(1 for y in H if y[f] == x[f]) > 2 for x in H for f in range(3)): continue
            if any(sum(x[f] == y[f] for f in range(3)) > 1 for x, y in itertools.combinations(H, 2)): continue
            H2, d = R.relabel(H)
            if twosat(H2, 3): continue
            if min(d) < 3: stats['Hall (smaller dimension)'] += 1; continue
            if not tight_lp(H2): stats['not tight'] += 1; continue
            G = canon(H2)
            if any(nx.is_isomorphic(G, G2, node_match=lambda u, v: u['t'] == v['t']) for G2, _ in seen): continue
            seen.append((G, H2))
print(dict(stats)); print('tight all-pairs d=3 obstructions with all dimensions >= 3 (up to relabelling):', len(seen))
for _, H in seen: print(H)
