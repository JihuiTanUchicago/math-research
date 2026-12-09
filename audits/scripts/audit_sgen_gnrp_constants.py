#!/usr/bin/env python3
"""Second AI audit, run 133: constants of SGEN_MULTIPARTITE_CLAUDE.md Section 18 (GNRP, R671).
C1  recursion of 18.4-18.6 iterated exactly as stated (largest admissible c'_j by bisection on
    H(3c') <= x/(2D), 3c' <= g/2) against the closed bound of 18.6, for s = 6..14.
C2  the failure exponent of Lemma A on the >= g m/4 surviving good rows: exponent x*g/8 versus the x/4 (natural
    logarithm) of 18.3; ratio printed.
C3  sum of log2 D_(j+1): (s-6)(s-2) versus 4 (s-5)^2.
"""
from math import log2, log
def H(t): return 0.0 if t <= 0 or t >= 1 else -t*log2(t) - (1-t)*log2(1-t)
def run(s, q, a=0.5, g=0.5):
    d = s - 4; d0 = s*(s-1)//2 - 2
    lx = log2(min(q*a/6, g/8))            # log2 x_(d-1)
    for j in range(d-2, 0, -1):
        ly = lx - 1 - (2*j+3)*log2(d0)    # log2 of x/(2 D_(j+1))
        # largest t = 3c' <= g/2 with H(t) <= y ; work with log2 t (y may underflow)
        lo, hi = -5000.0, log2(g/2)
        for _ in range(200):
            mid = (lo+hi)/2
            # log2 H(t) for small t: H(t) = t log2(e/t) (1 + o(1)); use exact when representable
            t = 2.0**mid if mid > -1000 else 0.0
            lH = log2(H(t)) if t > 1e-300 else mid + log2(-mid + log2(2.718281828))
            if lH <= ly: lo = mid
            else: hi = mid
        lc = lo - log2(3)
        lx = min(log2(q) + lc - 1, log2(g/8))
    return -lx
print("C1  s, q, log2(1/x_1) from the recursion, bound of 18.6, ratio")
worst = 0
for s in range(6, 15):
    d0 = s*(s-1)//2 - 2
    for q in (1, 0.5, 0.1, 0.01):
        v = run(s, q)
        b = 4*(s-5)**2*log2(d0) + 2*(s-5)*log2(1/q) + 8*(s-5)*log2(s) + 4
        worst = max(worst, v/b)
        if q in (1, 0.01): print("   ", s, q, round(v, 2), round(b, 2), round(v/b, 3))
print("C1  maximum ratio", round(worst, 3), "(bound holds iff <= 1)")
print("C2  natural-log exponents per m^2: Lemma A gives x*g*ln2/8 =", round(0.5*log(2)/8, 4), "x at g = 1/2; 18.3 claims x/4 =", 0.25, "x")
print("C3 ", all((s-6)*(s-2) <= 4*(s-5)**2 for s in range(6, 200)))
