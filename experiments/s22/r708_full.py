# Round 708b: actual full restrictions (F2, SAT) of random connected tight all-pairs supports. Classify groups by
# rank of M_p (1 or 2); read-off: SDR i_p with delta_p[i_p] != 0 and a cell x of G_p with b_x[i_p] c_x[i_p] != 0.
# Does some read-off give a perfect induced matching, by number of rank-2 groups?
import sys, random, time, itertools
from collections import Counter
import numpy as np
import networkx as nx
from r666_lin import tight_lp
from r698_pure import model
from r708_rule import is_pim
d = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); T = float(sys.argv[3]); n = 2 * d
grp = lambda x: x // 2
def rand_matching():
    pts = list(range(n)); rng.shuffle(pts); m = []
    while len(pts) >= 2:
        a = pts.pop()
        if rng.random() < 0.6:
            cand = [b for b in pts if grp(b) != grp(a)]
            if cand: b = rng.choice(cand); pts.remove(b); m.append((a, b))
    return m
def labels(m):
    lab = {}; v = 0
    for a, b in m: lab[a] = lab[b] = v; v += 1
    for x in range(n):
        if x not in lab: lab[x] = v; v += 1
    return lab
def rank2(M):
    M = M % 2
    if not M.any(): return 0
    return 1 if all((M[i] == 0).all() or (M[i] == M[np.nonzero(M.any(1))[0][0]]).all() for i in range(len(M))) else 2
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(), rand_matching()
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    G = nx.Graph([(('c', i), (f, x[f])) for i, x in enumerate(H) for f in range(3)])
    if not nx.is_connected(G) or not tight_lp(H): continue
    dims = [d, 1 + max(x[1] for x in H), 1 + max(x[2] for x in H)]
    out = model(dims, H, d)
    if out is None: continue
    A, B, C = out
    Gs = [[x for x in H if x[0] == p] for p in range(d)]
    Ms = [sum(np.outer(B[:, x[1]], C[:, x[2]]) for x in Gs[p]) % 2 for p in range(d)]
    k2 = sum(rank2(M) == 2 for M in Ms)
    good = False
    for perm in itertools.permutations(range(d)):
        if not all(Ms[p][perm[p], perm[p]] for p in range(d)): continue
        opts = [[x for x in Gs[p] if B[perm[p], x[1]] and C[perm[p], x[2]]] for p in range(d)]
        if any(is_pim(H, list(I)) for I in itertools.product(*opts)): good = True; break
    st[('rank-2 groups', k2, 'read-off PIM', good)] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
