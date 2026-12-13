#!/usr/bin/env python3
"""Audit run 192: Proposition DM (MILESTONE_B_FILTERS_CLAUDE.md Section 89, round 1229) checked EXACTLY for every
connected graph F on 3, 4 and 5 vertices.  X = G(n, p); Y = G(n, p') + E(K), K a uniform k-set,
p' = (N p - C(k,2)) / (N - C(k,2)), N = C(n,2).  For an injective map of V(F) into [n], the set U of vertices landing
in K has Pr = C(n - v, k - |U|) / C(n, k) (for each fixed U), and the copy is present with probability
p'^(f - e(F[U])).  So  E S_F(Y) - E S_F(X) = (n)_v / aut * ( sum_U h(|U|) p'^(f - e(F[U])) - p^f )   exactly.
Printed: D = E S_F(Y) - E S_F(X) (in labelled-embedding units, i.e. times aut) divided by k^3 n^(v-3), for growing n,
with k = round(2 log2 n) and k = round(n^(1/4)); and the predicted leading coefficient
    c_F = (1 - p)^2 * sum over vertex triples T of F of ( p^(f-2) [e(F[T]) = 2] + (1 + 2p) p^(f-3) [e(F[T]) = 3] )
(three vertices of the copy inside K; first order cancelled by the density matching), compared at n = 10^6, k = 32.
usage: python3 audit_r1229_dm_exact.py"""
import itertools, math
from fractions import Fraction as Fr
def connected(v, E):
    seen = {0}; ch = True
    while ch:
        ch = False
        for a, b in E:
            if (a in seen) != (b in seen): seen |= {a, b}; ch = True
    return len(seen) == v
def patterns(v):
    pairs = list(itertools.combinations(range(v), 2)); out = {}
    for m in range(v - 1, len(pairs) + 1):
        for E in itertools.combinations(pairs, m):
            if not connected(v, E): continue
            key = min(tuple(sorted(tuple(sorted((s[a], s[b]))) for a, b in E)) for s in itertools.permutations(range(v)))
            out.setdefault(key, E)
    return list(out.values())
def D(v, E, n, k, p):
    N = Fr(n * (n - 1), 2); kk = Fr(k * (k - 1), 2); pp = (N * p - kk) / (N - kk); f = len(E)
    tot = Fr(0); cnk = math.comb(n, k)
    inside = {}
    for r in range(v + 1):
        for U in itertools.combinations(range(v), r):
            eU = sum(1 for a, b in E if a in U and b in U); inside[(r, eU)] = inside.get((r, eU), 0) + 1
    for (r, eU), mult in inside.items():
        if k - r < 0: continue
        tot += mult * Fr(math.comb(n - v, k - r), cnk) * pp ** (f - eU)
    return math.perm(n, v) * (tot - p ** f)
p = Fr(1, 2); worst = 0
for v in (3, 4, 5):
    for E in patterns(v):
        deg = sorted(sum(1 for e in E if u in e) for u in range(v))
        row = []
        for n in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
            for k in (round(2 * math.log2(n)), round(n ** 0.25)):
                r = float(D(v, E, n, k, p) / (Fr(k) ** 3 * Fr(n) ** (v - 3))); row.append(r); worst = max(worst, abs(r))
        f = len(E); c = 0.0; q = float(p)        # predicted limit: sum over vertex triples T with e(F[T]) = 2 or 3
        for T in itertools.combinations(range(v), 3):
            eT = sum(1 for a, b in E if a in T and b in T)
            if eT == 2: c += (1 - q) ** 2 * q ** (f - 2)
            if eT == 3: c += (1 - q) ** 2 * (1 + 2 * q) * q ** (f - 3)
        n, k = 10 ** 6, 32; fin = float(D(v, E, n, k, p)) / (k * (k - 1) * (k - 2) * n ** (v - 3))
        print("v %d f %2d degrees %s: D / (k^3 n^(v-3)) =" % (v, len(E), deg), " ".join("%+.4f" % r for r in row),
              "| c_F %.4f, D / ((k)_3 n^(v-3)) at n = 10^6, k = 32: %.4f" % (c, fin), flush=True)
        worstc = max(globals().get("worstc", 0), abs(fin / c - 1)); globals()["worstc"] = worstc
print("largest |ratio| over all F, n, k:", "%.4f" % worst)
print("largest relative deviation of D / ((k)_3 n^(v-3)) from c_F at n = 10^6, k = 32: %.5f" % worstc)
