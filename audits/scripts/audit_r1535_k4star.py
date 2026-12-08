#!/usr/bin/env python3
"""Audit run 120, second unit: Section 400 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (R578 K4-STAR).
Standard library only.  python3 audits/scripts/audit_r1535_k4star.py   (about 1 min)
Z1 Step 2 / Step 3: conditioned planted 4-clique parity: cubic part in the star variables and the matrix
   of the quadratic part of D_h F, against Gamma_ab kappa(a, b), by brute-force polynomial algebra
Z2 PARTIAL-VDC and the chain |bias F|^2 <= E_h 2^(-rank M_h/2): exact on small random cubics
Z3 RANDOM-RANK-MASKED: exact enumeration
Z4 table 400.5 with own binomial tails (log-gamma), threshold 3718, monotonicity
"""
import random, math
from itertools import combinations
p = math.exp(-2)
def rank_rows(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1; lb = x & -x
            rows = [y ^ x if y & lb else y for y in rows]
    return r
def E(a, b): return (a, b) if a < b else (b, a)

def z1(trials=150, seed=5):
    rnd = random.Random(seed); bad = 0; nonzero = 0
    for _ in range(trials):
        n = rnd.randint(8, 11); k = rnd.randint(0, 3); K = set(range(k)); x = k
        rest = list(range(k + 1, n)); rnd.shuffle(rest); w = len(rest) // 3
        A, B, C = rest[:w], rest[w:2*w], rest[2*w:3*w]; ABC = set(A + B + C)
        q = 0.8; val = {}; inS = {}
        for e in combinations(range(n), 2):
            if e[0] in K and e[1] in K: val[e] = 1; inS[e] = False; continue
            inS[e] = rnd.random() < q
            val[e] = (rnd.random() < 0.5) if inS[e] else 0   # uniform value on S', 0 outside
        free = {a for a in ABC if inS[E(x, a)]}
        # conditioned polynomial in z_a (a in free): set of frozensets
        F = set()
        for Q in combinations(range(n), 4):
            es = [E(a, b) for a, b in combinations(Q, 2)]
            fv = frozenset(a for a in Q if a != x and x in Q and a in free)
            coef = 1
            for e in es:
                if x in e and (e[0] if e[1] == x else e[1]) in free: continue
                coef &= int(val[e])
            if coef: F ^= {fv}
        assert all(len(m) <= 3 for m in F)
        cubic = {m for m in F if len(m) == 3}
        G = lambda a, b: int(val[E(a, b)])
        pred = {frozenset(T) for T in combinations(sorted(free), 3) if G(T[0], T[1]) and G(T[0], T[2]) and G(T[1], T[2])}
        bad += cubic != pred
        Cx = [c for c in C if c in free]; h = {c for c in Cx if rnd.random() < 0.5}
        # D_h F, quadratic part
        D = set()
        for m in F:
            on = [g for g in m if g in h]
            for s in range(1, len(on) + 1):
                for T in combinations(on, s): D ^= {m - frozenset(T)}
        assert all(len(m) <= 2 for m in D)
        for a in A:
            for b in B:
                if a in free and b in free:
                    ent = frozenset((a, b)) in D
                    kap = sum(1 for c in h if G(a, c) and G(b, c)) % 2
                    want = bool(G(a, b) and kap); nonzero += want
                    bad += ent != want
    print("Z1 conditioned 4-clique parity: violations", bad, "in", trials, "samples (nonzero block entries seen:", nonzero, ")")

def z2(trials=60, seed=6):
    rnd = random.Random(seed); worst = 0.0
    for _ in range(trials):
        nU, nC = rnd.randint(2, 4), rnd.randint(2, 4); N = nU + nC
        mons = [m for d in range(0, 4) for m in combinations(range(N), d) if rnd.random() < 0.4]
        masks = [sum(1 << i for i in m) for m in mons]
        tab = [sum(1 for mk in masks if z & mk == mk) & 1 for z in range(1 << N)]
        bias = sum(1 - 2 * v for v in tab) / (1 << N)
        rhs = 0.0; rhs2 = 0.0
        for hC in range(1 << nC):
            h = hC << nU
            bh = sum(1 - 2 * (tab[z] ^ tab[z ^ h]) for z in range(1 << N)) / (1 << N)
            rhs += abs(bh)
            # matrix of the quadratic part of D_h F: entries (i, j) = sum over cubic monomials {i, j, c} with h_c = 1
            rows = [0] * N
            for m in mons:
                if len(m) == 3:
                    for i in range(3):
                        cc = m[i]; e, f = m[(i+1) % 3], m[(i+2) % 3]
                        if (h >> cc) & 1: rows[e] ^= 1 << f; rows[f] ^= 1 << e
            rk = rank_rows(rows); rhs2 += 2**(-rk / 2)
            assert abs(bh) <= 2**(-rk / 2) + 1e-12
        rhs /= 1 << nC; rhs2 /= 1 << nC
        assert bias * bias <= rhs + 1e-12 and rhs <= rhs2 + 1e-12
        if rhs2 > 0: worst = max(worst, bias * bias / rhs2)
    print("Z2 PARTIAL-VDC: |bias|^2 <= E_hC |bias D_h F| <= E_hC 2^(-rank/2) in all", trials, "cases; max ratio %.4f" % worst)

def z3():
    worst = 0.0; cases = 0
    rnd = random.Random(7)
    for (r, c) in [(3, 4), (3, 5), (4, 4)]:
        for _ in range(6):
            Ks = [sum(1 << j for j in range(c) if rnd.random() < 0.7) for _ in range(r)]
            c1 = min(bin(k_).count('1') for k_ in Ks)
            for pp in (0.5, p):
                dist = [0.0] * (min(r, c) + 1)
                pos = [(i, j) for i in range(r) for j in range(c) if (Ks[i] >> j) & 1]
                for bits in range(1 << len(pos)):
                    rows = [0] * r
                    for u, (i, j) in enumerate(pos):
                        if (bits >> u) & 1: rows[i] |= 1 << j
                    wt = bin(bits).count('1')
                    dist[rank_rows(rows)] += pp**wt * (1 - pp)**(len(pos) - wt)
                for t in range(0, r + 1):
                    lhs = sum(dist[:t]); rhs = 2**r * (1 - pp)**((c1 - t) * (r - t))
                    assert lhs <= rhs * (1 + 1e-12), (Ks, pp, t)
                    worst = max(worst, lhs / rhs); cases += 1
    print("Z3 RANDOM-RANK-MASKED exact: holds in all", cases, "cases, max ratio %.4f" % worst)

def lbinom(n, k, q): return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(q) + (n - k) * math.log1p(-q)
def cdf(k, n, q):  # P(Bin(n, q) <= k)
    if k < 0: return 0.0
    if k >= n: return 1.0
    return min(1.0, math.fsum(math.exp(lbinom(n, i, q)) for i in range(0, k + 1)))
def terms(w, r, c0, m0, m1, c1, t):
    q = 2 * p; pi1 = (1 - (1 - 2 * p)**m1) / 2
    T = [cdf(r - 1, w, q), cdf(c0 - 1, w, q), cdf(m0 - 1, w, q), r * cdf(m1 - 1, m0, p / 2), r * cdf(c1 - 1, c0, pi1),
         math.exp(min(0.0, r * math.log(2) + (c1 - t) * (r - t) * math.log(1 - p))), 2**(-t / 2)]
    return T, pi1
def best(nk):
    w = (nk - 1) // 3; q = 2 * p; b = (1.0, None)
    for fr in (0.5, 0.7, 0.85):
        for fc in (0.5, 0.7, 0.85):
            for fm in (0.6, 0.8):
                for f1 in (0.3, 0.5, 0.7):
                    for fc1 in (0.5, 0.7, 0.85):
                        for ft in (0.2, 0.35, 0.5):
                            r = max(1, int(fr * q * w)); c0 = max(1, int(fc * q * w)); m0 = max(1, int(fm * q * w))
                            m1 = max(1, int(f1 * m0 * p / 2)); pi1 = (1 - (1 - 2 * p)**m1) / 2
                            c1 = max(1, int(fc1 * c0 * pi1)); t = max(1, int(ft * min(r, c1)))
                            if t >= min(r, c1): continue
                            v = sum(terms(w, r, c0, m0, m1, c1, t)[0])
                            if v < b[0]: b = (v, (r, c0, m0, m1, c1, t))
    return b
def z4():
    rowsT = {2000: (90, 153, 144, 2, 17, 8), 4000: (180, 252, 288, 5, 49, 24), 8000: (360, 505, 577, 11, 122, 61), 16000: (721, 1010, 1154, 23, 252, 126)}
    for nk, par in rowsT.items():
        w = (nk - 1) // 3; T, pi1 = terms(w, *par); s = sum(T)
        print("Z4 n-k=%5d w=%4d pi1=%.3f terms %s sum %.3g adv %.3g" % (nk, w, pi1, " ".join("%.2g" % x for x in T), s, math.sqrt(s)))
    vals = {nk: math.sqrt(best(nk)[0]) for nk in range(3600, 4001, 1)}
    first = min(nk for nk in vals if vals[nk] <= 0.1)
    fails = [nk for nk in vals if nk > first and vals[nk] > 0.1]
    print("   author's grid, own tails: adv bound at 3717: %.4f, at 3718: %.4f; first n-k <= 0.1 in [3600, 4000]: %d; later failures: %d (last %s)" % (vals[3717], vals[3718], first, len(fails), max(fails) if fails else None))

if __name__ == "__main__":
    z1(); z2(); z3(); z4()
