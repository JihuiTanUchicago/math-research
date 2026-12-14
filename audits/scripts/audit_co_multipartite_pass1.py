#!/usr/bin/env python3
"""Second AI audit, run 226: proofs/CLIQUE_CO_MULTIPARTITE_TRADEOFF_CHATGPT.md (round 11)
T1 gadget of Section 2: omega(J(G)) = r + omega(G), all graphs on r <= 5 vertices; projection uses each x_ij once
T2 Section 4: the restriction of the block function H (q groups of b vertices, within-group edges 1,
   K = b floor(q/2)) computes CLIQUE(r, k0), r = b floor(q/6), for every 2 <= k0 <= r (exhaustive / sampled)
T3 Section 3: thinned affine plane over F_7, b = 2, h = 3, K = 6, within-group edges 1:
   CLIQUE(K) = OR of the block functions; negative control with a host violating the triangle property
T4 the integer inequalities of Sections 4 and 5 (p >= 0, room for the padding, 3l <= q, strip padding)
T5 comparison of exponents of Section 1
T6 strip host of Section 5 (tau >= 1/2): every nonvertical line has R points in the strip, lines share <= 1 point
Standard library only.  Usage: python3 audits/scripts/audit_co_multipartite_pass1.py
"""
import itertools, random
from fractions import Fraction as Fr

rnd = random.Random(2026121404)


def omega(nv, adj):
    """clique number; adj[v] = bitmask of neighbours"""
    best = 0

    def ext(cand, size):
        nonlocal best
        if size > best:
            best = size
        while cand:
            if size + bin(cand).count("1") <= best:
                return
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            ext(cand & adj[v], size + 1)
    ext((1 << nv) - 1, 0)
    return best


def has_clique(nv, adj, k):
    def ext(cand, size):
        if size == k:
            return True
        while cand:
            if size + bin(cand).count("1") < k:
                return False
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            if ext(cand & adj[v], size + 1):
                return True
        return False
    return ext((1 << nv) - 1, 0)


def mk(nv, edges):
    adj = [0] * nv
    for u, v in edges:
        assert u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def gadget_edges(r, G, A, B, C):
    """edges of J(G) on vertex names A[i], B[i], C[i]; G = set of pairs (i, j), i < j.
    Returns (edges, uses) where uses counts how often each variable x_ij is read."""
    E = []
    uses = {}
    for X in (A, B, C):
        E += [(X[i], X[j]) for i in range(r) for j in range(i + 1, r)]
    for i in range(r):
        for j in range(r):
            if i != j:                       # complement of a_i b_i, a_i c_i
                E.append((A[i], B[j]))
                E.append((A[i], C[j]))
            if i < j:                        # b_i c_j: complement of H_ij, i.e. the variable x_ij
                uses[(i, j)] = uses.get((i, j), 0) + 1
                if (i, j) in G:
                    E.append((B[i], C[j]))
            else:                            # i >= j: constant 1 (b_i c_i and b_i c_j, i > j, are non-edges of H')
                E.append((B[i], C[j]))
    return E, uses


def T1():
    tot = 0
    for r in range(1, 6):
        pairs = list(itertools.combinations(range(r), 2))
        A = list(range(r)); B = list(range(r, 2 * r)); C = list(range(2 * r, 3 * r))
        for bits in range(1 << len(pairs)):
            G = {pairs[i] for i in range(len(pairs)) if bits >> i & 1}
            E, uses = gadget_edges(r, G, A, B, C)
            assert all(c == 1 for c in uses.values()) and len(uses) == len(pairs)
            assert omega(3 * r, mk(3 * r, E)) == r + omega(r, mk(r, G))
            tot += 1
    print(f"T1 gadget: omega(J(G)) = r + omega(G) on all {tot} graphs with r <= 5; each x_ij read once, no negation")


def block_restriction(q, b, k0, G):
    """the 0/1 assignment of Section 4 on the block (q groups of b vertices); returns (nv, adj, K)"""
    h, l = q // 2, q // 6
    r, K = b * l, b * (q // 2)
    grp = lambda v: v // b
    A = list(range(0, r)); B = list(range(r, 2 * r)); C = list(range(2 * r, 3 * r))
    rest = list(range(3 * r, q * b))
    p = K - r - k0
    assert 0 <= p <= len(rest)
    pad = rest[:p] if rnd.random() < 0.5 else rnd.sample(rest, p)
    E, _ = gadget_edges(r, G, A, B, C)
    # gadget edges between vertices of the same pool: within-group ones are fixed constants 1 of H, the
    # others are cross edges fixed to 1; gadget edges between pools are always cross-group
    for (u, v) in E:
        if (u < r) != (v < r) or (u < 2 * r) != (v < 2 * r):
            assert grp(u) != grp(v)
    E += [(u, v) for u in pad for v in A + B + C]
    E += list(itertools.combinations(pad, 2))
    # unused vertices: cross-group edges 0, within-group edges 1 (constants of H)
    nv = q * b
    E += [(u, v) for u in range(nv) for v in range(u + 1, nv) if grp(u) == grp(v)]
    return nv, mk(nv, set((min(e), max(e)) for e in E)), K


def T2():
    tot = 0
    for (q, b, sample) in ((6, 2, None), (6, 3, None), (7, 3, None), (12, 2, None), (13, 2, None), (18, 1, None),
                           (6, 4, None), (12, 3, 150), (19, 2, 60)):
        r = b * (q // 6)
        pairs = list(itertools.combinations(range(r), 2))
        graphs = range(1 << len(pairs)) if sample is None else \
            [rnd.getrandbits(len(pairs)) | (rnd.getrandbits(len(pairs)) if rnd.random() < .5 else 0) for _ in range(sample)]
        for bits in graphs:
            G = {pairs[i] for i in range(len(pairs)) if bits >> i & 1}
            w = omega(r, mk(r, G))
            for k0 in range(2, r + 1):
                nv, adj, K = block_restriction(q, b, k0, G)
                assert has_clique(nv, adj, K) == (w >= k0), (q, b, k0, G)
                tot += 1
    print(f"T2 Section 4: H restricted = CLIQUE(r, k0) on {tot} (graph, k0) pairs, nine parameter sets (seven exhaustive)")


def T3():
    q, b, h = 7, 2, 3
    K = b * h
    pts = [(x, y) for x in range(q) for y in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = [frozenset(idx[(x, (s * x + c) % q)] for x in range(q)) for s in range(q) for c in range(q)]
    for a in range(len(lines)):
        for c in range(a + 1, len(lines)):
            assert len(lines[a] & lines[c]) <= 1

    def group_adj(sel):
        adj = [0] * (q * q)
        for L in sel:
            for u in lines[L]:
                for v in lines[L]:
                    if u != v:
                        adj[u] |= 1 << v
        return adj

    def triangle_property(sel):
        adj = group_adj(sel)
        masks = [sum(1 << u for u in lines[L]) for L in sel]
        for u in range(q * q):
            for v in range(u + 1, q * q):
                if adj[u] >> v & 1:
                    common = adj[u] & adj[v] & ~((1 << (v + 1)) - 1)
                    line = next(m for m in masks if m >> u & 1 and m >> v & 1)
                    if common & ~line:
                        return False
        return True

    def blow(sel, value):
        """value(L, u, v) in {0,1} for vertices u < v of different groups on the retained line L"""
        nv = q * q * b
        E = [(u, v) for u in range(nv) for v in range(u + 1, nv) if u // b == v // b]
        blocks = []
        for L in sel:
            vs = sorted(g * b + i for g in lines[L] for i in range(b))
            be = [(u, v) for u in vs for v in vs if u < v and u // b != v // b and value(L, u, v)]
            E += be
            blocks.append((vs, be))
        return nv, mk(nv, E), blocks

    def block_fn(vs, be):
        loc = {v: i for i, v in enumerate(vs)}
        E = [(loc[u], loc[v]) for u, v in be] + [(loc[u], loc[v]) for u in vs for v in vs if u < v and u // b == v // b]
        return has_clique(len(vs), mk(len(vs), E), K)

    hosts = 0
    checks = 0
    while hosts < 5:
        order = list(range(len(lines)))
        rnd.shuffle(order)
        sel = []
        for L in order[:30]:
            if triangle_property(sel + [L]):
                sel.append(L)
        if len(sel) < 8:
            continue
        hosts += 1
        # group cliques of size >= h lie in one line (maximal cliques)
        adj = group_adj(sel)
        masks = [sum(1 << u for u in lines[L]) for L in sel]
        assert omega(q * q, adj) == q
        for dens in (0.5, 0.8, 0.93, 0.97):
            for _ in range(4):
                tbl = {}
                plant = rnd.random() < 0.5
                pl = rnd.choice(sel)
                pg = set(rnd.sample(sorted(lines[pl]), h))

                def value(L, u, v):
                    if plant and L == pl and u // b in pg and v // b in pg:
                        return 1
                    return tbl.setdefault((u, v), int(rnd.random() < dens))
                nv, a2, blocks = blow(sel, value)
                glob = has_clique(nv, a2, K)
                loc = any(block_fn(vs, be) for vs, be in blocks)
                assert glob == loc
                if plant:
                    assert glob
                checks += 1
    # negative control: three lines forming a triangle (three slopes), only the three group pairs present
    tri = [0 * q + 0, 1 * q + 0, 2 * q + 1]        # slopes 0, 1, 2; pairwise intersections are three distinct points
    P = [next(iter(lines[tri[i]] & lines[tri[j]])) for i, j in ((0, 1), (0, 2), (1, 2))]
    assert len(set(P)) == 3 and not triangle_property(tri)
    nv, a2, blocks = blow(tri, lambda L, u, v: int(u // b in P and v // b in P))
    assert has_clique(nv, a2, K) and not any(block_fn(vs, be) for vs, be in blocks)
    print(f"T3 Section 3 over F_7 (b = 2, 98 vertices, K = 6): 5 thinned hosts with the triangle property; "
          f"CLIQUE(K) = OR of block functions on {checks} assignments; negative control (triangle of lines) detected")


def T4():
    for q in range(6, 3000):
        h, l = q // 2, q // 6
        assert h >= 2 * l and h + 2 * l <= q and 3 * l <= q
        for b in (1, 2, 7):
            K, r = b * h, b * l
            for k0 in (2, r):
                if k0 <= r:
                    p = K - r - k0
                    assert 0 <= p <= b * (q - 3 * l)
    for R in range(4, 3000):
        hh = R // 2
        for k0 in (2, hh):
            assert 0 <= hh - k0 <= R - hh        # universal padding inside a complete block of R vertices
    print("T4 integer inequalities of Sections 4, 5: OK for 6 <= q < 3000 (they hold for every q >= 6, not only large q)")


def T5():
    for i in range(1, 1000):
        tau = Fr(i, 1000)
        new = (1 - tau) / 4
        if tau < Fr(1, 3):
            assert new > max(Fr(1, 6), Fr(1, 4) - tau / 2)
        if Fr(1, 3) <= tau < Fr(1, 2):
            assert new == min(tau / 2, (1 - tau) / 4)
    print("T5 exponents: (1-tau)/4 > max(1/6, 1/4 - tau/2) exactly for 0 < tau < 1/3; equals the round-10 exponent on [1/3, 1/2)")


def T6():
    for q, R in ((7, 5), (11, 4), (13, 13)):
        cols = rnd.sample(range(q), R)
        lines = [frozenset((x, (s * x + c) % q) for x in cols) for s in range(q) for c in range(q)]
        assert all(len(L) == R for L in lines)
        assert all(len(lines[a] & lines[c]) <= 1 for a in range(len(lines)) for c in range(a + 1, len(lines)))
    print("T6 strip hosts: every nonvertical line meets the strip in R points; two lines share at most one point")


if __name__ == "__main__":
    T1(); T2(); T3(); T4(); T5(); T6()
    print("all tests passed")
