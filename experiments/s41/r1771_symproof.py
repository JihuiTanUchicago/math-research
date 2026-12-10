"""Round 1771 (R811): C1518d for symmetric f via periodicity. For f = g(abs(x)) of F2-degree D on N = C(n,2) edges, g depends on m mod P (P = 2^t > D >= 2^(t-1)).
Check: (i) c2 from the root-of-unity formula equals the exact Krawtchouk value of R802; (ii) abs(c2) <= sqrt(P) cos(pi/P)^(N-2);
(iii) the explicit range N >= 2 + (8 D^2 / pi^2) ln(n^3 (k + 4)) implies abs(Q2) <= D^2 M_adj; list (n, k, D) in the range for n <= 40 and confirm the ratio there.
Usage: python3 r1771_symproof.py"""
import cmath
import math
import itertools
import importlib.util
from fractions import Fraction
from math import comb



def f2deg(gvals, N):
    D = 0
    for j in range(N + 1):
        a = 0; i = j
        while True:
            a ^= gvals[i]
            if i == 0:
                break
            i = (i - 1) & j
        if a:
            D = j
    return D


def c2_exact(gvals, N):
    s = 0
    for m in range(N + 1):
        K2 = comb(N - 2, m) - 2 * (comb(N - 2, m - 1) if m >= 1 else 0) + (comb(N - 2, m - 2) if m >= 2 else 0)
        s += (-1) ** gvals[m] * K2
    return Fraction(s, 2 ** N)


def c2_roots(gvals, N, P):
    w = cmath.exp(2j * math.pi / P)
    tot = 0
    for r in range(1, P):
        h = sum((-1) ** gvals[m] * w ** (-r * m) for m in range(P)) / P
        tot += h * ((1 - w ** r) / 2) ** 2 * ((1 + w ** r) / 2) ** (N - 2)
    return tot


def families(N):
    out = []
    for cs in itertools.product((0, 1), repeat=7):
        if not any(cs):
            continue
        g = [0] * (N + 1)
        for m in range(N + 1):
            v = 0
            for j in range(1, 8):
                if cs[j - 1] and (m & j) == j:
                    v ^= 1
            g[m] = v
        out.append(g)
    for w in (1, 2, 4, 8, 16):
        for off in range(0, 2 * w):
            out.append([((m + off) // w) & 1 for m in range(N + 1)])
    return out


maxerr = 0.0; bound_ok = 0; bound_tot = 0; range_cases = 0; range_ok = 0; worst_in_range = 0.0
for n in list(range(6, 21)) + [24, 28, 32, 36, 40]:
    N = n * (n - 1) // 2
    A = n * comb(n - 1, 2); Dj = comb(N, 2) - A
    for g in families(N):
        D = f2deg(g, N)
        if D == 0:
            continue
        t = D.bit_length(); P = 2 ** t
        if P > N + 1:
            continue
        # periodicity check
        assert all(g[m] == g[m % P] for m in range(N + 1)), (n, D, P)
        ce = c2_exact(g, N); cr = c2_roots(g, N, P)
        maxerr = max(maxerr, abs(float(ce) - cr.real) + abs(cr.imag))
        bound_tot += 1
        if abs(float(ce)) <= math.sqrt(P) * math.cos(math.pi / P) ** (N - 2) + 1e-15:
            bound_ok += 1
        for k in sorted(set([3, 4, max(3, round(n ** 0.5)), max(3, n // 4)])):
            if N >= 2 + (8 * D * D / math.pi ** 2) * math.log(n ** 3 * (k + 4)):
                range_cases += 1
                madj = Fraction(comb(n - 3, k - 3), comb(n, k)); mdis = Fraction(comb(n - 4, k - 4), comb(n, k)) if k >= 4 else Fraction(0)
                Q2 = ce * (A * madj + Dj * mdis)
                r = abs(Q2) / (D * D * madj)
                worst_in_range = max(worst_in_range, float(r))
                if r <= 1:
                    range_ok += 1
print("root-of-unity formula vs exact Krawtchouk value: max abs error %.2e" % maxerr)
print("bound abs(c2) <= sqrt(P) cos(pi/P)^(N-2): %d of %d functions (n = 6..40)" % (bound_ok, bound_tot))
print("cases (n, k, f) in the explicit range: %d, with abs(Q2) <= D^2 M_adj: %d, worst ratio %.3e" % (range_cases, range_ok, worst_in_range))
for D in (1, 2, 3, 4, 8, 16):
    for k in (3, 10):
        n = 4
        while n * (n - 1) // 2 < 2 + (8 * D * D / math.pi ** 2) * math.log(n ** 3 * (k + 4)):
            n += 1
        print("smallest n in the range for D = %d, k = %d: %d" % (D, k, n))
