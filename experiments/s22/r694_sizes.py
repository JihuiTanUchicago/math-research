# Round 694: sizes (number of a-values) of connected components of the hard-core remainders.
import sys, random, time
from collections import Counter
import numpy as np, networkx as nx
import r663_claw as R
from r666_lin import tight_lp
from r676_model import Q_format_model
import r693_s, r694_repair as P
captured = []; orig_S = r693_s.S
def S2(H, B, C, rows, X, st):
    if not X:
        groups = Counter(x[0] for x in H)
        if H and not any(groups[x[0]] == 1 for x in H) and all(r693_s.vec(M, x[f], rows).any() for x in H for f, M in ((1, B), (2, C))):
            captured.append((list(H), B, C, list(rows)))
    return orig_S(H, B, C, rows, X, st)
r693_s.S = S2
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 8); m = rng.randint(4, min(16, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    f = min(range(3), key=lambda k: dims[k]); H = [tuple(x[k] for k in [f] + [k for k in range(3) if k != f]) for x in H]
    if not tight_lp(H): continue
    out = Q_format_model(H)
    if out is None: continue
    Hp, Bm, Cm = out; captured.clear()
    try: r693_s.S(Hp, np.array(Bm), np.array(Cm), list(range(len(Bm))), [], Counter())
    except r693_s.Fail: pass
    for (Hr, B, C, rows) in captured:
        G = nx.Graph(); G.add_nodes_from(Hr)
        for u in Hr:
            for v in Hr:
                if u < v and any(u[k] == v[k] for k in range(3)): G.add_edge(u, v)
        for comp in nx.connected_components(G):
            st[len({y[0] for y in comp})] += 1
print('component a-value counts of hard-core remainders:', dict(sorted(st.items())))
