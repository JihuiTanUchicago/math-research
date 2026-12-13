#!/usr/bin/env python3
"""Audit run 193: MILESTONE_B_FILTERS_CLAUDE.md Section 121 (round 1261, Lemma ULR, R321) and auditor Lemma ULR'
(run 81), by another route than audits/scripts/audit_r1255_r1261_repairs.py.  Standard library only, exact rationals.
 (1) ULR (a) and the truncation identity / bound of ULR' for ALL monotone f on 5 points (7581 functions; run 81: 4 points).
 (2) End to end in the graph model on n = 4 vertices (6 pairs): W ~ G(4, p'), K = random vertex set (each vertex with
     probability a), psi_g(K) = Pr_W[g(W + E(K)) = 1], L_v = a^v sum_{|U| = v} Dpsi_g(U).  For random monotone graph
     functions g and every v_0:  E_K psi_g(K) = sum_v L_v;
         |sum_{v >= v_0} L_v| <= E[2^v0 C(|K|, v0) 1_{B'}] <= 2^v0 sqrt(E C(|K|, v0)^2) sqrt(Pr[B'])     (ULR')
     and counts of violations of the two displayed bounds of the original ULR (b).
 (3) The table of r1256 (Section 116, Lemma CNFH (b)), recomputed without mpmath (rows 2+ were 'not recomputed' in run 81):
     least v_0 with 2 n^2 sum_{v >= v_0} (w* kappa / n)^v <= 1, w* = n^(1 - eps), kappa = 3 t(n, p'),
     t(n, p') = least t with C(n, t) p'^C(t, 2) <= 1/n."""
import itertools, random, math
from math import comb
from fractions import Fraction as Fr

def mono(n):
    """truth tables (ints over 2^n subsets, bit X = f(X)) of all monotone functions on n points"""
    if n == 0: return [0, 1]
    prev = mono(n - 1); h = 1 << (n - 1)
    return [f0 | (f1 << h) for f0 in prev for f1 in prev if f0 & ~f1 == 0]

def part1():
    n = 5; N = 1 << n; pc = [bin(x).count("1") for x in range(N)]
    fs = mono(n); cnt = 0; worst = Fr(0); maxgen = 0
    for f in fs:
        if f & 1: continue
        ups = [X for X in range(N) if f >> X & 1]
        mins = [X for X in ups if not any(Y != X and Y & X == Y for Y in ups)]
        maxgen = max(maxgen, len(mins))
        fam = {}
        for J in range(1, 1 << len(mins)):
            U = 0; s = -1
            for j, m in enumerate(mins):
                if J >> j & 1: U |= m; s = -s
            fam[U] = fam.get(U, 0) + s
        # Mobius transform (subset zeta inverse)
        D = [f >> X & 1 for X in range(N)]
        for i in range(n):
            for X in range(N):
                if X >> i & 1: D[X] -= D[X ^ (1 << i)]
        assert all(D[U] == fam.get(U, 0) for U in range(N)), f
        for v in range(1, n + 1):
            T = sum(D[U] for U in range(N) if pc[U] >= v)
            F = (f >> (N - 1) & 1) + sum((-1) ** (v - pc[X]) * comb(n - pc[X] - 1, v - pc[X] - 1) * (f >> X & 1)
                                         for X in range(N) if pc[X] < v)
            assert T == F
            assert abs(T) <= 2 ** v * comb(n, v)
            if not any(pc[U] >= v for U in fam): assert T == 0
            worst = max(worst, Fr(abs(T), 2 ** v * comb(n, v)))
        cnt += 1
    print(f"(1) monotone functions on 5 points: {len(fs)}; with f(empty) = 0: {cnt}; at most {maxgen} minimal elements; "
          f"ULR (a), truncation identity and |T_v| <= 2^v C(k, v) hold for all (max ratio {float(worst):.4f})")

def part2():
    n = 4; V = range(n); pairs = [(u, v) for u in V for v in V if u < v]; P = len(pairs)
    idx = {e: i for i, e in enumerate(pairs)}
    def EK(K):
        m = 0
        for u in V:
            for v in V:
                if u < v and K >> u & 1 and K >> v & 1: m |= 1 << idx[(u, v)]
        return m
    EKs = [EK(K) for K in range(1 << n)]; pc = [bin(x).count("1") for x in range(1 << max(n, P))]
    rng = random.Random(1261); tested = 0; viol_mid = 0; viol_rhs = 0; viol_new = 0; maxr = 0.0
    params = [(Fr(1, 10), Fr(1, 2)), (Fr(1, 3), Fr(1, 4)), (Fr(3, 4), Fr(1, 10)), (Fr(1), Fr(1, 100))]
    for trial in range(400):
        terms = set()
        for _ in range(rng.randint(1, 5)):
            t = 0
            for b in rng.sample(range(P), rng.randint(1, 4)): t |= 1 << b
            terms.add(t)
        if trial == 0: terms = {1 << i for i in range(P)}            # g = 'has an edge'
        if trial == 1: terms = {(1 << P) - 1}                         # g = 'complete'
        g = [int(any(w & t == t for t in terms)) for w in range(1 << P)]
        for a, pp in params:
            pw = [pp ** pc[w] * (1 - pp) ** (P - pc[w]) for w in range(1 << P)]
            pk = [a ** pc[K] * (1 - a) ** (n - pc[K]) for K in range(1 << n)]
            psi = [sum(pw[w] for w in range(1 << P) if g[w | EKs[K]]) for K in range(1 << n)]
            D = psi[:]
            for i in range(n):
                for X in range(1 << n):
                    if X >> i & 1: D[X] -= D[X ^ (1 << i)]
            L = [a ** v * sum(D[U] for U in range(1 << n) if pc[U] == v) for v in range(n + 1)]
            assert sum(L) == sum(pk[K] * psi[K] for K in range(1 << n))        # exact U-expansion
            assert L[1] == 0
            # per W: minimal repairs
            minrep = {}
            for w in range(1 << P):
                if g[w]: continue
                reps = [U for U in range(1 << n) if g[w | EKs[U]]]
                minrep[w] = [U for U in reps if not any(Y != U and Y & U == Y for Y in reps)]
            for v0 in range(1, n + 1):
                tail = sum(L[v0:])
                prB = Fr(0); mid_new = Fr(0); mid_old = Fr(0)
                for w, mr in minrep.items():
                    for K in range(1 << n):
                        inside = [U for U in mr if U & K == U]
                        if not inside: continue
                        unions = set()
                        for J in range(1, 1 << len(inside)):
                            U = 0
                            for j, m in enumerate(inside):
                                if J >> j & 1: U |= m
                            unions.add(U)
                        big = sum(1 for U in unions if pc[U] >= v0)
                        mid_old += pw[w] * pk[K] * big
                        tot = 0
                        for m in inside: tot |= m
                        if pc[tot] >= v0:
                            prB += pw[w] * pk[K]; mid_new += pw[w] * pk[K] * 2 ** v0 * comb(pc[K], v0)
                EC2 = sum(pk[K] * comb(pc[K], v0) ** 2 for K in range(1 << n))
                kappa = float(a) * n
                assert abs(tail) <= mid_new
                assert float(mid_new) <= 2 ** v0 * math.sqrt(EC2 * prB) * (1 + 1e-12)
                c_new = min((6 * max(1, kappa)) ** v0, math.exp(4 * kappa))
                if abs(tail) > c_new * math.sqrt(prB) * (1 + 1e-12): viol_new += 1
                if abs(tail) > mid_old: viol_mid += 1
                if abs(tail) > math.exp(1.5 * kappa) * math.sqrt(prB) * (1 + 1e-12): viol_rhs += 1
                if prB: maxr = max(maxr, abs(tail) / (c_new * math.sqrt(prB)))
                else: assert tail == 0
                tested += 1
    print(f"(2) n = 4: {tested} cases (400 functions x 4 parameter pairs x v_0 = 1..4): expansion identity exact; "
          f"|tail| <= E[2^v0 C(|K|, v0) 1_B'] <= 2^v0 sqrt(E C^2) sqrt(Pr B') in all; tail = 0 when Pr[B'] = 0; "
          f"violations of the final ULR' bound: {viol_new} (max ratio {maxr:.4f}); "
          f"of the original middle term: {viol_mid}; of the original e^(3 kappa/2) Pr[B']^(1/2): {viol_rhs}")

def part3():
    from math import lgamma, log, exp
    def tcrit(n, p):
        t = 2
        # log C(n, t) = sum_{i < t} log(n - i) - log t!  (lgamma(n + 1) - lgamma(n - t + 1) cancels badly for n >= 1e18)
        while sum(log(n - i) for i in range(t)) - lgamma(t + 1) + (t * (t - 1) // 2) * log(p) > -log(n): t += 1
        return t
    for pp in (0.5, 0.25):
        for e in (6, 9, 12, 18, 24):
            n = 10.0 ** e; kappa = 3 * tcrit(n, pp); out = []
            for eps in (1 / 2, 1 / 3):
                r = n ** (-eps) * kappa
                if r >= 1: out.append("ratio >= 1"); continue
                v0 = next(v for v in range(1, 400) if log(2) + 2 * log(n) + v * log(r) - log(1 - r) <= 0)
                out.append(str(v0))
            lw = 3 * log(n * (n - 1) / 2) - pp * n ** 0.5
            print(f"(3) p' = {pp}, n = 1e{e}, kappa = {kappa}: v_0 = {out[0]} (eps = 1/2), {out[1]} (eps = 1/3); "
                  f"log10 of the wide-clause term at eps = 1/2, L = N^2: {lw / log(10):.2f}")

if __name__ == "__main__":
    part1(); part2(); part3()
