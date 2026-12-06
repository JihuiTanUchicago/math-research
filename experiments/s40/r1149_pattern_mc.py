"""Round 1149 (item 57): advantage of single monotone pattern terms on Tseitin-Karp pairs (Petersen base, m = 40).
For a fixed labelled pattern H on h of the 40 vertex slots, the monotone term [H subset of pi(K)] for a random relabelling
pi has probability (#injective copies of H in K) / (40)_h. Monte Carlo with common random placements for even and odd.
Patterns: random graphs on h vertices with edge probability q (connected or not), and 'clique-heavy' patterns."""
import numpy as np, networkx as nx, itertools, sys
sys.path.insert(0, 'experiments/s40')
import importlib.util
spec = importlib.util.spec_from_file_location("k", "experiments/s40/r1147_tseitin_clique.py")
# re-implement karp to avoid re-running the script body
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
        if all(loc[a][e] == loc[b][e] for e in loc[a] if e in loc[b]): G.add_edge(a, b)
    return nx.to_numpy_array(nx.convert_node_labels_to_integers(G), dtype=bool)
B = nx.petersen_graph(); even = {v: 0 for v in B}; odd = dict(even); odd[0] = 1
Ae, Ao = karp(B, even), karp(B, odd); m = Ae.shape[0]
rng = np.random.default_rng(1149); T = 400000
print(f"m={m}, density={Ae.sum()/(m*(m-1)):.3f}", flush=True)
for (h, q, label) in [(10, 0.3, "random h=10 q=0.3"), (15, 0.2, "random h=15 q=0.2"), (20, 0.15, "random h=20 q=0.15"),
                      (30, 0.1, "random h=30 q=0.1"), (12, 0.6, "random h=12 q=0.6"), (8, 1.0, "K8"), (9, 1.0, "K9"), (10, 1.0, "K10")]:
    Hg = nx.gnp_random_graph(h, q, seed=h * 7 + int(q * 100)); E = np.array(list(Hg.edges())) if Hg.number_of_edges() else np.zeros((0, 2), int)
    ce = co = 0
    for _ in range(T // 20000):
        P = np.array([rng.permutation(m)[:h] for _ in range(20000)])
        u = P[:, E[:, 0]]; v = P[:, E[:, 1]]
        ce += np.all(Ae[u, v], axis=1).sum(); co += np.all(Ao[u, v], axis=1).sum()
    pe, po = ce / T, co / T; se = np.sqrt(max(pe * (1 - pe), 1e-12) / T)
    print(f"{label}: edges={len(E)} Pr_even={pe:.5f} Pr_odd={po:.5f} diff={pe-po:+.5f} (std err ~ {se:.5f})", flush=True)
