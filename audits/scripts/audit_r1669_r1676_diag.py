"""Audit run 139 (2026-12-09): R710 to R717 (diagonal lemma C1496, normal form, rank dominance), F2 unless said.
Independent of experiments/s41/r1669..r1676.  Standard library only.  Usage: python3 audit_r1669_r1676_diag.py [d4file]
d4file = output of 'audit_diag 4 0' (lines 'MAX code'), for part B at d = 4.
Parts: A example of R711 (ii); B maximizers = GL orbit of x o z (d = 3 always, d = 4 with d4file);
C reduction of R710 (ii) carried out explicitly on random symmetric maps; D affine lemma R710 (iii), exhaustive small;
E Fourier form R710 (i); F t = 1 lemma R717 (ii) with the vectors v_x; G F3 example of R715; H entropy value R712 (iv)
and one-flip drops R714 at d = 3; I Abel summation R716 (i)."""
import itertools, random, sys
from fractions import Fraction
random.seed(139)

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r
def par(x): return bin(x).count('1') & 1
def pairs(d): return [(i, j) for i in range(d) for j in range(i + 1, d)]

def mats_from_code(code, d):
    """symmetric matrices S_k (list of row masks) of the normal form with alternating parts given by code"""
    P = pairs(d); S = []
    for k in range(d):
        rows = [0] * d; rows[k] |= 1 << k
        for p, (i, j) in enumerate(P):
            if code >> (k * len(P) + p) & 1: rows[i] |= 1 << j; rows[j] |= 1 << i
        S.append(rows)
    return S
def code_from_mats(S, d):
    P = pairs(d); c = 0
    for k in range(d):
        for p, (i, j) in enumerate(P):
            if S[k][i] >> j & 1: c |= 1 << (k * len(P) + p)
    return c
def bil(rows, x, z):   # x^T S z
    v = 0
    for i in range(len(rows)):
        if x >> i & 1: v ^= par(rows[i] & z)
    return v
def Zsize(S, n):
    return sum(1 for x in range(1 << n) for z in range(1 << n) if all(bil(r, x, z) == 0 for r in S))
def Mx(S, x, d):       # rows of M_x: row k = S_k x
    out = []
    for k in range(d):
        v = 0
        for i in range(d):
            if x >> i & 1: v ^= S[k][i]
        out.append(v)
    return out

# ---------- A
d = 3; P = pairs(3); E = {(0, 1): 0, (0, 2): 1, (1, 2): 2}
code = 0
for k, es in enumerate([[(0, 1), (0, 2)], [(0, 2)], [(0, 2), (1, 2)]]):
    for e in es: code |= 1 << (k * 3 + E[e])
print('A: R711 (ii) example |Z| =', Zsize(mats_from_code(code, 3), 3), '(27 expected)')

# ---------- B
def gl(d):
    out = []
    for rows in itertools.product(range(1, 1 << d), repeat=d):
        if rank(rows) == d: out.append(rows)
    return out
def inverse(M, d):
    aug = [M[i] | (1 << (d + i)) for i in range(d)]
    for c in range(d):
        p = next(i for i in range(c, d) if aug[i] >> c & 1)
        aug[c], aug[p] = aug[p], aug[c]
        for i in range(d):
            if i != c and aug[i] >> c & 1: aug[i] ^= aug[c]
    return [a >> d for a in aug]
def orbit_diag(d):
    codes = set()
    for M in gl(d):
        Mi = inverse(M, d)
        # B'_k(x,z) = sum_l Minv[k][l] (m_l . x)(m_l . z): matrix sum_l Minv[k][l] m_l m_l^T
        S = []
        for k in range(d):
            rows = [0] * d
            for l in range(d):
                if Mi[k] >> l & 1:
                    for i in range(d):
                        if M[l] >> i & 1: rows[i] ^= M[l]
            S.append(rows)
        assert all((S[k][i] >> i & 1) == (i == k) for k in range(d) for i in range(d))   # D = id preserved
        codes.add(code_from_mats(S, d))
    return codes
o3 = orbit_diag(3)
mx3 = {c for c in range(512) if Zsize(mats_from_code(c, 3), 3) == 27}
print('B: d = 3 orbit size', len(o3), 'maximizers', len(mx3), 'equal', o3 == mx3)
if len(sys.argv) > 1:
    mx4 = {int(l.split()[1]) for l in open(sys.argv[1]) if l.startswith('MAX')}
    o4 = orbit_diag(4)
    print('B: d = 4 orbit size', len(o4), 'maximizers', len(mx4), 'equal', o4 == mx4)

# ---------- C: explicit reduction to the normal form
def rand_sym(n): 
    rows = [0] * n
    for i in range(n):
        for j in range(i, n):
            if random.getrandbits(1): rows[i] |= 1 << j; rows[j] |= 1 << i
    return rows
bad = 0; tests = 0; eq = 0
for trial in range(1500):
    n = random.randint(2, 4); m = random.randint(1, 6)
    S = [rand_sym(n) if random.random() < 0.8 else [0] * n for _ in range(m)]
    # D(x) in F2^m: bit k = x^T S_k x = parity of diag(S_k) & x
    def D(x): return sum(par(sum((S[k][i] >> i & 1) << i for i in range(n)) & x) << k for k in range(m))
    us = []; ds = []
    for x in range(1, 1 << n):
        if rank(ds + [D(x)]) > len(ds): us.append(x); ds.append(D(x))
    dd = len(us)
    assert dd == rank([D(1 << i) for i in range(n)])
    prB = Fraction(Zsize(S, n), 4 ** n)
    if dd == 0: continue
    # coordinates on U: x = sum a_i u_i; projection pi onto D(U) along a complement W, in the basis D(u_i)
    comp = []
    for k in range(m):
        if rank(ds + comp + [1 << k]) > len(ds) + len(comp): comp.append(1 << k)
    basis = ds + comp
    def coords(y):   # coordinates of y in 'basis', return first dd
        # solve by brute force (m <= 6)
        for c in range(1 << m):
            v = 0
            for t in range(m):
                if c >> t & 1: v ^= basis[t]
            if v == y: return c & ((1 << dd) - 1)
    def Bval(x, z): return sum(bil(S[k], x, z) << k for k in range(m))
    emb = lambda a: [u for t, u in enumerate(us) if a >> t & 1]
    def lin(a):
        v = 0
        for u in emb(a): v ^= u
        return v
    cnt = 0; cntU = 0; normal = True
    for a in range(1 << dd):
        for b in range(1 << dd):
            y = Bval(lin(a), lin(b))
            if y == 0: cntU += 1
            c = coords(y)
            if c == 0: cnt += 1
            if a == b and c != a: normal = False
    prU = Fraction(cntU, 4 ** dd); prN = Fraction(cnt, 4 ** dd)
    tests += 1
    if not (normal and prB <= prU <= prN and prN <= Fraction(3, 4) ** dd): bad += 1
    if prB == Fraction(3, 4) ** dd: eq += 1
print('C: reduction R710 (ii): %d random maps, failures of [normal form, Pr_B <= Pr_U <= Pr_normal <= (3/4)^d]: %d; equality Pr_B = (3/4)^d in %d' % (tests, bad, eq))

# ---------- D: affine lemma, rectangular p x q matrices, lambda in F2^s
def rk_mat(rows): return rank(rows)
badD = 0; tD = 0
for trial in range(4000):
    p = random.randint(1, 3); q = random.randint(1, 3); s = random.randint(1, 3)
    gens = [[random.getrandbits(q) for _ in range(p)] for _ in range(s)]
    A = [random.getrandbits(q) for _ in range(p)]
    lhs = rhs = Fraction(0)
    for lam in range(1 << s):
        rows = [0] * p
        for t in range(s):
            if lam >> t & 1: rows = [a ^ b for a, b in zip(rows, gens[t])]
        rhs += Fraction(1, 2 ** rk_mat(rows)); lhs += Fraction(1, 2 ** rk_mat([a ^ b for a, b in zip(rows, A)]))
    tD += 1; badD += lhs > rhs
print('D: affine lemma R710 (iii): %d random (family, A), violations %d' % (tD, badD))

# ---------- E: Fourier form
badE = 0
for trial in range(300):
    n = random.randint(2, 4); m = random.randint(1, 4)
    S = [rand_sym(n) for _ in range(m)]
    f = Fraction(0)
    for lam in range(1 << m):
        rows = [0] * n
        for k in range(m):
            if lam >> k & 1: rows = [a ^ b for a, b in zip(rows, S[k])]
        f += Fraction(1, 2 ** rank(rows))
    badE += (f / 2 ** m != Fraction(Zsize(S, n), 4 ** n))
print('E: Fourier form R710 (i): 300 random maps, mismatches', badE)

# ---------- F: t = 1 lemma with the vectors v_x  (d = 3 all, d = 4 and 5 random)
badF = 0; seen = 0
for d, codes in ((3, range(512)), (4, [random.getrandbits(24) for _ in range(20000)]), (5, [random.getrandbits(50) for _ in range(20000)])):
    for c in codes:
        S = mats_from_code(c, d); R1 = []
        for x in range(1, 1 << d):
            rows = Mx(S, x, d)
            assert sum((par(rows[k] & x)) << k for k in range(d)) == x       # M_x x = x
            if rank(rows) == 1:
                nz = [r for r in rows if r]; v = nz[0]
                ok = all(r == v for r in nz) and sum((1 if rows[k] else 0) << k for k in range(d)) == x and par(v & x) == 1
                badF += not ok; R1.append(x); seen += 1
        badF += rank(R1) != len(R1)
print('F: t = 1 lemma R717 (ii): rank-one fibres seen %d, failures of [M_x = x v^T, v.x = 1, R1 independent]: %d' % (seen, badF))

# ---------- G: F3 example of R715
a = [(1, 1, 2), (1, 2, 1), (2, 1, 1)]; P3 = pairs(3); cnt = 0
for x in itertools.product(range(3), repeat=3):
    for z in itertools.product(range(3), repeat=3):
        if all((x[k] * z[k] + sum(a[k][p] * (x[i] * z[j] + x[j] * z[i]) for p, (i, j) in enumerate(P3))) % 3 == 0 for k in range(3)): cnt += 1
print('G: F3 example of R715: |Z| =', cnt, '(153 claimed; 5^3 = 125)')
cnt0 = sum(1 for x in itertools.product(range(3), repeat=3) for z in itertools.product(range(3), repeat=3) if all(x[k] * z[k] % 3 == 0 for k in range(3)))
print('G: F3 diagonal |Z| =', cnt0)

# ---------- H: entropy value and one-flip drops at d = 3
best = Fraction(0); drops = set()
for c in range(512):
    S = mats_from_code(c, 3)
    Z = [(x, z) for x in range(8) for z in range(8) if all(bil(r, x, z) == 0 for r in S)]
    for k in range(3):
        best = max(best, Fraction(sum(1 for x, z in Z if x >> k & 1 and z >> k & 1), len(Z)))
    if len(Z) == 27:
        for b in range(9): drops.add(27 - Zsize(mats_from_code(c ^ (1 << b), 3), 3))
print('H: max Pr[(X_k, Z_k) = (1,1)] at d = 3:', best, '=', float(best), '; one-flip drops from maximizers:', sorted(drops))

# ---------- I: Abel summation
badI = 0
for trial in range(2000):
    d = random.randint(1, 8); cnts = [random.randint(0, 9) for _ in range(d + 1)]
    N = [sum(cnts[:t + 1]) for t in range(d + 1)]
    lhs = sum(Fraction(cnts[t], 2 ** t) for t in range(d + 1))
    rhs = sum(N[t] * (Fraction(1, 2 ** t) - Fraction(1, 2 ** (t + 1))) for t in range(d + 1)) + Fraction(N[d], 2 ** (d + 1))
    badI += lhs != rhs
print('I: Abel summation identity of R716 (i) (sum over t = 0..d): mismatches', badI)
