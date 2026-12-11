"""Audit run 156: square waves of width w = D (a power of 2, F2-degree exactly w) in the number of chosen edges of a
star with m edges: ratio abs(W2)/D^2 = C(m,2) abs(c2)/D^2, maximised over m and the offset. Exact integers, float output.
usage: python3 audit_r1762_star_square.py 2 4 8 16 32"""
import sys
from math import comb, pi, exp


def lucas_deg(g, m):
    D = 0
    for j in range(m + 1):
        if sum(g[i] for i in range(j + 1) if i & j == i) & 1:
            D = j
    return D


for w in map(int, sys.argv[1:]):
    best = (0, 0, 0)
    for m in range(max(2, w), 3 * w * w + 8):
        K2 = [comb(m - 2, x) - 2 * (comb(m - 2, x - 1) if x >= 1 else 0) + (comb(m - 2, x - 2) if x >= 2 else 0) for x in range(m + 1)]
        for off in range(2 * w):
            s = sum(K2[x] * (1 - 2 * (((x + off) // w) & 1)) for x in range(m + 1))
            r = abs(s) * comb(m, 2) / (1 << m) / (w * w)
            if r > best[0]:
                best = (r, m, off)
    r, m, off = best
    D = lucas_deg([((x + off) // w) & 1 for x in range(m + 1)], m)
    print("w=%2d: max ratio %.4f at m=%d (16 w^2/pi^2 = %.1f), offset %d, F2-degree %d; first-harmonic prediction (128/pi^3) e^-2 = %.4f"
          % (w, r, m, 16 * w * w / pi ** 2, off, D, 128 / pi ** 3 * exp(-2)))
