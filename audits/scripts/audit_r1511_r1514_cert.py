#!/usr/bin/env python3
"""Auditor (run 117): exact certificate for Sections 374 and 377, independent of sympy.
Input: the profile file written by audit_r1511_r1514_nu2.c.
For each profile: g(s) = (1 - s^3/2)^2 - sum_{k,x} n_{k,x} 2^(-x) s^k (1-s)^(6-k)     (C1409 at nu = 2)
                  f(s) = (1 - s^3)^2   - sum_k a_k s^k (1-s)^(6-k), a_k = n_{k,0}      (C1407 at nu = 2)
Nonnegativity on [0, 1/2] is certified exactly by Bernstein coefficients with bisection (all Bernstein
coefficients >= 0 on a subinterval implies the polynomial is >= 0 there); rational arithmetic throughout.
usage: python3 audit_r1511_r1514_cert.py profiles.txt"""
import sys
from fractions import Fraction as F
from math import comb
N = [1, 6, 15, 20, 15, 6, 1]
def polymul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def padd(a, b, c=1):
    r = [F(0)] * 7
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += c * x
    return r
BAS = []
for k in range(7):
    p = [F(1)]
    for _ in range(k): p = polymul(p, [F(0), F(1)])
    for _ in range(6 - k): p = polymul(p, [F(1), F(-1)])
    BAS.append(p)
G0 = polymul([F(1), 0, 0, F(-1, 2)], [F(1), 0, 0, F(-1, 2)])
F0 = polymul([F(1), 0, 0, F(-1)], [F(1), 0, 0, F(-1)])
def bern(p, a, b):
    # Bernstein coefficients of p (degree <= 6, power basis) on [a, b]
    # substitute s = a + (b-a) t
    q = [F(0)] * 7
    for i, c in enumerate(p):
        if c == 0: continue
        for j in range(i + 1): q[j] += c * comb(i, j) * a ** (i - j) * (b - a) ** j
    return [sum(F(comb(i, j), comb(6, j)) * q[j] for j in range(i + 1)) for i in range(7)]
def nonneg(p, a=F(0), b=F(1, 2), depth=0):
    bc = bern(p, a, b)
    if min(bc) >= 0: return True, depth
    if bc[0] < 0 or bc[-1] < 0: return False, depth       # endpoint values
    if depth > 40: return None, depth
    m = (a + b) / 2
    r1, d1 = nonneg(p, a, m, depth + 1)
    if r1 is not True: return r1, d1
    r2, d2 = nonneg(p, m, b, depth + 1)
    return r2, max(d1, d2)
gs, fs, sizeprof = set(), set(), set()
for line in open(sys.argv[1]):
    n21, n31, n41, n42, n51, n52, x6 = map(int, line.split())
    cnt = {0: [1, 0, 0, 0], 1: [6, 0, 0, 0], 2: [15 - n21, n21, 0, 0], 3: [20 - n31, n31, 0, 0],
           4: [15 - n41 - n42, n41, n42, 0], 5: [6 - n51 - n52, n51, n52, 0], 6: [0, 0, 0, 0]}
    cnt[6][x6] = 1
    g, f = list(G0), list(F0)
    for k in range(7):
        g = padd(g, BAS[k], -sum(F(cnt[k][x], 2 ** x) for x in range(4)))
        f = padd(f, BAS[k], -cnt[k][0])
    gs.add(tuple(g)); fs.add(tuple(f)); sizeprof.add(tuple(cnt[k][0] for k in range(7)))
print("distinct polynomials g:", len(gs), " distinct size profiles:", len(sizeprof), " distinct f:", len(fs))
for name, S in (("g (C1409, nu=2)", gs), ("f (C1407, nu=2)", fs)):
    zero = bad = und = 0; md = 0
    for p in S:
        if not any(p): zero += 1; continue
        r, d = nonneg(list(p)); md = max(md, d)
        if r is False: bad += 1; print("NEGATIVE", p)
        elif r is None: und += 1; print("UNDECIDED", p)
    print(name, ": identically zero", zero, " negative somewhere", bad, " undecided", und, " max bisection depth", md)
