#!/usr/bin/env python3
"""Audit run 79: MILESTONE_B_FILTERS_CLAUDE.md Sections 103 to 107 (C1243, C1243', C1243'', FD2, PL1).
Standard library only.  Modes: exact, exh, lv1, thr, tal, slice.
  exact: Lemma FD2 and the pivot formula of Theorem PL1 step (ii) in exact rational arithmetic.
  exh:   all monotone functions on M <= 5 bits: maxima of the C1243', C1243'' and PL1 ratios (grid of r1244).
  lv1:   all Boolean h on m <= 4 bits: sup of min(q,1-q) W1(h) / (mu^2 log(e/mu))  (hypothesis LV1).
  thr:   thresholds: the numbers of Section 105 from closed forms (no cancellation).
  tal:   thresholds: the Talagrand route of F177 with the true level-1 weight (sum of squares)."""
import sys, math, random, itertools
from fractions import Fraction as Fr

def monotone(M):
    fs = [0, 1]                       # truth tables as bitmasks over 2^m points, m = 0
    for m in range(1, M + 1):
        half = 1 << (m - 1)
        fs = [f0 | (f1 << half) for f0 in fs for f1 in fs if f0 & ~f1 == 0]
    return fs

def polys(tt, M):
    """phi, phi', phi'' as functions of q from level counts."""
    c = [0] * (M + 1)
    for x in range(1 << M):
        if tt >> x & 1: c[bin(x).count('1')] += 1
    return c

def derivs(c, M, q):
    # phi = sum c_k q^k (1-q)^(M-k); exact derivative formulas (works for Fraction and float)
    p = 1 - q; f = f1 = f2 = 0
    for k, ck in enumerate(c):
        if not ck: continue
        a, b = k, M - k
        def t(i, j):                  # q^i p^j with 0 for negative exponents' coefficients
            return q ** i * p ** j
        f += ck * t(a, b)
        f1 += ck * ((a * t(a - 1, b) if a else 0) - (b * t(a, b - 1) if b else 0))
        f2 += ck * ((a * (a - 1) * t(a - 2, b) if a > 1 else 0) - (2 * a * b * t(a - 1, b - 1) if a and b else 0)
                    + (b * (b - 1) * t(a, b - 2) if b > 1 else 0))
    return f, f1, f2

def mode_exact():
    random.seed(1); M = 5; fs = monotone(M); worst = 0
    for tt in random.sample(fs, 300) + [fs[1], fs[-2]]:
        for q in (Fr(1, 7), Fr(1, 2), Fr(5, 6)):
            s2 = q * (1 - q)
            w = [1] * (1 << M)
            for x in range(1 << M):
                for i in range(M): w[x] *= q if x >> i & 1 else 1 - q
            g = [tt >> x & 1 for x in range(1 << M)]
            c = polys(tt, M); f, f1, f2 = derivs(c, M, q)
            assert f == sum(w[x] * g[x] for x in range(1 << M))
            lev1 = sum(w[x] * g[x] * ((x >> i & 1) - q) for x in range(1 << M) for i in range(M))
            lev2 = sum(w[x] * g[x] * ((x >> i & 1) - q) * ((x >> j & 1) - q)
                       for x in range(1 << M) for i in range(M) for j in range(i))
            assert f1 == lev1 / s2, "FD2 first derivative"         # phi' = (1/sigma) sum ghat(i)
            assert f2 * s2 == 2 * lev2 / s2, "FD2 second derivative"  # phi'' q(1-q) = 2 sum ghat(S)
            # pivot formula: phi' = sum_i mu(h_i); phi'' = (1/sigma^2) sum_i sum_{j != i} E[h_i (x_j - q)]
            inf = 0; piv = 0
            for i in range(M):
                for x in range(1 << M):
                    if x >> i & 1: continue
                    h = g[x | 1 << i] - g[x]; assert h in (0, 1)
                    wx = w[x] / (1 - q)                              # weight of x_{-i}
                    inf += wx * h
                    piv += wx * h * sum(((x >> j & 1) - q) for j in range(M) if j != i)
            assert inf == f1 and piv / s2 == f2, "pivot formula"
            # t-expansion: mu_{q+t}(g) = sum_S ghat(S) (t/sigma)^|S| at t = 1/20 (all levels)
            t = Fr(1, 20); tot = 0
            for S in range(1 << M):
                co = sum(w[x] * g[x] * math.prod(((x >> i & 1) - q) for i in range(M) if S >> i & 1) for x in range(1 << M))
                tot += co * (t / s2) ** bin(S).count('1')
            assert tot == derivs(c, M, q + t)[0], "FD2 expansion"
            worst += 1
    print("exact: FD2 (expansion, phi', phi'') and the pivot formula hold exactly in", worst, "cases (M = 5)")

def L1(x): return 1 + max(0.0, math.log(1 / x))
def mode_exh():
    qs = [0.01 + 0.98 * i / 196 for i in range(197)]
    for M in range(2, 6):
        vecs = {tuple(polys(tt, M)) for tt in monotone(M)}
        best = {'p': (0,), 'pp': (0,), 'pl1': (0,)}
        for c in vecs:
            if sum(c) in (0, 1 << M): continue
            for q in qs:
                f, f1, f2 = derivs(c, M, q)
                if f1 <= 1e-300: continue
                a = abs(f2) * q * (1 - q) / f1
                for key, den in (('p', math.sqrt(M * L1(f1))), ('pp', math.sqrt(M * (1 + max(0.0, math.log(M / f1 ** 2))))),
                                 ('pl1', math.sqrt(M * math.log(math.e * M / f1)))):
                    if a / den > best[key][0]: best[key] = (a / den, q, c)
        print("exh M=%d: %d level vectors; C1243' %.4f at q=%.3f %s; C1243'' %.4f at q=%.3f %s; PL1 ratio %.4f at q=%.3f %s"
              % ((M, len(vecs)) + best['p'] + best['pp'] + best['pl1']))

def mode_lv1():
    for m in (1, 2, 3, 4):
        P = 1 << m; best = (0,)
        for q in [0.01, 0.02, 0.05] + [i / 20 for i in range(2, 19)] + [0.95, 0.98, 0.99]:
            sg = math.sqrt(q * (1 - q)); w = [1.0] * P
            for x in range(P):
                for i in range(m): w[x] *= q if x >> i & 1 else 1 - q
            mu = [0.0] * (1 << P); hh = [[0.0] * (1 << P) for _ in range(m)]
            for h in range(1, 1 << P):
                lo = h & -h; x = lo.bit_length() - 1; r = h ^ lo
                mu[h] = mu[r] + w[x]
                for j in range(m): hh[j][h] = hh[j][r] + w[x] * ((x >> j & 1) - q) / sg
            for h in range(1, (1 << P) - 1):
                W = sum(hh[j][h] ** 2 for j in range(m))
                v = min(q, 1 - q) * W / (mu[h] ** 2 * math.log(math.e / mu[h]))
                if v > best[0]: best = (v, q, h, mu[h])
        print("lv1 m=%d: sup over all Boolean h and the q grid of min(q,1-q) K = %.4f at q=%.2f, h=%s, mu=%.4f (2e = %.3f)"
              % (m, best[0], best[1], bin(best[2]), best[3], 2 * math.e))

def thr(M, th, q):
    """log phi', and phi''/phi' for [Bin(M,q) >= th]: phi' = M C(M-1,th-1) q^(th-1) (1-q)^(M-th)."""
    lp = (math.log(M) + math.lgamma(M) - math.lgamma(th) - math.lgamma(M - th + 1)
          + (th - 1) * math.log(q) + (M - th) * math.log(1 - q))
    return lp, (th - 1) / q - (M - th) / (1 - q)
def ratios(M, th, q):
    lp, r = thr(M, th, q); a = abs(r) * q * (1 - q)
    Lp = 1 + max(0.0, -lp); Lpp = 1 + max(0.0, math.log(M) - 2 * lp)
    return a / math.sqrt(M * Lp), a / math.sqrt(M * Lpp), a / math.sqrt(M * (1 + math.log(M) - lp)), lp
def mode_thr():
    # sanity: closed form against the level-count derivative at M = 12
    c = [math.comb(12, k) if k >= 5 else 0 for k in range(13)]; f, f1, f2 = derivs(c, 12, 0.3)
    lp, r = thr(12, 5, 0.3); assert abs(math.exp(lp) - f1) < 1e-12 and abs(r * f1 - f2) < 1e-10
    print("thr: C1243' ratio at M=400 th=200 q=0.44: %.4f (file: 1.1698)" % ratios(400, 200, 0.44)[0])
    qs = [i / 1000 for i in range(1, 1000)]
    for M, th in ((100, 50), (400, 200), (400, 300), (400, 100), (1600, 800), (6400, 3200), (25600, 12800)):
        b1 = max((ratios(M, th, q)[0], q) for q in qs); b2 = max((ratios(M, th, q)[1], q) for q in qs)
        b3 = max((ratios(M, th, q)[2], q) for q in qs)
        print("thr M=%d th=%d: max C1243' %.4f (q=%.3f); max C1243'' %.4f (q=%.3f); max PL1 ratio %.4f (q=%.3f)"
              % (M, th, b1[0], b1[1], b2[0], b2[1], b3[0], b3[1]))
    # Gaussian range: M / phi'^2 against 2 pi sigma^2 e^(z^2) and against sigma^2 e^(z^2) / (2 pi)
    M, th, q = 6400, 3200, 0.48; lp, _ = thr(M, th, q); s2 = q * (1 - q); z = (th - M * q) / math.sqrt(M * s2)
    print("thr Gaussian range M=6400 th=3200 q=0.48: z=%.3f, M/phi'^2=%.4f, 2 pi s^2 e^(z^2)=%.4f, s^2 e^(z^2)/(2 pi)=%.4f"
          % (z, M * math.exp(-2 * lp), 2 * math.pi * s2 * math.exp(z * z), s2 * math.exp(z * z) / (2 * math.pi)))

def mode_tal():
    # threshold: ghat(i) = sigma phi'/M for all i, ghat({i,j}) = phi'' sigma^2 / (M (M-1)) for all pairs
    print("tal: T = |sum_2| / (M sqrt(W^1 log(e/W^1))), W^1 = sum_i ghat(i)^2 = sigma^2 phi'^2 / M;"
          "  U = |sum_2| / (M W_1 sqrt(log(e/W_1^2))), W_1 = sum_i ghat(i) (the F177 chain; only where W_1 <= 1)")
    for M in (100, 400, 1600, 6400, 25600, 102400):
        bestT = (0,); bestU = (0,); worstCS = 0
        for th in sorted({max(2, int(M * x)) for x in (0.1, 0.25, 0.5, 0.75, 0.9)}):
            for q in [i / 200 for i in range(1, 200)]:
                lp, r = thr(M, th, q)
                if lp < -300: continue
                f1 = math.exp(lp); s2 = q * (1 - q); sum2 = abs(r) * f1 * s2 / 2
                W1sq = s2 * f1 * f1 / M; Wl = math.sqrt(s2) * f1
                T = sum2 / (M * math.sqrt(W1sq * math.log(math.e / W1sq)))
                if T > bestT[0]: bestT = (T, th, q)
                if Wl <= 1:
                    U = sum2 / (M * Wl * math.sqrt(math.log(math.e / Wl ** 2)))
                    if U > bestU[0]: bestU = (U, th, q)
        print("tal M=%d: max T = %.4f (th=%d, q=%.3f); max U = %.5f (th=%d, q=%.3f); max U * sqrt(M) = %.4f"
              % ((M,) + bestT + bestU + (bestU[0] * math.sqrt(M),)))

def mode_slice():
    # LV1 lower bounds for C_0: slices h = [Bin(m,q) = k] (the pivot indicators of thresholds) and AND of m bits
    for m in (100, 10**4, 10**6, 10**8):
        best = (0,)
        for q in (0.3, 0.5, 0.7):
            s2 = q * (1 - q)
            for dz in (2, 4, 8, 16, 32, 64):
                k = int(m * q + dz * math.sqrt(m * s2))
                if not 0 < k < m: continue
                lmu = (math.lgamma(m + 1) - math.lgamma(k + 1) - math.lgamma(m - k + 1) + k * math.log(q) + (m - k) * math.log(1 - q))
                v = min(q, 1 - q) * m * (k / m - q) ** 2 / (s2 * (1 - lmu))
                if v > best[0]: best = (v, q, k)
        print("slice m=%d: min(q,1-q) W1 / (mu^2 log(e/mu)) = %.4f at q=%.1f, k=%d" % ((m,) + best))
    for m in (4, 12, 100, 10**4):
        print("AND of m=%d bits at q=1/2: %.4f (limit 1/(2 ln 2) = %.4f)" % (m, 0.5 * m / (1 + m * math.log(2)), 1 / (2 * math.log(2))))

if __name__ == "__main__":
    {'exact': mode_exact, 'exh': mode_exh, 'lv1': mode_lv1, 'thr': mode_thr, 'tal': mode_tal, 'slice': mode_slice}[sys.argv[1]]()
