#!/usr/bin/env python3
"""Second AI audit, run 126: Section 443 of MILESTONE_B_FILTERS_CLAUDE.md (R621).
T5: FIVE-FLAT coefficient formula against finite differences of the full 5-clique parity
    (independent code; also checks that D_h1..D_h4 P has degree <= 2 and tests sparse h).
T6: Monte Carlo of E 2^(-rank F/2) for the CYCLE-FLAT matrix, m = 8 to 24.
T7: Section 444 (R622): linearity of F5 in h1 and CROSS-SUPPORT, from the FIVE-FLAT formula."""
import itertools, random, math, sys
rnd = random.Random(1260)

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v == 0: continue
        r += 1; lb = v & -v
        rows = [w ^ v if w & lb else w for w in rows]
    return r

def T5():
    tested = mism = deg3 = 0
    for trial in range(16):
        nL, nR = (3, 4) if trial % 2 else (4, 3)
        L = list(range(nL)); R = list(range(nL, nL+nR)); V = L+R
        side = lambda v: v < nL
        dens = 0.7
        Gf = {frozenset(e): int(rnd.random() < dens) for e in itertools.combinations(V, 2) if side(e[0]) == side(e[1])}
        cross = [frozenset((a, c)) for a in L for c in R]
        pos = {e: i for i, e in enumerate(cross)}
        # monomials of P in cross variables: one bitmask per 5-set whose fixed edges are all present
        mons = []
        for S5 in itertools.combinations(V, 5):
            ok = True; mask = 0
            for e in itertools.combinations(S5, 2):
                fe = frozenset(e)
                if fe in pos: mask |= 1 << pos[fe]
                elif not Gf[fe]: ok = False; break
            if ok: mons.append(mask)
        P = lambda z: sum(1 for mk in mons if z & mk == mk) & 1
        hd = 0.5 if trial % 4 < 2 else 0.8
        hs = [sum(1 << i for i in range(len(cross)) if rnd.random() < hd) for _ in range(4)]
        shifts = []
        for T in range(16):
            w = 0
            for i in range(4):
                if T >> i & 1: w ^= hs[i]
            shifts.append(w)
        Q = lambda z: sum(P(z ^ w) for w in shifts) & 1
        # degree <= 2: third finite differences vanish
        for _ in range(6):
            e1, e2, e3 = rnd.sample(range(len(cross)), 3)
            s = 0
            for T in range(8):
                z = 0
                for i, e in enumerate((e1, e2, e3)):
                    if T >> i & 1: z |= 1 << e
                s ^= Q(z)
            # third difference at 0 = sum of coefficients of monomials containing e1 e2 e3 = 0 if deg <= 2
            deg3 += s
        hb = lambda i, u, v: hs[i] >> pos[frozenset((u, v))] & 1
        def perm(es):
            s = 0
            for sg in itertools.permutations(range(4)):
                s ^= all(hb(sg[k], *es[k]) for k in range(4))
            return s
        g = lambda u, v: Gf[frozenset((u, v))]
        for a, b in itertools.permutations(L, 2):
            for c, d in itertools.permutations(R, 2):
                if rnd.random() > 0.25: continue
                e = 1 << pos[frozenset((a, c))]; f = 1 << pos[frozenset((b, d))]
                coef = Q(e ^ f) ^ Q(e) ^ Q(f) ^ Q(0)
                form = 0
                for gg in R:
                    if gg in (c, d): continue
                    if g(c, gg) and g(d, gg): form ^= perm([(a, d), (a, gg), (b, c), (b, gg)])
                for x in L:
                    if x in (a, b): continue
                    if g(a, x) and g(b, x): form ^= perm([(a, d), (b, c), (x, c), (x, d)])
                form &= g(a, b) & g(c, d)
                tested += 1; mism += coef != form
    print("T5 FIVE-FLAT: %d coefficients, %d mismatches; nonzero third differences of D^4 P: %d" % (tested, mism, deg3))
    assert mism == 0 and deg3 == 0

def cycleflat_rank(m, p, q):
    bit = lambda pr: [[int(rnd.random() < pr) for _ in range(m)] for _ in range(m)]
    GL = bit(p); GR = bit(p)                       # A x B, C x D
    S = {k: bit(q) for k in ("AC", "BD", "AD", "BC")}
    U = {k: [[S[k][i][j] & rnd.getrandbits(1) for j in range(m)] for i in range(m)] for k in ("AD", "BC")}
    Vv = {k: [[S[k][i][j] & rnd.getrandbits(1) for j in range(m)] for i in range(m)] for k in ("AD", "BC")}
    rows = []
    for a in range(m):
        for c in range(m):
            if not S["AC"][a][c]: continue
            r = 0
            for b in range(m):
                if not GL[a][b]: continue
                ubc, vbc = U["BC"][b][c], Vv["BC"][b][c]
                if not (ubc or vbc): continue
                for d in range(m):
                    if S["BD"][b][d] and GR[c][d] and ((U["AD"][a][d] & vbc) ^ (Vv["AD"][a][d] & ubc)):
                        r |= 1 << (b*m+d)
            rows.append(r)
    return rank(rows)

def T6():
    print("T6 CYCLE-FLAT Monte Carlo (200 samples for m <= 16, 12 for m = 20, 24): p, q, m, mean rank, min rank, mean/m^2, -log2 E 2^(-rank/2) / m^2")
    for (p, q) in ((0.5, 0.5), (0.3, 0.6)):
        for m in (8, 12, 16, 20, 24):
            rs = [cycleflat_rank(m, p, q) for _ in range(200 if m <= 16 else 12)]
            E = sum(2.0**(-r/2) for r in rs)/len(rs)
            print("  %.1f %.1f %2d  %6.1f %4d  %.2f  %.3f" % (p, q, m, sum(rs)/len(rs), min(rs), sum(rs)/len(rs)/m/m, -math.log2(E)/m/m))

def T7():
    m = 2; tot = out = nonlin = leak = 0
    for trial in range(30):
        A, B, C, D = [list(range(i*m, (i+1)*m)) for i in range(4)]
        L = A+B+[4*m]; R = C+D+[4*m+1]            # one extra vertex on each side
        g = {frozenset(e): int(rnd.random() < 0.7) for S_ in (L, R) for e in itertools.combinations(S_, 2)}
        cross = [frozenset((x, y)) for x in L for y in R]
        def rand_h(): return {e: rnd.getrandbits(1) for e in cross}
        h2, h3, h4 = rand_h(), rand_h(), rand_h()
        def entry(h1, a, c, b, d):
            hs = (h1, h2, h3, h4)
            def perm(es):
                s = 0
                for sg in itertools.permutations(range(4)):
                    s ^= all(hs[sg[k]][frozenset(es[k])] for k in range(4))
                return s
            if not (g[frozenset((a, b))] and g[frozenset((c, d))]): return 0
            v = 0
            for gg in R:
                if gg not in (c, d) and g[frozenset((c, gg))] and g[frozenset((d, gg))]:
                    v ^= perm([(a, d), (a, gg), (b, c), (b, gg)])
            for x in L:
                if x not in (a, b) and g[frozenset((a, x))] and g[frozenset((b, x))]:
                    v ^= perm([(a, d), (b, c), (x, c), (x, d)])
            return v
        ents = [(a, c, b, d) for a in A for c in C for b in B for d in D]
        k1, k2 = rand_h(), rand_h(); k12 = {e: k1[e] ^ k2[e] for e in cross}
        for en in ents:
            nonlin += entry(k12, *en) != entry(k1, *en) ^ entry(k2, *en)
        for a in A:
            for d in D:
                unit = {e: int(e == frozenset((a, d))) for e in cross}
                for (a2, c2, b2, d2) in ents:
                    if entry(unit, a2, c2, b2, d2):
                        tot += 1
                        if a2 != a and d2 != d: out += 1
                        if not (a2 == a and d2 == d): leak += 1
    print("T7 CROSS-SUPPORT (m = 2 plus one extra vertex per side, 30 instances): linearity failures %d; "
          "support entries %d, outside row block a and column block d: %d, outside block (a,d): %d" % (nonlin, tot, out, leak))
    assert nonlin == 0 and out == 0

T5(); T6(); T7()
