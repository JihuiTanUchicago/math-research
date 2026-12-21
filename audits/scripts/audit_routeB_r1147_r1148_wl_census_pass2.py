#!/usr/bin/env python3
"""Audit run 349 (row 26c-5zb, pass 2): the data of rounds 1147, 1148 that no earlier audit pass recomputed
(proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 6, 7): for the Tseitin-Karp pairs K(B, even), K(B, odd) on the
bases K4, K3,3, Petersen:
  (1) 1-WL (colour refinement) and 2-WL equivalence; 2-WL here is the folklore two-dimensional algorithm on
      ordered pairs (colour of (u,v) refined by the multiset over w of (c(u,w), c(w,v))), which is at least as
      strong as any other convention called 2-WL; as a control the same code is run on a pair it must separate
      (C6 against two triangles for 1-WL: equal; for 2-WL: different) and 3-WL is run on the K4 base (must
      separate, because the K4 counts differ);
  (2) Lemma TW / DEL as explicit maps: the flip of x_uv is checked to be an isomorphism K(B, c) -> K(B, c+e_u+e_v)
      for every edge uv, and K(B, even) - class(v) = K(B, odd with charge at v) - class(v) as labelled graphs,
      for every v; composing flips along a path gives the deletion isomorphism for every class;
  (3) census of induced 5-vertex and 6-vertex subgraphs on the K3,3 base (classes by orbit enumeration).
The graphs are built by karp() of audit_routeB_r1147_tseitin_karp.py (audit run 190, written from the definition);
experiments/s40 was not read.  Standard library only.  Run from audits/scripts.  About 1 minute.
"""
import itertools, os, sys, io, contextlib
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import audit_routeB_r1147_tseitin_karp as TK

def karp_labelled(E, N, charge):
    """same construction as TK.karp, but also returns the vertex labels (v, frozenset of (edge index, bit))"""
    inc = {v: [i for i, e in enumerate(E) if v in e] for v in range(N)}
    verts = []
    for v in range(N):
        for bits in itertools.product((0, 1), repeat=3):
            if sum(bits) % 2 == charge[v]:
                verts.append((v, tuple(zip(inc[v], bits))))
    m, adj = TK.karp(E, N, charge)
    return verts, adj

def adjset(adj):
    m = len(adj)
    return [[(adj[a] >> b) & 1 for b in range(m)] for a in range(m)]

def wl1(A1, A2):
    gs = [A1, A2]
    col = [[0] * len(A) for A in gs]
    while True:
        sig = [[(col[g][u], tuple(sorted(col[g][w] for w in range(len(A)) if A[u][w]))) for u in range(len(A))] for g, A in enumerate(gs)]
        names = {s: i for i, s in enumerate(sorted(set(sig[0]) | set(sig[1])))}
        new = [[names[s] for s in sg] for sg in sig]
        if Counter(new[0]) != Counter(new[1]): return False
        if len(set(new[0])) == len(set(col[0])) and len(set(new[1])) == len(set(col[1])): return True
        col = new

def wl2(A1, A2):
    gs = [A1, A2]
    col = [[[(2 if u == v else A[u][v]) for v in range(len(A))] for u in range(len(A))] for A in gs]
    ncol = 3
    while True:
        sig = []
        for g, A in enumerate(gs):
            n = len(A); c = col[g]
            ct = [[c[w][v] for w in range(n)] for v in range(n)]      # column access
            sig.append([[(c[u][v], tuple(sorted(zip(c[u], ct[v])))) for v in range(n)] for u in range(n)])
        allsig = set(s for sg in sig for row in sg for s in row)
        names = {s: i for i, s in enumerate(sorted(allsig))}
        new = [[[names[s] for s in row] for row in sg] for sg in sig]
        h = [Counter(x for row in g for x in row) for g in new]
        if h[0] != h[1]: return False
        if len(names) == ncol: return True
        ncol = len(names); col = new

def wl3(A1, A2):
    """folklore 3-dimensional WL on ordered triples (only used on 16-vertex graphs)"""
    gs = [A1, A2]
    def atp(A, t):
        return tuple((2 if t[i] == t[j] else A[t[i]][t[j]]) for i in range(3) for j in range(i + 1, 3))
    col = [{t: atp(A, t) for t in itertools.product(range(len(A)), repeat=3)} for A in gs]
    ncol = len(set(col[0].values()) | set(col[1].values()))
    while True:
        sig = []
        for g, A in enumerate(gs):
            n = len(A); c = col[g]
            sig.append({(a, b, d): (c[(a, b, d)], tuple(sorted((c[(w, b, d)], c[(a, w, d)], c[(a, b, w)]) for w in range(n))))
                        for (a, b, d) in c})
        names = {s: i for i, s in enumerate(sorted(set(sig[0].values()) | set(sig[1].values())))}
        new = [{t: names[s] for t, s in sg.items()} for sg in sig]
        if Counter(new[0].values()) != Counter(new[1].values()): return False
        if len(names) == ncol: return True
        ncol = len(names); col = new

def cyc(n): return [[1 if (a - b) % n in (1, n - 1) else 0 for b in range(n)] for a in range(n)]
def two_triangles():
    A = [[0] * 6 for _ in range(6)]
    for T in ((0, 1, 2), (3, 4, 5)):
        for a in T:
            for b in T:
                if a != b: A[a][b] = 1
    return A

print('controls: C6 vs 2 K3: 1-WL equal %s (must be True), 2-WL equal %s (must be False)' % (wl1(cyc(6), two_triangles()), wl2(cyc(6), two_triangles())))

for name, (N, E) in TK.BASES.items():
    ve, ae = karp_labelled(E, N, [0] * N)
    vo, ao = karp_labelled(E, N, [1] + [0] * (N - 1))
    Ae, Ao = adjset(ae), adjset(ao)
    r1, r2 = wl1(Ae, Ao), wl2(Ae, Ao)
    extra = ''
    if name == 'K4': extra = '; 3-WL equal: %s (must be False: K4 counts 8 / 0)' % wl3(Ae, Ao)
    print('%-8s m = %d: 1-WL equal: %s; 2-WL (folklore, pairs) equal: %s%s' % (name, len(ve), r1, r2, extra), flush=True)

    # (2) Lemma TW: flip of x_uv, as a map on labelled vertices
    def graph(charge):
        verts, adj = karp_labelled(E, N, charge)
        idx = {x: i for i, x in enumerate(verts)}
        return verts, adj, idx
    def flip(label, ei):
        v, asg = label
        return (v, tuple((e, b ^ 1) if e == ei else (e, b) for e, b in asg))
    ok_tw = True
    for trial_charge in ([0] * N, [1] + [0] * (N - 1)):
        V1, A1, I1 = graph(trial_charge)
        for ei, (u, v) in enumerate(E):
            c2 = list(trial_charge); c2[u] ^= 1; c2[v] ^= 1
            V2, A2, I2 = graph(c2)
            phi = [I2[flip(x, ei)] for x in V1]
            if sorted(phi) != list(range(len(V1))): ok_tw = False; continue
            for a in range(len(V1)):
                for b in range(len(V1)):
                    if ((A1[a] >> b) & 1) != ((A2[phi[a]] >> phi[b]) & 1): ok_tw = False
    # Lemma DEL: charge at v; outside class(v) the two labelled graphs coincide
    ok_del = True
    V0, A0, I0 = graph([0] * N)
    for v in range(N):
        c = [0] * N; c[v] = 1
        V1, A1, I1 = graph(c)
        keep0 = [x for x in V0 if x[0] != v]; keep1 = [x for x in V1 if x[0] != v]
        if keep0 != keep1: ok_del = False; continue
        for x in keep0:
            for y in keep0:
                if ((A0[I0[x]] >> I0[y]) & 1) != ((A1[I1[x]] >> I1[y]) & 1): ok_del = False
    print('%-8s Lemma TW: flip of every edge variable is an isomorphism K(B,c) -> K(B,c+e_u+e_v) (%d maps): %s; '
          'Lemma DEL: K(B,0) - class(v) = K(B,e_v) - class(v) for all %d v: %s' % (name, 2 * len(E), ok_tw, N, ok_del), flush=True)

# (3) censuses on the K3,3 base
def classes(k):
    prs = list(itertools.combinations(range(k), 2)); pid = {p: i for i, p in enumerate(prs)}
    gens = []
    for i in range(k - 1):
        perm = list(range(k)); perm[i], perm[i + 1] = perm[i + 1], perm[i]
        gens.append([pid[tuple(sorted((perm[a], perm[b])))] for a, b in prs])
    cls = {}
    for mask in range(1 << len(prs)):
        if mask in cls: continue
        cls[mask] = mask; st = [mask]
        while st:
            x = st.pop()
            for g in gens:
                y = 0
                for i in range(len(prs)):
                    if (x >> i) & 1: y |= 1 << g[i]
                if y not in cls: cls[y] = mask; st.append(y)
    return prs, cls

def census(A, k, prs, cls):
    cnt = Counter()
    for S in itertools.combinations(range(len(A)), k):
        mask = 0
        for i, (a, b) in enumerate(prs):
            if A[S[a]][S[b]]: mask |= 1 << i
        cnt[cls[mask]] += 1
    return cnt

N, E = TK.BASES['K3,3']
Ae = adjset(TK.karp(E, N, [0] * N)[1]); Ao = adjset(TK.karp(E, N, [1] + [0] * (N - 1))[1])
for k in (3, 4, 5, 6):
    prs, cls = classes(k)
    ce, co = census(Ae, k, prs, cls), census(Ao, k, prs, cls)
    keys = set(ce) | set(co)
    diff = [x for x in keys if ce[x] != co[x]]
    full = (1 << len(prs)) - 1
    print('K3,3 base, induced %d-vertex census: classes occurring %d (even) / %d (odd), union %d; classes with different counts: %d; '
          'K%d count %d / %d' % (k, len(ce), len(co), len(keys), len(diff), k, ce[cls[full]], co[cls[full]]), flush=True)
