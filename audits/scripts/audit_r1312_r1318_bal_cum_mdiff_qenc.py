#!/usr/bin/env python3
# Audit run 89 (second AI audit), proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 172 to 178 (rounds 1312 to 1318).
# Standard library only.  Usage: python3 audit_r1312_r1318_bal_cum_mdiff_qenc.py [bal|mdiff|cum|qenc|all]
#   bal   : Lemma BAL (R362) identity, exact, for k = 2, 3 classes; and the extra terms when a threshold can be <= 0
#   mdiff : Lemma MDIFF (R365) identity, exact, k = 2 and k = 3, monomials of size <= 3, independent implementation
#   cum   : Lemma CUM (R363): exact cumulants of the triangle count of G(m, 1/2), m = 4, 5, 6, with and without a linear
#           perturbation, against the dependency-graph bound; the redistribution Y_tau = 1_tau + sum_{e in tau} a_e X_e/(m-2);
#           exact characteristic function and the largest m * theta for which the displayed inequality holds
#   qenc  : Lemma QENC (R367): the arithmetic of the two terms of ENC' for explicit n; size of the 'n^(o(1))' factor
import sys, itertools, random, cmath
from fractions import Fraction as Fr
from math import comb, log, exp, sqrt, ceil, pi, factorial

def subsets(K):
    K = sorted(K)
    return [frozenset(U) for j in range(len(K) + 1) for U in itertools.combinations(K, j)]

def mobius(F, subs):
    # F: dict frozenset -> number; returns dict of Moebius coefficients (sum over V inside U of (-1)^(|U|-|V|) F(V))
    mu = {}
    for U in subs:
        s = 0
        for V in subsets(U):
            s += (-1) ** (len(U) - len(V)) * F[V]
        mu[U] = s
    return mu

def tail(F, subs, v0):
    mu = mobius(F, subs)
    return sum(mu[U] for U in subs if len(U) >= v0)

def fdiff(w, j, i=0):
    # (Delta^j w) at index i of the list w (w[0] is w_1)
    return sum((-1) ** (j - a) * comb(j, a) * w[i + a] for a in range(j + 1))

def mode_bal():
    print("bal: Lemma BAL (R362), exact identity")
    rng = random.Random(89)
    for sizes in [(3, 3), (2, 4), (2, 2, 2), (1, 2, 3)]:
        k = len(sizes)
        cls = []; nxt = 1
        for m in sizes:
            cls.append(list(range(nxt, nxt + m))); nxt += m
        K = list(range(nxt)); subs = subsets(K)
        ok = True
        for trial in range(3):
            w = [[rng.randint(-9, 9) for _ in range(m + 1)] for m in sizes]   # w^(i)_r, r = 1 .. m_i + 1
            for v0 in range(2, nxt + 1):
                lhs = 0
                for r in itertools.product(*[range(1, m + 2) for m in sizes]):
                    wt = 1
                    for i in range(k): wt *= w[i][r[i] - 1]
                    if wt == 0: continue
                    F = {U: int(0 in U and all(len(U & frozenset(cls[i])) >= r[i] for i in range(k))) for U in subs}
                    lhs += wt * tail(F, subs, v0)
                rhs = 0
                for sz in itertools.product(*[range(1, m + 1) for m in sizes]):
                    if 1 + sum(sz) < v0: continue
                    term = 1
                    for i in range(k):
                        term *= comb(sizes[i], sz[i]) * fdiff(w[i], sz[i] - 1)
                    rhs += term
                ok &= (lhs == rhs)
        print("   classes %s: identity for all v0, 3 random integer weight families: %s" % (str(sizes), ok))
    # thresholds that may already be satisfied (r_i <= 0 with weight W0_i): the identity acquires terms with V_i empty
    sizes = (2, 3); cls = [[1, 2], [3, 4, 5]]; K = list(range(6)); subs = subsets(K)
    w = [[rng.randint(1, 9) for _ in range(m + 1)] for m in sizes]; W0 = [rng.randint(1, 9), rng.randint(1, 9)]
    okold = True; oknew = True
    for v0 in range(2, 7):
        lhs = 0
        for r in itertools.product(range(0, 4), range(0, 5)):
            wt = (W0[0] if r[0] == 0 else w[0][r[0] - 1]) * (W0[1] if r[1] == 0 else w[1][r[1] - 1])
            F = {U: int(0 in U and all(len(U & frozenset(cls[i])) >= r[i] for i in range(2))) for U in subs}
            lhs += wt * tail(F, subs, v0)
        old = 0; new = 0
        for sz in itertools.product(range(0, 3), range(0, 4)):
            if 1 + sum(sz) < v0: continue
            term = 1
            for i in range(2):
                term *= W0[i] if sz[i] == 0 else comb(sizes[i], sz[i]) * fdiff(w[i], sz[i] - 1)
            new += term
            if min(sz) >= 1: old += term
        okold &= (lhs == old); oknew &= (lhs == new)
    print("   with mass W0_i on r_i <= 0: stated formula (V_i nonempty only) holds: %s; with the terms V_i = empty, weight W0_i: %s"
          % (okold, oknew))

def mode_mdiff():
    print("mdiff: Lemma MDIFF (R365), exact identity, independent implementation")
    rng = random.Random(8901)
    for (k, t, nK, trials) in [(2, 3, 6, 6), (3, 2, 6, 4), (2, 2, 7, 6)]:
        K = list(range(nK)); subs = subsets(K)
        ok = True; low = 0; nlow = 0
        for trial in range(trials):
            Phi = []
            for i in range(k):
                mons = [(frozenset(rng.sample(K, rng.randint(1, t))), rng.randint(1, 2)) for _ in range(rng.randint(1, 3))]
                Phi.append({U: sum(c for (T, c) in mons if T <= U) for U in subs})
            R = [max(P.values()) + 1 for P in Phi]
            w = {r: rng.randint(-5, 5) for r in itertools.product(*[range(1, Ri + 1) for Ri in R])}
            v0 = rng.randint(5, 7) if nK == 7 else rng.randint(3, nK)
            lhs = 0
            for r, wt in w.items():
                if wt == 0: continue
                lhs += wt * tail({U: int(all(Phi[i][U] >= r[i] for i in range(k))) for U in subs}, subs, v0)
            rhs = 0
            for j in itertools.product(*[range(Ri) for Ri in R]):
                d = 0
                for a in itertools.product(*[range(ji + 1) for ji in j]):
                    sgn = 1
                    for i in range(k): sgn *= (-1) ** (j[i] - a[i]) * comb(j[i], a[i])
                    d += sgn * w[tuple(1 + ai for ai in a)]
                G = {}
                for U in subs:
                    g = 1
                    for i in range(k): g *= comb(Phi[i][U], j[i] + 1)
                    G[U] = g
                tj = tail(G, subs, v0)
                if t * (sum(j) + k) < v0:
                    nlow += 1
                    if tj != 0: low += 1
                rhs += d * tj
            ok &= (lhs == rhs)
        print("   k = %d, monomials of size <= %d with coefficients 1 or 2, |K| = %d, %d instances: identity %s; low-order tails tested %d, nonzero %d"
              % (k, t, nK, trials, ok, nlow, low))

def tri_dist(m, a=None):
    # exact distribution (dict value -> count over 2^C(m,2) graphs) of T + sum_e a_e X_e, p' = 1/2
    pairs = list(itertools.combinations(range(m), 2)); idx = {e: i for i, e in enumerate(pairs)}
    tris = [(1 << idx[(x, y)]) | (1 << idx[(x, z)]) | (1 << idx[(y, z)]) for (x, y, z) in itertools.combinations(range(m), 3)]
    E = len(pairs); dist = {}
    for g in range(1 << E):
        v = 0
        for tm in tris:
            if g & tm == tm: v += 1
        if a is not None:
            h = g; i = 0
            while h:
                if h & 1: v += a[i]
                h >>= 1; i += 1
        dist[v] = dist.get(v, 0) + 1
    return dist, E

def cumulants(dist, total, rmax):
    mom = [Fr(sum(c * v ** r for v, c in dist.items()), total) for r in range(rmax + 1)]
    kap = [Fr(0)] * (rmax + 1)
    for r in range(1, rmax + 1):
        kap[r] = mom[r] - sum(comb(r - 1, i - 1) * kap[i] * mom[r - i] for i in range(1, r))
    return kap

def mode_cum():
    print("cum: Lemma CUM (R363)")
    rng = random.Random(1314)
    for m in (4, 5, 6):
        Nt = comb(m, 3); D = 3 * (m - 3)
        for amax in (0, 3):
            a = None if amax == 0 else [rng.randint(0, amax) for _ in range(comb(m, 2))]
            dist, E = tri_dist(m, a)
            kap = cumulants(dist, 1 << E, 8)
            A1 = 1 + Fr(3 * amax, m - 2)            # redistribution: |Y_tau| <= 1 + 3 a_max / (m - 2)
            row = []
            okb = True
            for r in range(2, 9):
                bound = 2 ** (r - 1) * r ** (r - 2) * Nt * (D + 1) ** (r - 1) * A1 ** r
                okb &= (abs(kap[r]) <= bound)
                row.append("%d: %.3g / %.3g" % (r, float(abs(kap[r])), float(bound)))
            lin = Fr(1, 4) * sum(((m - 2) * Fr(1, 4) + (0 if a is None else ae)) ** 2 for ae in (a or [0] * comb(m, 2)))
            print("   m = %d, a_max = %d: |kappa_r| / bound 2^(r-1) r^(r-2) N (D+1)^(r-1) A^r with A = %s: %s; all hold: %s"
                  % (m, amax, str(A1), "; ".join(row), okb))
            print("      Var = %.4f >= first-order projection p'q' sum_e ((m-2) p'^2 + a_e)^2 = %.4f: %s"
                  % (float(kap[2]), float(lin), kap[2] >= lin))
            # exact characteristic function along a grid, continuous logarithm
            total = float(1 << E); mean = float(kap[1]); var = float(kap[2])
            last_ok = 0.0; prev = 0.0; viol = None
            steps = 4000; thmax = 3.0 / m
            for sidx in range(1, steps + 1):
                th = thmax * sidx / steps
                phi = sum(c * cmath.exp(1j * th * v) for v, c in dist.items()) / total
                if abs(phi) < 1e-300: viol = th; break
                arg = cmath.phase(phi)
                # unwrap relative to previous value
                while arg - prev > pi: arg -= 2 * pi
                while arg - prev < -pi: arg += 2 * pi
                prev = arg
                lg = complex(log(abs(phi)), arg)
                dev = abs(lg - 1j * th * mean + var * th * th / 2)
                if dev <= var * th * th / 4: last_ok = th
                else: viol = th; break
            print("      displayed inequality holds for m * theta up to %.3f%s" % (m * last_ok, "" if viol else " (whole grid, m theta <= 3)"))

def mode_qenc():
    print("qenc: Lemma QENC (R367), arithmetic of the two terms of ENC' (natural logarithms / log n = exponents of n)")
    for lg10 in (6, 12, 30, 100, 1000, 10 ** 5):
        ln = lg10 * log(10.0)                      # log n
        kappa = 2 * ln / log(2.0)                  # kappa = 2 log2 n
        for (name, s, logL) in [("s = (log n)^2, L = n^(log log n)", ln ** 2, ln * log(ln)),
                                ("s = 8, L = n^5", 8.0, 5 * ln)]:
            delta = log(exp(1) * s * kappa) / ln
            if delta >= 1:
                print("   n = 1e%d, %s: e s a >= 1, bound void" % (lg10, name)); continue
            j0 = ceil(logL / ((1 - delta) * ln)) + 4
            first = (logL - j0 * (1 - delta) * ln) / ln          # exponent of n of L (e s a)^(j0)
            for v0 in (3, 5):
                b = comb(j0 - 1, 2); k = v0 * b; q = s * (s - 1) / 2
                logcount = k * ((k + 1) * log(2.0) + k * log(q + 1))        # rho = 1
                second = (logcount + v0 * log(kappa)) / ln - v0           # exponent of n of the second term
                print("   n = 1e%d, %s, v0 = %d: delta = %.3f, j0 = %d, first term n^(%.2f), encoding count n^(%.3g), second term n^(%.3g)"
                      % (lg10, name, v0, delta, j0, first, logcount / ln, second))
    print("   the factor exp(O(v0^2 j0^4 log s)) is n^(o(1)) only asymptotically; (log log n)^5 / log n at n = 1e6, 1e30, 1e1000:",
          ", ".join("%.3g" % (log(l) ** 5 / l) for l in (6 * log(10.0), 30 * log(10.0), 1000 * log(10.0))))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("bal", "all"): mode_bal()
    if mode in ("mdiff", "all"): mode_mdiff()
    if mode in ("cum", "all"): mode_cum()
    if mode in ("qenc", "all"): mode_qenc()
