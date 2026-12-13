#!/usr/bin/env python3
"""Audit run 193: auditor Lemma ENC / Theorem ENC / Corollary ENC' (run 83 revision of MILESTONE_B_FILTERS_CLAUDE.md,
Sections 131 to 136) by a route independent of audits/scripts/audit_r1271_r1276_heavy_pairs.py.  Standard library, exact
integer arithmetic.
 (1) Counting core of Lemma ENC.  For a family E of sets of size <= q on a ground set, G is VALID if G meets every
     t in E and G is a union of inclusion-minimal traces t cap G.  Exhaustive over ALL families of 2-sets on 6 points
     (32768 graphs) and random families of 3-sets on 8 points: the maximum number of valid G with |G| <= k, against
     N(k, q) = (2^(k+1) min(2^q, (q+1)^k))^k.  (The lemma says the count is bounded independently of |E|.)
 (2) Graph model on 6 vertices (15 pairs, all 2^15 W, all 2^6 K), monotone DNFs with terms of <= q pairs:
     Fact 1 (minimal repairs = V(F) for minimal missing sets F); Theorem ENC
         Pr[B'_{v0}] <= sum_W Pr[W] sum_{G in Val_k(W), |V(G)| >= v0} a^|V(G)| <= a^v0 E[|Val_k| ; D = 0] <= a^v0 N(k, q) max(1, rho)^k
     and the size-restricted form used in Corollary ENC' (minimal missing sets on fewer than j0 vertices, off the event
     that some term has >= j0 support vertices in K)."""
import itertools, random, sys
from math import comb

def valid_sets(E, m, k):
    """all nonempty G (bitmasks on m points), |G| <= k, meeting every t in E and equal to the union of minimal traces"""
    out = []
    for r in range(1, k + 1):
        for c in itertools.combinations(range(m), r):
            G = 0
            for x in c: G |= 1 << x
            tr = set()
            ok = True
            for t in E:
                x = t & G
                if not x: ok = False; break
                tr.add(x)
            if not ok or not tr: continue
            u = 0
            for x in tr:
                if not any(y != x and y & x == y for y in tr): u |= x
            if u == G: out.append(G)
    return out

def part1():
    m = 6; prs = [(1 << i) | (1 << j) for i in range(m) for j in range(i + 1, m)]
    best = {k: (0, None) for k in (1, 2, 3, 4)}
    for code in range(1, 1 << len(prs)):
        E = [prs[i] for i in range(len(prs)) if code >> i & 1]
        vs = valid_sets(E, m, 4)
        for k in best:
            c = sum(1 for G in vs if bin(G).count("1") <= k)
            if c > best[k][0]: best[k] = (c, len(E))
    for k in best:
        print(f"(1) q = 2, all {2 ** len(prs) - 1} nonempty families of 2-sets on 6 points: max #valid G with |G| <= {k}: "
              f"{best[k][0]} (a family with {best[k][1]} sets) ; N(k, q) = {(2 ** (k + 1) * min(4, 3 ** k)) ** k}")
    rng = random.Random(83); m = 8; tri = [sum(1 << x for x in c) for c in itertools.combinations(range(m), 3)]
    best = {k: (0, None) for k in (1, 2, 3)}
    for trial in range(3000):
        E = rng.sample(tri, rng.choice((1, 2, 3, 5, 8, 13, 21, 34, 56)))
        vs = valid_sets(E, m, 3)
        for k in best:
            c = sum(1 for G in vs if bin(G).count("1") <= k)
            if c > best[k][0]: best[k] = (c, len(E))
    for k in best:
        print(f"(1) q = 3, 3000 random families of 3-sets on 8 points (1 to 56 sets): max #valid G with |G| <= {k}: "
              f"{best[k][0]} (a family with {best[k][1]} sets) ; N(k, q) = {(2 ** (k + 1) * min(8, 4 ** k)) ** k}")

def part2():
    n = 6; V = range(n); pairs = [(u, v) for u in V for v in V if u < v]; P = len(pairs)
    vm = [(1 << u) | (1 << v) for u, v in pairs]
    def Vmask(F):
        r = 0; i = 0
        while F:
            if F & 1: r |= vm[i]
            F >>= 1; i += 1
        return r
    pc = [bin(x).count("1") for x in range(1 << P)]
    rng = random.Random(1271); fact1_fail = 0; tests = 0; worst1 = 0.0; worst2 = 0.0; worstR = 0.0
    dnfs = []
    for trial in range(8):
        q = (2, 2, 3, 3, 2, 3, 2, 3)[trial]; L = (3, 6, 4, 8, 12, 5, 9, 6)[trial]
        D = set()
        while len(D) < L:
            t = 0
            for b in rng.sample(range(P), rng.randint(1, q)): t |= 1 << b
            D.add(t)
        dnfs.append((q, sorted(D)))
    dnfs.append((2, [(1 << 0) | (1 << 14), (1 << 1) | (1 << 14), (1 << 0) | (1 << 13), (1 << 1) | (1 << 13)]))   # (h1 or h2)(g1 or g2)
    for q, D in dnfs:
        for an, ad, wp in ((1, 10, 1), (1, 3, 3)):          # a = an/ad ; p' = 1/(1 + wp): weight of W is wp^(#absent pairs)
            j0 = 4; b = comb(j0 - 1, 2)
            Vt = [Vmask(t) for t in D]
            wK = [an ** pc[K] * (ad - an) ** (n - pc[K]) for K in range(1 << n)]       # times ad^-n
            SK = [all(pc[Vt[i] & K] < j0 for i in range(len(D))) for K in range(1 << n)]
            for v0 in (3, 4):
                k = v0 * q; kb = v0 * b
                prB = 0; rhs = 0; cnt = 0; prBS = 0; rhsS = 0     # integer numerators: weight wp^(absent) * wK, denominators (1+wp)^P ad^n
                for W in range(1 << P):
                    if any(t & W == t for t in D): continue
                    wW = wp ** (P - pc[W])
                    miss = {t & ~W for t in D}
                    mmin = [F for F in miss if not any(G != F and G & F == G for G in miss)]
                    reps = {Vmask(F) for F in miss}
                    rmin = {U for U in reps if not any(Y != U and Y & U == Y for Y in reps)}
                    if rmin != {U for U in {Vmask(F) for F in mmin} if U in rmin} or not rmin <= {Vmask(F) for F in mmin}: fact1_fail += 1
                    # Val_k(W): unions of minimal missing sets with <= k pairs ; restricted: unions of <= v0 minimal missing sets on < j0 vertices
                    val = set(); frontier = {0}
                    while frontier:
                        nf = set()
                        for G in frontier:
                            for F in mmin:
                                H = G | F
                                if H != G and pc[H] <= k and H not in val: val.add(H); nf.add(H)
                        frontier = nf
                    small = [F for F in mmin if pc[Vmask(F)] < j0]
                    valS = set()
                    for r in range(1, v0 + 1):
                        for c in itertools.combinations(small, r):
                            H = 0
                            for F in c: H |= F
                            valS.add(H)
                    cnt += wW * len(val)
                    for G in val:
                        U = Vmask(G)
                        if pc[U] >= v0: rhs += wW * an ** pc[U] * ad ** (n - pc[U])
                    for G in valS:
                        U = Vmask(G)
                        if pc[U] >= v0: rhsS += wW * an ** pc[U] * ad ** (n - pc[U])
                    for K in range(1 << n):
                        u = 0
                        for U in rmin:
                            if U & K == U: u |= U
                        if pc[u] >= v0:
                            prB += wW * wK[K]
                            if SK[K]: prBS += wW * wK[K]
                assert prB <= rhs, (D, v0)
                assert prBS <= rhsS, (D, v0)
                # rhs <= a^v0 E[|Val_k| ; D = 0] <= a^v0 N max(1, rho)^k   (denominators (1+wp)^P ad^n ; rho = wp)
                assert rhs * ad ** v0 <= an ** v0 * ad ** n * cnt
                N = (2 ** (k + 1) * min(2 ** q, (q + 1) ** k)) ** k
                assert cnt <= N * max(1, wp) ** k * (1 + wp) ** P
                tests += 1
                if rhs: worst1 = max(worst1, prB / rhs)
                if rhsS: worst2 = max(worst2, prBS / rhsS)
                worstR = max(worstR, cnt / (1 + wp) ** P)
    print(f"(2) 6 vertices: {len(dnfs)} DNFs x 2 parameter pairs x v_0 in (3, 4) = {tests} exact tests; Fact 1 failures: {fact1_fail}; "
          f"Pr[B'] <= sum_G a^|V(G)| Pr[G valid] in all (max ratio {worst1:.4f}); size-restricted form (j_0 = 4) in all "
          f"(max ratio {worst2:.4f}); max E[|Val_k| ; D = 0] = {worstR:.3f}")

if __name__ == "__main__":
    part1(); part2()
