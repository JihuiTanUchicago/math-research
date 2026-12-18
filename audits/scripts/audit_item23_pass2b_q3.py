#!/usr/bin/env python3
"""Audit run 274, pass 2 of proofs/Q3_CASE_54.md and proofs/Q3_STRENGTH_STATUS.md.
Exterior algebra over F_2 = squarefree commutative algebra; a form is a set of
bitmask monomials.  Standard library only.  Run: python3 audit_item23_pass2b_q3.py

Test A (Q3_CASE_54 section 2, the step "by Theorem M its third divided power
vanishes"): for quadrics F, G, F', G' on 9 variables with FG + F'G' = 0 and
arbitrary linear forms a, b, a', b', the cubic T' = aG + bF + a'G' + b'F'
satisfies gamma_3(T') = 0.  Kernel lifts are produced by linear algebra
(F, F' sparse random, (G, G') a random solution of FG + F'G' = 0).
Control: (G, G') random, not in the kernel.

Test B (the seven equations of section 2 on the true data of Q_3):
gamma_3(T(c)) for the 7 nonzero c, recomputed with a different routine than
pass 1 (recursive exact cover).

Test C (Q3_STRENGTH_STATUS, correction section): D_t = t(2N - 2t - 1) compared
with the exact number of alternating N x N matrices of rank 2t over F_2 for
small N (log2 of the count lies within 1 of D_t ... reported), and the values
375, 492, 605, 309, 170, 249.
"""
import random, itertools
from math import log2
random.seed(274)
NV = 9
FULL = (1 << NV) - 1
PAIRS = [m for m in range(1 << NV) if bin(m).count('1') == 2]
QIDX = {m: i for i, m in enumerate(m for m in range(1 << NV) if bin(m).count('1') == 4)}

def mul(A, B):
    r = set()
    for x in A:
        for y in B:
            if not x & y:
                r ^= {x | y}
    return r

def gamma3_top(T):
    """parity of the number of unordered triples of monomials of T partitioning the 9 variables"""
    T = set(T); cnt = 0
    for m1 in T:
        if not m1 & 1: continue
        rest = FULL ^ m1
        low = rest & -rest
        for m2 in T:
            if m2 & low and not m2 & m1 and (rest ^ m2) in T:
                cnt += 1
    return cnt & 1

def rand_lin():
    return {1 << i for i in range(NV) if random.random() < 0.5}

def vec(Q):
    v = 0
    for m in Q: v |= 1 << QIDX[m]
    return v

def kernel_GG(F, Fp):
    """basis of {(G, G') : FG + F'G' = 0}, as pairs of sets"""
    cols = []
    for i, p in enumerate(PAIRS):
        cols.append((vec(mul(F, {p})), 1 << i))
    for i, p in enumerate(PAIRS):
        cols.append((vec(mul(Fp, {p})), 1 << (36 + i)))
    piv = {}; ker = []
    for v, c in cols:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h][0]; c ^= piv[h][1]
            else:
                piv[h] = (v, c); break
        if not v: ker.append(c)
    return ker

def unpack(c):
    G = {PAIRS[i] for i in range(36) if c >> i & 1}
    Gp = {PAIRS[i] for i in range(36) if c >> (36 + i) & 1}
    return G, Gp

def lift_rank(F, G, Fp, Gp):
    # rank of span as a quick nondegeneracy indicator: dim <F, G, F', G'>
    vs = []
    for X in (F, G, Fp, Gp):
        v = 0
        for m in X: v |= 1 << PAIRS.index(m)
        vs.append(v)
    bas = []
    for v in vs:
        for b in bas: v = min(v, v ^ b)
        if v: bas.append(v)
    return len(bas)

print("== Test A: gamma_3(aG + bF + a'G' + b'F') = 0 on kernel lifts FG + F'G' = 0")
tot = bad = dim4 = 0; kdims = []
for trial in range(250):
    F = set(random.sample(PAIRS, random.choice([1, 2, 3])))
    Fp = set(random.sample(PAIRS, random.choice([1, 2, 3])))
    ker = kernel_GG(F, Fp)
    kdims.append(len(ker))
    for rep in range(4):
        c = 0
        for k in ker:
            if random.random() < 0.5: c ^= k
        G, Gp = unpack(c)
        assert mul(F, G) ^ mul(Fp, Gp) == set()
        d = lift_rank(F, G, Fp, Gp)
        if d == 4: dim4 += 1
        for rep2 in range(4):
            T = mul(rand_lin(), G) ^ mul(rand_lin(), F) ^ mul(rand_lin(), Gp) ^ mul(rand_lin(), Fp)
            tot += 1; bad += gamma3_top(T)
print("  kernel dimension of (G, G') between %d and %d; samples with dim <F,G,F',G'> = 4: %d of 1000"
      % (min(kdims), max(kdims), dim4))
print("  gamma_3 nonzero in %d of %d cubics (claim: 0)" % (bad, tot))
ctl = nz = 0
for trial in range(400):
    F = set(random.sample(PAIRS, 3)); Fp = set(random.sample(PAIRS, 3))
    G = set(random.sample(PAIRS, 12)); Gp = set(random.sample(PAIRS, 12))
    if mul(F, G) ^ mul(Fp, Gp) == set(): continue
    T = mul(rand_lin(), G) ^ mul(rand_lin(), F) ^ mul(rand_lin(), Gp) ^ mul(rand_lin(), Fp)
    ctl += 1; nz += gamma3_top(T)
print("  control (FG + F'G' != 0): gamma_3 nonzero in %d of %d cubics" % (nz, ctl))

print("== Test B: gamma_3(T(c)) on the data of Q_3, variables y_b = b, z_k = 3 + k, w_j = 6 + j")
def Tc(c):
    T = set()
    for a in range(3):
        if c[a]:
            for b in range(3):
                T ^= {(1 << b) | (1 << (3 + (a + b) % 3)) | (1 << (6 + (a + 2 * b) % 3))}
    return T
res = {}
for c in itertools.product((0, 1), repeat=3):
    if any(c): res[c] = gamma3_top(Tc(c))
for c in sorted(res, key=lambda c: (sum(c), c)):
    print("  c = %d%d%d: gamma_3(T(c)) = %s" % (c + ("top form" if res[c] else "0",)))
print("  inhomogeneous equations: %d of 7 (original text: three; auditor correction of 2026-12-04: four)" % sum(res.values()))

print("== Test C: D_t = t(2N - 2t - 1) against exact counts of alternating matrices of rank 2t")
def count_alt(N, t, q=2):
    # number of alternating N x N matrices of rank 2t over F_q
    num = 1
    for i in range(2 * t): num *= (q ** (N - i) - 1)
    den = 1
    for i in range(1, t + 1): den *= (q ** (2 * i) - 1)
    return q ** (t * (t - 1)) * num // den
def brute(N):
    cnt = {}
    prs = [(i, j) for i in range(N) for j in range(i + 1, N)]
    for bits in range(1 << len(prs)):
        rows = [0] * N
        for k, (i, j) in enumerate(prs):
            if bits >> k & 1: rows[i] |= 1 << j; rows[j] |= 1 << i
        bas = []
        for v in rows:
            for b in bas: v = min(v, v ^ b)
            if v: bas.append(v)
        cnt[len(bas)] = cnt.get(len(bas), 0) + 1
    return cnt
for N in (4, 5):
    b = brute(N)
    ok = all(b.get(2 * t, 0) == count_alt(N, t) for t in range(0, N // 2 + 1)) and sum(b.values()) == 2 ** (N * (N - 1) // 2)
    print("  N = %d: count formula against brute force over all alternating matrices: %s" % (N, "OK" if ok else "MISMATCH"))
for N, t, claim in ((66, 3, 375), (66, 4, 492), (66, 5, 605), (55, 3, 309), (45, 2, 170), (45, 3, 249)):
    D = t * (2 * N - 2 * t - 1)
    print("  N = %d, t = %d: D_t = %d (note: %d) %s; log2(#rank exactly %d) = %.3f" %
          (N, t, D, claim, "OK" if D == claim else "MISMATCH", 2 * t, log2(count_alt(N, t))))
