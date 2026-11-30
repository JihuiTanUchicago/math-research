"""Auditor checks for proofs/DIRECT_SUM_2C5.md, sections 4 to 8 (cheap parts).
Usage: python3 audit_2c5_sec4_9.py <file written by audit_2c5_data>
 1. dihedral orbit counts of the killers of C5 (5 / 829 / 39,827), the cover orbit,
    the five 2-dim L with ess 3, orbits of the 3-dim L with ess 3;
 2. Lemma 5.2 exhaustively for m + d <= 6 (all alternating B', all borders);
 3. arithmetic of the table of section 6;
 4. section 7: B = (Gram matrix of the h_j)^(-1) and a B a^T = J for the coordinate
    matrix a of (l_i, m_i) in the basis f, on random data;
 5. Lemma 5.1 on random gluings of two cover killers.
Variables: bits 0..4 = x_e (e = (i, i+1)), bits 5..9 = u_i (as in audit_2c5_data.c)."""
import sys, itertools, random
random.seed(1)
N = 10
def rref(vs):
    piv = {}
    for v in vs:
        for p, b in piv.items():
            if v >> p & 1: v ^= b
        if v:
            p = v & -v; p = p.bit_length() - 1
            for q in list(piv):
                if piv[q] >> p & 1: piv[q] ^= v
            piv[p] = v
    return tuple(sorted(piv.values()))
def perm_table(perm):
    t = []
    for v in range(1 << N):
        w = 0
        for i in range(N):
            if v >> i & 1: w |= 1 << perm[i]
        t.append(w)
    return t
group = []
for refl in (0, 1):
    for s in range(5):
        if not refl: perm = [(e + s) % 5 for e in range(5)] + [5 + (i + s) % 5 for i in range(5)]
        else: perm = [(-e - 1 + s) % 5 for e in range(5)] + [5 + (-i + s) % 5 for i in range(5)]
        group.append(perm_table(perm))
# sanity: every group element preserves T (as a set of monomials)
T = {frozenset((e, 5 + e, 5 + (e + 1) % 5)) for e in range(5)}
for g in group:
    assert {frozenset((g[1 << i].bit_length() - 1) for i in m) for m in T} == T
def annih(basis):
    # annihilator of span(basis) in the dual F2^10
    R = rref(basis); res = []
    pivs = [(b & -b).bit_length() - 1 for b in R]
    for f in range(N):
        if f in pivs: continue
        v = 1 << f
        for p, b in zip(pivs, R):
            if b >> f & 1: v |= 1 << p
        res.append(v)
    return rref(res)
objs = {}
for line in open(sys.argv[1]):
    a = list(map(int, line.split()))
    objs.setdefault((a[0], a[1]), []).append(rref(a[2:]))
def orbits(lst):
    seen = set(); reps = []; sizes = {}
    for W in lst:
        if W in seen: continue
        orb = {rref([g[v] for v in W]) for g in group}
        seen |= orb; reps.append(W); sizes[len(orb)] = sizes.get(len(orb), 0) + 1
    return reps, sizes
print("1. dihedral orbits")
for key, name in (((3, 0), "killers dim 3"), ((4, 0), "killers dim 4"), ((5, 0), "killers dim 5"), ((3, 3), "3-dim L with ess 3"), ((2, 3), "2-dim L with ess 3")):
    reps, sizes = orbits(objs[key])
    print("  %s: %d objects, %d orbits, orbit sizes %s" % (name, len(objs[key]), len(reps), sorted(sizes.items())))
u = lambda i: 1 << (5 + i % 5); x = lambda e: 1 << (e % 5)
covers = {annih([u(i), u(i + 1), u(i + 3)]) for i in range(5)}
assert covers <= set(objs[(3, 0)]) and len(covers) == 5
print("  the 5 covers <u_i,u_i+1,u_i+3> are killers and form one orbit:", len(orbits(list(covers))[0]) == 1)
assert {annih([u(i), u(i + 2)]) for i in range(5)} == set(objs[(2, 3)])
print("  the five 2-dim L with ess 3 are exactly <u_i, u_i+2>: True")
# T mod <u_0,u_2> = x_3 u_3 u_4 (opposite edge): the only monomials without u_0, u_2
assert [m for m in T if 5 not in m and 7 not in m] == [frozenset((3, 8, 9))]
print("  T mod <u_0,u_2> is the monomial x_3 u_3 u_4 of the opposite edge: True")
fourv = {annih([u(i) for i in range(5) if i != j]) for j in range(5)}
print("  four-vertex subspaces <u_i,u_j,u_k,u_l> are killers:", fourv <= set(objs[(4, 0)]))

print("2. Lemma 5.2, exhaustive")
def alt_matrices(m):
    pairs = list(itertools.combinations(range(m), 2))
    for bits in range(1 << len(pairs)):
        M = [[0] * m for _ in range(m)]
        for t, (i, j) in enumerate(pairs):
            if bits >> t & 1: M[i][j] = M[j][i] = 1
        yield M
def rank(M):
    rows = [sum(v << j for j, v in enumerate(r)) for r in M]; rk = 0
    for i in range(len(rows)):
        if not rows[i]: continue
        low = rows[i] & -rows[i]; rk += 1
        for j in range(i + 1, len(rows)):
            if rows[j] & low: rows[j] ^= rows[i]
    return rk
cases = 0
for m in range(1, 6):
    for d in range(1, 7 - m):
        if m == 5 and d > 1: continue
        Bs = list(alt_matrices(m)); As = list(alt_matrices(d))
        for Bp in (Bs if m < 5 else random.sample(Bs, 60)):
            c = m - rank(Bp); found = False
            for A in As:
                for bb in range(1 << (d * m)):
                    beta = [[bb >> (i * m + j) & 1 for j in range(m)] for i in range(d)]
                    M = [A[i] + beta[i] for i in range(d)] + [[beta[i][j] for i in range(d)] + Bp[j] for j in range(m)]
                    if rank(M) == m + d: found = True; break
                if found: break
            assert found == (c <= d and (d - c) % 2 == 0), (m, d, Bp)
            cases += 1
print("  bordering criterion (c <= d, d - c even) confirmed for %d matrices B' (m <= 5, m + d <= 6)" % cases)

print("3. arithmetic of section 6")
def gbin(n, k):
    a = b = 1
    for i in range(k): a *= (1 << (n - i)) - 1; b *= (1 << (i + 1)) - 1
    return a // b
nd6 = sum(1 for M in alt_matrices(6) if rank(M) == 6)
checks = [("nondegenerate alternating 6x6", nd6, 13888), ("2-dim subspaces of F2^6", gbin(6, 2), 651),
  ("(3,3,0) pairs", 30 * 30, 900), ("unordered rep pairs 3+3", 5 * 6 // 2, 15), ("(3,4,0)", 5 * 7291, 36455),
  ("(3,3,1)", 15 * 127 * 127, 241935), ("(2,2,3) before symmetry", 25 * 168, 4200),
  ("(4,4,0) unordered rep pairs", 829 * 830 // 2, 344035), ("(3,5,0)", 5 * 39827, 199135),
  ("(3,4,1) = 5 * 829 * 127 * 63", 5 * 829 * 127 * 63, 33164145),
  ("(2,2,4) per pair = 31 * 31 * 168 * 8", 31 * 31 * 168 * 8, 1291584),
  ("(3,3,2) = 15 * 2667 * 2667 * 6 ?", 15 * gbin(7, 2) ** 2 * 6, 105773220),
  ("(3,3,2) = 15 * 2667 * 2644 ?", 15 * 2667 * 2644, 105773220),
  ("(2,3,3) = 168 * 478 ?", 168 * 478, 80304),
  ("6.2 sum", 86016 + 178400 + 2388, 266804), ("6.1 rad 0", 15 * 13888, 208320), ("shear group", 10 * 2 ** 10, 10240)]
for name, got, want in checks: print("  %-40s %12d  %s" % (name, got, "ok" if got == want else "DIFFERS from %d" % want))

print("4. section 7: Darboux convention")
def matmul(A, B): return [[sum(A[i][k] & B[k][j] for k in range(len(B))) & 1 for j in range(len(B[0]))] for i in range(len(A))]
def inv(M):
    n = len(M); A = [M[i][:] + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c]); A[c], A[p] = A[p], A[c]
        for i in range(n):
            if i != c and A[i][c]: A[i] = [a ^ b for a, b in zip(A[i], A[c])]
    return [r[n:] for r in A]
J = [[int(i ^ 1 == j) for j in range(8)] for i in range(8)]  # basis order e_1, e'_1, e_2, e'_2, ...
ok = 0
while ok < 200:
    a = [[random.randint(0, 1) for _ in range(8)] for _ in range(8)]  # row 2i: l_i, row 2i+1: m_i, in the basis f
    if rank(a) < 8: continue
    # h_j = column j of a (coordinates in e_1, e'_1, ...); Gram G_jk = b(h_j, h_k) = (a^T J a)_jk
    aT = [list(r) for r in zip(*a)]
    G = matmul(matmul(aT, J), a); B = inv(G)
    assert matmul(matmul(a, B), aT) == J
    ok += 1
print("  B = G^-1 and a B a^T = J (l_i, m_i is a Darboux basis of B read as a form on K): %d random cases ok" % ok)

print("5. Lemma 5.1 on random gluings (monomial sets, 20 variables)")
# copy 1: variables 0..9, copy 2: variables 10..19. K_1 = <u_0,u_1,u_3>, K_2 = same in copy 2.
def mul(P, Q):
    R = set()
    for m1 in P:
        for m2 in Q:
            if m1 & m2: continue
            R ^= {m1 | m2}
    return R
def subst(P, sub, nv):
    R = set()
    for m in P:
        term = {0}
        for i in range(nv):
            if m >> i & 1: term = mul(term, sub[i])
        R ^= term
    return R
T1 = {1 << e | 1 << (5 + e) | 1 << (5 + (e + 1) % 5) for e in range(5)}
T2 = {m << 10 for m in T1}
Kvars1 = [5, 6, 8]; free1 = [0, 1, 2, 3, 4, 7, 9]
for trial in range(40):
    e = random.choice((1, 2))
    # random independent forms x_i in the free variables of copy 1 and y_i of copy 2; new coordinates:
    # invertible maps M1 on the 7 free variables of copy 1 and M2 of copy 2; glued g_i = x_i + y_i
    def rand_inv(n):
        while True:
            M = [[random.randint(0, 1) for _ in range(n)] for _ in range(n)]
            if rank(M) == n: return M
    # old variable = sum of new variables (substitution matrices S1, S2, invertible); new variables of copy 2
    # with index i < e are then replaced by w_i + g_i where w_i = new variable i of copy 1, g_i = fresh K-variable
    S1, S2 = rand_inv(7), rand_inv(7)
    sub = [None] * 20
    for kv in Kvars1: sub[kv] = {1 << kv}; sub[kv + 10] = {1 << (kv + 10)}
    newvar2 = lambda j: ({1 << free1[j], 1 << (20 + j)} if j < e else {1 << (free1[j] + 10)})  # y_j = w_j + g_j
    for a_, old in enumerate(free1):
        sub[old] = {1 << free1[j] for j in range(7) if S1[a_][j]}
        s = set()
        for j in range(7):
            if S2[a_][j]: s ^= newvar2(j)
        sub[old + 10] = s
    Tn = subst(T1 | T2, sub, 20)
    Kmask = sum(1 << v for v in Kvars1) | sum(1 << (v + 10) for v in Kvars1) | (3 << 20)
    assert all(m & Kmask for m in Tn)                      # K is a killer
    deg1 = [m for m in Tn if bin(m & Kmask).count("1") == 1]
    assert not any(m >> 20 for m in deg1)                    # forced quadric of each g_i is 0
    # forced quadrics of K_2: those of T2 on K_2 with y_j renamed to w_j (j < e)
    ren = [None] * 20
    for kv in Kvars1: ren[kv + 10] = {1 << (kv + 10)}
    for a_, old in enumerate(free1):
        s = set()
        for j in range(7):
            if S2[a_][j]: s ^= {1 << free1[j]} if j < e else {1 << (free1[j] + 10)}
        ren[old + 10] = s
    T2r = subst(T2, [ren[i] if ren[i] else {1 << i} for i in range(20)], 20)
    assert {m for m in deg1 if m >> 10 & 0x3ff & 0b0101100000} == {m for m in T2r if bin(m & Kmask).count("1") == 1}
print("  40 random gluings (e = 1, 2) of two cover killers: g_i has zero forced quadric, K_2 quadrics as stated: ok")
