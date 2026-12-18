#!/usr/bin/env python3
"""Audit run 274, pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md (new angle:
every construction executed from the statement).  Standard library only.
Forms over F_2 in the squarefree commutative algebra: sets of bitmask monomials.
Run: python3 audit_lb_phase_a_pass2.py
"""
import random, itertools
from math import comb
random.seed(2741)

def mul(A, B):
    r = set()
    for x in A:
        for y in B:
            if not x & y: r ^= {x | y}
    return r
def add(*Fs):
    r = set()
    for F in Fs: r ^= set(F)
    return r
def pc(m): return bin(m).count('1')
def subsets(n, k): return [sum(1 << i for i in c) for c in itertools.combinations(range(n), k)]
def rank(rows):
    bas = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in bas: v ^= bas[h]
            else: bas[h] = v; break
    return len(bas)
def gamma2(A):
    A = sorted(A); r = set()
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            if not A[i] & A[j]: r ^= {A[i] | A[j]}
    return r

print("== LB02 upper bound: three balanced sets, one product per pair inside a set")
for n in (8, 9, 10, 11, 12, 13):
    part = [i * 3 // n for i in range(n)]
    sizes = [part.count(s) for s in range(3)]
    Q = {m for m in subsets(n, 4) if random.random() < 0.5}
    groups = {}
    for m in Q:
        vs = [i for i in range(n) if m >> i & 1]
        p = next((1 << a) | (1 << b) for a, b in itertools.combinations(vs, 2) if part[a] == part[b])
        groups.setdefault(p, set()).add(m ^ p)
    tot = add(*[mul({p}, H) for p, H in groups.items()])
    bound = sum(comb(s, 2) for s in sizes)
    print("  n = %2d: %3d products <= %3d = sum C(n_i, 2); multiplies back: %s"
          % (n, len(groups), bound, "OK" if tot == Q and len(groups) <= bound else "FAIL"))

print("== LB02 count: |GL_j(2)| >= 2^(j(j-1)) and #subspaces <= 2^(j(M-j)+j)")
ok = True
for M in range(1, 13):
    for j in range(0, M + 1):
        gl = 1
        for i in range(j): gl *= (2 ** j - 2 ** i)
        num = 1
        for i in range(j): num *= (2 ** M - 2 ** i)
        ok &= gl >= 2 ** (j * (j - 1)) and num // gl <= 2 ** (j * (M - j) + j) and num % gl == 0
print("  M <= 12, all j:", "OK" if ok else "FAIL")
c = (1 - (2 / 3) ** 0.5) / 4
print("  constant (1 - sqrt(2/3))/4 = %.8f (note: 0.04587585); root of c - 2c^2 = 1/24: residual %.2e" % (c, c - 2 * c * c - 1 / 24))

print("== LB03: (1,1,1,1) projection of a product is a sum of six balanced rank-one terms")
blocks = [list(range(0, 2)), list(range(2, 5)), list(range(5, 7)), list(range(7, 10))]
bl = {v: k for k, b in enumerate(blocks) for v in b}
def comp(A, p, q):
    return {m for m in A if sorted(bl[i] for i in range(10) if m >> i & 1) == sorted((p, q))}
okc = True
P2 = subsets(10, 2)
for trial in range(60):
    A = {m for m in P2 if random.random() < 0.5}; B = {m for m in P2 if random.random() < 0.5}
    proj = {m for m in mul(A, B) if sorted(bl[i] for i in range(10) if m >> i & 1) == [0, 1, 2, 3]}
    terms = []
    for p, q in itertools.combinations(range(4), 2):
        r, s = [x for x in range(4) if x not in (p, q)]
        terms.append(mul(comp(A, p, q), comp(B, r, s)))
    okc &= len(terms) == 6 and add(*terms) == proj
print("  60 random products on blocks of sizes 2, 3, 2, 3:", "OK" if okc else "FAIL")

print("== LB03 flattenings")
def contraction_rank(Q, n):
    # matrix Lambda^2 V^* -> Lambda^2 V : pair p -> sum of Q-monomials containing p, with p removed
    P = subsets(n, 2); idx = {p: i for i, p in enumerate(P)}
    rows = []
    for p in P:
        v = 0
        for m in Q:
            if m & p == p: v |= 1 << idx[m ^ p]
        rows.append(v)
    return rank(rows)
for n in (8, 10, 12):
    h = 2 * (n // 4)                      # dim X (even); dim Y = largest even number <= n - h
    A = {(1 << i) | (1 << (i + 1)) for i in range(0, h, 2)}
    B = {(1 << i) | (1 << (i + 1)) for i in range(h, n - 1, 2)}
    dx = 2 * len(A); dy = 2 * len(B)
    r = contraction_rank(mul(A, B), n)
    print("  n = %2d: contraction rank of one product AB (blocks %d, %d) = %d >= %d = dim X dim Y; C(n,2) = %d, ratio %.3f"
          % (n, dx, dy, r, dx * dy, comb(n, 2), comb(n, 2) / r))
okw = True; worst = 0
for n in range(4, 11):
    for k in range(0, n - 3):
        K = subsets(n, k); idx = {m: i for i, m in enumerate(subsets(n, k + 4))}
        rows = [(1 << idx[m | 15]) if not m & 15 else 0 for m in K]
        r = rank(rows)
        okw &= r == comb(n - 4, k)
        worst = max(worst, min(comb(n, k), comb(n, k + 4)) / r)
print("  wedge multiplication by x1x2x3x4, n = 4..10, all k: rank = C(n-4, k): %s; largest ratio min/rank = %.3f (claim <= 16)"
      % ("OK" if okw else "FAIL", worst))
okr = all(min(comb(n, k), comb(n, k + 4)) <= 16 * comb(n - 4, k) for n in range(4, 400) for k in range(0, n - 3))
print("  ratio <= 16 for all 4 <= n < 400, all k:", "OK" if okr else "FAIL")

print("== LB04: pair-colour identity and product count, random rules")
def alt_rank(C, c):
    return rank([sum(C[i][j] << j for j in range(c)) for i in range(c)])
okl = True
for trial in range(40):
    n = random.choice([6, 7, 8, 9]); c = random.choice([2, 3, 4, 5, 6])
    P = subsets(n, 2); col = {p: random.randrange(c) for p in P}
    Ai = [{p for p in P if col[p] == i} for i in range(c)]
    h = [[0] * c for _ in range(c)]
    for i in range(c):
        for j in range(i, c): h[i][j] = h[j][i] = random.randrange(2)
    # definition: parity sum over unordered disjoint pairs of pair monomials, weighted by h of their colours
    Q = set()
    for a, b in itertools.combinations(P, 2):
        if not a & b and h[col[a]][col[b]]: Q ^= {a | b}
    A = add(*[Ai[i] for i in range(c) if h[i][i]])
    C = [[(h[i][j] ^ (h[i][i] & h[j][j])) if i != j else 0 for j in range(c)] for i in range(c)]
    rhs = gamma2(A)
    for i in range(c):
        for j in range(i + 1, c):
            if C[i][j]: rhs ^= mul(Ai[i], Ai[j])
    okl &= rhs == Q
    # alternating normal form of C pushed to the A_i: explicit rank(C)/2 products
    Cm = [row[:] for row in C]; vecs = [set(Ai[i]) for i in range(c)]; prods = []; live = list(range(c))
    # symplectic Gram-Schmidt on the bivector sum_{i<j} C_ij e_i ^ e_j
    while True:
        pr = next(((i, j) for i in live for j in live if i < j and Cm[i][j]), None)
        if pr is None: break
        i, j = pr
        # omega = (e_i + sum_{k} C_jk e_k) ^ (e_j + sum_k C_ik e_k) + rest on live minus {i, j}
        u = set(vecs[i]); v = set(vecs[j])
        rest = [k for k in live if k not in (i, j)]
        for k in rest:
            if Cm[j][k]: u ^= vecs[k]
            if Cm[i][k]: v ^= vecs[k]
        prods.append((u, v))
        for k in rest:
            for l in rest:
                if k != l: Cm[k][l] ^= (Cm[i][k] & Cm[j][l]) ^ (Cm[i][l] & Cm[j][k])
        live = rest
    tot = add(*[mul(u, v) for u, v in prods]) if prods else set()
    want = set()
    for i in range(c):
        for j in range(i + 1, c):
            if C[i][j]: want ^= mul(Ai[i], Ai[j])
    okl &= tot == want and 2 * len(prods) == alt_rank(C, c)
print("  40 random rules: identity Q = gamma_2(A) + sum C_ij A_i A_j and rank(C)/2 explicit products:", "OK" if okl else "FAIL")

print("== XOR and AP families: monomial counts, colour structure, parity of block partitions")
def xor_family(n):
    return {m for m in subsets(n, 4) if eval('^'.join(str(i) for i in range(n) if m >> i & 1)) == 0}
def ap_family(n):
    S = set()
    for a in range(n):
        for d in range(1, n):
            s = {(a + k * d) % n for k in range(4)}
            if len(s) == 4: S.add(sum(1 << i for i in s))
    return S
print("  monomials XOR n = 7, 8, 9, 10:", [len(xor_family(n)) for n in (7, 8, 9, 10)], "(table: 7, 14, 14, 18)")
print("  monomials AP  n = 7, 8, 9, 10:", [len(ap_family(n)) for n in (7, 8, 9, 10)], "(table: 21, 18, 27, 30)")
for n in (8, 16):
    P = subsets(n, 2)
    cls = {}
    for p in P:
        a, b = [i for i in range(n) if p >> i & 1]
        cls.setdefault(a ^ b, set()).add(p)
    print("  n = %2d: Q_xor = sum_i gamma_2(A_i) over %d colours: %s" % (n, len(cls), "OK" if add(*[gamma2(A) for A in cls.values()]) == xor_family(n) else "FAIL"))
def count_partitions(blocks, n):
    full = (1 << n) - 1
    by_low = {}
    for b in blocks: by_low.setdefault(b & -b, []).append(b)
    def rec(used):
        if used == full: return 1
        free = full ^ used; low = free & -free
        return sum(rec(used | b) for b in by_low.get(low, []) if not b & used)
    return rec(0)
for n in (4, 8, 16):
    cx = count_partitions(xor_family(n), n); ca = count_partitions(ap_family(n), n)
    print("  n = %2d: partitions into XOR-zero 4-sets: %d (%s); into AP 4-sets: %d (%s)  [claim: both odd, so h_gamma = n/4]"
          % (n, cx, "odd" if cx & 1 else "EVEN", ca, "odd" if ca & 1 else "EVEN"))
for h in range(2, 12):
    assert ((2 ** h - 1) * (2 ** (h - 1) - 1)) % 3 == 0 and ((2 ** h - 1) * (2 ** (h - 1) - 1) // 3) % 2 == 1
print("  (2^h - 1)(2^(h-1) - 1)/3 is an odd integer for h = 2..11: OK")
# not a power of two: what the parity argument does NOT cover
for n in (12,):
    ca = count_partitions(ap_family(n), n)
    print("  n = 12 (not claimed in the note): partitions into AP 4-sets: %d (%s)" % (ca, "odd" if ca & 1 else "even"))

print("== XOR family, high-bit recursion (the O(n log n) remark): Q(n) = Q_L + Q_H + sum_c A^L_c A^H_c")
for n in (8, 16, 32):
    half = n // 2
    QL = xor_family(half); QH = {m << half for m in QL}
    cross = set()
    for c in range(1, half):
        AL = {(1 << a) | (1 << (a ^ c)) for a in range(half) if a < a ^ c}
        AH = {p << half for p in AL}
        cross ^= mul(AL, AH)
    print("  n = %2d: identity %s; products: sigma(n) <= 2 sigma(n/2) + n/2 - 1" % (n, "OK" if add(QL, QH, cross) == xor_family(n) else "FAIL"))
