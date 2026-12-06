#!/usr/bin/env python3
"""Audit run 77: MILESTONE_B_FILTERS_CLAUDE.md Sections 87 to 93 (R297 to R300).
Modes: dpc | dm | noc | tilt | edge | pred | deg | sdnf      (python3 standard library only)
Reusable: graphs on n vertices as bitmasks over pairs; dm_shift(F, n, k, p) exact Fractions."""
import sys, itertools, random, math
from fractions import Fraction as Fr
from math import comb, lgamma, log, exp, sqrt, ceil

def pairs(n): return list(itertools.combinations(range(n), 2))

def mode_dpc():
    # Lemma DPC (a), (b), (c): exhaustive over graphs on n = 5 vertices, random DNFs.
    n, k = 5, 3; P = pairs(n); N = len(P); idx = {e: i for i, e in enumerate(P)}
    Ks = [sum(1 << idx[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
    def vcount(F): return len({v for i in range(N) if F >> i & 1 for v in P[i]})
    def q(F):
        v = vcount(F); return math.prod(range(k - v + 1, k + 1)) / math.prod(range(n - v + 1, n + 1)) if v <= k else 0.0
    rnd = random.Random(1); worst_a = worst_b = worst_c = -1e9; ntest = 0
    for trial in range(60):
        p = rnd.choice([0.3, 0.5, 0.7]); w = rnd.choice([2, 3]); S = rnd.choice([2, 3, 5])
        T = [sum(1 << i for i in rnd.sample(range(N), rnd.randint(1, w))) for _ in range(S)]
        wt = [p ** bin(x).count('1') * (1 - p) ** (N - bin(x).count('1')) for x in range(1 << N)]
        D = [any(x & t == t for t in T) for x in range(1 << N)]
        def r(t, F): return sum(wt[x] for x in range(1 << N) if not D[x] and x & (t & ~F) == (t & ~F))
        def subsets(m):
            s = m
            while s: yield s; s = (s - 1) & m
        lhs = sum(wt[x] * (sum(D[x | K] for K in Ks) / len(Ks) - D[x]) for x in range(1 << N))
        rhs = sum(q(F) * r(t, F) for t in T for F in subsets(t))
        worst_a = max(worst_a, lhs - rhs)
        # (b): singleton sum against q2 * M * dE D / dp
        q2 = k * (k - 1) / (n * (n - 1)); sing = sum(q(1 << i) * r(t, 1 << i) for t in T for i in range(N) if t >> i & 1)
        M = 0.0; piv = 0.0
        for i in range(N):
            num = den = 0.0
            for x in range(1 << N):
                if D[x]: continue
                Ne = sum(1 for t in T if t >> i & 1 and x & (t & ~(1 << i)) == t & ~(1 << i))
                if Ne: num += wt[x] * Ne; den += wt[x]
            if den > 0: M = max(M, num / den)
            piv += sum(wt[x] for x in range(1 << N) if not (x >> i & 1) and D[x | 1 << i] != D[x]) / (1 - p)
        worst_b = max(worst_b, sing - q2 * M * piv)
        # (c): peeling
        for t in T:
            for F in subsets(t):
                if bin(F).count('1') < 2: continue
                for i in range(N):
                    if not F >> i & 1: continue
                    G = F & ~(1 << i)
                    bound = p ** (-bin(G).count('1')) * r(t, 1 << i) + sum(r(t2, F2) for t2 in T for F2 in subsets(G & t2))
                    worst_c = max(worst_c, r(t, F) - bound); ntest += 1
    print("dpc: 60 random DNFs on 5 vertices; max(lhs - rhs): (a) %.3e (b) %.3e (c) %.3e over %d triples; all must be <= 0"
          % (worst_a, worst_b, worst_c, ntest))

def matched(n, k, p):
    N = comb(n, 2); a = comb(k, 2); pp = (N * p - a) / (N - a); return N, a, pp, p - pp

def tri_shift(n, k, p):
    N, a, pp, d = matched(n, k, p)
    EY = comb(k, 3) + comb(k, 2) * (n - k) * pp ** 2 + (k * comb(n - k, 2) + comb(n - k, 3)) * pp ** 3
    return EY - comb(n, 3) * p ** 3

def cherry_shift(n, k, p):
    N, a, pp, d = matched(n, k, p)
    EY = 3 * comb(k, 3) + k * (k - 1) * (n - k) * pp + k * comb(n - k, 2) * pp ** 2 + (n - k) * comb(n - 1, 2) * pp ** 2
    return EY - 3 * comb(n, 3) * p ** 2

def mode_dm():
    p = Fr(11, 20)
    print("dm: exact E[S_F(Y)|p] - E[S_F(X)|p], p = 11/20; Proposition DM claims O(k^3 n^(v-3)) = O(k^3) for v = 3")
    for n in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
        for k in (20, 40, 80):
            N, a, pp, d = matched(n, k, p)
            assert a + (N - a) * pp == N * p
            t = tri_shift(n, k, p); c = cherry_shift(n, k, p)
            print("  n=%-8d k=%-3d triangles: shift/k^3 = %.4f   cherries: shift/k^3 = %.4f   (allowance scale tau*Delta*n: %d * tau*Delta)"
                  % (n, k, float(t) / k ** 3, float(c) / k ** 3, n))

def mode_noc():
    # m = triangle count (multilinear, so NOC (a)-(c) apply verbatim): second-order term against the exact shift.
    p = Fr(11, 20)
    print("noc: m = triangle count; exact shift = second order (cherry pairs, J = p) + third order (triangle triples)")
    for n in (10 ** 3, 10 ** 5):
        for k in (20, 40, 80):
            N, a, pp, d = matched(n, k, p)
            q2 = Fr(k * (k - 1), n * (n - 1)); q3 = q2 * Fr(k - 2, n - 2)
            Ecc = (1 - p) ** 2 * q3 - 2 * (1 - p) * d * (q2 - q3) + d * d * (1 - 2 * q2 + q3)
            second = Fr(1, 2) * 6 * comb(n, 3) * p * Ecc           # (1/2) E_K c^T J(0) c
            Eccc = (1 - p) ** 3 * q3 + 3 * (q2 - q3) * (1 - p) * d * d - (1 - 3 * q2 + 2 * q3) * d ** 3
            third = comb(n, 3) * Eccc                               # R_3 (exact, the expansion stops at order 3)
            exact = tri_shift(n, k, p)
            assert second + third == exact
            print("  n=%-7d k=%-3d second = %10.2f   third (R_3) = %10.2f   exact = %10.2f   R_3/second = %.3f"
                  % (n, k, float(second), float(third), float(exact), float(third / second)))

def mode_tilt():
    # Count-matched coupling of Section 93 remark (ii): X' = W + (B uniformly random absent pairs), B = |E(K) - W|.
    # Is X' uniform given its number of edges (as RDOM requires: X' ~ G(n, .) is pair-exchangeable)?  Exact, p' = 1/2.
    for n, k in ((5, 3), (5, 4), (6, 3)) if len(sys.argv) < 3 else ((int(sys.argv[2]), int(sys.argv[3])),):
        P = pairs(n); N = len(P); idx = {e: i for i, e in enumerate(P)}
        Ks = [sum(1 << idx[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
        full = (1 << N) - 1; law = {}
        L = 1
        for m in range(1, N + 1):
            for b in range(0, comb(k, 2) + 1): L = math.lcm(L, comb(m, b)) if b <= m else L
        for W in range(1 << N):
            absent = [i for i in range(N) if not W >> i & 1]
            for K in Ks:
                B = bin(K & ~W).count('1')
                wgt = L // comb(len(absent), B)
                for Z in itertools.combinations(absent, B):
                    x = W | sum(1 << i for i in Z); law[x] = law.get(x, 0) + wgt
        byM = {}
        for x, v in law.items(): byM.setdefault(bin(x).count('1'), []).append(v)
        worst = max((max(v) / min(v), M) for M, v in byM.items() if len(v) == comb(N, M))
        missing = [M for M, v in byM.items() if len(v) != comb(N, M)]
        # total-variation distance to the pair-exchangeable law with the same edge-count distribution
        tot = sum(law.values()); tv = 0
        for M, v in byM.items():
            avg = Fr(sum(v), comb(N, M)); tv += sum(abs(Fr(y) - avg) for y in v) + avg * (comb(N, M) - len(v))
        print("tilt: n=%d k=%d: max over edge counts M of (max prob / min prob among graphs with M edges) = %.4f at M = %d; "
              "edge counts with unreachable graphs: %s; TV to exchangeable law = %.5f" % (n, k, worst[0], worst[1], missing, float(tv / (2 * tot))))

def logpmf(n, j, p):
    if j < 0 or j > n: return -1e300
    return lgamma(n + 1) - lgamma(j + 1) - lgamma(n - j + 1) + j * log(p) + (n - j) * log(1 - p)

def mode_edge():
    # (SPR) as displayed, with Z independent of K: defect of m = [e >= theta] at one density, tau = 1, Delta = 0.1.
    p, Delta, tau = 0.55, 0.1, 1.0
    for n, k in ((100, 21), (200, 23), (400, 26)):
        N = comb(n, 2); a = comb(k, 2); pp = (N * p - a) / (N - a); delta = tau * Delta / N
        r = (p + delta - pp) / (1 - pp)
        sd = sqrt((N - a) * pp * (1 - pp)); mu = (N - a) * pp
        pj = [exp(logpmf(a, j, pp)) for j in range(a + 1)]
        best = 0.0
        for theta in (int(N * p), int(N * p + sd)):
            tot = 0.0
            for eo in range(int(mu - 6 * sd), int(mu + 6 * sd) + 1):
                po = exp(logpmf(N - a, eo, pp))
                if po < 1e-14: continue
                for j in range(a + 1):
                    if pj[j] < 1e-12: continue
                    eW = eo + j; need = theta - eW            # need added pairs >= need
                    if need <= 0 or need > a - j: continue     # m(Y) = 1 iff a - j >= need
                    M = N - eW; lam = [exp(logpmf(M, z, r)) for z in range(need)]
                    tot += po * pj[j] * sum(lam)               # m(X') = 0 iff |Z - W| < need
            best = max(best, tot)
        print("edge: n=%d k=%d: defect Pr[m(W+E(K))=1, m(W+Z)=0] = %.3e, N * defect = %.1f (target tau = 1); k n / N-scale check: defect * n / k = %.3f"
              % (n, k, best, N * best, best * n / k))

def mode_pred():
    Delta = 0.1; p = 0.55
    for n in (10 ** 3, 10 ** 5):
        k = ceil(2 * log(n) / log(1 / 0.6)) + 2; sigma = sqrt(n * p * (1 - p)); z = sqrt(2 * log(n))
        base = (1 - p) ** 2 * k ** 3 * z / (Delta * sigma)
        print("pred: n=%d k=%d: (1-p)^2 k^3 z/(2 Delta sigma) = %.0f ; with 4 in place of 2: %.0f  (text: predicted 1680-3160)" % (n, k, base / 2, base / 4))

def tail_ge(n, th, p):
    # Pr[Bin(n, p) >= th], summed from the mode side for accuracy
    th = max(th, 0)
    if th > n: return 0.0
    s = 0.0; j = th
    while j <= n:
        t = exp(logpmf(n, j, p)); s += t
        if t < 1e-22 * (s + 1e-300) and j > n * p: break
        j += 1
    return s

def mode_deg():
    # One density, ANY coupling (marginal form): defect >= E m(Y_p) - E m(X_(p+delta)).  S = #{v : deg v >= theta};
    # E S is exact (marginal degrees are binomial).  Lemma MM (a): max_s advantage of [S >= s] >= (E_Y S - E_X' S) / n.
    # Also: the number dN = delta N of extra random pairs that makes the mean shift <= 0 at that theta (bisection).
    p, Delta, tau = 0.55, 0.1, 1.0
    print("deg: exact E S(Y_p) - E S(X_(p+delta)), delta = tau Delta / N, tau = 1; lower bound N * shift / n for the one-density advantage")
    for n in (1000, 10000, 100000):
        k = ceil(2 * log(n) / log(1 / 0.6)) + 2
        N = comb(n, 2); a = comb(k, 2); pp = (N * p - a) / (N - a)
        sigma = sqrt(n * p * (1 - p)); best = (0, 0, 0)
        def shift(th, dN):
            EX = n * tail_ge(n - 1, th, p + dN / N)
            EY = k * tail_ge(n - k, th - (k - 1), pp) + (n - k) * tail_ge(n - 1, th, pp)
            return EY - EX
        out = []
        for z in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0):
            th = int(round((n - 1) * p + z * sigma)); sh = shift(th, tau * Delta)
            lo, hi = 0.0, 1e5
            for _ in range(50):
                mid = (lo + hi) / 2
                if shift(th, mid) > 0: lo = mid
                else: hi = mid
            out.append("z=%.1f: dN*=%.1f" % (z, hi)); best = max(best, (sh, z, hi))
        sh, z, dn = best
        print("  n=%-7d k=%-3d best z=%.1f: shift = %.5f, shift * n / k^3 = %.4f, N * shift / n = %.1f (k^3 = %d); k^3/sqrt(n) = %.0f"
              % (n, k, z, sh, sh * n / k ** 3, N * sh / n, k ** 3, k ** 3 / sqrt(n)))
        print("      extra pairs dN* absorbing the mean shift: " + ", ".join(out))

def mode_sdnf():
    # Lemma SDNF (R301, Section 95): binomial planting (vertex in K with prob kap), p - p' = (1 - p') kap^2.
    # Exhaustive over graphs W and vertex sets K on n = 5 vertices; random monotone DNFs.
    n = 5; P = pairs(n); N = len(P); idx = {e: i for i, e in enumerate(P)}
    rnd = random.Random(7); worst = -1e9; worst_h = -1e9; tight = 0.0
    def subsets(m):
        s = m
        while s: yield s; s = (s - 1) & m
    def vcount(F): return len({v for i in range(N) if F >> i & 1 for v in P[i]})
    for trial in range(80):
        kap = rnd.choice([0.3, 0.5, 0.8]); pp = rnd.choice([0.3, 0.5, 0.7]); q2 = kap * kap; p = pp + (1 - pp) * q2
        w = rnd.choice([2, 3, 4]); S = rnd.choice([1, 2, 4, 6])
        T = [sum(1 << i for i in rnd.sample(range(N), rnd.randint(1, w))) for _ in range(S)]
        D = [any(x & t == t for t in T) for x in range(1 << N)]
        def wt(x, pr): c = bin(x).count('1'); return pr ** c * (1 - pr) ** (N - c)
        Ks = []
        for K in range(1 << n):
            EK = sum(1 << idx[(u, v)] for (u, v) in P if K >> u & 1 and K >> v & 1)
            c = bin(K).count('1'); Ks.append((EK, kap ** c * (1 - kap) ** (n - c)))
        PY = sum(wt(W, pp) * pk for W in range(1 << N) for EK, pk in Ks if D[W | EK])
        PX = sum(wt(x, p) for x in range(1 << N) if D[x])
        rhs = 0.0
        for t in T:
            for F in subsets(t):
                if bin(F).count('1') >= 2:
                    rhs += kap ** vcount(F) * sum(wt(W, pp) for W in range(1 << N) if not D[W] and W & (t & ~F) == t & ~F)
        worst = max(worst, PY - PX - rhs); tight = max(tight, PY - PX)
        # Harris step, for each W with D(W) = 0
        for W in range(0, 1 << N, 7):
            if D[W]: continue
            C1 = [i for i in range(N) if not W >> i & 1 and D[W | 1 << i]]
            cm = sum(1 << i for i in C1)
            worst_h = max(worst_h, (1 - q2) ** len(C1) - sum(pk for EK, pk in Ks if not EK & cm))
    print("sdnf: 80 random DNFs on 5 vertices: max(lhs - rhs) = %.3e (must be <= 0); max Harris violation = %.3e (must be <= 0); "
          "largest lhs seen = %.4f (the defect at delta = 0 can be positive)" % (worst, worst_h, tight))

if __name__ == "__main__":
    {"dpc": mode_dpc, "dm": mode_dm, "noc": mode_noc, "tilt": mode_tilt, "edge": mode_edge, "pred": mode_pred, "deg": mode_deg, "sdnf": mode_sdnf}[sys.argv[1]]()
