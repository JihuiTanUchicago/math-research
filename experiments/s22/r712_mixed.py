# Round 712 (mixed types, from r711_typec.py): check R157 on F2 data: full restrictions (SAT) of random connected tight all-pairs supports in which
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
    alive = [[x for x in g if B[:, x[1]].any() and C[:, x[2]].any()] for g in Gs]
    ch = [I for I in itertools.product(*alive) if len({x[1] for x in I}) == d and len({x[2] for x in I}) == d]
    good = [is_pim(H, list(I)) for I in ch]
    st[('mixed', 'value-distinct choice exists', bool(ch), 'all such PIM', all(good), 'some PIM', any(good))] += 1
    for I, g in zip(ch, good):
        if not g:
            st["surround among value-distinct non-vanishing choices"] += 1
            if st["shown"] < 2:
                st["shown"] += 1; print("EX", H, "choice", I, "ip", ip, "\nB", B.tolist(), "\nC", C.tolist(), flush=True)
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
