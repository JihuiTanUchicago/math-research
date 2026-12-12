#!/usr/bin/env python3
"""Audit run 188, round 872 of proofs/STATUS_ROUTE_B_CLAUDE.md: largest induced matching of the support of <3,3,3>.
Cells (a,b,c) <-> e_ab (x) e_bc (x) e_ca.  S is an induced matching iff its cells have pairwise distinct coordinates
in each leg and no other cell of the support lies in the product of the three coordinate projections of S.
Independent implementation (backtracking over cells in increasing order); also the same for <2,2,2> (expected 2)."""
import itertools, sys
def run(n):
    cells = [((a,b),(b,c),(c,a)) for a in range(n) for b in range(n) for c in range(n)]
    supp = set(cells)
    def induced(S):
        P = [set(x[l] for x in S) for l in range(3)]
        if any(len(P[l]) != len(S) for l in range(3)): return False
        cnt = sum(1 for x in cells if x[0] in P[0] and x[1] in P[1] and x[2] in P[2])
        return cnt == len(S)
    best = [0, None, {}]
    def rec(S, start):
        k = len(S)
        if k: best[2][k] = best[2].get(k, 0) + 1
        if k > best[0]: best[0] = k; best[1] = list(S)
        for i in range(start, len(cells)):
            S.append(cells[i])
            if induced(S): rec(S, i + 1)   # induced matchings are closed under subsets
            S.pop()
    rec([], 0)
    print("n =", n, "max induced matching =", best[0], "counts by size =", dict(sorted(best[2].items())))
    print("  example:", [(x[0][0], x[0][1], x[1][1]) for x in best[1]])
run(2); run(3)
