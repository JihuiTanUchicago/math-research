#!/usr/bin/env python3
"""Second AI audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md and _PHASE_B.md.
Independent implementation (standard library only).  Elements of the exterior
algebra over F2 = squarefree commutative algebra: Python sets of bitmasks.
Run: python3 audits/scripts/audit_lb_phase_ab.py
"""
import itertools, random, sys
from math import comb
random.seed(20261204)

def mul(a, b):
    r = set()
    for x in a:
        for y in b:
            if x & y == 0:
                r ^= {x | y}
    return r
def add(a, b): return a ^ b
def gamma_series(Q, top):
    """[gamma_0..gamma_top] of Q given as a set of monomials (definition)."""
    g = [set() for _ in range(top + 1)]; g[0] = {0}
    for m in Q:
        for j in range(top, 0, -1):
            g[j] = g[j] ^ mul(g[j - 1], {m})
    return g
def hgamma(Q, n):
    g = gamma_series(Q, n)
    return max(j for j in range(n + 1) if g[j])
def pairs(n): return list(itertools.combinations(range(n), 2))
def quad_from_mask(n, mask):
    return {(1 << i) | (1 << j) for k, (i, j) in enumerate(pairs(n)) if mask >> k & 1}
def S4(n): return {sum(1 << i for i in c) for c in itertools.combinations(range(n), 4)}
def XOR(n): return {sum(1 << i for i in c) for c in itertools.combinations(range(n), 4)
                    if c[0] ^ c[1] ^ c[2] ^ c[3] == 0}
def AP(n):
    s = set()
    for a in range(n):
        for d in range(1, n):
            t = {(a + k * d) % n for k in range(4)}
            if len(t) == 4: s.add(sum(1 << i for i in t))
    return s
def rank_rows(rows):
    """rank over F2 of a list of int bit-rows"""
    piv = {}
    r = 0
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r
def in_span(rows, target):
    piv = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    v = target
    while v:
        h = v.bit_length() - 1
        if h in piv: v ^= piv[h]
        else: return False
    return True
ok = True
def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" : " + str(info) if info != "" else ""))

# ---------- Phase A/B tables: monomial counts, h_gamma, witnesses ----------
cnt = {('XOR',7):7,('XOR',8):14,('XOR',9):14,('XOR',10):18,('AP',7):21,('AP',8):18,('AP',9):27,('AP',10):30}
hg = {('XOR',7):1,('XOR',8):2,('XOR',9):2,('XOR',10):2,('AP',7):1,('AP',8):2,('AP',9):2,('AP',10):2}
fam = {'XOR': XOR, 'AP': AP}
check("table: monomial counts", all(len(fam[f](n)) == c for (f, n), c in cnt.items()))
check("table: h_gamma of XOR/AP n=7..10", all(hgamma(fam[f](n), n) == h for (f, n), h in hg.items()))
check("table: h_gamma(S4) = floor(n/4), n=4..10", all(hgamma(S4(n), n) == n // 4 for n in range(4, 11)))
W = {
 ('A','XOR',7): [(501028,1879),(317358,7235)],
 ('A','AP',7): [(501028,1794292),(317358,44895)],
 ('A','XOR',8): [(174652967,38031288),(216201291,18215817),(72082347,4158)],
 ('A','AP',8): [(174652967,34442716),(216201291,25224796),(72082347,63768)],
 ('A','AP',9): [(38695960000,24900658265),(43257396439,2392607558),(18381767840,5022711187),(48498058995,13257549)],
 ('A','XOR',10): [(2140567082500,203370623357),(15825631564381,5117349423669),(1863645410747,19848435465530),(4137541147332,5161491329411),(18153164017521,35275067397)],
 ('A','AP',10): [(2140567082500,11404114930647),(15825631564381,22550800959800),(1863645410747,191646600698),(4137541147332,22604126814302),(18153164017521,648311141255)],
 ('B','XOR',8): [(194854378,200736540),(167406023,64723380)],
 ('B','AP',8): [(17143679,268365815),(255831966,67085295)],
 ('B','AP',9): [(54978324990,2154448524),(1570841905,64820323202),(22337377411,7225336377)],
 ('B','AP',10): [(16927699409632,17804038074058),(31084403343859,32699133681257),(10674648473551,8101626134381),(24768387392369,16644953474249)],
}
for (ph, f, n), w in W.items():
    tot = set()
    for a, b in w: tot ^= mul(quad_from_mask(n, a), quad_from_mask(n, b))
    check("witness phase %s %s%d (%d products)" % (ph, f, n, len(w)), tot == fam[f](n))
x = lambda *i: {sum(1 << k for k in i)}
check("XOR10 = XOR8 + x8x9(x0x1+x2x3+x4x5+x6x7)",
      XOR(10) == XOR(8) ^ mul(x(8, 9), x(0,1) | x(2,3) | x(4,5) | x(6,7)))

# ---------- LB03: S4 = gamma_2(S2); flattening and wedge ratio -------------
for n in range(4, 11):
    S2 = {(1 << i) | (1 << j) for i, j in pairs(n)}
    if gamma_series(S2, 2)[2] != S4(n): check("S4=gamma_2(S2) n=%d" % n, False)
    M = [sum(1 << j for j in range(n) if j != i) for i in range(n)]
    if rank_rows(M) != 2 * (n // 2): check("rank J-I n=%d" % n, False)
check("LB03: S4 = gamma_2(S2) and rank(J-I) = 2 floor(n/2), n=4..10", True)
worst = 0
for n in range(4, 200):
    for k in range(0, n - 3):
        r = min(comb(n, k), comb(n, k + 4)) / comb(n - 4, k)
        worst = max(worst, r)
check("LB03: wedge rank ratio <= 16 for n < 200", worst <= 16, "max %.3f" % worst)
# mixed contraction block of A*B, A, B nondegenerate on disjoint 4-dim blocks (n=8)
A = x(0,1) | x(2,3); B = x(4,5) | x(6,7); Q = mul(A, B)
pl = pairs(8); pidx = {(1 << i) | (1 << j): k for k, (i, j) in enumerate(pl)}
rows = []
for (i, j) in pl:
    if i < 4 <= j:   # contraction with dual pair xi_i ^ xi_j, i in X, j in Y
        v = 0
        for m in Q:
            if m >> i & 1 and m >> j & 1: v ^= 1 << pidx[m ^ (1 << i) ^ (1 << j)]
        rows.append(v)
check("LB03: mixed contraction block of one product has rank dimX*dimY (n=8)", rank_rows(rows) == 16)

# ---------- LB02: counting --------------------------------------------------
def gauss(M, j):
    num = den = 1
    for i in range(j):
        num *= (2 ** (M - i) - 1); den *= (2 ** (j - i) - 1)
    return num // den
check("LB02: #j-subspaces <= 2^(j(M-j)+j), M<=40",
      all(gauss(M, j) <= 2 ** (j * (M - j) + j) for M in range(1, 41) for j in range(0, M + 1)))
c0 = (1 - (2 / 3) ** 0.5) / 4
check("LB02: constant", abs(c0 - 0.04587585) < 1e-8 and abs((c0 - 2 * c0 * c0) - 1 / 24) < 1e-12, c0)
# exact inequality at finite n: (2t+1) 2^(2tM-2t^2+t) < 2^D for t = floor(0.045 n^2), large n
def cnt_ok(n, c):
    M = comb(n, 2); D = comb(n, 4); t = int(c * n * n)
    return (2 * t + 1).bit_length() + 2 * t * M - 2 * t * t + t < D
# lower-order terms: (1/24 - c + 2c^2) n^4 must beat (1/4 - c) n^3, i.e. n > 286 for c = 0.045
check("LB02: count below 2^D for c=0.045 exactly when n >= 287 (tested n=250..600 step 50; fails at 250 as expected)",
      [cnt_ok(n, 0.045) for n in range(250, 601, 50)] == [False] + [True] * 7)
# universal upper bound: every quartic monomial has two variables in one of three classes (pigeonhole)
# and brute-force the resulting decomposition for a random quartic, n = 9
n = 9; cls = [i % 3 for i in range(n)]
Q = {m for m in S4(n) if random.random() < 0.5}
groups = {}
for m in Q:
    v = [i for i in range(n) if m >> i & 1]
    p = next((a, b) for a, b in itertools.combinations(v, 2) if cls[a] == cls[b])
    groups.setdefault(p, set()).add(m ^ (1 << p[0]) ^ (1 << p[1]))
tot = set()
for p, q in groups.items(): tot ^= mul(x(*p), q)
check("LB02: three-class decomposition, n=9", tot == Q and len(groups) <= 3 * comb(3, 2), len(groups))

# ---------- LB01: circuit -> ideal of products of linear parts -------------
def pmul(f, g):       # ordinary polynomials over F2: dict-free, sets of exponent tuples
    r = set()
    for a in f:
        for b in g: r ^= {tuple(i + j for i, j in zip(a, b))}
    return r
def part(f, d): return {a for a in f if sum(a) == d}
nv = 4; trials = 0; bad = 0
monos2 = [tuple(1 if k in (i, j) else 0 for k in range(nv)) if i != j else tuple(2 if k == i else 0 for k in range(nv))
          for i in range(nv) for j in range(i, nv)]
mon4 = sorted({tuple(sorted_) for sorted_ in itertools.product(range(5), repeat=nv) if sum(sorted_) == 4})
m4i = {m: k for k, m in enumerate(mon4)}
for _ in range(60):
    gates = [{tuple(0 for _ in range(nv))}] + [{tuple(1 if k == i else 0 for k in range(nv))} for i in range(nv)]
    prods = []
    for _ in range(random.randint(2, 5)):
        def lin():
            s = set()
            for g in gates:
                if random.random() < 0.4: s = s ^ g
            return s
        g, h = lin(), lin()
        prods.append((g, h)); gates.append(pmul(g, h))
    f = set()
    for g in gates:
        if random.random() < 0.5: f ^= g
    f4 = part(f, 4)
    cols = []
    for g, h in prods:
        gh = pmul(part(g, 1), part(h, 1))
        for q in monos2:
            cols.append(sum(1 << m4i[m] for m in pmul(gh, {q})))
    trials += 1
    if not in_span(cols, sum(1 << m4i[m] for m in f4)): bad += 1
check("LB01: degree-4 part of circuit output lies in ideal of linear-part products", bad == 0, "%d random circuits" % trials)

# ---------- LB04: pair-colour identity and XOR family -----------------------
bad = 0
for _ in range(40):
    n = random.randint(5, 9); c = random.randint(2, 6)
    col = {p: random.randrange(c) for p in pairs(n)}
    A = [{(1 << i) | (1 << j) for (i, j) in pairs(n) if col[(i, j)] == k} for k in range(c)]
    h = [[0] * c for _ in range(c)]
    for i in range(c):
        for j in range(i, c): h[i][j] = h[j][i] = random.randrange(2)
    # definition: parity sum over unordered disjoint pairs of pair monomials weighted by h of colours
    Q = set()
    for p, q in itertools.combinations(pairs(n), 2):
        if not set(p) & set(q) and h[col[p]][col[q]]:
            Q ^= {sum(1 << i for i in p + q)}
    Q2 = set()
    for i in range(c):
        if h[i][i]: Q2 ^= gamma_series(A[i], 2)[2]
        for j in range(i + 1, c):
            if h[i][j]: Q2 ^= mul(A[i], A[j])
    Asum = set()
    for i in range(c):
        if h[i][i]: Asum ^= A[i]
    Q3 = set(gamma_series(Asum, 2)[2])
    for i in range(c):
        for j in range(i + 1, c):
            if (h[i][j] + h[i][i] * h[j][j]) % 2: Q3 ^= mul(A[i], A[j])
    if not (Q == Q2 == Q3): bad += 1
check("LB04: three forms of Q agree (40 random colour rules)", bad == 0)
bad = 0
for n in range(4, 17):
    cols = {}
    for (i, j) in pairs(n): cols.setdefault(i ^ j, set()).add((1 << i) | (1 << j))
    Q = set()
    for A in cols.values(): Q ^= gamma_series(A, 2)[2]
    if Q != XOR(n) or len(cols) >= 2 * n: bad += 1
check("LB04: Q_xor = sum gamma_2(A_i), colours < 2n, n=4..16", bad == 0)
def count_partitions_mod2(n, blocks):
    """parity of the number of partitions of range(n) into blocks from the list (bitmasks)"""
    by_low = {}
    for b in blocks: by_low.setdefault((b & -b).bit_length() - 1, []).append(b)
    full = (1 << n) - 1
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def f(used):
        if used == full: return 1
        low = ((~used) & (used + 1)).bit_length() - 1
        return sum(f(used | b) for b in by_low.get(low, []) if not used & b)
    return f(0)
for n in (4, 8, 16):
    cx = count_partitions_mod2(n, XOR(n)); ca = count_partitions_mod2(n, AP(n))
    check("LB04: number of partitions of n=%d labels into XOR planes / 4-APs is odd" % n,
          cx % 2 == 1 and ca % 2 == 1, (cx, ca))

# ---------- LB05 / LB06 ------------------------------------------------------
def rand_lin(nw): return {1 << i for i in range(nw) if random.random() < 0.5}
def rand_quad(nw, p=0.3): return {(1 << i) | (1 << j) for i, j in pairs(nw) if random.random() < p}
def Gamma_T(a, b, F, G, top):
    g = [set() for _ in range(top + 1)]; g[0] = {0}
    for i in range(len(a)):
        for fac in (mul(a[i], G[i]), mul(b[i], F[i])):
            for j in range(top, 0, -1): g[j] = g[j] ^ mul(g[j - 1], fac)
    return g
# (a) consistency: Gamma(T) computed from the definition equals the product formula used in the proof
bad = 0
for _ in range(20):
    nw, t = 8, 2
    a = [rand_lin(nw) for _ in range(t)]; b = [rand_lin(nw) for _ in range(t)]
    F = [rand_quad(nw) for _ in range(t)]; G = [rand_quad(nw) for _ in range(t)]
    T = set()
    for i in range(t): T ^= mul(a[i], G[i]) ^ mul(b[i], F[i])
    if gamma_series(T, 2) != Gamma_T(a, b, F, G, 2): bad += 1
check("LB05: Gamma(T) = prod (1+tau a_iG_i)(1+tau b_iF_i) (20 random)", bad == 0)
# (b) Theorem M with Q_0 = 0 planted nontrivially: t = 3, F1 = G2+F3, F2 = G1+F3, G3 = G1+G2
bad = 0; nonvac = 0
for _ in range(12):
    nw, t = 12, 3
    G1, G2, F3 = rand_quad(nw, .2), rand_quad(nw, .2), rand_quad(nw, .2)
    F = [G2 ^ F3, G1 ^ F3, F3]; G = [G1, G2, G1 ^ G2]
    Q0 = set()
    for i in range(t): Q0 ^= mul(F[i], G[i])
    assert not Q0
    a = [rand_lin(nw) for _ in range(t)]; b = [rand_lin(nw) for _ in range(t)]
    g = Gamma_T(a, b, F, G, 4)
    if g[4]: bad += 1
    if g[3]: nonvac += 1
check("LB05: gamma_4(T) = 0 for planted length-3 decompositions of zT, dim W = 12", bad == 0, "gamma_3(T) != 0 in %d of 12" % nonvac)
# negative control: same shape without the relation Q_0 = 0
nz = 0
for _ in range(12):
    nw, t = 12, 3
    F = [rand_quad(nw, .2) for _ in range(t)]; G = [rand_quad(nw, .2) for _ in range(t)]
    a = [rand_lin(nw) for _ in range(t)]; b = [rand_lin(nw) for _ in range(t)]
    if Gamma_T(a, b, F, G, 4)[4]: nz += 1
check("LB05: negative control (Q_0 != 0) has gamma_4(T) != 0 in some samples", nz > 0, "%d of 12" % nz)
# (c) LB06: Q_0 = delta*G1 on few variables, ideal membership of gamma_4(T), dim W = 13
def ideal_member(target, gens, nw, deg):
    idx = {}
    def code(s):
        v = 0
        for m in s:
            if m not in idx: idx[m] = len(idx)
            v ^= 1 << idx[m]
        return v
    cols = []
    for gset in gens:
        if not gset: continue
        gd = bin(next(iter(gset))).count("1")
        if gd > deg: continue
        for cmb in itertools.combinations(range(nw), deg - gd):
            mm = sum(1 << i for i in cmb)
            p = mul(gset, {mm})
            if p: cols.append(code(p))
    return in_span(cols, code(target))
bad = 0; nonzero = 0; ctrl_out = 0
for trial in range(10):
    nw, t = 13, 3
    G1 = x(0, 1) ^ x(2, 3) if trial % 2 else x(0, 1)
    delta = x(4, 5) if trial % 2 else x(2, 3)
    G2, F3 = rand_quad(nw, .15), rand_quad(nw, .15)
    F = [G2 ^ F3 ^ delta, G1 ^ F3, F3]; G = [G1, G2, G1 ^ G2]
    Q0 = set()
    for i in range(t): Q0 ^= mul(F[i], G[i])
    assert Q0 == mul(delta, G1)
    a = [rand_lin(nw) for _ in range(t)]; b = [rand_lin(nw) for _ in range(t)]
    g = Gamma_T(a, b, F, G, 4)
    gq = gamma_series(Q0, 3)
    if g[4]: nonzero += 1
    if not ideal_member(g[4], [gq[1], gq[2], gq[3]], nw, 12): bad += 1
    # control: unrelated random T' of the same shape against the same ideal
    F2 = [rand_quad(nw, .15) for _ in range(t)]; G2_ = [rand_quad(nw, .15) for _ in range(t)]
    g2 = Gamma_T(a, b, F2, G2_, 4)
    if not ideal_member(g2[4], [gq[1], gq[2], gq[3]], nw, 12): ctrl_out += 1
check("LB06: gamma_4(T) in (gamma_l(Q_0), l>=1) for planted t=3, dim W=13", bad == 0,
      "gamma_4(T) != 0 in %d of 10; control outside the ideal in %d of 10" % (nonzero, ctrl_out))

# ---------- LB07 -------------------------------------------------------------
def sign(v, n): return min(v % n, (-v) % n)
bad = 0
for n in range(5, 28, 2):
    ap = AP(n)
    for c4 in itertools.combinations(range(n), 4):
        a, b, c, d = c4
        cl = {sign(a + b - c - d, n), sign(a + c - b - d, n), sign(a + d - b - c, n)}
        if len(cl) != 3: bad += 1; continue
        pred = 0 in cl and any(sign(2 * q, n) in cl for q in cl if q != 0 and sign(2 * q, n) != q)
        if pred != (sum(1 << i for i in c4) in ap): bad += 1
check("LB07: AP <=> sign classes {[0],[q],[2q]}, classes distinct, odd n=5..27", bad == 0)
res = {}
for n in range(5, 17, 2):
    quart = {m: k for k, m in enumerate(sorted(S4(n)))}
    A = [{(1 << i) | (1 << j) for (i, j) in pairs(n) if (i + j) % n == s} for s in range(n)]
    cols = []
    for s in range(n):
        cols.append(sum(1 << quart[m] for m in gamma_series(A[s], 2)[2]))
        for t2 in range(s + 1, n):
            cols.append(sum(1 << quart[m] for m in mul(A[s], A[t2])))
    res[n] = in_span(cols, sum(1 << quart[m] for m in AP(n)))
check("LB07: Q_AP in pair-sum colour image exactly for n=5,7 among odd n=5..15",
      res == {5: True, 7: True, 9: False, 11: False, 13: False, 15: False}, res)
# ---------- Phase A section B: exhaustive one-product exclusion for n = 7 ----
def kernel_basis(vecs, width):
    """basis of {c : XOR of c_k vecs[k] = 0}; vecs are ints"""
    piv = {}; ker = []
    for k, v in enumerate(vecs):
        tag = 1 << k
        while v:
            h = v.bit_length() - 1
            if h in piv:
                pv, pt = piv[h]; v ^= pv; tag ^= pt
            else:
                piv[h] = (v, tag); break
        if not v: ker.append(tag)
    return ker
def one_product_exists(Q, n):
    pl = pairs(n); pm = [(1 << i) | (1 << j) for i, j in pl]
    enc = lambda s: sum(1 << m for m in s)          # monomial mask used as bit position (n = 7: < 128)
    ann = kernel_basis([enc(mul({p}, Q)) for p in pm], 1 << n)
    qv = enc(Q); tested = 0
    for c in range(1, 1 << len(ann)):
        amask = 0
        for k in range(len(ann)):
            if c >> k & 1: amask ^= ann[k]
        A = {pm[k] for k in range(len(pm)) if amask >> k & 1}
        tested += 1
        if in_span([enc(mul(A, {p})) for p in pm], qv): return True, len(ann), tested
    return False, len(ann), tested
for name, Q in (("XOR7", XOR(7)), ("AP7", AP(7))):
    found, d, tested = one_product_exists(Q, 7)
    check("Phase A: %s has no one-product decomposition (exhaustive over Ann_2)" % name,
          (not found) and d == 14 and tested == 16383, "dim Ann_2 = %d, tested %d" % (d, tested))
found, d, tested = one_product_exists(S4(7), 7)
check("Phase A: positive control, S4(7) is one product", found, "dim Ann_2 = %d" % d)
print("ALL PASS" if ok else "SOME FAIL")
