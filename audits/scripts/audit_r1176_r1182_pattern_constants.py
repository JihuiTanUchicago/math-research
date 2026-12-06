#!/usr/bin/env python3
"""Audit run 70: MILESTONE_B_FILTERS_CLAUDE.md Sections 35 to 41 (rounds 1176 to 1182).
Exact first-order pattern constants C_P on the giant-part CLIQUE witness, by weighted colourings.
Colours: 0 = giant (weight alpha), 1..q = small (weight x = (1 - alpha)/q), q = k - 2.
  C_P = [sum_{ab in E(P)} M_G(ab)/alpha^2] / [e(P) hom_w(P) / h],  h = 1 - alpha^2 - q x^2.
Modes:
  br   : bridge patterns P_N: exact C against Lemma BR (lower), Lemma UBP (upper), and the note's table
  ld   : auditor Lemma LD: C_P <= h q^2 / ((1-alpha)^2 (q-1) (q+2-D)), D = max_{ab in E} d(a)+d(b); random patterns
  size : cost of the P_N count test (number of vertices) against CLIQUE_k
  sp   : Lemma SPARSE (R272, Section 42): C_P <= h (a_d/alpha)^2 / (1 - a_d^2 - 1/(q-d)); corner where it is void
  rc   : Lemma RC by exact formula versus Monte Carlo (small case)
Usage: python3 audit_r1176_r1182_pattern_constants.py MODE
Standard library only.
"""
import sys, random, itertools, math
from fractions import Fraction as F

def weighted_colourings(nv, adj, w, fixed):
    """sum over proper colourings (adjacent vertices get different colours) extending `fixed` of prod of weights of
    the non-fixed vertices. adj: list of neighbour sets. Vertices in fixed keep their colour (constraints apply)."""
    nc = len(w)
    col = [None] * nv
    for v, c in fixed.items():
        col[v] = c
    order = [v for v in range(nv) if v not in fixed]
    # small colours 1..q all have the same weight: a colour not yet used by any vertex is taken once, with
    # multiplicity (number of unused small colours); fixed vertices only use colour 0 or explicit colours.
    def rec(i, nused):
        if i == len(order):
            return 1
        v = order[i]
        used = {col[u] for u in adj[v] if col[u] is not None}
        tot = 0
        for c in range(0, nused + 1):
            if c in used:
                continue
            col[v] = c
            tot += w[c] * rec(i + 1, nused)
        if nused + 1 < nc:
            col[v] = nused + 1
            tot += (nc - 1 - nused) * w[nused + 1] * rec(i + 1, nused + 1)
        col[v] = None
        return tot
    nused0 = max([c for c in fixed.values()] + [0])
    return rec(0, nused0)

def C_P(nv, edges, alpha, q):
    x = (1 - alpha) / q
    w = [alpha] + [x] * q
    h = 1 - alpha * alpha - q * x * x
    adj = [set() for _ in range(nv)]
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    hom = weighted_colourings(nv, adj, w, {})
    if hom == 0:
        return None
    num = 0
    for a, b in edges:
        adj[a].discard(b); adj[b].discard(a)
        num += weighted_colourings(nv, adj, w, {a: 0, b: 0})     # = M_G(ab)/alpha^2
        adj[a].add(b); adj[b].add(a)
    return num * h / (len(edges) * hom)

def block(N, k, off):
    """complete (k-1)-partite graph: one part of size N (vertices off..off+N-1), k-2 singletons."""
    big = list(range(off, off + N)); sing = list(range(off + N, off + N + k - 2))
    E = [(u, s) for u in big for s in sing] + list(itertools.combinations(sing, 2))
    return big, E, N + k - 2

def bridge(N, k):
    bigA, EA, nA = block(N, k, 0)
    bigB, EB, nB = block(N, k, nA)
    return nA + nB, EA + EB + [(bigA[0], bigB[0])]

def mode_br():
    print("k alpha N |P| e(P)  exact C_P   BR lower   UBP upper h x^-|P|")
    for k, alpha, Ns in ((4, F(1, 2), (1, 2, 3, 4)), (5, F(1, 2), (1, 2))):
        q = k - 2; x = (1 - alpha) / q; h = 1 - alpha**2 - q * x * x
        for N in Ns:
            nv, E = bridge(N, k)
            assert len(E) == 2 * (N * (k - 2) + math.comb(k - 2, 2)) + 1
            c = C_P(nv, E, alpha, q)
            lo = h * (alpha / x) ** (N - 1) / (alpha**2 * q * (q + 2) * len(E))
            up = h * x ** (-nv)
            assert lo <= c <= up
            print(k, alpha, N, nv, len(E), "%.3f" % c, "%.4f" % lo, "%.3g" % up)

def mode_ld(seed=1, trials=400):
    rnd = random.Random(seed)
    worst = 0; n_ok = 0; n_vac = 0; maxC = {}
    for _ in range(trials):
        q = rnd.choice((3, 4, 5, 6, 8)); alpha = rnd.choice((F(1, 2), F(3, 5), F(3, 4), F(1, 4)))
        nv = rnd.randint(2, 6); pr = rnd.choice((0.3, 0.5, 0.8))
        E = [e for e in itertools.combinations(range(nv), 2) if rnd.random() < pr]
        if not E:
            continue
        deg = [0] * nv
        for a, b in E:
            deg[a] += 1; deg[b] += 1
        D = max(deg[a] + deg[b] for a, b in E)
        c = C_P(nv, E, alpha, q)
        if c is None:
            continue
        maxC[q] = max(maxC.get(q, 0), c)
        if q + 2 - D <= 0:
            n_vac += 1; continue
        x = (1 - alpha) / q; h = 1 - alpha**2 - q * x * x
        bound = h * q * q / ((1 - alpha)**2 * (q - 1) * (q + 2 - D))
        assert c <= bound, (nv, E, alpha, q, float(c), float(bound))
        worst = max(worst, c / bound); n_ok += 1
    print("Lemma LD checked on", n_ok, "random patterns (vacuous for", n_vac, "); max exact/bound = %.3f" % worst)
    print("max exact C_P seen per q:", {q: round(float(v), 3) for q, v in sorted(maxC.items())})
    # all graphs on <= 5 vertices, q = 8 and q = 12: sup of C_P for small patterns when k is large
    for q in (8, 12, 20):
        for alpha in (F(1, 2), F(3, 4)):
            best = 0
            for nv in range(2, 6):
                pairs = list(itertools.combinations(range(nv), 2))
                for mask in range(1, 1 << len(pairs)):
                    E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
                    c = C_P(nv, E, alpha, q)
                    if c is not None and c > best:
                        best = c
            print("all graphs on <= 5 vertices, q =", q, "alpha =", alpha, ": max C_P = %.4f" % best,
                  " (1+alpha)/(1-alpha) = %.2f" % ((1 + alpha) / (1 - alpha)))

def mode_size():
    print("P_N has 2N + 2k - 4 vertices; brute-force count circuit m^(2N+2k-4) = n^(N+k-2); CLIQUE_k: n^(k/2)")
    for k in (4, 6, 10, 20, 40):
        for N in (1, 3, 6):
            print("k=%d N=%d: exponent of n for P_N count = %d, for CLIQUE_k = %.1f" % (k, N, N + k - 2, k / 2))

def mode_rc(seed=2, trials=200000):
    # Lemma RC, tiny case: m = 12, k = 4, alpha = 1/2 (giant 6, two small parts of 3), p = 0.7, W = {0,1,2,3}
    rnd = random.Random(seed); m, k, p = 12, 4, 0.7
    W = (0, 1, 2, 3); hits = 0
    for _ in range(trials):
        lab = [0] * 6 + [1] * 3 + [2] * 3; rnd.shuffle(lab)
        giant = [v for v in range(m) if lab[v] == 0]
        e = tuple(sorted(rnd.sample(giant, 2)))
        if not (e[0] in W and e[1] in W):
            continue
        ok = True
        for a, b in itertools.combinations(W, 2):
            if (a, b) == e:
                continue
            if lab[a] == lab[b] or rnd.random() >= p:
                ok = False; break
        hits += ok
    G = math.comb(6, 2); n = math.comb(m, 2)
    # exact: Pr[W has exactly 2 giant and one vertex in each small part] / |G| * p^5
    comp = math.comb(4, 2) * 6 * 5 * 2 * 3 * 3 / (12 * 11 * 10 * 9)
    exact = comp / G * p**5
    print("Monte Carlo %.5f  exact %.5f  bound k^2 p^(C(k,2)-1)/(alpha^2 n) = %.5f" %
          (hits / trials, exact, k * k * p**5 / (0.25 * n)))

def sparse_bound(alpha, q, d):
    x = (1 - alpha) / q; h = 1 - alpha**2 - q * x * x
    ad = alpha / (alpha + (1 - alpha) * (1 - F(d, q)))
    den = 1 - ad * ad - F(1, q - d)
    return h * (ad / alpha)**2, den

def mode_sp(seed=3, trials=600):
    rnd = random.Random(seed); n_ok = 0; n_void = 0; worst = 0; n2 = [0, 0, 0]
    for _ in range(trials):
        q = rnd.choice((2, 3, 4, 6, 8, 10)); alpha = rnd.choice((F(1, 2), F(3, 5), F(3, 4), F(9, 10)))
        nv = rnd.randint(2, 7); pr = rnd.choice((0.2, 0.4, 0.6))
        E = [e for e in itertools.combinations(range(nv), 2) if rnd.random() < pr]
        if not E:
            continue
        deg = [0] * nv
        for a, b in E:
            deg[a] += 1; deg[b] += 1
        d = max(deg)
        if 2 * d > q:
            continue
        c = C_P(nv, E, alpha, q)
        num, den = sparse_bound(alpha, q, d)
        if q - d >= 2:      # auditor variant SPARSE': denominator (1 - a_d)(1 - 1/(q-d)), always positive; C_P <= 8
            ad = alpha / (alpha + (1 - alpha) * (1 - F(d, q)))
            b2 = num / ((1 - ad) * (1 - F(1, q - d)))
            assert c <= b2 and b2 <= F(4) / (1 - F(1, q - d)) <= 8, (nv, E, alpha, q)
            n2[0] += 1; n2[1] = max(n2[1], c / b2); n2[2] = max(n2[2], c)
        if den <= 0:
            n_void += 1; continue
        assert c <= num / den, (nv, E, alpha, q, float(c), float(num / den))
        worst = max(worst, c / (num / den)); n_ok += 1
    print("Lemma SPARSE holds on", n_ok, "random patterns with d <= q/2 and positive denominator; max exact/bound = %.3f;"
          % worst, "denominator <= 0 (statement void) in", n_void, "cases")
    print("auditor SPARSE' (C_P <= 4/(1 - 1/(q-d)) <= 8) holds on", n2[0], "patterns; max exact/bound = %.3f; max C_P = %.3f"
          % (n2[1], n2[2]))
    for alpha, q, d in ((F(1, 2), 2, 1), (F(1, 2), 8, 4), (F(9, 10), 8, 4), (F(9, 10), 20, 10), (F(99, 100), 60, 30)):
        num, den = sparse_bound(alpha, q, d)
        print("alpha=%s q=%d d=%d: denominator %.4f, bound %s; single edge has C_P = %.3f" %
              (alpha, q, d, den, ("%.3f" % (num / den)) if den > 0 else "VOID", C_P(2, [(0, 1)], alpha, q)))

if __name__ == "__main__":
    {"br": mode_br, "sp": mode_sp, "ld": mode_ld, "size": mode_size, "rc": mode_rc}[sys.argv[1]]()
