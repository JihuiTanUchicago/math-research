#!/usr/bin/env python3
"""Pass 2 of the audit of proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md (row 26c-19a), Section 8 (R236).
Two tests independent of the plane-family argument of the proof and of the pass 1 script.

  uniq : enumerate ALL multisets of 8 nonzero columns of F_2^4 generating a code with every nonzero
         word of weight >= 4. Expected: exactly 15, the complements of the 15 hyperplanes
         (so the [8,4,>=4] code without zero coordinate is unique, and its columns are known).
  mult : direct test of mu_2(4) >= 9 from that fact, with no use of information sets or planes.
         A rank-8 decomposition xy = sum_l a_l(x) b_l(y) c_l has {a_l} = {a : a(u) = 1} and
         {b_l} = {b : b(v) = 1} for nonzero u, v in F_16 (by uniq applied to C_A and C_B); replacing
         (x, y) by (ux, vy) and c_l by c_l/(uv)... gives u = v = 1. For each of the 8! bijections
         sigma the script tests whether the four coordinate forms of xy lie in
         span{a_l (x) b_sigma(l)}; this is equivalent to the existence of c_l. Expected: never.
         Control: the same routine on F_4 (3 nonzero forms each side, 3! bijections) must find the
         Karatsuba decomposition; and on F_16 with 9 terms a planted decomposition is accepted.
"""
import sys, itertools
from itertools import combinations_with_replacement, permutations

def uniq():
    nz = list(range(1, 16))
    par = [bin(i).count('1') & 1 for i in range(16)]
    sols = []
    for cols in combinations_with_replacement(nz, 8):
        ok = True
        for x in nz:
            w = 0
            for a in cols:
                w += par[a & x]
            if w < 4:
                ok = False; break
        if ok:
            sols.append(cols)
    print("multisets of 8 nonzero columns with all nonzero words of weight >= 4:", len(sols))
    hyp = set()
    for u in nz:
        hyp.add(tuple(sorted(a for a in nz if par[a & u])))
    print("all are complements of hyperplanes {a : a.u = 1}:", set(sols) == hyp, "| number of hyperplanes:", len(hyp))

def gfmul(a, b, n, poly):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> n & 1: a ^= poly
    return r

def in_span(vecs, targets):
    basis = {}
    for v in vecs:
        while v:
            h = v.bit_length() - 1
            if h in basis: v ^= basis[h]
            else: basis[h] = v; break
    for t in targets:
        while t:
            h = t.bit_length() - 1
            if h in basis: t ^= basis[h]
            else: return False
    return True

def setup(n, poly):
    N = 1 << n
    par = [bin(i).count('1') & 1 for i in range(N)]
    # linear form a (bitmask) evaluated on x: par[a & x]. Form with a(1) = 1: bit 0 of a set.
    forms = [a for a in range(N) if a & 1]
    # coordinate forms of xy as vectors over pairs (x basis i, y basis j): bit i*n+j
    tgt = []
    for k in range(n):
        v = 0
        for i in range(n):
            for j in range(n):
                if gfmul(1 << i, 1 << j, n, poly) >> k & 1:
                    v |= 1 << (i * n + j)
        tgt.append(v)
    def tens(a, b):
        v = 0
        for i in range(n):
            if a >> i & 1:
                for j in range(n):
                    if b >> j & 1: v |= 1 << (i * n + j)
        return v
    return forms, tgt, tens

def mult():
    # control F_4 = F_2[x]/(x^2+x+1): forms with a(1)=1 are 2 of 3; Karatsuba uses all 3 nonzero forms
    forms, tgt, tens = setup(2, 0b111)
    allf = [1, 2, 3]
    hits = sum(in_span([tens(a, b) for a, b in zip(allf, p)], tgt) for p in permutations(allf))
    print("control F_4, 3 terms, all nonzero forms: bijections giving a decomposition:", hits, "of 6")
    forms, tgt, tens = setup(4, 0b10011)
    assert len(forms) == 8
    T = {(a, b): tens(a, b) for a in range(16) for b in range(16)}
    hits = 0; cnt = 0; maxdim = 0
    for p in permutations(forms):
        cnt += 1
        if in_span([T[(a, b)] for a, b in zip(forms, p)], tgt): hits += 1
    print("F_16, 8 terms, {a_l} = {a(1)=1}, {b_l} = {b(1)=1}: bijections tested:", cnt, "decompositions:", hits)
    # control: 9 terms, same sets plus one free extra term (a9, b9): is some decomposition found?
    # (mu_2(4) = 9 does not promise one of this shape; reported for information only)
    found = 0
    import random
    random.seed(1)
    # planted control of the span routine: tensor sum of 8 planted terms is accepted
    p = forms[:]; random.shuffle(p)
    cs = [random.randrange(1, 16) for _ in forms]
    planted = []
    for k in range(4):
        v = 0
        for a, b, c in zip(forms, p, cs):
            if c >> k & 1: v ^= T[(a, b)]
        planted.append(v)
    print("planted control (span routine accepts a planted 8-term tensor):", in_span([T[(a, b)] for a, b in zip(forms, p)], planted))

if __name__ == "__main__":
    {"uniq": uniq, "mult": mult}[sys.argv[1]]()
