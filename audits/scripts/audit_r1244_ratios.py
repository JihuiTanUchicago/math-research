#!/usr/bin/env python3
"""Audit run 192: the ratios of MILESTONE_B_FILTERS_CLAUDE.md Section 104 (round 1244) for every level-count vector
produced by audit_r1244_levels.c.  phi(q) = sum_w a_w q^w (1-q)^(M-w).
  R0 = |phi''| q (1-q) / (phi' sqrt(M log(e / phi')))            where phi' < e      (C1243, original form)
  R1 = |phi''| q (1-q) / (phi' sqrt(M (1 + log^+(1 / phi'))))                         (C1243', corrected form)
Grid: G points in (0, 1), default 4001 (the author used 197).  usage: python3 audit_r1244_ratios.py levels.txt [G]"""
import sys, math
G = int(sys.argv[2]) if len(sys.argv) > 2 else 4001
qs = [(i + 1) / (G + 1) for i in range(G)]
best0 = {}; best1 = {}
for line in open(sys.argv[1]):
    t = list(map(int, line.split())); M, a = t[0], t[1:]
    if sum(a) in (0, 2 ** M): continue
    for q in qs:
        r = 1 - q; d1 = d2 = 0.0
        for w, c in enumerate(a):
            if not c: continue
            u = M - w
            # derivatives of q^w r^u
            t1 = (w * q ** (w - 1) * r ** u if w else 0.0) - (u * q ** w * r ** (u - 1) if u else 0.0)
            t2 = ((w * (w - 1) * q ** (w - 2) * r ** u if w > 1 else 0.0) - (2 * w * u * q ** (w - 1) * r ** (u - 1) if w and u else 0.0)
                  + (u * (u - 1) * q ** w * r ** (u - 2) if u > 1 else 0.0))
            d1 += c * t1; d2 += c * t2
        if d1 <= 1e-300: continue
        num = abs(d2) * q * r / d1
        R1 = num / math.sqrt(M * (1 + max(0.0, -math.log(d1))))
        if R1 > best1.get(M, (0,))[0]: best1[M] = (R1, q, a)
        if d1 < math.e:
            R0 = num / math.sqrt(M * (1 - math.log(d1)))
            if R0 > best0.get(M, (0,))[0]: best0[M] = (R0, q, a)
for M in sorted(best1):
    print("M = %d: corrected form max R1 = %.4f at q = %.4f, vector %s ; original form max R0 (where phi' < e) = %.4f at q = %.4f, vector %s"
          % (M, *best1[M], *best0.get(M, (0, 0, None))))
