#!/usr/bin/env python3
"""Audit run 197, pass 29 on proofs/STATUS_ROUTE_B_CLAUDE.md (rounds 1345 to 1364).

Second, independent check of the finite counterexample of run 94 to the displayed inequality of Lemma CIDW (R388,
Section 207 of proofs/MILESTONE_B_FILTERS_CLAUDE.md), which the status line of round 1346 still quotes as a result:
    |window(D)| <= L sum_(v > v_c) B_v [k]_v/[n]_v,  B_v = max_(x >= v) C(x, v) p^(C(x,2) - C(v,2)).
D = OR of the C(y,2) pair indicators inside a vertex set Y.
Hand derivation (this run): E_W D(W + E(V)) = 1 - q [|V cap Y| <= 1], q = (1 - p)^C(y,2); the Moebius transform of
V -> [|V cap Y| <= 1] is (-1)^u (1 - u) on subsets U of Y with |U| = u and 0 elsewhere, so
    c_v(D) = q (-1)^v (v - 1) C(y, v)  for v >= 2.
Parts: brute (the formula from the definition, all graphs on 5 and 6 vertices, exact rationals), big (the parameters).
Does not read the script of run 94.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, log

def brute(n, Y, p):
    V = list(range(n)); pairs = list(combinations(V, 2)); idx = {e: i for i, e in enumerate(pairs)}
    inY = [i for i, e in enumerate(pairs) if e[0] in Y and e[1] in Y]
    maskY = sum(1 << i for i in inY)
    # a(S) = E_W D(W + E(S)) for every vertex subset S, by enumeration of all graphs W
    wt = {}
    a = {}
    for S in range(1 << n):
        ES = sum(1 << idx[e] for e in pairs if (S >> e[0]) & 1 and (S >> e[1]) & 1)
        tot = Fraction(0)
        for W in range(1 << len(pairs)):
            if (W | ES) & maskY:
                m = bin(W).count("1")
                if m not in wt:
                    wt[m] = p ** m * (1 - p) ** (len(pairs) - m)
                tot += wt[m]
        a[S] = tot
    # Moebius transform, then c_v = sum over |U| = v
    c = [Fraction(0)] * (n + 1)
    for U in range(1 << n):
        mu = Fraction(0); S = U
        while True:
            mu += (-1) ** (bin(U).count("1") - bin(S).count("1")) * a[S]
            if S == 0: break
            S = (S - 1) & U
        c[bin(U).count("1")] += mu
    y = len(Y); q = (1 - p) ** comb(y, 2)
    pred = [1 - q if v == 0 else (0 if v == 1 else q * (-1) ** v * (v - 1) * comb(y, v)) for v in range(n + 1)]
    return c == pred

def lff(n, v): return sum(log(n - i) for i in range(v))
def lE(n, v, p): return lff(n, v) - lff(v, v) + comb(v, 2) * log(p)
def lT(n, k, v, p): return -comb(v, 2) / 2 * log(p) + lff(k, v) - 0.5 * (lff(v, v) + lff(n, v))

def big():
    for n in (10 ** 8, 10 ** 10):
        p = Fraction(1, 50); pf = 0.02; y = 30; L = comb(y, 2)
        t = 2
        while lE(n, t, pf) > -log(n): t += 1
        k = t
        th = 8 * log(log(n)) - log(n * (n - 1) // 2)
        vc = 4
        while vc + 1 <= k and lT(n, k, vc + 1, pf) <= th: vc += 1
        q = (1 - p) ** L
        def w(v):  # [k]_v / [n]_v exactly
            r = Fraction(1)
            for i in range(v): r *= Fraction(k - i, n - i)
            return r
        window = sum(q * (-1) ** v * (v - 1) * comb(y, v) * w(v) for v in range(vc + 1, k + 1))
        def B(v): return max(comb(x, v) * p ** (comb(x, 2) - comb(v, 2)) for x in range(v, v + 60))
        bound = L * sum(B(v) * w(v) for v in range(vc + 1, k + 1))
        unit = w(vc + 1)
        print("  n=1e%d p=0.02 t=k=%d v_c=%d y=%d L=%d: |window| = %.4g x [k]_%d/[n]_%d, CIDW right side = %.4g x the same; ratio %.1f"
              % (round(log(n, 10)), k, vc, y, L, float(abs(window) / unit), vc + 1, vc + 1, float(bound / unit), float(abs(window) / bound)))

if __name__ == "__main__":
    print("part brute: c_v(D) = q (-1)^v (v-1) C(y,v) from the definition (exact)")
    for n, Y, p in ((5, (0, 1, 2), Fraction(1, 2)), (5, (0, 1, 2, 3, 4), Fraction(1, 3)), (6, (0, 1, 2, 3), Fraction(1, 2)), (6, (1, 2, 3, 4, 5), Fraction(2, 5))):
        print("  n=%d y=%d p=%s:" % (n, len(Y), p), "agrees" if brute(n, set(Y), p) else "DISAGREES")
    print("part big:")
    big()
