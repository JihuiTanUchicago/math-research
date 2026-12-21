"""Audit run 350 (pass 2 of checklist row 26c-5zc): Lemma WB, Section 21 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md (round 1162), by an exact closed form.

X = p-thinning of a set of M elements, p uniform on [p0, p1].  Since
  int_0^x C(M,j) p^j (1-p)^(M-j) dp = Pr[Bin(M+1, x) >= j+1] / (M+1),
the slice mass is
  Pr[|X| = j] = (Pr[Bin(M+1,p1) >= j+1] - Pr[Bin(M+1,p0) >= j+1]) / ((p1-p0)(M+1)) <= 1/((p1-p0)(M+1)).
Lemma WB: discrepancy of the band test = Pr[|X| in [w-1, w+b]] (b + 2 weights).
The note reports r * max_w of this for r = 1023, 4095 ('|H_u| = r/2').
Exact rational arithmetic; the author's script was not read.
"""
from fractions import Fraction as Fr
from math import comb
import sys

def masses(M, p0, p1):
    N = M + 1
    def tail(p):  # T[j] = Pr[Bin(N,p) >= j]
        pm = [comb(N, i) * p**i * (1 - p)**(N - i) for i in range(N + 1)]
        T = [Fr(0)] * (N + 2)
        for i in range(N, -1, -1):
            T[i] = T[i + 1] + pm[i]
        return T
    T1, T0 = tail(p1), tail(p0)
    return [(T1[j + 1] - T0[j + 1]) / ((p1 - p0) * N) for j in range(M + 1)]

def run(r, M):
    ms = masses(M, Fr(1, 4), Fr(1, 2))
    assert sum(ms) == 1
    out = []
    for b in (0, 1, 3, 7, 15):
        k = b + 2
        best = max(sum(ms[i:i + k]) for i in range(0, M + 2 - k))
        out.append(float(r * best))
    cap = float(Fr(4, M + 1) * r)
    print("r = %d, M = %d: r * max_w Pr = %s ; exact cap 4 r (b+2)/(M+1) = %.4f (b+2)"
          % (r, M, ", ".join("%.2f" % v for v in out), cap))

if __name__ == "__main__":
    run(1023, 511)
    run(1023, 512)
    if len(sys.argv) > 1:
        run(4095, 2047)
