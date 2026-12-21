#!/usr/bin/env python3
"""Audit run 352, row 26c-5zf, pass 2: the six circulant hosts quoted in Sections 61 and 63 of
MILESTONE_B_FILTERS_CLAUDE.md (rounds 1202, 1204), recomputed from the definitions by a third implementation:
clique number w, k = w + 1, K_k-saturation (every non-edge {0, j} has a K_(k-2) in the common neighbourhood),
codegree margin and rooted-triangle margin (max over edges at 0 minus max over non-edges at 0), and the twin
lemma (codegree of blob 0 with itself = degree > codegree with any adjacent blob)."""
def clique_number(adj, verts):
    best = 0
    def rec(cand, size):
        nonlocal best
        if size > best: best = size
        if size + bin(cand).count("1") <= best: return
        while cand:
            v = cand.bit_length() - 1; cand &= ~(1 << v)
            if size + 1 + bin(cand).count("1") < best: return
            rec(cand & adj[v], size + 1)
    rec(verts, 0); return best
HOSTS = [(17, [1, 2, 3, 4, 5, 8], 7, 0, 0), (18, [1, 2, 4, 5, 6, 7, 9], 7, 0, 1), (13, [1, 2, 3, 5], 5, 0, -2),
         (31, [1, 2, 3, 4, 6, 8, 12, 14, 15], 6, 1, 0), (33, [2, 3, 4, 6, 7, 10, 11, 12, 14, 16], 7, 1, 3),
         (35, [2, 5, 6, 7, 8, 9, 11, 13, 15, 16, 17], 8, 3, 12)]
ok = True
for n, S, k0, cm0, tm0 in HOSTS:
    S2 = set(S) | {n - s for s in S}
    adj = [sum(1 << ((v + s) % n) for s in S2) for v in range(n)]
    w = clique_number(adj, (1 << n) - 1); k = w + 1
    sat = True; ce = []; cn = []; te = []; tn = []
    for j in range(1, n):
        c = adj[0] & adj[j]
        cod = bin(c).count("1")
        tri = sum(bin(adj[v] & c).count("1") for v in range(n) if c >> v & 1) // 2
        if j in S2: ce.append(cod); te.append(tri)
        else:
            cn.append(cod); tn.append(tri)
            if clique_number(adj, c) < k - 2: sat = False
    cm = max(ce) - max(cn); tm = max(te) - max(tn)
    twin = all(c < len(S2) for c in ce)
    good = (k == k0 and sat and cm == cm0 and tm == tm0 and twin)
    ok &= good
    print("C_%d(%s): w = %d, k = %d, saturated %s, codegree margin %d, triangle margin %d, twin lemma %s -> %s"
          % (n, S, w, k, sat, cm, tm, twin, "as quoted" if good else "DIFFERS (quoted k = %d, margins %d, %d)" % (k0, cm0, tm0)))
print("all six hosts as quoted:", ok)
