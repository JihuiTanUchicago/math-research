#!/usr/bin/env python3
# Audit run 358 (second AI audit), pass 2 of proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1310 to 1319
# (proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 173 to 178).  Standard library only.
# Usage: python3 audit_routeB_r1310_1319_pass2.py [bal|mdiff|cum|all] [directory with h5.txt .. h8.txt]
#   bal   : Lemma BAL (R362): identity in exact rationals with binomial threshold laws; ORDER of the weighted tail
#           as sigma grows (closed form, exact integers), against sigma^-(v0-1) and sigma^-max(k, v0-1)
#   mdiff : Lemma MDIFF (R365): identity from the definition, bitmask Moebius transform, k = 3 correlated statistics,
#           monomials of size <= 3, signed weights; vanishing of low-order tails; negative control
#   cum   : Lemma CUM (R363) on the exact law of (edges, triangles) for m = 5..8 (files from
#           audit_routeB_r1310_1319_trihist.c), p' in {1/2, 1/3, 7/10}, uniform linear perturbation a * (number of edges):
#           cumulants against the dependency-graph bound with D = 3(m-3)+1 and A = 1 + 3|a|/(m-2);
#           largest m*theta with |phi| <= exp(-sigma^2 theta^2/4) and with the displayed log inequality
import sys, random, cmath, itertools
from fractions import Fraction as Fr
from math import comb, log, sqrt, factorial, exp

def fdiff(w, j, i=1):
    return sum((-1) ** (j - a) * comb(j, a) * w(i + a) for a in range(j + 1))

def mobius_tail(vals, n, v0):
    # vals: list indexed by bitmask over n coordinates; in-place Moebius transform; tail = sum of coefficients of size >= v0
    mu = list(vals)
    for b in range(n):
        for U in range(1 << n):
            if U >> b & 1:
                mu[U] -= mu[U ^ (1 << b)]
    return sum(mu[U] for U in range(1 << n) if bin(U).count("1") >= v0), mu

def mode_bal():
    print("bal (1): identity of Lemma BAL with binomial threshold laws, exact rationals")
    bad = 0; cases = 0
    for sizes, M, v0 in [((3, 3), 12, 4), ((2, 4), 10, 5), ((2, 2, 2), 8, 4), ((1, 2, 3), 9, 5), ((2, 2, 2), 8, 3)]:
        k = len(sizes); n = 1 + sum(sizes)
        offs = [1]
        for s in sizes: offs.append(offs[-1] + s)
        for d in (M // 2, M // 2 + 2):
            # threshold law: r_i = d + 1 - Bin(M, 1/2) restricted to r_i >= 1 (the displayed identity; r_i <= 0 is MINOR (i) of run 89)
            w = lambda r: Fr(comb(M, d + 1 - r), 2 ** M) if 0 <= d + 1 - r <= M else Fr(0)
            lhs = Fr(0)
            for r in itertools.product(*[range(1, s + 1) for s in sizes]):
                vals = []
                for U in range(1 << n):
                    ok = U & 1
                    for i in range(k):
                        if bin((U >> offs[i]) & ((1 << sizes[i]) - 1)).count("1") < r[i]: ok = 0
                    vals.append(ok)
                t, _ = mobius_tail(vals, n, v0)
                wt = Fr(1)
                for i in range(k): wt *= w(r[i])
                lhs += wt * t
            rhs = Fr(0)
            for V in itertools.product(*[range(1, s + 1) for s in sizes]):
                if 1 + sum(V) >= v0:
                    term = Fr(1)
                    for i in range(k): term *= comb(sizes[i], V[i]) * fdiff(w, V[i] - 1)
                    rhs += term
            cases += 1
            if lhs != rhs: bad += 1
    print("   cases", cases, "mismatches", bad)
    print("bal (2): order of the weighted tail (closed form, exact), classes of size mi = 6, p' = 1/2, d at the mean + z sigma")
    print("   normalised value sigma^e |tail|, e = max(k, v0 - 1) (run 89 MINOR (ii)), at M = 400, 1600, 6400, 25600; bounded = order confirmed")
    for k in (1, 2, 3, 5):
        for v0 in (3, 5):
            for zfrac in (0.0, 0.25, 1.0):
                out = []
                for M in (400, 1600, 6400, 25600):
                    sig = sqrt(M) / 2; d = M // 2 + int(round(zfrac * sig))
                    w = lambda r: Fr(comb(M, d + 1 - r), 2 ** M) if 0 <= d + 1 - r <= M else Fr(0)
                    D = [fdiff(w, j) for j in range(6)]
                    G = [Fr(0)] + [comb(6, s) * D[s - 1] for s in range(1, 7)]   # generating polynomial of one class
                    P = [Fr(1)]
                    for _ in range(k):
                        Q = [Fr(0)] * (len(P) + 6)
                        for i, x in enumerate(P):
                            for s2 in range(1, 7): Q[i + s2] += x * G[s2]
                        P = Q
                    tot = sum(P[i] for i in range(len(P)) if 1 + i >= v0)
                    out.append(sig ** max(k, v0 - 1) * abs(float(tot)))
                print("   k=%d v0=%d z=%.2f e=%d | %s" % (k, v0, zfrac, max(k, v0 - 1), "  ".join("%.4g" % x for x in out)))

def mode_mdiff():
    print("mdiff: Lemma MDIFF (R365), k = 3 correlated statistics, monomials of size <= 3, |K| = 6")
    rng = random.Random(358)
    n = 6; bad = 0; lowbad = 0; ctrl = 0; cases = 0
    for trial in range(10):
        stats = []
        for i in range(3):
            mons = [sum(1 << b for b in rng.sample(range(n), rng.randint(1, 3))) for _ in range(rng.randint(2, 4))]
            stats.append(mons)
        stats[2] = stats[2] + stats[0][:1]          # shared monomial: correlated statistics
        Phi = [[sum(1 for mo in mons if U & mo == mo) for U in range(1 << n)] for mons in stats]
        R = [max(P) + 1 for P in Phi]
        w = {r: rng.randint(-5, 5) for r in itertools.product(*[range(1, Ri + 1) for Ri in R])}
        for v0 in (3, 5, 7):
            lhs = 0
            for r, wr in w.items():
                if wr:
                    vals = [int(all(Phi[i][U] >= r[i] for i in range(3))) for U in range(1 << n)]
                    lhs += wr * mobius_tail(vals, n, v0)[0]
            rhs = 0; rhs_wrong = 0
            for j in itertools.product(*[range(Ri) for Ri in R]):
                # (Delta_1^j1 Delta_2^j2 Delta_3^j3 w)(1,1,1); w = 0 outside the box is NOT assumed: only indices inside are needed
                dw = 0
                for a in itertools.product(*[range(ji + 1) for ji in j]):
                    idx = tuple(1 + ai for ai in a)
                    if all(idx[i] <= R[i] for i in range(3)):
                        sgn = (-1) ** sum(j[i] - a[i] for i in range(3))
                        c = 1
                        for i in range(3): c *= comb(j[i], a[i])
                        dw += sgn * c * w[idx]
                    else:
                        dw = None; break
                if dw is None: continue      # j_i + 1 > R_i > max Phi_i: C(Phi_i, j_i + 1) = 0 identically
                vals = [comb(Phi[0][U], j[0] + 1) * comb(Phi[1][U], j[1] + 1) * comb(Phi[2][U], j[2] + 1) for U in range(1 << n)]
                t = mobius_tail(vals, n, v0)[0]
                if 3 * (sum(j) + 3) < v0 and t != 0: lowbad += 1
                rhs += dw * t
                rhs_wrong += dw * mobius_tail([comb(Phi[0][U], j[0]) * comb(Phi[1][U], j[1] + 1) * comb(Phi[2][U], j[2] + 1) for U in range(1 << n)], n, v0)[0]
            cases += 1
            if lhs != rhs: bad += 1
            if lhs != rhs_wrong: ctrl += 1
    print("   cases", cases, "mismatches", bad, "nonzero low-order tails", lowbad, "| control (C(Phi_1, j_1) instead of C(Phi_1, j_1 + 1)) differs in", ctrl)

def mode_cum(d):
    print("cum: Lemma CUM (R363), exact law of (edges, triangles) on m vertices")
    for m in (5, 6, 7, 8):
        try:
            rows = [tuple(map(int, l.split())) for l in open("%s/h%d.txt" % (d, m))]
        except OSError:
            print("   m =", m, ": histogram file missing, skipped"); continue
        ne = comb(m, 2); N = comb(m, 3); D = 3 * (m - 3) + 1
        for p in (Fr(1, 2), Fr(1, 3), Fr(7, 10)):
            for a in (Fr(0), Fr(1), -Fr(m - 2) * p * p / 2):
                A = 1 + 3 * abs(a) / (m - 2)
                dist = {}
                for e, t, c in rows:
                    z = t + a * e
                    dist[z] = dist.get(z, 0) + c * p ** e * (1 - p) ** (ne - e)
                assert sum(dist.values()) == 1
                rmax = 8
                mom = [sum(pr * z ** r for z, pr in dist.items()) for r in range(rmax + 1)]
                kap = [None] * (rmax + 1)
                for r in range(1, rmax + 1):
                    kap[r] = mom[r] - sum(comb(r - 1, i - 1) * kap[i] * mom[r - i] for i in range(1, r))
                worst = max(float(abs(kap[r]) / (2 ** (r - 1) * Fr(r) ** (r - 2) * N * D ** (r - 1) * A ** r)) for r in range(2, rmax + 1))
                var = float(kap[2]); mean = float(kap[1])
                zs = [(float(z), float(pr)) for z, pr in dist.items()]
                # scan theta upward; continuous branch of the logarithm
                c1 = c2 = None; prev = 0.0; step = 0.002 / m; th = 0.0
                while th < 3.2 / m and (c1 is None or c2 is None):
                    th += step
                    phi = sum(pr * cmath.exp(1j * th * (z - mean)) for z, pr in zs)
                    if c1 is None and abs(phi) > exp(-var * th * th / 4): c1 = th * m
                    if c2 is None:
                        if abs(phi) < 1e-12: c2 = th * m
                        else:
                            ph = cmath.phase(phi)
                            while ph - prev > 3.14159: ph -= 6.283185307179586
                            while ph - prev < -3.14159: ph += 6.283185307179586
                            prev = ph
                            if abs(complex(log(abs(phi)), ph) + var * th * th / 2) > var * th * th / 4: c2 = th * m
                print("   m=%d p'=%-5s a=%-8s Var/m^4=%.4f  max_r<=8 |kappa_r|/bound=%.3g  m*theta*: modulus %s, log form %s"
                      % (m, p, a, var / m ** 4, worst, "%.3f" % c1 if c1 else ">3.2", "%.3f" % c2 if c2 else ">3.2"))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    d = sys.argv[2] if len(sys.argv) > 2 else "."
    if mode in ("bal", "all"): mode_bal()
    if mode in ("mdiff", "all"): mode_mdiff()
    if mode in ("cum", "all"): mode_cum(d)
