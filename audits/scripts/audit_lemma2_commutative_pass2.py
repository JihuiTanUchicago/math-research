#!/usr/bin/env python3
"""Auditor (run 311, pass 2 of row 26c-18b). Lemma 2 of R007 in the polynomial ring, as used in step 2 of
R081 (round 468 of proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md): H_1..H_d independent quadratic forms over F
(char != 2), every nonzero combination of rank > 2d; then sum_j H_j w_j = 0 with linear forms w_j forces w = 0.
The proof gives more: a nontrivial syzygy forces a nonzero combination of rank <= 2(d - 1).
Test over F_p: a syzygy exists iff the d*n cubics H_j x_i are linearly dependent. Random d-tuples in n
variables are classified by the minimum rank m of the nonzero combinations; the lemma predicts: dependent
only if m <= 2(d - 1). Planted controls: H_1 = s_2 l + (rank-filling terms killed) etc. are dependent.
Usage: python3 audit_lemma2_commutative_pass2.py p d n trials seed"""
import sys, random, itertools
p, d, n, trials, seed = map(int, sys.argv[1:6]); rnd = random.Random(seed)
def rank(rows):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]; inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [x * inv % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
cub = {m: i for i, m in enumerate(itertools.combinations_with_replacement(range(n), 3))}
def cubics(S):  # S symmetric matrix of the quadratic form x^T S x ; returns the n cubics (x^T S x) x_i
    out = []
    for i in range(n):
        v = [0] * len(cub)
        for a in range(n):
            for b in range(n):
                v[cub[tuple(sorted((a, b, i)))]] = (v[cub[tuple(sorted((a, b, i)))]] + S[a][b]) % p
        out.append(v)
    return out
def randsym(r=None):
    if r is None:
        S = [[0] * n for _ in range(n)]
        for a in range(n):
            for b in range(a, n): S[a][b] = S[b][a] = rnd.randrange(p)
        return S
    # low rank: sum of r random l_a l_b products, symmetrised (char != 2: multiply by 1/2 is absorbed in scaling by 2)
    S = [[0] * n for _ in range(n)]
    for _ in range(r):
        u = [rnd.randrange(p) for _ in range(n)]; v = [rnd.randrange(p) for _ in range(n)]
        for a in range(n):
            for b in range(n): S[a][b] = (S[a][b] + u[a] * v[b] + u[b] * v[a]) % p
    return S
def minrank(Hs):
    best = n + 1
    for c in itertools.product(range(p), repeat=len(Hs)):
        if not any(c): continue
        f = next(x for x in c if x)
        if f != 1: continue
        M = [[sum(ci * H[a][b] for ci, H in zip(c, Hs)) % p for b in range(n)] for a in range(n)]
        best = min(best, rank(M))
    return best
stat = {}
for t in range(trials):
    Hs = [randsym(None if t % 3 else rnd.randrange(1, n // 2 + 1)) for _ in range(d)]
    if rank([[H[a][b] for a in range(n) for b in range(n)] for H in Hs]) < d: continue
    m = minrank(Hs); rows = [v for H in Hs for v in cubics(H)]
    dep = rank(rows) < d * n
    stat.setdefault(m, [0, 0])[dep] += 1
print("p = %d, d = %d, n = %d: min rank m -> [independent, syzygy]" % (p, d, n))
for m in sorted(stat): print("  m = %d: %s" % (m, stat[m]))
bad = [m for m in stat if stat[m][1] and m > 2 * (d - 1)]
print("syzygy with m > 2(d-1) = %d: %s" % (2 * (d - 1), "NONE (lemma confirmed on the sample)" if not bad else "FOUND at m = %s" % bad))
# planted control: H_1 = s_2 l, H_2 = -s_1 l (d >= 2): syzygy H_1 s_1 + H_2 s_2 = 0
if d >= 2:
    def prod(u, v): return [[(u[a] * v[b] + u[b] * v[a]) % p for b in range(n)] for a in range(n)]
    e = lambda i: [1 if j == i else 0 for j in range(n)]
    Hs = [prod(e(1), e(2)), [[(-x) % p for x in r] for r in prod(e(0), e(2))]] + [randsym() for _ in range(d - 2)]
    print("planted control (H_1 = x1 x2, H_2 = -x0 x2): min rank %d, dependent: %s" % (minrank(Hs), rank([v for H in Hs for v in cubics(H)]) < d * n))
