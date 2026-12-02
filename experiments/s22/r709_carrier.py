# Round 709: all-rank-1 full restrictions (F2 and F3 via SAT on F2 only here). Carriers of group p: cells x with
# b_x[i_p] c_x[i_p] != 0 where S_p = {i_p}. Does every carrier choice give a PIM? Classify failing choices by the
# violated condition (shared b-value, shared c-value, surrounded cell) and the group types (b, c, bc).
import sys, random, time, itertools
from collections import Counter
import numpy as np
import networkx as nx
from r666_lin import tight_lp
from r698_pure import model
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
def why(H, I):
    for x, y in itertools.combinations(I, 2):
        if x[1] == y[1]: return 'shared b'
        if x[2] == y[2]: return 'shared c'
    vals = [set(x[f] for x in I) for f in range(3)]
    if any(all(z[f] in vals[f] for f in range(3)) for z in H if z not in I): return 'surround'
    return None
st = Counter(); t0 = time.time(); shown = 0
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
    if any(len(s) != 1 for s in sup): continue
    ip = [min(s) for s in sup]
    def typ(p):
        tb = all(set(np.nonzero(B[:, x[1]])[0]) <= {ip[p]} for x in Gs[p]); tc = all(set(np.nonzero(C[:, x[2]])[0]) <= {ip[p]} for x in Gs[p])
        return ('b' if tb else '') + ('c' if tc else '')
    types = [typ(p) for p in range(d)]
    car = [[x for x in Gs[p] if B[ip[p], x[1]] and C[ip[p], x[2]]] for p in range(d)]
    res = [why(H, list(I)) for I in itertools.product(*car)]
    st[('some ok', any(r is None for r in res), 'all ok', all(r is None for r in res))] += 1
    for I, r in zip(itertools.product(*car), res):
        if r: st[('fail reason', r)] += 1
        if r and shown < 3:
            shown += 1; print('FAIL', r, H, 'types', types, 'ip', ip, 'choice', I, '\nB', B.tolist(), '\nC', C.tolist(), flush=True)
    st[('carriers per group', tuple(sorted(len(c) for c in car)))] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
