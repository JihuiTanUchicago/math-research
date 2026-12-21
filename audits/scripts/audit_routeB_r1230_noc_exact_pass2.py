#!/usr/bin/env python3
"""Audit run 353, row 26c-5zi pass 2. Lemma NOC (R299, Section 90) and Lemma RDOM
(R300, Section 93) of proofs/MILESTONE_B_FILTERS_CLAUDE.md, tested exactly from the statements.

Part 1 (n = 5, 6; k = 3, 4; random monotone m on the N = C(n,2) pair variables, exact enumeration):
  (a) E m(Y) - E m(X) = a (1-p) int_0^1 Gap(t) dt   (Gauss-Legendre, exact for the polynomial integrand)
  (b) Gap(0) = 0
  (c) f_K(t) = E_{mu_{K,t}} m:  E_K f_K'(0) = 0,  f_K''(0) = c^T J(0) c,  and
      (1/2) E_K c^T J c = (1/2) [A_ch S_ch + A_dj S_dj] with the EXACT weights
      A_ch = (1-p)^2 q3 - 2 (1-p) d (q2 - q3) + d^2 (1 - 2 q2 + q3),  A_dj likewise with q4.
  Control: the unmatched density (delta' replaced by 0.8 delta') must violate (b).
Part 2: exact rational weights against the asymptotic forms quoted in (c).
Part 3 (RDOM): exact check of E m(Y) - E m(X) <= delta/Delta + avg_p defect with Y_p = W + E(K),
  X'_p = W + Z (n = 4, all monotone-threshold and random monotone m), p-average by a fine midpoint rule.
Usage: python3 audit_routeB_r1230_noc_exact_pass2.py [seed]
"""
import sys, random, itertools, math
from fractions import Fraction as Fr
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rnd = random.Random(seed)

def pairs(n): return list(itertools.combinations(range(n), 2))

def rand_monotone(N, rnd):
    """truth table of a random monotone DNF, plus some thresholds"""
    r = rnd.random()
    if r < 0.2:
        th = rnd.randint(1, N)
        return [1 if bin(x).count("1") >= th else 0 for x in range(1 << N)]
    terms = []
    for _ in range(rnd.randint(1, 8)):
        t = 0
        for i in rnd.sample(range(N), rnd.randint(1, 5)): t |= 1 << i
        terms.append(t)
    return [1 if any(x & t == t for t in terms) else 0 for x in range(1 << N)]

def expect(tt, q):
    """E of truth table under product measure q (list); via iterated folding."""
    v = tt
    for qi in q:
        v = [(1 - qi) * v[2 * i] + qi * v[2 * i + 1] for i in range(len(v) // 2)]
    return v[0]

def cond(tt, N, fix):
    """restrict variables in fix (dict idx->bit); returns function on all N bits ignoring the fixed ones"""
    out = [0] * (1 << N)
    om = 0; am = (1 << N) - 1
    for i, b in fix.items():
        if b: om |= 1 << i
        else: am &= ~(1 << i)
    return [tt[(x | om) & am] for x in range(1 << N)]

GL = None
def gauss8():
    # nodes/weights on [0,1], 8 points (exact to degree 15)
    xs = [0.1834346424956498, 0.5255324099163290, 0.7966664774136267, 0.9602898564975363]
    ws = [0.3626837833783620, 0.3137066458778873, 0.2223810344533745, 0.1012285362903763]
    out = []
    for x, w in zip(xs, ws):
        out.append(((1 + x) / 2, w / 2)); out.append(((1 - x) / 2, w / 2))
    return out

def part1(n, k, p, tt, scale=1.0):
    P = pairs(n); N = len(P); a = k * (k - 1) // 2
    d = scale * a * (1 - p) / (N - a)
    Ks = list(itertools.combinations(range(n), k))
    def inK(K): return [1 if (u in K and v in K) else 0 for (u, v) in P]
    def q(K, t):
        m = inK(K)
        return [p + t * (1 - p) if m[i] else p - t * d for i in range(N)]
    def infl(qv):
        return [expect(cond(tt, N, {i: 1}), qv) - expect(cond(tt, N, {i: 0}), qv) for i in range(N)]
    EX = expect(tt, [p] * N)
    EY = sum(expect(tt, q(K, 1.0)) for K in Ks) / len(Ks)
    def gap(t):
        g = 0.0
        for K in Ks:
            m = inK(K); I = infl(q(K, t))
            g += sum(I[i] for i in range(N) if m[i]) / a - sum(I[i] for i in range(N) if not m[i]) / (N - a)
        return g / len(Ks)
    integ = sum(w * gap(x) for x, w in gauss8())
    lhs = EY - EX
    g0 = gap(0.0)
    # second order
    qv = [p] * N
    J = [[0.0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            v = (expect(cond(tt, N, {i: 1, j: 1}), qv) - expect(cond(tt, N, {i: 1, j: 0}), qv)
                 - expect(cond(tt, N, {i: 0, j: 1}), qv) + expect(cond(tt, N, {i: 0, j: 0}), qv))
            J[i][j] = J[j][i] = v
    I0 = infl(qv)
    f1 = 0.0; f2 = 0.0
    for K in Ks:
        m = inK(K); c = [(1 - p) if m[i] else -d for i in range(N)]
        f1 += sum(c[i] * I0[i] for i in range(N))
        f2 += sum(c[i] * c[j] * J[i][j] for i in range(N) for j in range(N))
    f1 /= len(Ks); f2 /= len(Ks)
    # finite-difference check of f''(0) for one K
    K = Ks[0]; h = 1e-4
    fd = (expect(tt, q(K, h)) - 2 * expect(tt, q(K, 0)) + expect(tt, q(K, -h))) / h ** 2
    m = inK(K); c = [(1 - p) if m[i] else -d for i in range(N)]
    f2K = sum(c[i] * c[j] * J[i][j] for i in range(N) for j in range(N))
    q2 = k * (k - 1) / (n * (n - 1)); q3 = q2 * (k - 2) / (n - 2); q4 = q3 * (k - 3) / (n - 3)
    Ach = (1 - p) ** 2 * q3 - 2 * (1 - p) * d * (q2 - q3) + d * d * (1 - 2 * q2 + q3)
    Adj = (1 - p) ** 2 * q4 - 2 * (1 - p) * d * (q2 - q4) + d * d * (1 - 2 * q2 + q4)
    Sch = sum(J[i][j] for i in range(N) for j in range(N) if i != j and set(P[i]) & set(P[j]))
    Sdj = sum(J[i][j] for i in range(N) for j in range(N) if i != j and not set(P[i]) & set(P[j]))
    return dict(a_err=abs(lhs - a * (1 - p) * integ if scale == 1.0 else 0.0), gap0=abs(g0), f1=abs(f1),
                fd_err=abs(fd - f2K), sym_err=abs(f2 - (Ach * Sch + Adj * Sdj)), lhs=lhs, second=f2 / 2,
                R3=lhs - f2 / 2)

print("Part 1: Lemma NOC exactly")
mx = dict(a_err=0, gap0=0, f1=0, fd_err=0, sym_err=0); ctrl = 0; cnt = 0; nontriv = 0
for (n, k, reps) in ((5, 3, 14), (5, 4, 6), (6, 3, 3), (6, 4, 2)):
    N = n * (n - 1) // 2
    for _ in range(reps):
        tt = rand_monotone(N, rnd); p = rnd.choice([0.3, 0.5, 0.55, 0.7])
        r = part1(n, k, p, tt); cnt += 1
        for key in mx: mx[key] = max(mx[key], r[key])
        if abs(r['lhs']) > 1e-6: nontriv += 1
        if n == 5:
            rc = part1(n, k, p, tt, scale=0.8)
            if rc['gap0'] > 1e-9 or rc['f1'] > 1e-9: ctrl += 1
print("  instances:", cnt, " with |E m(Y) - E m(X)| > 1e-6:", nontriv)
print("  max |(a) lhs - rhs| = %.2e, max |Gap(0)| = %.2e, max |E_K f'(0)| = %.2e" % (mx['a_err'], mx['gap0'], mx['f1']))
print("  max |finite-difference f''(0) - c^T J c| = %.2e (h = 1e-4)" % mx['fd_err'])
print("  max |E_K c^T J c - (A_ch S_ch + A_dj S_dj)| = %.2e" % mx['sym_err'])
print("  control (0.8 delta'): E_K f'(0) nonzero in %d of 20 instances with n = 5" % ctrl)

print("Part 2: exact weights against the quoted asymptotics, p = 11/20")
p = Fr(11, 20)
for n, k in ((10**3, 20), (10**4, 27), (10**6, 40), (10**6, 400), (10**8, 53)):
    N = Fr(n * (n - 1), 2); a = Fr(k * (k - 1), 2); d = a * (1 - p) / (N - a)
    q2 = Fr(k * (k - 1), n * (n - 1)); q3 = q2 * Fr(k - 2, n - 2); q4 = q3 * Fr(k - 3, n - 3)
    Ach = (1 - p) ** 2 * q3 - 2 * (1 - p) * d * (q2 - q3) + d * d * (1 - 2 * q2 + q3)
    Adj = (1 - p) ** 2 * q4 - 2 * (1 - p) * d * (q2 - q4) + d * d * (1 - 2 * q2 + q4)
    r1 = Ach / ((1 - p) ** 2 * q3); r2 = Adj / (-(Fr(4, k)) * (1 - p) ** 2 * q2 ** 2)
    print("  n = %d, k = %d: A_ch / ((1-p)^2 q3) = %.6f (k^2/n = %.2e);  A_dj / (-(4/k)(1-p)^2 q2^2) = %.6f (1/k = %.4f, k/n = %.1e)"
          % (n, k, float(r1), k * k / n, float(r2), 1 / k, k / n))

print("Part 3: Lemma RDOM exactly, n = 4 (N = 6), k = 3")
n, k = 4, 3; P = pairs(n); N = 6; a = 3
Ks = list(itertools.combinations(range(n), k))
EK = []
for K in Ks:
    mk = 0
    for i, (u, v) in enumerate(P):
        if u in K and v in K: mk |= 1 << i
    EK.append(mk)
def wt(x, q): 
    c = bin(x).count("1"); return q ** c * (1 - q) ** (N - c)
worst = -1e9; tests = 0; pos = 0
p0, Dl = 0.5, 0.1; grid = 40
for trial in range(60):
    tt = rand_monotone(N, rnd)
    for delta in (0.0, 0.01, 0.05, 0.15):
        lhs = 0.0; dfc = 0.0
        for g in range(grid):
            p = p0 + Dl * (g + .5) / grid
            pp = (N * p - a) / (N - a); r = (p + delta - pp) / (1 - pp)
            EX = sum(wt(x, p) * tt[x] for x in range(64))
            EY = 0.0; D = 0.0
            for w in range(64):
                ww = wt(w, pp)
                for mk in EK:
                    y = tt[w | mk]
                    EY += ww * y / len(EK)
                    if y:
                        # Pr over Z independent: m(W + Z) = 0
                        D += ww / len(EK) * sum(wt(z, r) for z in range(64) if not tt[w | z])
            lhs += (EY - EX) / grid; dfc += D / grid
        tests += 1
        slack = delta / Dl + dfc - lhs
        if lhs > 1e-9: pos += 1
        worst = max(worst, -slack)
print("  tests: %d (with positive advantage: %d); max of lhs - (delta/Delta + defect) = %.3e (must be <= 0 up to the p-grid error)" % (tests, pos, worst))
