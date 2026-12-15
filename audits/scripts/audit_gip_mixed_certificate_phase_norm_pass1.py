#!/usr/bin/env python3
# Audit run 243, pass 1: proofs/UNIFORM_ACC_GIP_MIXED_CERTIFICATE_AND_PHASE_NORM_BARRIER_CHATGPT.md (ChatGPT round 78).
# Standard library only.  T1 projective identity and the affine mod-3 representation of F.  T2 Lemma A against
# optimised u_i (alternating maximisation).  T3 Corollary B (modular and real phases).  T4 inequality (1) for
# mixed-modulus fibers, exact.  T5 E[F s_X], decoder norm.  T6 parameters.
import itertools, math, cmath, random
from fractions import Fraction as Fr
random.seed(7802)

def proj_points(r):
    pts = []
    for a in itertools.product(range(3), repeat=r):
        nz = [c for c in a if c]
        if nz and nz[0] == 1: pts.append(a)
    return pts

def t1():
    for r in range(1, 6):
        pts = proj_points(r); assert len(pts) == (3 ** r - 1) // 2
        const = ((3 ** (r - 1) - 1) // 2) % 2
        for v in itertools.product(range(3), repeat=r):
            s = sum(1 for a in pts if sum(x * y for x, y in zip(a, v)) % 3 == 0)
            assert (s + const) % 2 == int(not any(v))
        # AND of r bits = [x - 1 = 0 in F_3^r]
        for x in itertools.product(range(2), repeat=r):
            s = sum(1 for a in pts if sum(c * (xi - 1) for c, xi in zip(a, x)) % 3 == 0)
            assert (s + const) % 2 == int(all(x))
    print("T1 projective identity [v = 0] = sum_[a] [a.v = 0] + (3^(r-1) - 1)/2 mod 2: all v in F_3^r, r = 1..5; AND form on all Boolean x")
    # F = G(X) + G(Y) + G(X) G(Y) as an XOR of affine mod-3 tests, r = 2, m = 2 (8 bits)
    r, m = 2, 2
    p1 = proj_points(r); p2 = proj_points(2 * r)
    c1 = ((3 ** (r - 1) - 1) // 2) % 2; c2 = ((3 ** (2 * r - 1) - 1) // 2) % 2
    ntests = 2 * m * len(p1) + m * m * len(p2)
    for bits in itertools.product(range(2), repeat=2 * r * m):
        X = [bits[j * r:(j + 1) * r] for j in range(m)]; Y = [bits[r * m + j * r:r * m + (j + 1) * r] for j in range(m)]
        tot = 0
        for cols in (X, Y):
            for col in cols:
                tot += c1 + sum(1 for a in p1 if sum(c * (x - 1) for c, x in zip(a, col)) % 3 == 0)
        for cx in X:
            for cy in Y:
                v = tuple(cx) + tuple(cy)
                tot += c2 + sum(1 for a in p2 if sum(c * (x - 1) for c, x in zip(a, v)) % 3 == 0)
        GX = sum(all(c) for c in X) % 2; GY = sum(all(c) for c in Y) % 2
        assert tot % 2 == (GX | GY)
    print("   F = G(X) OR G(Y) as XOR of %d affine mod-3 tests (plus a constant), r = 2, m = 2: all 256 inputs" % ntests)

def sX(rows, r, m):
    # rows: tuple of r integers (bitmasks of length m); G = parity of the AND of all rows
    a = (1 << m) - 1
    for x in rows: a &= x
    return -1 if bin(a).count('1') & 1 else 1

def t2():
    for r, m in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2)]:
        eta = (1 - 2.0 ** (1 - r)) ** (m / 2 ** r)
        allrows = list(itertools.product(range(1 << m), repeat=r)); cnt = len(allrows)
        best = 0.0
        for start in range(6 if cnt <= 4096 else 2):
            # u[i] : dict on X_{-i}
            u = [dict() for _ in range(r)]
            for i in range(r):
                for rest in itertools.product(range(1 << m), repeat=r - 1):
                    u[i][rest] = cmath.exp(2j * math.pi * random.random()) if start else 1.0
            val = 0
            for sweep in range(8):
                for i in range(r):
                    acc = {}
                    for X in allrows:
                        t = sX(X, r, m)
                        for j in range(r):
                            if j != i: t = t * u[j][X[:j] + X[j + 1:]]
                        key = X[:i] + X[i + 1:]
                        acc[key] = acc.get(key, 0) + t
                    for key, z in acc.items():       # optimal u_i: conjugate phase
                        u[i][key] = (z.conjugate() / abs(z)) if abs(z) > 1e-12 else 1.0
                    val = sum(abs(z) for z in acc.values()) / cnt
            best = max(best, val)
        assert best <= eta + 1e-9, (r, m, best, eta)
        print("T2 r = %d, m = %d: largest correlation found by alternating maximisation %.6f <= eta = %.6f (exp(-m/2^(2r-1)) = %.6f)"
              % (r, m, best, eta, math.exp(-m / 2 ** (2 * r - 1))))
    # single-column box identity
    for r in range(1, 7):
        cnt = 0
        for pair in itertools.product(range(2), repeat=2 * r):
            x = xor = 0
            for eps in itertools.product(range(2), repeat=r):
                xor ^= int(all(pair[2 * i + eps[i]] for i in range(r)))
            prod = int(all(pair[2 * i] ^ pair[2 * i + 1] for i in range(r)))
            assert xor == prod; cnt += prod
        assert Fr(cnt, 4 ** r) == Fr(1, 2 ** r)
    print("   box identity XOR_eps prod_i x_i^(eps_i) = prod_i (x_i^0 + x_i^1), probability 2^-r: r = 1..6, all inputs")

def rand_poly(nv, deg, coef):
    monos = [S for d in range(deg + 1) for S in itertools.combinations(range(nv), d)]
    return [(S, coef()) for S in monos if random.random() < 0.7]
def ev(poly, x):
    return sum(c for S, c in poly if all(x >> i & 1 for i in S))

def t3():
    worst = 0
    for r, m, trials in [(2, 3, 60), (2, 4, 30), (3, 2, 60), (3, 3, 6)]:
        nv = r * m; eta = (1 - 2.0 ** (1 - r)) ** (m / 2 ** r)
        # variable index i*m + j = row i, column j
        def sx(x):
            a = (1 << m) - 1
            for i in range(r): a &= x >> (i * m)
            return -1 if bin(a & ((1 << m) - 1)).count('1') & 1 else 1
        S = [sx(x) for x in range(1 << nv)]
        for t in range(trials):
            M = random.choice([2, 3, 4, 6, 12, 35, 1 << 20, None])
            if M is None:
                poly = rand_poly(nv, r - 1, lambda: random.uniform(-10, 10)); ph = lambda v: cmath.exp(1j * v)
            else:
                poly = rand_poly(nv, r - 1, lambda: random.randrange(M)); a = random.randrange(1, M)
                ph = lambda v, M=M, a=a: cmath.exp(2j * math.pi * a * v / M)
            c = abs(sum(S[x] * ph(ev(poly, x)) for x in range(1 << nv))) / (1 << nv)
            assert c <= eta + 1e-9
            worst = max(worst, c / eta)
        # degree r is not covered: s_X itself
        c = abs(sum(S[x] * S[x] for x in range(1 << nv))) / (1 << nv); assert c == 1
    print("T3 Corollary B: random polynomials of degree < r (moduli 2, 3, 4, 6, 12, 35, 2^20 and real coefficients): largest |corr|/eta = %.4f" % worst)

def t4():
    # inequality (1): | Pr[A and F = 0] - beta/4 | <= 3 eta / 4 for joint residue fibers, exact counting
    worst = Fr(0); cnt = 0; big = 0
    for r, m in [(2, 2), (2, 3), (3, 2)]:
        nv = 2 * r * m; N = 1 << nv
        eta = (1 - 2.0 ** (1 - r)) ** (m / 2 ** r)
        def G(x):
            a = (1 << m) - 1
            for i in range(r): a &= x >> (i * m)
            return bin(a & ((1 << m) - 1)).count('1') & 1
        F0 = [int(G(x) == 0 and G(x >> (r * m)) == 0) for x in range(N)]
        for t in range(250 if nv <= 8 else 40):
            ntest = random.randint(1, 3)
            tests = []
            for _ in range(ntest):
                M = random.choice([2, 3, 4, 5, 6])
                poly = rand_poly(nv, r - 1, lambda M=M: random.randrange(M))
                tests.append((M, poly))
            x0 = random.randrange(N)                 # fiber of a random point: nonempty
            vals = [ev(p, x0) % M for M, p in tests]
            A = [x for x in range(N) if all(ev(p, x) % M == v for (M, p), v in zip(tests, vals))]
            beta = Fr(len(A), N); pa = Fr(sum(F0[x] for x in A), N)
            dev = abs(pa - beta / 4)
            assert float(dev) <= 0.75 * eta + 1e-12, (r, m, float(dev), eta)
            if all(not F0[x] for x in A): assert float(beta) <= 3 * eta + 1e-12; big = max(big, float(beta) / eta)
            worst = max(worst, dev / Fr(eta)); cnt += 1
    print("T4 inequality (1): %d random mixed-modulus fibers (degree < r, 1 to 3 tests), largest deviation/eta = %.4f (bound 0.75); largest sound accepting fiber beta/eta = %.4f (bound 3)"
          % (cnt, float(worst), big))

def t5():
    for r, m in [(2, 1), (2, 2), (2, 3), (3, 2), (2, 4)]:
        nv = 2 * r * m; N = 1 << nv
        mu = Fr(2 ** (r - 1) - 1, 2 ** (r - 1)) ** m
        tot = 0; ones = 0
        for x in range(N):
            def G(y):
                a = (1 << m) - 1
                for i in range(r): a &= y >> (i * m)
                return bin(a & ((1 << m) - 1)).count('1') & 1
            gx, gy = G(x), G(x >> (r * m)); F = gx | gy
            tot += F * (1 - 2 * gx); ones += F
        assert Fr(tot, N) == -(1 - mu) ** 2 / 4 and Fr(ones, N) == 1 - (1 + mu) ** 2 / 4
    print("T5 E[F s_X] = -(1 - mu)^2/4 and Pr[F = 1] = 1 - (1 + mu)^2/4, exact, five (r, m)")
    worst = 0
    for t in range(300):
        Ms = [random.choice([2, 3, 4, 5]) for _ in range(random.randint(1, 3))]
        grp = list(itertools.product(*[range(M) for M in Ms])); size = len(grp)
        h = {g: random.choice([0, 1, -1, cmath.exp(2j * math.pi * random.random())]) for g in grp}
        l1 = 0
        for chi in grp:
            l1 += abs(sum(h[g] * cmath.exp(-2j * math.pi * sum(c * x / M for c, x, M in zip(chi, g, Ms))) for g in grp)) / size
        assert l1 <= math.sqrt(size) + 1e-9
        worst = max(worst, l1 / math.sqrt(size))
    print("   Fourier L1 norm of a decoder with |h| <= 1 on prod Z_(M_i): at most sqrt(prod M_i); largest ratio %.4f (300 random decoders)" % worst)

def t6():
    last = None
    for n in range(5, 200000):
        r = math.ceil(math.log2(math.log2(n))); m = n // (2 * r)
        if r < 2 or m * math.log(1 - 2.0 ** (1 - r)) > math.log(0.25): last = n
    print("T6 r = ceil(log2 log2 n) >= 2 and mu <= 1/4 hold for all n in (%d, 200000)" % last)
    for e in [10, 20, 40, 100, 1000, 10 ** 4, 10 ** 6]:
        r = math.ceil(math.log2(e)); m = (2 ** e) // (2 * r)       # n = 2^e
        # -ln eta >= m / 2^(2r-1); compare with n/((log n)^2 log log n)
        lhs = Fr(m, 2 ** (2 * r - 1)); ref = Fr(2 ** e, 1) / (e * e) / Fr(math.log2(e))
        ratio = float(lhs / ref)
        assert 3 ** r <= 3 * e ** math.log2(3) + 1e-6
        print("   n = 2^%d: r = %d, (m/2^(2r-1)) / (n/((log n)^2 log log n)) = %.3f, 3^r/(log n)^(log2 3) = %.3f" % (e, r, ratio, 3 ** r / e ** math.log2(3)))

t1(); t2(); t3(); t4(); t5(); t6()
print("ALL PASSED")
