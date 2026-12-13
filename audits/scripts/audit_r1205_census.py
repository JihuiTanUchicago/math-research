#!/usr/bin/env python3
"""Audit run 192: complete census behind the totals '224 K_k-saturated hosts; 64 with both margins >= 0' of
MILESTONE_B_FILTERS_CLAUDE.md Section 64 (round 1205).  Cay(Z_p, S), p prime in [13, 97], d in {3,4,5,6,8}, d | p - 1,
-1 a d-th power, S a union of r cosets of the d-th powers, 1 <= r < d; hosts with clique number w < 3 or w >= p // 2
are skipped (as in the author's enumeration); k = w + 1; saturated: every non-edge class has a K_(k-2) in the common
neighbourhood; margins: best edge class minus best non-edge class (codegree; edges inside the common neighbourhood).
Clique numbers by audits/scripts/audit_r1205_r1210_clique.c (exact branch and bound).
usage: python3 audit_r1205_census.py ./mc"""
import sys, itertools, subprocess
mc = sys.argv[1]
def w_of(vs, A):
    vs = list(vs)
    if not vs: return 0
    txt = "%d\n" % len(vs) + "\n".join("".join("1" if A[a][b] else "0" for b in vs) for a in vs) + "\n"
    return int(subprocess.run([mc], input=txt, capture_output=True, text=True).stdout.split()[-1])
def prim_root(p):
    fs = [q for q in range(2, p) if (p - 1) % q == 0]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fs))
rows = []; order = []
for p in [q for q in range(13, 98) if all(q % r for r in range(2, q))]:
    g = prim_root(p)
    for d in (3, 4, 5, 6, 8):
        if (p - 1) % d or ((p - 1) // d) % 2: continue
        cls = [{pow(g, d * e + c, p) for e in range((p - 1) // d)} for c in range(d)]
        for r in range(1, d):
            for C in itertools.combinations(range(d), r):
                Sset = set().union(*[cls[c] for c in C])
                A = [[((u - v) % p) in Sset for v in range(p)] for u in range(p)]
                N0 = [y for y in range(p) if A[0][y]]
                w = 1 + w_of(N0, A)
                if w < 3 or w >= p // 2: continue
                def cn(x): return [y for y in N0 if A[x][y]]
                non = [min(cls[c]) for c in range(d) if c not in C]; edg = [min(cls[c]) for c in C]
                if not all(w_of(cn(x), A) >= w - 1 for x in non): continue
                def tri(x):
                    c = cn(x); return sum(1 for a, b in itertools.combinations(c, 2) if A[a][b])
                m1 = max(len(cn(x)) for x in edg) - max(len(cn(x)) for x in non)
                m2 = max(tri(x) for x in edg) - max(tri(x) for x in non)
                rows.append((p, d, C, w + 1, m1, m2))
    print("p", p, "done: saturated so far", len(rows), "good so far", sum(1 for r in rows if r[4] >= 0 and r[5] >= 0), flush=True)
good = [r for r in rows if r[4] >= 0 and r[5] >= 0]
print("complete census, primes 13..97: saturated", len(rows), "; both margins >= 0:", len(good))
trunc = [r for r in rows if not (r[0] == 97 and (r[1] == 8 or (r[1] == 6 and r[2] == (1, 2, 3, 4, 5))))]
print("without p = 97, d = 8 and without (97, 6, omit class 0) [the part cut by the author's 480 s limit]:",
      len(trunc), sum(1 for r in trunc if r[4] >= 0 and r[5] >= 0))
print("p = 97, d = 8 hosts:", [(r[2], r[3], r[4], r[5]) for r in rows if r[0] == 97 and r[1] == 8])
print("k values among good hosts:", sorted({r[3] for r in good}))
print("good hosts with k >= 14:", [r for r in good if r[3] >= 14])
