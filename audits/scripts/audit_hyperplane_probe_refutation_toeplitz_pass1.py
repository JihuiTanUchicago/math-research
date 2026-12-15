#!/usr/bin/env python3
"""Audit run 240, pass 1: proofs/MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ_CHATGPT.md (round 22).

Standard library only, exact rational arithmetic where a probability is compared.
P1 Section 1, Step B end to end on M = all 15 nonzero columns of F_2^4 (r = 15, k = 4, |H_u cap O_v| = 4):
   pseudo-complement simulation of the rank predicates on one slice, the test g of the note, monotone on the
   whole cube, exact conditioned increment >= Pr[E_B and |X cap B| = w] for every w, pigeonhole bound.
   Also the outside-pivot identity of Section 2 (third paragraph).
P2 Step A inequalities: hypergeometric miss probability, the two exponents.
P3 Section 3 lemma: u^T M and M v are uniform (exhaustive over all seeds, three shapes).
P4 Section 3: formula for |H_u cap O_v|, numerical constants; Section 4: bit budget.
P5 Section 4: F_n is monotone on the whole cube (r = 3, 4; k = 2), valid descriptions give the rank predicate.
P6 Section 2: E[sum over absent inside coordinates of D_i g] = (1-p) G'(p), and 4 * integral <= 3 <= 4.
P7 Section 4, last paragraph: Step A applied to the linear-rank replacement (constants).
"""
import itertools, math, random
from fractions import Fraction as F

random.seed(2402)
pc = lambda m: bin(m).count("1")


def rank(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


# ---------------------------------------------------------------- P1
k, r = 4, 15
cols = list(range(1, 16))
dot = lambda u, c: pc(u & c) & 1
for u in range(1, 16):
    for v in range(1, 16):
        if u != v:
            assert sum(1 for c in cols if not dot(u, c) and dot(v, c)) == 4
plist = [F(1, 4), F(3, 8), F(1, 2)]          # any law of p on [1/4, 1/2] is allowed by the note


def law():
    """yields (weight, e, u, X as bitmask over columns, success)"""
    for e in range(r):
        us = [u for u in range(1, 16) if dot(u, cols[e])]
        for u in us:
            H = [i for i in range(r) if not dot(u, cols[i])]
            for p in plist:
                for sub in range(1 << len(H)):
                    X = 0
                    for a, i in enumerate(H):
                        if sub >> a & 1:
                            X |= 1 << i
                    w = F(1, r) * F(1, len(us)) * F(1, len(plist)) * p ** pc(sub) * (1 - p) ** (len(H) - pc(sub))
                    yield w, e, u, X, rank([cols[i] for i in H if X >> i & 1]) == k - 1


samples = list(law())
assert sum(s[0] for s in samples) == 1
PS = sum(s[0] for s in samples if s[4])


def build(B):
    m = len(B)
    out = [j for j in range(r) if j not in B]
    Rtab = {}                                   # true rank predicates on z in {0,1}^B
    for j in [None] + out:
        tab = []
        for z in range(1 << m):
            vs = [cols[B[a]] for a in range(m) if z >> a & 1]
            if j is not None:
                vs.append(cols[j])
            tab.append(rank(vs) == k)
        Rtab[j] = tab
    tests = {}
    for w in range(m + 1):
        hat = {}
        for j in [None] + out:
            acc = [a for a in range(1 << m) if Rtab[j][a]]
            tab = []
            for z in range(1 << m):
                wt = pc(z)
                # literal i: z_i if a_i = 1, else pseudo-complement [sum of the other B bits >= w]
                val = False
                for a in acc:
                    ok = True
                    for i in range(m):
                        zi = z >> i & 1
                        if a >> i & 1:
                            if not zi:
                                ok = False
                                break
                        elif wt - zi < w:
                            ok = False
                            break
                    if ok:
                        val = True
                        break
                tab.append(val)
            for z in range(1 << m):             # exact on the slice, monotone everywhere
                if pc(z) == w:
                    assert tab[z] == Rtab[j][z]
                for i in range(m):
                    if not z >> i & 1:
                        assert tab[z] <= tab[z | 1 << i]
            hat[j] = tab
        tests[w] = hat
    return out, tests


def restrict(x, B):
    z = 0
    for a, i in enumerate(B):
        if x >> i & 1:
            z |= 1 << a
    return z


def g_eval(x, B, out, hat, w):
    z = restrict(x, B)
    if pc(z) >= w + 1:
        return 1
    if pc(z) < w:
        return 0
    if hat[None][z]:
        return 1
    return int(any(x >> j & 1 and hat[j][z] for j in out))


best_overall = None
for B in ([0, 1, 3, 7, 2, 5, 10], sorted(random.sample(range(r), 7)), sorted(random.sample(range(r), 8)), sorted(random.sample(range(r), 6))):
    m = len(B)
    out, tests = build(B)
    PEB = F(0)
    slice_pr = [F(0)] * (m + 1)
    for wgt, e, u, X, succ in samples:
        if succ and e not in B and rank([cols[i] for i in B if X >> i & 1]) == k - 1:
            PEB += wgt
            slice_pr[pc(restrict(X, B))] += wgt
    incs = []
    for w in range(m + 1):
        gt = [g_eval(x, B, out, tests[w], w) for x in range(1 << r)]
        for x in range(1 << r):                 # monotone on the whole cube
            if gt[x]:
                y = ~x & ((1 << r) - 1)
                while y:
                    lb = y & -y
                    assert gt[x | lb]
                    y ^= lb
        inc = F(0)
        inc_un = F(0)
        piv = F(0)
        for wgt, e, u, X, succ in samples:
            d = gt[X | 1 << e] - gt[X]
            assert d >= 0
            inc_un += wgt * d
            if succ:
                inc += wgt * d
        # outside-pivot sum under the law of (u, p, X): weight of (u, X) summed over e, times sum over O_u
        seen = {}
        for wgt, e, u, X, succ in samples:
            seen[(u, X)] = seen.get((u, X), 0) + wgt
        for (u, X), wgt in seen.items():
            piv += wgt * sum(gt[X | 1 << j] - gt[X] for j in range(r) if dot(u, cols[j]))
        assert piv == 8 * inc_un                # |O_u| = 8 for every u here
        assert inc >= slice_pr[w]
        incs.append(inc / PS)
    wbest = max(range(m + 1), key=lambda w: incs[w])
    assert incs[wbest] >= PEB / PS / (m + 1)
    print("P1 B = %s (m = %d): Pr[E_B | success] = %.4f, pigeonhole bound %.4f, conditioned increments by w: %s" % (
        B, m, PEB / PS, PEB / PS / (m + 1), " ".join("%.4f" % float(v) for v in incs)))
print("P1 success probability %.4f; all tests monotone on 2^15 points, exact on their slice, increment >= slice probability; coordinate tests have increment 1/15 = %.4f" % (PS, 1 / 15))

# ---------------------------------------------------------------- P2
for trial in range(20000):
    rr = random.randint(2, 60)
    s = random.randint(1, rr)
    m = random.randint(1, rr)
    miss = F(math.comb(rr - s, m), math.comb(rr, m))
    assert miss <= (1 - F(s, rr)) ** m
    assert float((1 - F(s, rr)) ** m) <= math.exp(-s * m / rr) + 1e-15
gam = 1 / 8
print("P2 hypergeometric miss <= (1 - s/r)^m <= exp(-sm/r) on 20000 cases; exponent of 2^k exp(-gamma m/8) with m = 256k, gamma = 1/8: k * (ln 2 - 4) = %.3f k; threshold C_gamma > 8 ln 2/gamma = %.1f" % (math.log(2) - 256 * gam / 8, 8 * math.log(2) / gam))
# Chernoff: Pr[Bin(N, p) < mean/2] <= exp(-mean/8), exact check
for N in (8, 20, 50, 120):
    for p in (0.25, 0.3, 0.5):
        mean = N * p
        tail = sum(math.comb(N, j) * p ** j * (1 - p) ** (N - j) for j in range(N + 1) if j < mean / 2)
        assert tail <= math.exp(-mean / 8)
print("P2 Chernoff lower tail Pr[Bin < mean/2] <= exp(-mean/8) on 12 exact cases")

# ---------------------------------------------------------------- P3
for (kk, rr) in ((3, 5), (2, 6), (4, 4), (3, 7)):
    L = rr + kk - 1
    cu = {u: {} for u in range(1, 1 << kk)}
    cv = {v: {} for v in range(1, 1 << rr)}
    for seed in range(1 << L):
        s = lambda d: seed >> (d + rr - 1) & 1      # s_d, d = i - j in [1 - r, k - 1]
        rows = [sum(s(i - j) << (j - 1) for j in range(1, rr + 1)) for i in range(1, kk + 1)]
        for u in cu:
            x = 0
            for i in range(kk):
                if u >> i & 1:
                    x ^= rows[i]
            cu[u][x] = cu[u].get(x, 0) + 1
        for v in cv:
            y = sum((pc(rows[i] & v) & 1) << i for i in range(kk))
            cv[v][y] = cv[v].get(y, 0) + 1
    assert all(len(d) == 1 << rr and set(d.values()) == {1 << (L - rr)} for d in cu.values())
    assert all(len(d) == 1 << kk and set(d.values()) == {1 << (L - kk)} for d in cv.values())
    print("P3 Toeplitz k = %d, r = %d (%d seed bits): u^T M uniform for all %d u, M v uniform for all %d v" % (kk, rr, L, len(cu), len(cv)))

# ---------------------------------------------------------------- P4
for trial in range(2000):
    kk, rr = random.randint(2, 6), random.randint(4, 30)
    rows = [random.getrandbits(rr) for _ in range(kk)]
    comb = lambda u: [x for x in [0] for i in range(kk) if 1] and None
    def rowc(u):
        x = 0
        for i in range(kk):
            if u >> i & 1:
                x ^= rows[i]
        return x
    u, v = random.sample(range(1, 1 << kk), 2)
    a = pc(~rowc(u) & rowc(v) & ((1 << rr) - 1))
    assert 2 * a == pc(rowc(v)) + pc(rowc(u ^ v)) - pc(rowc(u))
h = lambda x: -x * math.log2(x) - (1 - x) * math.log2(1 - x)
x = 2.0 ** -20
print("P4 |H_u cap O_v| formula on 2000 random cases; H_2(2^-20) = %.3e <= x log2(e/x) = %.3e < 1/1000; "
      "(i): (ln 2)/1000 - 1/32 = %.5f < 0; success: (ln 2)/1000 - 1/64 = %.5f < 0; (3/4)^(1/16) = %.5f <= exp(-1/64) = %.5f" % (
          h(x), x * math.log2(math.e / x), math.log(2) / 1000 - 1 / 32, math.log(2) / 1000 - 1 / 64, 0.75 ** (1 / 16), math.exp(-1 / 64)))
for nlen in range(4, 200000):
    rr = nlen // 4
    kk = rr // 1000
    if rr >= 1 and kk >= 1:
        assert 2 * (rr + kk - 1) + rr <= nlen
assert 2 * (1 + 0 - 1) + 1 <= 4
print("P4 bit budget 2(r + k - 1) + r <= n for all n < 200000 with k >= 1")

# ---------------------------------------------------------------- P5
for (kk, rr) in ((2, 3), (2, 4)):
    L = rr + kk - 1
    nb = 2 * L + rr

    def Fn(inp):
        p = inp & ((1 << L) - 1)
        q = inp >> L & ((1 << L) - 1)
        x = inp >> (2 * L)
        if p & q:
            return 1
        if (p | q) != (1 << L) - 1:
            return 0
        s = lambda d: p >> (d + rr - 1) & 1
        colsT = [sum(s(i - j) << (i - 1) for i in range(1, kk + 1)) for j in range(1, rr + 1)]
        return int(rank([colsT[j] for j in range(rr) if x >> j & 1]) == kk)

    tab = [Fn(i) for i in range(1 << nb)]
    for i in range(1 << nb):
        if tab[i]:
            for b in range(nb):
                assert tab[i | 1 << b]
    print("P5 F_n with k = %d, r = %d: monotone on all %d inputs (ones: %d)" % (kk, rr, 1 << nb, sum(tab)))

# ---------------------------------------------------------------- P6
worst = 0.0
for trial in range(300):
    nn = 6
    gens = [random.getrandbits(nn) for _ in range(random.randint(1, 4))]
    g = [int(any(x & s == s for s in gens)) for x in range(1 << nn)]

    def G(p):
        return sum(g[x] * p ** pc(x) * (1 - p) ** (nn - pc(x)) for x in range(1 << nn))

    def inside(p):
        tot = 0.0
        for x in range(1 << nn):
            pr = p ** pc(x) * (1 - p) ** (nn - pc(x))
            tot += pr * sum(g[x | 1 << i] - g[x] for i in range(nn) if not x >> i & 1)
        return tot

    for p in (0.25, 0.4, 0.5):
        dG = (G(p + 1e-6) - G(p - 1e-6)) / 2e-6
        assert abs(inside(p) - (1 - p) * dG) < 1e-6
    N = 200
    hh = 0.25 / N
    integ = sum((1 if j in (0, N) else 4 if j % 2 else 2) * inside(0.25 + j * hh) for j in range(N + 1)) * hh / 3
    worst = max(worst, 4 * integ)
    assert 4 * integ <= 3 * (G(0.5) - G(0.25)) + 1e-9
print("P6 E[sum_{i absent} D_i g] = (1 - p) G'(p) on 300 monotone g; 4 * integral over [1/4, 1/2] <= 3 (largest seen %.3f); the note's bound is 4" % worst)

# ---------------------------------------------------------------- P7
gam = 1 / 16
for Cc in (89, 100, 128):
    e2 = math.log(2) - gam * Cc / 8          # exponent per k of 2^k exp(-gamma m / 8), m = Cc k
    frac = Cc / 1000                        # m / r
    print("P7 linear rank (k = r/1000, gamma = 1/16), m = %d k = %.3f r: exponents %.5f r (thinning), %.4f k (probe); Pr[e outside B] = %.3f; slice bound (%.3f - o(1)) / (%.3f r) = %.2f / r" % (
        Cc, frac, math.log(2) / 1000 - gam / 32, e2, 1 - frac, 1 - frac, frac, (1 - frac) / frac))
print("ALL TESTS PASSED")
