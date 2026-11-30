#!/usr/bin/env python3
"""Second AI audit: numerical checks for proofs/DIVIDED_POWER_BOUND.md and
proofs/BASIC_IDENTITIES.md.  Elements of the exterior algebra over F2 are
frozensets of bitmask monomials.  Standard library only.  Seeded."""
import random, itertools, math
rnd = random.Random(20261130)

def add(P, Q): return P ^ Q
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0: R ^= {a | b}
    return frozenset(R)
def rand_elt(n, degs, p=0.5):
    return frozenset(m for m in range(1, 1 << n)
                     if bin(m).count('1') in degs and rnd.random() < p)
def gammas(Q, jmax):
    """gamma_j from the definition (pairwise disjoint j-subsets of M(Q))."""
    out = [frozenset([0])]
    cur = {(): 1}
    # dynamic: dict union-mask -> parity, by processing monomials in order
    layers = [dict() for _ in range(jmax + 1)]
    layers[0][0] = 1
    for m in sorted(Q):
        for j in range(jmax - 1, -1, -1):
            for u, c in list(layers[j].items()):
                if c and u & m == 0:
                    layers[j + 1][u | m] = layers[j + 1].get(u | m, 0) ^ 1
    return [frozenset(u for u, c in L.items() if c) for L in layers]
def gammas_brute(Q, jmax):
    out = []
    for j in range(jmax + 1):
        R = set()
        for J in itertools.combinations(sorted(Q), j):
            u = 0; ok = True
            for m in J:
                if u & m: ok = False; break
                u |= m
            if ok: R ^= {u}
        out.append(frozenset(R))
    return out
def iota(x, P):          # x = bitmask of the covector in the dual basis
    R = set()
    for m in P:
        b = m & x
        while b:
            i = b & -b; R ^= {m ^ i}; b ^= i
    return frozenset(R)
def rank2(F, n):         # rank of a 2-form = dim span {iota_u F}
    rows = []
    for i in range(n):
        v = 0
        for m in iota(1 << i, F): v |= m
        # iota gives a set of degree-1 monomials; encode as bitmask vector
        v = 0
        for m in iota(1 << i, F): v ^= m
        rows.append(v)
    r = 0
    for bit in range(n):
        piv = next((k for k in range(r, n) if rows[k] >> bit & 1), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for k in range(n):
            if k != r and rows[k] >> bit & 1: rows[k] ^= rows[r]
        r += 1
    return r
def rand_gl(n):
    while True:
        M = [rnd.randrange(1, 1 << n) for _ in range(n)]
        rows = M[:]; r = 0
        for bit in range(n):
            piv = next((k for k in range(r, n) if rows[k] >> bit & 1), None)
            if piv is None: break
            rows[r], rows[piv] = rows[piv], rows[r]
            for k in range(n):
                if k != r and rows[k] >> bit & 1: rows[k] ^= rows[r]
            r += 1
        if r == n: return M
def apply_g(M, P, n):    # algebra map z_i -> M[i] (a vector as bitmask)
    R = frozenset()
    for m in P:
        t = frozenset([0])
        for i in range(n):
            if m >> i & 1:
                t = mul(t, frozenset(1 << k for k in range(n) if M[i] >> k & 1))
        R = R ^ t
    return R

# T0: gammas DP agrees with brute force definition
for _ in range(200):
    n = rnd.randint(2, 6); Q = rand_elt(n, range(1, n + 1), 0.25)
    assert gammas(Q, 4) == gammas_brute(Q, 4)
print("T0 gamma DP == brute-force definition: 200 cases OK")

# T1: P^2 = 0 on E^+, Lemma 2 (additivity), all degrees, linear parts allowed
c = 0
for _ in range(400):
    n = rnd.randint(2, 7)
    P = rand_elt(n, range(1, n + 1), 0.2); Q = rand_elt(n, range(1, n + 1), 0.2)
    assert mul(P, P) == frozenset()
    gP, gQ, gS = gammas(P, 5), gammas(Q, 5), gammas(P ^ Q, 5)
    for j in range(6):
        s = frozenset()
        for i in range(j + 1): s = s ^ mul(gP[i], gQ[j - i])
        assert s == gS[j]
    c += 1
print("T1 P^2=0 and Lemma 2: %d cases OK" % c)

# T2: Lemma 3 gamma_j(AB)=0, j>=2, arbitrary A,B in E^+ (incl. linear parts)
for _ in range(400):
    n = rnd.randint(2, 8)
    A = rand_elt(n, range(1, n + 1), 0.15); B = rand_elt(n, range(1, n + 1), 0.15)
    g = gammas(mul(A, B), 5)
    assert all(g[j] == frozenset() for j in range(2, 6)) and g[1] == mul(A, B)
print("T2 Lemma 3: 400 cases OK")

# T3: Theorem R010 and Remark 2 (top coefficient), quadratic and mixed factors
nz = 0
for _ in range(300):
    n = rnd.randint(4, 10); t = rnd.randint(1, 3)
    degs = [2] if rnd.random() < 0.6 else [1, 2, 3]
    Q = frozenset(); prod = frozenset([0])
    for _ in range(t):
        A = rand_elt(n, degs, 0.2); B = rand_elt(n, degs, 0.2)
        Q = Q ^ mul(A, B); prod = mul(prod, mul(A, B))
    g = gammas(Q, t + 3)
    assert all(g[j] == frozenset() for j in range(t + 1, t + 4))
    assert g[t] == prod
    nz += g[t] != frozenset()
print("T3 R010 vanishing and top coefficient: 300 cases OK (%d with gamma_t != 0)" % nz)

# T4: Lemma A1 (Leibniz), arbitrary elements incl. constants
for _ in range(500):
    n = rnd.randint(1, 7)
    P = frozenset(m for m in range(1 << n) if rnd.random() < 0.3)
    Q = frozenset(m for m in range(1 << n) if rnd.random() < 0.3)
    x = rnd.randrange(1 << n)
    assert iota(x, mul(P, Q)) == mul(iota(x, P), Q) ^ mul(P, iota(x, Q))
print("T4 Leibniz: 500 cases OK")
# single-overlap case of the proof: both terms equal x(z_k) m_{S u T}
S, T, x = 0b0111, 0b1100, 0b0100
assert mul(iota(x, frozenset([S])), frozenset([T])) == frozenset([S | T])
assert mul(frozenset([S]), iota(x, frozenset([T]))) == frozenset([S | T])
print("T4b overlap case: each term is m_{S u T} (not m_{(S u T) minus k})")

# T5: contraction is basis independent: iota_x(g P) = g(iota_{g^T x} P)
for _ in range(100):
    n = rnd.randint(2, 5); M = rand_gl(n)
    P = rand_elt(n, range(1, n + 1), 0.3); x = rnd.randrange(1 << n)
    # (g^T x)(z_i) = x(g z_i) = parity(x & M[i])
    xt = sum((bin(x & M[i]).count('1') & 1) << i for i in range(n))
    assert iota(x, apply_g(M, P, n)) == apply_g(M, iota(xt, P), n)
print("T5 contraction commutes with base change: 100 cases OK")

# T6: Theorem A2 (R001): identity and rank E <= 4t
mx = 0
for _ in range(300):
    n = rnd.randint(4, 10); t = rnd.randint(1, 3)
    AB = [(rand_elt(n, [2], 0.4), rand_elt(n, [2], 0.4)) for _ in range(t)]
    Q = frozenset()
    for A, B in AB: Q = Q ^ mul(A, B)
    x = rnd.randrange(1, 1 << n); y = rnd.randrange(1, 1 << n)
    L = frozenset(); E = frozenset()
    for A, B in AB:
        if iota(y, iota(x, A)): L = L ^ B
        if iota(y, iota(x, B)): L = L ^ A
        E = E ^ mul(iota(x, A), iota(y, B)) ^ mul(iota(y, A), iota(x, B))
    assert iota(y, iota(x, Q)) == L ^ E
    r = rank2(E, n); assert r <= 4 * t; mx = max(mx, r / (4 * t))
print("T6 R001 identity and rank bound: 300 cases OK (max rank E / 4t = %.2f)" % mx)

# T7: Lemma B1: Gamma(gQ) = g Gamma(Q) on E^{>=2}; fails with linear part
for _ in range(120):
    n = rnd.randint(3, 6); M = rand_gl(n)
    Q = rand_elt(n, range(2, n + 1), 0.25)
    g1 = gammas(apply_g(M, Q, n), 3); g0 = gammas(Q, 3)
    assert all(g1[j] == apply_g(M, g0[j], n) for j in range(4))
M = [0b11, 0b10]  # z1 -> z1+z2, z2 -> z2
assert gammas(apply_g(M, frozenset([1]), 2), 2)[2] == frozenset([3])
print("T7 Lemma B1: 120 cases OK; warning example confirmed")

# T8: Theorem B2: gamma_j(gamma_2(A)) formula, and the upper-bound recursion
for r in range(0, 9):
    p = [frozenset([3 << (2 * i)]) for i in range(r)]
    A = frozenset(m for q in p for m in q)
    Q = gammas(A, 2)[2]
    assert Q == frozenset((3 << 2*i) | (3 << 2*j) for i in range(r) for j in range(i))
    g = gammas(Q, r // 2 + 2)
    for j in range(r // 2 + 3):
        want = frozenset(sum(3 << 2*i for i in I) for I in itertools.combinations(range(r), 2 * j))
        assert g[j] == want
    h = max(j for j in range(len(g)) if g[j])
    # explicit decomposition by the recursion
    dec = frozenset(); k = 0; cnt = 0
    while r - k >= 2:
        R = frozenset(m for q in p[k + 2:] for m in q)
        dec = dec ^ mul(p[k] ^ R, p[k + 1] ^ R); k += 2; cnt += 1
    assert dec == Q and cnt == r // 2 == h
    print("T8 r=%d: h_gamma=%d, explicit decomposition with %d products OK" % (r, h, cnt))
# T8b: same after a random change of basis (rank 2r general A), n<=8
for _ in range(40):
    r = rnd.randint(1, 4); n = 2 * r + rnd.randint(0, 8 - 2 * r if r < 4 else 0); n = min(n, 8)
    M = rand_gl(n)
    A0 = frozenset(3 << 2 * i for i in range(r)); A = apply_g(M, A0, n)
    assert rank2(A, n) == 2 * r
    Q = gammas(A, 2)[2]
    assert Q == apply_g(M, gammas(A0, 2)[2], n)
    g = gammas(Q, r // 2 + 1)
    assert (g[r // 2] != frozenset() or r // 2 == 0) and g[r // 2 + 1] == frozenset()
print("T8b random bases: 40 cases OK")
print("ALL CHECKS PASSED")
