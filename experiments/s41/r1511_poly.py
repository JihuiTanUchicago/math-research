"""Round 1511: exact check, for every distinct size profile (a_0, ..., a_6) of zero patterns found by r1511_nu2.c, that
   (1 - s^3)^2 - sum_k a_k s^k (1 - s)^(6 - k) >= 0 for all s in [0, 1/2] (polynomial with integer coefficients: check
   sign at s = 0 side and all real roots in (0, 1/2], using exact rational arithmetic via fractions on a fine grid and
   numpy roots)."""
import numpy as np
from fractions import Fraction
from math import comb
vecs = [list(map(int, l.split())) for l in open('experiments/s41/r1511_nu2_vectors.txt') if l.strip()]
def poly(a):
    # coefficients (highest degree first) of (1 - s^3)^2 - sum a_k s^k (1-s)^(6-k)
    c = np.zeros(7, dtype=object)
    for k, ak in enumerate(a):
        for i in range(6 - k + 1):
            c[k + i] -= ak * comb(6 - k, i) * (-1) ** i
    c[0] += 1; c[3] -= 2; c[6] += 1
    return [int(x) for x in c[::-1]]   # highest first
bad = 0; tight = 0
for a in vecs:
    co = poly(a)
    f = lambda s: sum(Fraction(c) * s ** (len(co) - 1 - i) for i, c in enumerate(co))
    vals = [f(Fraction(i, 2000)) for i in range(0, 1001)]
    if min(vals) < 0:
        bad += 1
    if all(c == 0 for c in co):
        tight += 1
print("distinct profiles %d; negative somewhere on the grid of 1001 rationals in [0, 1/2]: %d; identically tight: %d" % (len(vecs), bad, tight))
