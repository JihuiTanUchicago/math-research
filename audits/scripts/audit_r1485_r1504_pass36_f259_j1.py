#!/usr/bin/env python3
"""Audit run 200 (pass 36). Independent check of F259 (Section 361.3 of proofs/MILESTONE_B_FILTERS_CLAUDE.md), which
no earlier audit run reproduced: on the two girth-5 graphs (lines 4 and 9 of experiments/s41/r1499_girth5_big.txt)
no distribution over single pivots satisfies the one-step Schur recursion.

Reduction used here (auditor): at level j = 1, rank(A_S) >= 2 iff S is not independent, so with
I_G(q) = P(a q-random set is independent in G) the one-step margin of the pivot e = uv is
    F_1^e(q) = P(X_A >= 1) - q^2 - (1 - q^2) P(X_B >= 1) = (1 - q^2) I_(B_e)(q) - I_A(q),
B_e the Schur complement (a graph on V - u - v: B_xy = A_xy + A_xu A_vy + A_xv A_uy). For a single level the best
distribution is a point mass, so  max_w min_j sum_e w_e F_j^e <= max_e F_1^e.  If max_e F_1^e(q) < 0, every pivot
distribution fails at that q. No linear program, no rank computation, no author code."""
import sys
from functools import lru_cache
def indep_counts(adj, verts):
    """a[k] = number of independent sets of size k inside the vertex mask verts (branching with memo)."""
    @lru_cache(maxsize=None)
    def rec(mask):
        if mask == 0: return (1,)
        v = mask.bit_length() - 1
        a = rec(mask & ~(1 << v)); b = rec(mask & ~(1 << v) & ~adj[v])
        out = list(a) + [0] * max(0, len(b) + 1 - len(a))
        for i, c in enumerate(b): out[i + 1] += c
        return tuple(out)
    return rec(verts)
def I(a, n, q): return sum(c * q**k * (1 - q)**(n - k) for k, c in enumerate(a))
lines = open(sys.argv[1]).read().split('\n')
for ln in (4, 9):
    E = [tuple(map(int, t.split('-'))) for t in lines[ln - 1].split()]
    N = 1 + max(max(e) for e in E); adj = [0] * N
    for u, v in E: adj[u] |= 1 << v; adj[v] |= 1 << u
    deg = [bin(x).count('1') for x in adj]
    aA = indep_counts(tuple(adj), (1 << N) - 1)
    piv = []
    for u, v in E:
        badj = [0] * N
        for x in range(N):
            if x in (u, v): continue
            row = adj[x]
            if adj[x] >> u & 1: row ^= adj[v]
            if adj[x] >> v & 1: row ^= adj[u]
            badj[x] = row & ~(1 << u) & ~(1 << v) & ~(1 << x)
        assert all((badj[x] >> y & 1) == (badj[y] >> x & 1) for x in range(N) for y in range(N))
        nB = sum(bin(x).count('1') for x in badj) // 2
        piv.append((u, v, indep_counts(tuple(badj), ((1 << N) - 1) & ~(1 << u) & ~(1 << v)), nB))
    # q^2 coefficient of F_1^e is |E| - 1 - |E(B_e)| (Lemma EXPAND); compare with 1 - (d_u - 2)(d_v - 2)
    co = sorted(set(len(E) - 1 - nB for (_, _, _, nB) in piv))
    ok = all(len(E) - 1 - nB == 1 - (deg[u] - 2) * (deg[v] - 2) for (u, v, _, nB) in piv)
    print("line %d: N = %d, |E| = %d, degrees %s" % (ln, N, len(E), sorted(set(deg))))
    print("  q^2 coefficients |E| - 1 - |E(B_e)| over pivots: %s ; equal to 1 - (d_u-2)(d_v-2) for every pivot: %s" % (co, ok))
    best = None; neg = []
    for i in range(1, 400):
        q = i / 1000.0
        m = max((1 - q * q) * I(aB, N - 2, q) - I(aA, N, q) for (_, _, aB, _) in piv)
        if m < 0: neg.append(q)
        if best is None or m < best[0]: best = (m, q)
    print("  max_e F_1^e(q) < 0 for q in [%.3f, %.3f] (%d grid points of 0.001..0.399, contiguous: %s)" %
          (neg[0], neg[-1], len(neg), len(neg) == round((neg[-1] - neg[0]) * 1000) + 1))
    print("  most negative value of max_e F_1^e: %.3e at q = %.3f" % best)
    for q in (0.062, 0.065):
        print("  q = %.3f: max_e F_1^e = %.3e" % (q, max((1 - q * q) * I(aB, N - 2, q) - I(aA, N, q) for (_, _, aB, _) in piv)))
