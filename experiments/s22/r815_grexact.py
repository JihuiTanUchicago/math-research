# Round 815: exact geometric rank in characteristic 2 for supports with every value in <= 2 cells.
# V = {(x, y): T(x, y, .) = 0}. For x supported exactly on S (a set of x-leg values), M(x) (z-values x y-values,
# entry x_a for the cell (a, y, z)) is the weighted bipartite y-z graph G_S on the cells with a in S; all degrees <= 2,
# so G_S is a union of paths and cycles. A path with e edges has rank ceil(e / 2) for nonzero weights; an even cycle
# with 2m edges has rank m unless det = prod(weights of one perfect matching) + prod(other) vanishes (char 2), in which
# case rank m - 1. On the torus (F^*)^S the conditions for a set K of cycles are binomial, solvable (char 2), of
# codimension rank_Q of the exponent-difference vectors w_C (w_C = 0: the cycle is singular identically).
# dim V = max over S, K of (|S| - rank(W_K)) + (n_y - rank_S + |K|), GR = n_x + n_y - dim V.
import itertools, sys
import numpy as np, networkx as nx
def gr_char2(H, legs=(0, 1, 2)):
    a_, b_, c_ = legs
    A = sorted({h[a_] for h in H}); B = sorted({h[b_] for h in H}, key=str); C = sorted({h[c_] for h in H}, key=str)
    ai = {v: i for i, v in enumerate(A)}; nx_, ny = len(A), len(B)
    best = -1
    for mask in range(1 << nx_):
        S = {A[i] for i in range(nx_) if mask >> i & 1}
        G = nx.MultiGraph()
        for h in H:
            if h[a_] in S: G.add_edge(('b', h[b_]), ('c', h[c_]), a=h[a_])
        rank = 0; cyc_w = []
        for comp in nx.connected_components(G):
            sub = G.subgraph(comp); e = sub.number_of_edges(); n = sub.number_of_nodes()
            if e == n - 1: rank += (e + 1) // 2
            else:  # cycle (e == n, even length since bipartite)
                rank += e // 2
                # walk the cycle, alternate edges
                start = next(iter(comp)); prev = None; node = start; edges = []; used = set()
                while True:
                    nxt = [(u, v, k, d) for u, v, k, d in sub.edges(node, keys=True, data=True) if (frozenset((u, v)), k) not in used]
                    if not nxt: break
                    u, v, k, d = nxt[0]; used.add((frozenset((u, v)), k)); edges.append(d['a'])
                    node = v if u == node else u
                    if node == start: break
                w = np.zeros(nx_)
                for t, av in enumerate(edges): w[ai[av]] += 1 if t % 2 == 0 else -1
                cyc_w.append(w)
        # choose K subset of cycles maximizing |K| - rank(W_K)
        m = len(cyc_w); gain = 0
        for r in range(m + 1):
            for K in itertools.combinations(range(m), r):
                rk = np.linalg.matrix_rank(np.array([cyc_w[i] for i in K])) if K else 0
                gain = max(gain, r - rk)
        best = max(best, len(S) + ny - rank + gain)
    return nx_ + ny - best
if __name__ == '__main__':
    from r644_sat import build, support
    V, E = build(3, [(1, 2, 3)]); cells = support(V, E)
    for legs in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        print('single-clause gadget legs', legs, 'GR_char2 =', gr_char2(cells, legs), flush=True)
