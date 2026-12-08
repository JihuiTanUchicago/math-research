#!/usr/bin/env python3
"""Second AI audit, run 126, second unit: Sections 445, 446 of MILESTONE_B_FILTERS_CLAUDE.md (R623).
T8: design table of 445.1 (maximal free degree and number of part-types attaining it; example types).
T9: RESTRICTED-ARANK identity E_h 2^(-rank M_h[S,S]) = P_(x,y in F2^S)(x^T Q_g y = 0 for all g in S).
T10: PRODUCT-CUBIC block formula and rank M_h[S,S] >= rank M1[X_S, supp w]."""
import itertools, random
from fractions import Fraction
rnd = random.Random(1261)
def rank(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v == 0: continue
        r += 1; lb = v & -v
        rows = [w ^ v if w & lb else w for w in rows]
    return r
par = lambda v: bin(v).count("1") & 1

def T8():
    P = "ABCDE"
    rows = ((["AC","AD","AE","BC","BD","BE"], [(1,1,1,1,1),(2,0,0,0,3),(0,3,2,0,0)]),
            (["AC","BD","AE","BE"], [(1,1,0,0,3),(2,0,1,0,2),(3,0,2,0,0)]),
            (["AC","BD","BE","AD","BC"], [(1,1,1,1,0),(0,2,0,0,3)]),
            (["AC","AD","BC","BD"], [(1,1,1,2,0),(2,0,3,0,0)]))
    for cl, ex in rows:
        f = lambda t: sum(t[P.index(x)]*t[P.index(y)] for x, y in cl)
        ts = [t for t in itertools.product(range(6), repeat=5) if sum(t) == 5]
        best = max(map(f, ts)); n = sum(1 for t in ts if f(t) == best)
        print("T8", ",".join(cl), "max degree", best, "types", n, "examples:", [(e, f(e)) for e in ex])

def cubic_M(mons, N, h, S):
    """alternating matrix of the quadratic part of D_h P restricted to S (rows as bitmasks over S positions)"""
    idx = {g: i for i, g in enumerate(S)}
    M = [0]*len(S)
    for (e, f, g) in mons:
        for (u, v, w) in ((e, f, g), (e, g, f), (f, g, e)):
            if h >> w & 1 and u in idx and v in idx:
                M[idx[u]] ^= 1 << idx[v]; M[idx[v]] ^= 1 << idx[u]
    return M

def T9():
    n_inst = bad = 0
    for trial in range(40):
        N = rnd.randint(4, 6)
        mons = [t for t in itertools.combinations(range(N), 3) if rnd.random() < 0.45]
        S = [g for g in range(N) if rnd.random() < 0.75]
        if len(S) < 2: continue
        smask = sum(1 << g for g in S)
        lhs = Fraction(0)
        hs = [h for h in range(1 << N) if h & ~smask == 0]
        for h in hs: lhs += Fraction(1, 2**rank(cubic_M(mons, N, h, S)))
        lhs /= len(hs)
        # Q_g[S,S] for g in S
        Qg = {g: cubic_M(mons, N, 1 << g, S) for g in S}
        k = len(S); cnt = 0
        for x in range(1 << k):
            for y in range(1 << k):
                if all(par(sum(1 << i for i in range(k) if x >> i & 1 and par(Qg[g][i] & y))) == 0 for g in S): cnt += 1
        rhs = Fraction(cnt, 4**k)
        n_inst += 1; bad += lhs != rhs
    print("T9 RESTRICTED-ARANK: %d instances, %d mismatches (exact rationals)" % (n_inst, bad)); assert bad == 0

def T10():
    ent = bad = rk = 0
    for trial in range(40):
        m = rnd.randint(2, 4); N = 3*m
        M1 = [[int(rnd.random() < 0.6) for _ in range(m)] for _ in range(m)]
        M2 = [[int(rnd.random() < 0.6) for _ in range(m)] for _ in range(m)]
        mons = [(a, m+b, 2*m+c) for a in range(m) for b in range(m) for c in range(m) if M1[a][b] and M2[b][c]]
        S = [g for g in range(N) if rnd.random() < 0.8]
        h = sum(1 << g for g in S if rnd.getrandbits(1))
        M = cubic_M(mons, N, h, S); idx = {g: i for i, g in enumerate(S)}
        w = {b: sum(M2[b][c] for c in range(m) if (2*m+c) in idx and h >> (2*m+c) & 1) & 1 for b in range(m)}
        for a in range(m):
            for b in range(m):
                if a in idx and (m+b) in idx:
                    ent += 1
                    bad += (M[idx[a]] >> idx[m+b] & 1) != (M1[a][b] & w[b])
        sub = [sum(1 << b for b in range(m) if (m+b) in idx and w[b] and M1[a][b]) for a in range(m) if a in idx]
        rk += rank(M) < rank(sub)
    print("T10 PRODUCT-CUBIC: block formula %d entries, %d mismatches; rank M_h[S,S] < rank M1[X_S, supp w] in %d instances" % (ent, bad, rk))
    assert bad == 0 and rk == 0
T8(); T9(); T10()
