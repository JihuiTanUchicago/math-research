# Round 712: R158 rule check (non-vanishing, non-bad cells, distinct values) on mixed all-rank-1 F2 restrictions.
# (from r711_typec.py): check R157 on F2 data: full restrictions (SAT) of random connected tight all-pairs supports in which
# every a-group matrix has rank one and is of type c (both c-vectors multiples of e_{i_p}). R157: choosing one
# non-vanishing cell per group with pairwise distinct b-values always exists and is a perfect induced matching.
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
    sup = [set(np.nonzero(np.diag(M))[0]) for M in Ms]
    if any(len(s) != 1 or np.count_nonzero(M) != 1 for s, M in zip(sup, Ms)): st['not all rank 1'] += 1; continue
    ip = [min(s) for s in sup]
    tc = all(set(np.nonzero(C[:, x[2]])[0]) <= {ip[x[0]]} for x in H)
    tb = all(set(np.nonzero(B[:, x[1]])[0]) <= {ip[x[0]]} for x in H)
    if tc or tb: continue
    nv = lambda x: B[:, x[1]].any() and C[:, x[2]].any()
    # assigned type: c if both c-vectors of the group are multiples of e_{i_p}, else b
    ty = ['c' if all(set(np.nonzero(C[:, x[2]])[0]) <= {ip[p]} for x in Gs[p]) else 'b' for p in range(d)]
    assert all(ty[p] == 'c' or all(set(np.nonzero(B[:, x[1]])[0]) <= {ip[p]} for x in Gs[p]) for p in range(d))
    def bad(x):
        f = 1 if ty[x[0]] == 'c' else 2
        return any(z[0] != x[0] and z[f] == x[f] and ty[z[0]] != ty[x[0]] and nv(z) for z in H)
    allowed = [[x for x in g if nv(x) and not bad(x)] for g in Gs]
    st[('max bad per group', max(sum(1 for x in g if nv(x) and bad(x)) for g in Gs))] += 1
    ch = [I for I in itertools.product(*allowed) if len({x[1] for x in I}) == d and len({x[2] for x in I}) == d]
    st[('mixed', 'R158 choice exists', bool(ch), 'all are PIM', all(is_pim(H, list(I)) for I in ch))] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
