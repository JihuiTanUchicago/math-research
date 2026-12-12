#!/usr/bin/env python3
"""Audit run 168: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 827 to 895 (rounds 618 to 626).
Standard library only.  python3 audits/scripts/audit_slice_strength_fq_r618_626.py
t1: round 622 example (nu(H) = 2, H^2 has a perfect matching), independent search.
t2: R128: tau(H) = min(m, VC(G)) + m by branching; tight labels for H and for H^2.
t3: R129: VC(G'') = N0 iff VC(G0) > t; part-1 size; degenerate case t = n - 1.
t4: round 618: Q >= bipartite matching by the explicit restriction (support check)."""
import itertools, random, sys
sys.setrecursionlimit(100000)

def tau(E):
    """minimum hitting set; E = list of tuples of hashable vertices."""
    E = [frozenset(e) for e in E]
    best = [len(E)]
    def rec(E, c):
        if c >= best[0]: return
        if not E:
            best[0] = c; return
        e = min(E, key=len)
        for v in e:
            rec([g for g in E if v not in g], c + 1)
    rec(E, 0); return best[0]

def nu(E, k):
    E = list(E); best = [0]
    def rec(i, used, c):
        if c + len(E) - i <= best[0]: return
        if i == len(E):
            best[0] = c; return
        e = E[i]
        if all((f, e[f]) not in used for f in range(k)):
            rec(i + 1, used | {(f, e[f]) for f in range(k)}, c + 1)
        rec(i + 1, used, c)
    rec(0, frozenset(), 0); return best[0]

def t1():
    H = [(0,0,1),(0,1,1),(0,2,2),(1,0,0),(1,2,2),(2,0,1),(2,1,2),(2,2,0),(2,2,1)]
    H2 = [tuple((e[f], g[f]) for f in range(3)) for e in H for g in H]
    verts = [(a, b) for a in range(3) for b in range(3)]
    def rec(i, used, ch):
        if i == 9: return ch
        for e in H2:
            if e[0] != verts[i] or (1, e[1]) in used or (2, e[2]) in used: continue
            r = rec(i + 1, used | {(1, e[1]), (2, e[2])}, ch + [e])
            if r: return r
    m = rec(0, frozenset(), [])
    assert nu(H, 3) == 2 and m and all(len({e[f] for e in m}) == 9 for f in range(3))
    print("t1 ok: nu(H) = 2, perfect matching of H^2 found (9 edges)")

def rand_col_graph(rng, nv, p):
    col = [rng.randrange(3) for _ in range(nv)]
    E = [(u, v) for u in range(nv) for v in range(u + 1, nv) if col[u] != col[v] and rng.random() < p]
    return col, E

def r128(col, E, t):
    """4-partite hypergraph of round 625; vertices are tagged tuples; returns edges as 4-tuples (part order 1..4)
    and the private position of each edge."""
    m = t + 1; H = []; priv = []
    for i in range(m):
        for (u, v) in E:
            e = [None] * 4; e[0] = ('z', i); e[1 + col[u]] = ('g', u); e[1 + col[v]] = ('g', v)
            f = [j for j in (1, 2, 3) if e[j] is None][0]; e[f] = ('p', i, u, v)
            H.append(tuple(e)); priv.append(f)
    for j in range(m):
        for s in range(2 * m):
            H.append((('a', j), ('s', j, s, 1), ('s', j, s, 2), ('s', j, s, 3))); priv.append(3)
    return H, priv

def labels(H, priv):
    """constant-sum 0 labels, injective per part: powers of 4 for non-private vertices, minus the rest for the private one."""
    lab = [dict() for _ in range(4)]; nxt = [1]
    for e, f in zip(H, priv):
        for j in range(4):
            if j != f and e[j] not in lab[j]:
                lab[j][e[j]] = 4 ** nxt[0]; nxt[0] += 1
    for e, f in zip(H, priv):
        assert e[f] not in lab[f]
        lab[f][e[f]] = -sum(lab[j][e[j]] for j in range(4) if j != f)
    for j in range(4):
        assert len(set(lab[j].values())) == len(lab[j])
    assert all(sum(lab[j][e[j]] for j in range(4)) == 0 for e in H)
    return lab

def t2():
    rng = random.Random(625); n = 0
    for _ in range(40):
        nv = rng.randrange(2, 6); col, E = rand_col_graph(rng, nv, 0.7)
        if not E: continue
        vc = tau(E)
        for t in range(0, 3):
            m = t + 1
            H, priv = r128(col, E, t)
            assert len(set(H)) == len(H)
            got = tau([tuple((j, e[j]) for j in range(4)) for e in H])
            assert got == min(m, vc) + m, (col, E, t, got)
            assert len({e[0] for e in H}) == 2 * m
            lab = labels(H, priv)
            if len(H) <= 12:   # tightness of the square: labels a + M b
                M = 4 * max(abs(x) for d in lab for x in d.values()) + 1
                for j in range(4):
                    vals = {lab[j][x] + M * lab[j][y] for x in lab[j] for y in lab[j]}
                    assert len(vals) == len(lab[j]) ** 2
            n += 1
    print("t2 ok: tau(H) = min(m, VC(G)) + m and tight labels on", n, "instances of round 625")

def r129_graph(n, E0, t):
    """G'' of round 626 with colour classes; returns (edges, colour dict, N0)."""
    Y = [('y', j) for j in range(n - t - 1)]
    col = {('v', u): 'A' for u in range(n)}; col.update({y: 'B' for y in Y}); E = []
    for (u, v) in E0:
        x, y = ('x', u, v), ('w', u, v); col[x] = 'B'; col[y] = 'C'
        E += [(('v', u), x), (x, y), (y, ('v', v))]
    for u in range(n):
        for yj in Y:
            x, y = ('x', u, yj), ('w', u, yj); col[x] = 'C'; col[y] = 'A'
            E += [(('v', u), x), (x, y), (y, yj)]
    assert all(col[a] != col[b] for a, b in E)
    partA = [v for v in col if col[v] == 'A'] + [e for e in E if {col[e[0]], col[e[1]]} == {'B', 'C'}]
    N0 = n + n * len(Y) + len(E0)
    assert len(partA) == N0
    return E, col, N0

def t3():
    rng = random.Random(626); n_ok = 0; deg = 0
    for _ in range(60):
        n = rng.randrange(2, 5)
        E0 = [(u, v) for u in range(n) for v in range(u + 1, n) if rng.random() < 0.5]
        vc0 = tau(E0) if E0 else 0
        for t in range(0, n):
            E, col, N0 = r129_graph(n, E0, t)
            vc = tau(E) if E else 0
            assert vc <= N0
            assert (vc == N0) == (vc0 > t), (n, E0, t, vc, N0)
            # part-1 vertices without any hyperedge (A-vertices isolated in G''): only possible when t = n - 1
            touched = {v for e in E for v in e}
            iso = [v for v in col if col[v] == 'A' and v not in touched]
            if iso:
                assert t == n - 1
                deg += 1
            n_ok += 1
    print("t3 ok: VC(G'') = N0 iff VC(G0) > t on", n_ok, "instances;", deg,
          "instances (all with t = n - 1) have part-1 vertices in no cell")
    # degenerate instance: G0 = two isolated vertices, t = 1: G'' empty, N0 = k = 2, tensor = 2 disjoint stars,
    # sr = 2 = asymptotic sr (two nonzero part-1 slices, matching of size 2), although VC(G0) = 0 <= t.
    E, col, N0 = r129_graph(2, [], 1)
    assert E == [] and N0 == 2
    print("   degenerate: n = 2, E0 = {}, t = 1: tensor is 2 disjoint stars, sr = asymptotic sr = 2 < 2k = 4 predicted for Q~")

def t4():
    # round 618: T = sum_e x_a y_b (z_c + w_e).  For a matching e_1..e_r of the projection to parts 1, 2,
    # restricting factor 3 by w_{e_i} -> g_i, all other basis vectors -> 0, and factors 1, 2 to the matched vertices
    # (others -> 0) leaves exactly sum_i x_{a_i} y_{b_i} g_i.
    rng = random.Random(618); n = 0
    for _ in range(200):
        H = list({(rng.randrange(3), rng.randrange(3), rng.randrange(3)) for _ in range(rng.randrange(2, 8))})
        P = sorted({(a, b) for a, b, c in H})
        r = nu(P, 2)
        # a maximum matching of P, lifted to edges of H
        best = None
        for S in itertools.combinations(P, r):
            if len({a for a, b in S}) == r and len({b for a, b in S}) == r: best = S; break
        lift = [next(e for e in H if e[:2] == s) for s in best]
        A = {e[0] for e in lift}; B = {e[1] for e in lift}
        img = {}
        for e in H:
            if e[0] in A and e[1] in B and e in lift:
                img[(e[0], e[1], lift.index(e))] = img.get((e[0], e[1], lift.index(e)), 0) + 1
        assert sorted(img) == sorted((e[0], e[1], i) for i, e in enumerate(lift)) and set(img.values()) == {1}
        n += 1
    print("t4 ok: explicit restriction to the unit tensor of size nu(projection) on", n, "instances of round 618")

if __name__ == "__main__":
    t1(); t2(); t3(); t4()
