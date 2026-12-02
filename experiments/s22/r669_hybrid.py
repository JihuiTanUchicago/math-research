# Round 669: hybrid certified upper bound for Q (any field) on value-degree-2 linear supports.
# Rules (all rigorous):
#  (S) substitution: Q(Z) <= 1 + max_x min_{f,g} Qhat(Z - x - N_f(x) - N_g(x)), Qhat = max over value deletions;
#  (T) Q <= sr <= tau = slice covering number = |Z| - (maximum matching of the cell graph);
#  (C) Q(A (+) B) <= Q(A) + sr(B) <= bound(A) + tau(B) for a split into unions of components.
import sys, itertools, functools, io, contextlib
import networkx as nx
with contextlib.redirect_stdout(io.StringIO()):
    from r644_sat import build
from r668_mu import make, solver

CLAW = True
def hybrid(n, nb):
    full, nuind, _, _ = solver(n, nb)
    def nbr(x, mask): return {c: y for c, y in nb[x].items() if mask >> y & 1}
    def cells(mask): return [x for x in range(n) if mask >> x & 1]
    @functools.lru_cache(None)
    def tau(mask):
        G = nx.Graph(); G.add_nodes_from(cells(mask))
        for x in cells(mask):
            for y in nbr(x, mask).values(): G.add_edge(x, y)
        return len(G) - len(nx.max_weight_matching(G, maxcardinality=True))
    def comps(mask):
        G = nx.Graph(); G.add_nodes_from(cells(mask))
        for x in cells(mask):
            for y in nbr(x, mask).values(): G.add_edge(x, y)
        return [sum(1 << v for v in C) for C in nx.connected_components(G)]
    @functools.lru_cache(None)
    def bound(mask):
        if mask == 0: return 0
        b = tau(mask)
        cs = comps(mask)
        if len(cs) > 1:
            b = min(b, min(bound(c) + sum(tau(d) for d in cs if d != c) for c in cs))
        cl = cells(mask)
        if CLAW and len(cl) == 4 and any(len(nbr(x, mask)) == 3 for x in cl): b = min(b, 2)  # (K) Q(claw) = 2 (round 662)
        worst = 0
        for x in cells(mask):
            N = nbr(x, mask); best = None
            for f, g in itertools.combinations((1, 2, 3), 2):
                d = 1 << x
                for c in (f, g):
                    if c in N: d |= 1 << N[c]
                v = bhat(mask & ~d); best = v if best is None else min(best, v)
            worst = max(worst, best)
            if 1 + worst >= b: return b
        return min(b, 1 + worst)
    @functools.lru_cache(None)
    def bhat(mask):
        if mask == 0: return 0
        best = bound(mask)
        for x in cells(mask):
            N = nbr(x, mask)
            if len(N) < 3: best = max(best, bhat(mask & ~(1 << x)))
            for c, y in N.items():
                if y > x: best = max(best, bhat(mask & ~(1 << x) & ~(1 << y)))
        return best
    return full, nuind, bound, tau

def run(name, V, E):
    n, nb = make(V, E); full, nuind, bound, tau = hybrid(n, nb)
    print(name, 'cells', n, 'nu_ind', nuind(full), 'tau', tau(full), 'hybrid bound', bound(full), flush=True)

if __name__ == '__main__':
    run('claw', list(range(4)), [(0, 1, 1), (0, 2, 2), (0, 3, 3)])
    run('claw+claw', list(range(8)), [(0, 1, 1), (0, 2, 2), (0, 3, 3), (4, 5, 1), (4, 6, 2), (4, 7, 3)])
    run('W+W', list(range(6)), [(0, 1, 1), (1, 2, 2), (2, 0, 3), (3, 4, 1), (4, 5, 2), (5, 3, 3)])
    V, E = build(3, [(1, 2, 3)]); run('one-clause gadget', V, E)
    V, E = build(3, [(1, -2, 3)]); run('one-clause gadget (mixed signs)', V, E)
