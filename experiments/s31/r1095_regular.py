# Round 1095: regularise a projection into Clique. Input: a labelled complete graph on V (labels: const 0, const 1, or a
# literal). Output H on V x {0,1} + {z}: for a non-matched pair {p,q} with label l: p0q0 = p1q1 = l, p0q1 = p1q0 = not l;
# for a matched pair {p,p'} (perfect matching M of constant-0 pairs): edges p1p'1, p0p'1, p1p'0 present, p0p'0 absent;
# twins p0p1 absent; z adjacent to all p0. Every vertex then has degree |V| = (|H|-1)/2 for every input, and H has exactly
# half of all pairs as edges. Claim to test: omega(H) >= K + 1 iff G has a K-clique (A = 1).
import itertools, sys
import networkx as nx
sys.path.insert(0, '.')
from r1094_andreev_clique import build, andreev
def labelled(k, L):
    # labels from build(): an edge is constant if it is the same for all inputs
    xs = list(itertools.product((0, 1), repeat=2 ** k))
    As = [[f[i * L:(i + 1) * L] for i in range(k)] for f in itertools.product((0, 1), repeat=k * L)]
    graphs = [(x, a, build(k, L, x, a)[0]) for x in xs for a in As]
    V = sorted(graphs[0][2].nodes, key=str)
    const0 = [(p, q) for p, q in itertools.combinations(V, 2) if not any(G.has_edge(p, q) for _, _, G in graphs)]
    return V, const0, graphs
def regularise(G, V, M):
    H = nx.Graph(); mate = {}
    for p, q in M: mate[p] = q; mate[q] = p
    for v in V: H.add_node((v, 0)); H.add_node((v, 1))
    H.add_node('z')
    for v in V: H.add_edge('z', (v, 0))
    for p, q in itertools.combinations(V, 2):
        if mate.get(p) == q:
            H.add_edge((p, 1), (q, 1)); H.add_edge((p, 0), (q, 1)); H.add_edge((p, 1), (q, 0))
        else:
            l = G.has_edge(p, q)
            if l: H.add_edge((p, 0), (q, 0)); H.add_edge((p, 1), (q, 1))
            else: H.add_edge((p, 0), (q, 1)); H.add_edge((p, 1), (q, 0))
    return H
out = []
for k, L in [(1, 1), (1, 2), (2, 1), (2, 2)]:
    V, const0, graphs = labelled(k, L)
    if len(V) % 2:
        # add a dummy vertex (constant 0 to all); it can be matched with anything
        V = V + ['dummy']; const0 = const0 + [(v, 'dummy') for v in V[:-1]]
        for _, _, G in graphs: G.add_node('dummy')
    F = nx.Graph(); F.add_nodes_from(V, ); F.add_edges_from(const0)
    M = nx.max_weight_matching(F, maxcardinality=True)
    if 2 * len(M) != len(V):
        out.append(f"k={k} L={L}: no perfect matching of constant-0 pairs"); print(out[-1]); continue
    K = 1 + k * (L + 1); bad = 0; degbad = 0; tot = 0; omegas = {}
    for x, a, G in graphs:
        H = regularise(G, V, M)
        N = H.number_of_nodes()
        if any(d != (N - 1) // 2 for _, d in H.degree()): degbad += 1
        w = max(len(c) for c in nx.find_cliques(H)); A = andreev(k, x, a)
        omegas.setdefault(A, set()).add(w)
        bad += ((w >= K + 1) != bool(A)); tot += 1
    out.append(f"k={k} L={L}: |V(G)|={len(V)}, N={N}, K+1={K+1}, inputs={tot}, degree violations={degbad}, mismatches={bad}, omega(H) values A=0: {sorted(omegas.get(0, []))}, A=1: {sorted(omegas.get(1, []))}")
    print(out[-1], flush=True)
open('r1095_out.txt', 'w').write("\n".join(out) + "\n")
