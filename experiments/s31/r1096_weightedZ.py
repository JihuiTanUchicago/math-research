# Round 1096: weighted-Z repair of the signed 2-lift. H = (V x {0,1}) u Z u Z' u {w}, |Z| = |Z'| = t = |V| = N0.
# Signed lift on V x {0,1} (every p_a gets N0 - 1 edges, twins non-adjacent); w adjacent to every p_a; Z adjacent to all
# p0, Z' adjacent to all p1; Z and Z' each a disjoint union of K_s (s | t); between Z and Z' a (t - s + 1)-regular
# bipartite graph (circulant). Then every vertex has degree N0 + t = (N - 1)/2, N = 4 N0 + 1, half of all pairs are edges.
# Claim to test: omega(H) >= K + s + 1 iff A = 1.
import itertools, sys
import networkx as nx
sys.path.insert(0, '.')
from r1094_andreev_clique import build, andreev
def make_H(G, V, s):
    N0 = len(V); t = N0; H = nx.Graph()
    for v in V: H.add_node((v, 0)); H.add_node((v, 1))
    for p, q in itertools.combinations(V, 2):
        if G.has_edge(p, q): H.add_edge((p, 0), (q, 0)); H.add_edge((p, 1), (q, 1))
        else: H.add_edge((p, 0), (q, 1)); H.add_edge((p, 1), (q, 0))
    for v in V:
        for a in (0, 1): H.add_edge('w', (v, a))
    Z = [('z', i) for i in range(t)]; Zp = [('zp', i) for i in range(t)]
    for i in range(t):
        H.add_edge(Z[i], (V[0], 0)) if False else None
    for zi in Z:
        for v in V: H.add_edge(zi, (v, 0))
    for zi in Zp:
        for v in V: H.add_edge(zi, (v, 1))
    for blk in range(t // s):
        for i, j in itertools.combinations(range(blk * s, blk * s + s), 2):
            H.add_edge(Z[i], Z[j]); H.add_edge(Zp[i], Zp[j])
    for i in range(t):
        for d in range(t - s + 1): H.add_edge(Z[i], Zp[(i + d) % t])
    return H
def _main():
    out = []
    for k, L in [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2)]:
        xs = list(itertools.product((0, 1), repeat=2 ** k))
        As = [[f[i * L:(i + 1) * L] for i in range(k)] for f in itertools.product((0, 1), repeat=k * L)]
        for s in (2, 3):
            res = {0: set(), 1: set()}; degbad = 0; N0 = None; skip = False
            for x in xs:
                for a in As:
                    G, K, _ = build(k, L, x, a)
                    V = sorted(G.nodes, key=str)
                    if len(V) % s: skip = True; break
                    H = make_H(G, V, s); N = H.number_of_nodes(); N0 = len(V)
                    if any(d != (N - 1) // 2 for _, d in H.degree()): degbad += 1
                    res[andreev(k, x, a)].add(max(len(c) for c in nx.find_cliques(H)))
                if skip: break
            if skip:
                out.append(f"k={k} L={L} s={s}: skipped (s does not divide N0)"); print(out[-1]); continue
            ok = (max(res[0]) < K + s + 1) and (min(res[1]) >= K + s + 1)
            out.append(f"k={k} L={L} s={s}: N0={N0}, N={N}, K={K}, threshold K+s+1={K+s+1}, degree violations={degbad}, omega A=0: {sorted(res[0])}, A=1: {sorted(res[1])}, separates={ok}")
            print(out[-1], flush=True)
    open('r1096_out.txt', 'w').write("\n".join(out) + "\n")

if __name__ == '__main__':
    _main()
