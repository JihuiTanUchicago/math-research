#!/usr/bin/env python3
"""Audit pass 34 (run 199, second part): Lemma SMALL-Q (R507, Section 325) checked exactly.
f(A) = E_S[2^(-rank(A_S)/2)], S a q-random subset of the N vertices, A the GF(2) adjacency (alternating) matrix of G.
Claims tested on ALL labelled graphs with N <= 5 vertices (exact rational polynomials in q):
  (a) f = 1 - (e/2) q^2 + c3 q^3 + ..., with the auditor's closed form c3 = (e (N-2) - T)/2 >= 0,
      T = number of 3-sets containing at least one edge (so the cubic term works against C1377);
  (b) r <= nu <= e, with e = r iff G is a matching, and then f = (1 - q^2/2)^r identically;
  (c) C1377: f(q) <= (1 - q^2/2)^r at q = i/200, i = 1..200 (exact rationals).
"""
from fractions import Fraction as Fr
from itertools import combinations
def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1; lb = x & -x
            rows = [y ^ x if y & lb else y for y in rows]
    return r
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def pmul(a, b):
    c = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def ppow(a, n):
    r = [Fr(1)]
    for _ in range(n): r = pmul(r, a)
    return r
def peval(a, x): 
    v = Fr(0)
    for c in reversed(a): v = v * x + c
    return v
def matching(adj, N):
    best = 0
    def rec(used, cnt):
        nonlocal best
        best = max(best, cnt)
        for u in range(N):
            if not used >> u & 1:
                for v in range(u + 1, N):
                    if not used >> v & 1 and adj[u] >> v & 1: rec(used | 1 << u | 1 << v, cnt + 1)
                used |= 1 << u
    rec(0, 0); return best
tot = bad_a = bad_b = bad_c = 0; maxratio = Fr(0); nmatch = 0
for N in range(2, 6):
    pairs = list(combinations(range(N), 2))
    for g in range(1, 1 << len(pairs)):
        adj = [0] * N
        for i, (u, v) in enumerate(pairs):
            if g >> i & 1: adj[u] |= 1 << v; adj[v] |= 1 << u
        e = bin(g).count("1")
        f = [Fr(0)]
        for S in range(1 << N):
            rk = rank2([adj[u] & S for u in range(N) if S >> u & 1])
            assert rk % 2 == 0
            s = bin(S).count("1")
            f = padd(f, [c * Fr(1, 2 ** (rk // 2)) for c in pmul(ppow([Fr(0), Fr(1)], s), ppow([Fr(1), Fr(-1)], N - s))])
        f += [Fr(0)] * 4
        r = rank2(adj) // 2; nu = matching(adj, N)
        T = sum(1 for t in combinations(range(N), 3) if any(adj[a] >> b & 1 for a, b in combinations(t, 2)))
        c3 = Fr(e * (N - 2) - T, 2)
        tot += 1
        if not (f[0] == 1 and f[1] == 0 and f[2] == Fr(-e, 2) and f[3] == c3 and c3 >= 0): bad_a += 1
        target = ppow([Fr(1), Fr(0), Fr(-1, 2)], r)
        ismatch = all(bin(a).count("1") <= 1 for a in adj)
        if not (r <= nu <= e) or ((e == r) != ismatch): bad_b += 1
        if ismatch:
            nmatch += 1
            d = padd(f, [-c for c in target])
            if any(d): bad_b += 1
        for i in range(1, 201):
            q = Fr(i, 200); a = peval(f, q); b = peval(target, q)
            if a > b: bad_c += 1
            maxratio = max(maxratio, a / b)
print("graphs tested (N = 2..5, nonempty):", tot, " matchings:", nmatch)
print("(a) expansion 1 - e q^2/2 + ((e(N-2) - T)/2) q^3 violated:", bad_a)
print("(b) r <= nu <= e, e = r iff matching, f = target for matchings violated:", bad_b)
print("(c) C1377 violated at q = i/200:", bad_c, " max f/target:", float(maxratio))
