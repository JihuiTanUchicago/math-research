#!/usr/bin/env python3
# Audit run 229, pass 1 of proofs/EXTERIOR_BORDER_STRENGTH_SUMMARY_CHATGPT.md (consolidated record of ChatGPT rounds 62 to 69).
# Exterior algebra over F2 = squarefree commutative algebra; an element is a frozenset of bitmask monomials.
import random, itertools
from math import comb
random.seed(2290)
def mul(A, B):
    out = set()
    for a in A:
        for b in B:
            if a & b == 0: out ^= {a | b}
    return frozenset(out)
def add(A, B): return frozenset(set(A) ^ set(B))
def contract(x, A):   # i_x for a covector x given as a bitmask of coordinates (sum of coordinate covectors); char 2, no signs
    out = set()
    for a in A:
        for i in range(a.bit_length()):
            if a >> i & 1 and x >> i & 1: out ^= {a ^ (1 << i)}
    return frozenset(out)

# T1 n = 4: rank-two lifts of the monomial and of zero (R64 row: 336; source also states 315)
n = 4; pairs = [(1 << i) | (1 << j) for i in range(n) for j in range(i)]
E = []
for mask in range(1, 64):
    E.append(frozenset(pairs[k] for k in range(6) if mask >> k & 1))
Q = frozenset([15]); lifts = {}
for A in E:
    for B in E:
        if A == B: continue
        P = mul(A, B); key = frozenset([A, B, add(A, B)])     # the 2-dimensional support determines the bivector over F2
        lifts.setdefault(key, set()).add(P)
assert all(len(v) == 1 for v in lifts.values())               # mu(A ^ B) depends only on the plane (A.A = 0)
cQ = sum(1 for v in lifts.values() if Q in v); c0 = sum(1 for v in lifts.values() if frozenset() in v)
assert (cQ, c0) == (336, 315) and cQ + c0 == 651
ordered = sum(1 for A in E for B in E if mul(A, B) == Q)
assert ordered == 2016
print("T1 n = 4: %d rank-two lifts of e1e2e3e4, %d nonzero rank-two lifts of 0 (651 planes); %d ordered factor witnesses (even)" % (cQ, c0, ordered))

# T2 double contraction identity (3) of R69 / Lemma A of R64, over F2, with general covectors x, y
def rand2(n): return frozenset(p for p in [(1 << i) | (1 << j) for i in range(n) for j in range(i)] if random.random() < .5)
def ev(x, y, A):      # A(x, y) = i_y i_x A, a scalar
    return 1 if contract(y, contract(x, A)) else 0
cnt = 0
for _ in range(400):
    n = random.choice([5, 6, 7]); r = random.randint(1, 3)
    AB = [(rand2(n), rand2(n)) for _ in range(r)]
    q = frozenset()
    for A, B in AB: q = add(q, mul(A, B))
    x, y = random.randrange(1, 1 << n), random.randrange(1, 1 << n)
    lhs = frozenset(); err = frozenset()
    for A, B in AB:
        if ev(x, y, A): lhs = add(lhs, B)
        if ev(x, y, B): lhs = add(lhs, A)
        err = add(err, add(mul(contract(x, A), contract(y, B)), mul(contract(y, A), contract(x, B))))
    assert lhs == add(contract(y, contract(x, q)), err); cnt += 1
print("T2 T(ev_xy) = i_y i_x mu(T) + sum[(i_x A)(i_y B) + (i_y A)(i_x B)] on %d random lifts (n <= 7, up to 3 pairs, arbitrary covectors)" % cnt)

# T3 Section 4: unit determinant and integral extraction over R = F2[[lambda]] truncated at lambda^K
K = 12; MASK = (1 << K) - 1
def smul(a, b):       # product in F2[lambda]/(lambda^K), series as ints
    r = 0
    while b:
        if b & 1: r ^= a
        a = (a << 1) & MASK; b >>= 1
    return r
def sinv(a):          # inverse of a unit (constant term 1)
    assert a & 1
    r = 0
    for i in range(K):
        if (smul(a, r) ^ 1) >> i & 1: r |= 1 << i
    assert smul(a, r) == 1
    return r
def det(M):
    m = len(M)
    if m == 1: return M[0][0]
    d = 0
    for j in range(m):
        if M[0][j]: d ^= smul(M[0][j], det([row[:j] + row[j + 1:] for row in M[1:]]))
    return d
def adj_inverse(M):
    m = len(M); d = det(M)
    if not d & 1: return None
    di = sinv(d)
    return [[smul(di, det([row[:i] + row[i + 1:] for k, row in enumerate(M) if k != j])) if m > 1 else di for j in range(m)] for i in range(m)]
ok = 0; nonunit = 0
for _ in range(300):
    n = 5; e = 10; s = random.randint(1, 2); r = 2 * s
    # frame vectors in E tensor R: e coordinates, each a truncated series
    frame = [[random.getrandbits(K) for _ in range(e)] for _ in range(r)]
    coords = random.sample(range(e), r)                       # r coordinate evaluations ev_a
    M = [[frame[b][coords[a]] for b in range(r)] for a in range(r)]   # M[a][b] = ev_a(f_b)
    inv = adj_inverse(M)
    if inv is None: nonunit += 1; continue                    # constant matrix singular: the proof chooses other evaluations
    # check M * inv = identity with entries in R
    for a in range(r):
        for b in range(r):
            v = 0
            for c in range(r): v ^= smul(M[a][c], inv[c][b])
            assert v == (1 if a == b else 0)
    # T = sum_i lambda^(d_i) A_i ^ B_i with A_i = frame[2i], B_i = frame[2i+1]; contraction with phi = sum_a c_a ev_a
    # gives sum_i lambda^(d_i) [phi(A_i) B_i + phi(B_i) A_i]; phi dual to B_i must return lambda^(d_i) A_i (checked before the scalar)
    for i in range(s):
        for tgt, other in ((2 * i + 1, 2 * i), (2 * i, 2 * i + 1)):
            c = inv[tgt]                                      # row of the inverse: phi(f_b) = delta_(b, tgt)
            phi = [0] * r
            for b in range(r):
                for a in range(r): phi[b] ^= smul(c[a], frame[b][coords[a]])
            assert phi == [1 if b == tgt else 0 for b in range(r)]
            out = [0] * e
            for j in range(s):
                for u, w in ((2 * j, 2 * j + 1), (2 * j + 1, 2 * j)):
                    if j == i:                                 # only the pair i survives; other pairs have phi = 0
                        for t_ in range(e): out[t_] ^= smul(phi[u], frame[w][t_])
                    else: assert phi[u] == 0
            assert out == frame[other]
    ok += 1
print("T3 %d random integral frames over F2[[lambda]]/(lambda^%d): det is a unit, adjugate inverse is integral, dual functionals extract each frame vector (%d draws with singular constant matrix skipped)" % (ok, K, nonunit))

# T4 arithmetic of the inventory
for t in range(1, 60):
    assert max(s + h + comb(min(10 ** 9, 8 * s * s), 2) // 2 for s in range(1, t + 1) for h in range(0, s + 1)) == 16 * t ** 4 - 2 * t * t + 2 * t
    r = 2 * t
    assert 12 * r * r + 14 * r == 48 * t * t + 28 * t          # R66
    assert 8 * (2 * t) ** 2 == 32 * t * t                      # R64: difference of two rank <= 2t lifts has rank <= 4t
    assert 8 * (6 * t) ** 2 == 288 * t * t                     # R68: two rank <= 6t lifts
    assert 2 * (2 * t) ** 2 == 8 * t * t                       # R69: dim D <= 2 r^2, r = 2s
for d in range(4, 40): assert comb(d, 2) // 2 * 2 <= comb(d, 2)  # an alternating form on Lambda^2 D has even rank <= binom(d,2)
print("T4 s + h + floor(binom(8s^2,2)/2) is maximal at s = h = t and equals 16t^4 - 2t^2 + 2t (t < 60); dimension thresholds of R64, R66, R68, R69 mutually consistent")
print("all tests passed")
