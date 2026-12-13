#!/usr/bin/env python3
"""Audit pass 25 (run 195): Lemma PAR (R361).  (1) E 2^(-rank/2) over all graphs on m <= 6 vertices by GF(2)
elimination, against the closed formula from the number of alternating matrices of rank 2r,
N(m, 2r) = prod_{i=1..r} 2^(2i-2) / (2^(2i) - 1) * prod_{i=0..2r-1} (2^(m-i) - 1);  (2) the constant
sup_m 2^(m/2) E 2^(-rank/2) from the formula, m <= 120;  (3) the Gauss sum |E_y (-1)^(Q(y) + l(y))| in {0, 2^(-rank/2)}
for every graph on 5 vertices and every linear l."""
from fractions import Fraction as Fr
from itertools import combinations
import math
def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r
def N_alt(m, r):
    num = 1; den = 1
    for i in range(1, r + 1): num *= 2**(2 * i - 2); den *= 2**(2 * i) - 1
    for i in range(2 * r): num *= 2**(m - i) - 1
    assert num % den == 0
    return num // den
for m in range(2, 7):
    pairs = list(combinations(range(m), 2)); cnt = {}
    for g in range(1 << len(pairs)):
        adj = [0] * m
        for i, (u, v) in enumerate(pairs):
            if g >> i & 1: adj[u] |= 1 << v; adj[v] |= 1 << u
        r = rank2(adj); cnt[r] = cnt.get(r, 0) + 1
    ok = all(cnt.get(2 * r, 0) == N_alt(m, r) for r in range(m // 2 + 1)) and all(r % 2 == 0 for r in cnt)
    e = sum(c * 2.0**(-r / 2) for r, c in cnt.items()) / 2**len(pairs)
    print("m = %d: rank distribution %s matches the formula: %s; E 2^(-rank/2) = %.6f, times 2^(m/2) = %.4f" % (m, sorted(cnt.items()), ok, e, e * 2**(m / 2)))
best = (0, 0)
for m in range(1, 121):
    tot = 2**(m * (m - 1) // 2)
    assert sum(N_alt(m, r) for r in range(m // 2 + 1)) == tot
    # 2^(m/2) E 2^(-rank/2) = sum_r N(m,2r) 2^(m/2 - r) / tot ; use exact integers scaled
    val = sum(Fr(N_alt(m, r), tot) * Fr(2)**(-r) for r in range(m // 2 + 1))
    v = float(val) * 2**(m / 2) if m < 2000 else 0
    if v > best[0]: best = (v, m)
    if m in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 19, 39, 79, 119, 120): print("m = %d: 2^(m/2) E 2^(-rank/2) = %.6f" % (m, v))
print("sup over m <= 120: %.6f at m = %d" % best)
m = 5; pairs = list(combinations(range(m), 2)); bad = 0; n0 = 0
for g in range(1 << len(pairs)):
    adj = [0] * m
    for i, (u, v) in enumerate(pairs):
        if g >> i & 1: adj[u] |= 1 << v; adj[v] |= 1 << u
    r = rank2(adj)
    Q = [0] * 32
    for y in range(32):
        Q[y] = sum(1 for i, (u, v) in enumerate(pairs) if g >> i & 1 and y >> u & 1 and y >> v & 1) & 1
    for l in range(32):
        s = sum(-1 if (Q[y] ^ (bin(y & l).count("1") & 1)) else 1 for y in range(32))
        if abs(s) not in (0, round(32 * 2**(-r / 2))) or (abs(s) and r % 2): bad += 1
        if s == 0: n0 += 1
print("Gauss sum on 5 vertices: 1024 graphs x 32 linear forms: values outside {0, 2^(5 - rank/2)}: %d (zero sums: %d)" % (bad, n0))
