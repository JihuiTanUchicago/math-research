# Round 673: what would the claw rule buy?  Hybrid bound of r669 plus the (unproved) rule
#   Q(claw (+) X) <= Q(X) + 2  for every claw COMPONENT,
# i.e. in the split rule a claw component may be charged 2 instead of tau = 3 while another component
# uses its recursive bound.
import functools, itertools, io, contextlib
import r669_hybrid as H
with contextlib.redirect_stdout(io.StringIO()):
    from r644_sat import build
from r668_mu import make
def hybrid_claw(n, nb):
    full, nuind, bound0, tau = H.hybrid(n, nb)
    def nbr(x, mask): return {c: y for c, y in nb[x].items() if mask >> y & 1}
    def cells(mask): return [x for x in range(n) if mask >> x & 1]
    import networkx as nx
    def comps(mask):
        G = nx.Graph(); G.add_nodes_from(cells(mask))
        for x in cells(mask):
            for y in nbr(x, mask).values(): G.add_edge(x, y)
        return [sum(1 << v for v in C) for C in nx.connected_components(G)]
    def is_claw(c):
        cl = cells(c); return len(cl) == 4 and any(len(nbr(x, c)) == 3 for x in cl)
    @functools.lru_cache(None)
    def bound(mask):
        if mask == 0: return 0
        b = tau(mask); cs = comps(mask)
        if len(cs) > 1:
            claws = [c for c in cs if is_claw(c)]; rest = [c for c in cs if not is_claw(c)]
            if claws:
                rm = 0
                for c in rest: rm |= c
                b = min(b, 2 * len(claws) + bound(rm))
            b = min(b, min(bound(c) + sum(tau(d) for d in cs if d != c) for c in cs))
        if is_claw(mask): b = min(b, 2)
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
    return full, nuind, bound
for name, V, E in [('claw+claw', list(range(8)), [(0,1,1),(0,2,2),(0,3,3),(4,5,1),(4,6,2),(4,7,3)])] + [('one-clause gadget',) + build(3, [(1, 2, 3)])]:
    n, nb = make(V, E); full, nuind, bound = hybrid_claw(n, nb)
    print(name, 'nu_ind', nuind(full), 'hybrid+claw rule', bound(full), flush=True)
# minimal connected sub-supports of the gadget where the hybrid+claw bound exceeds nu_ind
import networkx as nx
V, E = build(3, [(1, 2, 3)]); n, nb = make(V, E); full, nuind, bound = hybrid_claw(n, nb)
G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from((u, v) for u, v, _ in E)
found = []
for k in range(4, 10):
    for S in itertools.combinations(range(n), k):
        if not nx.is_connected(G.subgraph(S)): continue
        mask = sum(1 << v for v in S)
        if bound(mask) > nuind(mask):
            found.append((k, S, nuind(mask), bound(mask), sorted(dict(G.subgraph(S).degree()).values())))
    if found: break
print('smallest excess sub-supports (size, cells, nu_ind, bound, degree sequence):')
for f in found[:6]: print(f)
print('labels:', {v: V[v] for v in found[0][1]} if found else None)
