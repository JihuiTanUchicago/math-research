#!/usr/bin/env python3
"""Audit run 223: CLIQUE_GRAPHIC_RANK_DUAL_CHATGPT.md. Independent re-implementation.
Reproduces the counts of Section 5 and tests Sections 1 to 3 exhaustively on all labeled graphs with m = 5
(and m = 6 for the counts). Standard library only."""
import itertools, sys

def setup(m):
    pairs = list(itertools.combinations(range(m), 2))
    idx = {p: e for e, p in enumerate(pairs)}
    return pairs, idx

def adj_of(x, m, pairs):
    A = [0] * m
    for e, (i, j) in enumerate(pairs):
        if x >> e & 1: A[i] |= 1 << j; A[j] |= 1 << i
    return A

def comps(A, m):
    comp = [0] * m; seen = 0; c = 0
    for v in range(m):
        if seen >> v & 1: continue
        S = 1 << v; fr = S
        while fr:
            nf = 0
            for u in range(m):
                if fr >> u & 1: nf |= A[u]
            fr = nf & ~S; S |= fr
        seen |= S; c += 1
        for u in range(m):
            if S >> u & 1: comp[u] = S
    return comp, c

def core(A, m, k):
    alive = (1 << m) - 1
    for _ in range(m):       # exactly the m rounds of the note (synchronous removal)
        new = 0
        for v in range(m):
            if alive >> v & 1 and bin(A[v] & alive).count("1") >= k - 1: new |= 1 << v
        alive = new
    return [A[v] & alive if alive >> v & 1 else 0 for v in range(m)]

def has_clique(A, m, k):
    for K in itertools.combinations(range(m), k):
        if all(A[u] >> v & 1 for u, v in itertools.combinations(K, 2)): return True
    return False

def F_order(Y, m, k, order, negR):
    """negR(i,j) -> bool : the value used for NOT R_ij. order: list of vertices."""
    comp, _ = comps(Y, m)
    pos = {v: t for t, v in enumerate(order)}
    rep = 0
    for i in range(m):
        ok = True
        for j in range(m):
            if pos[j] < pos[i] and not (negR(i, j) or (Y[i] >> j & 1)): ok = False; break
        if ok: rep |= 1 << i
    return any(bin(comp[v] & rep).count("1") >= k for v in range(m))

def orders(m, b):
    out = []
    for size in range(b + 1):
        for S in itertools.combinations(range(m), size):
            out.append([v for v in range(m) if v not in S] + list(S))
    return out

def multipartite_parts(Y, m, C):
    """C a component (bitmask). Return number of parts if complete multipartite, else 0."""
    vs = [v for v in range(m) if C >> v & 1]
    parts = set()
    for v in vs:
        non = (C & ~Y[v])            # v and its non-neighbours in C
        parts.add(non)
    # complete multipartite iff the sets 'non' partition C and each is independent
    tot = 0
    for P in parts:
        tot += bin(P).count("1")
        for v in vs:
            if P >> v & 1 and (C & ~Y[v]) != P: return 0
    return len(parts) if tot == len(vs) else 0

def run(m, ks, bs, full):
    pairs, idx = setup(m); n = len(pairs)
    for k in ks:
        cnt = [0, 0, 0, 0]
        ords = {b: orders(m, b) for b in bs}
        Hval = {b: [[0] * (1 << n) for _ in range(m)] for b in bs} if full else None
        rvals = [0] * (1 << n); Fb = {b: [0] * (1 << n) for b in bs}
        for x in range(1 << n):
            A = adj_of(x, m, pairs); Y = core(A, m, k)
            comp, c = comps(Y, m); r = m - c; rvals[x] = r
            cl = has_clique(A, m, k)
            # Section 1 rank formula and pseudo-complement
            assert r == sum(1 for i in range(m) if any(comp[i] >> j & 1 for j in range(i)))
            def rho_plus(i, j):
                Y2 = list(Y); Y2[i] |= 1 << j; Y2[j] |= 1 << i
                return m - comps(Y2, m)[1]
            rp = {(i, j): (rho_plus(i, j) if i != j else r) for i in range(m) for j in range(m)}
            for i in range(m):
                for j in range(m):
                    assert (not (comp[i] >> j & 1)) == (rp[(i, j)] >= r + 1)
            true_neg = lambda i, j: not (comp[i] >> j & 1)
            for b in bs:
                f = any(F_order(Y, m, k, o, true_neg) for o in ords[b])
                Fb[b][x] = int(f)
                assert (not f) or cl                      # no false positives
                if cl and b > 0:                          # condition (b)
                    for K in itertools.combinations(range(m), k):
                        if all(Y[u] >> v & 1 for u, v in itertools.combinations(K, 2)):
                            C = comp[K[0]]
                            B = [v for v in range(m) if C >> v & 1 and v not in K and any(not (Y[u] >> v & 1) for u in K)]
                            if len(B) <= b: assert f
                if full:
                    for i in range(m):
                        neg_i = lambda a, c2, i=i: (a != c2) and rp[(a, c2)] >= i + 1
                        Hval[b][i][x] = int(any(F_order(Y, m, k, o, neg_i) for o in ords[b]))
            f0 = Fb[0][x]
            mp = any(multipartite_parts(Y, m, comp[v]) >= k for v in range(m))
            if mp: assert f0 and all(F_order(Y, m, k, list(o), true_neg) for o in ([list(range(m)), list(range(m))[::-1]]))
            cnt[0] += 1; cnt[1] += cl; cnt[2] += f0; cnt[3] += mp
        print("m=%d k=%d: [graphs, positives, F_0 positives, multipartite-core positives] = %s" % (m, k, cnt), flush=True)
        if full:
            for b in bs:
                viol = 0
                for i in range(m):
                    H = Hval[b][i]
                    for x in range(1 << n):
                        if rvals[x] == i: assert H[x] == Fb[b][x]          # agreement on the fiber
                        for e in range(n):
                            if not x >> e & 1 and H[x] > H[x | 1 << e]: viol += 1   # monotone everywhere
                assert viol == 0
                for x in range(1 << n):
                    r = rvals[x]; s = 0
                    for i in range(m):
                        Ai = int(r >= i); Ai1 = int(r >= i + 1)
                        s += Ai1 | (Ai & Hval[b][i][x])
                    assert s == r + Fb[b][x]
                nonmono = sum(1 for x in range(1 << n) for e in range(n) if not x >> e & 1 and Fb[b][x] > Fb[b][x | 1 << e])
                print("   b=%d: H_i (NOT R_ij replaced by [rho(Y+ij) >= i+1]) monotone on all graphs, agrees with F_b on fiber i, sum B_i = r + F_b: OK; F_b itself has %d decreasing edge flips (%s monotone); F_b accepts %d" % (b, nonmono, "is" if nonmono == 0 else "is NOT", sum(Fb[b])), flush=True)

run(5, [3, 4], [0, 1, 2], True)
run(6, [3, 4, 5], [0], False)
