#!/usr/bin/env python3
"""Audit run 135: independent exact checks for MILESTONE_B_FILTERS Sections 512, 513
(R688 LINEAR-MOD, R689 integer quadratics mod 4).  Standard library only, about 20 s.
python3 audits/scripts/audit_r688_r689_nonclassical.py"""
import random, itertools, math, cmath
random.seed(1350)
fails = 0
def check(name, ok, n):
    global fails
    print("%-66s cases %6d  failures %d" % (name, n, n - ok)); fails += n - ok

# L1: single factor |1 - p + p w^s| <= 1 - 4p/M^2  (c = 4), p <= 1/2, s != 0 mod M
ok = n = 0
for j in range(1, 8):
    M = 1 << j
    for s in range(1, M):
        for p in [i / 40 for i in range(1, 21)]:
            n += 1; ok += abs(1 - p + p * cmath.exp(2j * math.pi * s / M)) <= 1 - 4 * p / M ** 2 + 1e-15
check("L1 |1-p+p w^s| <= 1 - 4p/M^2", ok, n)

# L2: exact laws on the edges of K_5, K_6: characters, TV, bound with c = 4, and the factor for g in [-1,1]
ok = n = ok2 = n2 = ok3 = n3 = 0; worst = 0
for nv, k, M in [(5, 2, 4), (5, 2, 8), (5, 3, 8), (6, 2, 8), (6, 3, 4), (6, 3, 16)] * 3:
    E = list(itertools.combinations(range(nv), 2)); N = len(E)
    c = [random.choice([0, 0, 1, 2, 4, random.randrange(M)]) for _ in E]
    p = random.choice([.2, .35, .5])
    w = cmath.exp(2j * math.pi / M)
    def law(ones):
        d = [0.0] * M; d[sum(c[e] for e in ones) % M] = 1.0
        for e in range(N):
            if e in ones: continue
            nd = [0.0] * M
            for v in range(M):
                nd[v] += (1 - p) * d[v]; nd[(v + c[e]) % M] += p * d[v]
            d = nd
        return d
    Ks = list(itertools.combinations(range(nv), k))
    EK = [set(i for i, e in enumerate(E) if e[0] in K and e[1] in K) for K in Ks]
    null = law(set()); laws = [law(S) for S in EK]
    pl = [sum(l[v] for l in laws) / len(Ks) for v in range(M)]
    tv = sum(abs(a - b) for a, b in zip(null, pl)) / 2
    tot = 0.0
    for t in range(1, M):
        A = [e for e in range(N) if (t * c[e]) % M]
        ph0 = sum(null[v] * w ** (t * v) for v in range(M))
        phK = [sum(l[v] * w ** (t * v) for v in range(M)) for l in laws]
        for S, ph in zip(EK, phK):
            n += 1
            good = True
            if not (S & set(A)): good = abs(ph - ph0) < 1e-12
            good = good and abs(ph) <= (1 - 4 * p / M ** 2) ** (len(A) - math.comb(k, 2)) + 1e-12
            good = good and abs(ph0) <= (1 - 4 * p / M ** 2) ** len(A) + 1e-12
            ok += good
        diff = abs(ph0 - sum(phK) / len(Ks)); tot += diff
        hit = sum(1 for S in EK if S & set(A)) / len(Ks)
        n2 += 1; ok2 += diff <= 2 * min(hit, (1 - 4 * p / M ** 2) ** (len(A) - math.comb(k, 2))) + 1e-12 and hit <= len(A) * math.comb(k, 2) / math.comb(nv, 2) + 1e-12
    # best g in [-1,1] attains 2 TV; best g in [0,1] attains TV
    g = [1 if a > b else -1 for a, b in zip(null, pl)]
    adv_pm = abs(sum(gv * (a - b) for gv, a, b in zip(g, null, pl)))
    n3 += 1; ok3 += abs(adv_pm - 2 * tv) < 1e-12 and tv <= tot / 2 + 1e-12
    if tv > 0: worst = max(worst, adv_pm / tv)
check("L2a phi_K = phi_null off A_t; |phi| <= (1-4p/M^2)^(|A_t|-C(k,2))", ok, n)
check("L2b |phi_null - E_K phi_K| <= 2 min(P(hit), ...)", ok2, n2)
check("L2c TV <= (1/2) sum_t |..|; sup over g in [-1,1] equals 2 TV", ok3, n3)
print("   max over instances of sup_{g in [-1,1]} |E g - E' g| / TV =", round(worst, 6))

# L3: Lucas: C(w, i) mod 2 depends only on w mod 2^(floor(log2 i) + 1)
ok = n = 0
for i in range(1, 40):
    m = 1 << (i.bit_length())
    for wgt in range(0, 300):
        n += 1; ok += math.comb(wgt, i) % 2 == math.comb(wgt % m, i) % 2
check("L3 C(w,i) mod 2 is a function of w mod 2^(floor(log2 i)+1)", ok, n)

# Q1: third multiplicative derivative of i^Q is (-1)^(T_Q(h,g,k)), all x, h, g, k
ok = n = 0
for trial in range(10):
    N = random.choice([3, 4, 5])
    a = {(e, f): random.randrange(4) for e in range(N) for f in range(e + 1, N)}
    b = [random.randrange(4) for _ in range(N)]
    def Q(x):
        s = sum(b[e] for e in range(N) if x >> e & 1)
        for (e, f), v in a.items():
            if x >> e & 1 and x >> f & 1: s += v
        return s % 4
    Qv = [Q(x) for x in range(1 << N)]
    def TQ(h, g, k):
        s = 0
        for (e, f), v in a.items():
            if v & 1:
                for (u, v2) in ((e, f), (f, e)):
                    he, ge, ke = h >> u & 1, g >> u & 1, k >> u & 1
                    hf, gf, kf = h >> v2 & 1, g >> v2 & 1, k >> v2 & 1
                    s ^= (he & ge & kf) ^ (he & ke & gf) ^ (ge & ke & hf)
        return s
    good = True
    for h in range(1 << N):
        for g in range(1 << N):
            for k in range(1 << N):
                t = 2 * TQ(h, g, k)
                for x in range(1 << N):
                    d = (Qv[x ^ h ^ g ^ k] - Qv[x ^ h ^ g] - Qv[x ^ h ^ k] - Qv[x ^ g ^ k] + Qv[x ^ h] + Qv[x ^ g] + Qv[x ^ k] - Qv[x]) % 4
                    if d != t: good = False
    n += 1; ok += good
check("Q1 Delta_h Delta_g Delta_k i^Q = (-1)^(T_Q), all x, h, g, k", ok, n)
print("total failures:", fails)
