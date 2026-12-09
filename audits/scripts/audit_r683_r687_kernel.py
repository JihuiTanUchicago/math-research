#!/usr/bin/env python3
"""Audit run 135: independent exact checks for MILESTONE_B_FILTERS Sections 507 to 511
(R683 kernel argument, R685 k-linear restriction theorem, R686 RESTRICTED-ARANK in degree 4,
R687 (i) planted per-K inequality).  Standard library only.
python3 audits/scripts/audit_r683_r687_kernel.py     (about 1 minute)

Reusable: kbias(T, k, lists) exact bias of a k-linear form given as dict {index tuple: 1}
on k coordinate lists; symform(monos, D) symmetric D-linear form of a set of degree-D
monomials; pbias(poly, N, p, ones)."""
import random, itertools, math
from fractions import Fraction as F
random.seed(135)

def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; lb = p & -p
        rows = [r ^ p if r & lb else r for r in rows]; rows = [r for r in rows if r]
    return rk

def kbias(T, k, L):
    """E over x_1..x_(k-2) of 2^(-rank M), M[c][d] = sum T[a_1..a_(k-2), c, d] prod x_i[a_i]."""
    idx = [{a: i for i, a in enumerate(l)} for l in L]
    tot = F(0); cnt = 0
    for xs in itertools.product(*[range(1 << len(l)) for l in L[:k - 2]]):
        rows = [0] * len(L[k - 2])
        for t in T:
            ok = True
            for i in range(k - 2):
                j = idx[i].get(t[i])
                if j is None or not (xs[i] >> j & 1): ok = False; break
            if not ok: continue
            c = idx[k - 2].get(t[k - 2]); d = idx[k - 1].get(t[k - 1])
            if c is None or d is None: continue
            rows[c] ^= 1 << d
        tot += F(1, 1 << rank(rows)); cnt += 1
    return tot / cnt

def kbias_direct(T, k, L):
    s = 0; idx = [{a: i for i, a in enumerate(l)} for l in L]
    for xs in itertools.product(*[range(1 << len(l)) for l in L]):
        v = 0
        for t in T:
            if all(t[i] in idx[i] and xs[i] >> idx[i][t[i]] & 1 for i in range(k)): v ^= 1
        s += 1 - 2 * v
    return F(s, 1 << sum(len(l) for l in L))

def symform(monos, D):
    return {p: 1 for m in monos for p in itertools.permutations(m)}

def pbias(poly, N, p, ones=()):
    tot = 0.0
    for m in range(1 << N):
        m1 = m
        for e in ones: m1 |= 1 << e
        if m1 != m: continue
        free = [i for i in range(N) if i not in ones]
        wt = 1.0
        for i in free: wt *= p if m >> i & 1 else 1 - p
        v = 0
        for mon in poly:
            if all(m >> i & 1 for i in mon): v ^= 1
        tot += wt * (1 - 2 * v)
    return tot

def subsets(lst): return [[lst[i] for i in range(len(lst)) if m >> i & 1] for m in range(1 << len(lst))]
fails = 0; EPS = 1e-12
def check(name, ok, n):
    global fails
    print("%-62s cases %6d  failures %d" % (name, n, n - ok)); fails += n - ok

# K0: two expressions of the k-linear bias agree (k = 3, 4)
ok = n = 0
for k in (3, 4):
    for _ in range(8):
        N = 3; T = {t: 1 for t in itertools.product(range(N), repeat=k) if random.random() < .4}
        L = [random.choice(subsets(list(range(N)))) for _ in range(k)]
        n += 1; ok += kbias(T, k, L) == kbias_direct(T, k, L)
check("K0 kbias = E(-1)^T, k = 3, 4", ok, n)

# K1: R683 kernel.  Edges of K_5; cubics; all K (k = 2, 3); all R of size <= 3 and some of size 4, 5
n5 = 5; E5 = list(itertools.combinations(range(n5), 2)); N = len(E5); eid = {e: i for i, e in enumerate(E5)}
tri = [tuple(sorted((eid[(a, b)], eid[(a, c)], eid[(b, c)]))) for a, b, c in itertools.combinations(range(n5), 3)]
cubics = [tri] + [[m for m in itertools.combinations(range(N), 3) if random.random() < d] for d in (.08, .2, .5)]
ok = n = ok2 = n2 = ok3 = n3 = 0
for mons in cubics:
    T = symform(mons, 3); full = list(range(N))
    cache = {}
    def b3(A):
        A = tuple(A)
        if A not in cache: cache[A] = kbias(T, 3, [list(A)] * 3)
        return cache[A]
    Rs = [list(R) for s in (1, 2, 3) for R in itertools.combinations(full, s)]
    Rs += [sorted(random.sample(full, s)) for s in (4, 5) for _ in range(12)]
    for k in (2, 3):
        Ks = list(itertools.combinations(range(n5), k))
        EK = [set(eid[e] for e in itertools.combinations(K, 2)) for K in Ks]
        UK = [[i for i in full if i not in S] for S in EK]
        lhs = sum(b3(U) for U in UK) / len(Ks)
        for R in Rs:
            hit = F(sum(1 for S in EK if S & set(R)), len(Ks))
            # pointwise: R inside U_K implies bias(U_K^3) <= bias(R^3)
            for S, U in zip(EK, UK):
                if not (S & set(R)):
                    n += 1; ok += b3(U) <= b3(R)
            n2 += 1; ok2 += (lhs <= b3(R) + hit) and (hit <= F(len(R) * math.comb(k, 2), math.comb(n5, 2)))
    # R = X1 u Y1 u Z1: bias(R^3) <= bias(X1, Y1, Z1)
    for _ in range(40):
        X1, Y1, Z1 = [sorted(random.sample(full, random.randint(1, 3))) for _ in range(3)]
        R = sorted(set(X1) | set(Y1) | set(Z1))
        if len(R) > 7: continue
        n3 += 1; ok3 += b3(R) <= kbias(T, 3, [X1, Y1, Z1])
check("K1a E(K) misses R => bias(T;U_K^3) <= bias(T;R^3)", ok, n)
check("K1b E_K bias(U_K^3) <= bias(R^3) + P(hit), P(hit) <= |R|C(k,2)/C(n,2)", ok2, n2)
check("K1c bias(T;R^3) <= bias(T;X1,Y1,Z1), R the union", ok3, n3)

# K2: R685 for k = 4, N = 3: one-mode lemma in every mode, and the theorem
ok = n = ok2 = n2 = 0
N = 3; full = list(range(N)); subs = subsets(full)
for _ in range(14):
    d = random.choice([.15, .3, .5, .8])
    T = {t: 1 for t in itertools.product(range(N), repeat=4) if random.random() < d}
    if _ == 0: T = {(a, a, a, a): 1 for a in range(N)}
    base = float(kbias(T, 4, [full] * 4))
    for q in (.3, .7, 1.0):
        for mode in range(4):
            a = math.log2(1 / (1 - q / 2))
            lhs = sum(q ** len(W) * (1 - q) ** (N - len(W)) * float(kbias(T, 4, [W if i == mode else full for i in range(4)])) for W in subs)
            n += 1; ok += lhs <= base ** a + EPS
        a = math.log2(1 / (1 - q / 8))
        lhs = sum(q ** len(S) * (1 - q) ** (N - len(S)) * float(kbias(T, 4, [S] * 4)) for S in subs)
        n2 += 1; ok2 += lhs <= base ** (a ** 4) + EPS
check("K2a one-mode lemma, k = 4, each of the 4 modes", ok, n)
check("K2b R685: E_S bias(T;S^4) <= bias(T)^(a^4), a = -log2(1-q/8)", ok2, n2)

# K3: R686 (D = 4) and R687 (i) (planted, per set E forced to 1), N = 5
ok = n = ok2 = n2 = 0
N = 5; full = list(range(N)); subs = subsets(full)
for trial in range(6):
    quart = [m for m in itertools.combinations(range(N), 4) if random.random() < .6]
    low = [m for r in (1, 2, 3) for m in itertools.combinations(range(N), r) if random.random() < .4]
    poly = quart + low; T = symform(quart, 4)
    bS = {tuple(S): float(kbias(T, 4, [S] * 4)) for S in subs}
    full_b = bS[tuple(full)]
    for p in (.15, .3, .5):
        q = 2 * p
        ES = sum(q ** len(S) * (1 - q) ** (N - len(S)) * bS[tuple(S)] for S in subs)
        a = math.log2(1 / (1 - q / 8))
        n += 1; ok += (abs(pbias(poly, N, p)) ** 8 <= ES + EPS) and (ES <= full_b ** (a ** 4) + EPS)
        for Eset in ((0,), (0, 1), (1, 3, 4)):
            ESp = sum(q ** len(S) * (1 - q) ** (N - len(S)) * bS[tuple(i for i in S if i not in Eset)] for S in subs)
            n2 += 1; ok2 += abs(pbias(poly, N, p, Eset)) ** 8 <= ESp + EPS
check("K3a R686 D = 4: |bias_p P|^8 <= E_S bias(T;S^4) <= bias^(a^4)", ok, n)
check("K3b R687 (i): |bias_p P_E|^8 <= E_S bias(T;(S-E)^4)", ok2, n2)

# K4: Lampert's inequality as quoted gives ark >= (srk - 29)/9
ok = n = 0
for a in range(0, 5000):
    n += 1; ok += 5 * a + 4 * math.log2(a + 1) + 29 <= 9 * a + 29
check("K4 5a + 4 log2(a+1) + 29 <= 9a + 29", ok, n)
print("total failures:", fails)
