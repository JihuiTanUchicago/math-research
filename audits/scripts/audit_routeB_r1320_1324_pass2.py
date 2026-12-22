#!/usr/bin/env python3
"""Audit run 359, row 26c-5zs pass 2 (rounds 1320 to 1324; Sections 180 to 184 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md).  Standard library only, a few seconds.

Test TRI (Section 184 (ii)).  Null G(n, p); planted G(n, p') + K_k with p' matched in
expected edge count: p C(n,2) = p' (C(n,2) - C(k,2)) + C(k,2).  The text says that the
residual of the expected triangle count after the first-order cancellation is
C(k,3)(1 - p^3).  Claim of this audit: the limit (n -> infinity, k fixed) is
C(k,3) (1 - p)^2 (1 + 2p) = C(k,3) (1 - 3p^2 + 2p^3), because the density correction
also removes 3 p^2 (1 - p) C(k,3) triangles with exactly two planted vertices ... see
the audit section.  Checked (a) exactly in rationals, (b) the formula for the planted
mean by enumeration of all graphs on 6 vertices.

Test TERM (Section 180).  l! s^l with l = O(c), s = c log n / log log n is (log n)^{O(c)}.
Test ACT (Section 181).  reach / (sqrt(2 pi) sigma) predicts the author's active-gate means.
"""
from fractions import Fraction as F
from math import comb, log, pi, sqrt, factorial
from itertools import combinations
import sys

fails = 0

def planted_tri_mean(n, k, pp):
    c2, c3 = comb(k, 2), comb(k, 3)
    return pp**3 * (comb(n, 3) - c2 * (n - k) - c3) + pp**2 * c2 * (n - k) + c3

def matched(n, k, p):
    N = comb(n, 2); c2 = comb(k, 2)
    return (p * N - c2) / F(N - c2)

print("TRI (a): exact residual  E_planted[T] - E_null[T]  divided by C(k,3)")
print("   p     k        n   residual/C(k,3)   text 1-p^3   audit (1-p)^2(1+2p)")
for p in (F(1, 2), F(1, 3), F(7, 10)):
    for k in (5, 12, 25):
        last = None
        for n in (10**3, 10**5, 10**7):
            pp = matched(n, k, p)
            # check the matching
            assert pp * (comb(n, 2) - comb(k, 2)) + comb(k, 2) == p * comb(n, 2)
            res = planted_tri_mean(n, k, pp) - p**3 * comb(n, 3)
            r = res / comb(k, 3)
            last = r
            print("  %.3f %3d %8d   %.6f          %.6f     %.6f" %
                  (p, k, n, r, 1 - p**3, (1 - p)**2 * (1 + 2 * p)))
        a = (1 - p)**2 * (1 + 2 * p)
        if abs(last - a) > F(1, 1000) or abs(last - (1 - p**3)) < F(1, 20):
            fails += 1; print("  FAIL")

print("TRI (b): planted triangle mean by enumeration, n = 6, K = {0,1,2}, and n = 6, k = 4")
def brute(n, k, pp):
    pairs = list(combinations(range(n), 2))
    free = [e for e in pairs if not (e[0] < k and e[1] < k)]
    idx = {e: i for i, e in enumerate(pairs)}
    tris = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in combinations(range(n), 3)]
    base = sum(1 << idx[e] for e in pairs if e[0] < k and e[1] < k)
    fi = [idx[e] for e in free]
    # E[T] = sum over triangles of Pr[all three pairs present], computed by full enumeration
    tot = F(0)
    w = [None] * (len(fi) + 1)
    for j in range(len(fi) + 1):
        w[j] = pp**j * (1 - pp)**(len(fi) - j)
    for m in range(1 << len(fi)):
        g = base
        j = 0
        for t, i in enumerate(fi):
            if m >> t & 1:
                g |= 1 << i; j += 1
        T = sum(1 for a, b, c in tris if g >> a & 1 and g >> b & 1 and g >> c & 1)
        tot += w[j] * T
    return tot
for (n, k, pp) in ((6, 3, F(1, 3)), (6, 4, F(2, 5))):
    b = brute(n, k, pp); f = planted_tri_mean(n, k, pp)
    print("  n=%d k=%d p'=%s: enumeration %s, formula %s, %s" % (n, k, pp, b, f, "equal" if b == f else "DIFFERENT"))
    if b != f: fails += 1

print("TERM: log2(l! s^l) / log2(log n) for l = 2c+2, s = c ln n / ln ln n (should stay O(c))")
for c in (1, 2, 4):
    row = []
    for e in (20, 100, 1000, 10**4):
        ln = e * log(2.0)
        l = 2 * c + 2; s = c * ln / log(ln)
        row.append((log(factorial(l)) + l * log(s)) / log(ln))
    print("  c=%d: " % c + " ".join("%.2f" % x for x in row) + "   (n = 2^20, 2^100, 2^1000, 2^10000)")
    if row[-1] > 4 * c + 4: fails += 1

print("ACT: predicted mean number of active inner gates for m = n (Section 181 data: 2.017, 3.293, 4.193)")
for n, obs in ((60, 2.017), (120, 3.293), (240, 4.193)):
    kap = log(n)
    h = n // 2
    sigma = sqrt(comb(h, 2) / 4.0)
    # K has about kappa vertices, K cap S_i about kappa/2, absent pairs about C(kappa/2, 2)/2
    reach = (kap / 2) * (kap / 2 - 1) / 2 / 2
    reach_hi = (kap / 2) ** 2 / 2 / 2 + kap / 16   # E C(B,2)/2 with B ~ Bin(kappa, 1/2): kappa(kappa-1)/16
    pred = n * reach_hi / (sqrt(2 * pi) * sigma)
    print("  n=%3d: E C(B,2)/2 = %.2f, sigma = %.1f, predicted mean %.2f, author %.3f, ratio %.2f" %
          (n, kap * (kap - 1) / 16, sigma, n * (kap * (kap - 1) / 16) / (sqrt(2 * pi) * sigma), obs,
           obs / (n * (kap * (kap - 1) / 16) / (sqrt(2 * pi) * sigma))))

print("failures:", fails)
sys.exit(1 if fails else 0)
