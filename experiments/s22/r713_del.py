# Round 713: Laplace deletion step. For a full restriction with diagonal matrix D (rows = groups, cols = output
# indices), deleting output index i and a group q with D[q,i] != 0 and det(D minus row q, col i) != 0 leaves a full
# restriction of Z - G_q of size d - 1 (any field). Question (F2 data, restrictions with a rank-2 group): does some
# perfect induced matching of Z - G_q extend by a cell of G_q to one of Z, for i in a rank-2 support / for some i?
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
def det2(M):
    M = [list(r) for r in np.array(M) % 2]; k = len(M)
    for c in range(k):
        piv = next((r for r in range(c, k) if M[r][c]), None)
        if piv is None: return 0
        M[c], M[piv] = M[piv], M[c]
        for r in range(k):
            if r != c and M[r][c]: M[r] = [(a + b) % 2 for a, b in zip(M[r], M[c])]
    return 1
def pims(Hs, groups):
    Gs = [[x for x in Hs if x[0] == p] for p in groups]
    return [list(I) for I in itertools.product(*Gs) if is_pim(Hs, list(I))]
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(), rand_matching()
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    G = nx.Graph([(('c', i), (f, x[f])) for i, x in enumerate(H) for f in range(3)])
    if not nx.is_connected(G) or not tight_lp(H): continue
    out = model([d, 1 + max(x[1] for x in H), 1 + max(x[2] for x in H)], H, d)
    if out is None: continue
    A, B, C = out
    Gs = [[x for x in H if x[0] == p] for p in range(d)]
    Ms = [sum(np.outer(B[:, x[1]], C[:, x[2]]) for x in Gs[p]) % 2 for p in range(d)]
    D = np.array([np.diag(M) for M in Ms]) % 2
    r2 = [p for p in range(d) if np.count_nonzero(D[p]) == 2]
    if not r2: continue
    res = {}
    for i in range(d):
        ok = False
        for q in range(d):
            if not D[q, i] or not det2(np.delete(np.delete(D, q, 0), i, 1)): continue
            rest = [x for x in H if x[0] != q]
            for I in pims(rest, [p for p in range(d) if p != q]):
                if any(is_pim(H, I + [x]) for x in Gs[q]): ok = True; break
            if ok: break
        res[i] = ok
    in_r2 = {i for p in r2 for i in np.nonzero(D[p])[0]}
    st[('some i works', any(res.values()), 'some i in a rank-2 support works', any(res[i] for i in in_r2), 'every i works', all(res.values()))] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
