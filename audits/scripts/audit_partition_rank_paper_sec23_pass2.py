#!/usr/bin/env python3
"""Second AI audit, run 340 (2026-12-21): papers/partition_rank_hardness.tex lines 1 to 111, pass 2.
Exhaustive checks over F_2 on tensors of format 2x2x2 and 2x2x2x2 (every such tensor has slice rank
and partition rank <= 2, so rank 0 / 1 / 2 is decided by membership in the rank-one sets).
(1) Theorem R094 with k = 1: prk(C_1(T)) = sr(T) for all 256 tensors T.
(2) Theorem R097 with d = 4: for every 4-tensor whose support projects injectively onto three
    coordinates with antichain image (all 4 triples, all 8 choices of orders), prk = sc.
(3) Theorem R096: for every 4-tensor with antichain support for (lex on (x1,x2), <=, <=), the rank
    restricted to slice terms and terms M(x1,x2)N(x3,x4) is at least sc.  Also: the counterexample
    sum x_a y_b z_{1-a} w_{1-b} (n = 2) has antichain support, sc = 2, prk = 1.
"""
import itertools
def idx(t):
    r = 0
    for x in t: r = 2 * r + x
    return r
def outer(parts, d):
    # parts: list of (coords, dict assignment->0/1); returns bitmask of d-tensor
    m = 0
    for t in itertools.product(range(2), repeat=d):
        v = 1
        for coords, f in parts:
            v &= f[tuple(t[c] for c in coords)]
        if v: m |= 1 << idx(t)
    return m
def funcs(n):
    for bits in itertools.product(range(2), repeat=2 ** n):
        if any(bits):
            yield dict(zip(itertools.product(range(2), repeat=n), bits))
def rank_one(d, splits):
    R = set()
    for S in splits:
        Sc = tuple(c for c in range(d) if c not in S)
        for f in funcs(len(S)):
            for g in funcs(len(Sc)):
                R.add(outer([(S, f), (Sc, g)], d))
    return R
def sc(mask, d):
    pts = [t for t in itertools.product(range(2), repeat=d) if mask >> idx(t) & 1]
    if not pts: return 0
    slices = [(c, a) for c in range(d) for a in range(2)]
    for r in (1, 2):
        for ch in itertools.combinations(slices, r):
            if all(any(t[c] == a for c, a in ch) for t in pts): return r
    return 3
S3 = rank_one(3, [(0,), (1,), (2,)])
S4slice = rank_one(4, [(0,), (1,), (2,), (3,)])
S4all = S4slice | rank_one(4, [(0, 1), (0, 2), (0, 3)])
S4r096 = S4slice | rank_one(4, [(0, 1)])
rk = lambda m, R: 0 if m == 0 else (1 if m in R else 2)
# (1)
bad = 0; dist = {}
for m in range(256):
    c1 = 0
    for (a, b, c) in itertools.product(range(2), repeat=3):
        if m >> idx((a, b, c)) & 1: c1 |= 1 << idx((a, b, c, c))
    s, p = rk(m, S3), rk(c1, S4all)
    dist[(s, p)] = dist.get((s, p), 0) + 1
    bad += s != p
print("(1) R094, k = 1: (sr(T), prk(C_1(T))) distribution", sorted(dist.items()), "mismatches", bad)
assert bad == 0
# (2), (3)
def antichain(points, signs):
    for s in points:
        for t in points:
            if s != t and all((x - y) * sg <= 0 for x, y, sg in zip(s, t, signs)): return False
    return True
hyp2 = bad2 = hyp3 = bad3 = 0; d2 = {}; d3 = {}
for m in range(1, 1 << 16):
    pts = [t for t in itertools.product(range(2), repeat=4) if m >> idx(t) & 1]
    ok = False
    for tri in itertools.combinations(range(4), 3):
        pr = [tuple(t[c] for c in tri) for t in pts]
        if len(set(pr)) < len(pr): continue
        if any(antichain(pr, sg) for sg in itertools.product((1, -1), repeat=3)): ok = True; break
    if ok:
        hyp2 += 1; a, b = rk(m, S4all), sc(m, 4); d2[(a, b)] = d2.get((a, b), 0) + 1; bad2 += a != b
    lex = [(2 * t[0] + t[1], t[2], t[3]) for t in pts]
    if len(set(lex)) == len(lex) and antichain(lex, (1, 1, 1)):
        hyp3 += 1; a, b = rk(m, S4r096), sc(m, 4); d3[(a, b)] = d3.get((a, b), 0) + 1; bad3 += a < b
print("(2) R097, d = 4: tensors satisfying the hypothesis", hyp2, "(prk, sc) distribution", sorted(d2.items()), "mismatches", bad2)
print("(3) R096: tensors satisfying the hypothesis", hyp3, "(restricted rank, sc) distribution", sorted(d3.items()), "violations", bad3)
assert bad2 == 0 and bad3 == 0 and hyp2 > 0 and hyp3 > 0
ce = 0
for a in range(2):
    for b in range(2): ce |= 1 << idx((a, b, 1 - a, 1 - b))
pts = [t for t in itertools.product(range(2), repeat=4) if ce >> idx(t) & 1]
print("    counterexample: antichain", antichain(pts, (1, 1, 1, 1)), "sc", sc(ce, 4), "prk", rk(ce, S4all), "restricted rank (R096 terms)", rk(ce, S4r096))
assert antichain(pts, (1,1,1,1)) and sc(ce, 4) == 2 and rk(ce, S4all) == 1
print("ALL OK")
