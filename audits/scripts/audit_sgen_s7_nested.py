#!/usr/bin/env python3
"""Audit run 132: SGEN_MULTIPARTITE_CLAUDE.md Sections 16, 17 (s = 7 and the nested row process).
Independent of experiments/s41/. Rows are bitmask integers over F2.
T1 general nonvanishing: det[free rows; fixed rows] is a nonzero function of the free rows
   iff the fixed rows are independent (brute force over all values of the free rows).
T2 stacked rank versus span (R1) for block matrices with a d-dimensional target, random small cases.
T3 s = 7 (|C| = 16) and s = 8 (|C| = 23): K_(p1,v5) = sum over deeper vertices of det[A_tau; chi] as a function
   of (alpha5, beta5); frequency of K != 0 for uniform rows (looks for a hidden char-2 cancellation in the sum).
T4 Lemma B identity on the real s = 7 blocks, m = 2: exact probability over eta(v5, P7) that
   M_(v5 v6) = 0 for all v6 (M tested on sample points of the free rows) equals 2^(-rank) of the
   evaluation-stacked linear map (consistency of 'linear in the block eta(v5, P7)').
"""
import random, itertools, sys
random.seed(132)

def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; lb = p & -p
        rows = [r ^ p if r & lb else r for r in rows]; rows = [r for r in rows if r]
    return rk
def det(rows, n): return 1 if rank(list(rows)) == n else 0

# T1
bad = 0; cases = 0
for n, k in [(4, 1), (4, 2), (5, 2), (5, 3), (6, 2)]:
    for _ in range(40):
        fixed = [random.randrange(1 << n) for _ in range(n - k)]
        if random.random() < 0.5 and n - k >= 2: fixed[-1] = fixed[0] ^ (fixed[1] if n - k > 2 else 0)
        indep = rank(fixed) == n - k
        nz = any(det(list(fr) + fixed, n) for fr in itertools.product(range(1 << n), repeat=k))
        cases += 1; bad += (nz != indep)
print("T1 general nonvanishing: cases", cases, "disagreements", bad)

# T2: maps L_p : F2^b -> F2^d as lists of d row masks; span in Hom versus stacked rank
bad = 0; strict = 0
for _ in range(2000):
    b, d, r = random.randint(2, 5), random.randint(1, 3), random.randint(1, 5)
    Ls = [[random.randrange(1 << b) if random.random() < 0.5 else 0 for _ in range(d)] for _ in range(r)]
    span = rank([sum(L[i] << (b * i) for i in range(d)) for L in Ls])
    st = rank([row for L in Ls for row in L])
    bad += (st * d < span); strict += (st < span)
print("T2 stacked rank >= span/d: cases 2000 violations", bad, "(stacked < span in", strict, "cases)")

# T3
def Kval(nC, m, d, fam, a5, b5, v5, chi):
    # fam[t][v] = list of fixed vectors at vertex v of apex part t (alpha, beta, gamma, delta); eta[(t,v,t1,v1)]
    tot = 0
    for deep in itertools.product(range(m), repeat=d - 1):
        tau = (v5,) + deep
        rows = [a5, b5, fam[0][v5][2], fam[0][v5][3]]
        for t in range(1, d): rows += fam[t][tau[t]]
        for t in range(d):
            for t1 in range(t + 1, d): rows.append(fam['eta'][(t, tau[t], t1, tau[t1])])
        rows.append(chi)
        tot ^= det(rows, nC)
    return tot
for s, m, trials in [(7, 2, 60), (7, 3, 40), (8, 2, 30)]:
    d = s - 4; nC = s * (s - 1) // 2 - 2 - 3
    assert 4 * d + d * (d - 1) // 2 + 1 == nC
    nzc = 0; tot = 0
    for _ in range(trials):
        fam = {t: [[random.randrange(1 << nC) for _ in range(4)] for _ in range(m)] for t in range(d)}
        fam['eta'] = {(t, v, t1, v1): random.randrange(1 << nC) for t in range(d) for t1 in range(t + 1, d)
                      for v in range(m) for v1 in range(m)}
        chi = random.randrange(1, 1 << nC)
        for v5 in range(m):
            nz = any(Kval(nC, m, d, fam, random.randrange(1 << nC), random.randrange(1 << nC), v5, chi) for _ in range(12))
            nzc += nz; tot += 1
    print("T3 s =", s, "m =", m, ": K_(p1,v5) != 0 (12 sample points) in", nzc, "of", tot)

# T4: s = 7, m = 2. N(v5; v6 v7) evaluated at sample points of the free rows (a5, a6, b5, eta56).
nC = 16; m = 2; bad = 0; nontriv = 0
for _ in range(25):
    g = lambda: random.randrange(1 << nC)
    fx5 = [g(), g()]                                  # gamma, delta at v5
    fx6 = [[g(), g(), g()] for _ in range(m)]         # beta6, gamma, delta at v6
    fx7 = [[g(), g(), g(), g()] for _ in range(m)]    # alpha7, beta7, gamma, delta at v7
    e67 = [[g() for _ in range(m)] for _ in range(m)]
    chi = random.randrange(1, 1 << nC)
    pts = [(g(), g(), g(), g()) for _ in range(3)]    # (a5, b5, a6, eta56) sample points
    def M(v6, e57, pt):
        a5, b5, a6, e56 = pt; t = 0
        for v7 in range(m):
            t ^= det([a5, b5] + fx5 + [a6] + fx6[v6] + fx7[v7] + [e56, e57[v7], e67[v6][v7], chi], nC)
        return t
    # linear functionals of eta(v5, P7) in F2^(2*16): build matrix by unit vectors, check linearity on random points
    funcs = []
    for v6 in range(m):
        for pt in pts:
            row = 0
            for v7 in range(m):
                for c in range(nC):
                    e = [0] * m; e[v7] = 1 << c
                    if M(v6, e, pt): row |= 1 << (v7 * nC + c)
            funcs.append((v6, pt, row))
    for _ in range(20):
        e = [g() for _ in range(m)]; x = e[0] | (e[1] << nC)
        for v6, pt, row in funcs:
            bad += (M(v6, e, pt) != bin(row & x).count("1") % 2)
    nontriv += rank([r for _, _, r in funcs]) > 0
print("T4 linearity of M_(v5 v6) in the block eta(v5, P7) at sample points: mismatches", bad, "; instances with nonzero map:", nontriv, "of 25")
