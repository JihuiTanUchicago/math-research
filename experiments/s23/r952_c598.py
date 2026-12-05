# Round 952 (item 27): C598 over F2, threshold 2: does an intersecting support (nu = 1) force Q_F2 <= 1?
# Enumerate maximal intersecting families in [m]^3, all their subsets not inside one slice (up to symmetry not reduced),
# and test Q >= 2 over F2 with all-ones coefficients (over F2 every tensor is its support).
import sys, itertools, time, numpy as np, networkx as nx
from r949_gain import Qge
m = int(sys.argv[1]); TL = 30
cells = list(itertools.product(range(m), repeat=3))
G = nx.Graph(); G.add_nodes_from(range(len(cells)))
for i, j in itertools.combinations(range(len(cells)), 2):
    if any(cells[i][f] == cells[j][f] for f in range(3)): G.add_edge(i, j)
fams = [frozenset(c) for c in nx.find_cliques(G)]
print('maximal intersecting families', len(fams), 'sizes', sorted({len(f) for f in fams}), flush=True)
seen = set(); tested = 0; bad = 0; T0 = time.time()
for F in fams:
    F = sorted(F)
    if any(len({cells[i][f] for i in F}) == 1 for f in range(3)): continue
    if time.time() - T0 > float(sys.argv[2]): break
    for k in range(2, len(F) + 1):
        for sub in itertools.combinations(F, k):
            key = frozenset(sub)
            if key in seen: continue
            seen.add(key)
            cs = [cells[i] for i in sub]
            if any(len({c[f] for c in cs}) == 1 for f in range(3)): continue  # inside a slice: sr = 1
            T = np.zeros((m, m, m), int)
            for c in cs: T[c] = 1
            ok = Qge(T, 2, TL); tested += 1
            if ok is not False: bad += 1; print('Q>=2 or unknown:', ok, cs, flush=True)
print('m', m, 'tested', tested, 'Q>=2 or unknown', bad, 'time', round(time.time() - T0), flush=True)
