# Round 1108: parity of L bits is a projection of (L+1)-Clique on 2L vertices (walk gadget, final layer only state 1).
import itertools, networkx as nx
def build(L, a):
    classes = [[(0, 0)]] + [[(j, s) for s in ((0, 1) if j < L else (1,))] for j in range(1, L + 1)]
    V = [v for c in classes for v in c]; cls = {v: i for i, c in enumerate(classes) for v in c}
    G = nx.Graph(); G.add_nodes_from(V)
    for p, q in itertools.combinations(V, 2):
        if cls[p] == cls[q]: continue
        (j, s), (j2, t) = sorted((p, q))
        if j2 == j + 1: e = (t == s ^ a[j])
        else: e = True
        if e: G.add_edge(p, q)
    return G, len(classes), len(V)
out = []
for L in range(1, 11):
    bad = 0
    for a in itertools.product((0, 1), repeat=L):
        G, K, N = build(L, a)
        bad += ((max(len(c) for c in nx.find_cliques(G)) >= K) != (sum(a) % 2 == 1))
    out.append(f"L={L}: N={N}, K={K}, inputs={2**L}, mismatches={bad}")
print("\n".join(out)); open('r1108_out.txt', 'w').write("\n".join(out) + "\n")
