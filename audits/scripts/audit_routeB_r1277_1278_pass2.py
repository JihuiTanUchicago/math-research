#!/usr/bin/env python3
"""Audit run 356, pass 2 of rounds 1275 to 1284 (row 26c-5zn): Sections 137, 138, 140 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md (F185, C1277, F186, the 'quantitative remark' of Section 140).
  A. The number M of heavy pairs is at most N = C(n,2), whatever L is.  Exact expectations with all pairs heavy:
       E[# unordered pairs of disjoint pairs inside K] = 3 C(n,4) a^4   (brute force for n = 8),
       E[# two-edge paths inside K]                    = 3 C(n,3) a^3,
       sum over pairs h of Pr[ends(h) in K]            = N a^2 < kappa^2 / 2,
     against the formulas of the note, M^2 a^4 and M a^2 with M = N^c n^(-1/2 + eps) (c = 2, eps = 0.1).
  B. F186, exact on 7 vertices, minimal repairs from the definition g(W + E(U)):
     D = x_h AND D'_h, D'_h = OR_{u not in h} x_{h1 u}.  Checks (i) on {h absent, D'_h(W) = 1} the unique minimal
     repair is ends(h); (ii) on {h absent, D'_h(W) = 0} the minimal repairs are ends(h) + {u};
     (iii) exact Pr[B'_v(D)] against the exact probability that the ACTIVE terms through h have in-K union >= v.
Standard library only.  Usage: python3 audit_routeB_r1277_1278_pass2.py
"""
import itertools, math
from fractions import Fraction as F

def partA():
    # brute force n = 8, a = 1/2
    n = 8; a = F(1, 2); V = range(n); pairs = list(itertools.combinations(V, 2))
    e_disj = F(0); e_path = F(0); e_pairs = F(0)
    for K in range(1 << n):
        k = bin(K).count('1'); w = a ** k * (1 - a) ** (n - k)
        ins = [p for p in pairs if K >> p[0] & 1 and K >> p[1] & 1]
        dj = sum(1 for x, y in itertools.combinations(ins, 2) if not set(x) & set(y))
        pt = sum(1 for x, y in itertools.combinations(ins, 2) if set(x) & set(y))
        e_disj += w * dj; e_path += w * pt; e_pairs += w * len(ins)
    assert e_disj == 3 * math.comb(n, 4) * a ** 4
    assert e_path == 3 * math.comb(n, 3) * a ** 3
    assert e_pairs == math.comb(n, 2) * a ** 2
    print("A. brute force n = 8, a = 1/2: 3 C(n,4) a^4, 3 C(n,3) a^3, N a^2 confirmed exactly")
    c, eps = 2.0, 0.1
    print("A. n, kappa = ln n | true maxima (all pairs heavy): N a^2, 3C(n,4)a^4, 3C(n,3)a^3 | note: M a^2, M^2 a^4 with M = N^c n^(-1/2+eps)")
    for n in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 6):
        kap = math.log(n); a = kap / n; N = n * (n - 1) / 2
        t1 = N * a * a; t2 = 3 * math.comb(n, 4) * a ** 4; t3 = 3 * math.comb(n, 3) * a ** 3
        M = N ** c * n ** (-0.5 + eps)
        assert t1 < kap * kap / 2 and t2 < kap ** 4 / 8 and t3 < kap ** 3 / 2
        print("   n = %7d kappa = %5.2f | %8.2f %10.2f %9.2f | %10.3g %10.3g | M/N = %.3g" % (n, kap, t1, t2, t3, M * a * a, M * M * a ** 4, M / N))
    print("   threshold: N^c n^(-1/2+eps) <= N iff c <= 5/4 - eps/2 (up to the constant 2^(c-1)); above it M = N is the true maximum")

def partB():
    n = 7; V = range(n); pairs = list(itertools.combinations(V, 2)); NP = len(pairs)
    idx = {p: i for i, p in enumerate(pairs)}
    EU = [sum(1 << idx[p] for p in pairs if U >> p[0] & 1 and U >> p[1] & 1) for U in range(1 << n)]
    h = 1 << idx[(0, 1)]; ends = 0b11
    star = [(u, 1 << idx[(0, u)]) for u in range(2, n)]
    D = [h | s for _, s in star]
    def ev(X): return any(t & ~X == 0 for t in D)
    def minrep(W):
        f = [ev(W | EU[U]) for U in range(1 << n)]
        return [U for U in range(1 << n) if f[U] and not any(f[U & ~(1 << x)] for x in V if U >> x & 1)]
    pc = lambda x: bin(x).count('1')
    pp = F(1, 2); a = F(1, 3)
    relevant = [h] + [s for _, s in star]          # D depends on these 6 pairs only
    res = {}
    for v in (4, 5):
        prB = F(0); prAct = F(0)
        for bits in range(1 << len(relevant)):
            W = sum(relevant[i] for i in range(len(relevant)) if bits >> i & 1)
            wW = pp ** pc(bits) * (1 - pp) ** (len(relevant) - pc(bits))
            if ev(W): continue
            mins = minrep(W)
            Dp = any(W & s for _, s in star)
            if not W & h and Dp: assert mins == [ends], (W, mins)                      # (i)
            if not W & h and not Dp: assert sorted(mins) == sorted(ends | 1 << u for u, _ in star)   # (ii)
            if W & h: assert not Dp and sorted(mins) == sorted(1 | 1 << u for u, _ in star)
            for K in range(1 << n):
                wK = a ** pc(K) * (1 - a) ** (n - pc(K))
                un = 0
                for U in mins:
                    if U & ~K == 0: un |= U
                if pc(un) >= v: prB += wW * wK
                # active terms through h: h absent, ends inside K, pair (0,u) inside E(K) or present in W
                if not W & h and K & ends == ends:
                    au = ends
                    for u, s in star:
                        if K >> u & 1 or W & s: au |= (1 << u) & K
                    if pc(au) >= v: prAct += wW * wK
        # closed forms
        m = n - 2
        tail = lambda r: sum(F(math.comb(m, i)) * a ** i * (1 - a) ** (m - i) for i in range(r, m + 1))
        act_formula = (1 - pp) * a * a * tail(v - 2) - 0   # D(W) = 0 is automatic when h is absent
        b_formula = (1 - pp) ** m * ((1 - pp) * a * a * tail(v - 2) + pp * a * tail(v - 1))
        # h present, D' = 0: repairs {0,u}, union = {0} + (K minus vertex 1) when >= 1 such u: needs |K cap {2..}| >= v - 1
        assert prAct == act_formula, (prAct, act_formula)
        assert prB == b_formula, (prB, b_formula)
        print("B. n = 7, p' = 1/2, a = 1/3, v = %d: Pr[B'_v(D)] = %s = %.3e ; Pr[active terms through h, union >= v] = %s = %.3e ; ratio %.1f"
              % (v, prB, float(prB), prAct, float(prAct), float(prAct / prB)))
    print("B. (i), (ii) hold on every W; both probabilities equal their closed forms; the ratio is (1-p')^(-(n-2)) up to the h-present term: exponential in n")

partA(); partB(); print("ALL OK")
