"""Round 1147 (item 57): Karp clause graphs of Tseitin formulas (CFI-type pairs). Base graph B (3-regular); variables on
edges; constraint at vertex v: parity of incident edges = charge(v). Karp graph: a vertex for each (v, local satisfying
assignment); two vertices of different constraints adjacent iff their assignments agree on shared edge variables.
Even total charge -> satisfiable -> clique of size |V(B)|; odd -> no such clique. We compare clique numbers, counts of
small patterns (triangles, 4-cycles as subgraphs, K4), degree sequences and 1-WL / 2-WL (folklore) refinement."""
import itertools, networkx as nx, collections, hashlib
def karp(B, charge):
    G = nx.Graph(); loc = {}
    for v in B.nodes:
        es = sorted(tuple(sorted(e)) for e in B.edges(v))
        for bits in itertools.product((0, 1), repeat=len(es)):
            if sum(bits) % 2 == charge[v]:
                node = (v, bits); loc[node] = dict(zip(es, bits)); G.add_node(node)
    nodes = list(G.nodes)
    for a, b in itertools.combinations(nodes, 2):
        if a[0] == b[0]: continue
        la, lb = loc[a], loc[b]
        if all(la[e] == lb[e] for e in la if e in lb): G.add_edge(a, b)
    return nx.convert_node_labels_to_integers(G)
def wl1(G, rounds=10):
    col = {v: 0 for v in G}
    for _ in range(rounds):
        sig = {v: (col[v], tuple(sorted(col[u] for u in G[v]))) for v in G}
        m = {s: i for i, s in enumerate(sorted(set(sig.values())))}
        new = {v: m[sig[v]] for v in G}
        if len(set(new.values())) == len(set(col.values())): col = new; break
        col = new
    return sorted(collections.Counter(col.values()).values())
def wl2(G, rounds=6):
    V = list(G); idx = {v: i for i, v in enumerate(V)}
    col = {(a, b): (a == b, G.has_edge(a, b)) for a in V for b in V}
    for _ in range(rounds):
        new = {}
        for a in V:
            for b in V:
                new[(a, b)] = (col[(a, b)], tuple(sorted((col[(a, c)], col[(c, b)]) for c in V)))
        m = {s: i for i, s in enumerate(sorted(set(new.values()), key=repr))}
        new = {k: m[v] for k, v in new.items()}
        if len(set(new.values())) == len(set(col.values())): col = new; break
        col = new
    return hashlib.md5(repr(sorted(collections.Counter(col.values()).values())).encode()).hexdigest()[:10]
def counts(G):
    tri = sum(nx.triangles(G).values()) // 3
    k4 = sum(1 for c in nx.enumerate_all_cliques(G) if len(c) == 4)
    omega = max(len(c) for c in nx.find_cliques(G))
    c4 = 0
    A = nx.to_numpy_array(G)
    import numpy as np
    A2 = A @ A; deg = A.sum(1)
    c4 = int(round((np.trace(A2 @ A2) - 2 * (deg ** 2).sum() + deg.sum()) / 8))
    return dict(n=G.number_of_nodes(), e=G.number_of_edges(), omega=omega, tri=tri, k4=k4, c4=c4, degs=sorted(set(dict(G.degree()).values())))
for name, B in [("K4", nx.complete_graph(4)), ("K33", nx.complete_bipartite_graph(3, 3)), ("Petersen", nx.petersen_graph())]:
    even = {v: 0 for v in B.nodes}; odd = dict(even); odd[list(B.nodes)[0]] = 1
    Ge, Go = karp(B, even), karp(B, odd)
    ce, co = counts(Ge), counts(Go)
    w1 = (wl1(Ge) == wl1(Go)); w2 = (wl2(Ge) == wl2(Go)) if Ge.number_of_nodes() <= 40 else None
    print(f"{name}: |V(B)|={B.number_of_nodes()} even: {ce} | odd: {co} | 1-WL equal: {w1} | 2-WL equal: {w2} | isomorphic: {nx.is_isomorphic(Ge, Go) if Ge.number_of_nodes() <= 24 else 'skipped'}", flush=True)
