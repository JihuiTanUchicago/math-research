# Auditor script (run 37): checks for proofs/LEMMA_K_ACYCLIC_CLAUDE.md and proofs/LEMMA_K_GADGET_CLAUDE.md.
# Python 3 standard library only. Modes:
#   forest  : rank = term rank for forest patterns over F_2, F_3, F_5 (random forests, random nonzero entries)
#   hall    : nu_match(F minus the cells of S) >= d - |S| on random two-cell degree-two supports (cyclic or not)
#   census D: all linear degree-two supports with D groups of one or two cells (every group-size profile, connected
#             or not): acyclic + tight ones, their nu_ind, slice covering number; exceptions to 'nu_ind >= D - 1'
#             (optional third argument: least number of one-cell groups; 'census 4' takes several minutes)
import sys, itertools, random
from fractions import Fraction
sys.dont_write_bytecode = True
def rank_mod(M, p):
    M = [r[:] for r in M]; rk = 0
    for c in range(len(M[0]) if M else 0):
        pv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if pv is None: continue
        M[rk], M[pv] = M[pv], M[rk]; inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p: f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
def matching(edges, nl):                    # bipartite maximum matching, edges = list of (left, right)
    adj = {}
    for l, r in edges: adj.setdefault(l, []).append(r)
    mr = {}
    def aug(l, seen):
        for r in adj.get(l, []):
            if r in seen: continue
            seen.add(r)
            if r not in mr or aug(mr[r], seen): mr[r] = l; return True
        return False
    return sum(1 for l in adj if aug(l, set()))
def forest_mode():
    rnd = random.Random(371); tot = 0
    for p in (2, 3, 5):
        for _ in range(3000):
            n2, n3 = rnd.randint(1, 7), rnd.randint(1, 7)
            par = list(range(n2 + n3)); edges = []
            def f(x):
                while par[x] != x: x = par[x]
                return x
            cand = [(v, u) for v in range(n2) for u in range(n3)]; rnd.shuffle(cand)
            for v, u in cand:
                if rnd.random() < 0.6 and f(v) != f(n2 + u): par[f(v)] = f(n2 + u); edges.append((v, u))
            M = [[0] * n3 for _ in range(n2)]
            for v, u in edges: M[v][u] = rnd.randint(1, p - 1)
            assert rank_mod(M, p) == matching(edges, n2), (p, edges); tot += 1
    print('forest: rank = term rank on', tot, 'random forest patterns over F_2, F_3, F_5')
def partitions(pts, grp):                   # blocks of size <= 2, no block inside an a-group
    if not pts: yield []; return
    a, rest = pts[0], pts[1:]
    for m in partitions(rest, grp): yield [(a,)] + m
    for b in rest:
        if grp[b] == grp[a]: continue
        for m in partitions([x for x in rest if x != b], grp): yield [(a, b)] + m
def lab(m, n):
    l = [0] * n
    for i, blk in enumerate(sorted(m)):
        for x in blk: l[x] = i
    return l
def acyclic(Z):
    par = {}
    def f(x):
        par.setdefault(x, x)
        while par[x] != x: x = par[x]
        return x
    for c in Z:
        a, b = f(('b', c[1])), f(('c', c[2]))
        if a == b: return False
        par[a] = b
    return True
def connected(Z):
    n = len(Z); comp = list(range(n))
    def f(x):
        while comp[x] != x: x = comp[x]
        return x
    for i in range(n):
        for j in range(i):
            if any(Z[i][t] == Z[j][t] for t in range(3)): comp[f(i)] = f(j)
    return len({f(i) for i in range(n)}) == 1
def induced(Z, S):
    cs = [set(c[t] for c in S) for t in range(3)]
    return all(len(cs[t]) == len(S) for t in range(3)) and sum(1 for c in Z if all(c[t] in cs[t] for t in range(3))) == len(S)
def nu_ind(Z, d):
    best = 0
    for k in range(1, d + 1):
        if any(induced(Z, S) for S in itertools.combinations(Z, k)): best = k
    return best
def tight(Z):                               # exact rational test, as in audit_r192_enum.py
    idx = {}
    for t in range(3):
        for v in sorted({c[t] for c in Z}): idx[(t, v)] = len(idx)
    n = len(idx); piv = []; red = []
    for c in Z:
        r = [Fraction(0)] * n
        for t in range(3): r[idx[(t, c[t])]] = Fraction(1)
        for p, b in zip(piv, red):
            if r[p]: r = [x - r[p] * y for x, y in zip(r, b)]
        q = next((i for i, x in enumerate(r) if x), None)
        if q is None: continue
        r = [x / r[q] for x in r]
        red = [[x - b[q] * y for x, y in zip(b, r)] for b in red]; red.append(r); piv.append(q)
    for t in range(3):
        vs = sorted({c[t] for c in Z})
        for a, b in itertools.combinations(vs, 2):
            v = [Fraction(0)] * n; v[idx[(t, a)]] = 1; v[idx[(t, b)]] = -1
            for p, bb in zip(piv, red):
                if v[p]: v = [x - v[p] * y for x, y in zip(v, bb)]
            if not any(v): return False
    return True
def slice_cover(Z):
    vals = sorted({(t, c[t]) for c in Z for t in range(3)})
    for k in range(0, len(Z) + 1):
        for S in itertools.combinations(vals, k):
            S = set(S)
            if all(any((t, c[t]) in S for t in range(3)) for c in Z): return k
def census(d):
    tot = dict(linear=0, acyclic=0, acyc_tight=0)
    exc = {}; hist = {}
    for ones in range(MINONES, d + 1):               # number of one-cell groups (profile up to order)
        sizes = [2] * (d - ones) + [1] * ones; grp = [g for g, s in enumerate(sizes) for _ in range(s)]; n = len(grp)
        P = list(partitions(list(range(n)), grp)); L = [lab(m, n) for m in P]
        pr = [frozenset(b for b in m if len(b) == 2) for m in P]
        for i in range(len(P)):
            for j in range(len(P)):
                if pr[i] & pr[j]: continue
                tot['linear'] += 1
                Z = [(grp[x], L[i][x], L[j][x]) for x in range(n)]
                if not acyclic(Z): continue
                tot['acyclic'] += 1
                if not tight(Z): continue
                tot['acyc_tight'] += 1
                nu = nu_ind(Z, d); con = connected(Z); key = (ones, con, d - nu); hist[key] = hist.get(key, 0) + 1
                if nu <= d - 2:
                    sc = slice_cover(Z)
                    cnt = {}
                    for c in Z:
                        for t in range(3): cnt[(t, c[t])] = cnt.get((t, c[t]), 0) + 1
                    priv = all(any(cnt[(t, c[t])] == 1 for t in range(3)) for c in Z)   # hypothesis of R143
                    k2 = (ones, con, nu, sc, priv); exc.setdefault(k2, [0, Z]); exc[k2][0] += 1
                    if DUMP and nu != sc and not priv:
                        DUMP.write('%d %d ' % (len(Z), nu) + ' '.join('%d %d %d' % c for c in Z) + '\n')
    print('d =', d, tot)
    print(' histogram (one-cell groups, connected, d - nu_ind) -> count:')
    for k in sorted(hist): print('  ', k, hist[k])
    print(' acyclic tight supports with nu_ind <= d - 2, by (one-cell groups, connected, nu_ind, slice cover, every cell has a private value):')
    for k in sorted(exc): print('  ', k, exc[k][0], 'e.g.', exc[k][1])
    print(' all exceptions have nu_ind = slice cover or satisfy the hypothesis of R143:', all(k[2] == k[3] or k[4] for k in exc))
def hall_mode():
    rnd = random.Random(372); tot = 0; cyc = 0
    for _ in range(4000):
        d = rnd.randint(3, 7); n = 2 * d; grp = [x // 2 for x in range(n)]
        def rp():
            while True:
                pts = list(range(n)); rnd.shuffle(pts); blocks = []
                while pts:
                    a = pts.pop()
                    if pts and rnd.random() < 0.8:
                        b = pts.pop()
                        if grp[a] == grp[b]: blocks = None; break
                        blocks.append((a, b))
                    else: blocks.append((a,))
                if blocks: return blocks
        while True:
            m1, m2 = rp(), rp()
            if not ({frozenset(b) for b in m1 if len(b) == 2} & {frozenset(b) for b in m2 if len(b) == 2}): break
        l1, l2 = lab([tuple(sorted(b)) for b in m1], n), lab([tuple(sorted(b)) for b in m2], n)
        Z = [(grp[x], l1[x], l2[x]) for x in range(n)]; cyc += not acyclic(Z)
        for k in range(d + 1):
            for S in itertools.combinations(range(d), k):
                e = [(c[1], c[2]) for c in Z if c[0] not in S]
                assert matching(e, 0) >= d - k
        tot += 1
    print('hall: nu_match(F - S) >= d - |S| for every S on', tot, 'random two-cell linear degree-two supports (', cyc, 'cyclic ), d = 3..7')
MINONES = int(sys.argv[3]) if len(sys.argv) > 3 else 0
DUMP = open(sys.argv[4], 'w') if len(sys.argv) > 4 else None   # exceptions not settled by slice cover or R143
mode = sys.argv[1]
if mode == 'forest': forest_mode()
elif mode == 'hall': hall_mode()
elif mode == 'census': census(int(sys.argv[2]))
