#!/usr/bin/env python3
"""Second AI audit, run 128, second unit: Sections 456 to 458 of MILESTONE_B_FILTERS_CLAUDE.md (R633, R634, R635).
S1 DET-FORM / s = 6 flattening (456.2): coefficient of z_ac z_bd in D_h1..D_h7 of the full 6-clique parity
   (finite differences, all 2^7 subsets) against the determinant formula; |L|, |R| in {4, 5}.
S2 APEX-PAIR (457.1): effect of toggling h1(x0 g0) on that coefficient = fixed edges times the 6 x 6 cofactor.
S3 458.1: Monte Carlo of the rank of the R629 submatrix (uses Inst from audit_s5_chain.py, same directory).
"""
import random, itertools, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_s5_chain as A5
rnd = random.Random(1591)

def det2(M):
    M = [r[:] for r in M]; n = len(M)
    for i in range(n):
        pv = next((r for r in range(i, n) if M[r][i]), None)
        if pv is None: return 0
        M[i], M[pv] = M[pv], M[i]
        for r in range(i + 1, n):
            if M[r][i]: M[r] = [x ^ y for x, y in zip(M[r], M[i])]
    return 1

def setup(nL, nR, dens=0.5):
    L = list(range(nL)); R = list(range(nL, nL + nR)); V = L + R
    fixed = {}
    for P in (L, R):
        for i, j in itertools.combinations(P, 2): fixed[(i, j)] = int(rnd.random() < 0.95)
    cross = [(l, r) for l in L for r in R]
    idx = {e: i for i, e in enumerate(cross)}
    sixsets = []
    for T in itertools.combinations(V, 6):
        ok = all(fixed.get((i, j), 1) for i, j in itertools.combinations(T, 2) if (i < nL) == (j < nL))
        if ok:
            msk = 0
            for i in T:
                for j in T:
                    if i < nL <= j: msk |= 1 << idx[(i, j)]
            sixsets.append(msk)
    def parity(z):
        return sum(1 for msk in sixsets if z & msk == msk) & 1
    hs = [[int(rnd.random() < dens) for _ in cross] for _ in range(7)]
    return L, R, fixed, cross, idx, parity, hs

def hmask(h): return sum(1 << i for i, v in enumerate(h) if v)

def coeff(parity, hs, ie, jf):
    """coefficient of z_e z_f in D_h1..D_h7 P, by finite differences at 0"""
    hm = [hmask(h) for h in hs]; t = 0
    for T in range(1 << 7):
        sh = 0
        for k in range(7):
            if (T >> k) & 1: sh ^= hm[k]
        for z in (0, 1 << ie, 1 << jf, (1 << ie) | (1 << jf)):
            t ^= parity(z ^ sh)
    return t

def g(fixed, i, j): return fixed[(min(i, j), max(i, j))]

def formula(L, R, fixed, idx, hs, a, b, c, d):
    if not (g(fixed, a, b) and g(fixed, c, d)): return 0
    t = 0
    for x in L:
        if x in (a, b) or not (g(fixed, a, x) and g(fixed, b, x)): continue
        for gg in R:
            if gg in (c, d) or not (g(fixed, c, gg) and g(fixed, d, gg)): continue
            es = [(a, d), (a, gg), (b, c), (b, gg), (x, c), (x, d), (x, gg)]
            t ^= det2([[hs[j][idx[e]] for j in range(7)] for e in es])
    return t

def S1S2():
    n1 = n2 = z1 = z2 = 0
    for trial in range(24):
        nL, nR = ((4, 4), (5, 4), (4, 5), (5, 5))[trial % 4]
        L, R, fixed, cross, idx, parity, hs = setup(nL, nR)
        for _ in range(3):
            a, b = rnd.sample(L, 2); c, d = rnd.sample(R, 2)
            ie, jf = idx[(a, c)], idx[(b, d)]
            c0 = coeff(parity, hs, ie, jf)
            assert c0 == formula(L, R, fixed, idx, hs, a, b, c, d), 'F6 formula'
            n1 += 1; z1 += c0
            # APEX-PAIR: toggle h1(x0 g0) for every apex pair
            for x0 in L:
                if x0 in (a, b): continue
                for g0 in R:
                    if g0 in (c, d): continue
                    k = idx[(x0, g0)]
                    hs2 = [h[:] for h in hs]; hs2[0][k] ^= 1
                    delta = formula(L, R, fixed, idx, hs2, a, b, c, d) ^ c0
                    es = [(a, d), (a, g0), (b, c), (b, g0), (x0, c), (x0, d)]
                    cof = det2([[hs[j][idx[e]] for j in range(1, 7)] for e in es])
                    want = (g(fixed, a, b) & g(fixed, c, d) & g(fixed, a, x0) & g(fixed, b, x0) & g(fixed, c, g0) & g(fixed, d, g0)) & cof
                    assert delta == want, 'APEX-PAIR'
                    n2 += 1; z2 += want
            # one toggle per pair also against finite differences of the full parity
            x0 = next(x for x in L if x not in (a, b)); g0 = next(y for y in R if y not in (c, d))
            hs2 = [h[:] for h in hs]; hs2[0][idx[(x0, g0)]] ^= 1
            assert coeff(parity, hs2, ie, jf) == formula(L, R, fixed, idx, hs2, a, b, c, d)
    print('S1 s = 6 flattening: %d coefficients (and %d more after a toggle) by finite differences of the full 6-clique parity = determinant formula, |L|, |R| in {4, 5}: no mismatch; %d nonzero' % (n1, n1, z1))
    print('S2 APEX-PAIR: %d toggles of h1(x0 g0), change of the coefficient = fixed edges times 6 x 6 cofactor: no mismatch; %d nonzero' % (n2, z2))

def S3():
    print('S3 Monte Carlo of the R629 submatrix (p = q = 1/2, full FIVE-FLAT entries with S-masks):')
    print('   m  samples  mean rank  min  max  rank/m^2  -log2 E 2^(-rank/2) / m^2')
    for m, ns in ((4, 16), (6, 16), (8, 12), (10, 6)):
        rs = []
        for _ in range(ns):
            I = A5.Inst(m, 0.5, 0.5)
            rs.append(A5.mrank(I.F()) if I.rows and I.cols else 0)
        e = sum(2.0 ** (-r / 2) for r in rs) / ns
        print('  %2d  %3d     %6.2f   %3d  %3d   %.3f     %.3f' % (m, ns, sum(rs) / ns, min(rs), max(rs), sum(rs) / ns / m / m, -math.log2(e) / m / m))
        sys.stdout.flush()

if __name__ == '__main__':
    S1S2(); S3()
