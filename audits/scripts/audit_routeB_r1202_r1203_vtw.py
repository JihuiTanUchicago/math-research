#!/usr/bin/env python3
# Audit run 191 (second AI audit), second item. proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 61, 62 (rounds 1202, 1203).
#   mode search: the exhaustive circulant search of r1202 (n = 7..22) re-done with bitmasks, no networkx.
#   mode stress [T]: the optimised codegree test g = OR_u (x_vu AND [codeg(v, u) >= theta2]) on VTW blow-ups, with BOTH
#        ways a planted pair vu' can flip g: (A) codeg(v, u') >= theta2 (the only one counted by r1203_vtw_stress.py);
#        (C) u' is adjacent to a present neighbour u of v with codeg(v, u) = theta2 - 1.
import sys, itertools
mode = sys.argv[1] if len(sys.argv) > 1 else 'search'

def circ(n, S0):
    S = set(S0) | {n - s for s in S0}
    return [sum(1 << ((i + s) % n) for s in S) for i in range(n)], S

def omega(adj, cand):
    """clique number of the subgraph induced on the bitmask cand"""
    best = 0
    def rec(c, size):
        nonlocal best
        if size > best: best = size
        while c:
            if size + bin(c).count('1') <= best: return
            v = c.bit_length() - 1; c &= ~(1 << v)
            rec(c & adj[v], size + 1)
    rec(cand, 0)
    return best

def stats(n, S0):
    adj, S = circ(n, S0)
    w = 1 + omega(adj, adj[0])            # vertex-transitive
    non = [j for j in range(1, n) if j not in S]
    def cod(j): return bin(adj[0] & adj[j]).count('1')
    def tri(j):
        C = adj[0] & adj[j]; return sum(bin(adj[a] & C).count('1') for a in range(n) if C >> a & 1) // 2
    sat = all(omega(adj, adj[0] & adj[j]) >= w - 1 for j in non)
    mc = max(cod(i) for i in S); mt = max(tri(i) for i in S)
    return w, non, sat, (min(mc - cod(j) for j in non) if non else None), (min(mt - tri(j) for j in non) if non else None)

if mode == 'search':
    found = []
    for n in range(7, 23):
        half = list(range(1, n // 2 + 1))
        for r in range(1, len(half) + 1):
            for S0 in itertools.combinations(half, r):
                w, non, sat, mc, mt = stats(n, S0)
                if w < 3 or not non or not sat: continue
                found.append((n, S0, w + 1, mc, mt))
    good = [f for f in found if f[3] >= 0]; both = [f for f in good if f[4] >= 0]
    print(f"K_k-saturated circulants C_n(S), 7 <= n <= 22, clique number >= 3: {len(found)}; codegree margin >= 0: {len(good)}; "
          f"both margins >= 0: {len(both)}   (reported: 285, 34, 12)")
    print("both margins >= 0:", [(n, list(S0), k, mc, mt) for n, S0, k, mc, mt in both])
    print("largest k among hosts with codegree margin >= 0:", max(f[2] for f in good), "; strictly positive codegree margin:",
          [(n, list(S0), k, mc, mt) for n, S0, k, mc, mt in good if mc > 0])
    for n, S0 in [(17, (1, 2, 3, 4, 5, 8)), (18, (1, 2, 4, 5, 6, 7, 9)), (13, (1, 2, 3, 5)), (31, (1, 2, 3, 4, 6, 8, 12, 14, 15)),
                  (33, (2, 3, 4, 6, 7, 10, 11, 12, 14, 16)), (35, (2, 5, 6, 7, 8, 9, 11, 13, 15, 16, 17))]:
        w, non, sat, mc, mt = stats(n, S0)
        print(f"  C_{n}({list(S0)}): k = {w + 1}, saturated {sat}, codegree margin {mc}, triangle margin {mt}")
else:
    import numpy as np
    T = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    rng = np.random.default_rng(191)
    for nH, S0, B in [(18, (1, 2, 4, 5, 6, 7, 9), 40), (18, (1, 2, 4, 5, 6, 7, 9), 80), (13, (1, 2, 3, 5), 60), (13, (1, 2, 3, 5), 120)]:
        adj, S = circ(nH, S0)
        H = np.array([[bool(adj[i] >> j & 1) for j in range(nH)] for i in range(nH)])
        m = nH * B; lab = np.repeat(np.arange(nH), B)
        nonadj = (~H) & ~np.eye(nH, dtype=bool); nG = int(nonadj.sum() // 2) * B * B; n = m * (m - 1) / 2
        cand = np.nonzero(nonadj[0, lab])[0]
        recs = []
        for t in range(T):
            p = 0.4 + 0.2 * rng.random()
            U = rng.random((m, m)); U = np.triu(U, 1); U = U + U.T
            A = (U < p) & H[lab[:, None], lab[None, :]]
            N = np.nonzero(A[0])[0]; cod = A[:, N].sum(1); Mx = int(cod[N].max())
            top = N[cod[N] == Mx]
            inc = A[np.ix_(cand, top)].any(1)
            recs.append((Mx, cod[cand], inc))
        maxc = max(max(r[0], int(r[1].max())) for r in recs) + 2
        bA = bAll = (0.0, None); Cs = []
        for th2 in range(0, maxc + 1):
            a = c = 0
            for Mx, cs, inc in recs:
                if Mx >= th2: continue
                fa = cs >= th2; a += int(fa.sum())
                if Mx == th2 - 1: c += int((inc & ~fa).sum())
            va, vall = a / T / nG * n, (a + c) / T / nG * n
            if va > bA[0]: bA = (va, th2)
            if vall > bAll[0]: bAll = (vall, th2)
        Mxs = [r[0] for r in recs]; lo, hi = np.quantile(Mxs, [0.1, 0.9]).astype(int)
        cen = [sum(int(inc.sum()) for Mx, cs, inc in recs if Mx == th2 - 1) / T / nG * n for th2 in range(lo + 1, hi + 2)]
        print(f"H = C_{nH}({list(S0)}), B = {B} (m = {m}), T = {T}: max over theta2 of n * disc: (A) only {bA[0]:.3f} at {bA[1]}; "
              f"(A) + (C) {bAll[0]:.3f} at {bAll[1]}; (C) averaged over theta2 between the 10% and 90% quantiles of the maximal "
              f"present-edge codegree [{lo + 1}, {hi + 1}]: {np.mean(cen):.3f}")
