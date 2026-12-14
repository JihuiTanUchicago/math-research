#!/usr/bin/env python3
"""Audit run 220: tests for proofs/CLIQUE_NEGATION_LIMITED_CHATGPT.md (Sections 2, 3, 4).
Standard library only.  Run: python3 audits/scripts/audit_negation_limited_chatgpt_pass1.py
T1  one NOT-elimination step of Section 2, all monotone B on 4 bits, f = x1x2 OR y1y2
T2  P[S subset Q] <= (R/m)^s exactly
T3  Z(E): first-edge recursion = direct enumeration of clique edge partitions; Z(E) <= q^|E| when the
    sum condition holds with equality (random weights), k = 5, 6, random E
T4  structure: in a linear family, the traces K cap Q (>= 2 points) of a clique K of the union graph
    partition the edges of K, with distinct blocks
T5  arithmetic of Section 3 (summand bound, geometric sum) and of Section 4 (thresholds in log m)
"""
import itertools, random, math
from fractions import Fraction
random.seed(220)

# ---------- T1
def monotone_functions(n):
    pts = list(range(1 << n))
    res = []
    def rec(i, f):
        if i == len(pts):
            res.append(tuple(f)); return
        x = pts[i]
        lo = 0
        for j in range(n):
            if x >> j & 1 and f[x ^ (1 << j)]:
                lo = 1
        for v in ((1,) if lo else (0, 1)):
            f.append(v); rec(i + 1, f); f.pop()
    rec(0, [])
    return res
MF = monotone_functions(4)
OR1 = lambda x: (x & 3) == 3          # bits 0,1 = first half
OR2 = lambda x: (x >> 2 & 3) == 3     # bits 2,3 = second half
f = [int(OR1(x) or OR2(x)) for x in range(16)]
case1 = case2 = 0
for B in MF:
    # C0 is forced (= f) where B = 1, C1 is forced (= f) where B = 0; elsewhere arbitrary (adversarial)
    zeros1 = [h for h in range(4) if h != 3]
    hs = [h for h in zeros1 if B[h]]            # B(h, 0) = 1
    if hs:
        case1 += 1
        h = hs[0]
        for y in range(4):
            x = h | y << 2
            assert B[x] == 1                    # monotonicity
            assert f[x] == int(y == 3)          # C0(h,y) = f(h,y) = second OR
    else:
        case2 += 1
        for x in range(4):                      # second half = 0
            if B[x]:
                assert x == 3                   # B = 1 only on ones of the first OR
            # where B = 0, C1 = f; so (C1 or B) = first OR for every completion of C1
            val_min = B[x] | (f[x] if not B[x] else 0)
            val_max = B[x] | (f[x] if not B[x] else 1)
            assert val_min == val_max == int(x == 3)
print("T1: %d monotone B on 4 bits: case 1 %d, case 2 %d, step correct for every completion of C0, C1"
      % (len(MF), case1, case2))

# ---------- T2
cnt = 0
for m in range(2, 15):
    for R in range(1, m + 1):
        for s in range(0, m + 1):
            p = Fraction(math.comb(m - s, R - s), math.comb(m, R)) if s <= R else Fraction(0)
            assert p <= Fraction(R, m) ** s
            cnt += 1
print("T2: P[S in Q] <= (R/m)^s for %d triples (m <= 14)" % cnt)

# ---------- T3
def edges_of(S):
    return frozenset(frozenset(p) for p in itertools.combinations(sorted(S), 2))
def Z_rec(E, w, k, a, memo):
    if not E: return Fraction(1)
    if E in memo: return memo[E]
    e = min(tuple(sorted(x)) for x in E)
    rest = [v for v in range(k) if v not in e]
    tot = Fraction(0)
    for s in range(2, a):
        for extra in itertools.combinations(rest, s - 2):
            ES = edges_of(set(e) | set(extra))
            if ES <= E:
                tot += w[s] * Z_rec(E - ES, w, k, a, memo)
    memo[E] = tot
    return tot
def Z_direct(E, w, k, a):
    # all sets of pairwise edge-disjoint cliques (orders 2..a-1) covering E exactly, as SETS of parts
    cl = [edges_of(S) for s in range(2, a) for S in itertools.combinations(range(k), s)]
    cl = [(c, s) for c, s in zip(cl, [s for s in range(2, a) for _ in itertools.combinations(range(k), s)]) if c <= E]
    tot = Fraction(0)
    def rec(i, left, wt):
        nonlocal tot
        if not left:
            tot += wt; return
        if i == len(cl): return
        c, s = cl[i]
        if c <= left: rec(i + 1, left - c, wt * w[s])
        rec(i + 1, left, wt)
    rec(0, E, Fraction(1))
    return tot
ntest = 0; worst = 0.0
for k, a in ((4, 4), (5, 4), (5, 5), (6, 4), (6, 5), (6, 6)):
    full = edges_of(range(k))
    for trial in range(12):
        qn = random.choice([2, 3, 5, 16]); q = Fraction(1, qn)
        raw = {s: Fraction(random.randint(0, 9), 1) for s in range(2, a)}
        tot = sum(math.comb(k - 2, s - 2) * raw[s] * qn ** math.comb(s, 2) for s in raw)
        if tot == 0: raw[2] = Fraction(1); tot = Fraction(qn)
        w = {s: raw[s] / tot for s in raw}      # sum condition holds with EQUALITY
        memo = {}
        Es = [full] + [frozenset(random.sample(sorted(full, key=sorted), random.randint(0, len(full)))) for _ in range(6)]
        for E in Es:
            z = Z_rec(E, w, k, a, memo)
            assert z <= q ** len(E), (k, a, w, E)
            if k <= 5 or len(E) <= 9:
                assert z == Z_direct(E, w, k, a)
            if z: worst = max(worst, float(z / q ** len(E)))
            ntest += 1
print("T3: %d (k, a, weights, E) cases: recursion = direct enumeration, Z(E) <= q^|E|; max ratio %.4f" % (ntest, worst))
# negative control: weights 5 percent above the condition must break the bound for E = one edge
w = {2: Fraction(21, 20) * Fraction(1, 2)}
assert Z_rec(edges_of(range(2)), w, 2, 3, {}) > Fraction(1, 2)
print("T3 control: condition violated by 5 percent gives Z > q on a single edge")

# ---------- T4
nfam = ncl = 0
for trial in range(300):
    m = random.randint(8, 13); R = random.randint(3, 5)
    fam = []
    for _ in range(random.randint(3, 9)):
        Q = frozenset(random.sample(range(m), R))
        if all(len(Q & P) <= 1 for P in fam): fam.append(Q)
    adj = {frozenset(p) for Q in fam for p in itertools.combinations(sorted(Q), 2)}
    nfam += 1
    for kk in (3, 4, 5):
        for K in itertools.combinations(range(m), kk):
            if all(frozenset(p) in adj for p in itertools.combinations(K, 2)):
                Ks = set(K)
                parts = [(i, Ks & Q) for i, Q in enumerate(fam) if len(Ks & Q) >= 2]
                cov = {}
                for i, S in parts:
                    for p in itertools.combinations(sorted(S), 2):
                        assert frozenset(p) not in cov      # edge-disjoint
                        cov[frozenset(p)] = i
                assert len(cov) == kk * (kk - 1) // 2         # every edge covered
                assert len({i for i, S in parts}) == len(parts)
                ncl += 1
print("T4: %d linear families, %d cliques of the union graph: traces partition the edges" % (nfam, ncl))

# ---------- T5
# (a) summand identity: C(k-2,s-2) w_s q^(-C(s,2)) <= (1/2) R^(-7/4) [k (R/m) R^((s+1)/8)]^(s-2), in logs
bad = 0; n5 = 0
for L in (20, 40, 80, 200, 1000):            # log2 m
    for R in (4, 16, 256, 4096):
        if math.log2(R) * 2 > L: continue
        a = math.ceil(4 * L / math.log2(R))
        for k in (17, 64, 1024):
            for s in range(2, min(a, k + 1)):
                lw = L * 2 - 1 - 4 * math.log2(R) + s * (math.log2(R) - L)          # log2 of N0 bound * (R/m)^s
                lhs = math.log2(math.comb(k - 2, s - 2)) + lw + math.comb(s, 2) * math.log2(R) / 4 if k - 2 >= s - 2 else -1e99
                rhs = -1 - 1.75 * math.log2(R) + (s - 2) * (math.log2(k) + math.log2(R) - L + (s + 1) * math.log2(R) / 8)
                n5 += 1
                if lhs > rhs + 1e-9: bad += 1
                # bracket <= k R^(9/8) / sqrt(m)
                br = math.log2(k) + math.log2(R) - L + (s + 1) * math.log2(R) / 8
                assert br <= math.log2(k) + 1.125 * math.log2(R) - L / 2 + 1e-9
print("T5a: summand bound checked in %d cases, violations %d" % (n5, bad))
# (b) Section 4 thresholds: smallest log2 m (integer) from which bracket <= 1/2, k >= 1 + 16 log_R m, k <= R, and
#     k <= R^(1/2 - delta) / (log R)^2 hold, and stay true up to 10^7 (spot grid)
for eta in (0.9, 0.5, 0.1):
    delta = eta / (8 * (2 + eta))
    def ok(L):
        R = math.ceil(L ** (2 + eta)); k = math.ceil(L ** (1 + eta / 8)); lR = math.log2(R)
        return (math.log2(k) + 1.125 * lR - L / 2 <= -1, k >= 1 + 16 * L / lR, k <= R,
                math.log2(k) <= (0.5 - delta) * lR - 2 * math.log2(lR))
    grid = list(range(2, 3000)) + [int(10 ** (x / 4)) for x in range(14, 60)]
    first = []
    for j in range(4):
        last_bad = max([L for L in grid if not ok(L)[j]], default=1)
        first.append(last_bad)
    print("T5b: eta = %.1f: last grid value of log2 m where a condition fails: bracket %d, k >= 1+16 log_R m %d, k <= R %d, k in the range of the cited bound %s"
          % (eta, first[0], first[1], first[2], first[3]))
