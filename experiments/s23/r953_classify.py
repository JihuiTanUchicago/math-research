# Round 953: check the classification of intersecting families in [m]^3 (star, majority family M(p), even cube E)
# on all maximal intersecting families for m <= 5.
import sys, itertools, networkx as nx
def check(m):
    cells = list(itertools.product(range(m), repeat=3))
    G = nx.Graph(); G.add_nodes_from(range(len(cells)))
    for i, j in itertools.combinations(range(len(cells)), 2):
        if any(cells[i][f] == cells[j][f] for f in range(3)): G.add_edge(i, j)
    def kind(F):
        F = [cells[i] for i in F]
        for f in range(3):
            if len({c[f] for c in F}) == 1: return 'star'
        for p in cells:
            if all(sum(c[f] == p[f] for f in range(3)) >= 2 for c in F): return 'majority'
        vals = [sorted({c[f] for c in F}) for f in range(3)]
        if all(len(v) == 2 for v in vals) and len(F) <= 4:
            par = {sum(vals[f].index(c[f]) for f in range(3)) % 2 for c in F}
            if len(par) == 1: return 'even cube'
        return 'OTHER'
    from collections import Counter
    st = Counter(kind(F) for F in nx.find_cliques(G))
    print('m', m, dict(st), flush=True)
for m in range(2, int(sys.argv[1]) + 1): check(m)
