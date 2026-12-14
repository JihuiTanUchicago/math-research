#!/usr/bin/env python3
"""Audit run 218 (second unit): write-up Section 14 (R626 BLOCK-ARANK, R628 BIASED-ARANK, R633 DET-FORM at s = 6).
New code, standard library only.  Usage: python3 audits/scripts/audit_writeup14_pass1.py
"""
import itertools, random, math
from fractions import Fraction
random.seed(21814)

def rank2(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1
        low = p & -p
        rows = [r ^ p if r & low else r for r in rows]
        rows = [r for r in rows if r]
    return rk

def cubic_bias(monos, nvar, S=None):
    """2^(-arank) of the cubic sum of x_i x_j x_k (monos = triples) restricted to the variable set S (bitmask):
    E_u 2^(-rank M_u), u uniform on F2^S, M_u the alternating matrix of D_u P on S."""
    S = (1 << nvar) - 1 if S is None else S
    ms = [m for m in monos if all(S >> v & 1 for v in m)]
    vs = [v for v in range(nvar) if S >> v & 1]
    tot = Fraction(0)
    for bits in range(1 << len(vs)):
        u = 0
        for t, v in enumerate(vs):
            if bits >> t & 1: u |= 1 << v
        rows = [0] * nvar
        for (i, j, k) in ms:
            for (a, b, c) in ((i, j, k), (j, k, i), (k, i, j)):
                if u >> a & 1:
                    rows[b] ^= 1 << c; rows[c] ^= 1 << b
        tot += Fraction(1, 2 ** rank2(rows))
    return tot / (1 << len(vs))

def U1U2():
    f1 = f2 = f3 = 0; n1 = n2 = 0
    for trial in range(30):
        a, b = random.choice(((1, 1), (2, 2), (2, 3), (3, 3), (3, 2)))
        A = [[random.randint(0, 1) for _ in range(b)] for _ in range(a)]
        if trial == 0: a, b, A = 1, 1, [[1]]
        rho = rank2([sum(A[i][j] << j for j in range(b)) for i in range(a)])
        # variables: z = 0, X = 1..a, Y = a+1..a+b
        monos = [(0, 1 + i, 1 + a + j) for i in range(a) for j in range(b) if A[i][j]]
        nvar = 1 + a + b
        B = cubic_bias(monos, nvar); n1 += 1
        f1 += (B != Fraction(1, 8) + Fraction(7, 8) / 4 ** rho)
        for q in (Fraction(3, 10), Fraction(7, 10)):
            lhs = Fraction(0); e4 = Fraction(0)
            for S in range(1 << nvar):
                w = q ** bin(S).count("1") * (1 - q) ** (nvar - bin(S).count("1"))
                lhs += w * cubic_bias(monos, nvar, S)
            for SX in range(1 << a):
                for SY in range(1 << b):
                    w = q ** (bin(SX).count("1") + bin(SY).count("1")) * (1 - q) ** (a + b - bin(SX).count("1") - bin(SY).count("1"))
                    r = rank2([sum(A[i][j] << j for j in range(b) if SY >> j & 1) for i in range(a) if SX >> i & 1])
                    e4 += w * Fraction(1, 4 ** r)
            n2 += 1
            f2 += (lhs != 1 - Fraction(7, 8) * q * (1 - e4))
            f3 += (lhs > 1 - Fraction(21, 32) * q * (1 - (1 - q * q) ** rho))
    print("U1 BLOCK-ARANK (i): blocks", n1, "failures", f1)
    print("U2 BLOCK-ARANK (ii): cases", n2, "identity failures", f2, "| bound failures", f3)
    # two blocks: factorization
    monos = [(0, 1, 2), (3, 4, 5), (3, 4, 6), (3, 7, 6)]
    q = Fraction(1, 2); lhs = Fraction(0)
    for S in range(1 << 8):
        lhs += q ** 8 * cubic_bias(monos, 8, S)
    p1 = sum(q ** 3 * cubic_bias(monos[:1], 3, S) for S in range(8))
    m2 = [(0, 1, 2), (0, 1, 3), (0, 4, 3)]
    p2 = sum(q ** 5 * cubic_bias(m2, 5, S) for S in range(32))
    print("   two disjoint blocks: E_S factorizes:", lhs == p1 * p2)

def U3():
    a = lambda rho: -math.log2(1 / 8 + 7 / 8 * 4.0 ** (-rho))
    a1 = a(1)
    def minratio(q, rmax=400):
        kap = math.log2(1 / (1 - 21 * q ** 3 / 32)) / a1
        best = (9, 0)
        for rho in list(range(2, rmax + 1)) + [None]:
            if rho is None: g = -math.log2(1 - 21 * q / 32); ar = 3.0
            else: g = -math.log2(1 - (21 * q / 32) * (1 - (1 - q * q) ** rho)); ar = a(rho)
            best = min(best, (g / ar / kap, rho if rho else -1))
        return best
    worst = min((minratio(k / 1000.0) + (k / 1000.0,) for k in range(1, 701)))
    print("U3 C1459 on blocks: min over q in 0.001..0.700, rho in 2..400 and rho = infinity of g(rho)/(kappa(q) arank) = %.4f at rho = %s, q = %.3f (registry 1.0132)" % worst)
    for q in (0.70, 0.71, 0.72, 0.73, 0.75, 0.8, 0.9):
        r = minratio(q)
        print("   q = %.2f: min ratio %.4f (rho = %s)" % (q, r[0], r[1]))

def U4():
    fails = 0; cases = 0; fb = 0
    for N in (3, 4):
        for trial in range(12 if N == 3 else 6):
            sym = trial % 2 == 0
            T = [[[0] * N for _ in range(N)] for _ in range(N)]
            if sym:
                for (i, j, k) in itertools.combinations(range(N), 3):
                    if random.random() < 0.6:
                        for p in itertools.permutations((i, j, k)): T[p[0]][p[1]][p[2]] = 1
            else:
                for i, j, k in itertools.product(range(N), repeat=3): T[i][j][k] = int(random.random() < 0.3)
            def w(x, y):
                return [sum(T[i][j][v] for i in range(N) for j in range(N) if x >> i & 1 and y >> j & 1) & 1 for v in range(N)]
            for q in (Fraction(3, 10), Fraction(7, 10)):
                lhs = Fraction(0)
                for S in range(1 << N):
                    subs = [m for m in range(1 << N) if m & ~S == 0]
                    cnt = sum(1 for x in subs for y in subs if all(wv == 0 for v, wv in enumerate(w(x, y)) if S >> v & 1))
                    lhs += q ** bin(S).count("1") * (1 - q) ** (N - bin(S).count("1")) * Fraction(cnt, len(subs) ** 2)
                th = (q / 4) / (1 - 3 * q / 4); rhs = Fraction(0); ub = Fraction(0)
                for x in range(1 << N):
                    for y in range(1 << N):
                        wv = w(x, y); pr = Fraction(1); val = Fraction(1); ind = 1
                        for v in range(N):
                            if (x >> v & 1) or (y >> v & 1):
                                pr *= q / 4
                                if wv[v]: val = 0; ind = 0
                            else:
                                pr *= 1 - 3 * q / 4
                                if wv[v]: val *= 1 - th
                        rhs += pr * val; ub += pr * ind
                cases += 1; fails += (lhs != rhs); fb += (lhs > ub)
    print("U4 BIASED-ARANK: cases", cases, "(symmetric zero-diagonal and general trilinear forms, N = 3, 4), identity failures", fails, "| upper-bound failures", fb)
    q = Fraction(3, 10)
    print("   monomial x1 y2 z3 as a cubic: E_S 2^(-arank_S) = 1 - 21 q^3/32:", sum(q ** bin(S).count("1") * (1 - q) ** (3 - bin(S).count("1")) * cubic_bias([(0, 1, 2)], 3, S) for S in range(8)) == 1 - Fraction(21, 32) * q ** 3)

def det2(M):
    n = len(M); rows = [sum(M[i][j] << j for j in range(n)) for i in range(n)]
    return int(rank2(rows) == n)

def U5():
    fails = 0; n = 0; nz = 0
    for (nL, nR) in ((3, 4), (4, 3), (4, 4)):
        for rep in range(4):
            L = list(range(nL)); R = list(range(nL, nL + nR))
            cross = [(a, c) for a in L for c in R]; idx = {e: i for i, e in enumerate(cross)}
            G = {}
            for e in itertools.combinations(L, 2): G[e] = int(random.random() < 0.85)
            for e in itertools.combinations(R, 2): G[e] = int(random.random() < 0.85)
            g = lambda u, v: G[(min(u, v), max(u, v))]
            cl = []
            for Q in itertools.combinations(L + R, 6):
                c = 1; mono = 0
                for e in itertools.combinations(Q, 2):
                    if e in idx: mono |= 1 << idx[e]
                    else: c &= G[e]
                if c: cl.append(mono)
            P = lambda x: sum(1 for m in cl if m & x == m) & 1
            m = len(cross)
            hs = [random.randrange(1 << m) for _ in range(7)]
            spans = [0]
            for h in hs: spans = spans + [s ^ h for s in spans]
            def DP(x): return sum(P(x ^ s) for s in spans) & 1
            h = lambda j, u, v: hs[j] >> idx[(u, v)] & 1
            for (a, b) in itertools.permutations(L, 2):
                for (c, d) in itertools.permutations(R, 2):
                    if random.random() > (0.25 if nL + nR == 8 else 0.5): continue
                    e, f = 1 << idx[(a, c)], 1 << idx[(b, d)]
                    coef = DP(0) ^ DP(e) ^ DP(f) ^ DP(e | f)
                    pred = 0
                    for x in L:
                        if x in (a, b): continue
                        for gg in R:
                            if gg in (c, d): continue
                            fixed = g(a, b) & g(c, d) & g(a, x) & g(b, x) & g(c, gg) & g(d, gg)
                            if not fixed: continue
                            edges = [(a, d), (a, gg), (b, c), (b, gg), (x, c), (x, d), (x, gg)]
                            pred ^= det2([[h(j, *ed) for j in range(7)] for ed in edges])
                    n += 1; fails += (coef != pred); nz += coef
    print("U5 DET-FORM s = 6 (R633): coefficients", n, "(nonzero %d)" % nz, "failures", fails)

U1U2(); U3(); U4(); U5()
