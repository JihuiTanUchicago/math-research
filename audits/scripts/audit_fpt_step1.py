#!/usr/bin/env python3
"""Second AI audit: check of proofs/FPT_STEP1_CLUSTERING.md, Proposition 1 and
the residual identity of Proposition 2, on random instances.  2-forms are
frozensets of 2-bit masks.  Weak test by nature: with t=1 the threshold 8t=8
is nontrivial only for n well above 8; t=2 (threshold 16) needs n>=18."""
import random, itertools
rnd = random.Random(314)
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0: R ^= {a | b}
    return frozenset(R)
def iota_i(i, P): return frozenset(m ^ (1 << i) for m in P if m >> i & 1)
def rank2(F, n):
    rows = [0] * n
    for m in F:
        i = m.bit_length() - 1; j = (m ^ (1 << i)).bit_length() - 1
        rows[i] ^= 1 << j; rows[j] ^= 1 << i
    r = 0
    for bit in range(n):
        piv = next((k for k in range(r, n) if rows[k] >> bit & 1), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for k in range(n):
            if k != r and rows[k] >> bit & 1: rows[k] ^= rows[r]
        r += 1
    return r
def span(vs):
    S = {frozenset()}
    for v in vs: S |= {s ^ v for s in S}
    return S
def run(n, t, dens):
    two = [(1 << a) | (1 << b) for a in range(n) for b in range(a)]
    AB = [(frozenset(m for m in two if rnd.random() < dens),
           frozenset(m for m in two if rnd.random() < dens)) for _ in range(t)]
    Q = frozenset()
    for A, B in AB: Q ^= mul(A, B)
    pairs = [(a, b) for a in range(n) for b in range(a)]
    c = {}; L = {}
    for (a, b) in pairs:
        c[a, b] = iota_i(b, iota_i(a, Q))
        l = frozenset(); bit = (1 << a) | (1 << b)
        for A, B in AB:
            if bit in A: l ^= B
            if bit in B: l ^= A
        L[a, b] = l
        assert rank2(c[a, b] ^ l, n) <= 4 * t
    U = span([x for AB_ in AB for x in AB_])
    assert all(L[p] in U for p in pairs)
    centers = []
    for p in pairs:
        if all(rank2(c[p] ^ c[q], n) > 8 * t for q in centers): centers.append(p)
    assert len({L[p] for p in centers}) == len(centers) <= 2 ** (2 * t)      # item 1
    for p in pairs:                                                          # item 2
        assert any(rank2(c[p] ^ c[q], n) <= 8 * t for q in centers)
    # item 3: greedy basis of span{L_p}, attach centers
    basis = []; S = {frozenset()}
    for p in pairs:
        if L[p] not in S: basis.append(p); S |= {s ^ L[p] for s in S}
    supp = S
    for p in basis:
        q = next(q for q in centers if rank2(c[p] ^ c[q], n) <= 8 * t)
        assert rank2(L[p] ^ c[q], n) <= 12 * t
    # support of the lift = span of L_p; lift lies in Lambda^2(support):
    # Q = sum_{j<k} G_jk u_j u_k for some alternating G (brute force, m<=4)
    m = len(basis); us = [L[p] for p in basis]; found = False
    idx = list(itertools.combinations(range(m), 2))
    for bits in range(1 << len(idx)):
        T = frozenset()
        for k, (i, j) in enumerate(idx):
            if bits >> k & 1: T ^= mul(us[i], us[j])
        if T == Q: found = True; break
    assert found
    return len(centers), m
for (n, t, dens, reps) in [(12, 1, .5, 20), (16, 1, .5, 10), (16, 1, .15, 10), (20, 2, .4, 3)]:
    out = [run(n, t, dens) for _ in range(reps)]
    print("n=%d t=%d dens=%.2f: %d instances OK; (centers, dim U) seen: %s"
          % (n, t, dens, reps, sorted(set(out))))
print("ALL CHECKS PASSED")
