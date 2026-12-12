# Audit run 172: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 666 to 672 (F061, F062, C669, claw lemma certificates).
# Python 3 standard library only.  Run: python3 audits/scripts/audit_slice_strength_fq_r666_672.py
import itertools, random, sys, os, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_slice_strength_fq_r645_655 import Qge, unit, add, rank1
from audit_slice_strength_fq_r656_665 import graph, value_degree, centres, alpha, nu_ind, compress
T0 = time.time()
def stamp(s): print('  [%.0fs] %s' % (time.time() - T0, s)); sys.stdout.flush()

W8 = [(3,1,3), (0,0,0), (1,3,1), (0,2,3), (1,2,2), (2,1,2), (3,0,1), (2,3,0)]
MERGED = [(0,0,0),(0,0,3),(1,0,2),(1,3,1),(2,0,1),(2,1,2),(2,1,3),(2,3,0)]

def is_linear(cells):
    return all(sum(x[f] == y[f] for f in range(3)) <= 1 for x, y in itertools.combinations(cells, 2))

def tight(cells):
    """injective u_f : values -> Q with u_1 + u_2 + u_3 = 0 on the support?  (rational nullspace test)"""
    cells, dims = compress(cells)
    off = [0, dims[0], dims[0] + dims[1]]; n = sum(dims)
    rows = []
    for x in cells:
        r = [Fraction(0)] * n
        for f in range(3): r[off[f] + x[f]] = Fraction(1)
        rows.append(r)
    # rref
    piv = []; rk = 0
    for c in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        rows[rk] = [v / rows[rk][c] for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                fct = rows[i][c]; rows[i] = [a - fct * b for a, b in zip(rows[i], rows[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [Fraction(0)] * n; v[fc] = Fraction(1)
        for i, pc in enumerate(piv): v[pc] = -rows[i][fc]
        basis.append(v)
    forced = []
    for f in range(3):
        for s, t in itertools.combinations(range(dims[f]), 2):
            if all(v[off[f] + s] == v[off[f] + t] for v in basis): forced.append((f, s, t))
    return (not forced), forced

def is_wagner(cells):
    adj = graph(cells); n = len(cells)
    if n != 8 or any(bin(a).count('1') != 3 for a in adj): return False
    E = set((i, j) for i in range(8) for j in range(8) if adj[i] >> j & 1)
    M = set()
    for i in range(8):
        for j in ((i + 1) % 8, (i + 4) % 8): M.add((i, j)); M.add((j, i))
    for perm in itertools.permutations(range(8)):
        if perm[0] != 0: continue
        if all((perm[i], perm[j]) in M for (i, j) in E): return True
    return False

def t1():
    print('T1 round 666 (F061): the support W8')
    print('  linear', is_linear(W8), ' value degrees', sorted(set(sum(1 for y in W8 if y[f] == x[f]) for x in W8 for f in range(3))),
          ' centres', len(centres(W8)), ' Wagner graph', is_wagner(W8), ' alpha', alpha(W8), ' nu_ind', nu_ind(W8))
    print('  tight:', tight(W8))
    T = {x: 1 for x in W8}
    for p in (2, 3):
        w3 = Qge(T, (4, 4, 4), 3, p); w4 = Qge(T, (4, 4, 4), 4, p)
        print('  F%d: Q >= 3 %s, Q >= 4 %s' % (p, w3 is not None, w4 is not None))
    # sign patterns over F3: is Q >= 3 for all nonzero coefficients?
    bad = 0
    rng = random.Random(3); pats = [tuple(rng.choice((1, 2)) for _ in range(8)) for _ in range(10)]
    res = {}
    for co in pats:
        par = co.count(2) % 2; ok = Qge({x: c for x, c in zip(W8, co)}, (4, 4, 4), 3, 3) is not None
        res[(par, ok)] = res.get((par, ok), 0) + 1
    print('  F3, 10 random coefficient patterns, (number of coefficients -1 mod 2, Q >= 3): count =', res)
    one = (2, 1, 1, 1, 1, 1, 1, 1)
    print('  F3, one coefficient -1: Q >= 3', Qge({x: c for x, c in zip(W8, one)}, (4, 4, 4), 3, 3) is not None, ' Q >= 2', Qge({x: c for x, c in zip(W8, one)}, (4, 4, 4), 2, 3) is not None)
    stamp('T1 done')

def t2():
    print('T2 round 668: merged support')
    m = sorted(set((min(a, 2), 0 if b == 2 else b, c) for a, b, c in W8))
    print('  merging a: 3 -> 2, b: 2 -> 0 gives the listed support:', m == sorted(MERGED))
    dbl = [(x, y) for x, y in itertools.combinations(MERGED, 2) if sum(x[f] == y[f] for f in range(3)) == 2]
    print('  doubled pairs', dbl, ' nu_ind', nu_ind(MERGED))
    cm, dm = compress(MERGED)
    for p in (2, 3):
        print('  F%d: Q(merged) >= 3 %s' % (p, Qge({x: 1 for x in cm}, dm, 3, p) is not None), ' dims', dm)
    # author's witness for W8
    A = [[1,1,1,1],[1,1,0,0],[1,0,0,0]]; B = [[0,1,0,0],[0,1,0,1],[1,1,1,1]]; C = [[1,0,0,1],[1,1,1,1],[0,0,1,1]]
    R = {}
    for (a, b, c) in W8:
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    if A[i][a] * B[j][b] * C[k][c]: R[(i, j, k)] = R.get((i, j, k), 0) ^ 1
    R = {k: 1 for k, v in R.items() if v}
    print('  author witness of r668_wagner.txt maps W8 to', sorted(R), '(a permuted unit tensor: %s)' %
          (len(R) == 3 and all(len(set(x[f] for x in R)) == 3 for f in range(3))))
    print('  columns of A for a = 2, 3 equal:', [r[2] for r in A] == [r[3] for r in A], '; columns of B for b = 0, 2 equal:', [r[0] for r in B] == [r[2] for r in B])
    stamp('T2 done')

# ---------- T3: substitution invariant mu (independent implementation on cell lists) ----------
def mu_solver(cells):
    n = len(cells)
    from functools import lru_cache
    def cells_with(mask, f, v): 
        m = 0
        for i in range(n):
            if mask >> i & 1 and cells[i][f] == v: m |= 1 << i
        return m
    @lru_cache(None)
    def nui(mask): return nu_ind([cells[i] for i in range(n) if mask >> i & 1])
    @lru_cache(None)
    def mu(mask):
        if not mask: return 0
        worst = 0
        for x in range(n):
            if not mask >> x & 1: continue
            best = min(muhat(mask & ~cells_with(mask, f, cells[x][f]) & ~cells_with(mask, g, cells[x][g]))
                       for f, g in ((0, 1), (0, 2), (1, 2)))
            worst = max(worst, best)
        return 1 + worst
    @lru_cache(None)
    def muhat(mask):
        if not mask: return 0
        best = mu(mask)
        for x in range(n):
            if mask >> x & 1:
                for f in range(3):
                    best = max(best, muhat(mask & ~cells_with(mask, f, cells[x][f])))
        return best
    return mu, muhat, nui

CLAW = [(0,0,0), (1,1,1), (2,2,2), (1,0,2)]            # centre (1,0,2): e000 + e111 + e222 + e102 (F052)
WT = [(0,0,1), (0,1,0), (1,0,0)]
C5 = [(0,0,0), (0,1,1), (1,1,2), (1,2,3), (2,2,0)]      # replaced below by a proper 5-cycle
def cycle5():
    # cells i = 0..4, consecutive cells share a value, colours a,b,c,a,b around the cycle (proper edge colouring)
    cols = [0, 1, 2, 0, 1]; cells = [[None] * 3 for _ in range(5)]; cnt = [0, 0, 0]
    for i in range(5):
        f = cols[i]; j = (i + 1) % 5
        cells[i][f] = cells[j][f] = cnt[f]; cnt[f] += 1
    for i in range(5):
        for f in range(3):
            if cells[i][f] is None: cells[i][f] = cnt[f]; cnt[f] += 1
    return [tuple(c) for c in cells]

def t3():
    print('T3 round 668: mu and nu_ind (independent recursion on cell lists)')
    for name, Z in (('W', WT), ('C5', cycle5()), ('claw', CLAW), ('W8', W8)):
        mu, muhat, nui = mu_solver(Z); full = (1 << len(Z)) - 1
        print('  %-5s cells %d  max degree %d  nu_ind %d  mu %d  muhat %d' % (name, len(Z), max(bin(a).count('1') for a in graph(Z)), nu_ind(Z), mu(full), muhat(full)))
    # value deletions never increase nu_ind (any support)
    rng = random.Random(5); bad = 0; n = 0
    for _ in range(3000):
        k = rng.randint(2, 8)
        Z = sorted(set((rng.randrange(4), rng.randrange(4), rng.randrange(4)) for _ in range(k)))
        f = rng.randrange(3); v = rng.choice(Z)[f]
        Zp = [x for x in Z if x[f] != v]; n += 1
        if nu_ind(Zp) > nu_ind(Z): bad += 1
    print('  value deletion increases nu_ind: %d of %d random supports (arbitrary value degree)' % (bad, n))
    stamp('T3 done')

# ---------- T4: tau = |Z| - maximum matching on value degree <= 2; hybrid numbers by hand rules ----------
def tau(cells):
    vals = sorted(set((f, x[f]) for x in cells for f in range(3)))
    for k in range(0, len(cells) + 1):
        for S in itertools.combinations(vals, k):
            if all(any((f, x[f]) in S for f in range(3)) for x in cells): return k
def max_matching(cells):
    adj = graph(cells); n = len(cells)
    from functools import lru_cache
    @lru_cache(None)
    def mm(mask):
        if not mask: return 0
        i = (mask & -mask).bit_length() - 1; rest = mask & ~(1 << i)
        best = mm(rest)
        for j in range(n):
            if rest >> j & 1 and adj[i] >> j & 1: best = max(best, 1 + mm(rest & ~(1 << j)))
        return best
    return mm((1 << n) - 1)
def t4():
    print('T4 round 669: tau and matchings')
    rng = random.Random(7); n = 0; bad = 0; badnl = 0; nnl = 0
    while n < 400:
        k = rng.randint(2, 7)
        Z = sorted(set((rng.randrange(5), rng.randrange(5), rng.randrange(5)) for _ in range(k)))
        if value_degree(Z) > 2: continue
        t = tau(Z); m = len(Z) - max_matching(Z)
        if is_linear(Z):
            n += 1; bad += (t != m)
        else:
            nnl += 1; badnl += (t != m)
    print('  value degree <= 2, linear: tau != |Z| - matching in %d of %d;  non-linear: %d of %d' % (bad, n, badnl, nnl))
    print('  claw: tau', tau(CLAW), ' Q >= 3 over F2:', Qge({x: 1 for x in CLAW}, (3, 3, 3), 3, 2) is not None,
          ' over F3 (all signs):', any(Qge({x: c for x, c in zip(CLAW, co)}, (3, 3, 3), 3, 3) is not None for co in itertools.product((1, 2), repeat=4)))
    stamp('T4 done')

# ---------- T5: kill certificates, literally as in rounds 669 / 670 ----------
def apply(M, T, p):
    """M = three matrices (lists of rows); tensor dict"""
    out = {}
    for (a, b, c), v in T.items():
        ca = [(i, M[0][i][a]) for i in range(len(M[0])) if M[0][i][a] % p]
        cb = [(j, M[1][j][b]) for j in range(len(M[1])) if M[1][j][b] % p]
        cc = [(k, M[2][k][c]) for k in range(len(M[2])) if M[2][k][c] % p]
        for i, x in ca:
            for j, y in cb:
                for k, z in cc:
                    out[(i, j, k)] = (out.get((i, j, k), 0) + v * x * y * z) % p
    return {k: v for k, v in out.items() if v}
def ident(r): return [[int(i == j) for j in range(r)] for i in range(r)]
def proj_along(u, i, r, p):
    """x -> x - (x_i / u_i) u  (kills u, fixes e_l for l != i, output coordinate i is 0)"""
    inv = pow(u[i], p - 2, p)
    return [[(int(l == m) - (u[l] * inv if m == i else 0)) % p for m in range(r)] for l in range(r)]
def drop(M, D, r): return [[0] * r if l in D else M[l] for l in range(r)]
def claw_image(vec, p):
    a, b, g, b2, g2, d, e, z, h = vec
    C = {}
    for t in (rank1(a, b, g), rank1(a, b2, g2), rank1(d, b, e), rank1(z, h, g)):
        C = {k: v % p for k, v in add(C, t).items() if v % p}
    return C
def supp(v): return set(i for i, x in enumerate(v) if x)
def certificate(vec, r, p):
    """returns three matrices mapping <r> - C to the unit tensor on r - 2 (or more) coordinates, or None"""
    a, b, g, b2, g2, d, e, z, h = vec
    for tr in ((a, b, g), (a, h, e), (d, b2, g), (z, b, g2)):
        zero = [f for f in range(3) if not supp(tr[f])]
        M = [ident(r), ident(r), ident(r)]; D = set()
        if len(zero) >= 2:
            f = next((f for f in range(3) if f not in zero), None)
            if f is not None:
                i = min(supp(tr[f])); M[f] = proj_along(tr[f], i, r, p); D = {i}
            return [drop(M[f], D if not (len(D) == 1 and M[f] != ident(r)) else set(), r) if False else M[f] for f in range(3)], D, tr
        pair = None
        nz = [f for f in range(3) if f not in zero]
        for f1, f2 in itertools.combinations(nz, 2):
            if supp(tr[f1]) & supp(tr[f2]): pair = (f1, f2); break
        if len(nz) == 2 and pair is None:
            pair = None
            i = min(supp(tr[nz[0]])); k = min(supp(tr[nz[1]]))
            M[nz[0]] = proj_along(tr[nz[0]], i, r, p); M[nz[1]] = proj_along(tr[nz[1]], k, r, p)
            return M, {i, k}, tr
        if pair is None: continue
        f1, f2 = pair; i = min(supp(tr[f1]) & supp(tr[f2]))
        M[f1] = proj_along(tr[f1], i, r, p); M[f2] = proj_along(tr[f2], i, r, p)
        f3 = 3 - f1 - f2
        if f3 in zero: return M, {i}, tr
        S3 = supp(tr[f3]); k = min(S3 - {i}) if S3 - {i} else i
        M[f3] = proj_along(tr[f3], k, r, p)
        return M, {i, k}, tr
    return None
def finish(M, D, T, r, p):
    """after the projections: drop the pivot coordinates everywhere; if all pivots coincide, remove the rank-one pivot term as in round 669"""
    R = apply(M, T, p)
    if len(D) == 2 or all(M[f] == ident(r) for f in range(3)) or sum(M[f] != ident(r) for f in range(3)) <= 2 and len(D) == 1 and False:
        Dr = [drop(ident(r), D, r)] * 3
        return apply(Dr, R, p), D
    return R, D
def t5():
    print('T5 rounds 669 / 670: kill certificates applied literally (random claw images, F2 and F3)')
    rng = random.Random(11)
    for p, r, N in ((2, 4, 4000), (2, 5, 4000), (2, 6, 2000), (3, 4, 2000), (3, 5, 2000)):
        ncert = 0; ok = 0; nocert = 0; kinds = {}
        for _ in range(N):
            dens = rng.choice((0.2, 0.35, 0.5))
            vec = [[rng.randrange(1, p) if rng.random() < dens else 0 for _ in range(r)] for _ in range(9)]
            C = claw_image(vec, p)
            T = {k: v % p for k, v in add(unit(r), C, -1).items() if v % p}
            cert = certificate(vec, r, p)
            if cert is None: nocert += 1; continue
            M, D, tr = cert; ncert += 1
            assert not apply(M, C, p), 'claw image not killed'
            R = apply(M, T, p)                       # image of <r> - C = image of <r>
            if len(D) == 2 or (len(D) == 1 and sum(M[f] != ident(r) for f in range(3)) == 1) or len(D) == 0:
                # two distinct pivots (or one single projection): drop D in all factors
                R2 = apply([drop(ident(r), D, r)] * 3, R, p); keep = [l for l in range(r) if l not in D]
                kinds['drop'] = kinds.get('drop', 0) + 1
            else:
                # all pivots at i: <r-1> + rank one D0 = P1 e_i (x) P2 e_i (x) P3 e_i; second projection as in round 669
                i = next(iter(D))
                u = [M[0][l][i] for l in range(r)]
                if not supp(u) or not supp([M[1][l][i] for l in range(r)]) or not supp([M[2][l][i] for l in range(r)]):
                    R2 = R; keep = [l for l in range(r) if l != i]
                else:
                    m = min(supp(u))
                    N1 = [proj_along(u, m, r, p), drop(ident(r), {m}, r), drop(ident(r), {m}, r)]
                    R2 = apply(N1, R, p); keep = [l for l in range(r) if l not in (i, m)]
                kinds['pivot'] = kinds.get('pivot', 0) + 1
            if R2 == {(l, l, l): 1 for l in keep} and len(keep) >= r - 2: ok += 1
        print('  F%d r = %d: %d images, certificate found %d, image equals the unit tensor on >= r - 2 coordinates in %d, no certificate %d  %s' % (p, r, N, ncert, ok, nocert, kinds))
    stamp('T5 done')

# ---------- T6: claw lemma, r = 4, F2 and F3, exact Q >= 2 ----------
def t6(N2=250, N3=25):
    print('T6 round 670: claw lemma Q(<4> - C) >= 2, exact search')
    rng = random.Random(13)
    for p, N in ((2, N2), (3, N3)):
        fails = 0; nodiag = 0; nocert = 0
        for _ in range(N):
            dens = rng.choice((0.25, 0.4, 0.5))
            vec = [[rng.randrange(1, p) if rng.random() < dens else 0 for _ in range(4)] for _ in range(9)]
            a, b, g = vec[0], vec[1], vec[2]
            if not any(a[i] * b[i] * g[i] for i in range(4)): nodiag += 1
            if certificate(vec, 4, p) is None: nocert += 1
            T = {k: v % p for k, v in add(unit(4), claw_image(vec, p), -1).items() if v % p}
            if Qge(T, (4, 4, 4), 2, p) is None: fails += 1; print('   FAILURE', vec)
        print('  F%d: %d random claw images (%d with the centre off the diagonal, %d without a kill-triple certificate): failures %d' % (p, N, nodiag, nocert, fails))
        stamp('T6 F%d done' % p)

# ---------- T7: round 671 example ----------
def t7():
    print('T7 round 671: explicit example, r = 5')
    r = 5; E = ident(5)
    a = b2 = g2 = E[2]; b = d = e = E[4]; g = E[3]; z = E[1]; h = E[0]
    vec = [a, b, g, b2, g2, d, e, z, h]
    C = claw_image(vec, 2); T = {k: v % 2 for k, v in add(unit(5), C).items() if v % 2}
    print('  C =', sorted(C), ' <5> - C =', sorted(T))
    print('  kill-triple certificate:', certificate(vec, 5, 2), ' drop2:', [D for D in itertools.combinations(range(5), 2) if all(any(x[f] in D for f in range(3)) for x in C)])
    # merge: factor 1 values 1, 2 -> 1 ; factor 2 values 0, 4 -> 0 ; then keep coordinates
    M1 = [[0]*5 for _ in range(5)]; M2 = [[0]*5 for _ in range(5)]
    for v, w in ((0, 0), (1, 1), (2, 1), (3, 3)): M1[w][v] = 1
    for v, w in ((0, 0), (1, 1), (3, 3), (4, 0)): M2[w][v] = 1
    print('  F2 merge image:', sorted(apply([M1, M2, ident(5)], T, 2)))
    T3 = {k: v % 3 for k, v in add(unit(5), C, -1).items() if v % 3}
    M1s = [row[:] for row in M1]; M1s[1][2] = 2
    print('  F3 merge image with sign:', sorted(apply([M1s, M2, ident(5)], T3, 3).items()))
    # general projection certificates of round 671
    cellvec = [(a, b, g), (a, b2, g2), (d, b, e), (z, h, g)]
    def bits(v): return sum(x << i for i, x in enumerate(v))
    found = 0
    for U in itertools.combinations(range(5), 2):
        others = [l for l in range(5) if l not in U]
        spaces = []
        for xs in itertools.product(range(2), repeat=6):
            v1 = (1 << U[0]) | sum(xs[t] << others[t] for t in range(3))
            v2 = (1 << U[1]) | sum(xs[3 + t] << others[t] for t in range(3))
            spaces.append({0, v1, v2, v1 ^ v2})
        good = []
        for f in range(3):
            good.append([(W, frozenset(c for c in range(4) if bits(cellvec[c][f]) in W), frozenset(l for l in U if (1 << l) in W)) for W in spaces])
        # reduce to distinct (cells covered, e_l covered) signatures
        sig = [set((s[1], s[2]) for s in good[f]) for f in range(3)]
        for s1 in sig[0]:
            for s2 in sig[1]:
                for s3 in sig[2]:
                    if len(s1[0] | s2[0] | s3[0]) == 4 and len(s1[1] | s2[1] | s3[1]) == 2: found += 1
    print('  general projection certificates (U, W_1, W_2, W_3) covering the example: %d signature triples' % found)
    stamp('T7 done')

def t8(N=300):
    print('T8 round 670: claw lemma at r = 4 on sparse images without a kill-triple or drop2 certificate (F2, exact Q >= 2)')
    rng = random.Random(17); n = 0; fails = 0; tried = 0
    while n < N and tried < 400000:
        tried += 1
        vec = [[0] * 4 for _ in range(9)]
        for v in vec:
            for i in rng.sample(range(4), rng.choice((1, 1, 1, 2))): v[i] = 1
        if certificate(vec, 4, 2) is not None: continue
        C = claw_image(vec, 2)
        a, b, g, b2, g2, d, e, z, h = vec
        cellvecs = [(a, b, g), (a, b2, g2), (d, b, e), (z, h, g)]
        if any(all(any(supp(cv[f]) <= set(D) for f in range(3)) for cv in cellvecs) for D in itertools.combinations(range(4), 2)): continue
        n += 1
        T = {k: v % 2 for k, v in add(unit(4), C).items() if v % 2}
        if Qge(T, (4, 4, 4), 2, 2) is None: fails += 1; print('   FAILURE', vec)
    print('  %d certificate-free sparse images (from %d draws): failures %d' % (n, tried, fails))
    stamp('T8 done')

if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3', '4', '5', '6', '7']
    for w in which: globals()['t' + w]()
