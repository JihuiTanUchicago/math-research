#!/usr/bin/env python3
"""Audit run 354, pass 2 of rounds 1235 to 1244 (row 26c-5zj). Standard library only.
Part 1: Lemma STAR (a) (Section 102 of MILESTONE_B_FILTERS_CLAUDE.md) from the graph model: n = 5, all 168 monotone
        g on the 4 star pairs of vertex 0; planted law by enumeration of (star of W, K); mixture formula; Jensen bound.
Part 2: Lemma STAR (b): |phi''| q (1-q) <= (M-1) phi' for ALL monotone functions on M <= 5 bits (exact rationals on
        a grid of q); the C1243' ratio maxima of Section 104 as a control of the enumeration.
Part 3: Section 103 (a) by computation: the single-pair codegree threshold [codeg(1,2) >= th] (a monotone function of
        TWO stars); exact planted and random probabilities under binomial planting; worst ratio N*defect/(1+Delta I).
Usage: python3 audit_routeB_r1242_star_codeg_pass2.py
"""
import math, itertools
from fractions import Fraction as Fr

def monotone_functions(M):
    """all monotone f: {0,1}^M -> {0,1} as truth-table ints (bit x set iff f(x) = 1), by adding one variable at a time"""
    fs = [0, 1]  # M = 0: constants; truth table over 1 point
    for m in range(1, M + 1):
        half = 1 << (m - 1)
        new = []
        for f0 in fs:
            for f1 in fs:
                if f0 & ~f1 == 0: new.append(f0 | (f1 << half))   # f(x,0) <= f(x,1)
        fs = new
    return fs

def levels(f, M):
    c = [0] * (M + 1)
    for x in range(1 << M):
        if f >> x & 1: c[bin(x).count('1')] += 1
    return tuple(c)

def phi012(c, M, q):
    """phi, phi', phi'' at q for level counts c (exact if q is a Fraction)"""
    P = [0, 0, 0]
    for k, ck in enumerate(c):
        if not ck: continue
        a, b = k, M - k
        f0 = q ** a * (1 - q) ** b
        f1 = (a * q ** (a - 1) * (1 - q) ** b if a else 0) - (b * q ** a * (1 - q) ** (b - 1) if b else 0)
        f2 = ((a * (a - 1) * q ** (a - 2) * (1 - q) ** b if a > 1 else 0)
              - (2 * a * b * q ** (a - 1) * (1 - q) ** (b - 1) if a and b else 0)
              + (b * (b - 1) * q ** a * (1 - q) ** (b - 2) if b > 1 else 0))
        P[0] += ck * f0; P[1] += ck * f1; P[2] += ck * f2
    return P

def part1():
    n = 5; M = n - 1
    fs = monotone_functions(M)
    worst_mix = 0; worst_bound = None; cnt = 0
    for (a, pp) in ((Fr(1, 2), Fr(1, 5)), (Fr(3, 10), Fr(2, 5)), (Fr(1, 10), Fr(11, 20))):
        p = pp + (1 - pp) * a * a; q1 = pp + (1 - pp) * a
        # law of the star of vertex 0 in W + E(K): enumerate W on the 4 star pairs and K on 5 vertices
        law = {}
        for w in range(1 << M):
            pw = Fr(1)
            for i in range(M): pw *= pp if w >> i & 1 else 1 - pp
            for K in range(1 << n):
                pk = Fr(1)
                for v in range(n): pk *= a if K >> v & 1 else 1 - a
                star = w
                if K & 1:
                    for i in range(M):
                        if K >> (i + 1) & 1: star |= 1 << i
                law[star] = law.get(star, 0) + pw * pk
        grid = [pp + (q1 - pp) * Fr(i, 60) for i in range(61)]
        for f in fs:
            c = levels(f, M)
            planted = sum(pr for s, pr in law.items() if f >> s & 1)
            mix = (1 - a) * phi012(c, M, pp)[0] + a * phi012(c, M, q1)[0]
            worst_mix = max(worst_mix, abs(planted - mix))
            rnd = phi012(c, M, p)[0]
            sup2 = max(abs(phi012(c, M, q)[2]) for q in grid)   # phi'' has degree 2 here; grid sup is a lower bound of the sup
            bound = Fr(1, 2) * a ** 3 * (1 - a) * (1 - pp) ** 2 * sup2
            # exact sup of |phi''| over the interval is >= grid sup; test against the grid sup with the slack of one grid step
            slack = float(abs(planted - rnd) - bound)
            if worst_bound is None or slack > worst_bound: worst_bound = slack
            cnt += 1
    print('Part 1: %d (function, parameter) cases; max |planted - mixture| = %s; max of |defect| - Jensen bound (grid sup) = %.3e'
          % (cnt, worst_mix, worst_bound), flush=True)

def part2():
    grid = [Fr(i, 200) for i in range(1, 200)]
    for M in range(2, 6):
        fs = monotone_functions(M)
        lv = {}
        for f in fs: lv[levels(f, M)] = lv.get(levels(f, M), 0) + 1
        worst = (Fr(-1), None); worstR = (-1.0, None); viol = 0
        for c in lv:
            for q in grid:
                P0, P1, P2 = phi012(c, M, q)
                if P1 == 0:
                    assert P2 == 0; continue
                r = abs(P2) * q * (1 - q) / ((M - 1) * P1)
                if r > 1: viol += 1
                if r > worst[0]: worst = (r, (c, q))
                R = float(abs(P2) * q * (1 - q) / P1) / math.sqrt(M * (1 + max(0.0, math.log(1 / float(P1)))))
                if R > worstR[0]: worstR = (R, (c, float(q)))
        print('Part 2: M = %d: %d monotone functions, %d level vectors; violations of (b) with M - 1: %d; max ratio %.4f at %s q = %s; C1243\' ratio max %.4f at %s'
              % (M, len(fs), len(lv), viol, float(worst[0]), worst[1][0], worst[1][1], worstR[0], worstR[1]), flush=True)

def part3():
    def logpmf(M, k, q): return math.lgamma(M + 1) - math.lgamma(k + 1) - math.lgamma(M - k + 1) + k * math.log(q) + (M - k) * math.log1p(-q)
    def tails(M, q, lo, hi):
        top = min(M, hi + int(40 * math.sqrt(M)) + 50); acc = 0.0; out = {}
        for k in range(top, lo - 1, -1):
            acc += math.exp(logpmf(M, k, q))
            if k <= hi: out[k] = acc
        return out
    p = 0.55; Dl = 0.1
    for n in (100, 1000, 10000, 100000, 1000000):
        N = n * (n - 1) / 2; kap = math.ceil(2 * math.log(n) / math.log(1 / 0.6)) + 2; a = kap / n
        pp = (p - a * a) / (1 - a * a); M = n - 2
        r0 = pp * pp; r1 = (1 - a) * pp * pp + a * pp; r2 = (1 - a) * pp * pp + a; rr = p * p
        mean_shift = (1 - a) ** 2 * r0 + 2 * a * (1 - a) * r1 + a * a * r2 - rr
        assert abs(mean_shift - a ** 3 * (1 - pp) ** 2 * (1 - a)) < 1e-15
        sg = math.sqrt(M * rr * (1 - rr)); lo = max(0, int(M * rr - 2 * sg)); hi = min(M, int(M * rr + 9 * sg))
        T0 = tails(M, r0, lo, hi); T1 = tails(M, r1, lo, hi); T2 = tails(M, r2, lo, hi); Tr = tails(M, rr, lo, hi)
        best = (-1, None); maxD = 0
        for th in range(lo + 1, hi + 1):
            D = N * ((1 - a) ** 2 * T0[th] + 2 * a * (1 - a) * T1[th] + a * a * T2[th] - Tr[th])
            I = 2 * p * M * math.exp(logpmf(M - 1, th - 1, rr))   # d/dp Pr[Bin(M, p^2) >= th]
            maxD = max(maxD, D)
            r = D / (1 + Dl * I)
            if r > best[0]: best = (r, (th, D, 1 + Dl * I))
        th, D, al = best[1]; z = (th - M * rr) / sg
        heur = kap ** 3 * (1 - p) ** 2 * z / (4 * Dl * math.sqrt(n * (1 - rr)))
        print('Part 3: n=%d kappa=%d: worst th=%d (z=%.3f) N*defect=%.4g allowance=%.4g ratio=%.4g; max N*defect=%.4g; '
              'second-order prediction kappa^3 (1-p)^2 z/(4 Delta sqrt(n(1-p^2))) (1-1/allowance) = %.4g'
              % (n, kap, th, z, D, al, best[0], maxD, heur * (1 - 1 / al)), flush=True)

if __name__ == '__main__':
    part1(); part2(); part3()
