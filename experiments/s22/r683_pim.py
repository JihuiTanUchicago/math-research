# Round 683: PIM (induced matching using all a-values, value degree <= 2) is 2-SAT.
# Conflict graph K on cells: u ~ v if they share a b- or c-value, or if they are the b- and c-partners of a
# common cell y. PIM <=> choose one cell per a-group forming an independent set of K (2-SAT). Check vs brute force.
import sys, random, itertools, time
from collections import Counter
import networkx as nx
import r663_claw as R
def brute(H, d):
    groups = [[x for x in H if x[0] == p] for p in range(d)]
    for S in itertools.product(*groups):
        if any(len({x[f] for x in S}) < d for f in (1, 2)): continue
        vals = [{x[f] for x in S} for f in range(3)]
        if not any(y not in S and all(y[f] in vals[f] for f in range(3)) for y in H): return True
    return False
def twosat(H, d):
    groups = [[x for x in H if x[0] == p] for p in range(d)]
    if any(not g for g in groups): return False
    lit = {}
    for p, g in enumerate(groups):
        lit[g[0]] = (p, True)
        if len(g) == 2: lit[g[1]] = (p, False)
    def partner(y, f): return next((z for z in H if z != y and z[f] == y[f]), None)
    conf = set()
    for u, v in itertools.combinations(H, 2):
        if u[1] == v[1] or u[2] == v[2]: conf.add((u, v))
    for y in H:
        u, v = partner(y, 1), partner(y, 2)
        if u is not None and v is not None: conf.add((u, v))
    G = nx.DiGraph()   # implication graph; node (p, val) means X_p = val
    for p, g in enumerate(groups):
        G.add_nodes_from([(p, True), (p, False)])
        if len(g) == 1: G.add_edge((p, False), (p, True))
    for u, v in conf:
        (pu, su), (pv, sv) = lit[u], lit[v]
        # not (X_pu = su and X_pv = sv):  (X_pu = su) -> (X_pv = not sv), and symmetric
        G.add_edge((pu, su), (pv, not sv)); G.add_edge((pv, sv), (pu, not su))
    comp = {}
    for i, C in enumerate(nx.strongly_connected_components(G)):
        for x in C: comp[x] = i
    return all(comp[(p, True)] != comp[(p, False)] for p in range(d))
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 8); m = rng.randint(4, min(16, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b) if sys.argv[3] == 'tight' else (a, b, rng.randrange(n)))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        if any(sum(x[f] == y[f] for f in range(3)) > 1 for x, y in itertools.combinations(H, 2)): continue  # linear
        H, dims = R.relabel(H); d = dims[0]
        b, s = brute(H, d), twosat(H, d); st[(b, s)] += 1
        if b != s: print('MISMATCH', H, b, s, flush=True)
    print('STATS (brute, 2SAT):', dict(st))
