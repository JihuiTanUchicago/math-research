# Round 718: R9 = R8 with bad rank-1 cells carrying only indices of rank-2 group supports (from r717_bias.py)
# Round 714b (rule R2: rank-2 groups pick the cell carrying their SDR index): admissibility with rank-2 groups. F2 full restrictions of random connected tight all-pairs supports
# having a rank-2 group. Rank-1 groups: type c if both c-vectors are multiples of e_{i_p}, else b; cell admissible
# if non-vanishing and not bad (bad = shares its free value (b for type c, c for type b) with a non-vanishing cell of
# a rank-1 group of the other type). Rank-2 groups: candidate rules R0 'both cells admissible', and R1 'also bad if
# sharing b-value with a non-vanishing type-b rank-1 cell or c-value with a non-vanishing type-c rank-1 cell'.
# For each rule: does a value-distinct admissible choice exist, and is every such choice a PIM?
import sys, random, time, itertools
from collections import Counter
import numpy as np
import networkx as nx
from r666_lin import tight_lp
from r698_pure import model
import itertools as _it
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def model2(dims, cells, r, p0=0):
    # as r698_pure.model, plus: group p0 matrix has M[0,0] = M[1,1] = 1 (forces a rank-2 group, up to symmetry)
    pool = IDPool(); cl = []
    M = [[[pool.id((f, i, v)) for v in range(dims[f])] for i in range(r)] for f in range(3)]
    def AND2(x, y):
        v = pool.id(('and2', x, y)); cl.extend([[-v, x], [-v, y], [v, -x, -y]]); return v
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    def xor_chain(lits):
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        return cur
    for i, j, k in _it.product(range(r), repeat=3):
        cl.append([xor_chain([AND3(M[0][i][a], M[1][j][b], M[2][k][c]) for a, b, c in cells])] if i == j == k else [-xor_chain([AND3(M[0][i][a], M[1][j][b], M[2][k][c]) for a, b, c in cells])])
    G0 = [x for x in cells if x[0] == p0]
    for t in (0, 1):
        cl.append([xor_chain([AND2(M[1][t][b], M[2][t][c]) for a, b, c in G0])])
    S = Cadical153(bootstrap_with=cl)
    if not S.solve(): return None
    m = set(l for l in S.get_model() if l > 0)
    return [np.array([[int(M[f][i][v] in m) for v in range(dims[f])] for i in range(r)]) for f in range(3)]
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
st = Counter(); t0 = time.time(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(), rand_matching()
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    G = nx.Graph([(('c', i), (f, x[f])) for i, x in enumerate(H) for f in range(3)])
    if not nx.is_connected(G) or not tight_lp(H): continue
    out = model2([d, 1 + max(x[1] for x in H), 1 + max(x[2] for x in H)], H, d)
    if out is None: continue
    A, B, C = out
    Gs = [[x for x in H if x[0] == p] for p in range(d)]
    Ms = [sum(np.outer(B[:, x[1]], C[:, x[2]]) for x in Gs[p]) % 2 for p in range(d)]
    S = [set(np.nonzero(np.diag(M))[0]) for M in Ms]
    nv = lambda x: B[:, x[1]].any() and C[:, x[2]].any()
    ty = {}
    for p in range(d):
        if len(S[p]) == 1:
            i = min(S[p]); ty[p] = 'c' if all(set(np.nonzero(C[:, x[2]])[0]) <= {i} for x in Gs[p]) else 'b'
    def bad1(x):
        p = x[0]
        if p in ty:
            f = 1 if ty[p] == 'c' else 2
            return any(z[0] != p and z[f] == x[f] and z[0] in ty and ty[z[0]] != ty[p] and nv(z) for z in H)
        return False
    def bad2(x):
        if x[0] in ty: return bad1(x)
        return any(z[0] != x[0] and z[0] in ty and nv(z) and ((z[1] == x[1] and ty[z[0]] == 'b') or (z[2] == x[2] and ty[z[0]] == 'c')) for z in H)
    ip = {p: min(S[p]) for p in ty}
    def pinned(vec, k):   # vec is a nonzero multiple of e_k
        nz = np.nonzero(vec)[0]; return len(nz) == 1 and nz[0] == k
    def bad_r4(x):
        p = x[0]
        if p not in ty: return False
        f = 1 if ty[p] == 'c' else 2; M = B if f == 1 else C
        vec = M[:, x[f]]
        if not any(z[0] != p and z[f] == x[f] and nv(z) for z in H): return False
        return any(pinned(vec, k) for k in range(d) if k != ip[p])
    def K(x):
        p = x[0]
        if not nv(x): return set()
        if p not in ty: return {k for k in S[p] if B[k, x[1]] and C[k, x[2]]}
        f = 1 if ty[p] == 'c' else 2; vec = (B if f == 1 else C)[:, x[f]]
        shared = any(z[0] != p and z[f] == x[f] and nv(z) for z in H)
        if not (shared and vec[ip[p]] == 0): return {ip[p]}
        r2sup = set().union(*[S[q] for q in range(d) if q not in ty]) if any(q not in ty for q in range(d)) else set()
        return {int(k) for k in np.nonzero(vec)[0] if k in r2sup}
    Ks = {x: K(x) for x in H}
    choices = []
    for I in itertools.product(*Gs):
        if len({x[1] for x in I}) < d or len({x[2] for x in I}) < d: continue
        if not any(all(perm[j] in Ks[I[j]] for j in range(d)) for perm in itertools.permutations(range(d))): continue
        ok = True
        for M, f in ((B, 1), (C, 2)):
            pure = [int(np.nonzero(M[:, x[f]])[0][0]) for x in I if np.count_nonzero(M[:, x[f]]) == 1]
            if len(pure) != len(set(pure)): ok = False
        if ok: choices.append(I)
    good = [is_pim(H, list(I)) for I in choices]
    st[('R9', 'rank-2 present', not all(len(s) == 1 for s in S), 'choice exists', bool(choices), 'all PIM', all(good))] += 1
    if (not choices or not all(good)) and st['shownR6'] < 3:
        st['shownR6'] += 1; print('FR9', H, 'S', [sorted(map(int, s)) for s in S], 'K', {x: sorted(Ks[x]) for x in H}, 'bad', [I for I, g in zip(choices, good) if not g], '\nB', B.tolist(), '\nC', C.tolist(), flush=True)
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
