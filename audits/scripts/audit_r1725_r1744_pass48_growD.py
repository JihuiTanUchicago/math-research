#!/usr/bin/env python3
# Auditor script, run 208, second unit (audit pass 48). Standard library only. r1726_growD.py was not read or run.
# Re-derivation of the matching rows of table 594.1 (R766): F = square wave of period 2D of the number w of present
# edges of a matching with m edges, F(w) = 1 - 2 [((w + c) mod 2D) >= D]; n = 10^6.
# By R748 / R749: planted - null = sum_{j>=1} C(m,j) P_2j (-1)^j a_j, a_j = hat F(any j matching edges),
# P_2j = prod_{i<2j} (k - i)/(n - i). First order = m P_2 a_1 (up to sign); rho = P_2.
# Step 1 (floats): maximize m |a_1| over m and the shift c. Step 2 (exact integers): a_1..a_5 at the maximizer,
# and a rigorous bound for j >= 6 from Parseval (C(m,j) a_j^2 <= 1).
from fractions import Fraction as Fr
from math import lgamma, exp, log, comb, sqrt
def pmf_list(N):  # Bin(N, 1/2)
    l2 = log(2.0)
    return [exp(lgamma(N + 1) - lgamma(b + 1) - lgamma(N - b + 1) - N * l2) for b in range(N + 1)]
def best(D):
    bestv = (0.0, 0, 0)
    for m in range(1, int(1.3 * D * D) + 4):
        p = pmf_list(m - 1)
        for c in range(2 * D):
            s = 0.0
            b = (D - 1 - c) % (2 * D)
            while b <= m - 1: s += p[b]; b += 2 * D
            b = (2 * D - 1 - c) % (2 * D)
            while b <= m - 1: s -= p[b]; b += 2 * D
            if abs(m * s) > bestv[0] + 1e-13: bestv = (abs(m * s), m, c)
    return bestv
def exact_a(m, D, c, jmax):
    F = [1 - 2 * (1 if ((w + c) % (2 * D)) >= D else 0) for w in range(m + 1)]
    out = []
    for j in range(1, jmax + 1):
        row = [1]
        for w in range(1, m - j + 1): row.append(row[-1] * (m - j - w + 1) // w)
        tot = 0
        for s in range(j + 1):
            cs = comb(j, s) * (-1) ** s
            tot += cs * sum(row[w] * F[s + w] for w in range(m - j + 1))
        out.append(Fr(tot, 2 ** m))
    return out
n = 10 ** 6
print('D   m    c   level-1 sum  Adv/(rho D)   table      a_2 = 0 exactly   rigorous bound on abs(full/first - 1), k = 32, 251, 501')
tab = {2: 0.7500, 4: 0.6284, 8: 0.6043, 16: 0.5985, 32: 0.5970, 64: 0.5967}
for D in (2, 4, 8, 16, 32, 64):
    v, m, c = best(D)
    a = exact_a(m, D, c, 5)
    lvl1 = m * abs(a[0])
    res = []
    for k in (32, 251, 501):
        P = lambda t: Fr(1) if t == 0 else P(t - 1) * Fr(k - (t - 1), n - (t - 1))
        Pv = [Fr(1)]
        for t in range(1, 2 * min(m, 40) + 1): Pv.append(Pv[-1] * Fr(max(k - (t - 1), 0), n - (t - 1)))
        first = m * Pv[2] * a[0]
        mid = sum(comb(m, j) * Pv[2 * j] * (-1) ** j * a[j - 1] for j in range(2, min(5, m) + 1)) * (-1)
        tail = sum(sqrt(comb(m, j)) * float(Pv[2 * j]) for j in range(6, min(m, 40) + 1))
        if m > 40: tail += 1e-300  # terms beyond j = 40 are below 1e-200 here (ratio sqrt(m) (k/n)^2 < 1e-4)
        res.append(abs(float(mid / first)) + tail / abs(float(first)))
    print('%-3d %-4d %-3d %.4f       %.4f        %.4f     %-5s             %.1e  %.1e  %.1e'
          % (D, m, c, float(lvl1), float(lvl1) / D, tab[D], a[1] == 0, res[0], res[1], res[2]))
