#!/usr/bin/env python3
"""Second AI audit, pass 2, of proofs/FPT_STEP5_EXTENSION.md: the counting bound of Section 5.
Claim: the number of alternating forms of rank <= rho on F_2^D is at most 2^{rho D + rho^2}
(rank = matrix rank = dimension of the support). Exhaustive for D <= 6, and compared with the
classical closed formula for the number of alternating matrices of rank 2s over F_q,
  N(D, 2s) = q^{s(s-1)} prod_{i=0}^{2s-1} (q^{D-i} - 1) / prod_{i=1}^{s} (q^{2i} - 1),
which is then used for larger D. Run: python3 audits/scripts/audit_fpt_step5_pass2.py (about 10 s)
"""
import itertools, sys
def rank(rows):
    piv = {}; r = 0
    for v in rows:
        while v:
            h = v.bit_length()
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r
def formula(D, s, q=2):
    num = q ** (s * (s - 1))
    for i in range(2 * s): num *= q ** (D - i) - 1
    den = 1
    for i in range(1, s + 1): den *= q ** (2 * i) - 1
    assert num % den == 0
    return num // den
ok = True
for D in range(1, 7):
    pairs = list(itertools.combinations(range(D), 2)); cnt = {}
    for bits_ in range(1 << len(pairs)):
        rows = [0] * D
        for t, (i, j) in enumerate(pairs):
            if bits_ >> t & 1: rows[i] |= 1 << j; rows[j] |= 1 << i
        r = rank(rows); cnt[r] = cnt.get(r, 0) + 1
    assert all(r % 2 == 0 for r in cnt)
    for s in range(D // 2 + 1):
        ok &= cnt.get(2 * s, 0) == formula(D, s)
    print(f"D={D}: counts by rank {dict(sorted(cnt.items()))} = closed formula: {ok}")
worst = 0.0; import math
for D in range(1, 120):
    for rho in range(0, D + 3):
        tot = sum(formula(D, s) for s in range(0, min(rho, D) // 2 + 1))
        if tot > 2 ** (rho * D + rho * rho): ok = False
        if rho >= 1: worst = max(worst, math.log2(tot) / (rho * D + rho * rho))
print(f"bound 2^(rho D + rho^2): holds for D < 120, all rho; largest ratio log2(count) / (rho D + rho^2) = {worst:.3f}")
print("ALL CHECKS PASSED" if ok else "FAILURE"); sys.exit(0 if ok else 1)
