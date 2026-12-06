#!/usr/bin/env python3
# Audit run 78 (second AI audit): proofs/MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md (ChatGPT round 24).
# Standard library only. usage: python3 audit_multiprobe_sprinkling.py
# (a) certificate saturation (Section 2b) as a deterministic statement, random instances on r = 14 bits;
# (b) density integration (Section 2c): 4 * int_{1/4}^{1/2} (F(p + (1 - p) q) - F(p)) dp <= 4 q for exact F of random monotone g;
# (c) Section 1: marginal of u at most twice uniform, e uniform on O_u given u, mask bits independent on independent columns;
# (d) Section 2b Chernoff step: smallest K with Pr[Bin(m, q) <= w] <= 1/(2C) whenever m q >= K (w + ln(C + 1)) on a grid;
# (e) Section 4: product formula and the union bound, r = 2^8 ... 2^40;
# (f) Section 3: collision bound and the 9/16 bookkeeping.
import random, math, itertools
rnd = random.Random(2478)

def test_a(trials=4000):
    r = 14; crit = 0; sat = 0
    for _ in range(trials):
        J = rnd.randint(1, 6); probes = []
        for _j in range(J):
            B = set(rnd.sample(range(r), rnd.randint(5, 10)))
            a = rnd.randint(0, len(B)); b = rnd.randint(a, min(len(B), a + 2))
            wts = [rnd.random() for _i in range(r)]; thr = rnd.random() * sum(wts)   # arbitrary monotone behaviour inside the strip
            probes.append((B, a, b, wts, thr))
        w = max(b - a + 1 for (_B, a, b, _w, _t) in probes)
        def gj(x, pr):
            B, a, b, wts, thr = pr; c = len(x & B)
            return 1 if c > b or (c >= a and sum(wts[i] for i in x) >= thr) else 0
        terms = [set(rnd.sample(range(J), rnd.randint(1, J))) for _t in range(rnd.randint(1, 3))]   # G = monotone DNF
        def G(v): return 1 if any(all(v[j] for j in t) for t in terms) else 0
        def g(x): return G([gj(x, pr) for pr in probes])
        for _s in range(20):
            X = set(i for i in range(r) if rnd.random() < 0.35)
            rest = [i for i in range(r) if i not in X]
            if not rest: continue
            e = rnd.choice(rest); Y = X | {e}
            if g(X) == 0 and g(Y) == 1:
                crit += 1
                vY = [gj(Y, pr) for pr in probes]
                I = min((t for t in terms if all(vY[j] for j in t)), key=len)   # a positive certificate at g(Y)
                A = [i for i in rest if i != e]
                T = set(i for i in A if rnd.random() < 0.6); Z = X | T          # Z does NOT contain e
                if all(len(T & probes[j][0]) >= w + 1 for j in I):
                    sat += 1
                    assert g(Z) == 1, 'saturation fails'
    print('(a) critical pairs %d, saturated %d, g(Z) = 1 in all saturated cases' % (crit, sat))

def test_b():
    n = 10; worst = -1.0
    for _ in range(40):
        gens = [sum(1 << i for i in rnd.sample(range(n), rnd.randint(1, 6))) for _g in range(rnd.randint(1, 8))]
        cnt = [0] * (n + 1)
        for x in range(1 << n):
            if any(x & gg == gg for gg in gens): cnt[bin(x).count('1')] += 1
        F = lambda v: sum(cnt[k] * v ** k * (1 - v) ** (n - k) for k in range(n + 1))
        for q in (0.01, 0.05, 0.2, 0.6):
            K = 400; h = 0.25 / K
            f = lambda p: F(p + (1 - p) * q) - F(p)
            integ = (f(0.25) + f(0.5) + sum((4 if j % 2 else 2) * f(0.25 + j * h) for j in range(1, K))) * h / 3
            worst = max(worst, 4 * integ / (4 * q))
    print('(b) max of [4 int (F(p\') - F(p)) dp] / (4 q) over 160 cases: %.4f (must be <= 1)' % worst)

def test_c():
    k, r = 5, 12
    while True:
        M = [rnd.randrange(1, 1 << k) for _ in range(r)]          # nonzero columns as k-bit masks
        if len(set(M)) == r: break
    par = lambda x: bin(x).count('1') & 1
    marg = {}; cond = {}
    for e in range(r):
        us = [u for u in range(1 << k) if par(u & M[e])]
        for u in us:
            marg[u] = marg.get(u, 0) + 1 / (r * len(us)); cond.setdefault(u, []).append(e)
    mx = max(marg.values()) * (1 << k)
    okc = all(set(cond[u]) == set(i for i in range(r) if par(u & M[i])) and len(cond[u]) == len(set(cond[u])) for u in cond)
    # independence of mask bits on a linearly independent set of columns
    S = []
    def indep(cols):
        basis = []
        for c in cols:
            for b in basis: c = min(c, c ^ b)
            if c == 0: return False
            basis.append(c)
        return True
    for i in range(r):
        if indep([M[j] for j in S] + [M[i]]): S.append(i)
    pat = {}
    for u in range(1 << k):
        key = tuple(par(u & M[i]) for i in S); pat[key] = pat.get(key, 0) + 1
    print('(c) max density of u relative to uniform: %.4f (<= 2); e | u uniform on O_u with equal weights: %s; mask bits on %d independent columns: %d patterns, all counts equal: %s'
          % (mx, okc, len(S), len(pat), len(set(pat.values())) == 1 and len(pat) == 1 << len(S)))

def test_d():
    def cdf(m, q, w):
        return sum(math.comb(m, i) * q ** i * (1 - q) ** (m - i) for i in range(w + 1))
    for K in (2, 3, 4, 5, 6, 8):
        bad = 0; tot = 0
        for w in (1, 2, 3, 5, 10):
            for C in (1, 2, 5, 20, 100, 10 ** 4):
                for m in (50, 200, 1000):
                    q = K * (w + math.log(C + 1)) / m
                    if q >= 1: continue
                    tot += 1
                    if cdf(m, q, w) > 1 / (2 * C): bad += 1
        print('(d) K = %d: %d violations of Pr[Bin(m, q) <= w] <= 1/(2C) in %d grid cases' % (K, bad, tot))

def test_e():
    for lg in (8, 12, 16, 20, 30, 40):
        r = 2 ** lg; d0 = lg // 2; h = r // 2
        logmiss = sum(math.log((r - h - i) / (r - i)) for i in range(d0))
        ok = logmiss >= -d0 * math.log(3)
        # log of union bound: d0 ln r - r^2 * miss
        lub = d0 * math.log(r) - r * r * math.exp(logmiss)
        print('(e) r = 2^%d, d0 = %d: Pr[miss] = %.3e >= 3^-d0 = %.3e: %s; ln(union bound) <= %.3e' % (lg, d0, math.exp(logmiss), 3.0 ** -d0, ok, lub))

def test_f():
    # with-replacement success >= 7/8, collision <= 1/32 => uniform L-subset success >= 27/32 >= 3/4; times Pr[card >= L] >= 3/4
    print('(f) 7/8 - 1/32 = %.5f >= 3/4; (3/4)^2 = %.4f = 9/16 > 1/2; collision bound L(L-1)/(2|A|) <= (alpha r/16)/(2 alpha r) = 1/32' % (7 / 8 - 1 / 32, 0.75 ** 2))
    for K2 in (2, 3, 4, 6):
        worst = 1.0
        for L in (1, 2, 5, 20, 100):
            for m in (L * 10, L * 100):
                q = K2 * L / m
                if q >= 1: continue
                worst = min(worst, 1 - sum(math.comb(m, i) * q ** i * (1 - q) ** (m - i) for i in range(L)))
        print('    K\' = %d: min Pr[Bin(m, K\' L / m) >= L] on the grid = %.4f (needs >= 3/4)' % (K2, worst))

test_a(); test_b(); test_c(); test_d(); test_e(); test_f()
