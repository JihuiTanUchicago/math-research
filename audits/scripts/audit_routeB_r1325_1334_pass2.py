#!/usr/bin/env python3
# Second AI audit, run 361, pass 2 of proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1325 to 1334
# (proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 185 to 194).  Standard library only.
#  Part A (Section 185): the FULL traces tr(A^L), L = 3..6, by enumeration of closed-walk patterns
#          (set partitions of the positions), exact rationals, exact derivative in p.  The run 90 audit
#          computed the L-cycle part only for L >= 5; the author's script uses the identity
#          tr(A^4) = 8 #C4 + 2 sum d^2 - 2 #E.  Here nothing but the definition of the trace is used.
#  Part B (Section 191): K_s table, all nine (s, n), columns v_0 = 5 AND v_0 = 7 (v_0 = 7 was never
#          recomputed), decimal arithmetic at 120 digits, Newton error by two formulas (TAILF weights
#          and Lagrange form).
#  Part C (Section 193 Part A): max-degree table including the row n = 1e6 (never recomputed), decimal
#          arithmetic, exact binomial coefficients, analytic Russo derivative instead of a difference quotient.
#  Part D: B(k, v_0) of Section 188 and gamma_l of Section 192 from the definitions (cheap re-check).
import sys, math, time
from fractions import Fraction as F
from itertools import combinations
from decimal import Decimal as D, getcontext
from math import comb
getcontext().prec = 120
t00 = time.time()

def ff(n, d):
    r = 1
    for i in range(d): r *= (n - i)
    return r

def patterns(L):
    # restricted growth strings of length L with cyclically consecutive labels distinct
    out = []
    def rec(pref, mx):
        if len(pref) == L:
            if pref[-1] != pref[0]: out.append(tuple(pref))
            return
        for c in range(mx + 2):
            if c != pref[-1]: rec(pref + [c], max(mx, c))
    rec([0], 0)
    return out

def trace_poly(L):
    # list of (d, edges) for each pattern
    res = []
    for w in patterns(L):
        d = max(w) + 1
        E = set()
        for i in range(L):
            a, b = w[i], w[(i + 1) % L]
            E.add((min(a, b), max(a, b)))
        res.append((d, sorted(E)))
    return res

def partA():
    print("Part A: full traces tr(A^L) (Section 185)")
    table = {200: (680, 69.3, 55.1), 1000: (1050, 26.7, 20.4), 5000: (1625, 10.4, 7.84), 20000: (2175, 4.06, 3.05)}
    ok = True
    for n in [200, 1000, 5000, 20000]:
        k = int(2 * math.log(n, 2)) + 2
        p = F(1, 2); Delta = F(1, 10); N = F(n * (n - 1), 2)
        pp = p - F(k * (k - 1), 2) * (1 - p) / N
        line = []
        for L in [3, 4, 5, 6]:
            pats = trace_poly(L)
            E0 = sum(ff(n, d) * p ** len(E) for d, E in pats)
            dE = sum(ff(n, d) * len(E) * p ** (len(E) - 1) for d, E in pats)
            Ep = F(0)
            for d, E in pats:
                for j in range(d + 1):
                    for S in combinations(range(d), j):
                        Sset = set(S)
                        out = sum(1 for a, b in E if not (a in Sset and b in Sset))
                        Ep += ff(k, j) * ff(n - k, d - j) * pp ** out
            proxy = N * abs(Ep - E0) / (Delta * dE)
            line.append((L, float(proxy), float(proxy / (F(k ** 3) / (Delta * n))), 1 if Ep > E0 else -1))
        edge = float(F(k * (k - 1), 2) * (1 - p) / Delta)
        print(f"  n={n} k={k} edge scale {edge:.5g} | " + " | ".join(f"L={L}: {x:.4g} (ratio to k^3/(Delta n) {r:.3f}, sign {s:+d})" for L, x, r, s in line))
        e, t3, t4 = table[n]
        good = abs(edge - e) < 0.6 and abs(line[0][1] - t3) <= 0.006 * t3 and abs(line[1][1] - t4) <= 0.006 * t4
        ok &= good
    print("  printed table (edge scale, tr(A^3), tr(A^4)) reproduced from the definition of the trace:", ok)
    return ok

SQ2PI = (D(2) * D("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651328230664709384460955058223172535940812848111745")).sqrt()
def ncdf(x):
    # Taylor series, fine for |x| < 6 at this precision
    x = D(x); s = D(0); term = x; m = 0
    while True:
        s += term / (2 * m + 1)
        m += 1
        term = -term * x * x / (2 * m)
        if abs(term) < D(10) ** -115: break
    return D(1) / 2 + s / SQ2PI

def beta_w(k, v0):
    return [comb(k, i) * (-1) ** (v0 - i) * comb(k - i - 1, v0 - i - 1) for i in range(v0)]

def newton_tailf(a, k, v0):
    return a[k] + sum(b * a[i] for i, b in enumerate(beta_w(k, v0)))

def newton_lagrange(a, k, v0):
    tot = D(0)
    for i in range(v0):
        w = F(1)
        for j in range(v0):
            if j != i: w *= F(k - j, i - j)
        tot += a[i] * w.numerator / w.denominator
    return a[k] - tot

def sci(x): return f"{float(x):.3g}"

def partB():
    print("Part B: K_s table of Section 191, v_0 = 5 and 7 (decimal, 120 digits)")
    printed = {(4, 10**3): (0.0529, 564, 0.117, 3.0e-3), (4, 10**4): (0.0087, 5.6e3, 5.4e-3, 2.7e-5), (4, 10**5): (0.0014, 5.6e4, 2.5e-4, 2.1e-7),
               (5, 10**3): (0.0538, 564, 0.119, 5.2e-3), (5, 10**5): (0.0014, 5.6e4, 2.5e-4, 3.1e-7),
               (6, 10**3): (0.0548, 564, 0.112, 7.9e-3), (6, 10**5): (0.0014, 5.6e4, 2.5e-4, 4.1e-7)}
    ok = True; rows = {}
    for s in [4, 5, 6]:
        for n in [10**3, 10**4, 10**5]:
            k = int(round(2 * math.log(n))); N = n * (n - 1) // 2
            cs = comb(s, 2)
            sig = (D(N) / 4).sqrt() * comb(n - 2, s - 2) / D(2) ** (cs - 1)
            a = []
            for i in range(k + 1):
                mu = F(0)
                for j in range(2, min(i, s) + 1):
                    mu += comb(i, j) * comb(n - i, s - j) * F(1, 2 ** (cs - comb(j, 2))) * (1 - F(1, 2 ** comb(j, 2)))
                a.append(ncdf(D(mu.numerator) / D(mu.denominator) / sig))
            I = D(N) * comb(n - 2, s - 2) / D(2) ** (cs - 1) / sig / SQ2PI
            vals = []
            for v0 in [5, 7]:
                e1 = newton_tailf(a, k, v0); e2 = newton_lagrange(a, k, v0)
                assert abs(e1 - e2) <= abs(e1) * D(10) ** -60 + D(10) ** -100, (e1, e2)
                vals.append(abs(e1) * N / (1 + I))
            adv = a[k] - a[0]
            rows[(s, n)] = (adv, I, vals[0], vals[1])
            msg = ""
            if (s, n) in printed:
                pa = printed[(s, n)]
                rel = [abs(float(x) - y) / y for x, y in zip((adv, I, vals[0], vals[1]), pa)]
                good = rel[0] < 0.04 and rel[1] < 0.01 and rel[2] < 0.02 and rel[3] < 0.02
                ok &= good; msg = f"  printed {pa} agree={good}"
            print(f"  s={s} n={n} k={k} adv={sci(adv)} I={sci(I)} v0=5: {sci(vals[0])} v0=7: {sci(vals[1])}{msg}")
    # sentence 'the s = 5 and 6 rows at n = 1e4 match s = 4 to three digits'
    for s in [5, 6]:
        r = [float(rows[(s, 10**4)][c] / rows[(4, 10**4)][c]) for c in range(4)]
        print(f"  s={s}, n=1e4 over s=4, n=1e4 (adv, I, v0=5, v0=7): " + ", ".join(f"{x:.4f}" for x in r))
    # decay exponents per decade
    for s in [4]:
        for c, nm in [(2, "v0=5"), (3, "v0=7")]:
            e = [math.log10(float(rows[(s, 10**(t + 1))][c] / rows[(s, 10**t)][c])) for t in [3, 4]]
            print(f"  s=4 {nm}: log10 ratio per decade of n: {e[0]:.2f}, {e[1]:.2f}")
    print("  printed entries reproduced:", ok)
    return ok

def pmf_half(Nn, d):
    if d < 0 or d > Nn: return D(0)
    c = comb(Nn, d); sh = max(0, c.bit_length() - 420)
    return D(c >> sh) * D(2) ** (sh - Nn)

def q_half(Nn, d):
    if d <= 0: return D(1)
    t = pmf_half(Nn, d); tot = D(0); j = d
    while j <= Nn and t > tot * D(10) ** -100:
        tot += t; t = t * (Nn - j) / (j + 1); j += 1
    return tot

def partC():
    print("Part C: max-degree table of Section 193 Part A (decimal, exact binomial coefficients)")
    printed = {10**3: (14, 551, 0.0124, 73.7, 38.0, 1.58, 0.046), 10**4: (18, 5191, 5.8e-4, 277, 27.9, 0.49, 9.0e-4),
               10**5: (23, 50688, 2.9e-5, 992, 19.9, 0.095, 1.0e-4), 10**6: (28, 502414, 1.4e-6, 3474, 12.3, 0.012, 3.2e-6)}
    ok = True
    for n in [10**3, 10**4, 10**5, 10**6]:
        t0 = time.time()
        N = n * (n - 1) // 2; k = int(round(2 * math.log(n)))
        lo, hi = n // 2, n - 1
        # float bisection with the normal approximation to bracket, then exact decision
        def above(mid): return 1 - (-(n * q_half(n - 1, mid))).exp() > D(1) / 2
        # narrow the bracket first (monotone in mid)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if above(mid): lo = mid
            else: hi = mid
        d = hi
        def prof(i): return 1 - (-((n - i) * q_half(n - 1, d) + i * q_half(n - i, d - (i - 1)))).exp()
        a = [prof(i) for i in range(k + 1)]
        # Russo: d/dp [1 - exp(-n q_{n-1}(d, p))] = exp(-n q) n (n-1) Pr[Bin(n-2, p) = d-1]
        I = (-(n * q_half(n - 1, d))).exp() * n * (n - 1) * pmf_half(n - 2, d - 1)
        vals = []
        for v0 in [3, 5, 7]:
            e1 = newton_tailf(a, k, v0); e2 = newton_lagrange(a, k, v0)
            assert abs(e1 - e2) <= abs(e1) * D(10) ** -40 + D(10) ** -90
            vals.append(abs(e1) * N / (1 + I))
        adv = a[k] - a[0]
        pr = printed[n]
        got = (k, d, adv, I) + tuple(vals)
        rel = [abs(float(x) - y) / y for x, y in zip(got[2:], pr[2:])]
        good = k == pr[0] and d == pr[1] and all(r < 0.06 for r in rel)
        ok &= good
        ratio = math.sqrt(n / math.log(n)) / (k * N ** 0.2)
        print(f"  n={n} k={k} d={d} adv={sci(adv)} I={sci(I)} v0=3: {sci(vals[0])} v0=5: {sci(vals[1])} v0=7: {sci(vals[2])}"
              f"  printed {pr} agree={good}; sqrt(n/ln n)/(k N^(1/5)) = {ratio:.3f}  [{time.time()-t0:.0f} s]", flush=True)
    print("  printed entries reproduced:", ok)
    return ok

def partD():
    print("Part D: B(k, v_0) (Section 188) and gamma_l (Section 192) from the definitions")
    def B(k, v0): return 1 + sum(comb(k, i) * comb(k - i - 1, v0 - i - 1) for i in range(v0))
    exp = {3: [98, 450, 1922, 7938], 5: [770, 25090, 537602, 9840642]}
    ok = all([B(k, v0) for k in [8, 16, 32, 64]] == exp[v0] for v0 in exp)
    b7 = [B(k, 7) for k in [8, 16, 32, 64]]
    print("  B(k,7) =", b7, " (printed 770, 397826, 5.2e7, 4.6e9)")
    ok &= b7[0] == 770 and b7[1] == 397826 and abs(b7[2] / 5.2e7 - 1) < 0.02 and abs(b7[3] / 4.6e9 - 1) < 0.02
    def gam(k, v0):
        b = beta_w(k, v0)
        assert 1 + sum(b) == 0
        return [1 + sum(b[l:]) for l in range(1, v0)]
    g5 = gam(16, 5); g7 = gam(16, 7)
    print("  gamma (v0=5, k=16) =", g5, "; (v0=7, k=16) =", g7)
    ok &= g5 == [1365, -4459, 4901, -1819] and g7 == [5005, -27027, 58773, -64427, 35673, -8007]
    mx = [max(abs(x) for x in gam(k, 5)) for k in [12, 24, 32]]
    print("  max |gamma| (v0=5) at k = 12, 24, 32:", mx, "(printed 1266, 29855, 102921)")
    ok &= mx == [1266, 29855, 102921]
    # examples of Section 192 at k = 16, v0 = 5
    k, v0 = 16, 5
    b = beta_w(k, v0)
    def err(a): return a[k] + sum(b[i] * a[i] for i in range(v0))
    ex = [("C(i,2)", [comb(i, 2) for i in range(k + 1)]), ("step at 6", [int(i >= 6) for i in range(k + 1)]), ("step at 3", [int(i >= 3) for i in range(k + 1)])]
    for nm, a in ex: print(f"  {nm}: delta = {a[k]-a[0]}, err = {err(a)}")
    ok &= [err(a) for _, a in ex] == [0, 1, 4901]
    print("  all printed values reproduced:", ok)
    return ok

parts = sys.argv[1:] or ["A", "B", "C", "D"]
res = {}
for P in parts:
    res[P] = {"A": partA, "B": partB, "C": partC, "D": partD}[P]()
    sys.stdout.flush()
print("SUMMARY", res, f"{time.time()-t00:.0f} s")
