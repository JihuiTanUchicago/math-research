#!/usr/bin/env python3
"""Audit run 221, third unit: proofs/CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md.
Small-size checks of the combinatorial steps (not of the asymptotics, and not
of the two cited theorems). Standard library only.
Run: python3 audits/scripts/audit_affine_block_hosts_pass1.py
"""
import itertools, random
from math import comb, log2
random.seed(2210)


def family(q, R):
    X = list(range(R))
    V = [(x, y) for x in X for y in range(q)]
    lines = {(a, b): frozenset((x, (a * x + b) % q) for x in X) for a in range(q) for b in range(q)}
    return X, V, lines


def line_of(p1, p2, q):
    (x1, y1), (x2, y2) = p1, p2
    a = (y2 - y1) * pow(x2 - x1, -1, q) % q
    return (a, (y1 - a * x1) % q)


def t1():
    for q, R in ((5, 4), (7, 5), (11, 6), (13, 13)):
        X, V, lines = family(q, R)
        L = list(lines.items())
        assert all(len(Q) == R for _, Q in L)
        assert all(len(Q1 & Q2) <= 1 for (_, Q1), (_, Q2) in itertools.combinations(L, 2))
        for key, Q in L:                      # Section 2a: joining lines distinct and != l
            for v in V:
                if v in Q:
                    continue
                js = [line_of(v, u, q) for u in Q if u[0] != v[0]]
                assert len(set(js)) == len(js) and key not in js
                assert len(js) == R - 1       # exactly one point of Q in the column of v
        print("T1 q = %d, R = %d: %d blocks, pairwise intersections <= 1; joining lines of 2a distinct, "
              "different from l (R - 1 of them)" % (q, R, len(L)))


def t2():
    for q, R, k in ((5, 5, 4), (7, 4, 4), (5, 5, 5)):
        X, V, lines = family(q, R)
        m = len(V)
        cnt = {}; minL = {}
        for cols in itertools.combinations(X, k):
            for ys in itertools.product(range(q), repeat=k):
                K = sorted(zip(cols, ys))          # fixed ordering of V
                det = set(); free = []
                for i, p in enumerate(K):
                    if not any(p in lines[l] for l in det):
                        free.append(p)
                    for pp in K[:i]:
                        det.add(line_of(pp, p, q))
                r = len(free)
                assert r >= 2
                # no collinear triple among free points
                fl = [line_of(a, b, q) for a, b in itertools.combinations(free, 2)]
                assert len(set(fl)) == comb(r, 2)
                assert len(det) >= comb(r, 2)
                cnt[r] = cnt.get(r, 0) + 1
                minL[r] = min(minL.get(r, 10 ** 9), len(det))
        for r in sorted(cnt):
            bound = comb(k, r) * m ** r * (k * k * R) ** (k - r)
            assert cnt[r] <= bound
        print("T2 q = %d, R = %d, k = %d: k-sets by number of free points %s (all below binom(k,r) m^r (k^2 R)^(k-r));"
              " min number of lines %s >= binom(r,2)" % (q, R, k, sorted(cnt.items()), sorted(minL.items())))


def t3():
    done = 0; neigh_viol = 0; ineq_viol = 0; k2 = 0; ks = {}
    for trial in range(60):
        q, R = random.choice([(5, 4), (7, 5), (7, 4), (11, 5)])
        theta = random.choice([0.15, 0.3, 0.5, 0.8])
        X, V, lines = family(q, R)
        kept = {key: Q for key, Q in lines.items() if random.random() < theta}
        if len(kept) < 2:
            continue
        adj = lambda u, v: u[0] != v[0] and line_of(u, v, q) in kept
        # largest clique not contained in one block
        best = 1
        def ext(cl, cand):
            nonlocal best
            if len(cl) >= 2 and len(set(line_of(a, b, q) for a, b in itertools.combinations(cl, 2))) > 1:
                best = max(best, len(cl))
            for i, v in enumerate(cand):
                ext(cl + [v], [u for u in cand[i + 1:] if adj(u, v)])
        ext([], V)
        k = best + 1                      # every k-clique lies in one block
        ks[k] = ks.get(k, 0) + 1
        if k > R:
            continue
        N = len(kept); m = len(V)
        maxn = 0
        for key, Q in kept.items():
            for v in V:
                if v not in Q:
                    maxn = max(maxn, sum(1 for u in Q if adj(u, v)))
        if k >= 3:
            if maxn > k - 2:
                neigh_viol += 1
            b = {v: sum(1 for Q in kept.values() if v in Q) for v in V}
            assert (R - 1) * sum(x * x for x in b.values()) <= N * (R * (R - 1) + (m - R) * (k - 2))
            if N > m / R + m * (m - R) * (k - 2) / (R * R * (R - 1)) + 1e-9:
                ineq_viol += 1
            done += 1
        else:
            if maxn > k - 2:
                k2 += 1
    print("T3 thinned affine families: threshold k (largest crossing clique + 1) histogram %s; with 3 <= k <= R: %d "
          "families, neighbour bound k - 2 violated %d times, inequality of Section 4 violated %d times; "
          "k = 2: neighbour bound fails on %d families" % (sorted(ks.items()), done, neigh_viol, ineq_viol, k2))
    assert neigh_viol == 0 and ineq_viol == 0


def has_clique(n, edges, k):
    for S in itertools.combinations(range(n), k):
        if all((a, b) in edges for a, b in itertools.combinations(S, 2)):
            return True
    return False


def t4():
    c = 0
    for r, k0, k, R in ((4, 2, 4, 8), (4, 3, 4, 8), (5, 3, 5, 10), (4, 2, 3, 7), (5, 2, 5, 11)):
        pairs = list(itertools.combinations(range(r), 2))
        u = k - k0
        assert R - r - u >= 0
        for g in range(1 << len(pairs)):
            E = {pairs[i] for i in range(len(pairs)) if g >> i & 1}
            Ep = set(E)
            univ = list(range(r, r + u))
            for a in univ:
                for b in range(r):
                    Ep.add((b, a))
            for a, b in itertools.combinations(univ, 2):
                Ep.add((a, b))
            assert has_clique(R, Ep, k) == has_clique(r, E, k0)
            c += 1
    # outer padding: CLIQUE(m, k) inside CLIQUE(w, floor(w/2)), m = floor(w/2)
    for w, k in ((8, 3), (9, 3), (8, 2), (10, 4)):
        m = w // 2
        pairs = list(itertools.combinations(range(m), 2))
        for g in range(1 << len(pairs)):
            E = {pairs[i] for i in range(len(pairs)) if g >> i & 1}
            Ep = set(E)
            univ = list(range(m, m + m - k))
            for a in univ:
                for b in range(m):
                    Ep.add((b, a))
            for a, b in itertools.combinations(univ, 2):
                Ep.add((a, b))
            assert has_clique(w, Ep, w // 2) == has_clique(m, E, k)
            c += 1
    print("T4 inner and outer padding: %d graphs, padded graph has the large clique iff the original has the small one" % c)


def t5():
    # quadratic estimate: r log m <= (lam/2) binom(r,2) + (log m + lam/4)^2 / lam
    worst = 0
    for lam in (0.5, 1, 6.4, 20):
        for lm in (5, 50, 1000, 10 ** 6):
            for r in list(range(0, 2000)) + [int(4 * lm / lam) + d for d in range(-3, 4)]:
                if r < 0:
                    continue
                lhs = r * lm - lam / 2 * comb(r, 2)
                assert lhs <= (lm + lam / 4) ** 2 / lam + 1e-6
    # where does k^(8/7) overtake k log2(k^2 R) + k with R = 2k (all constants set to 1)
    x = 1
    while 2 ** (x / 7) <= 3 * x + 2:
        x += 1
    # exponents of Section 3
    for eta in (0.1, 0.5, 1.0):
        delta = eta / (8 * (2 + eta))
        assert abs((2 + eta) * (0.5 - delta) - (1 + 3 * eta / 8)) < 1e-12
    print("T5 quadratic estimate with explicit constant (log m + lambda/4)^2/lambda; exponent identity "
          "(2+eta)(1/2-delta) = 1 + 3 eta/8; with all constants set to 1, k^(8/7) > k log2(k^2 R) + k only "
          "from k = 2^%d (R = 2k), that is log2 m of the order 2^%d" % (x, x // 2))


if __name__ == "__main__":
    t1(); t2(); t3(); t4(); t5()
    print("ALL TESTS PASSED")
