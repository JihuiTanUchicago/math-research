#!/usr/bin/env python3
"""Second AI audit, items 20 and 21.
(a) FPT_REFEREE_NOTES.md point 1: for a decomposition with DEPENDENT factors,
    the lift H has even rank m <= 2t, and the L_p = H(phi_p) span exactly the
    support of H.  Also an example with Q = 0 and H != 0.
(b) papers/paper_I.tex, last section (R018): the span U of the triple
    contractions of Q is contained in every W with Q in Lambda^4 W, and
    Q lies in Lambda^4 U.
Forms are frozensets of bitmask monomials (exterior algebra over F_2)."""
import random, itertools
rnd = random.Random(2021)
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0: R ^= {a | b}
    return frozenset(R)
def rank_vecs(vs):
    """rank over F_2 of a list of frozensets of monomials"""
    piv = {}
    for v in vs:
        v = set(v)
        while v:
            m = max(v)
            if m in piv: v ^= piv[m]
            else: piv[m] = v; break
    return len(piv)
def in_span(v, vs): return rank_vecs(list(vs) + [v]) == rank_vecs(list(vs))
def rank_mat(rows):
    rows = list(rows); r = 0
    for bit in range(max([x.bit_length() for x in rows] + [0])):
        p = next((k for k in range(r, len(rows)) if rows[k] >> bit & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for k in range(len(rows)):
            if k != r and rows[k] >> bit & 1: rows[k] ^= rows[r]
        r += 1
    return r
def test_a(n, k, t, trials):
    two = [(1 << a) | (1 << b) for a in range(n) for b in range(a)]
    worst = 0
    for _ in range(trials):
        f = [frozenset(m for m in two if rnd.random() < .5) for _ in range(k)]
        if rank_vecs(f) < k: continue
        # factors = random combinations of only k < 2t independent forms
        co = [(rnd.randrange(1 << k), rnd.randrange(1 << k)) for _ in range(t)]
        def comb(c):
            s = frozenset()
            for i in range(k):
                if c >> i & 1: s ^= f[i]
            return s
        AB = [(comb(a), comb(b)) for a, b in co]
        # matrix of H in the basis f: sum a b^T + b a^T
        Hm = [0] * k
        for a, b in co:
            for i in range(k):
                if a >> i & 1: Hm[i] ^= b
                if b >> i & 1: Hm[i] ^= a
        m = rank_mat(Hm)
        assert m % 2 == 0 and m <= 2 * t
        support = [comb(r) for r in Hm]            # image of H
        assert rank_vecs(support) == m
        Ls = []
        for p in two:
            l = frozenset()
            for A, B in AB:
                if p in A: l ^= B
                if p in B: l ^= A
            Ls.append(l)
        assert rank_vecs(Ls) == m and rank_vecs(Ls + support) == m
        worst = max(worst, 2 * t - m)
    print(f"(a) n={n}, {k} independent forms, t={t}: {trials} decompositions with dependent factors, rank H even, <= 2t, span of L_p = support of H; largest defect 2t - m = {worst}")
test_a(6, 3, 4, 300); test_a(7, 5, 4, 300)
# Q = 0 with H != 0
A = frozenset({0b011}); B = frozenset({0b101})
assert mul(A, B) == frozenset(); print("(a) example x1x2 . x1x3 = 0 with lift of rank 2: Q = 0 does not force H = 0 (only the converse holds)")

def lin(v, n): return frozenset(1 << i for i in range(n) if v >> i & 1)
def iota(i, P): return frozenset(m ^ (1 << i) for m in P if m >> i & 1)
def test_b(n, d, trials):
    for _ in range(trials):
        while True:
            W = [rnd.randrange(1, 1 << n) for _ in range(d)]
            if rank_mat(W) == d: break
        Q = frozenset()
        for c in itertools.combinations(range(d), 4):
            if rnd.random() < .5:
                P = frozenset({0})
                for i in c: P = mul(P, lin(W[i], n))
                Q ^= P
        U = []
        for a, b, c in itertools.combinations(range(n), 3):
            v = iota(c, iota(b, iota(a, Q)))
            U.append(sum(v))                       # vector as bitmask
        r = rank_mat(U)
        assert rank_mat(U + W) == d                # U inside W
        # basis of U, then Q in Lambda^4 U
        basis = []
        for u in U:
            if rank_mat(basis + [u]) > len(basis): basis.append(u)
        gens = []
        for c in itertools.combinations(range(r), 4):
            P = frozenset({0})
            for i in c: P = mul(P, lin(basis[i], n))
            gens.append(P)
        assert in_span(Q, gens) if Q else r == 0
    print(f"(b) n={n}, Q random in Lambda^4 of a random {d}-space W: {trials} cases, span of triple contractions inside W and Q in Lambda^4 of that span")
test_b(8, 5, 200); test_b(9, 6, 200); test_b(8, 7, 60)
