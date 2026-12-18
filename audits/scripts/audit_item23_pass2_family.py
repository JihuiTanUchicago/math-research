#!/usr/bin/env python3
"""Audit pass 2, row 23: Claim X on a family of 7-vertex graphs G whose complement H is 4-chromatic without K4:
H = Moser spindle plus at most two extra edges, or the 5-wheel plus a seventh vertex with any neighbourhood
(K4-free ones only; with a K4 in H, alpha(G) >= 4 and sigma_mod >= 2 is already proved by R031).
Writes the export of every case with dim Ann <= 23 to stdout for audit_item23_pass2_search.c.
Second AI audit; not a proof."""
import sys, itertools
LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 23     # python3 audit_item23_pass2_family.py 25 : all 16 graphs (about 3 min)
sys.argv = sys.argv[:1]
import audit_item23 as A
import audit_item23_pass2_export as X

MOSER = X.MOSER
W5 = sorted(tuple(sorted((i, (i + 1) % 5))) for i in range(5)) + [(i, 5) for i in range(5)]
def k4free(N, E):
    S = set(E)
    return not any(all(q in S for q in itertools.combinations(c, 2)) for c in itertools.combinations(range(N), 4))
def canon(N, E):
    # cheap isomorphism invariant only (sorted degree sequence + sorted neighbour-degree multisets); used to thin the list
    deg = [0] * N
    for a, b in E: deg[a] += 1; deg[b] += 1
    return (len(E), tuple(sorted((deg[v], tuple(sorted(deg[b if a == v else a] for a, b in E if v in (a, b)))) for v in range(N))))
Hs = {}
non = [q for q in itertools.combinations(range(7), 2) if q not in set(MOSER)]
for k in (0, 1, 2):
    for extra in itertools.combinations(non, k):
        E = sorted(set(MOSER) | set(extra))
        if k4free(7, E): Hs.setdefault(canon(7, E), ("Moser+%s" % (list(extra),), E))
for nb in range(64):
    E = sorted(W5 + [(v, 6) for v in range(6) if nb >> v & 1])
    if k4free(7, E): Hs.setdefault(canon(7, E), ("W5+v%s" % ([v for v in range(6) if nb >> v & 1],), E))
skipped = 0
for key in sorted(Hs):
    name, E = Hs[key]
    G = X.comp(7, E)
    assert not A.complement_3colourable(7, G)
    X.CASES[name.replace(" ", "")] = (7, G)
    import io, contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): X.export(name.replace(" ", ""))
    d = int(buf.getvalue().split()[1])
    if d <= LIMIT: sys.stdout.write(buf.getvalue())
    else: skipped += 1; sys.stderr.write("skipped %s: dim Ann %d\n" % (name, d))
sys.stderr.write("%d graphs H (distinct invariants), %d skipped\n" % (len(Hs), skipped))
