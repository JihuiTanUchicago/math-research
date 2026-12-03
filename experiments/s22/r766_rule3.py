# Round 766: codimension-one pattern system for all K (A = [I | N], N supported on K) with
#  - R154 cases for single groups p_l (l not in K): M = E_ll (type b or c), carrier, pairing;
#  - for each l in K, the merged pair (p_l, q): carrier at (l,l) among its 4 cells, never exactly one nonzero term
#    elsewhere, and the SYLVESTER RULE: rank(b's) + rank(c's) <= 5, so all four b-vectors lie in a plane containing e_l
#    or all four c-vectors do; hence the b-vectors (or the c-vectors) have equal supports outside coordinate l, among
#    those with some nonzero coordinate outside l.
# Question: unsatisfiable on all tight connected d = 4 supports with nu_ind = 2 (for every q, K, bijection)?
import sys, random, time, itertools
from collections import Counter
from pysat.solvers import Minisat22
exec(open('r759_patK.py').read().split('st = Counter()')[0])
USE_SYL = int(sys.argv[4]) if len(sys.argv) > 4 else 1
VIRT = int(sys.argv[5]) if len(sys.argv) > 5 else 1
SHARE = int(sys.argv[6]) if len(sys.argv) > 6 else 1
def sys_sat(H, q, perm, K):
    r = d - 1
    nb = 1 + max(x[1] for x in H); nc = 1 + max(x[2] for x in H)
    cnt = [0]
    def new(): cnt[0] += 1; return cnt[0]
    B = [[new() for _ in range(r)] for _ in range(nb)]; C = [[new() for _ in range(r)] for _ in range(nc)]
    cl = []; T = {}
    def term(x, i, j):
        if (x, i, j) not in T:
            t = new(); cl.extend([[-t, B[x[1]][i]], [-t, C[x[2]][j]], [t, -B[x[1]][i], -C[x[2]][j]]]); T[(x, i, j)] = t
        return T[(x, i, j)]
    idx = {g: perm[t] for t, g in enumerate([g for g in range(d) if g != q])}
    inv = {l: g for g, l in idx.items()}
    qc = [x for x in H if x[0] == q]
    sides = {}
    for l in range(r):
        g = inv[l]; gc = [x for x in H if x[0] == g]
        if l not in K:
            ty = new()
            for x in gc:
                for i in range(r):
                    if i != l: cl.append([-ty, -B[x[1]][i]]); cl.append([ty, -C[x[2]][i]])
            cells = gc
        else:
            cells = gc + qc
            if USE_SYL:
                sb = new(); sides[l] = sb   # sb: b-side is the low-rank side, else c-side
                for side, M_, sel in (('b', B, 1), ('c', C, 2)):
                    vals = sorted({x[sel] for x in cells})
                    nzo = {}
                    for v in vals:
                        z = new(); nzo[v] = z
                        outs = [M_[v][i] for i in range(r) if i != l]
                        cl.append([-z] + outs)
                        for o in outs: cl.append([z, -o])
                    lit = sb if side == 'b' else -sb
                    for u, v in itertools.combinations(vals, 2):
                        for i in range(r):
                            if i == l: continue
                            cl.append([-lit, -nzo[u], -nzo[v], -M_[u][i], M_[v][i]])
                            cl.append([-lit, -nzo[u], -nzo[v], M_[u][i], -M_[v][i]])
        for i in range(r):
            for j in range(r):
                ts = [term(x, i, j) for x in cells]
                if i == l and j == l: cl.append(ts)
                else:
                    for t in ts: cl.append([-t] + [s for s in ts if s != t])
    if SHARE and len(qc) == 2:
        for l, m in itertools.combinations(sorted(K), 2):
            for side, M_, sel in (('b', B, 1), ('c', C, 2)):
                u, v = qc[0][sel], qc[1][sel]
                if u == v: continue
                # diff: supports of u and v differ and both nonempty -> u, v independent
                nzu = new(); nzv = new(); diff = new()
                cl.append([-nzu] + [M_[u][i] for i in range(r)]); cl.append([-nzv] + [M_[v][i] for i in range(r)])
                for i in range(r): cl.append([nzu, -M_[u][i]]); cl.append([nzv, -M_[v][i]])
                xs = []
                for i in range(r):
                    x_ = new(); xs.append(x_)   # x_ -> u[i] != v[i]
                    cl.append([-x_, M_[u][i], M_[v][i]]); cl.append([-x_, -M_[u][i], -M_[v][i]])
                cl.append([-diff] + xs)
                lit_l = sides[l] if side == 'b' else -sides[l]; lit_m = sides[m] if side == 'b' else -sides[m]
                for x_ in xs: cl.append([diff, -x_])
                allv = {x[sel] for x in H if x[0] in (inv[l], inv[m], q)}
                for w in allv:
                    for i in range(r):
                        if i in (l, m): continue
                        cl.append([-lit_l, -lit_m, -nzu, -nzv, -diff, -M_[w][i]])
    if VIRT:
        for l, m in itertools.combinations(sorted(K), 2):
            cells = [x for x in H if x[0] in (inv[l], inv[m])]
            for i in range(r):
                for j in range(r):
                    ts = [term(x, i, j) for x in cells]
                    if (i, j) in ((l, l), (m, m)): cl.append(ts)
                    else:
                        for t in ts: cl.append([-t] + [s_ for s_ in ts if s_ != t])
    with Minisat22(bootstrap_with=cl) as S: return S.solve()
st = Counter(); t0 = time.time(); seen = set(); shown = 0
Ks = None
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not tight_lp(H): continue
    seen.add(key)
    if nu_ind(H) != d - 2: continue
    r = d - 1
    Ks = [set(c) for m in range(1, r + 1) for c in itertools.combinations(range(r), m)]
    satK = [len(K) for K in Ks if any(sys_sat(H, q, perm, K) for q in range(d) for perm in itertools.permutations(range(r)))]
    st[('support', 'satisfiable |K| values', tuple(sorted(set(satK))))] += 1
    if satK and shown < 3: shown += 1; print('SAT', H, sorted(set(satK)), flush=True)
    if len(seen) % 20000 == 0: print('PROGRESS', dict(st), round(time.time() - t0), flush=True)
print('d', d, 'supports', len(seen)); [print(v, k_) for k_, v in sorted(st.items(), key=str)]
