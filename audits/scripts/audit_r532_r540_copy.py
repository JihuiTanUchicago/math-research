# Auditor script (run 58) for proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 141 to 232 (rounds 532 to 540; R094).
# Standard library only. Exhaustive over F_2:
#  (1) partition rank of ALL 2x2x2x2 tensors (breadth-first over sums of partition-rank-1 terms), slice rank of ALL
#      2x2x2 tensors, and prk(C_1(T3)) = sr(T3) for all 256 tensors T3 (R094, k = 1, format 2x2x2);
#  (2) the facts quoted in rounds 535 and 536 (structured instance; product support minus the diagonal, n = 3).
import itertools
def tens_terms(nmodes, dim=2):
    """all partition-rank-1 tensors of format dim^nmodes over F_2, as bitmasks over cells"""
    cells = list(itertools.product(range(dim), repeat=nmodes)); idx = {c: i for i, c in enumerate(cells)}
    out = set()
    modes = list(range(nmodes))
    for r in range(1, nmodes // 2 + 1):
        for A in itertools.combinations(modes, r):
            B = [m for m in modes if m not in A]
            if 2 * r == nmodes and 0 not in A: continue
            cA = list(itertools.product(range(dim), repeat=len(A))); cB = list(itertools.product(range(dim), repeat=len(B)))
            for fa in range(1, 1 << len(cA)):
                sa = [c for i, c in enumerate(cA) if fa >> i & 1]
                for fb in range(1, 1 << len(cB)):
                    m = 0
                    for ca in sa:
                        for i, cb in enumerate(cB):
                            if fb >> i & 1:
                                cell = [0] * nmodes
                                for a, v in zip(A, ca): cell[a] = v
                                for b, v in zip(B, cb): cell[b] = v
                                m |= 1 << idx[tuple(cell)]
                    out.add(m)
    return cells, idx, out
def ranks(nbits, terms):
    rk = {0: 0}; layer = [0]; r = 0
    while len(rk) < 1 << nbits:
        r += 1; new = []
        for a in layer:
            for b in terms:
                c = a ^ b
                if c not in rk: rk[c] = r; new.append(c)
        layer = new
    return rk
c3, i3, t3 = tens_terms(3); sr = ranks(8, t3)
c4, i4, t4 = tens_terms(4); print("partition-rank-1 terms: 2x2x2:", len(t3), " 2x2x2x2:", len(t4), flush=True)
prk = ranks(16, t4)
from collections import Counter
print("slice rank distribution, all 2x2x2 tensors:", sorted(Counter(sr.values()).items()))
print("partition rank distribution, all 2x2x2x2 tensors:", sorted(Counter(prk.values()).items()))
bad = 0; dist = Counter()
for T in range(256):
    m = 0
    for (a, b, c) in c3:
        if T >> i3[(a, b, c)] & 1: m |= 1 << i4[(a, b, c, c)]
    bad += prk[m] != sr[T]; dist[(sr[T], prk[m])] += 1
print("R094, k = 1, all 256 tensors T3 of format 2x2x2: (sr, prk(C_1)) counts", sorted(dist.items()), "mismatches", bad)
# round 535: T = sum x_a y_b z_{1-a} w_{1-b} (n = 2): partition rank 1, slice cover 2
m = 0
for a in range(2):
    for b in range(2): m |= 1 << i4[(a, b, 1 - a, 1 - b)]
print("round 535 structured instance n = 2: prk =", prk[m])
# round 536 item 1: support {(a,b,2-a,2-b): a != b}, n = 3
S = [(a, b, 2 - a, 2 - b) for a in range(3) for b in range(3) if a != b]
anti = all(not (p != q and all(x <= y for x, y in zip(p, q))) for p in S for q in S)
def rect_free(S, A):
    B = [i for i in range(4) if i not in A]
    P = {(tuple(c[i] for i in A), tuple(c[i] for i in B)) for c in S}
    R = {p for p, _ in P}; C = {q for _, q in P}
    return not any((p, q) in P and (p, q2) in P and (p2, q) in P and (p2, q2) in P
                   for p in R for p2 in R if p < p2 for q in C for q2 in C if q < q2)
def gf2rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p; rows = [x ^ p if x & lb else x for x in rows]
    return r
def flat_rank(S, A):
    B = [i for i in range(4) if i not in A]; rows = {}
    cols = {}
    for c in S:
        q = tuple(c[i] for i in B); cols.setdefault(q, len(cols))
        p = tuple(c[i] for i in A); rows[p] = rows.get(p, 0) | 1 << cols[q]
    return gf2rank(rows.values())
slices = [(g, v) for g in range(4) for v in range(3)]
cover = min(r for r in range(1, 7) for C in itertools.combinations(slices, r) if all(any(c[g] == v for g, v in C) for c in S))
print("round 536 item 1: antichain", anti, "| rectangle-free for the splits 12|34, 13|24, 14|23:",
      [rect_free(S, A) for A in ((0, 1), (0, 2), (0, 3))], "| slice cover", cover,
      "| F_2 flattening ranks:", [flat_rank(S, A) for A in ((0, 1), (0, 2), (0, 3))])
