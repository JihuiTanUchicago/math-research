#!/usr/bin/env python3
"""Audit run 356, pass 2 of rounds 1285 to 1294 (row 26c-5zo): Sections 146 to 150 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md.  New method (the passes of runs 85, 194 used exact polynomials in eps):
p-adic divisibility.  With an INTEGER lambda = 1 + P the weighted sums of Moebius transforms are integers, computed
here from the definitions f_r(U) = [Phi(U) >= r] by brute-force Moebius inversion on the subsets of K, and the
lemmas say that the coefficient on a set S is an integer multiple of P^e:
  1. GEO-Phi (R344):  e = ceil(|S|/t) - 1; coefficient = 0 at lambda = 1 for |S| > t.
  2. COMP (R345), arbitrary Boolean h of k thresholds, ranges [1, R_i], R_i = max Phi_i + 1:
                      e = max(0, ceil(|S|/t) - k); coefficient = 0 at lambda = 1 for |S| > k t.
  3. GEO (b) (R343), k critical vertices, overlapping Abar_x:  e = max(0, |T| - 2k); 0 at lambda = 1 for |T| > 2k.
  4. LAT (a) (R346): coset sums of A(m, r, s) against the filter formula, exactly for q = 2 (omega = -1) and
     q = 4 (omega = i, Gaussian integers), in floating point for q = 3, 5; the run 85 example m = 6, s = 6, q = 3.
  5. ONE (R348): k gates on one statistic with a common shift: e = ceil(|S|/t) - 1 whatever k; control.
  6. DIFF (R349): from brute-force tails with arbitrary integer weights.
Sharpness is recorded (how often the valuation equals e on some S of maximal size).
Standard library only.  Usage: python3 audit_routeB_r1287_1290_padic_pass2.py [seed]
"""
import itertools, random, sys, math, cmath
nK = 7; FULL = 1 << nK
pc = [bin(x).count('1') for x in range(FULL)]
def moebius(f):
    g = list(f)
    for i in range(nK):
        b = 1 << i
        for U in range(FULL):
            if U & b: g[U] -= g[U ^ b]
    return g
def rand_phi(rng, nmon, t, cmax):
    mons = []
    for _ in range(nmon):
        size = rng.randint(1, t)
        T = sum(1 << x for x in rng.sample(range(nK), size))
        mons.append((T, rng.randint(1, cmax)))
    return [sum(c for T, c in mons if T & ~U == 0) for U in range(FULL)]
def val(x, P):
    if x == 0: return 99
    P = abs(P); v = 0
    while x % P == 0: x //= P; v += 1
    return v
def cdiv(a, b): return -(-a // b)

def test1(rng):
    cases = sharp = 0
    for trial in range(60):
        t = rng.choice([1, 2, 3]); phi = rand_phi(rng, rng.randint(4, 12), t, 3); mx = max(phi)
        mus = [moebius([1 if phi[U] >= r else 0 for U in range(FULL)]) for r in range(1, mx + 1)]
        for lam in (1, 3, 4, 6, 8, -2, -4):
            tot = [sum(lam ** (r - 1) * mus[r - 1][S] for r in range(1, mx + 1)) for S in range(FULL)]
            # the identity sum_r lam^(r-1) f_r = (lam^Phi - 1)/(lam - 1), on the Moebius side
            rhs = moebius([phi[U] if lam == 1 else (lam ** phi[U] - 1) // (lam - 1) for U in range(FULL)])
            assert tot == rhs
            P = lam - 1
            for S in range(1, FULL):
                e = cdiv(pc[S], t) - 1
                if lam == 1:
                    if pc[S] > t: assert tot[S] == 0
                else:
                    assert tot[S] % (abs(P) ** e) == 0, (t, lam, S, tot[S]); cases += 1
                    if abs(P) in (3, 5, 7) and val(tot[S], P) == e and e >= 1: sharp += 1
    print("1. GEO-Phi: 60 random Phi (t <= 3, c_T <= 3) x 7 integer lambda: identity exact, %d divisibility checks, 0 failures; valuation exactly e (e >= 1) in %d cases" % (cases, sharp))

def test2(rng):
    cases = sharp = insts = 0
    for trial in range(40):
        k = rng.choice([2, 3]); t = rng.choice([1, 2]) if k == 3 else rng.choice([1, 2, 3])
        phis = [rand_phi(rng, rng.randint(2, 5), t, 1) for _ in range(k)]
        R = [max(p) + 1 for p in phis]
        if math.prod(R) > 300: continue
        h = [rng.randint(0, 1) for _ in range(1 << k)]        # arbitrary Boolean function, monotone or not
        insts += 1
        ind = [[[1 if phis[i][U] >= r else 0 for U in range(FULL)] for r in range(1, R[i] + 1)] for i in range(k)]
        mus = {}
        for rv in itertools.product(*[range(R[i]) for i in range(k)]):
            f = [h[sum(ind[i][rv[i]][U] << i for i in range(k))] for U in range(FULL)]
            mus[rv] = moebius(f)
        for lam in (1, 4, 6, -2):
            tot = [0] * FULL
            for rv, mu in mus.items():
                w = lam ** sum(rv)
                for S in range(FULL): tot[S] += w * mu[S]
            P = lam - 1
            for S in range(1, FULL):
                if lam == 1:
                    if pc[S] > k * t: assert tot[S] == 0, (k, t, S)
                else:
                    e = max(0, cdiv(pc[S], t) - k)
                    assert tot[S] % (abs(P) ** e) == 0, (k, t, lam, S, tot[S]); cases += 1
                    if e >= 1 and val(tot[S], P) == e: sharp += 1
    print("2. COMP: %d instances (k = 2, 3 thresholds, arbitrary h, full ranges [1, max Phi + 1]) x 4 lambda: %d divisibility checks, 0 failures; exactly 0 at lambda = 1 for |S| > k t; valuation exactly e (e >= 1) in %d cases" % (insts, cases, sharp))

def test3(rng):
    cases = sharp = insts = 0
    for trial in range(60):
        k = rng.choice([1, 2, 3]); C = rng.sample(range(nK), k)
        Ab = []
        for x in C:
            others = [y for y in range(nK) if y != x]
            Ab.append(sum(1 << y for y in rng.sample(others, rng.randint(1, 4))))
        ms = [pc[a] for a in Ab]
        if math.prod(ms) > 64: continue
        insts += 1
        mus = {}
        for rv in itertools.product(*[range(1, m + 1) for m in ms]):
            f = [1 if any(U >> C[i] & 1 and pc[U & Ab[i]] >= rv[i] for i in range(k)) else 0 for U in range(FULL)]
            mus[rv] = moebius(f)
        for lam in (1, 4, 6, -2):
            tot = [0] * FULL
            for rv, mu in mus.items():
                w = lam ** (sum(rv) - k)
                for S in range(FULL): tot[S] += w * mu[S]
            P = lam - 1
            for T in range(1, FULL):
                if lam == 1:
                    if pc[T] > 2 * k: assert tot[T] == 0, (k, T)
                else:
                    e = max(0, pc[T] - 2 * k)
                    assert tot[T] % (abs(P) ** e) == 0, (k, lam, T, tot[T]); cases += 1
                    if e >= 1 and val(tot[T], P) == e: sharp += 1
    print("3. GEO (b): %d instances (k <= 3 critical vertices, overlapping Abar_x, critical vertices allowed in Abar_y) x 4 lambda: %d divisibility checks, 0 failures; exactly 0 at lambda = 1 for |T| > 2k; valuation exactly e (e >= 1) in %d cases" % (insts, cases, sharp))

def A(m, r, s):
    return sum((-1) ** (j - r) * math.comb(m, j) * math.comb(j - 1, r - 1) for j in range(max(s, r), m + 1))
def test4():
    # definition of A against a brute-force tail (Lemma CSV (a)) on nK = 7: x = vertex 0, Abar = vertices 1..m
    for m in range(1, nK):
        Abm = sum(1 << y for y in range(1, m + 1))
        for r in range(1, m + 1):
            mu = moebius([1 if U & 1 and pc[U & Abm] >= r else 0 for U in range(FULL)])
            for v0 in range(2, nK + 1):
                assert sum(mu[U] for U in range(FULL) if pc[U] >= v0) == A(m, r, v0 - 1)
    n2 = n4 = nf = 0; ratios = []
    for m in range(2, 15):
        for s in range(2, m + 1):
            Am = max(abs(A(m, r, s)) for r in range(1, m + 1))
            # q = 2 exact: l = 0 term vanishes (j >= 2), l = 1: lambda = -1
            g = sum(math.comb(m, j) * (-2) ** (j - 1) for j in range(s, m + 1))
            for r0 in (1, 2):
                direct = sum(A(m, r, s) for r in range(r0, m + 1, 2))
                assert 2 * direct == (-1) ** (r0 - 1) * g; n2 += 1
            # q = 4 exact in Gaussian integers (pairs (re, im))
            def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
            def gpow(a, e):
                z = (1, 0)
                for _ in range(e): z = gmul(z, a)
                return z
            ipow = [(1, 0), (0, 1), (-1, 0), (0, -1)]
            for r0 in range(1, 5):
                direct = sum(A(m, r, s) for r in range(r0, m + 1, 4))
                tot = [0, 0]
                for l in range(4):
                    om = ipow[l]; base = (om[0] - 1, om[1])
                    inner = [0, 0]
                    for j in range(s, m + 1):
                        z = gpow(base, j - 1); inner[0] += math.comb(m, j) * z[0]; inner[1] += math.comb(m, j) * z[1]
                    ph = ipow[(-l * (r0 - 1)) % 4]; z = gmul(ph, tuple(inner)); tot[0] += z[0]; tot[1] += z[1]
                assert tot[1] == 0 and tot[0] == 4 * direct; n4 += 1
            for q in (3, 5):
                om = cmath.exp(2j * cmath.pi / q); cs = []
                for r0 in range(1, q + 1):
                    direct = sum(A(m, r, s) for r in range(r0, m + 1, q))
                    filt = sum(om ** (-l * (r0 - 1)) * sum(math.comb(m, j) * (om ** l - 1) ** (j - 1) for j in range(s, m + 1)) for l in range(q)) / q
                    assert abs(filt - direct) <= 1e-6 * (1 + abs(direct)); nf += 1; cs.append(direct)
                ratios.append(max(abs(c) for c in cs) / Am)
    assert sum(A(6, r, 6) for r in range(2, 7, 3)) == 0
    print("4. LAT (a): CSV (a) by brute force on 7 vertices; filter formula exact for q = 2 (%d cosets) and q = 4 (%d cosets, Gaussian integers), float for q = 3, 5 (%d cosets), m <= 14;" % (n2, n4, nf))
    print("   largest coset sum / max|A| for q = 3, 5: min %.3f max %.3f; run 85 example (m = 6, s = 6, q = 3, r_0 = 2) coset sum 0 confirmed" % (min(ratios), max(ratios)))

def test5(rng):
    """Lemma ONE (R348): k thresholds of ONE statistic with a common shift psi, arbitrary h, weights lambda^psi on a
    window [0, M] containing all theta_i - Phi(U): coefficient on S divisible by P^(ceil(|S|/t) - 1), whatever k.
    Control: a window that cuts the levels (M too small) must break the divisibility somewhere."""
    cases = insts = sharp = ctrl_bad = ctrl = 0
    for trial in range(60):
        t = rng.choice([1, 2, 3]); k = rng.randint(1, 6)
        phi = rand_phi(rng, rng.randint(3, 8), t, 2); mx = max(phi)
        th = [mx + rng.randint(0, 6) for _ in range(k)]
        h = [rng.randint(0, 1) for _ in range(1 << k)]
        insts += 1
        for M, is_ctrl in ((mx + 6, False), (max(0, mx - 2), True)):
            mus = [moebius([h[sum((1 if phi[U] + psi >= th[i] else 0) << i for i in range(k))] for U in range(FULL)]) for psi in range(M + 1)]
            for lam in (4, 6, -2):
                P = lam - 1; bad = False
                for S in range(1, FULL):
                    tot = sum(lam ** psi * mus[psi][S] for psi in range(M + 1))
                    e = cdiv(pc[S], t) - 1
                    if is_ctrl:
                        if tot % (abs(P) ** e): bad = True
                    else:
                        assert tot % (abs(P) ** e) == 0, (t, k, lam, S, tot); cases += 1
                        if e >= 1 and val(tot, P) == e: sharp += 1
                if is_ctrl: ctrl += 1; ctrl_bad += bad
    print("5. ONE: %d instances (k <= 6 gates on one statistic, arbitrary h, window with margin) x 3 lambda: %d divisibility checks, 0 failures, no loss in k; valuation exactly e (e >= 1) in %d cases; control (window cutting the levels): divisibility broken in %d of %d runs" % (insts, cases, sharp, ctrl_bad, ctrl))

def test6(rng):
    """Lemma DIFF (R349) from the definition of the tail: brute-force Moebius tails of f_r(U) = [x in U][|U cap Abar| >= r]
    weighted by arbitrary integers w_r, against sum_j (Delta^j w)_1 C(m, j + 1)."""
    n = 0
    for trial in range(300):
        m = rng.randint(1, nK - 1); Abm = sum(1 << y for y in range(1, m + 1))
        w = [rng.randint(-50, 50) for _ in range(m)]
        mus = [moebius([1 if U & 1 and pc[U & Abm] >= r else 0 for U in range(FULL)]) for r in range(1, m + 1)]
        d = [list(w)]
        while len(d[-1]) > 1: d.append([d[-1][i + 1] - d[-1][i] for i in range(len(d[-1]) - 1)])
        for s in range(2, m + 2):
            lhs = sum(w[r - 1] * sum(mus[r - 1][U] for U in range(FULL) if pc[U] >= s + 1) for r in range(1, m + 1))
            rhs = sum(d[j][0] * math.comb(m, j + 1) for j in range(s - 1, m))
            assert lhs == rhs, (m, s, w); n += 1
    print("6. DIFF: %d cases (arbitrary integer weights, tails by brute-force Moebius inversion on 7 vertices): exact" % n)

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 356
rng = random.Random(seed)
test1(rng); test2(rng); test3(rng); test4(); test5(rng); test6(rng); print("ALL OK")
