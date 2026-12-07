#!/usr/bin/env python3
# Audit run 88 (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 165 to 169
# (R358 CHF, R359 MESO, R360 DEC1, R361 PAR). Python 3 standard library only.
# Usage: python3 audit_r1305_r1309_fourier_triangle.py [chf|tmb|win|dec|rate|par|all]
import sys, math, cmath, itertools, random
from fractions import Fraction
from math import comb, pi

def binom_pmf(M, p):
    return [math.exp(math.lgamma(M + 1) - math.lgamma(k + 1) - math.lgamma(M - k + 1) + k * math.log(p) + (M - k) * math.log(1 - p))
            for k in range(M + 1)]

def integrate(f, a, b, n=20000):  # midpoint rule
    h = (b - a) / n
    return h * sum(f(a + (i + 0.5) * h) for i in range(n))

# ---------------------------------------------------------------- CHF (R358)
def mode_chf():
    print("chf: Lemma CHF for X = Bin(M, 1/2): |phi(theta)| = |cos(theta/2)|^M <= exp(-M theta^2 / 8) on [-pi, pi]")
    print("     (c sigma^2 = M/8, theta_0 = pi, eps = 0): bound Gamma((j+1)/2) / (2 pi (M/8)^((j+1)/2))")
    for M in (50, 400):
        w = binom_pmf(M, 0.5)
        worst = 0.0
        for j in range(0, 9):
            d = list(w) + [0.0] * (j + 1)
            lhs = max(abs(sum((-1)**(j - k) * comb(j, k) * (d[x + k] if 0 <= x + k <= M else 0.0)
                              for k in range(j + 1))) for x in range(-j, M + 1))
            rhs = math.gamma((j + 1) / 2) / (2 * pi * (M / 8)**((j + 1) / 2))
            worst = max(worst, lhs / rhs)
        print(f"     M = {M}: max over j <= 8 of (max_x |Delta^j w|) / bound = {worst:.4f}  (must be <= 1)")
    # check of the Gaussian moment integral
    for j in (0, 1, 2, 5):
        a = 3.7
        num = integrate(lambda t: abs(t)**j * math.exp(-a * t * t), -12, 12, 200000)
        print(f"     int |t|^{j} exp(-a t^2) dt: numeric {num:.8f}, Gamma((j+1)/2) a^(-(j+1)/2) = {math.gamma((j+1)/2) * a**(-(j+1)/2):.8f}")

# ------------------------------------------------- truncated Moebius bound (used by MESO)
def mode_tmb():
    print("tmb: tail(h) = sum_{|U| >= v0} mu_h(U) for REAL h on subsets of K: sup over |h| <= 1 equals")
    print("     1 + sum_{j < v0} C(k, j) C(k - j - 1, v0 - 1 - j); compare with 2^v0 C(k, v0)")
    bad = 0
    for k in range(1, 41):
        for v0 in range(1, k + 1):
            s = 1 + sum(comb(k, j) * comb(k - j - 1, v0 - 1 - j) for j in range(v0))
            if s > 2**v0 * comb(k, v0): bad += 1
    print(f"     violations for 1 <= v0 <= k <= 40: {bad}")
    # direct check of the formula by Moebius inversion, k = 6
    k = 6; rnd = random.Random(1)
    for v0 in (2, 4):
        h = [rnd.uniform(-1, 1) for _ in range(1 << k)]
        mu = h[:]
        for i in range(k):
            for U in range(1 << k):
                if U >> i & 1: mu[U] -= mu[U ^ (1 << i)]
        t1 = sum(mu[U] for U in range(1 << k) if bin(U).count("1") >= v0)
        t2 = h[-1] - sum(h[U] * (-1)**(v0 - 1 - bin(U).count("1")) * comb(k - bin(U).count("1") - 1, v0 - 1 - bin(U).count("1"))
                         for U in range(1 << k) if bin(U).count("1") < v0)
        print(f"     k = 6, v0 = {v0}: Moebius tail {t1:+.10f}, closed formula {t2:+.10f}")

# ------------------------------------------------- window error (Fourier form of Section 167)
def mode_win():
    print("win: Fourier form of the window error (Section 167), as stated:")
    print("     sup |Pr[a < Z <= a+l] - (G(a+l) - G(a))| <= (1/2pi)[X int_{|th|<=th1} |phi - ghat| + pi int_{th1<=|th|<=pi} (|phi| + |ghat|)/|th|]")
    # Counterexample 1: band-limited density. G'(y) = (1/2pi) (sin(y/2)/(y/2))^2, ghat(theta) = max(0, 1 - |theta|),
    # Z with Pr[Z = y] = G'(y) (Poisson summation: ghat supported in [-1, 1], so phi = ghat on [-pi, pi]).
    gp = lambda y: (1 / (2 * pi)) * (1.0 if y == 0 else (math.sin(y / 2) / (y / 2))**2)
    tot = sum(gp(y) for y in range(-200000, 200001))
    phi1 = sum(gp(y) * math.cos(1.0 * y) for y in range(-200000, 200001))
    phi05 = sum(gp(y) * math.cos(0.5 * y) for y in range(-200000, 200001))
    lhs = abs(gp(0) - integrate(gp, -1, 0, 20000))
    print(f"     (1) Fejer law: sum_y G'(y) = {tot:.6f}, phi(0.5) = {phi05:.6f} (ghat = 0.5), phi(1) = {phi1:.6f} (ghat = 0)")
    print(f"         a = -1, l = 1, theta_1 = pi: left side = |G'(0) - int_-1^0 G'| = {lhs:.6f}; stated right side = 0")
    # Counterexample 2: Z = Bin(M, 1/2), G = N(M/2, M/4), theta_1 = pi.
    for M, X in ((400, 5), (1600, 10), (6400, 20)):
        w = binom_pmf(M, 0.5); mu = M / 2; s = math.sqrt(M) / 2
        G = lambda x: 0.5 * (1 + math.erf((x - mu) / (s * math.sqrt(2))))
        cum = [0.0]
        for v in w: cum.append(cum[-1] + v)   # cum[k] = Pr[Z <= k-1]
        F = lambda x: cum[min(max(x + 1, 0), M + 1)]
        lhs = max(abs((F(a + l) - F(a)) - (G(a + l) - G(a))) for a in range(int(mu - 6 * s), int(mu + 6 * s)) for l in range(0, X + 1))
        phi = lambda t: math.cos(t / 2)**M          # centred characteristic function (real)
        gh = lambda t: math.exp(-s * s * t * t / 2)
        I1 = integrate(lambda t: abs(phi(t) - gh(t)), -pi, pi, 40000)
        stated = X * I1 / (2 * pi)
        extra = (X / 2) * integrate(lambda t: abs(t) * gh(t), -pi, pi, 40000) / (2 * pi) \
                + 2 * 2 * integrate(lambda t: gh(t) / t, pi, 60, 40000) / (2 * pi)
        print(f"     (2) Bin({M}, 1/2) vs Gaussian, X = {X}, theta_1 = pi: left side {lhs:.3e}; stated right side {stated:.3e};"
              f" corrected right side (two more terms) {stated + extra:.3e}; X / (2 pi sigma^2) = {X / (2 * pi * s * s):.3e}")

# ------------------------------------------------- DEC1 (R360)
def dec_exact(n, m, pnum, pden, coeffL, coefStar, grid):
    """exact |E e^{i th (T+L)}|^2, D_stated (factor 2 theta) and D_correct (factor theta); vertex v = 0,
    A = {1..m}, B = {m+1..n-1}; L = sum of coeffL[pair] x_pair over pairs not touching v plus coefStar[u] y_u."""
    p = pnum / pden; q = 1 - p
    V = list(range(n)); pairs = list(itertools.combinations(V, 2)); P = len(pairs); idx = {e: i for i, e in enumerate(pairs)}
    tris = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(V, 3)]
    dist = {}
    for g in range(1 << P):
        k = bin(g).count("1"); pr = p**k * q**(P - k)
        val = sum(1 for (i, j, l) in tris if g >> i & 1 and g >> j & 1 and g >> l & 1)
        for e, i in idx.items():
            if g >> i & 1:
                val += coefStar[e[1]] if e[0] == 0 else coeffL[e]
        dist[val] = dist.get(val, 0.0) + pr
    A = list(range(1, m + 1)); B = list(range(m + 1, n))
    # law of the vector (a_u)_{u in B}
    alaw = {}
    for y in itertools.product((0, 1), repeat=m):
        for y2 in itertools.product((0, 1), repeat=m):
            pry = 1.0
            for t in y + y2: pry *= p if t else q
            d = [y[i] - y2[i] for i in range(m)]
            for z in itertools.product((0, 1), repeat=m * len(B)):
                prz = 1.0
                for t in z: prz *= p if t else q
                a = tuple(sum(z[ub * m + i] * d[i] for i in range(m)) for ub in range(len(B)))
                alaw[a] = alaw.get(a, 0.0) + pry * prz
    out = []
    for th in grid:
        ph = sum(pr * cmath.exp(1j * th * v) for v, pr in dist.items())
        Ds = sum(pr * math.prod(abs(q + p * cmath.exp(2j * th * au)) for au in a) for a, pr in alaw.items())
        Dc = sum(pr * math.prod(abs(q + p * cmath.exp(1j * th * au)) for au in a) for a, pr in alaw.items())
        out.append((th, abs(ph)**2, Ds, Dc))
    return out

def mode_dec():
    print("dec: Lemma DEC1 (R360), exact enumeration. stated: |phi|^2 <= E prod |q + p e^(2 i theta a_u)|;")
    print("     auditor: |phi|^2 <= E prod |q + p e^(i theta a_u)| (each triangle through v is counted once in Q)")
    grid = [k * pi / 48 for k in range(1, 49)]
    rnd = random.Random(88)
    for (n, m, pn, pd, pert) in ((3, 1, 1, 2, 0), (4, 1, 1, 2, 0), (4, 2, 1, 2, 0), (5, 2, 1, 2, 0), (5, 2, 1, 3, 0),
                                 (6, 2, 1, 2, 0), (6, 3, 1, 2, 0), (5, 2, 1, 2, 1), (6, 3, 1, 2, 1), (6, 2, 2, 3, 1)):
        pairs = list(itertools.combinations(range(n), 2))
        cL = {e: (rnd.randint(-3, 3) if pert else 0) for e in pairs}
        cS = [rnd.randint(-3, 3) if pert else 0 for _ in range(n)]
        res = dec_exact(n, m, pn, pd, cL, cS, grid)
        vs = [(ph - Ds, th, ph, Ds) for th, ph, Ds, Dc in res if ph > Ds + 1e-12]
        vc = [(ph - Dc) for th, ph, Ds, Dc in res if ph > Dc + 1e-12]
        w = max(vs) if vs else None
        s = f"     n = {n}, |A| = {m}, p' = {pn}/{pd}, perturbation {'random (pairs off v and star of v)' if pert else 'none'}: "
        s += f"stated bound violated at {len(vs)}/48 grid points"
        if w: s += f" (worst theta = {w[1]:.4f}: |phi|^2 = {w[2]:.6f} > D_stated = {w[3]:.6f})"
        s += f"; corrected bound violated at {len(vc)}/48"
        print(s)
    r = dec_exact(3, 1, 1, 2, {e: 0 for e in itertools.combinations(range(3), 2)}, [0] * 3, [pi / 2, pi])
    for th, ph, Ds, Dc in r:
        print(f"     n = 3, theta = {th:.4f}: |phi|^2 = {ph:.6f}, D_stated = {Ds:.6f}, D_corrected = {Dc:.6f}")

# ------------------------------------------------- rate bound for the corrected D (auditor Lemma DEC1'')
def rate_bound(m, nb, p, th):
    q = 1 - p; c = p * q
    return math.exp(-c * m / 4) + math.exp(-c * nb * (1 - math.exp(-2 * c * c * m * th * th / pi**2)))

def mode_rate():
    print("rate: corrected D(theta) = E prod_{u in B} |q + p e^(i theta a_u)| at p' = 1/2 (Monte Carlo, 2000 samples) against the")
    print("      auditor bound exp(-pq m/4) + exp(-pq |B| (1 - exp(-2 (pq)^2 m theta^2 / pi^2))); columns: theta, -log D / n, -log bound / n")
    rnd = random.Random(1308)
    thetas = [0.03, 0.1, 0.3, 1.0, pi / 3, pi / 2, 2.0, 3.0, pi]
    for n in (30, 60, 120):
        m = (n - 1) // 2; nb = n - 1 - m; S = 2000
        acc = [0.0] * len(thetas)
        for _ in range(S):
            y1 = rnd.getrandbits(m); y2 = rnd.getrandbits(m)
            plus = y1 & ~y2; minus = y2 & ~y1
            a = []
            for _u in range(nb):
                z = rnd.getrandbits(m)
                a.append(bin(z & plus).count("1") - bin(z & minus).count("1"))
            for i, th in enumerate(thetas):
                pr = 1.0
                for au in a:
                    pr *= abs(math.cos(th * au / 2))
                    if pr < 1e-300: break
                acc[i] += pr
        row = []
        ok = True
        for i, th in enumerate(thetas):
            D = acc[i] / S; b = rate_bound(m, nb, 0.5, th)
            if D > b * 1.05: ok = False
            row.append(f"{th:.3g}: {(-math.log(D) / n if D > 0 else float('inf')):.3f} / {-math.log(b) / n:.4f}")
        print(f"      n = {n}: " + "; ".join(row) + f"   bound holds: {ok}")
    # exact check of the rate bound on small cases
    worst = 0.0
    for (n, m, pn, pd) in ((5, 2, 1, 2), (6, 3, 1, 2), (6, 2, 1, 3), (6, 3, 2, 3)):
        res = dec_exact(n, m, pn, pd, {e: 0 for e in itertools.combinations(range(n), 2)}, [0] * n, [k * pi / 48 for k in range(1, 49)])
        for th, ph, Ds, Dc in res:
            worst = max(worst, Dc / rate_bound(m, n - 1 - m, pn / pd, th))
    print(f"      exact small cases (n = 5, 6; p' = 1/2, 1/3, 2/3): max D_corrected / bound = {worst:.4f} (must be <= 1)")

# ------------------------------------------------- PAR (R361)
def gf2_rank(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1; low = x & -x
            rows = [y ^ x if y & low else y for y in rows]
    return r

def alt_count(m, r2):  # number of alternating m x m matrices over GF(2) of rank r2 = 2r
    r = r2 // 2; num = Fraction(1)
    for i in range(1, r + 1): num *= Fraction(2**(2 * i - 2), 2**(2 * i) - 1)
    for i in range(0, 2 * r): num *= (2**(m - i) - 1)
    assert num.denominator == 1
    return num.numerator

def mode_par():
    print("par: Lemma PAR (R361)")
    # (a) rank distribution of alternating matrices: brute force against the closed formula
    for m in range(2, 7):
        pairs = list(itertools.combinations(range(m), 2)); cnt = {}
        for g in range(1 << len(pairs)):
            rows = [0] * m
            for i, (a, b) in enumerate(pairs):
                if g >> i & 1: rows[a] |= 1 << b; rows[b] |= 1 << a
            rk = gf2_rank(rows); cnt[rk] = cnt.get(rk, 0) + 1
        form = {2 * r: alt_count(m, 2 * r) for r in range(m // 2 + 1)}
        print(f"     m = {m}: brute-force rank counts {dict(sorted(cnt.items()))}; formula agrees: {form == cnt}")
    # (b) exact constant C(m) = 2^(m/2) E 2^(-rank/2)
    best = (0, 0)
    vals = {}
    for m in range(1, 301):
        tot = Fraction(0)
        e = 0.0
        for r in range(m // 2 + 1):
            e += alt_count(m, 2 * r) / 2**comb(m, 2) * 2.0**(-r)
        c = e * 2**(m / 2); vals[m] = c
        if c > best[0]: best = (c, m)
    print("     C(m) = 2^(m/2) E 2^(-rank/2), exact from the formula: " + ", ".join(f"m={m}: {vals[m]:.4f}" for m in (1, 2, 3, 4, 5, 9, 10, 19, 20, 79, 80, 299, 300)))
    print(f"     sup over m <= 300: {best[0]:.4f} at m = {best[1]}")
    # (c) exact E(-1)^T by direct enumeration of all graphs (no reduction), n <= 7
    for n in range(3, 8):
        pairs = list(itertools.combinations(range(n), 2)); P = len(pairs); idx = {e: i for i, e in enumerate(pairs)}
        tm = [(1 << idx[(a, b)]) | (1 << idx[(a, c)]) | (1 << idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]
        s = 0
        for g in range(1 << P):
            t = 0
            for x in tm:
                if g & x == x: t ^= 1
            s += 1 - 2 * t
        bound = sum(alt_count(n - 1, 2 * r) / 2**comb(n - 1, 2) * 2.0**(-r) for r in range((n - 1) // 2 + 1))
        print(f"     n = {n}: E(-1)^T = {s / 2**P:.7f} (direct, all 2^{P} graphs); E 2^(-rank/2) for m = {n-1}: {bound:.7f}; 2^(-(n-1)/2) = {2**(-(n-1)/2):.4f}")

MODES = {"chf": mode_chf, "tmb": mode_tmb, "win": mode_win, "dec": mode_dec, "rate": mode_rate, "par": mode_par}
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    for k, f in MODES.items():
        if which in (k, "all"): f()
