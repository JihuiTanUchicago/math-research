"""Round 1148 (item 57): CFI structure checks for Tseitin-Karp pairs.
(a) deletion isomorphism: K(B, even) minus the 4 vertices of any constraint v is isomorphic to K(B, odd) minus them;
(b) 3-WL (folklore 2-dim refinement on pairs already done) - here: counts of all connected patterns on 5 vertices
    via induced 5-subset isomorphism classes, compared between even and odd (K3,3 base, m = 24)."""
import itertools, networkx as nx, collections, sys, time
sys.path.insert(0, 'experiments/s40')
from r1147_tseitin_clique import karp
def karp_labeled(B, charge):
    G = nx.Graph(); loc = {}
    for v in B.nodes:
        es = sorted(tuple(sorted(e)) for e in B.edges(v))
        for bits in itertools.product((0, 1), repeat=len(es)):
            if sum(bits) % 2 == charge[v]:
                node = (v, bits); loc[node] = dict(zip(es, bits)); G.add_node(node)
    for a, b in itertools.combinations(list(G.nodes), 2):
        if a[0] == b[0]: continue
        if all(loc[a][e] == loc[b][e] for e in loc[a] if e in loc[b]): G.add_edge(a, b)
    return G
t0 = time.time()
for name, B in [("K3,3", nx.complete_bipartite_graph(3, 3)), ("Petersen", nx.petersen_graph())]:
    even = {v: 0 for v in B.nodes}; odd = dict(even); odd[0] = 1
    Ge, Go = karp_labeled(B, even), karp_labeled(B, odd)
    ok = []
    for v in B.nodes:
        He = Ge.subgraph([x for x in Ge if x[0] != v]).copy(); Ho = Go.subgraph([x for x in Go if x[0] != v]).copy()
        ok.append(nx.is_isomorphic(He, Ho))
    print(f"{name}: deletion isomorphism for all {len(ok)} constraints: {all(ok)} ({sum(ok)}/{len(ok)}); time {time.time()-t0:.0f}s", flush=True)
# induced 5-vertex pattern census on K3,3 base
B = nx.complete_bipartite_graph(3, 3); even = {v: 0 for v in B.nodes}; odd = dict(even); odd[0] = 1
Ge, Go = karp(B, even), karp(B, odd)
def census(G, r):
    cnt = collections.Counter()
    nodes = list(G)
    for S in itertools.combinations(nodes, r):
        H = G.subgraph(S)
        cnt[nx.weisfeiler_lehman_graph_hash(H, iterations=3) + str(H.number_of_edges())] += 1
    return cnt
ce, co = census(Ge, 5), census(Go, 5)
print(f"K3,3 base, induced 5-vertex census: {len(ce)} classes (even), {len(co)} (odd); identical: {ce == co}; time {time.time()-t0:.0f}s", flush=True)
ce6, co6 = census(Ge, 6), census(Go, 6)
diff = {k: (ce6[k], co6[k]) for k in set(ce6) | set(co6) if ce6[k] != co6[k]}
print(f"K3,3 base, induced 6-vertex census: identical: {ce6 == co6}; differing classes: {len(diff)}; time {time.time()-t0:.0f}s", flush=True)
