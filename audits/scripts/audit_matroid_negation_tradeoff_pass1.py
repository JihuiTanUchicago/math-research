#!/usr/bin/env python3
# Audit run 243, pass 1: proofs/MONOTONE_MATROID_NEGATION_TRADEOFF_CHATGPT.md (ChatGPT round 17).
# Standard library only.  S1 binary expansion of Reed-Solomon codes: distance and dual distance.
# S2 parameters of Section 2 and the budget of Section 3.  S3 block-diagonal spanning = AND of blocks.
# S4 telescoping witness of Section 4 with exact rationals.
import itertools, math, random
from fractions import Fraction as Fr
random.seed(243)

# ---------------------------------------------------------------- GF(2^ell)
POLY = {2: 0b111, 3: 0b1011, 4: 0b10011}
def gmul(a, b, ell):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1
        if a >> ell & 1: a ^= POLY[ell]
        b >>= 1
    return r
def gpow(a, e, ell):
    r = 1
    for _ in range(e): r = gmul(r, a, ell)
    return r
def rank(cols):
    basis = {}
    for v in cols:
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; break
    return len(basis)

def rs_binary(ell, m, a):
    """generator matrix (k = ell a rows as bitmasks of length r = ell m) of the binary expansion of the
    Reed-Solomon code {(p(x_1),...,p(x_m)) : deg p < a} over GF(2^ell)."""
    pts = list(range(1 << ell))[:m]
    rows = []
    for j in range(a):
        for b in range(ell):                      # message polynomial (2^b) X^j
            w = 0
            for i, x in enumerate(pts):
                w |= gmul(1 << b, gpow(x, j, ell), ell) << (ell * i)
            rows.append(w)
    return rows

def s1():
    for ell, m, a in [(2, 3, 1), (2, 4, 2), (3, 5, 2), (3, 7, 3), (3, 8, 2), (3, 8, 3), (4, 9, 2), (4, 11, 3), (4, 16, 2), (4, 12, 4)]:
        rows = rs_binary(ell, m, a); k = ell * a; r = ell * m
        assert rank(rows) == k
        dist = r
        for msg in range(1, 1 << k):
            w = 0
            for i in range(k):
                if msg >> i & 1: w ^= rows[i]
            dist = min(dist, bin(w).count('1'))
        cols = [sum((rows[i] >> c & 1) << i for i in range(k)) for c in range(r)]
        dd = None
        for size in range(1, a + 3):
            for S in itertools.combinations(range(r), size):
                x = 0
                for c in S: x ^= cols[c]
                if x == 0: dd = size; break
            if dd: break
        assert dist >= m - a + 1 and (dd is None or dd >= a + 1), (ell, m, a, dist, dd)
        print("S1 ell = %d, m = %d, a = %d: [r, k] = [%d, %d], dist = %d (note uses >= m - a = %d), dual dist %s (note uses >= a = %d)"
              % (ell, m, a, r, k, dist, m - a, dd if dd else "> %d" % (a + 2), a))

def clog(x): return (x - 1).bit_length()          # ceil(log2 x), x >= 1 integer

def s2():
    C = 100
    print("S2 C = %d, H = ceil(log2(U + 1)), n = 2^L - 1" % C)
    worst = 0
    for e in [6, 8, 10, 12, 16, 20, 30, 40, 60, 100, 200, 400, 1000]:
        L = 1 << e if e <= 30 else 2 ** e
        U = clog(L + 1); H = clog(U + 1)
        assert H <= U
        a = (L * U * H) ** 2
        m = C * (L * U * H) ** 3 * clog(a)
        ell = clog(m); r = ell * m; k = ell * a
        d = m - a - 1; t0 = a - 1
        assert m > a and m <= 2 ** ell and d > 2 * k
        ratio = float(Fr(d, k * (math.isqrt(t0) + 1)))      # lower bound of d/(k sqrt t0)
        logr = math.log2(r)
        lhs = U / logr                              # sqrt(a) = L U H
        rr = float(Fr(r, L ** 3 * U ** 5 * H ** 3))
        fits = L > 4000 or r <= 2 ** L - 1
        if fits:
            # n = 2^L - 1: floor(log2 floor(n / r)) >= L - 2 - ceil(log2 r), and log2 n < L, so
            # (log n - 3 log log n - 5 log log log n - 3 log H) - floor(log B) <= the following (small numbers only)
            lg = math.log2(L)
            loss = clog(r) + 2 - 3 * lg - 5 * math.log2(lg) - 3 * math.log2(H) + 0.01
            worst = max(worst, loss)
        print("   L = 2^%d: U = %d, H = %d, ell/log2 a = %.3f, d/(k sqrt t0) = %.2f (2C/3 = %.2f), r/(L^3 U^5 H^3) = %.0f, sqrt(a)/(log2 r)/(L H) = %.3f, r <= n: %s%s"
              % (e, U, H, ell / math.log2(a), ratio, 2 * C / 3, rr, lhs, fits, (", C_0 needed <= %.2f" % loss) if fits else ""))
    print("   largest constant C_0 needed on this grid: %.2f" % worst)
    # the choice H = max(1, 2^min(floor(d/6), floor(log2 U))): 3 log2 H <= d/2
    for dd in range(0, 200):
        for U in range(2, 70):
            H = max(1, 2 ** min(dd // 6, U.bit_length() - 1))
            assert H <= U and 3 * math.log2(H) <= dd / 2 + 1e-9
    print("   H = max(1, 2^min(floor(d/6), floor(log2 U))): H <= U and 3 log2 H <= d/2 for d < 200, U < 70")

def s3():
    cnt = 0
    for _ in range(40):
        k = random.randint(1, 3); r = random.randint(k, 4); B = 2
        while True:
            cols = [random.randrange(1 << k) for _ in range(r)]
            if rank(cols) == k: break
        big = [c << (k * b) for b in range(B) for c in cols] + [0]       # one loop column
        for x in range(1 << (B * r + 1)):
            sel = [big[i] for i in range(B * r + 1) if x >> i & 1]
            full = rank(sel) == B * k
            blocks = all(rank([cols[i] for i in range(r) if x >> (b * r + i) & 1]) == k for b in range(B))
            assert full == blocks
            cnt += 1
    print("S3 block-diagonal matrix with a loop: full row rank iff every block spans, %d inputs of 40 random matrices" % cnt)

def s4():
    # f = h^d on r bits, B blocks, n = B r.  P on f = 1, N on f = 0.  Tests: random monotone functions on n bits.
    def up_closure(seeds, n):
        t = bytearray(1 << n)
        for s in seeds:
            t[s] = 1
        for x in range(1 << n):
            if t[x]:
                continue
            for j in range(n):
                if x >> j & 1 and t[x ^ (1 << j)]:
                    t[x] = 1; break
        return t
    total = 0
    for trial in range(12):
        r, B = random.choice([(2, 3), (3, 2), (3, 3), (2, 4)]); n = r * B; full = (1 << n) - 1
        while True:
            f = up_closure([random.randrange(1, 1 << r) for _ in range(random.randint(1, 2))], r)
            if f[0] == 0 and f[(1 << r) - 1] == 1: break
        pos = [x for x in range(1 << r) if f[x]]; neg = [x for x in range(1 << r) if not f[x]]
        def rnd_dist(S):
            w = [random.randint(0, 3) for _ in S]
            if sum(w) == 0: w[0] = 1
            return {x: Fr(v, sum(w)) for x, v in zip(S, w) if v}
        P = rnd_dist(pos); N = rnd_dist(neg)
        tests = [up_closure([random.randrange(1 << n) for _ in range(random.randint(1, 4))], n) for _ in range(60)]
        tests += [bytearray([1]) * (1 << n), bytearray(1 << n)]
        F = bytearray(1 << n)
        for x in range(1 << n):
            F[x] = int(any(f[x >> (r * b) & ((1 << r) - 1)] for b in range(B)))
        tests.append(F)
        # nu0 = sum_i (P_i - N_i)
        nu0 = {}
        prefixes = [(0, Fr(1))]
        for i in range(B):
            for pre, w in prefixes:
                for x, p in P.items():
                    nu0[pre | x << (r * i)] = nu0.get(pre | x << (r * i), 0) + w * p
                for x, p in N.items():
                    nu0[pre | x << (r * i)] = nu0.get(pre | x << (r * i), 0) - w * p
            prefixes = [(pre | x << (r * i), w * p) for pre, w in prefixes for x, p in N.items()]
        ip = lambda nu, g: sum(v * g[x] for x, v in nu.items())
        assert sum(nu0.values()) == 0 and ip(nu0, F) == B
        # eta = max over tests and over all restrictions to one block (earlier blocks negative, later zero)
        eta = Fr(0)
        for g in tests:
            for i in range(B):
                for pre in itertools.product(neg, repeat=i):
                    base = sum(v << (r * j) for j, v in enumerate(pre))
                    val = sum(p * g[base | x << (r * i)] for x, p in P.items()) - sum(p * g[base | x << (r * i)] for x, p in N.items())
                    eta = max(eta, val)
        for g in tests:
            v = ip(nu0, g)
            assert -1 <= v <= B * eta
        nu = dict(nu0)
        nu[full] = nu.get(full, 0) - B * eta; nu[0] = nu.get(0, 0) + B * eta
        nu = {x: v / (1 + B * eta) for x, v in nu.items()}
        assert sum(nu.values()) == 0 and ip(nu, F) == (B - B * eta) / (1 + B * eta)
        mu = {full ^ x: -v for x, v in nu.items()}
        Fd = bytearray(1 - F[full ^ x] for x in range(1 << n))         # the AND form
        for g in tests:
            assert -1 <= ip(nu, g) <= 0
            gd = bytearray(1 - g[full ^ x] for x in range(1 << n))
            assert ip(mu, gd) == ip(nu, g) and -1 <= ip(mu, gd) <= 0
        assert ip(mu, Fd) == ip(nu, F)
        total += len(tests)
    print("S4 telescoping witness: mass 0, <nu0, OR f> = B, -1 <= <nu0, g> <= B eta, corrected nu and mu = -C_* nu in [-1, 0], objective (B - B eta)/(1 + B eta): 12 instances, %d tests, exact" % total)

s1(); s2(); s3(); s4()
print("ALL PASSED")
