#!/usr/bin/env python3
"""Second AI audit, run 224.
Part A: proofs/CLIQUE_HIDDEN_COLOR_SHARED_RANK_CHATGPT.md (Sections 1 to 5).
Part B: proofs/CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md Section 3 (parameter arithmetic in the log domain).
Standard library only. Run: python3 audits/scripts/audit_hidden_color_dimcount3_pass1.py
"""
import itertools, math, random
from fractions import Fraction

def pairs(m): return [(u, v) for u in range(m) for v in range(u + 1, m)]

def comps(m, edges):
    p = list(range(m))
    def f(a):
        while p[a] != a:
            p[a] = p[p[a]]; a = p[a]
        return a
    for u, v in edges:
        a, b = f(u), f(v)
        if a != b: p[a] = b
    return [f(a) for a in range(m)]

def has_clique(m, adj, k):
    for S in itertools.combinations(range(m), k):
        if all(adj[a][b] for a, b in itertools.combinations(S, 2)): return True
    return False

def feat_complement(m, adj):
    return [(u, v) for u, v in pairs(m) if not adj[u][v]]

def feat_cnn(t):
    def f(m, adj):
        return [(u, v) for u, v in pairs(m)
                if sum(1 for w in range(m) if w != u and w != v and not adj[u][w] and not adj[v][w]) >= t]
    return f

def partA1(m, k, feats, name):
    """Sections 1, 2: exhaustive over all graphs on m vertices."""
    E = pairs(m); n = len(E); l = len(feats); L = l * (m - 1)
    N = 1 << n
    r = [0] * N; F = [0] * N; CL = [0] * N
    Hfib = [[0] * N for _ in range(L + 1)]   # H_a(x): monotone implementation on the fibre r = a
    for x in range(N):
        adj = [[0] * m for _ in range(m)]
        for i, (u, v) in enumerate(E):
            if x >> i & 1: adj[u][v] = adj[v][u] = 1
        CL[x] = has_clique(m, adj, k)
        hs = [f(m, adj) for f in feats]
        lab = [comps(m, h) for h in hs]
        C = [len(set(c)) for c in lab]
        rx = sum(c - 1 for c in C); r[x] = rx
        # true F
        Fj = [C[j] >= k or any(adj[u][v] and lab[j][u] == lab[j][v] for u, v in E) for j in range(l)]
        F[x] = all(Fj)
        if not F[x]: assert not CL[x], "F >= CLIQUE fails"
        # potentials after adding uv to H_j alone (computed by a new union-find, not by the identity)
        rplus = [[0] * n for _ in range(l)]
        for j in range(l):
            for i, (u, v) in enumerate(E):
                if not adj[u][v]:
                    continue
                Cj = len(set(comps(m, hs[j] + [(u, v)])))
                rplus[j][i] = rx - C[j] + Cj
                # fibre identity R_j(u,v) = [r^{j,+uv} >= r]
                assert (lab[j][u] == lab[j][v]) == (rplus[j][i] >= rx)
        for a in range(L + 1):
            Hfib[a][x] = all(C[j] >= k or any(adj[u][v] and rplus[j][i] >= a for i, (u, v) in enumerate(E))
                             for j in range(l))
        assert Hfib[rx][x] == F[x]
    # r monotone
    for x in range(N):
        for i in range(n):
            if not x >> i & 1: assert r[x] <= r[x | 1 << i]
    A = [[1] * N] + [[int(r[x] >= i) for x in range(N)] for i in range(1, L + 2)]
    B = [[int(A[i + 1][x] or (A[i][x] and Hfib[i][x])) for x in range(N)] for i in range(L + 1)]
    for g in B + A + Hfib:
        for x in range(N):
            if g[x]:
                for i in range(n):
                    assert g[x | 1 << i], "not monotone"
    for x in range(N):
        assert sum(B[i][x] for i in range(L + 1)) - sum(A[i][x] for i in range(1, L + 1)) == F[x]
    rej = sum(1 for x in range(N) if not F[x]); neg = sum(1 for x in range(N) if not CL[x])
    print("A1 m=%d k=%d features=%s: fibre identity, monotonicity of r, A_i, H_a, B_i, alternating sum, F>=CLIQUE OK on %d graphs; L=%d; F rejects %d of %d negatives"
          % (m, k, name, N, L, rej, neg))
    return E, r, F, B, A

def set_partitions(m, parts):
    def rec(i, blocks):
        if i == m:
            if len(blocks) == parts: yield [list(b) for b in blocks]
            return
        for b in blocks:
            b.append(i); yield from rec(i + 1, blocks); b.pop()
        if len(blocks) < parts:
            blocks.append([i]); yield from rec(i + 1, blocks); blocks.pop()
    yield from rec(0, [])

def partA3(m, k):
    """Section 3: complete (k-1)-partite N, one edge added inside a class gives P; l = 1, H_1 = complement."""
    E, r, F, B, A = partA1(m, k, [feat_complement], "complement")
    idx = {e: i for i, e in enumerate(E)}
    parts = list(set_partitions(m, k - 1))
    totB = [Fraction(0)] * len(B); totA = [Fraction(0)] * len(A); edgeprob = [Fraction(0)] * len(E)
    for bl in parts:
        cls = {}
        for c, b in enumerate(bl):
            for v in b: cls[v] = c
        xN = sum(1 << idx[(u, v)] for u, v in E if cls[u] != cls[v])
        inside = [(u, v) for u, v in E if cls[u] == cls[v]]
        assert inside and not F[xN]
        w = Fraction(1, len(parts) * len(inside))
        for e in inside:
            xP = xN | 1 << idx[e]
            assert F[xP]
            edgeprob[idx[e]] += w
            for i in range(len(B)): totB[i] += w * (B[i][xP] - B[i][xN])
            for i in range(len(A)): totA[i] += w * (A[i][xP] - A[i][xN])
    assert all(p == Fraction(1, len(E)) for p in edgeprob)
    assert all(t >= 0 for t in totA) and sum(totB) >= 1
    print("A3 m=%d k=%d: %d partitions (uniform law); added edge uniform (1/%d each); F_1(N)=0, F_1(P)=1 always; sum_i (E_P B_i - E_N B_i) = %s >= 1; max_i = %s >= 1/m = %s"
          % (m, k, len(parts), len(E), sum(totB), max(totB), Fraction(1, m)))

def partA4():
    """Section 4: means, variance bound, Bernstein constant, recovery experiment; Section 5 grid; dyadic family."""
    for b in range(2, 40):
        for c in range(2, 8):
            m = c * b
            for qn in range(0, 20):
                q = Fraction(qn, 20)
                mu_in = (b - 2) + (m - b) * q * q
                mu_out = 2 * (b - 1) * q + (m - 2 * b) * q * q
                D = b * (1 - q) ** 2 - 2 * (1 - q)
                assert mu_in - mu_out == D
                V = m * q * q + 2 * b * q
                var_in = (m - b) * q * q * (1 - q * q)
                var_out = 2 * (b - 1) * q * (1 - q) + (m - 2 * b) * q * q * (1 - q * q)
                assert var_in <= V and var_out <= V
                if D >= 8:
                    a = D / 4
                    assert a * a / (2 * (V + a / 3)) >= D * D / (32 * (V + D))
                    mid = (mu_in + mu_out) / 2
                    t = math.floor(mid + Fraction(1, 2))
                    assert mu_in - (t - 1) >= D / 4 and t - mu_out >= D / 4
                if q <= Fraction(1, 2) and m * q * q <= b and b >= 16:
                    assert V <= 2 * b and D >= Fraction(b, 8)
    print("A4 formulas: mu_in - mu_out = Delta_b, variances <= V, Bernstein constant, deviation >= Delta_b/4 at the nearest integer threshold, low-noise bounds: OK on the grid b<40, c<8, q in {0,...,19}/20")
    # recovery experiment
    random.seed(7)
    for (c, b, q, trials) in [(3, 40, 0.2, 20), (4, 30, 0.3, 20), (2, 100, 0.05, 20)]:
        m = c * b; ok = 0
        mu_in = (b - 2) + (m - b) * q * q; mu_out = 2 * (b - 1) * q + (m - 2 * b) * q * q
        t = math.floor((mu_in + mu_out) / 2 + 0.5)
        for _ in range(trials):
            perm = list(range(m)); random.shuffle(perm)
            cls = [0] * m
            for i, v in enumerate(perm): cls[v] = i // b
            non = [0] * m   # bitmask of non-neighbours
            for u in range(m):
                for v in range(u + 1, m):
                    if cls[u] == cls[v] or random.random() < q:
                        non[u] |= 1 << v; non[v] |= 1 << u
            good = True
            for u in range(m):
                for v in range(u + 1, m):
                    cnt = bin(non[u] & non[v] & ~(1 << u) & ~(1 << v)).count("1")
                    if (cnt >= t) != (cls[u] == cls[v]): good = False; break
                if not good: break
            ok += good
        D = b * (1 - q) ** 2 - 2 * (1 - q); V = m * q * q + 2 * b * q
        bound = 2 * m * m * math.exp(-D * D / (32 * (V + D)))
        print("A4 experiment c=%d b=%d q=%.1f t=%d: exact recovery in %d of %d trials (Delta_b=%.1f; stated bound on failure %.3g, vacuous when > 1)"
              % (c, b, q, t, ok, trials, D, bound))
    # Section 5 grid: a multiple of h lies in [mu_out + Delta/4, mu_in - Delta/4]
    bad = 0; tested = 0; first_ok = None
    for d0n in (1, 2, 5, 9):
        d0 = Fraction(d0n, 10)
        for b in range(2, 400):
            for c in (2, 5):
                m = c * b; Dg = b * d0 * d0 / 2; h = max(1, math.floor(Dg / 4))
                for qn in range(0, 21):
                    q = (1 - d0) * qn / 20
                    mu_in = (b - 2) + (m - b) * q * q; mu_out = 2 * (b - 1) * q + (m - 2 * b) * q * q
                    D = mu_in - mu_out
                    lo, hi = mu_out + D / 4, mu_in - D / 4
                    tested += 1
                    cond = b * d0 >= 4 and b * d0 * d0 >= 4      # auditor's explicit form of 'large b'
                    hit = math.floor(hi / h) * h >= lo and math.floor(hi / h) >= 1
                    if cond:
                        assert D >= Dg and hit and math.floor(hi / h) * h <= m
                    elif not hit: bad += 1
    print("A5 grid: for b*d0 >= 4 and b*d0^2 >= 4 always Delta_b >= D and a positive multiple of h <= m lies in the window (%d cases tested; %d failures outside this range, as expected for small b)" % (tested, bad))
    for mx in range(0, 300):
        for mn in range(2 * (mx + 1), 2 * (mx + 1) + 5):
            t = 1
            while t <= mx: t *= 2
            assert mx < t <= mn and t <= 2 * (mx + 1)
    print("A5 dyadic family: least power of two above the cross maximum is <= 2(max+1) <= same-class minimum: OK for max < 300")

def partB():
    """Section 3 of the dimension-count note, in the log domain. x = log2 L."""
    print("B Section 3 of CLIQUE_AFFINE_DIMENSION_COUNT (eta = 0.05, delta = eta/(8(2+3 eta))):")
    eta = 0.05; delta = eta / (8 * (2 + 3 * eta))
    for x in (20, 100, 1000, 3000, 10000, 100000):
        lgL = x                                  # log2 L
        lg_alpha = (1 + eta) * lgL; lg_k = lg_alpha + 4; lg_R = (2 + 3 * eta) * lgL
        # (1) k <= R ; k/12 > L
        c1 = lg_k <= lg_R and lg_k - math.log2(12) > lgL
        # (2) union bound exponent / (k log R), worst d: [k log R + 3k log k + max_d(dL - J(d))] - 16 k log R
        low = (4 * lg_k + 4)                      # d < 4 log k + 4 : dL <= (4 log k + 4) L
        lg_low = math.log2(low) + lgL - (lg_k + math.log2(lg_R))    # log2 of dL/(k log R)
        ratio = 1 + 3 * lg_k / lg_R + 2 ** lg_low - 16
        # (3) (k/R) * C p^(-2c) (4c log R + log 2c) <= gamma, with c <= delta*alpha/8, p^(-2c) <= R^(delta/2):
        #     log2 of [k * (delta alpha/2) * log R * R^(delta/2) / R] + (delta/2) log R  must be very negative (absorbs C)
        lg3 = lg_k + math.log2(delta / 2) + lg_alpha + math.log2(lg_R) + (delta / 2) * lg_R - lg_R + (delta / 2) * lg_R
        # (4) domination: 2 gamma^l0 < p^binom(l0,2) for 2 <= l0 <= c; worst case l0 = 2 with exponent bound delta*l0/8:
        #     need 1 < (3 delta/8) * l0 * log2 R for l0 = 2
        c4 = 1 < (3 * delta / 8) * 2 * lg_R
        # (5) c >= 1 : delta (alpha-1)/8 >= 1
        c5 = lg_alpha + math.log2(delta / 8) > 0
        # (6) e_s = m^(-omega(1)) : (delta c/4) log R / L -> infinity ; log2 of it:
        lg6 = math.log2(delta / 4) + math.log2(delta / 8) + lg_alpha + math.log2(lg_R) - lgL
        print("  log2 L = %6d: k<=R and k/12>L %s; exponent/(k log R) = %.2f; log2[(k/R) RCB^(1/l) / gamma] <= %.1f; domination (l0=2) %s; c>=1 %s; log2[(delta c/4) log R / L] = %.1f"
              % (x, c1, ratio, lg3, c4, c5, lg6))
    print("  (the inequality (k/R) RCB^(1/l) <= gamma needs log2 L of order 10^3 or more for eta = 0.05: the statement is asymptotic)")

if __name__ == "__main__":
    partA1(5, 3, [feat_complement, feat_cnn(1)], "complement, cnn>=1")
    partA1(5, 4, [feat_cnn(1), feat_cnn(2)], "cnn>=1, cnn>=2")
    partA3(5, 3); partA3(5, 4); partA3(6, 3)
    partA4()
    partB()
