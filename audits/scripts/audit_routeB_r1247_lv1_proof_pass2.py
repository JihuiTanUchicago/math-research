#!/usr/bin/env python3
"""Audit run 354, pass 2 of rounds 1245 to 1254 (row 26c-5zk). Standard library only.
Auditor Lemma LV1* (proved in the 'Auditor revision (run 354)' of proofs/MILESTONE_B_FILTERS_CLAUDE.md):
    for every h: {0,1}^m -> {0,1} with mean mu in (0,1) under mu_q,  W_1(h) = sum_j hhat(j)^2 <= mu^2 log(1/mu) / (2 q (1-q)).
Consequence (Theorem PL1 with an explicit constant, no hypothesis):
    |phi''(q)| q (1-q) <= sqrt(M/2) phi'(q) sqrt(log(e M / phi'(q)))  for every monotone g on M bits.
Part 1: LV1* on ALL Boolean functions on m <= 4 bits (65534 non-constant for m = 4), 19 densities.
Part 2: LV1* on structured families with closed forms (thresholds, slices, subcubes AND of j bits and their
        complements) for m up to 3000; the two steps of the proof (Gibbs variational inequality, Hoeffding) on random data.
Part 3: PL1 with the constant 1/sqrt(2) on all monotone functions with M <= 5, and on thresholds / AND up to M = 10^5;
        the per-pivot step (iii) on all monotone functions with M <= 4.
Usage: python3 audit_routeB_r1247_lv1_proof_pass2.py
"""
import math, random

def part1():
    for m in (2, 3, 4):
        worst = (-1, None); cnt = 0
        for qi in range(1, 20):
            q = qi / 20.0; s2 = q * (1 - q)
            w = [q ** bin(x).count('1') * (1 - q) ** (m - bin(x).count('1')) for x in range(1 << m)]
            size = 1 << (1 << m)
            mu = [0.0] * size; ex = [[0.0] * size for _ in range(m)]
            for h in range(1, size):
                low = h & -h; x = low.bit_length() - 1; r = h ^ low
                mu[h] = mu[r] + w[x]
                for j in range(m):
                    ex[j][h] = ex[j][r] + (w[x] if x >> j & 1 else 0.0)
            for h in range(1, size - 1):
                u = mu[h]
                W = sum((ex[j][h] - q * u) ** 2 for j in range(m)) / s2
                bound = u * u * math.log(1 / u) / (2 * s2)
                r = W / bound; cnt += 1
                if r > worst[0]: worst = (r, (h, q))
        print('Part 1: m = %d: %d (function, density) cases; max W_1 / (mu^2 log(1/mu) / (2 q (1-q))) = %.6f at truth table %s, q = %.2f'
              % (m, cnt, worst[0], bin(worst[1][0]), worst[1][1]), flush=True)
        assert worst[0] <= 1 + 1e-12

def logpmf(M, k, q): return math.lgamma(M + 1) - math.lgamma(k + 1) - math.lgamma(M - k + 1) + k * math.log(q) + (M - k) * math.log1p(-q)

def part2():
    worst = {'threshold': (-1, None), 'slice': (-1, None), 'subcube': (-1, None), 'co-subcube': (-1, None)}
    for m in (5, 20, 100, 500, 3000):
        for q in (0.02, 0.1, 0.3, 0.5, 0.7, 0.9, 0.98):
            s2 = q * (1 - q)
            pm = [math.exp(logpmf(m, k, q)) for k in range(m + 1)]
            tail = [0.0] * (m + 2)
            for k in range(m, -1, -1): tail[k] = tail[k + 1] + pm[k]
            for th in range(1, m + 1):
                # threshold [sum >= th]: hhat(j) = sigma Pr[Bin(m-1,q) = th-1]
                mu = tail[th]
                if 1e-140 < mu < 1 - 1e-12:
                    b = math.exp(logpmf(m - 1, th - 1, q)); W = m * s2 * b * b
                    r = W / (mu * mu * math.log(1 / mu) / (2 * s2))
                    if r > worst['threshold'][0]: worst['threshold'] = (r, (m, q, th))
            for k in range(0, m + 1):
                # slice [sum = k]: E[h x_j] = Pr[sum = k] k/m, hhat(j) = (mu k/m - q mu)/sigma
                mu = pm[k]
                if 1e-140 < mu < 1 - 1e-12:
                    W = m * (mu * (k / m - q)) ** 2 / s2
                    r = W / (mu * mu * math.log(1 / mu) / (2 * s2))
                    if r > worst['slice'][0]: worst['slice'] = (r, (m, q, k))
            for j in range(1, m + 1):
                mu = q ** j
                if mu > 1e-140:
                    W = j * (mu * (1 - q)) ** 2 / s2          # E[h x_i] = mu for i <= j: hhat = mu (1-q)/sigma
                    r = W / (mu * mu * math.log(1 / mu) / (2 * s2))
                    if r > worst['subcube'][0]: worst['subcube'] = (r, (m, q, j))
                    mu2 = 1 - mu                              # complement: same W_1
                    if 1e-12 < mu2 < 1 - 1e-12:
                        r = W / (mu2 * mu2 * math.log(1 / mu2) / (2 * s2))
                        if r > worst['co-subcube'][0]: worst['co-subcube'] = (r, (m, q, j))
    for k, v in worst.items():
        print('Part 2: %-10s max ratio %.6f at (m, q, parameter) = %s' % (k, v[0], v[1]), flush=True)
        assert v[0] <= 1 + 1e-9
    # steps of the proof on random data: E_nu[Y] <= log E e^Y + log(1/mu) (nu = uniform conditional law on {h = 1}),
    # and log E e^(s chi) <= s^2 / (8 q (1-q))
    rnd = random.Random(354); wg = 0; wh = -1e9
    for _ in range(4000):
        m = rnd.randint(1, 6); q = rnd.uniform(0.02, 0.98)
        w = [q ** bin(x).count('1') * (1 - q) ** (m - bin(x).count('1')) for x in range(1 << m)]
        Y = [rnd.gauss(0, 2) for _ in range(1 << m)]
        h = [rnd.random() < rnd.choice((0.1, 0.5, 0.9)) for _ in range(1 << m)]
        mu = sum(wx for wx, hx in zip(w, h) if hx)
        if 0 < mu < 1:
            lhs = sum(wx * yx for wx, yx, hx in zip(w, Y, h) if hx) / mu
            rhs = math.log(sum(wx * math.exp(yx) for wx, yx in zip(w, Y))) + math.log(1 / mu)
            wg = max(wg, lhs - rhs)
        s = rnd.uniform(-30, 30); sg = math.sqrt(q * (1 - q))
        lm = math.log(q * math.exp(s * (1 - q) / sg) + (1 - q) * math.exp(-s * q / sg))
        wh = max(wh, lm - s * s / (8 * q * (1 - q)))
    print('Part 2: Gibbs step: max of lhs - rhs = %.3e (<= 0); Hoeffding step: max of log mgf - s^2/(8 q (1-q)) = %.3e (<= 0)' % (wg, wh), flush=True)

def monotone_functions(M):
    fs = [0, 1]
    for m in range(1, M + 1):
        half = 1 << (m - 1)
        fs = [f0 | (f1 << half) for f0 in fs for f1 in fs if f0 & ~f1 == 0]
    return fs

def part3():
    c0 = 1 / math.sqrt(2)
    for M in (2, 3, 4, 5):
        fs = monotone_functions(M); worst = (-1, None); worst3 = -1
        seen = set()
        for f in fs:
            c = [0] * (M + 1)
            for x in range(1 << M):
                if f >> x & 1: c[bin(x).count('1')] += 1
            c = tuple(c)
            for qi in range(1, 100):
                q = qi / 100.0
                if (c, qi) not in seen:
                    seen.add((c, qi))
                    P1 = P2 = 0.0
                    for k, ck in enumerate(c):
                        if not ck: continue
                        a, b = k, M - k
                        P1 += ck * ((a * q ** (a - 1) * (1 - q) ** b if a else 0) - (b * q ** a * (1 - q) ** (b - 1) if b else 0))
                        P2 += ck * ((a * (a - 1) * q ** (a - 2) * (1 - q) ** b if a > 1 else 0) - (2 * a * b * q ** (a - 1) * (1 - q) ** (b - 1) if a and b else 0)
                                    + (b * (b - 1) * q ** a * (1 - q) ** (b - 2) if b > 1 else 0))
                    if P1 > 1e-9:   # constants have phi' = 0 up to rounding
                        r = abs(P2) * q * (1 - q) / (math.sqrt(M) * P1 * math.sqrt(math.log(math.e * M / P1)))
                        if r > worst[0]: worst = (r, (c, q))
                # step (iii) per pivot, M <= 4 and a coarse grid only: |sum_{j != i} hhat_i(j)| <= sqrt((M-1)/(2 q(1-q))) Inf_i sqrt(log(1/Inf_i))
                if M <= 4 and qi % 10 == 0:
                    sg = math.sqrt(q * (1 - q))
                    w = [q ** bin(x).count('1') * (1 - q) ** (M - bin(x).count('1')) for x in range(1 << M)]
                    for i in range(M):
                        inf = 0.0; ex = [0.0] * M
                        for x in range(1 << M):
                            if not x >> i & 1 and (f >> (x | 1 << i) & 1) and not (f >> x & 1):
                                wx = w[x] / (1 - q)      # weight of x on the other M - 1 coordinates
                                inf += wx
                                for j in range(M):
                                    if j != i and x >> j & 1: ex[j] += wx
                        if 1e-12 < inf < 1 - 1e-12:
                            S = sum((ex[j] - q * inf) / sg for j in range(M) if j != i)
                            b = math.sqrt((M - 1) / (2 * q * (1 - q))) * inf * math.sqrt(math.log(1 / inf))
                            worst3 = max(worst3, abs(S) / b)
        print('Part 3: M = %d: %d monotone functions: max |phi\'\'| q(1-q) / (sqrt(M) phi\' sqrt(log(eM/phi\'))) = %.4f (bound %.4f) at %s; step (iii) max ratio %s'
              % (M, len(fs), worst[0], c0, worst[1], ('%.4f' % worst3) if worst3 >= 0 else 'not run'), flush=True)
        assert worst[0] <= c0 and worst3 <= 1 + 1e-9
    wt = (-1, None); wa = (-1, None)
    for M in (10, 100, 1000, 10000, 100000):
        for qi in range(1, 50):
            q = qi / 50.0
            lo = max(1, int(M * q - 12 * math.sqrt(M))); hi = min(M, int(M * q + 12 * math.sqrt(M)) + 1)
            for th in range(lo, hi + 1, max(1, (hi - lo) // 400)):
                lp1 = math.log(M) + logpmf(M - 1, th - 1, q)          # log phi'
                rat = abs((th - 1) / q - (M - th) / (1 - q))          # |phi''| / phi'
                r = rat * q * (1 - q) / (math.sqrt(M) * math.sqrt(1 + math.log(M) - lp1))
                if r > wt[0]: wt = (r, (M, q, th))
            lp1 = math.log(M) + (M - 1) * math.log(q)                 # AND of M bits
            r = (M - 1) * (1 - q) / (math.sqrt(M) * math.sqrt(1 + math.log(M) - lp1))
            if r > wa[0]: wa = (r, (M, q))
    print('Part 3: thresholds up to M = 10^5: max ratio %.4f at %s; AND of M bits: max ratio %.4f at %s (bound %.4f)' % (wt[0], wt[1], wa[0], wa[1], c0), flush=True)
    assert max(wt[0], wa[0]) <= c0

if __name__ == '__main__':
    part1(); part2(); part3()
