#!/usr/bin/env python3
"""Audit pass 24 (run 195): rounds 1295 to 1304 of proofs/STATUS_ROUTE_B_CLAUDE.md
(Sections 155 to 164 of proofs/MILESTONE_B_FILTERS_CLAUDE.md).  Standard library only, exact arithmetic.

modes
  subc     DEG-EDGE (c), per (K, pattern): Tail_{v0} of U -> Pr[c + Phi_S(U) + Bin(M,p') >= thr] equals
           sum_j (Delta^j w)_1 T_{j+1}, T_q = number of q-sets of absent S-pairs inside E(K) spanning >= v0 vertices.
  muq      mu_q(S) against |S| a^2: untruncated ratio for S = all pairs (grows like a moment of |K|), and the
           truncated bound mu_q^{(L)}(S) <= |S| a^2 C(C(L,2)-1, q-1) / q on small n by full enumeration of K.
  e2e      DEG-EDGE (c) end to end (expectation over K and over the pairs inside K, truncated at 6 resp. 4+4 vertices
           of K in the support of S) for S = clique on s vertices and S = complete bipartite s x s, p' = 1/2.
  bindiff  BIN-DIFF (R356) for every j <= sigma^2/4 at M = 6400, 10000 (p' = 1/2, 1/3) and M = 40000 (p' = 1/2).
"""
import sys, math, random
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
from functools import lru_cache

@lru_cache(maxsize=None)
def cbig(M, x):
    return comb(M, x) if 0 <= x <= M else 0

def tail(F, k, v0):
    """sum of Moebius coefficients of F (list indexed by subset mask of [k]) over sets of size >= v0"""
    m = list(F)
    for i in range(k):
        b = 1 << i
        for U in range(1 << k):
            if U & b:
                m[U] -= m[U ^ b]
    return sum(m[U] for U in range(1 << k) if bin(U).count("1") >= v0)

def binpmf(M, p, x):
    if x < 0 or x > M: return Fr(0)
    return comb(M, x) * p**x * (1 - p)**(M - x)

def mode_subc():
    rnd = random.Random(1304)
    bad = 0; tests = 0; nonzero = 0; lowzero = 0
    for it in range(400):
        k = rnd.choice([4, 5, 6]); v0 = rnd.choice([3, 4, 5, 6])
        if v0 > k: v0 = k
        pairs = list(combinations(range(k), 2))
        SK = [e for e in pairs if rnd.random() < rnd.choice([0.4, 0.7, 1.0])]
        absent = [e for e in SK if rnd.random() < 0.6]
        c = len(SK) - len(absent)
        M = rnd.randint(5, 40); p = Fr(rnd.randint(1, 4), 5)
        thr = c + rnd.randint(0, M + len(absent))
        def Phi(U): return sum(1 for (x, y) in absent if U >> x & 1 and U >> y & 1)
        def surv(t): return sum(binpmf(M, p, b) for b in range(max(t, 0), M + 1))
        F = [surv(thr - c - Phi(U)) for U in range(1 << k)]
        lhs = tail(F, k, v0)
        R = len(absent) + 1
        w = [binpmf(M, p, thr - c - r) for r in range(1, R + 2)]
        rhs = Fr(0)
        for j in range(0, len(absent)):
            dj = sum((-1)**(j - i) * comb(j, i) * w[i] for i in range(j + 1))
            T = 0
            for Q in combinations(absent, j + 1):
                if len(set(v for e in Q for v in e)) >= v0: T += 1
            if T and j < (v0 + 1) // 2 - 1: lowzero += 1
            rhs += dj * T
        tests += 1
        if lhs != rhs: bad += 1
        if lhs != 0: nonzero += 1
    print("subc: %d random instances (|K| in 4..6, v0 in 3..6, p' in {1/5..4/5}): mismatches %d; nonzero tails %d; "
          "T_{j+1} != 0 with j < ceil(v0/2)-1: %d" % (tests, bad, nonzero, lowzero))

def mode_muq():
    # (1) untruncated, S = all pairs, |K| ~ Bin(n, kappa/n): mu_q / (|S| a^2)
    for n, kappa in [(1000, 7), (10**6, 14)]:
        a = kappa / n
        # pmf of |K| up to 400
        pm = [0.0] * 401
        for k in range(401):
            pm[k] = math.exp(math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(a) + (n - k) * math.log1p(-a))
        mu1 = sum(pm[k] * comb(k, 2) for k in range(401))
        L = max(math.e**2 * kappa, 5 * math.log(n)); Li = int(L)
        out = []
        for q in [1, 2, 3, 5, 8, 12, 20]:
            muq = sum(pm[k] * comb(comb(k, 2), q) for k in range(401))
            muqL = sum(pm[k] * comb(comb(k, 2), q) for k in range(Li + 1))
            bound = mu1 * comb(comb(Li, 2) - 1, q - 1) / q
            out.append("q=%d: %.3g (kappa^(2(q-1)) = %.3g; truncated %.3g <= bound %.3g: %s)" % (q, muq / mu1, kappa**(2 * (q - 1)), muqL / mu1, bound / mu1, muqL <= bound))
        print("muq: S = all pairs, n = %d, kappa = %d, L = %d: mu_q / (|S| a^2):\n     " % (n, kappa, Li) + "\n     ".join(out))
    # (2) truncated bound by full enumeration of K, n = 10, several S
    n = 10; rnd = random.Random(7)
    allp = list(combinations(range(n), 2))
    fams = {"all": allp, "star": [(0, y) for y in range(1, n)], "matching": [(2 * i, 2 * i + 1) for i in range(5)],
            "K5,5": [(x, y) for x in range(5) for y in range(5, 10)], "random20": rnd.sample(allp, 20), "two stars": [(0, y) for y in range(2, n)] + [(1, y) for y in range(2, n)]}
    worst = 0.0; viol = 0; cnt = 0
    for name, S in fams.items():
        for a in [Fr(1, 10), Fr(3, 10), Fr(1, 2)]:
            for L in [3, 4, 6]:
                for q in [1, 2, 3, 4]:
                    mu = Fr(0)
                    for Kmask in range(1 << n):
                        k = bin(Kmask).count("1")
                        if k > L: continue
                        m = sum(1 for (x, y) in S if Kmask >> x & 1 and Kmask >> y & 1)
                        if m >= q: mu += comb(m, q) * a**k * (1 - a)**(n - k)
                    bound = len(S) * a * a * Fr(comb(comb(L, 2) - 1, q - 1), q)
                    cnt += 1
                    if mu > bound: viol += 1
                    if bound: worst = max(worst, float(mu / bound))
    print("muq: truncated bound mu_q^(L)(S) <= |S| a^2 C(C(L,2)-1, q-1)/q, n = 10, 6 families x 3 a x 3 L x 4 q = %d cases: violations %d, max ratio %.4f" % (cnt, viol, worst))

def nq_span(edges, v0):
    """n_q = number of q-subsets of edges spanning >= v0 vertices"""
    E = len(edges); res = [0] * (E + 1)
    vm = [(1 << x) | (1 << y) for (x, y) in edges]
    span = [0] * (1 << E)
    for s in range(1, 1 << E):
        low = s & -s
        span[s] = span[s ^ low] | vm[low.bit_length() - 1]
        if bin(span[s]).count("1") >= v0: res[bin(s).count("1")] += 1
    return res

def cond_tail(nq, E, Msz, thr):
    """E over the pairs inside K (p' = 1/2) of the tail, times 2^(M + E); M = Msz - E"""
    M = Msz - E; tot = 0
    for e in range(1, E + 1):
        c = E - e
        w = [cbig(M, thr - c - r) for r in range(1, e + 2)]
        d = list(w); inner = 0
        for q in range(1, e + 1):
            # d[0] = Delta^(q-1) w at 1
            if nq[q]: inner += nq[q] * comb(E - q, e - q) * d[0]
            d = [d[i + 1] - d[i] for i in range(len(d) - 1)]
        tot += inner
    return Fr(tot, 2**(M + E))

def mode_e2e():
    for v0 in [3, 4, 5, 6]:
        o = (v0 + 1) // 2 - 1
        print("e2e: v0 = %d (predicted order sigma_S^(-%d)); columns: s, |S|, z, E[Tail; trunc] / (|S| a^2 Pr[Bin(|S|,1/2) = thr] sigma_S^(-%d))" % (v0, o, o))
        for shape in ["clique", "bip"]:
            kmax = 6 if shape == "clique" else 4
            if shape == "clique":
                tabs = {k: nq_span(list(combinations(range(k), 2)), v0) for k in range(2, kmax + 1)}
            else:
                tabs = {(k1, k2): nq_span([(x, k1 + y) for x in range(k1) for y in range(k2)], v0) for k1 in range(1, kmax + 1) for k2 in range(1, kmax + 1)}
            for s in ([40, 80, 160, 320] if shape == "clique" else [30, 60, 120, 240]):
                a = Fr(1, 2 * s)       # E|K cap support| = 1/2 (clique) or 1/2 + 1/2 (bip)
                Ssz = comb(s, 2) if shape == "clique" else s * s
                sig = math.sqrt(Ssz) / 2
                row = []
                for z in [0, 1, 3]:
                    thr = Ssz // 2 + int(round(z * sig))
                    tot = Fr(0)
                    if shape == "clique":
                        for k in range(2, kmax + 1):
                            pk = comb(s, k) * a**k * (1 - a)**(s - k)
                            tot += pk * cond_tail(tabs[k], comb(k, 2), Ssz, thr)
                    else:
                        for k1 in range(1, kmax + 1):
                            for k2 in range(1, kmax + 1):
                                pk = comb(s, k1) * comb(s, k2) * a**(k1 + k2) * (1 - a)**(2 * s - k1 - k2)
                                tot += pk * cond_tail(tabs[(k1, k2)], k1 * k2, Ssz, thr)
                    ref = Ssz * a * a * Fr(cbig(Ssz, thr), 2**Ssz)
                    row.append("%+.4f" % (float(tot / ref) * sig**o))
                print("     %-6s s = %3d |S| = %6d  z = 0, 1, 3: %s" % (shape, s, Ssz, "  ".join(row)))

def mode_bindiff():
    for (M, pn, pd, zs) in [(6400, 1, 2, None), (6400, 1, 3, None), (10000, 1, 2, None), (10000, 1, 3, None), (40000, 1, 2, [0, 25])][(5 if 'big' in sys.argv else 0):(5 if 'big' in sys.argv else 4)]:
        sig = math.sqrt(M * pn * (pd - pn)) / pd
        jmax = int(sig * sig / 4)
        if zs is None: zs = [0, 1, -1, 3, -3, sig / 4, -sig / 4, sig / 8]
        qn = pd - pn
        worst = 0.0; wj = None; worst_nosq = 0.0
        for z in zs:
            x = int(round(M * pn / pd + z * sig))
            zz = (x - M * pn / pd) / sig
            if abs(zz) > sig / 4: x -= 1 if z > 0 else -1; zz = (x - M * pn / pd) / sig
            P = [comb(M, x + i) * pn**(x + i) * qn**(M - x - i) for i in range(jmax + 1)]
            d = list(P); mx = P[0]
            for j in range(1, jmax + 1):
                d = [d[i + 1] - d[i] for i in range(len(d) - 1)]
                if P[j] > mx: mx = P[j]
                if d[0] == 0: continue
                lg = (math.log(abs(d[0])) - math.log(mx)) / j
                ce = math.exp(lg) * sig / (1 + abs(zz) + math.sqrt(j))
                cn = math.exp(lg) * sig / (1 + abs(zz))
                if ce > worst: worst = ce; wj = (j, round(zz, 2))
                worst_nosq = max(worst_nosq, cn)
        print("bindiff: M = %d, p' = %d/%d, sigma = %.2f, all j <= %d, %d values of z: max C_eff = %.4f at (j, z) = %s; without sqrt(j): %.2f" % (M, pn, pd, sig, jmax, len(zs), worst, wj, worst_nosq))

if __name__ == "__main__":
    modes = [m for m in sys.argv[1:] if m != "big"] or ["subc", "muq", "e2e", "bindiff"]
    for m in modes:
        globals()["mode_" + m]()
