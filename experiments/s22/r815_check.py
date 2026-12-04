# Round 815: checks of r815_grexact.py. (1) F_2 point count from the stratification (over F_2 every cycle is singular)
# versus brute force (r815_gr.py logic). (2) GR_char2 of the d = 4 Segre type (R189: GR = 3) and <2,2,2>.
import itertools, math
import networkx as nx
from r644_sat import build, support
from r811_gr import rank_mod
from r815_grexact import gr_char2
def count_strat(H):
    A = sorted({h[0] for h in H}); B = sorted({h[1] for h in H}, key=str); tot = 0
    for mask in range(1 << len(A)):
        S = {A[i] for i in range(len(A)) if mask >> i & 1}
        G = nx.MultiGraph(); G.add_nodes_from([('b', b) for b in B])
        for h in H:
            if h[0] in S: G.add_edge(('b', h[1]), ('c', h[2]))
        rank = 0
        for comp in nx.connected_components(G):
            sub = G.subgraph(comp); e = sub.number_of_edges(); n = sub.number_of_nodes()
            rank += (e + 1) // 2 if e == n - 1 else e // 2 - 1
        tot += 2 ** (len(B) - rank)
    return tot
def count_brute(H):
    A = sorted({h[0] for h in H}); B = sorted({h[1] for h in H}, key=str); C = sorted({h[2] for h in H}, key=str)
    ai = {v: i for i, v in enumerate(A)}; bi = {v: i for i, v in enumerate(B)}; ci = {v: i for i, v in enumerate(C)}; tot = 0
    for x in itertools.product(range(2), repeat=len(A)):
        M = [[0] * len(B) for _ in C]
        for h in H: M[ci[h[2]]][bi[h[1]]] = (M[ci[h[2]]][bi[h[1]]] + x[ai[h[0]]]) % 2
        tot += 2 ** (len(B) - rank_mod(M, 2))
    return tot
V, E = build(3, [(1, 2, 3)]); cells = support(V, E)
print('gadget F_2 count: strat', count_strat(cells), 'brute', count_brute(cells))
seg = [(0,1,2),(0,3,1),(1,2,0),(1,1,3),(2,0,1),(2,2,2),(3,3,3),(3,0,0)]
t2 = [(0,0,0),(0,1,1),(1,0,2),(1,1,3),(2,2,0),(2,3,1),(3,2,2),(3,3,3)]
for name, H in [('segre', seg), ('<2,2,2>', t2)]:
    print(name, 'F_2 count strat', count_strat(H), 'brute', count_brute(H), 'GR_char2', [gr_char2(H, l) for l in [(0,1,2),(1,2,0),(2,0,1)]])
