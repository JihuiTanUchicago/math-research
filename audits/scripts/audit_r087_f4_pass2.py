#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 251 to 461
(row 26c-18c): data for R087 (the exterior chain over F_q, q = 2^k) at q = 4.

Exterior algebra over F_4 = F_4[x]/(x_i^2) (commutative, characteristic 2);
elements are dicts {bitmask monomial: coefficient in 0..3}.

Part A (R004 over F_4, t = 1).  c1, c2 in Lambda^2 F_4^n with every nonzero
  F_4-combination of rank > 8, Q = c1 c2.  If c3 c4 = Q then c3 Q = c4 Q = 0
  (c^2 = 0).  So if ker(c -> c Q : Lambda^2 -> Lambda^6) = <c1, c2>, every
  second decomposition (c3, c4) spans <c1, c2> and c3 ^ c4 = c1 ^ c2 (the
  determinant is 1 because Q != 0): the lift of rank 2 is unique, which is
  R004 for t = 1 over F_4.
Part B (H4 over F_4, r = 2, in the linear form of the auditor revision of
  HALF_DIMENSION.md): the solutions (d1, d2) of c1 d1 + c2 d2 = 0 are exactly
  d_i = sum_j M_ij c_j with M symmetric: nullity 3.
Controls (computed by the same code): pencils with a low-rank element.
Standard library only.  Seeded."""
import random, itertools, sys, time
rnd = random.Random(2026122001)
T0 = time.time()
MUL = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
INV = [0,1,3,2]
def mul(f, g):
    h = {}
    for a, ca in f.items():
        for b, cb in g.items():
            if a & b: continue
            m = a | b
            v = h.get(m, 0) ^ MUL[ca][cb]
            if v: h[m] = v
            else: h.pop(m, None)
    return h
def lin(c, f, d, g):
    h = {}
    for m in set(f) | set(g):
        v = MUL[c][f.get(m, 0)] ^ MUL[d][g.get(m, 0)]
        if v: h[m] = v
    return h
def rank_rows(rows, ncol):
    rows = [r[:] for r in rows]; rk = 0
    for col in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        iv = INV[rows[rk][col]]
        pr = [MUL[iv][x] for x in rows[rk]]; rows[rk] = pr
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                c = rows[i][col]; ri = rows[i]
                rows[i] = [ri[j] ^ MUL[c][pr[j]] for j in range(ncol)]
        rk += 1
    return rk
def form_rank(f, n):
    M = [[0]*n for _ in range(n)]
    for m, c in f.items():
        i, j = [k for k in range(n) if m >> k & 1]
        M[i][j] = c; M[j][i] = c
    return rank_rows(M, n)
def pairs(n): return [(1 << i) | (1 << j) for i in range(n) for j in range(i+1, n)]
def rand2(n): return {m: c for m in pairs(n) for c in [rnd.randrange(4)] if c}
def pencil_min_rank(c1, c2, n):
    els = [c1] + [lin(t, c1, 1, c2) for t in range(4)]
    return min(form_rank(e, n) for e in els)
def nullity(images, ncolsrc):
    # images: list (one per source basis vector) of dict target; nullity of the map
    keys = sorted(set(k for im in images for k in im)); idx = {k: i for i, k in enumerate(keys)}
    rows = []
    for im in images:
        r = [0]*len(keys)
        for k, v in im.items(): r[idx[k]] = v
        rows.append(r)
    return len(images) - rank_rows(rows, len(keys))
def partA(c1, c2, n):
    Q = mul(c1, c2)
    return nullity([mul({m: 1}, Q) for m in pairs(n)], None), bool(Q)
def partB(c1, c2, n):
    ims = [mul({m: 1}, c1) for m in pairs(n)] + [mul({m: 1}, c2) for m in pairs(n)]
    return nullity(ims, None)
def good_pencil(n, thr):
    while True:
        c1, c2 = rand2(n), rand2(n)
        if pencil_min_rank(c1, c2, n) > thr: return c1, c2
okA = okB = 0
for n, trials in ((10, 60), (11, 20)):
    for _ in range(trials):
        c1, c2 = good_pencil(n, 8)
        a, nz = partA(c1, c2, n); b = partB(c1, c2, n)
        assert nz
        okA += a == 2; okB += b == 3
        assert a == 2 and b == 3
print("Part A: kernel = <c1, c2> in", okA, "of 80 pencils; Part B: nullity 3 in", okB, "of 80")
# structured pencils, n = 12: c1 of rank exactly 10 on z0..z9 (radical of dimension 2)
st = 0
while st < 10:
    c1 = rand2(10); c2 = rand2(12)
    if form_rank(c1, 12) != 10 or pencil_min_rank(c1, c2, 12) <= 8: continue
    a, nz = partA(c1, c2, 12); b = partB(c1, c2, 12); st += 1
    assert nz and a == 2 and b == 3
print("structured n = 12 (c1 of rank exactly 10): 10 of 10 pencils with kernel dim 2 and nullity 3")
# a pencil defined over F_2 whose F_2-elements have rank 10 but which is tested over F_4
# control 1: c1 = z0z1+z2z3, c2 = z4z5+z6z7 (ranks 4, n = 8): kernels must be larger
def mono(*ps): return {(1 << i) | (1 << j): 1 for i, j in ps}
c1, c2 = mono((0,1),(2,3)), mono((4,5),(6,7))
a, _ = partA(c1, c2, 8); b = partB(c1, c2, 8)
print("control (ranks 4, n = 8): Part A kernel dim", a, "Part B nullity", b); assert a > 2 and b > 3
# control 2: a pencil over F_4, n = 10, containing an element of rank 4 with the others of rank 10
while True:
    lo = mono((0,1),(2,3)); lo = {m: rnd.randrange(1,4) for m in lo}
    hi = rand2(10)
    els = [lin(t, lo, 1, hi) for t in range(4)]
    if all(form_rank(e, 10) == 10 for e in els): break
a, _ = partA(lo, hi, 10); b = partB(lo, hi, 10)
print("control (one element of rank 4, four of rank 10, n = 10): Part A kernel dim", a, "Part B nullity", b)
print("time %.1f s" % (time.time() - T0))
