#!/usr/bin/env python3
"""Audit run 220, second unit: tests for proofs/CLIQUE_GREEDY_BLOCK_HOSTS_CHATGPT.md.
Standard library only.  Run: python3 audits/scripts/audit_greedy_block_hosts_pass1.py
G1  simulation of the degree-capped greedy process at the prescribed N = floor(m^2/(4096 R^3)):
    linearity, number of legal choices >= m/2 at every step, maximal used degree <= m/(4R)
G2  exact conditional law on a tiny instance (no cap): Pr[S in Q_2 | Q_1] <= (R/Lmin)^|S| and the joint bound
    for two blocks, where Lmin = minimal number of legal choices (the note has Lmin >= m/2)
G3  arithmetic of Section 3 (type-1 count, weights, summand bound, bracket)
G4  refinement of Section 4: R^(1/2 - delta)/(log R)^2 against L U^3, and k = L U^2 below it
"""
import random, itertools, math
from fractions import Fraction
random.seed(2202)

def run(m, R, N, cap):
    deg = [0] * m; used = [set() for _ in range(m)]; blocks = []
    minlegal = m
    for _ in range(N):
        sat = {v for v in range(m) if deg[v] >= cap}
        chosen = []
        for _ in range(R):
            bad = set(sat) | set(chosen)
            for c in chosen: bad |= used[c]
            legal = [v for v in range(m) if v not in bad]
            minlegal = min(minlegal, len(legal))
            chosen.append(random.choice(legal))
        for x, y in itertools.combinations(chosen, 2):
            used[x].add(y); used[y].add(x); deg[x] += 1; deg[y] += 1
        blocks.append(frozenset(chosen))
    return blocks, minlegal, max(deg)
for m, R in ((4096, 4), (8192, 4), (6000, 5), (16384, 6)):
    N = m * m // (4096 * R ** 3)
    blocks, ml, md = run(m, R, N, m / (8 * R))
    assert all(len(P & Q) <= 1 for P, Q in itertools.combinations(blocks, 2))
    assert ml >= m / 2 and md <= m / (4 * R)
    print("G1: m = %d, R = %d, N = %d: linear, min legal choices %d >= m/2, max degree %d <= m/(4R) = %.0f"
          % (m, R, N, ml, md, m / (4 * R)))
# stress: far more blocks than prescribed, cap kept: the process is still linear while it can continue
m, R = 600, 4
try:
    blocks, ml, md = run(m, R, 1500, m / (8 * R)); msg = "completed"
except IndexError:
    msg = "ran out of legal choices (expected beyond the prescribed N)"
print("G1 control: m = 600, R = 4, 1500 blocks requested (prescribed N = 1): %s" % msg)

# G2 exact
m, R = 7, 2   # R = 2 so that R/Lmin < 1 and the bound is not vacuous
def law(first):
    """exact law of the ordered second block given the first block (no saturation)"""
    usedp = {frozenset(p) for p in itertools.combinations(first, 2)}
    out = {}; Lmin = [m]
    def rec(ch, p):
        if len(ch) == R:
            out[frozenset(ch)] = out.get(frozenset(ch), 0) + p; return
        legal = [v for v in range(m) if v not in ch and all(frozenset((v, c)) not in usedp for c in ch)]
        Lmin[0] = min(Lmin[0], len(legal))
        for v in legal: rec(ch + [v], p / len(legal))
    rec([], Fraction(1))
    return out, Lmin[0]
first = (0, 1)
out, Lmin = law(first)
assert sum(out.values()) == 1
chk = 0
for s in range(1, R + 1):
    for S in itertools.combinations(range(m), s):
        p = sum(pr for Q, pr in out.items() if set(S) <= Q)
        assert p <= Fraction(R, Lmin) ** s
        chk += 1
# joint: Pr[S1 in Q_1, S2 in Q_2] <= (R/m)^|S1| (R/Lmin)^|S2|, Q_1 uniform
jc = 0
for S1 in ((0,), (0, 1)):
    for s2 in (1, 2):
        for S2 in itertools.combinations(range(m), s2):
            tot = Fraction(0)
            for Q1 in itertools.combinations(range(m), R):
                if set(S1) <= set(Q1):
                    o, L = law(Q1)
                    tot += Fraction(1, math.comb(m, R)) * sum(pr for Q, pr in o.items() if set(S2) <= Q)
            assert tot <= Fraction(R, m) ** len(S1) * Fraction(R, Lmin) ** s2
            jc += 1
print("G2: m = 7, R = 2, Lmin = %d: conditional bound for %d sets, joint bound for %d pairs of sets" % (Lmin, chk, jc))

# G3
n3 = 0
for L in (24, 40, 100, 400, 2000):          # log2 m
    for lR in (2, 6, 12, 20):
        if 2 * lR + 3 > L: continue
        a = math.ceil(L / 2)
        lN = 2 * L - 12 - 3 * lR             # log2 of m^2/(4096 R^3) >= log2 N
        # type 1
        assert (a + 1) * lN + (a + 1) * L + 3 * a * (1 + lR - L) <= -1.5 * L + 1e-9
        for k in (4 * L + 1, 16 * L, L * L):
            for s in range(2, min(a, k + 1)):
                lw = lN + s * (1 + lR - L)
                assert lw <= math.log2(4 / 4096) - lR + (s - 2) * (1 + lR - L) + 1e-9
                lhs = math.log2(math.comb(k - 2, s - 2)) + lw + math.comb(s, 2)
                br = 1 + math.log2(k) + lR - L + (s + 1) / 2
                assert lhs <= math.log2(8 / 4096) - lR + (s - 2) * br + 1e-9
                assert br <= math.log2(3) + math.log2(k) + lR - 0.75 * L + 1e-9
                n3 += 1
            assert k * L - k * (k - 1) / 2 <= -k * L + 1e-9
print("G3: type-1 count, weight, summand and bracket inequalities in %d cases" % n3)
for L in (20, 30, 40, 60, 80):
    k = math.ceil(L ** 1.1); R = math.ceil(L ** 2.8)
    print("G3: eta = 0.8, log2 m = %d: k = %d, R = %d, 3kR/m^(3/4) = %.3g (needs <= 1/2), k >= 4 log m + 1: %s"
          % (L, k, R, 3 * k * R / 2 ** (0.75 * L), k >= 4 * L + 1))

# G4
for x in (10, 20, 50, 100, 400, 2000):      # U = log2 L
    U = float(x); V = math.log2(U); lL = U
    lR = 2 * U + 12 * V; d = V / (2 * U)
    lhs = (0.5 - d) * lR - 2 * math.log2(lR)            # log2 of R^(1/2-delta)/(log R)^2
    print("G4: U = %d: log2 ratio to L U^3 = %.3f (limit -2), log2 ratio to k = L U^2: %.2f (must be >= 0)"
          % (x, lhs - (lL + 3 * V), lhs - (lL + 2 * V)))
