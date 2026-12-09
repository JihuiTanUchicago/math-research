#!/usr/bin/env python3
"""Audit run 136, second unit: Section 521 (R697), N = 4. Independent partial check:
spans of the third-derivative forms of families (a)-(d), the count of balanced forms, the slice-rank-1 class.
NOT checked: slice rank classes 2, 3, 4 and the minimal number of summands.
Usage: python3 audits/scripts/audit_r1656_integrate.py   (few seconds)"""
import itertools
N = 4; X = range(1 << N); pc = lambda v: bin(v).count("1")
def form(P):
    """P: list of values mod 8 on F2^4. Returns the 64-bit third-derivative form, or None if not constant / not in {0,4}"""
    t = 0
    for a in range(N):
        for b in range(N):
            for c in range(N):
                h, g, k = 1 << a, 1 << b, 1 << c; vals = set()
                for x in X:
                    vals.add((P[x ^ h ^ g ^ k] - P[x ^ h ^ g] - P[x ^ h ^ k] - P[x ^ g ^ k] + P[x ^ h] + P[x ^ g] + P[x ^ k] - P[x]) % 8)
                if len(vals) != 1 or vals not in ({0}, {4}): return None
                if vals == {4}: t |= 1 << ((a * N + b) * N + c)
    return t
def span_dim(vs):
    basis = {}; d = 0
    for v in vs:
        while v:
            hb = v.bit_length()
            if hb in basis: v ^= basis[hb]
            else: basis[hb] = v; d += 1; break
    return d
par = lambda l, x: pc(l & x) & 1
fam = {"a": set(), "b": set(), "c": set(), "d": set()}; nonconst = 0
pairs = list(itertools.combinations(range(N), 2))
for l in range(1, 16):
    for qb in range(1 << 6):                       # (a) e(l q / 2)
        P = [4 * (par(l, x) & (sum(1 for i, (e, f) in enumerate(pairs) if qb >> i & 1 and x >> e & x >> f & 1) & 1)) for x in X]
        t = form(P); nonconst += t is None; fam["a"].add(t)
    for w in itertools.product(range(4), repeat=N):  # (b) e(l W / 4), l a parity (0/1), W integer form mod 4
        P = [2 * par(l, x) * sum(w[e] for e in range(N) if x >> e & 1) % 8 for x in X]
        t = form(P); nonconst += t is None; fam["b"].add(t)
    for v in range(1, 16):                          # (c) e(U V / 4), U, V 0/1 integer forms
        P = [2 * pc(l & x) * pc(v & x) % 8 for x in X]
        t = form(P); nonconst += t is None; fam["c"].add(t)
    for a, b, c in itertools.product((0, 1), repeat=3):   # (d)
        P = []
        for x in X:
            W = pc(l & x); P.append((a * W + 2 * b * (W * (W - 1) // 2) + 4 * c * (W * (W - 1) * (W - 2) // 6)) % 8)
        t = form(P); nonconst += t is None; fam["d"].add(t)
print("family members with non-constant third difference:", nonconst)
abc = fam["a"] | fam["b"] | fam["c"]
print("span dim of (a),(b),(c):", span_dim(abc), "| each:", {k: span_dim(v) for k, v in fam.items()}, "| with (d):", span_dim(abc | fam["d"]))
# balanced symmetric forms: direct count
idx = lambda a, b, c: (a * N + b) * N + c
ms = list(itertools.combinations_with_replacement(range(N), 3))
cls = {}
for m in ms:
    key = m
    if len(set(m)) == 2:
        key = ("pair",) + tuple(sorted(set(m)))
    cls.setdefault(key, []).append(m)
print("balanced symmetric forms: 2^%d" % len(cls))
def bal(t):
    T = lambda a, b, c: t >> idx(a, b, c) & 1
    for a in range(N):
        for b in range(N):
            if T(a, a, b) != T(b, b, a): return False
            for c in range(N):
                if len({T(*p) for p in itertools.permutations((a, b, c))}) > 1: return False
    return True
# slice rank 1 balanced forms: l(h) B(g, k); by symmetry of T one mode suffices
one = set()
for l in range(1, 16):
    for Bm in range(1, 1 << 16):
        t = 0
        for a in range(N):
            if l >> a & 1: t |= Bm << (a * 16)
        if bal(t): one.add(t)
cubes = set()
for l in range(1, 16):
    t = 0
    for a in range(N):
        for b in range(N):
            for c in range(N):
                if l >> a & l >> b & l >> c & 1: t |= 1 << idx(a, b, c)
    cubes.add(t)
print("balanced forms of slice rank 1:", len(one), "| equal to the forms l(x)l(x)l:", one == cubes,
      "| of these in the span of (a),(b),(c):", sum(1 for t in one if span_dim(list(abc) + [t]) == span_dim(abc)),
      "| realized by (d):", len(one & fam["d"]))
