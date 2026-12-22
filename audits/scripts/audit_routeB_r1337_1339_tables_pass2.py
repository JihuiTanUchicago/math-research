#!/usr/bin/env python3
"""Second AI audit, run 360 (row 26c-5zt, pass 2): independent recomputation of the model tables of
Sections 197 (R380), 198 (R381) and 199 (R382) of proofs/MILESTONE_B_FILTERS_CLAUDE.md.

Written from the formulas in the text (the author's scripts need mpmath, absent here). Differences of method:
standard library only (decimal, 90 digits; integers for binomials), Newton error through forward differences
sum_(u >= v0) C(k,u) Delta^u a(0) (the author uses the Lagrange form), binomial tails summed completely,
normal cdf by the Taylor series of erf. The parameter selection rules (d, r, M, t) are those stated in the
text / headers of experiments/s41/r1337_or_rare.py, r1338_subset_cliques.py, r1339_count_local.py.
Usage: python3 audit_routeB_r1337_1339_tables_pass2.py [197] [198] [199] [nmax]
"""
import sys, math
from decimal import Decimal as D, getcontext
from math import comb
getcontext().prec = 90
LN2 = D(2).ln()
H = D(10) ** -15

def newton_err(a, k, v0):
    # sum_{u=v0}^k C(k,u) Delta^u a(0)
    d = list(a[:k + 1]); tot = D(0)
    for u in range(k + 1):
        if u >= v0: tot += comb(k, u) * d[0]
        d = [d[j + 1] - d[j] for j in range(len(d) - 1)]
    return tot

def hyp(n, t, i, r):
    return D(comb(t, r) * comb(n - t, i - r)) / D(comb(n, i))

_qc = {}
def q(Nn, d, p):
    """Pr[Bin(Nn, p) >= d], complete sum."""
    if d <= 0: return D(1)
    if d > Nn: return D(0)
    key = (Nn, d, p)
    if key in _qc: return _qc[key]
    term = D(comb(Nn, d)) * p ** d * (1 - p) ** (Nn - d); tot = D(0); ratio = p / (1 - p)
    for j in range(d, Nn + 1):
        tot += term; term = term * (Nn - j) / (j + 1) * ratio
    _qc[key] = tot
    return tot

def fmt(x): return "%.3g" % float(x)

def sec197(ns):
    print("== Section 197 (R380): OR of rare degree events; columns as in the author's script")
    for n in ns:
        N = n * (n - 1) // 2; k = int(round(2 * math.log(n))); p = D(1) / 2
        for t in sorted(set([int(math.ceil(2 * math.log2(n))), int(round(math.sqrt(n))), n // 4, n // 2])):
            for M in [n, n * n]:
                best = None
                for d in range(t // 2, t):
                    L = M * t * q(t - 1, d, p)
                    if best is None or abs((L / LN2).ln()) < abs((best[1] / LN2).ln()): best = (d, L)
                    if L < LN2 / 50: break
                d = best[0]
                def Lam(i, pp):
                    return M * sum(hyp(n, t, i, r) * ((t - r) * q(t - 1, d, pp) + r * q(t - r, d - r + 1, pp))
                                   for r in range(0, min(i, t) + 1))
                a = [1 - (-Lam(i, p)).exp() for i in range(k + 1)]
                I = ((-Lam(0, p - H)).exp() - (-Lam(0, p + H)).exp()) / (2 * H)
                rat = [fmt(abs(newton_err(a, k, v0)) * N / (1 + I)) for v0 in (5, 7)]
                mono = all(a[i + 1] - a[i] > -D(10) ** -80 for i in range(k))  # Lambda(0) = Lambda(1) exactly: allow rounding
                print(f"n={n} k={k} t={t} M={M} d={d}: a(0)={fmt(a[0])} a(k)-a(0)={fmt(a[k]-a[0])} I={fmt(I)} "
                      f"N|err|/(1+I) v0=5,7: {rat[0]}, {rat[1]} monotone={mono}", flush=True)
                _qc.clear()

def clique_sum(jj, t, r, p):
    return sum(comb(jj, j) * comb(t - jj, r - j) * p ** (comb(r, 2) - comb(j, 2)) for j in range(0, min(jj, r) + 1))

def sec198(ns):
    print("== Section 198 (R381): OR of subset clique events")
    for n in ns:
        N = n * (n - 1) // 2; k = int(round(2 * math.log(n))); L = math.log(n); p0 = D(1) / 2
        for t in sorted(set([int(round(L)), int(round(2 * L)), int(round(4 * L)), int(round(n ** (1 / 3))), int(round(n ** 0.5))])):
            r = 2
            while r + 1 <= t and LN2 / (comb(t, r + 1) * p0 ** comb(r + 1, 2)) <= n * n: r += 1
            M = LN2 / (comb(t, r) * p0 ** comb(r, 2))
            if M < 1: continue
            size = M * comb(t, r)
            def Lam(i, p):
                return M * sum(hyp(n, t, i, rr) * clique_sum(rr, t, r, p) for rr in range(0, min(i, t) + 1))
            a = [1 - (-Lam(i, p0)).exp() for i in range(k + 1)]
            I = ((-Lam(0, p0 - H)).exp() - (-Lam(0, p0 + H)).exp()) / (2 * H)
            rat = [fmt(abs(newton_err(a, k, v0)) * N / (1 + I)) for v0 in (5, 7)]
            # R381: relative size of the degree >= v0 part against (r k / n)^v0 2^C(v0,2)
            rel = [fmt(abs(newton_err(a, k, v0)) / (D(r * k) / n) ** v0 / 2 ** comb(v0, 2)) for v0 in (5, 7)]
            print(f"n={n} k={k} t={t} r={r} M={fmt(M)} size~{fmt(size)}: a(0)={fmt(a[0])} a(k)-a(0)={fmt(a[k]-a[0])} I={fmt(I)} "
                  f"N|err|/(1+I) v0=5,7: {rat[0]}, {rat[1]} | |err|/((rk/n)^v0 2^C(v0,2)): {rel[0]}, {rel[1]}", flush=True)

def ncdf(x):
    # Phi(x) = 1/2 + (1/sqrt(2 pi)) sum_j (-1)^j x^(2j+1) / (2^j j! (2j+1))
    getcontext().prec = 260
    x = D(x); term = x; tot = D(0); j = 0
    while True:
        add = term / (2 * j + 1); tot += add
        if abs(add) < D(10) ** -200 and j > abs(x) * abs(x): break
        j += 1; term = -term * x * x / (2 * j)
    pi = D("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651328230664709384460955058223172535940812848111745028410270193852110555964462294895493038196")
    res = D(1) / 2 + tot / (2 * pi).sqrt()
    getcontext().prec = 90
    return +res

def sec199(ns):
    print("== Section 199 (R382): threshold of a global count of subset clique events, variance models IND / PROJ")
    PI = D("3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679")
    for n in ns:
        N = n * (n - 1) // 2; k = int(round(2 * math.log(n))); p0 = D(1) / 2
        for t in [int(round(2 * math.log(n))), int(round(4 * math.log(n)))]:
            r = min(range(3, t + 1), key=lambda r: abs((comb(t, r) * p0 ** comb(r, 2) / LN2).ln()))
            for M in [n, n * n]:
                def pi_(jj, p): return 1 - (-clique_sum(jj, t, r, p)).exp()
                def mu(i, p): return M * sum(hyp(n, t, i, rr) * pi_(rr, p) for rr in range(0, min(i, t) + 1))
                h = D(10) ** -12; dmu = (mu(0, p0 + h) - mu(0, p0 - h)) / (2 * h); P = pi_(0, p0)
                mus = [mu(i, p0) for i in range(k + 1)]
                for model in ("IND", "PROJ"):
                    var = M * P * (1 - P) + (0 if model == "IND" else p0 * (1 - p0) * dmu ** 2 / N); sig = var.sqrt()
                    a = [ncdf((mus[i] - mus[0]) / sig) for i in range(k + 1)]
                    I = dmu / sig / (2 * PI).sqrt()
                    rat = [fmt(abs(newton_err(a, k, v0)) * N / (1 + I)) for v0 in (5, 7)]
                    print(f"n={n} t={t} r={r} M={M} {model}: pi={fmt(P)} a(k)-a(0)={fmt(a[k]-a[0])} I={fmt(I)} "
                          f"N|err|/(1+I) v0=5,7: {rat[0]}, {rat[1]}", flush=True)

if __name__ == "__main__":
    args = sys.argv[1:]
    nmax = max([int(x) for x in args if int(x) > 199] + [0]) or 5000
    secs = [x for x in args if x in ("197", "198", "199")] or ["197", "198", "199"]
    ns = [n for n in (200, 1000, 5000) if n <= nmax]
    if "198" in secs: sec198(ns)
    if "199" in secs: sec199(ns)
    if "197" in secs: sec197(ns)
