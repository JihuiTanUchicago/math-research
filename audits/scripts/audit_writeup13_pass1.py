#!/usr/bin/env python3
"""Audit run 219, write-up Section 13 (R618 to R625 summaries). New code, standard library only.
T1 RESTRICTED-ARANK identity  E_h 2^(-rank M_h[S,S]) = P_(x,y in F2^S)(T(x,y,e_g)=0, g in S)
T2 RESTRICTED-ARANK inequality |bias_p P|^4 <= E_S 2^(-arank_S), S q-random, q = 2p (exact rationals / floats)
T2b planted version on K_4 edge coordinates, K a triangle: |bias P_K|^4 <= E_S 2^(-arank_(S-E(K)))
T3 DIAGONAL-EXACT for m = 1, 2 by enumeration over S; constants 11/32, 0.94, 0.61, 0.0802
T4 BILINEAR-LIGHT column bound P_k(wt(Xk) < w) <= |Ball(<w)| (1-beta)^rank X, all X of size <= 3 x 4
T5 MASKED-RANDOM-RANK (i) bound, exact, all 0/1 patterns Q of size 3 x 3
T6 AFFINE-EXP-MOMENT identity on random affine families
"""
import itertools, random, math
from fractions import Fraction as Fr
random.seed(219)

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r

def rand_cubic(N, dens):
    tri = [c for c in itertools.combinations(range(N), 3) if random.random() < dens]
    quad = [c for c in itertools.combinations(range(N), 2) if random.random() < 0.5]
    lin = [i for i in range(N) if random.random() < 0.5]
    return tri, quad, lin

def evalP(P, x):
    tri, quad, lin = P; v = 0
    for a, b, c in tri: v ^= (x >> a) & (x >> b) & (x >> c) & 1
    for a, b in quad: v ^= (x >> a) & (x >> b) & 1
    for a in lin: v ^= (x >> a) & 1
    return v

def slices(tri, N):
    # C_i as list of row bitmasks
    C = [[0] * N for _ in range(N)]
    for a, b, c in tri:
        for i, j, k in ((a, b, c), (b, a, c), (c, a, b)):
            C[i][j] ^= 1 << k; C[i][k] ^= 1 << j
    return C

def arank_pow(tri, N, S):
    """2^(-arank_S) = P_(x,y in F2^S)(x^T C_g y = 0 for all g in S), as a Fraction."""
    C = slices(tri, N); idx = [i for i in range(N) if S >> i & 1]
    if not idx: return Fr(1)
    cnt = 0; subs = [sum(1 << idx[j] for j in range(len(idx)) if m >> j & 1) for m in range(1 << len(idx))]
    for x in subs:
        # linear conditions on y (in S): rows (x^T C_g) restricted to S, g in S ; count = 2^(|S|-rank)
        rows = []
        for g in idx:
            r = 0
            for i in idx:
                if x >> i & 1: r ^= C[g][i]
            rows.append(r & S)
        cnt += 1 << (len(idx) - rank(rows))
    return Fr(cnt, 4 ** len(idx))

def t1():
    n = 0
    for _ in range(40):
        N = random.choice([4, 5, 6]); P = rand_cubic(N, 0.5); C = slices(P[0], N)
        S = random.randrange(1, 1 << N); idx = [i for i in range(N) if S >> i & 1]
        tot = Fr(0)
        for m in range(1 << len(idx)):
            rows = []
            for i in idx:
                r = 0
                for j, g in enumerate(idx):
                    if m >> j & 1: r ^= C[g][i]
                rows.append(r & S)
            tot += Fr(1, 2 ** rank(rows))
        assert tot / (1 << len(idx)) == arank_pow(P[0], N, S); n += 1
    print("T1 identity E_h 2^-rank M_h[S,S] = 2^-arank_S:", n, "cases, no exception")

def bias(P, N, p, force=0, zero=0):
    t = 0.0
    for x in range(1 << N):
        if x & zero: continue
        if (x & force) != force: continue
        w = 1.0
        for i in range(N):
            if (force | zero) >> i & 1: continue
            w *= p if x >> i & 1 else 1 - p
        t += w * (1 - 2 * evalP(P, x))
    return t

def t2():
    n = 0; worst = 0.0
    for _ in range(60):
        N = random.choice([5, 6]); P = rand_cubic(N, random.choice([0.2, 0.5, 0.8]))
        cache = {S: float(arank_pow(P[0], N, S)) for S in range(1 << N)}
        for p in (math.exp(-2), 0.3, 0.5):
            q = 2 * p
            rhs = sum(q ** bin(S).count("1") * (1 - q) ** (N - bin(S).count("1")) * cache[S] for S in range(1 << N))
            lhs = abs(bias(P, N, p)) ** 4
            assert lhs <= rhs + 1e-12, (P, p, lhs, rhs); n += 1
            worst = max(worst, lhs / rhs)
    print("T2 |bias_p P|^4 <= E_S 2^-arank_S: %d (P, p) pairs, N = 5, 6, max lhs/rhs = %.4f" % (n, worst))

def t2b():
    # K_4: 6 edges; K = triangle {0,1,2}: edges 01, 02, 12
    E = list(itertools.combinations(range(4), 2)); N = 6
    EK = sum(1 << i for i, e in enumerate(E) if set(e) <= {0, 1, 2})
    n = 0; worst = 0.0
    for _ in range(60):
        P = rand_cubic(N, random.choice([0.3, 0.6, 1.0]))
        # top-degree part of P_K on the free coordinates: monomials inside the complement of E(K)
        triK = [c for c in P[0] if not any(EK >> i & 1 for i in c)]
        for p in (math.exp(-2), 0.3, 0.5):
            q = 2 * p; rhs = 0.0; free = [i for i in range(N) if not EK >> i & 1]
            for m in range(1 << len(free)):
                S = sum(1 << free[j] for j in range(len(free)) if m >> j & 1); k = bin(S).count("1")
                rhs += q ** k * (1 - q) ** (len(free) - k) * float(arank_pow(triK, N, S))
            lhs = abs(bias(P, N, p, force=EK)) ** 4
            assert lhs <= rhs + 1e-12; n += 1; worst = max(worst, lhs / rhs)
    print("T2b planted (K_4, K a triangle): %d pairs, max lhs/rhs = %.4f" % (n, worst))

def t3():
    one = arank_pow([(0, 1, 2)], 3, 7); assert one == Fr(11, 32)
    for S in range(7): assert arank_pow([(0, 1, 2)], 3, S) == 1
    tri = [(0, 1, 2), (3, 4, 5)]
    assert arank_pow(tri, 6, 63) == Fr(11, 32) ** 2
    for q in (Fr(3, 10), Fr(1, 2), Fr(3, 5)):
        tot = sum(q ** bin(S).count("1") * (1 - q) ** (6 - bin(S).count("1")) * arank_pow(tri, 6, S) for S in range(64))
        assert tot == (1 - Fr(21, 32) * q ** 3) ** 2
    a1 = math.log2(32 / 11)
    print("T3 DIAGONAL-EXACT m = 1, 2 exact; a1 = %.4f; (21/32)/ln 2 = %.4f; /a1 = %.4f; ratio at q = 1/2: %.4f"
          % (a1, 21 / 32 / math.log(2), 21 / 32 / math.log(2) / a1, -math.log2(1 - 21 / 256) / a1))

def t4():
    n = 0
    for t, j in ((1, 2), (2, 2), (2, 3), (3, 3), (2, 4), (3, 4)):
        for X in itertools.product(range(1 << j), repeat=t):
            r = rank(X)
            dist = {}
            for k in range(1 << j):
                w = sum(bin(row & k).count("1") & 1 for row in X)
                dist.setdefault(w, []).append(bin(k).count("1"))
            for beta in (0.135, 0.3, 0.5):
                for wmax in range(1, t + 1):  # weight < wmax
                    pr = sum(beta ** c * (1 - beta) ** (j - c) for w in dist if w < wmax for c in dist[w])
                    ball = sum(math.comb(t, i) for i in range(wmax))
                    assert pr <= ball * (1 - beta) ** r + 1e-12; n += 1
    print("T4 BILINEAR-LIGHT column bound: %d cases (all X up to 3 x 4), no exception" % n)

def t5():
    n = nt = 0
    for Q in itertools.product(range(8), repeat=3):
        cells = [(i, c) for i in range(3) for c in range(3) if Q[i] >> c & 1]
        for p in (0.135, 0.3, 0.5, 0.7):
            pr = [0.0] * 5  # P(rank = r)
            for m in range(1 << len(cells)):
                rows = [0, 0, 0]; w = 1.0
                for b, (i, c) in enumerate(cells):
                    if m >> b & 1: rows[i] |= 1 << c; w *= p
                    else: w *= 1 - p
                pr[rank(rows)] += w
            for w in range(1, 4):
                r = sum(1 for row in Q if bin(row).count("1") >= w)
                for t in range(1, r + 2):
                    bound = 2 ** r * (2 ** (t - 1) * max(p, 1 - p) ** w) ** (r - t + 1)
                    assert sum(pr[:t]) <= bound + 1e-12; n += 1; nt += bound < 1
    print("T5 MASKED-RANDOM-RANK (i): %d cases (all 3 x 3 patterns), %d with bound < 1, no exception" % (n, nt))

def t6():
    n = 0
    for _ in range(40):
        a, b, e = random.choice([(2, 3), (3, 3), (3, 4)]) + (random.choice([1, 2, 3, 4]),)
        F0 = [random.randrange(1 << b) for _ in range(a)]
        W = [[random.randrange(1 << b) for _ in range(a)] for _ in range(e)]
        lhs = Fr(0)
        for u in range(1 << e):
            rows = list(F0)
            for i in range(e):
                if u >> i & 1: rows = [r ^ w for r, w in zip(rows, W[i])]
            lhs += Fr(1, 2 ** rank(rows))
        lhs /= 1 << e
        def bil(M, x, y):
            v = 0
            for i in range(a):
                if x >> i & 1: v ^= bin(M[i] & y).count("1") & 1
            return v
        s = 0; cnt = 0
        for x in range(1 << a):
            for y in range(1 << b):
                if all(bil(Wi, x, y) == 0 for Wi in W):
                    cnt += 1; s += 1 - 2 * bil(F0, x, y)
        assert lhs == Fr(s, 1 << (a + b)) and s <= cnt; n += 1
    print("T6 AFFINE-EXP-MOMENT identity and bound: %d families, no exception" % n)

for f in (t1, t3, t6, t4, t5, t2, t2b): f()
