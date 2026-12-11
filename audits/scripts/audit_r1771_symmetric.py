#!/usr/bin/env python3
"""Audit run 151 (R811 steps (1), (2), (4); MILESTONE_B Section 639). Independent of r1771_symproof.py.
f(x) = g(abs(x)) on N variables, g(m) = sum_(j <= D) a_j C(m, j) mod 2 (a_D = 1). Exact pair coefficient
c2 = E[(-1)^f(x) x-character of a pair] = 2^-N sum_m (-1)^g(m) (C(N-2, m) - 2 C(N-2, m-1) + C(N-2, m-2)), in exact
rational arithmetic, against: (1) g depends on m mod P, P = 2^t, 2^(t-1) <= D < 2^t; (2) the root-of-unity formula
and the bound abs(c2) <= sqrt(P) cos(pi / P)^(N - 2) <= sqrt(P) exp(-pi^2 (N - 2) / (2 P^2)); (4) the first n at
which C(n, 2) >= 2 + (8 D^2 / pi^2) ln(n^3 (k + 4)) holds for k = 3."""
import random, math, cmath
from fractions import Fraction
from math import comb
rng = random.Random(151); worst = 0.0; nper = 0; cases = 0; maxerr = 0.0
for D in range(1, 9):
    t = D.bit_length(); P = 1 << t
    for _ in range(40):
        a = [rng.randint(0, 1) for _ in range(D)] + [1]
        g = lambda m: sum(a[j] for j in range(D + 1) if (m & j) == j) & 1      # Lucas
        for m in range(0, 300):
            assert g(m) == sum(a[j] * comb(m, j) for j in range(D + 1)) % 2
            if g(m) != g(m % P): nper += 1
        h = [sum((-1) ** g(m) * cmath.exp(-2j * math.pi * r * m / P) for m in range(P)) / P for r in range(P)]
        assert abs(sum(abs(z) ** 2 for z in h) - 1) < 1e-12
        for N in rng.sample(range(3, 140), 6):
            c2 = Fraction(sum((-1) ** g(m) * (comb(N - 2, m) - 2 * (comb(N - 2, m - 1) if m >= 1 else 0) + (comb(N - 2, m - 2) if m >= 2 else 0)) for m in range(N + 1)), 2 ** N)
            w = [cmath.exp(2j * math.pi * r / P) for r in range(P)]
            rf = sum(h[r] * ((1 - w[r]) / 2) ** 2 * ((1 + w[r]) / 2) ** (N - 2) for r in range(P))
            maxerr = max(maxerr, abs(rf - float(c2)))
            b1 = math.sqrt(P) * math.cos(math.pi / P) ** (N - 2); b2 = math.sqrt(P) * math.exp(-math.pi ** 2 * (N - 2) / (2 * P * P))
            assert b1 <= b2 * (1 + 1e-12)
            if b1 > 0: worst = max(worst, abs(float(c2)) / b1)
            cases += 1
print('cases', cases, '; g(m) != g(m mod P):', nper, '; max abs(root-of-unity formula - exact c2):', '%.1e' % maxerr, '; worst abs(c2) / (sqrt(P) cos(pi/P)^(N-2)):', '%.4f' % worst)
for D in (1, 2, 3, 4, 8, 16):
    n = 4
    while comb(n, 2) < 2 + 8 * D * D / math.pi ** 2 * math.log(n ** 3 * 7): n += 1
    print('D = %d: inequality with k = 3 first holds at n = %d' % (D, n), end='; ')
print()
