# Round 719: Laplace reduction test. F2 full restrictions with a rank-2 group p (S_p = {i, j}). For every valid
# q != p (D[q,j] != 0, minor(q,j) != 0) reduce: Z - G_q with B, C without row j. If the reduced restriction is
# all-rank-1, enumerate all R158 choices I (non-vanishing, non-bad, value-distinct; any such is a PIM of Z - G_q by
# R158) and test: does EVERY I extend to a PIM of Z by the row-j cell(s) x of G_q (b_x[j] c_x[j] != 0)? by some cell?
import sys, random, time, itertools
from collections import Counter
import numpy as np
import networkx as nx
from r666_lin import tight_lp
from r708_rule import is_pim
exec(open('r717_bias.py').read().split('rng = random.Random')[0].split('import r663_claw')[0])  # imports
src = open('r717_bias.py').read()
exec(src[src.index('def model2'):src.index('rng = random.Random')].replace("out = model2", "out = model2"))
def det2(M):
    M = [list(r) for r in np.array(M) % 2]; k = len(M)
    for c in range(k):
        piv = next((r for r in range(c, k) if M[r][c]), None)
        if piv is None: return 0
        M[c], M[piv] = M[piv], M[c]
        for r in range(k):
            if r != c and M[r][c]: M[r] = [(a + b) % 2 for a, b in zip(M[r], M[c])]
    return 1
def r158_choices(Hs, groups, Bm, Cm):
    k = Bm.shape[0]; Gs = {p: [x for x in Hs if x[0] == p] for p in groups}
    Ms = {p: sum(np.outer(Bm[:, x[1]], Cm[:, x[2]]) for x in Gs[p]) % 2 for p in groups}
    S = {p: set(np.nonzero(np.diag(Ms[p]))[0]) for p in groups}
    if any(len(S[p]) != 1 for p in groups): return None
    ip = {p: min(S[p]) for p in groups}
    nv = lambda x: Bm[:, x[1]].any() and Cm[:, x[2]].any()
    ty = {p: ('c' if all(set(np.nonzero(Cm[:, x[2]])[0]) <= {ip[p]} for x in Gs[p]) else 'b') for p in groups}
    def bad(x):
        f = 1 if ty[x[0]] == 'c' else 2
        return any(z[0] != x[0] and z[f] == x[f] and ty[z[0]] != ty[x[0]] and nv(z) for z in Hs)
    allowed = [[x for x in Gs[p] if nv(x) and not bad(x)] for p in groups]
    n = len(groups)
    return [list(I) for I in itertools.product(*allowed) if len({x[1] for x in I}) == n and len({x[2] for x in I}) == n]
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
    out = model2([d, 1 + max(x[1] for x in H), 1 + max(x[2] for x in H)], H, d)
    if out is None: continue
    A, B, C = out
    Gs = [[x for x in H if x[0] == p] for p in range(d)]
    Ms = [sum(np.outer(B[:, x[1]], C[:, x[2]]) for x in Gs[p]) % 2 for p in range(d)]
    D = np.array([np.diag(M) for M in Ms]) % 2
    st['restrictions'] += 1
    for p in range(d):
        Sp = list(np.nonzero(D[p])[0])
        if len(Sp) != 2: continue
        for j in Sp:
            valid = [q for q in range(d) if D[q, j] and det2(np.delete(np.delete(D, q, 0), j, 1))]
            st[('valid q exist', bool(valid), 'only q = p', valid == [p])] += 1
            for q in valid:
                if q == p: continue
                keep = [r for r in range(d) if r != j]
                rest = [x for x in H if x[0] != q]; groups = [r for r in range(d) if r != q]
                ch = r158_choices(rest, groups, B[keep], C[keep])
                if ch is None: st['reduced not all-rank-1'] += 1; continue
                rowj = [x for x in Gs[q] if B[j, x[1]] and C[j, x[2]]]
                ev = [any(is_pim(H, I + [x]) for x in rowj) for I in ch]
                es = [any(is_pim(H, I + [x]) for x in Gs[q]) for I in ch]
                st[('#R158 choices > 0', bool(ch), 'every extends via row-j cell', all(ev), 'every extends via some cell', all(es))] += 1
                st[('SOME R158 choice extends via row-j cell', any(ev), 'via some cell', any(es))] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
