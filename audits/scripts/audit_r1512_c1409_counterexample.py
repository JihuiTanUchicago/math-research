#!/usr/bin/env python3
"""Auditor (run 117): (a) the F271 table of Section 375.1 by brute force; (b) the family
C_m = (x_1+..+x_m)(y_1+..+y_m)(z_1+..+z_m) of audit run 116 against the bias form C1409
E_T[2^(-X_T)] <= (1 - s^3/2)^nu and against C1407 (j = 1); closed form checked by brute force for m <= 3.
Standard library only; exact rationals."""
from fractions import Fraction as F
from itertools import combinations, product
def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r
def X_dist(n, monos, s):
    """exact distribution of X_T = rank((sum_{l in T} C_l) on T)/2, Q = 0"""
    dist = {}
    for T in range(1 << n):
        rows = [0] * n
        for (a, b, c) in monos:
            for (l, u, v) in ((a, b, c), (b, a, c), (c, a, b)):
                if T >> l & 1 and T >> u & 1 and T >> v & 1:
                    rows[u] ^= 1 << v; rows[v] ^= 1 << u
        x = rank2(rows) // 2
        k = bin(T).count("1")
        dist[x] = dist.get(x, 0) + s ** k * (1 - s) ** (n - k)
    return dist
print("(a) F271, Section 375.1")
tr = ["012", "015", "024", "045", "123", "125", "135", "234", "245", "345"]
monos = [tuple(int(ch) for ch in t) for t in tr]
for s in (F(1, 10), F(1, 4), F(1, 2)):
    d = X_dist(6, monos, s)
    E = sum(p / 2 ** x for x, p in d.items())
    print("  s=%s  P(X>=1)=%.5f  P(X>=2)=%.5f  E[2^-X]=%.6f  (1-s^3/2)^2=%.6f  max X=%d" % (
        s, 1 - d[0], sum(p for x, p in d.items() if x >= 2), E, (1 - s ** 3 / 2) ** 2, max(d)))
print("(b) C_m: closed form  P(X=1) = (1-(1-s)^m)^3 - ((1+(1-2s)^m)/2 - (1-s)^m)^3,  X <= 1")
def closed(m, s):
    return (1 - (1 - s) ** m) ** 3 - ((1 + (1 - 2 * s) ** m) / 2 - (1 - s) ** m) ** 3
for m in (1, 2, 3):
    monos = [(i, m + j, 2 * m + k) for i, j, k in product(range(m), repeat=3)]
    for s in (F(1, 10), F(3, 10), F(1, 2)):
        d = X_dist(3 * m, monos, s)
        assert max(d) <= 1 and d.get(1, 0) == closed(m, s), (m, s)
print("  closed form = brute force for m = 1, 2, 3 at s = 1/10, 3/10, 1/2 (exact)")
for s in (F(1, 2), F(2, 5), F(3, 10), F(1, 5), F(1, 10)):
    m9 = next(m for m in range(1, 5000) if 1 - closed(m, s) / 2 > (1 - s ** 3 / 2) ** m)
    m7 = next(m for m in range(1, 5000) if 1 - closed(m, s) > (1 - s ** 3) ** m)
    print("  s=%s: C1409 fails from nu = m = %d  (E=%.6f > bound %.6f);  C1407 (j=1) fails from m = %d" % (
        s, m9, 1 - closed(m9, s) / 2, (1 - s ** 3 / 2) ** m9, m7))
