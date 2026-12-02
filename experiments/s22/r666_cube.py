# Round 666: the linear non-tight counterexamples to Q = nu_ind (all cells centres, 8 cells, 4x4x4).
import re, ast, io, contextlib, networkx as nx
from r665_lstar import centre
import r663_claw as R
with contextlib.redirect_stdout(io.StringIO()):
    from r608_sat3 import Qge_sat
ex = []
for f in ['r666_c.txt', 'r666_d.txt']:
    for line in open(f):
        m = re.match(r"case (\[.*\]) tight False Q (\d+) nu_ind (\d+)", line)
        if m and m.group(2) != m.group(3): ex.append(ast.literal_eval(m.group(1)))
def cg(H):
    G = nx.Graph(); G.add_nodes_from(H)
    for i, x in enumerate(H):
        for y in H[i+1:]:
            for k in range(3):
                if x[k] == y[k]: G.add_edge(x, y, c=k)
    return G
Gs = [cg(H) for H in ex]
print('cubic graphs isomorphic to Q3 cube:', [nx.is_isomorphic(G, nx.hypercube_graph(3)) for G in Gs])
print('pairwise edge-coloured isomorphic to first:', [nx.is_isomorphic(Gs[0], G, edge_match=lambda a, b: True) for G in Gs])
print('bipartite:', [nx.is_bipartite(G) for G in Gs])
H = ex[0]; H2, d = R.relabel(H); print('example', H2)
for p in []:
    print('F%d Q>=3:' % p, Qge_sat(d, H2, 3, p), flush=True)
W8 = nx.circulant_graph(8, [1, 4])
print('Wagner (Mobius ladder M8):', nx.is_isomorphic(Gs[0], W8))
from networkx.algorithms.approximation import maximum_independent_set
print('alpha(Gamma) =', max(len(s) for k in range(1, 5) for s in __import__('itertools').combinations(H, k) if all(not Gs[0].has_edge(a, b) for a, b in __import__('itertools').combinations(s, 2))))
print('nu_ind =', R.nuind(H))
