#!/usr/bin/env python3
"""Audit run 130, second unit: MILESTONE_B_FILTERS_CLAUDE.md Sections 465 to 468 (R643, R644, R646).
Python 3 standard library only.  Reusable: slices(mons, N) -> list over x of the slice matrix rows
(bitmask rows) of a trilinear form given by monomials (i, j, l) = x_i y_j z_l; a2(mons, N, Smask) =
2^(-a(S)) exactly (Fraction); star(n) star form; f_q(mons, N, q)."""
import random, itertools, math
from fractions import Fraction
random.seed(1300)

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r

def a2(mons, N, S):
    """2^(-a(S)) = E_(x in F2^S) 2^(-rank T(x,.,.)[S,S])"""
    idx = [i for i in range(N) if S >> i & 1]
    tot = Fraction(0)
    ms = [(i, j, l) for (i, j, l) in mons if S >> i & 1 and S >> j & 1 and S >> l & 1]
    for xs in itertools.product((0, 1), repeat=len(idx)):
        x = {i: b for i, b in zip(idx, xs)}
        rows = [0] * N
        for (i, j, l) in ms:
            if x[i]: rows[j] ^= 1 << l
        tot += Fraction(1, 2 ** rank(rows))
    return tot / 2 ** len(idx)

def lg(fr): return math.log2(fr.numerator) - math.log2(fr.denominator)

# B1: R643, all centers, n <= 10
viol = 0; cases = 0
for n in (4, 6, 8, 10):
    for p in (0.05, 0.1, 0.2, 0.35, 0.5):
        binc = [math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(n + 1)]
        for w in range(n + 1):           # by symmetry only the weight of the center matters
            # distance = (#zeros of z hit) + (#ones of z missed): Bin(n-w, p) + Bin(w, 1-p)
            d = [0.0] * (n + 1)
            for i in range(n - w + 1):
                for j in range(w + 1):
                    d[i + j] += math.comb(n - w, i) * p ** i * (1 - p) ** (n - w - i) * math.comb(w, j) * (1 - p) ** j * p ** (w - j)
            for r in range(n + 1):
                cases += 1
                if sum(d[:r + 1]) > sum(binc[:r + 1]) + 1e-12: viol += 1
print("B1 R643 ball bound: cases", cases, "violations", viol)

# B2: MONOTONE, DELETION, TOWER, and the exact deletion average, random forms N = 4, 5
vm = vd = vt = vx = 0; nform = 0; strict = 0
for N in (4, 5):
    for dens in (0.1, 0.25, 0.5):
        for _ in range(8):
            mons = [(i, j, l) for i in range(N) for j in range(N) for l in range(N) if random.random() < dens]
            A = {S: a2(mons, N, S) for S in range(1 << N)}
            full = (1 << N) - 1; nform += 1
            for S in range(1 << N):
                k = N - bin(S).count('1')
                if A[S] * Fraction(1, 8 ** k) > A[full]: vd += 1          # a(S) >= a(N) - 3k
                for S1 in range(1 << N):
                    if S & S1 == S and A[S] < A[S1]: vm += 1              # a(S) <= a(S1)
            def f(q, base):
                return sum(q ** bin(S).count('1') * (1 - q) ** (bin(base).count('1') - bin(S).count('1')) * A[S]
                           for S in range(1 << N) if S & base == S)
            for q1, q2 in ((Fraction(9, 10), Fraction(9, 10)), (Fraction(7, 10), Fraction(1, 2))):
                lhs = f(q1 * q2, full)
                rhs = sum(q1 ** bin(S1).count('1') * (1 - q1) ** (N - bin(S1).count('1')) * f(q2, S1) for S1 in range(1 << N))
                if lhs != rhs: vt += 1
            for q in (Fraction(9, 10), Fraction(1, 2)):
                if f(q, full) > A[full] * (1 + 7 * (1 - q)) ** N: vx += 1
                strict += f(q, full) > A[full]
print("B2 random forms:", nform, "; MONOTONE violations", vm, "; DELETION", vd, "; TOWER (exact fractions)", vt,
      "; f_T(q) <= 2^(-arank) (1 + 7(1-q))^N violations", vx, "; cases with f_T(q) > f_T(1):", strict)

# B3: star form and the constant of 466.3
def star(n, off=0):
    m = []
    for i in range(1, n + 1):
        m += [(off, off + i, off + i), (off + i, off, off + i), (off + i, off + i, off)]
    return m
for n in (2, 3, 4, 5, 6, 8):
    al = -lg(a2(star(n), n + 1, (1 << (n + 1)) - 1))
    print("B3 star with %d leaves: arank = %.4f ; after deleting the centre: %.4f" % (n, al, -lg(a2(star(n), n + 1, ((1 << (n + 1)) - 1) ^ 1))))
n = 5
mons = star(n) + [(n + 1 + t, n + 1 + t, n + 1 + t) for t in range(3)]
N = n + 4; full = (1 << N) - 1
aN = -lg(a2(mons, N, full)); aS = -lg(a2(mons, N, full ^ 1))
q0 = 1 - 1 / (2 * N)
print("B3 counterexample to 466.3: N = %d, q0 = 1 - 1/(2N) = %.4f, 6(1-q0)N = %.3f, arank = %.4f (>= 6(1-q0)N: %s);"
      % (N, q0, 6 * (1 - q0) * N, aN, aN >= 6 * (1 - q0) * N))
print("   S = [N] minus the centre, N - |S| = 1 <= 2(1-q0)N = %.3f ; a(S) = %.4f ; arank/2 = %.4f ; a(S) >= arank/2: %s"
      % (2 * (1 - q0) * N, aS, aN / 2, aS >= aN / 2))
for t in (0.01, 0.05, 0.1):
    print("B3 corrected threshold: 2 log2(1 + 7 t) / t = %.2f at t = 1 - q0 = %.2f (limit 14/ln 2 = %.2f)" % (2 * math.log2(1 + 7 * t) / t, t, 14 / math.log(2)))

# B4: PLANTED-REDUCTION degree count
ok = all(((s - 1) // 2) * ((s - 1) - (s - 1) // 2) < (s // 2) * (s - s // 2) for s in range(2, 200))
mx = all(max(i * (t - i) for i in range(t + 1)) == (t // 2) * (t - t // 2) for t in range(1, 200))
print("B4 floor((s-1)/2) ceil((s-1)/2) < floor(s/2) ceil(s/2) for 2 <= s < 200:", ok, "; max_i i(t-i) formula:", mx)
