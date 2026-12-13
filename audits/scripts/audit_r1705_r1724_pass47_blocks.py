#!/usr/bin/env python3
# Auditor script, run 208 (audit pass 47), rounds 1705 to 1724. Standard library only, exact rationals.
# Part A: first audit of the two deterministic rows and the law row of table 576.2 (R748 (iii)), n = 7.
# Part B: first audit of the column 'symmetric on N variables' of table 573.1 (R745) and of
#         'symmetric over all N <= 64 at D = 3: level 1 max 1.5 (N = 3)'.
# The author's scripts were not run; r1708_vertexmoebius.py was read only for the definition of the two cases.
from fractions import Fraction as Fr
from itertools import combinations
from math import comb

def psi_rows(n, J, G):
    # F = +-1 function of the edges in J (list of vertex pairs), G maps the tuple of bits to +-1
    m = len(J)
    vals = {x: G(tuple((x >> i) & 1 for i in range(m))) for x in range(1 << m)}
    psi = {}
    for S in range(1, 1 << m):
        c = sum(vals[x] * (-1) ** bin(x & S).count('1') for x in range(1 << m))
        if c == 0: continue
        c = Fr(c, 1 << m) * (-1) ** bin(S).count('1')
        U = frozenset(v for i in range(m) if (S >> i) & 1 for v in J[i])
        psi[U] = psi.get(U, 0) + c
    out = []
    for u in range(2, n + 1):
        vs = [abs(psi.get(frozenset(U), Fr(0))) for U in combinations(range(n), u)]
        out.append((u, float(sum(vs) / len(vs)), float(max(vs))))
    return out

print('Part A: table 576.2, n = 7 (mean / max abs Psi by u)')
maj = lambda b: 1 - 2 * (1 if sum(b) >= 2 else 0)
print(' MAJ3 matching (as F2 polynomial e_2 of three matching edges):')
for r in psi_rows(7, [(0, 1), (2, 3), (4, 5)], maj): print('   u=%d %.4f / %.4f' % r)
J = [(0, 1), (2, 3), (4, 5), (0, 2), (1, 4), (3, 6)]
sq = lambda b: 1 - 2 * (1 if ((sum(b) + 2) % 8) >= 4 else 0)
print(' square wave D = 4 (period 8, shift 2) on the 6 edges', J)
for r in psi_rows(7, J, sq): print('   u=%d %.4f / %.4f' % r)
print(' law 2^(-(21 - C(u,2))/2):', ['%.4f' % 2 ** (-(21 - comb(u, 2)) / 2) for u in range(2, 8)])

print('Part B: symmetric F2-polynomials of degree <= D on N variables (level-1 sum, level-2 sum, maxima)')
def sym_levels(N, D):
    best1 = best2 = Fr(0); arg1 = None
    for a in range(1 << D):          # coefficients of e_1..e_D
        f = [sum(((a >> (j - 1)) & 1) * (comb(w, j) & 1) for j in range(1, D + 1)) & 1 for w in range(N + 1)]
        F = [1 - 2 * b for b in f]
        # hat F(e_1): sum over weight w of the rest (N-1 bits), x_1 = 0 or 1
        h1 = sum(Fr(comb(N - 1, w), 2 ** N) * (F[w] - F[w + 1]) for w in range(N))
        h2 = sum(Fr(comb(N - 2, w), 2 ** N) * (F[w] - 2 * F[w + 1] + F[w + 2]) for w in range(N - 1)) if N >= 2 else Fr(0)
        l1 = N * abs(h1); l2 = comb(N, 2) * abs(h2)
        if l1 > best1: best1, arg1 = l1, a
        best2 = max(best2, l2)
    return best1, best2, arg1
for N, D in ((4, 2), (4, 3), (5, 2), (6, 2), (5, 3)):
    b1, b2, a = sym_levels(N, D)
    print('   N=%d D=%d  level 1 max %s = %.4f   level 2 max %s = %.4f' % (N, D, b1, float(b1), b2, float(b2)))
mx = max((sym_levels(N, 3)[0], N) for N in range(1, 65))
print('   D = 3, N = 1..64: max level-1 sum %s at N = %d' % mx)
mx2 = max((sym_levels(N, 2)[1], N) for N in range(2, 65))
print('   D = 2, N = 2..64: max level-2 sum %s at N = %d (auditor lemma of run 143: 21/8 at N = 7)' % mx2)
