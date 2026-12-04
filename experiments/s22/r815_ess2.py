# Round 815: generalized deletion search. Removing a set S of cells that lies in one slice (a single cell, or all
# cells of one value) changes T by a tensor of slice rank 1, so Q(T) <= Q(T - S) + 1 (any field). If
# nu_ind(T - S) <= nu_ind(T) - 1 and Q(T - S) <= nu_ind(T - S), then Q(T) <= nu_ind(T).
# Bases: nu_ind <= 1 (R135), nu_ind = min #values of a leg (flattening), and optionally R137 (bipartite cell graph
# without degree-3 cells). Search with memo on the single-clause R136 gadget and small formulas.
import sys, itertools, time, random
import networkx as nx
from r814_ess import nu_ind
from r644_sat import build, support
USE_R137 = int(sys.argv[1]) if len(sys.argv) > 1 else 0
def cellgraph(cells):
    G = nx.Graph(); G.add_nodes_from(range(len(cells)))
    for i, j in itertools.combinations(range(len(cells)), 2):
        if any(cells[i][f] == cells[j][f] for f in range(3)): G.add_edge(i, j)
    return G
def base(cells, nu):
    if nu <= 1: return 'R135'
    if nu == min(len({c[f] for c in cells}) for f in range(3)): return 'flat'
    if USE_R137:
        G = cellgraph(cells)
        if nx.is_bipartite(G) and max((dg for _, dg in G.degree()), default=0) <= 2: return 'R137'
    return None
memo = {}
def search(cells, nu):
    key = frozenset(cells)
    if key in memo: return memo[key]
    b = base(cells, nu)
    if b: memo[key] = [b]; return memo[key]
    moves = [[c] for c in cells] + [[c for c in cells if c[f] == v] for f, v in sorted({(f, c[f]) for c in cells for f in range(3)}, key=str)]
    seen = set()
    for S in moves:
        fs = frozenset(S)
        if fs in seen: continue
        seen.add(fs)
        sub = [c for c in cells if c not in fs]; n2 = nu_ind(sub)
        if n2 <= nu - 1:
            r = search(sub, n2)
            if r is not None: memo[key] = [tuple(S)] + r; return memo[key]
    memo[key] = None; return None
for nvar, cl in [(3, [(1, 2, 3)]), (3, [(1, 2, -3)]), (3, [(1, 2, 3), (-1, -2, -3)])]:
    V, E = build(nvar, cl); cells = support(V, E); memo.clear(); t0 = time.time()
    nu = nu_ind(cells); r = search(cells, nu)
    print('clauses', cl, 'cells', len(cells), 'nu', nu, 'certificate', None if r is None else (len(r) - 1, r[-1]), 'memo', len(memo), round(time.time() - t0, 1), flush=True)
