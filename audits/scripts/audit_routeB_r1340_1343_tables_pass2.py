#!/usr/bin/env python3
"""Second AI audit, run 360 (row 26c-5zt, pass 2): independent recomputation of the tables of Sections 200 (T_v),
201 part B (R384) and 203 (R386) of proofs/MILESTONE_B_FILTERS_CLAUDE.md, standard library only (decimal).
Models as stated in the text and in the headers of experiments/s41/r1331_ks_profile.py, r1341_above_omega.py,
r1343_dnf_window.py; Newton errors here through the Lagrange form (the author uses forward differences).
Usage: python3 audit_routeB_r1340_1343_tables_pass2.py
"""
import math
from decimal import Decimal as D, getcontext
from math import comb, lgamma, log
from fractions import Fraction as F

def fmt(x): return "%.3g" % float(x)

def lagrange_err(a, k, m):
    """a(k) - P(k), P the interpolant of a through the nodes 0..m-1 (exact rational weights)."""
    tot = a[k]
    for i in range(m):
        w = F(1)
        for j in range(m):
            if j != i: w *= F(k - j, i - j)
        tot -= a[i] * w.numerator / w.denominator
    return tot

def ncdf(x):
    x = D(x); old = getcontext().prec
    getcontext().prec = old + 40 + int(x * x)
    term = x; tot = D(0); j = 0
    while True:
        add = term / (2 * j + 1); tot += add
        if abs(add) < D(10) ** -(old + 20) and j > x * x: break
        j += 1; term = -term * x * x / (2 * j)
    pi = D("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651328230664709384460955058223172535940812848111745028410270193852110555964462294895493038196442881097566593344612847564823378678316527120190914564856692346034861045432664821339360726024914127372458700660631558817488152092096282925409171536436789259036001133053054882046652138414695194151160943305727036575959195309218611738193261179310511854807446237996274956735188575272489122793818301194912")
    res = D(1) / 2 + tot / (2 * pi).sqrt()
    getcontext().prec = old
    return +res

def sec200():
    print("== Section 200: T_v = p^(-C(v,2)/2) [k]_v / sqrt(v! [n]_v), v_0 = 4, k = int(c log_(1/p) n)")
    def lT(n, p, k, v):
        lf = lambda x, j: lgamma(x + 1) - lgamma(x - j + 1)
        return (-comb(v, 2) / 2 * log(p) + lf(k, v) - 0.5 * (lgamma(v + 1) + lf(n, v))) / log(10)
    for n, p, c in [(1e6, .5, 1.0), (1e6, .5, 1.5), (1e6, .5, 2.0), (1e9, .5, 1.5), (1e9, .5, 2.0), (1e9, .6, 1.5), (1e9, .6, 2.0)]:
        k = int(c * log(n) / log(1 / p)); vals = [(lT(n, p, k, v), v) for v in range(4, k + 1)]
        mx = max(vals)
        print(f"n={n:.0e} p={p} c={c} k={k}: max_v log10 T_v = {mx[0]:+.1f} at v={mx[1]}; log10 T_4 = {vals[0][0]:.1f}; log10(1/N) = {-math.log10(n*(n-1)/2):.1f}")

def sec201():
    print("== Section 201 part B (R384): K_s-count thresholds above omega (Gaussian model) and CLIQUE_s step profile")
    getcontext().prec = 110
    PI = D("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798214808651328230664709384460955058223172535940812848111745028410270193852110555964462294895493038196")
    p = D(1) / 2
    for n in (10 ** 3, 10 ** 4, 10 ** 5):
        N = n * (n - 1) // 2; L = math.log2(n)
        for c in (2.0, 2.5):
            k = int(math.ceil(c * L)); out = []
            for s in (3, 4):
                sig = (D(N) * p * (1 - p)).sqrt() * comb(n - 2, s - 2) * p ** (comb(s, 2) - 1)
                a = []
                for i in range(k + 1):
                    mu = sum(comb(i, j) * comb(n - i, s - j) * p ** (comb(s, 2) - comb(j, 2)) * (1 - p ** comb(j, 2))
                             for j in range(2, min(i, s) + 1))
                    a.append(ncdf(mu / sig))
                I = N * (comb(n - 2, s - 2) * p ** (comb(s, 2) - 1)) / sig / (2 * PI).sqrt()
                out.append(f"K_{s}: {fmt(abs(lagrange_err(a, k, 5)) * N / (1 + I))} / {fmt(abs(lagrange_err(a, k, 7)) * N / (1 + I))} (a(k)={fmt(a[k])})")
            s = 3
            while D(comb(n, s)) * p ** comb(s, 2) > D(1) / 20: s += 1
            q = min(D(1), D(comb(n, s)) * p ** comb(s, 2))
            a = [q if i < s else D(1) for i in range(k + 1)]
            print(f"n={n} k={k} (c={c}): {out[0]}; {out[1]}; CLIQUE_{s}: q={fmt(q)} Newton error v0=5: {fmt(abs(lagrange_err(a, k, 5)))} v0=7: {fmt(abs(lagrange_err(a, k, 7)))}; 1/N={fmt(1/N)}", flush=True)

def sec203():
    print("== Section 203 (R386): top-window mass a(k) - P_(v_c)[a](k), Poisson model, p = 1/2, k = t")
    getcontext().prec = 450
    p = D(1) / 2
    for n, t, vc in [(10 ** 4, 23, 18), (10 ** 6, 35, 30)]:
        k = t
        for s in (k, k - 1, k - 2):
            row = []
            for name, L in (("n^2", D(n) ** 2), ("n^4", D(n) ** 4), ("C(n,s)", D(comb(n, s)))):
                Lam = [L * sum(D(comb(s, r) * comb(n - s, i - r)) / D(comb(n, i)) * p ** (comb(s, 2) - comb(r, 2))
                               for r in range(0, min(i, s) + 1)) for i in range(k + 1)]
                a = [1 - (-x).exp() for x in Lam]
                row.append(f"L={name}: {fmt(lagrange_err(a, k, vc + 1))} (a(0)={fmt(a[0])})")
            print(f"n={n:.0e} k={k} v_c={vc} s={s}: " + "; ".join(row), flush=True)

if __name__ == "__main__":
    sec200(); sec203(); sec201()
