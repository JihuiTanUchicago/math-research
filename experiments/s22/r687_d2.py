# Round 687: all linear value-degree-2 supports with exactly 2 a-values (up to 4 cells) WITHOUT a perfect induced
# matching, up to relabelling; print them with their dimensions.
import itertools
import networkx as nx
import r663_claw as R
from r683_pim import twosat
seen = []
def canon(H):
    G = nx.Graph()
    for i, x in enumerate(H):
        G.add_node(('c', i))
        for f in range(3): G.add_edge(('c', i), (f, x[f]))
    return G
for m in range(2, 5):
    pool = [(a, b, c) for a in range(2) for b in range(4) for c in range(4)]
    for H in itertools.combinations(pool, m):
        H = list(H)
        if len({x[0] for x in H}) != 2: continue
        if any(sum(1 for y in H if y[f] == x[f]) > 2 for x in H for f in range(3)): continue
        if any(sum(x[f] == y[f] for f in range(3)) > 1 for x, y in itertools.combinations(H, 2)): continue
        H2, d = R.relabel(H)
        if twosat(H2, 2): continue
        G = canon(H2)
        if any(nx.is_isomorphic(G, G2, node_match=lambda u, v: (u if isinstance(u, str) else 0) == (v if isinstance(v, str) else 0)) for G2, _ in seen): continue
        seen.append((G, (H2, d)))
for G, (H, d) in seen: print(len(H), 'cells, dims', d, H)
