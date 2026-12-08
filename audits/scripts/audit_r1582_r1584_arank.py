#!/usr/bin/env python3
"""Second AI audit, run 127: Sections 447 to 449 of MILESTONE_B_FILTERS_CLAUDE.md (R624, R625, R626).
A1: 2^(-a1) = 11/32 by enumeration; DIAGONAL-EXACT for m = 2 (exact rationals, all S, q = 3/10, 3/5).
A2: BLOCK-ARANK 2^(-arank) = 1/8 + (7/8) 4^(-rho), exact, random blocks (independent implementation).
A3: auditor lemma DROP: arank - 3|D| <= arank_S <= arank for S = complement of D (random cubics).
A4: the one-variable inequality of 449.2: analytic part (Bernoulli) for q <= 0.62 and a monotone-cell
    verification on [0.62, 0.70]; where the inequality first fails (F324).
A5 (Section 451, R628): BIASED-ARANK identity and its upper bound, exact rationals; monomial value 1 - 3 q^3/8.
Reusable: Qmats(mons, N), arank2(mons, N, S) = 2^(-arank_S) as a Fraction."""
import itertools, random, math
from fractions import Fraction as F
rnd = random.Random(127)
def rank(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v == 0: continue
        r += 1; lb = v & -v
        rows = [w ^ v if w & lb else w for w in rows]
    return r
def Qmats(mons, N):
    """Q[g] = link matrix of coordinate g (rows as bitmasks): coefficient of x_u y_v in T(x, y, e_g)."""
    Q = [[0]*N for _ in range(N)]
    for (e, f, g) in mons:
        for (u, v, w) in ((e, f, g), (e, g, f), (f, g, e)):
            Q[w][u] ^= 1 << v; Q[w][v] ^= 1 << u
    return Q
def arank2(mons, N, S):
    """2^(-arank_S(T)) = E_(h in F2^S) 2^(-rank M_h[S,S]) (RESTRICTED-ARANK), exact."""
    Q = Qmats(mons, N); sm = sum(1 << g for g in S); tot = F(0)
    for bits in itertools.product((0, 1), repeat=len(S)):
        M = [0]*N
        for b, g in zip(bits, S):
            if b: M = [a ^ c for a, c in zip(M, Q[g])]
        tot += F(1, 2**rank([M[u] & sm for u in S]))
    return tot / 2**len(S)
def direct(mons, N, S):
    """P_(x,y in F2^S)(T(x,y,e_g) = 0 for all g in S), by enumeration (definition)."""
    Q = Qmats(mons, N); k = len(S); cnt = 0
    vecs = [sum(1 << S[i] for i in range(k) if m >> i & 1) for m in range(1 << k)]
    for x in vecs:
        for y in vecs:
            ok = True
            for g in S:
                t = 0
                for u in S:
                    if x >> u & 1: t ^= bin(Q[g][u] & y).count("1") & 1
                if t: ok = False; break
            cnt += ok
    return F(cnt, 4**k)

def A1():
    assert direct([(0, 1, 2)], 3, [0, 1, 2]) == F(11, 32) == arank2([(0, 1, 2)], 3, [0, 1, 2])
    mons = [(0, 1, 2), (3, 4, 5)]; N = 6
    for q in (F(3, 10), F(3, 5)):
        lhs = F(0)
        for sm in range(1 << N):
            S = [g for g in range(N) if sm >> g & 1]
            lhs += q**len(S) * (1 - q)**(N - len(S)) * arank2(mons, N, S)
        assert lhs == (1 - F(21, 32) * q**3)**2
    c = (21/32)/math.log(2)/math.log2(32/11)
    print("A1 a1: 2^(-a1) = 11/32 (definition and rank formula); DIAGONAL-EXACT m = 2 exact at q = 3/10, 3/5; constant (21/32)/(ln 2 a1) = %.4f" % c)
    print("A1 exact diagonal row of 447.2 (m = 4, N = 12):", ["%.4f" % (4*math.log2(1/(1 - 21*q**3/32))/12) for q in (0.3, 0.5, 0.7, 1.0)])

def A2():
    n = 0
    for _ in range(60):
        r, s = rnd.randint(1, 3), rnd.randint(1, 3)
        A = [[rnd.random() < 0.6 for _ in range(s)] for _ in range(r)]
        rho = rank([sum(1 << j for j in range(s) if A[i][j]) for i in range(r)])
        if rho == 0: continue
        mons = [(0, 1 + i, 1 + r + j) for i in range(r) for j in range(s) if A[i][j]]
        N = 1 + r + s
        assert arank2(mons, N, list(range(N))) == F(1, 8) + F(7, 8) / 4**rho
        n += 1
    print("A2 BLOCK-ARANK: %d random blocks (rho = 1..3), exact equality in all" % n)

def A3():
    n = 0; maxdrop = F(0); up = 0
    for _ in range(120):
        N = rnd.randint(4, 6)
        mons = [t for t in itertools.combinations(range(N), 3) if rnd.random() < 0.5]
        full = arank2(mons, N, list(range(N)))
        D = rnd.sample(range(N), rnd.randint(1, 2)); S = [g for g in range(N) if g not in D]
        res = arank2(mons, N, S)
        assert res <= 8**len(D) * full          # arank_S >= arank - 3|D|
        up += res < full                        # would mean arank_S > arank
        n += 1; maxdrop = max(maxdrop, res / full / 8**len(D))
    print("A3 DROP lemma: %d instances, 2^(-arank_S) <= 8^|D| 2^(-arank) always (max ratio %.3f); arank_S > arank in %d instances" % (n, maxdrop, up))

def A4():
    a1 = math.log2(32/11); c = 21/32
    A = lambda rho: -math.log2(1/8 + 7/8 * 4.0**(-rho))
    g = lambda rho, q: -math.log2(1 - c*q*(1 - (1 - q*q)**rho))
    kap = lambda q: -math.log2(1 - c*q**3)/a1
    # analytic part: (1-x)^alpha >= 1 - alpha x, alpha = A(rho)/a1 >= 1; need 1 - (1-u)^rho >= alpha u, u = q^2.
    al2, al = A(2)/a1, 3/a1
    u2 = 2 - al2; u3 = (3 - math.sqrt(9 - 4*(3 - al)))/2
    print("A4 analytic range: rho = 2 needs u <= 2 - A(2)/a1 = %.4f (q <= %.4f); rho >= 3 needs u^2 - 3u + 3 - 3/a1 >= 0, u <= %.4f (q <= %.4f)" % (u2, math.sqrt(u2), u3, math.sqrt(u3)))
    assert math.sqrt(u2) > 0.62 and math.sqrt(u3) > 0.62
    # cells [q1, q2] in [0.62, 0.70]: g increasing in q and in rho, kappa increasing in q, A(rho) <= 3 increasing.
    cells = 8000; worst = 9.0; rho0 = 12
    for i in range(cells):
        q1 = 0.62 + 0.08*i/cells; q2 = 0.62 + 0.08*(i + 1)/cells
        for rho in range(2, rho0):
            worst = min(worst, g(rho, q1) - kap(q2)*A(rho))
        worst = min(worst, g(rho0, q1) - 3*kap(q2))    # covers every rho >= rho0
    print("A4 cells: min over %d cells of [0.62, 0.70] and rho >= 2 of g(rho, q1) - kappa(q2) A(rho) = %.5f (> 0 required)" % (cells, worst))
    assert worst > 1e-3
    print("A4 ratio at q = 0.7, rho = 2: %.4f" % (g(2, 0.7)/A(2)/kap(0.7)))
    q = 0.70
    while all(g(rho, q) >= kap(q)*A(rho) for rho in range(2, 200)) and g(400, q) >= 3*kap(q)*0.999999: q += 0.0001
    print("A4 the matching bound first fails near q = %.4f (rho = %d)" % (q, min(r for r in range(2, 200) if g(r, q) < kap(q)*A(r))))
def A5():
    n = 0; strict = 0
    for trial in range(30):
        N = rnd.randint(3, 5); q = F(rnd.choice((3, 7)), 10)
        mons = [t for t in itertools.combinations(range(N), 3) if rnd.random() < 0.5] if trial else [(0, 1, 2)]
        if trial == 0: N = 3
        Q = Qmats(mons, N)
        lhs = F(0)
        for sm in range(1 << N):
            S = [g for g in range(N) if sm >> g & 1]
            lhs += q**len(S) * (1 - q)**(N - len(S)) * direct(mons, N, S)
        th = (q/4)/(1 - 3*q/4); mid = F(0); ub = F(0)
        for x in range(1 << N):
            for y in range(1 << N):
                supp = x | y; k = bin(supp).count("1")
                wgt = (q/4)**k * (1 - 3*q/4)**(N - k)
                w = [0]*N
                for g in range(N):
                    t = 0
                    for u in range(N):
                        if x >> u & 1: t ^= bin(Q[g][u] & y).count("1") & 1
                    w[g] = t
                if any(w[v] for v in range(N) if supp >> v & 1): continue
                ub += wgt
                f = F(1)
                for v in range(N):
                    if not supp >> v & 1 and w[v]: f *= 1 - th
                mid += wgt * f
        assert lhs == mid <= ub
        if trial == 0: assert ub == 1 - F(3, 8)*q**3 and lhs == 1 - F(21, 32)*q**3
        n += 1; strict += mid < ub
    print("A5 BIASED-ARANK: %d cases (N = 3..5), E_S 2^(-arank_S) = weighted product formula exactly, <= support bound (strict in %d); monomial: bound 1 - 3q^3/8, exact 1 - 21q^3/32" % (n, strict))
A1(); A2(); A3(); A4(); A5()
