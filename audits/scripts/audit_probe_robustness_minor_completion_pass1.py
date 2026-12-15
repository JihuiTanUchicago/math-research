#!/usr/bin/env python3
"""Audit run 253, pass 1: proofs/MONOTONE_HYPERPLANE_PROBE_ROBUSTNESS_MINOR_COMPLETION_CHATGPT.md (round 23).

Standard library only. Toy matrix: the 8 columns (1, x), x in F_2^3 (k = 4, r = 8; the dual code is the
extended Hamming code of distance 4, so every 3 columns are independent: t = 3; |O_u| in {4, 8}).

T1 Section 1: marginal of u (size bias <= 2), mask bits on <= t columns are independent fair bits, Russo
   identity E[sum over available inside i of D_i g | u, p] = (1 - p) F_u'(p) (exact polynomials).
T2 Section 2: beta integral; an increment needs |X_B| in [a-1, b]; law of |X_B| given e in B is
   Bin(m-1, p/2) for m <= t; pointwise matching inequality for strip tests with completions that are
   weighted thresholds chosen as a function of z (all u, all X); negative control with reversed orders;
   product Russo identity of the shallow case.
T3 Section 3: conditional probabilities and the moment generating function; pointwise inequality with D_j
   over the family of possible pivotal sets; E[D_j | z] <= ln(1 + K_j(z)) / lambda; the full chain for the
   unconditioned increment at fixed p; negative controls.
T4 Section 3: expander example (greedy induced matching of crossing edges gives 2^|matching| pivotal sets).
T5 Section 4: Toeplitz uniformity on both sides (exhaustive, sizes <= 5); the three-case dependency
   bound on a toy block matrix (exhaustive over seeds); the minor / restriction identity
   rank(M[S + basis columns]) = m + rank(A_S); |H_u cap O_v| identity; numerical constants of Sections 4, 5.
"""
import itertools, math, random
from fractions import Fraction as Fr

random.seed(2533)
pc = lambda m: bin(m).count("1")
K, R = 4, 8
COLS = [1 | (x << 1) for x in range(8)]          # column i as a bitmask over the 4 rows
dot = lambda u, c: pc(u & c) & 1
FULL = (1 << R) - 1


def O_of(u):
    return sum(1 << i for i in range(R) if dot(u, COLS[i]))


def rank(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def subsets(mask):
    s = mask
    while True:
        yield s
        if s == 0:
            return
        s = (s - 1) & mask


def rand_monotone(r, kind=None):
    kind = kind or random.choice(["dnf", "thr", "mix"])
    if kind == "thr":
        w = [random.randint(0, 5) for _ in range(r)]
        th = random.randint(1, max(1, sum(w) // 2))
        return [int(sum(w[i] for i in range(r) if x >> i & 1) >= th) for x in range(1 << r)]
    terms = [sum(1 << i for i in random.sample(range(r), random.randint(1, 4))) for _ in range(random.randint(1, 6))]
    g = [int(any(x & t == t for t in terms)) for x in range(1 << r)]
    if kind == "mix":
        h = rand_monotone(r, "thr")
        g = [a & b for a, b in zip(g, h)] if random.random() < .5 else [a | b for a, b in zip(g, h)]
    return g


def D(g, x, i):
    return 0 if x >> i & 1 else g[x | 1 << i] - g[x]


# polynomials in p with Fraction coefficients (lists, low degree first)
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def pmul(a, b):
    c = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c
def ppow(a, n):
    c = [Fr(1)]
    for _ in range(n):
        c = pmul(c, a)
    return c
def pder(a):
    return [i * a[i] for i in range(1, len(a))] or [Fr(0)]
def pint(a, lo, hi):
    return sum(c * (Fr(hi) ** (i + 1) - Fr(lo) ** (i + 1)) / (i + 1) for i, c in enumerate(a))
def pev(a, x):
    return sum(c * Fr(x) ** i for i, c in enumerate(a))
P, Q1 = [Fr(0), Fr(1)], [Fr(1), Fr(-1)]          # p and 1 - p


def weight_poly(n_sel, n_tot, base=P, comp=Q1):
    return pmul(ppow(base, n_sel), ppow(comp, n_tot - n_sel))


# ------------------------------------------------------------------ T1
assert all(rank([COLS[i] for i in c]) == 3 for c in itertools.combinations(range(R), 3))
assert any(rank([COLS[i] for i in c]) < 4 for c in itertools.combinations(range(R), 4))
marg = {u: Fr(pc(O_of(u)), R * 2 ** (K - 1)) for u in range(1, 1 << K)}
assert sum(marg.values()) == 1 and all(m * 2 ** K <= 2 for m in marg.values())
assert all(pc(O_of(u)) * 3 >= R for u in range(1, 1 << K))
for c in itertools.combinations(range(R), 3):
    cnt = {}
    for u in range(1 << K):
        key = tuple(dot(u, COLS[i]) for i in c)
        cnt[key] = cnt.get(key, 0) + 1
    assert len(cnt) == 8 and set(cnt.values()) == {2}
for _ in range(40):
    g = rand_monotone(R)
    for u in range(1, 1 << K):
        H = FULL ^ O_of(u); h = pc(H)
        Fu, lhs = [Fr(0)], [Fr(0)]
        for X in subsets(H):
            wp = weight_poly(pc(X), h)
            if g[X]:
                Fu = padd(Fu, wp)
            piv = sum(D(g, X, i) for i in range(R) if H >> i & 1)
            if piv:
                lhs = padd(lhs, [piv * c for c in wp])
        rhs = pmul(Q1, pder(Fu))
        assert all(pev(lhs, x) == pev(rhs, x) for x in (Fr(1, 4), Fr(1, 3), Fr(1, 2), Fr(2, 7)))
        assert pint([4 * c for c in rhs], Fr(1, 4), Fr(1, 2)) <= 3      # the note says 4; 3 holds
print("T1 ok: t = 3 on the toy matrix, size bias <= 2, Russo identity exact, integrated inside count <= 3")

# ------------------------------------------------------------------ T2
for h in range(0, 13):
    for j in range(h + 1):
        full = [math.comb(h, j) * c for c in weight_poly(j, h)]
        assert pint(full, 0, 1) == Fr(1, h + 1)
        assert pint([4 * c for c in full], Fr(1, 4), Fr(1, 2)) <= Fr(4, h + 1)
        half = [math.comb(h, j) * c for c in weight_poly(j, h, [Fr(0), Fr(1, 2)], [Fr(1), Fr(-1, 2)])]
        assert pint([4 * c for c in half], Fr(1, 4), Fr(1, 2)) <= Fr(8, h + 1)
# law of |X_B| given e in B, m <= t: Bin(m-1, p/2)
for m in (1, 2, 3):
    for B in itertools.combinations(range(R), m):
        for e in B:
            for p in (Fr(1, 4), Fr(1, 2)):
                law = [Fr(0)] * (m + 1)
                us = [u for u in range(1 << K) if dot(u, COLS[e])]
                for u in us:
                    hB = [i for i in B if not dot(u, COLS[i])]
                    for j in range(len(hB) + 1):
                        law[j] += Fr(1, len(us)) * math.comb(len(hB), j) * p ** j * (1 - p) ** (len(hB) - j)
                assert law == [math.comb(m - 1, j) * (p / 2) ** j * (1 - p / 2) ** (m - 1 - j) for j in range(m)] + [0]


def strip_test(B, a, b, reverse_control=False):
    """g = 0 below the strip, 1 above, weighted threshold h_z (weights depending on z) on the strip."""
    Bm = sum(1 << i for i in B)
    out = [i for i in range(R) if not Bm >> i & 1]
    wz, thz = {}, {}
    g = [0] * (1 << R)
    for x in range(1 << R):
        z = x & Bm; c = pc(z)
        if c < a:
            continue
        if c > b:
            g[x] = 1; continue
        if z not in wz:
            wz[z] = {i: random.choice([0, 1, 1, 2, 3, 5, 2.5]) for i in out}
            thz[z] = random.choice([1, 2, 3, 4, 6])
        g[x] = int(sum(wz[z][i] for i in out if x >> i & 1) >= thz[z])
    return g, Bm, out, wz


def is_monotone(g):
    return all(g[x] <= g[x | 1 << i] for x in range(1 << R) for i in range(R))


def check_strip(g, Bm, out, wz, a, b, rev=False):
    viol = 0
    for u in range(1, 1 << K):
        O = O_of(u); H = FULL ^ O
        for X in subsets(H):
            z = X & Bm; c = pc(z)
            # an increment by one added coordinate needs |X_B| in [a-1, b]
            if not (a - 1 <= c <= b):
                assert all(D(g, X, e) == 0 for e in range(R))
            lhs = sum(D(g, X, e) for e in out if O >> e & 1)
            ins = sum(D(g, X, i) for i in out if H >> i & 1)
            deficit = 0
            if a <= c <= b:
                order = sorted(out, key=lambda i: -wz[z][i])
                if rev:
                    order = order[::-1]
                d = 0
                for i in order:
                    d += 1 if O >> i & 1 else (-4 if not X >> i & 1 else 0)
                    deficit = max(deficit, d)
            else:
                assert lhs == 0
            if lhs > 4 * ins + deficit:
                viol += 1
    return viol


n_tests = n_viol_rev = 0
while n_tests < 120:
    m = random.randint(0, 5)
    B = random.sample(range(R), m)
    a = random.randint(0, m); b = a if random.random() < .7 else random.randint(a, m)
    g, Bm, out, wz = strip_test(B, a, b)
    if not is_monotone(g):
        continue
    n_tests += 1
    assert check_strip(g, Bm, out, wz, a, b) == 0
    n_viol_rev += check_strip(g, Bm, out, wz, a, b, rev=True) > 0
assert n_viol_rev > 0
print(f"T2 ok: beta integrals; Bin(m-1, p/2) for e in B; strip matching inequality on {n_tests} monotone strip "
      f"tests (all u, X); reversed-order control violated in {n_viol_rev} tests")
# product Russo identity (shallow case): sum_e E_{Ber(s)}[g(X+e) - g(X-e)] = G'(s); (1/r) int 4 G'(p/2) dp <= 8/r
for _ in range(25):
    g = rand_monotone(R)
    G, S = [Fr(0)], [Fr(0)]
    for x in range(1 << R):
        if g[x]:
            G = padd(G, weight_poly(pc(x), R))
        for e in range(R):
            if not x >> e & 1 and g[x | 1 << e] - g[x]:
                S = padd(S, weight_poly(pc(x), R - 1))
    assert all(pev(S, s) == pev(pder(G), s) for s in (Fr(1, 8), Fr(1, 5), Fr(1, 4)))
    # substitution s = p/2: int_{1/4}^{1/2} 4 G'(p/2) dp = 8 (G(1/4) - G(1/8))
    assert 8 * pint(pder(G), Fr(1, 8), Fr(1, 4)) == 8 * (pev(G, Fr(1, 4)) - pev(G, Fr(1, 8))) <= 8
print("T2b ok: product Russo identity and the 8/r integral")

# ------------------------------------------------------------------ T3
lam = math.log(5 / 4)
for p in (0.25, 0.3, 0.4, 0.5):
    pO, pA = 1 / (2 - p), (1 - p) / (2 - p)
    assert pO <= 2 / 3 + 1e-12 and pA >= 1 / 3 - 1e-12
    assert pO * 1.25 + pA * 0.8 ** 4 < 1
assert (2 / 3) * 2 + (1 / 3) / 16 > 1          # control: lambda = ln 2 does not work
assert (2 / 3) * 1.25 + (1 / 3) * 0.8 ** 2 > 1   # control: weight -2 in place of -4 does not work with this lambda

BLOCKS = [[0, 1, 2], [3, 4, 5], [6, 7]]
tot_viol_ctrl = 0
for trial in range(30):
    g = rand_monotone(R)
    fams = []
    for Bj in BLOCKS:
        Bm = sum(1 << i for i in Bj); om = FULL ^ Bm
        fam = {}
        for z in subsets(Bm):
            fam[z] = {frozenset(i for i in Bj if D(g, z | y, i)) for y in subsets(om)}
        cof = {tuple(g[z | y] for z in subsets(Bm)) for y in subsets(om)}
        assert max(len(f) for f in fam.values()) <= len(cof)          # pivotal-set count <= cofactor count
        fams.append((Bm, fam))

    def Dj(u, X, j, zshift=False):
        Bm, fam = fams[j]; O = O_of(u)
        z = X & Bm
        family = fam[z] if not zshift else fam[(z ^ Bm)]
        best = 0
        for S in family:
            if any(X >> i & 1 for i in S):
                continue
            best = max(best, sum(1 if O >> i & 1 else -4 for i in S))
        return best

    # pointwise
    for u in range(1, 1 << K):
        O = O_of(u); H = FULL ^ O
        for X in subsets(H):
            for j, Bj in enumerate(BLOCKS):
                lhs = sum(D(g, X, e) for e in Bj if O >> e & 1)
                ins = sum(D(g, X, i) for i in Bj if H >> i & 1)
                assert lhs <= 4 * ins + Dj(u, X, j)
                if lhs > 4 * ins + Dj(u, X, j, zshift=True):
                    tot_viol_ctrl += 1
    # E[D_j | z] <= ln(1 + K_j(z)) / lambda under uniform u (block law is a product since |B_j| <= t)
    for p in (0.25, 0.5):
        for j, Bj in enumerate(BLOCKS):
            Bm, fam = fams[j]
            num, den = {}, {}
            for u in range(1 << K):
                HB = (FULL ^ O_of(u)) & Bm
                for z in subsets(HB):
                    pr = p ** pc(z) * (1 - p) ** (pc(HB) - pc(z)) / 2 ** K
                    num[z] = num.get(z, 0) + pr * Dj(u, z, j)
                    den[z] = den.get(z, 0) + pr
            for z in den:
                assert num[z] / den[z] <= math.log(1 + len(fam[z])) / lam + 1e-12
    # chain for the unconditioned increment at fixed p (exact rationals)
    for p in (Fr(1, 4), Fr(1, 2)):
        delta, bound = Fr(0), Fr(0)
        for u in range(1, 1 << K):
            O = O_of(u); H = FULL ^ O; h = pc(H)
            inc = ins_tot = dj_tot = Fr(0)
            for X in subsets(H):
                pr = p ** pc(X) * (1 - p) ** (h - pc(X))
                inc += pr * sum(D(g, X, e) for e in range(R) if O >> e & 1)
                ins_tot += pr * sum(D(g, X, i) for i in range(R) if H >> i & 1)
                dj_tot += pr * sum(Dj(u, X, j) for j in range(len(BLOCKS)))
            delta += marg[u] * inc / pc(O)
            bound += marg[u] * (4 * ins_tot + dj_tot) / pc(O)
        assert 0 <= delta <= bound
assert tot_viol_ctrl > 0
print(f"T3 ok: Section 3 pointwise inequality, E[D_j | z] bound and increment chain on 30 functions; "
      f"wrong-family control violated {tot_viol_ctrl} times")

# ------------------------------------------------------------------ T4
def expander_example(nv, deg, seed):
    rnd = random.Random(seed)
    adj = {v: set() for v in range(nv)}
    for v in range(nv):                      # cycle plus random chords: bounded degree, connected
        adj[v].add((v + 1) % nv); adj[(v + 1) % nv].add(v)
    for _ in range(nv):
        a, b = rnd.sample(range(nv), 2)
        if len(adj[a]) < deg and len(adj[b]) < deg:
            adj[a].add(b); adj[b].add(a)
    Bset = set(rnd.sample(range(nv), nv // 2))
    cross = [(i, j) for i in Bset for j in adj[i] if j not in Bset]
    match, live = [], list(cross)
    while live:
        i, j = live[0]
        match.append((i, j))
        dead = {i, j} | adj[i] | adj[j]
        live = [(a, b) for a, b in live if a not in dead and b not in dead]
    edges = [(a, b) for a in adj for b in adj[a] if a < b]
    g = lambda S: any(a in S and b in S for a, b in edges)
    pivs = set()
    for T in itertools.product([0, 1], repeat=len(match)):
        sel = {j for (i, j), tbit in zip(match, T) if tbit}
        assert not g(sel)
        piv = frozenset(i for i in Bset if g(sel | {i}))
        assert {i for (i, j), tbit in zip(match, T) if tbit} == set(piv) & {i for i, j in match}
        pivs.add(piv)
    assert len(pivs) == 2 ** len(match)
    return len(match), len(cross)

res = [expander_example(16, 4, s) for s in range(40)]
print("T4 ok: expander example, 40 graphs on 16 vertices; matching sizes", sorted({a for a, _ in res}),
      "from", min(c for _, c in res), "to", max(c for _, c in res), "crossing edges")

# ------------------------------------------------------------------ T5
def toeplitz(seed, a, b):
    """a x b Toeplitz matrix from a seed of a + b - 1 bits; returns rows as bitmasks over b columns."""
    return [sum(((seed >> (i - j + b - 1)) & 1) << j for j in range(b)) for i in range(a)]

def matvec(rows, x):
    return sum((pc(rw & x) & 1) << i for i, rw in enumerate(rows))

def vecmat(rows, y):
    v = 0
    for i, rw in enumerate(rows):
        if y >> i & 1:
            v ^= rw
    return v

for a in range(1, 6):
    for b in range(1, 6):
        ns = 1 << (a + b - 1)
        mats = [toeplitz(s, a, b) for s in range(ns)]
        for x in range(1, 1 << b):
            cnt = [0] * (1 << a)
            for M_ in mats:
                cnt[matvec(M_, x)] += 1
            assert len(set(cnt)) == 1
        for y in range(1, 1 << a):
            cnt = [0] * (1 << b)
            for M_ in mats:
                cnt[vecmat(M_, y)] += 1
            assert len(set(cnt)) == 1
print("T5a ok: Toeplitz images uniform on both sides, all sizes up to 5 x 5, all seeds")

def block_matrix(A, q, m, L, sC, sF):
    """columns of M = [A F1 0; C F2 I] as bitmasks over K = q + m rows (top q rows = low bits)."""
    C = toeplitz(sC, m, m); F = toeplitz(sF, q + m, L)
    cols = []
    for j in range(m):
        cols.append(sum((A[i] >> j & 1) << i for i in range(q)) | sum((C[i] >> j & 1) << (q + i) for i in range(m)))
    for j in range(L):
        cols.append(sum((F[i] >> j & 1) << i for i in range(q + m)))
    for j in range(m):
        cols.append(1 << (q + j))
    return cols

for (q, m, L, A) in [(1, 2, 4, [0b11]), (1, 2, 4, [0b01]), (2, 3, 3, [0b011, 0b110])]:
    nC, nF = 1 << (2 * m - 1), 1 << (q + m + L - 1)
    ncol = 2 * m + L
    zero_cnt = [0] * (1 << ncol)
    wt_hist = {}
    for sC in range(nC):
        for sF in range(nF):
            cols = block_matrix(A, q, m, L, sC, sF)
            # Gray-code walk over all column subsets
            acc = 0
            for gidx in range(1, 1 << ncol):
                low = (gidx & -gidx).bit_length() - 1
                acc ^= cols[low]
                if acc == 0:
                    zero_cnt[gidx ^ (gidx >> 1)] += 1
    for vec in range(1, 1 << ncol):
        v, z, w = vec & ((1 << m) - 1), (vec >> m) & ((1 << L) - 1), vec >> (m + L)
        frac = Fr(zero_cnt[vec], nC * nF)
        if z:
            assert frac == Fr(1, 2 ** (q + m))
        elif v:
            assert frac <= Fr(1, 2 ** m)
        else:
            assert frac == 0
print("T5b ok: dependency probabilities of the block matrix, exhaustive over seeds, three toy shapes")

for _ in range(300):
    m = random.randint(2, 5); q = random.randint(1, m); L = random.randint(1, 6)
    while True:
        A = [random.randrange(1, 1 << m) for _ in range(q)]
        if rank(A) == q:
            break
    cols = block_matrix(A, q, m, L, random.randrange(1 << (2 * m - 1)), random.randrange(1 << (q + m + L - 1)))
    Acols = [sum((A[i] >> j & 1) << i for i in range(q)) for j in range(m)]
    basis = cols[m + L:]
    for S in range(1 << m):
        rS = rank([cols[j] for j in range(m) if S >> j & 1] + basis)
        rA = rank([Acols[j] for j in range(m) if S >> j & 1])
        assert rS == m + rA                       # minor of (c) and the restriction of Section 5
    Kk = q + m
    O = lambda u: {j for j, c in enumerate(cols) if dot(u, c)}
    for u in range(1, 1 << Kk):
        for v in range(1, 1 << Kk):
            if u != v:
                assert 2 * len(O(v) - O(u)) == len(O(v)) + len(O(u ^ v)) - len(O(u))
print("T5c ok: rank(M[S + basis]) = m + rank(A_S) and the three-weight identity on 300 random block matrices")

# constants of Sections 4 and 5 (per unit m)
Rm, Lm = 4096, 4094
assert Fr(7 * Lm, 16) >= Fr(3 * Rm, 8) and Fr(9 * Lm, 16) + 2 <= Fr(5 * Rm, 8)
assert 2 * math.log(2) + math.log(2) < Lm / 128                     # union bound 2^{2m} * 2 exp(-L/128), m >= 1
x = 2.0 ** -20
H2 = -x * math.log2(x) - (1 - x) * math.log2(1 - x)
assert H2 <= x * math.log2(math.e / x) and Rm * x * math.log2(math.e / x) < 0.1
assert (2 * 1 - 1) + (2 + Lm - 1) <= Rm + 2                         # seed lengths with K <= 2m
assert math.log(4 / 3) / 16 > 1 / 64 and 2 * math.log(2) / Rm < 1 / 64   # 2^K exp(-R/64) with K <= 2m = R/2048
assert Fr(3, 8) >= Fr(1, 3) and Fr(3 + 3 - 5, 16) == Fr(1, 16)
assert 3 * Rm + 6 <= 16384
print("T5d ok: constants of Sections 4 and 5")
print("ALL TESTS PASSED")
