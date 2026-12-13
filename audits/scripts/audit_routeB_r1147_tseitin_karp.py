#!/usr/bin/env python3
"""Audit run 190: table of round 1147 (Tseitin-Karp pairs) recomputed from the definition in
proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 6, without reading experiments/s40/r1147_tseitin_clique.py.
Standard library only."""
import itertools

def karp(base_edges, N, charge):
    inc = {v: [i for i, e in enumerate(base_edges) if v in e] for v in range(N)}
    assert all(len(inc[v]) == 3 for v in inc)
    verts = []
    for v in range(N):
        for bits in itertools.product((0, 1), repeat=3):
            if sum(bits) % 2 == charge[v]:
                verts.append((v, dict(zip(inc[v], bits))))
    m = len(verts)
    adj = [0] * m
    for a in range(m):
        for b in range(a + 1, m):
            va, fa = verts[a]; vb, fb = verts[b]
            if va != vb and all(fa[e] == fb[e] for e in fa if e in fb):
                adj[a] |= 1 << b; adj[b] |= 1 << a
    return m, adj

def omega(m, adj):
    best = 0
    def rec(cand, size):
        nonlocal best
        if size + bin(cand).count("1") <= best: return
        if cand == 0:
            best = max(best, size); return
        while cand:
            v = cand.bit_length() - 1
            if size + bin(cand).count("1") <= best: return
            cand &= ~(1 << v)
            rec(cand & adj[v], size + 1)
    rec((1 << m) - 1, 0)
    return best

def stats(m, adj):
    pc = lambda x: bin(x).count("1")
    e = sum(pc(a) for a in adj) // 2
    degs = sorted(set(pc(a) for a in adj))
    tri = sum(pc(adj[u] & adj[v]) for u in range(m) for v in range(u + 1, m) if adj[u] >> v & 1) // 3
    c4 = sum(pc(adj[u] & adj[v]) * (pc(adj[u] & adj[v]) - 1) // 2 for u in range(m) for v in range(u + 1, m)) // 2
    k4 = 0
    for u in range(m):
        for v in range(u + 1, m):
            if adj[u] >> v & 1:
                c = adj[u] & adj[v] & ~((1 << (v + 1)) - 1)
                while c:
                    w = c.bit_length() - 1; c &= ~(1 << w)
                    k4 += pc(adj[u] & adj[v] & adj[w] & ~((1 << (w + 1)) - 1))
    return dict(m=m, edges=e, degs=degs, tri=tri, c4=c4, k4=k4, omega=omega(m, adj))

BASES = {
    "K4": (4, list(itertools.combinations(range(4), 2))),
    "K3,3": (6, [(i, 3 + j) for i in range(3) for j in range(3)]),
    "Petersen": (10, [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
                 + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]),
}
for name, (N, E) in BASES.items():
    even = stats(*karp(E, N, [0] * N))
    odd = stats(*karp(E, N, [1] + [0] * (N - 1)))
    same = [k for k in even if even[k] == odd[k]]
    print(name, "even", even); print(name, "odd ", odd)
    print(name, "equal on:", same, "| differ on:", [k for k in even if even[k] != odd[k]])
