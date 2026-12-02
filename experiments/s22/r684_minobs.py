# Round 684: minimal PIM obstructions. Fullness passes to sub-supports Z[P'] (keep the a-values in P'), since
# deleting an a-slice lowers Q by at most 1. So Lemma F <=> every minimal PIM obstruction is non-full.
# Catalogue minimal obstructions (greedy minimal a-subsets) up to coloured isomorphism of the cell graph.
import sys, random, itertools, time
from collections import Counter
import networkx as nx
import r663_claw as R
from r683_pim import twosat
from r675_gadget import Q_format
def has_pim(H):
    H2, d = R.relabel(H); return twosat(H2, d[0])
def cellgraph(H):
    G = nx.Graph(); G.add_nodes_from(range(len(H)))
    for i, j in itertools.combinations(range(len(H)), 2):
        for f in range(3):
            if H[i][f] == H[j][f]: G.add_edge(i, j, c=f)
    for i, x in enumerate(H):
        G.nodes[i]['priv'] = tuple(sum(1 for y in H if y[f] == x[f]) == 1 for f in range(3))
    return G
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); classes = []; st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 7); m = rng.randint(3, min(14, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        if has_pim(H): continue
        P = sorted({x[0] for x in H})
        changed = True
        while changed:
            changed = False
            for p in P:
                Q = [q for q in P if q != p]
                if Q and not has_pim([x for x in H if x[0] in Q]): P = Q; changed = True; break
        M = [x for x in H if x[0] in P]
        G = cellgraph(M)
        for k, (G2, cnt, ex) in enumerate(classes):
            if nx.is_isomorphic(G, G2, node_match=lambda u, v: u['priv'] == v['priv'], edge_match=lambda u, v: u['c'] == v['c']):
                classes[k] = (G2, cnt + 1, ex); break
        else:
            M2, d2 = R.relabel(M)
            hall = not any(True for _ in [0]) 
            classes.append((G, 1, (M2, d2)))
    print('minimal obstruction classes:', len(classes))
    for G, cnt, (M, d) in sorted(classes, key=lambda t: len(t[2][0]))[:25]:
        da = 1 + max(x[0] for x in M)
        full = Q_format(M) if da == min(d) else 'a not smallest'
        print('cells', len(M), 'a-values', da, 'dims', d, 'count', cnt, 'full?', full, M, flush=True)
