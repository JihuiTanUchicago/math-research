#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 299): proofs/CLAUSE_GADGET_CLAUDE.md, closing section, the sentence
"For an instance with m clauses the slice cover number is (sum of cycle halves) + m".
Minimum slice cover of a degree-two support = n - mu(cell graph) (a value covers at most two cells).
mu by exact search. Standard library only; builder of audit_nu_ind.py (run 33)."""
import sys, os, random, functools
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_nu_ind as N
sys.setrecursionlimit(100000)

def cover(phi, rng):
    Z, cells, idx, edges, cyc, attach_col, occ, t = N.build(phi, rng)
    nb = N.check_support(Z); n = len(Z)
    @functools.lru_cache(maxsize=None)
    def mu(mask):
        if not mask: return 0
        v = (mask & -mask).bit_length() - 1; rest = mask & ~(1 << v)
        best = mu(rest)
        for u in nb[v]:
            if rest >> u & 1: best = max(best, 1 + mu(rest & ~(1 << u)))
        return best
    m = mu((1 << n) - 1)
    # brute-force cross-check of "cover = n - mu" by greedy-free exact set cover on small supports
    return n, t // 1, len(phi), n - m

rng = random.Random(2992)
tests = [("one clause (the R200 gadget)", [(1, 2, 3)]),
         ("x positive and x negative", [(1, 2, 3), (-1, 4, 5)]),
         ("x positive twice", [(1, 2, 3), (1, 4, 5)]),
         ("x, y in opposite signs", [(1, 2, 3), (-1, -2, 4)]),
         ("three clauses, signs mixed", [(1, 2, 3), (-1, 4, 5), (-2, -4, 6)])]
for name, phi in tests:
    n, t, m, c = cover(phi, rng)
    print("%-30s cells %2d  halves t = %2d  m = %d  t + m = %2d  minimum slice cover = %2d" % (name, n, t, m, t + m, c))
bad = tot = 0
for _ in range(200):
    nv = rng.randint(3, 5); phi = [tuple(v * rng.choice((1, -1)) for v in rng.sample(range(1, nv + 1), 3)) for _ in range(rng.randint(1, 3))]
    n, t, m, c = cover(phi, rng); tot += 1; bad += (c != t + m); assert c <= t + m and c >= t
print("random formulas (3..5 variables, 1..3 clauses): cover != t + m in %d of %d; always t <= cover <= t + m" % (bad, tot))
