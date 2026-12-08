"""Auditor script, run 119 (2026-12-08): Sections 395, 396 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R573 COUPLING-D, LOW-R3, remark of R3-REDUCTION; R574 SPARSE-VDC, TRI-GROUP). Own code throughout.
Usage: python3 audits/scripts/audit_r1530_r1531_sparse.py [X1 ... X6]

X1  COUPLING-D: bias_p P = E_S bias_unif(P_S) exactly (identity), any degree, and the planted form with an
    abstract planted set.
X2  LOW-R3: sum_a |Phi^(a)| <= 2^(c/2) and adv(Phi(G)) <= 2^(c/2) max_a adv(a.G) for arbitrary pairs of measures;
    identity P = (x_w + 1) dP/dx_w + P_(w=1).
X3  SPARSE-VDC exact: d = 2, 3 (N = 8) and d = 4 (N = 6); planted form (abstract set E).
X4  phi(3), phi(4), phi(5): integer counts by (|S|, rank), evaluation with 40-digit decimals; thresholds 295 / 585;
    exact |bias_p t|^2 on K_5, K_6 against phi; constants of the single-star bound (1.0422, 0.005394, 436, 863).
X5  Monte Carlo of E 2^(-rank M_h[S,S]/2) for triangle parity, n = 12, 16, 20 (300 samples).
"""
import itertools, math, random, sys
from decimal import Decimal, getcontext

P0 = math.exp(-2)


def rank(rows):
    piv = {}
    r = 0
    for v in rows:
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                v ^= piv[hb]
            else:
                piv[hb] = v
                r += 1
                break
    return r


def truth(N, masks):
    t = bytearray(1 << N)
    for x in range(1 << N):
        v = 0
        for m in masks:
            if x & m == m:
                v ^= 1
        t[x] = v
    return t


def rand_poly(rng, N, deg, nm):
    ms = set()
    for _ in range(nm):
        d = rng.randint(1, deg)
        ms ^= {sum(1 << i for i in rng.sample(range(N), d))}
    return sorted(ms)


def bias_p(N, t, p, fixed1=0):
    """p-biased bias with the coordinates of fixed1 set to 1"""
    free = [i for i in range(N) if not fixed1 >> i & 1]
    b = 0.0
    for x in range(1 << N):
        if x & fixed1 != fixed1:
            continue
        k = bin(x & ~fixed1).count('1')
        b += p ** k * (1 - p) ** (len(free) - k) * (1 - 2 * t[x])
    return b


def submasks(S):
    x = S
    while True:
        yield x
        if x == 0:
            return
        x = (x - 1) & S


def X1():
    rng = random.Random(11)
    N = 9
    worst = 0.0; worstp = 0.0; ineq = 0.0
    for case in range(12):
        masks = rand_poly(rng, N, rng.choice([3, 4, 5]), rng.randint(3, 14))
        t = truth(N, masks)
        p = rng.choice([P0, 0.05, 0.3, 0.5])
        q = 2 * p
        E = sum(1 << i for i in rng.sample(range(N), rng.choice([1, 2])))
        lhs = bias_p(N, t, p); lhsK = bias_p(N, t, p, E)
        rhs = 0.0; rhsK = 0.0; rabs = 0.0
        full = (1 << N) - 1
        for S in range(1 << N):
            k = bin(S).count('1')
            w = q ** k * (1 - q) ** (N - k)
            tot = 0
            for y in submasks(S):
                tot += 1 - 2 * t[y]
            bu = tot / 2 ** k
            rhs += w * bu; rabs += w * abs(bu)
            if S & E == 0:
                # planted: coordinates of E are 1, S' = S off E
                wK = q ** k * (1 - q) ** (N - bin(E).count('1') - k)
                tot = 0
                for y in submasks(S):
                    tot += 1 - 2 * t[y | E]
                rhsK += wK * tot / 2 ** k
        worst = max(worst, abs(lhs - rhs)); worstp = max(worstp, abs(lhsK - rhsK)); ineq = max(ineq, abs(lhs) - rabs)
    print("X1 COUPLING-D, N = 9, 12 polynomials of degree <= 5: max |bias_p P - E_S bias_unif P_S| = %.1e;"
          " planted identity error %.1e; max(|bias_p| - E_S|bias_unif|) = %.1e (<= 0)" % (worst, worstp, ineq))


def X2():
    rng = random.Random(12)
    worstF = 0.0; worst = -1.0
    N = 8
    for case in range(40):
        c = rng.choice([2, 3, 4])
        Phi = [rng.randrange(2) for _ in range(1 << c)]
        coef = []
        for a in range(1 << c):
            coef.append(sum((1 - 2 * Phi[g]) * (1 - 2 * (bin(a & g).count('1') & 1)) for g in range(1 << c)) / 2 ** c)
        worstF = max(worstF, sum(abs(x) for x in coef) / 2 ** (c / 2))
        Gs = [truth(N, rand_poly(rng, N, 2, rng.randint(2, 8))) for _ in range(c)]
        mu0 = [rng.random() for _ in range(1 << N)]; z = sum(mu0); mu0 = [x / z for x in mu0]
        mu1 = [rng.random() ** 3 for _ in range(1 << N)]; z = sum(mu1); mu1 = [x / z for x in mu1]

        def adv(f):
            return abs(sum((mu1[x] - mu0[x]) * (1 - 2 * f(x)) for x in range(1 << N))) / 2
        def g_of(x):
            return sum(Gs[i][x] << i for i in range(c))
        lhs = adv(lambda x: Phi[g_of(x)])
        rhs = 2 ** (c / 2) * max(adv(lambda x, a=a: bin(a & g_of(x)).count('1') & 1) for a in range(1 << c))
        worst = max(worst, lhs - rhs)
    print("X2 LOW-R3: max sum|Phi^| / 2^(c/2) = %.4f (<= 1); max adv(Phi(G)) - 2^(c/2) max_a adv(a.G) = %.2e (<= 0),"
          " 40 cases with arbitrary measures" % (worstF, worst))
    bad = 0
    for case in range(50):
        masks = rand_poly(rng, N, 3, rng.randint(3, 12))
        w = rng.randrange(N)
        t = truth(N, masks)
        for x in range(1 << N):
            A = t[x | (1 << w)] ^ t[x & ~(1 << w)]
            if t[x] != (((x >> w & 1) ^ 1) & A) ^ t[x | (1 << w)]:
                bad += 1
    print("X2 identity P = (x_w + 1) dP/dx_w + P_(w=1): mismatches = %d" % bad)


def M_rows(N, top, hs):
    """alternating matrix of the quadratic part of D_h1 .. D_hj P, from the monomials of degree j + 2 (bitmasks)"""
    j = len(hs)
    rows = [0] * N
    for m in top:
        vs = [i for i in range(N) if m >> i & 1]
        for a, b in itertools.combinations(vs, 2):
            rest = [v for v in vs if v != a and v != b]
            e = 0
            for perm in itertools.permutations(rest):
                pr = 1
                for d in range(j):
                    pr &= hs[d] >> perm[d] & 1
                e ^= pr
            if e:
                rows[a] ^= 1 << b
                rows[b] ^= 1 << a
    return rows


def block(rows, S, N):
    idx = [i for i in range(N) if S >> i & 1]
    return rank([sum(1 << t for t, jx in enumerate(idx) if rows[i] >> jx & 1) for i in idx])


def X3():
    rng = random.Random(13)
    for d, N, ncase in ((2, 8, 8), (3, 8, 8), (4, 6, 6)):
        worst = 0.0; worstK = 0.0
        for case in range(ncase):
            masks = rand_poly(rng, N, d, rng.randint(2, 10))
            masks = sorted(set(masks) ^ {sum(1 << i for i in rng.sample(range(N), d))})
            if not any(bin(m).count('1') == d for m in masks):
                continue
            top = [m for m in masks if bin(m).count('1') == d]
            t = truth(N, masks)
            p = rng.choice([P0, 0.05, 0.3, 0.5]); q = 2 * p
            E = 1 << rng.randrange(N)
            for planted in (0, 1):
                fixed = E if planted else 0
                lhs = abs(bias_p(N, t, p, fixed)) ** (2 ** (d - 2))
                nfree = N - bin(fixed).count('1')
                rhs = 0.0
                for S in range(1 << N):
                    if S & fixed:
                        continue
                    k = bin(S).count('1')
                    w = q ** k * (1 - q) ** (nfree - k)
                    subs = list(submasks(S))
                    acc = 0.0
                    for hs in itertools.product(subs, repeat=d - 2):
                        acc += 2.0 ** (-block(M_rows(N, top, hs), S, N) / 2)
                    rhs += w * acc / len(subs) ** (d - 2)
                if planted:
                    worstK = max(worstK, lhs / rhs)
                else:
                    worst = max(worst, lhs / rhs)
        print("X3 SPARSE-VDC d = %d, N = %d: max |bias_p P|^(2^(d-2)) / E 2^(-rank M[S,S]/2) = %.4f; planted form"
              " (one coordinate set to 1): %.4f (both <= 1)" % (d, N, worst, worstK))


def tri_counts(g):
    """counts[(a, r)] = number of states with |S| = a, rank r, each weighted by 1 (state = h / S - h / out);
    returned as counts by (number in h, number in S - h, rank)"""
    E = list(itertools.combinations(range(g), 2))
    idx = {e: i for i, e in enumerate(E)}
    tris = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(g), 3)]
    n = len(E)
    cnt = {}
    for state in itertools.product((0, 1, 2), repeat=n):      # 0 out, 1 in S - h, 2 in h
        rows = [0] * n
        for (x, y, z) in tris:
            for c, a, b in ((x, y, z), (y, x, z), (z, x, y)):
                if state[c] == 2 and state[a] and state[b]:
                    rows[a] ^= 1 << b
                    rows[b] ^= 1 << a
        r = rank([rows[i] for i in range(n) if state[i]])
        key = (state.count(2), state.count(1), r)
        cnt[key] = cnt.get(key, 0) + 1
    return n, cnt


def X4():
    getcontext().prec = 40
    p = (Decimal(-2)).exp()
    half = Decimal(2).sqrt()
    phis = {}
    for g in (3, 4, 5):
        n, cnt = tri_counts(g)
        assert sum(cnt.values()) == 3 ** n
        val = Decimal(0)
        for (ih, isx, r), c in cnt.items():
            val += Decimal(c) * p ** (ih + isx) * (1 - 2 * p) ** (n - ih - isx) / half ** r
        phis[g] = val
        ranks = sorted({k[2] for k in cnt})
        print("X4 phi(%d) = %.12f  (states %d, ranks occurring %s), ln(phi)/g = %.5f" % (g, val, 3 ** n, ranks, float(val.ln()) / g))
    lp = float(phis[5].ln())
    for eps in (0.1, 0.01):
        m = math.ceil(2 * math.log(eps) / lp - 1e-12)
        print("X4 TRI-GROUP: phi(5)^(m/2) <= %.2f iff m >= %d, i.e. n - k >= %d (value at m: %.5f, at m - 1: %.5f)"
              % (eps, m, 5 * m, math.exp(lp * m / 2), math.exp(lp * (m - 1) / 2)))
    # exact |bias_p t|^2 on K_5 and K_6
    for g in (5, 6):
        E = list(itertools.combinations(range(g), 2))
        idx = {e: i for i, e in enumerate(E)}
        masks = [(1 << idx[(a, b)]) | (1 << idx[(a, c)]) | (1 << idx[(b, c)]) for a, b, c in itertools.combinations(range(g), 3)]
        t = truth(len(E), masks)
        b = bias_p(len(E), t, P0)
        print("X4 triangle parity on K_%d: |bias_p| = %.4f, |bias_p|^2 = %.6f <= phi(5)^floor(%d/5) = %.6f"
              % (g, abs(b), b * b, g, float(phis[5])))
    pp = P0
    beta = 1 - 2 * pp * pp * (1 - 2 ** -0.5)
    C = pp * beta / (beta - 1 + pp) / beta          # E <= C * beta^(n1 - 1)
    print("X4 single star: beta = %.6f, ln beta = %.5f, E <= %.4f beta^(n1 - 1), adv <= %.4f exp(-%.6f (n1 - 1))"
          % (beta, math.log(beta), C, math.sqrt(C), -math.log(beta) / 2))
    for eps in (0.1, 0.01):
        n1 = 2
        while math.sqrt(C) * beta ** ((n1 - 1) / 2) > eps:
            n1 += 1
        print("X4 single star: adv <= %.2f from n - k = %d; E-bound at n1 = 12, 16, 20: %.5f, %.5f, %.5f"
              % (eps, n1, C * beta ** 11, C * beta ** 15, C * beta ** 19))


def X5():
    rng = random.Random(15)
    for n in (12, 16, 20):
        E = list(itertools.combinations(range(n), 2))
        idx = {e: i for i, e in enumerate(E)}
        tris = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]
        T = 300
        acc = 0.0; acc2 = 0.0
        for _ in range(T):
            st = [0] * len(E)
            for i in range(len(E)):
                u = rng.random()
                st[i] = 2 if u < P0 else (1 if u < 2 * P0 else 0)
            rows = {}
            for (x, y, z) in tris:
                if st[x] and st[y] and st[z]:
                    for c, a, b in ((x, y, z), (y, x, z), (z, x, y)):
                        if st[c] == 2:
                            rows[a] = rows.get(a, 0) ^ (1 << b)
                            rows[b] = rows.get(b, 0) ^ (1 << a)
            f = 2.0 ** (-rank(rows.values()) / 2)
            acc += f; acc2 += f * f
        mean = acc / T
        print("X5 n = %d: E 2^(-rank M_h[S,S]/2) = %.5f +- %.5f (300 samples); ln/n = %.4f"
              % (n, mean, math.sqrt(max(acc2 / T - mean * mean, 0) / T), math.log(mean) / n), flush=True)


if __name__ == "__main__":
    for name in (sys.argv[1:] or ["X1", "X2", "X3", "X4", "X5"]):
        globals()[name]()
