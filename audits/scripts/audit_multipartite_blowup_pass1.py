#!/usr/bin/env python3
"""Second AI audit, run 225: proofs/CLIQUE_MULTIPARTITE_BLOWUP_TRADEOFF_CHATGPT.md (round 10)
T1 colour-coding probability and the size of the covering family (exact, small sizes)
T2 padding restriction h -> h0 inside a q-partite block (exhaustive, small sizes)
T3 blow-up of a thinned affine plane over F_5: blocks are edge-disjoint and CLIQUE = OR of the block functions
T4 the inequality j log M <= (lambda/2) binom(j,2) + O(log^2 M) and the exponent of the non-rich count
T5 comparison of the exponents of Section 4
Standard library only.  Usage: python3 audits/scripts/audit_multipartite_blowup_pass1.py
"""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb, factorial

rnd = random.Random(2026121403)


def falling(a, k):
    out = 1
    for i in range(k):
        out *= a - i
    return out


def T1():
    cases = 0
    for L in range(2, 5):
        for b in range(1, 4):
            r = L * b
            if r > 8:
                continue
            for k0 in range(2, L + 1):
                # exact probability by enumeration of all balanced partitions (as assignments of slots)
                S = list(range(k0))                      # the fixed k0-set is {0..k0-1}
                good = tot = 0
                # a balanced partition = a permutation of the r vertices into r slots; slot s belongs to group s // b
                # it suffices to enumerate the injective placements of the k0 vertices (all equally likely)
                for slots in itertools.permutations(range(r), k0):
                    tot += 1
                    good += len({s // b for s in slots}) == k0
                pr = Fr(good, tot)
                assert pr == Fr(falling(L, k0) * b ** k0, falling(r, k0))
                assert pr >= Fr(falling(L, k0), L ** k0) >= Fr(factorial(k0), k0 ** k0)
                assert factorial(k0) / k0 ** k0 >= math.exp(-k0)
                cases += 1
    for k0 in range(2, 60):
        assert factorial(k0) / k0 ** k0 >= math.exp(-k0)
        for r in (10, 10 ** 3, 10 ** 9):
            J = math.ceil(math.exp(k0) * (k0 * math.log(r) + 1))
            # union bound: r^k0 (1 - e^-k0)^J < 1, in logarithms
            assert k0 * math.log(r) + J * math.log1p(-math.exp(-k0)) < 0
            assert math.log2(J + 1) <= 1.5 * k0 + math.log2(k0 * math.log(r) + 2) + 1
    print(f"T1 colour coding: Pr[colourful] = (L)_k0 b^k0/(r)_k0 >= (L)_k0/L^k0 >= k0!/k0^k0 >= e^-k0 on {cases} exact "
          f"cases; J = ceil(e^k0 (k0 ln r + 1)) partitions suffice (union bound) for k0 < 60")


def has_clique(nv, adj, k):
    def ext(cand, size):
        if size == k:
            return True
        while cand:
            v = cand & -cand
            cand ^= v
            i = v.bit_length() - 1
            if ext(cand & adj[i], size + 1):
                return True
        return False
    return ext((1 << nv) - 1, 0)


def T2():
    tot = 0
    for q, b, k, k0 in ((4, 2, 3, 2), (5, 1, 3, 2), (5, 1, 4, 3), (4, 2, 2, 2), (5, 2, 4, 2)):
        nv = q * b
        grp = lambda v: v // b
        reserved = list(range(k - k0))                    # reserved groups; padding vertex = first vertex of the group
        pad = [g * b for g in reserved]
        active = [v for v in range(nv) if grp(v) >= k - k0]
        var_edges = [(u, v) for u, v in itertools.combinations(active, 2) if grp(u) != grp(v)]
        L = q - k + k0
        assert L >= k0
        masks = range(1 << len(var_edges)) if len(var_edges) <= 12 else [rnd.getrandbits(len(var_edges)) for _ in range(1500)]
        for mask in masks:
            adj = [0] * nv
            adj0 = [0] * nv
            for i, (u, v) in enumerate(var_edges):
                if mask >> i & 1:
                    adj[u] |= 1 << v; adj[v] |= 1 << u
                    adj0[u] |= 1 << v; adj0[v] |= 1 << u
            for p in pad:                                    # padding: joined to the other padding and to all active
                for v in pad + active:
                    if v != p:
                        adj[p] |= 1 << v; adj[v] |= 1 << p
            # no edge inside a group (check), other reserved vertices isolated
            assert all(not (adj[u] >> v & 1) for u, v in itertools.combinations(range(nv), 2) if grp(u) == grp(v))
            assert has_clique(nv, adj, k) == has_clique(nv, adj0, k0)
            tot += 1
    print(f"T2 padding inside a block: h restricted equals the k0-clique function of the active groups on {tot} graphs "
          f"(five parameter sets, three exhaustive)")


def T3():
    q, b = 5, 2
    pts = [(x, y) for x in range(q) for y in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = [[idx[(x, (a * x + c) % q)] for x in range(q)] for a in range(q) for c in range(q)]   # nonvertical
    # two distinct lines share at most one point
    assert all(len(set(l1) & set(l2)) <= 1 for l1, l2 in itertools.combinations(lines, 2))
    found = 0
    tested = 0
    for attempt in range(400):
        ret = [l for l in lines if rnd.random() < 0.3]
        if len(ret) < 4:
            continue
        gadj = [0] * len(pts)
        for l in ret:
            for u, v in itertools.combinations(l, 2):
                gadj[u] |= 1 << v; gadj[v] |= 1 << u
        # host property for k = 3: every triangle of the group graph lies in a retained line
        ok = True
        for u, v, w in itertools.combinations(range(len(pts)), 3):
            if gadj[u] >> v & 1 and gadj[u] >> w & 1 and gadj[v] >> w & 1:
                if not any(u in l and v in l and w in l for l in ret):
                    ok = False
                    break
        if not ok:
            continue
        found += 1
        # blow-up: vertex (g, i) = g*b + i
        nv = len(pts) * b
        blocks = []
        for l in ret:
            es = [(g1 * b + i, g2 * b + j) for g1, g2 in itertools.combinations(l, 2) for i in range(b) for j in range(b)]
            blocks.append(es)
        allv = [e for es in blocks for e in es]
        assert len(allv) == len(set(allv))                    # edge-variable sets are disjoint
        for k in (3, 4):
            for _ in range(6):
                dens = rnd.choice((0.3, 0.5, 0.8))
                adj = [0] * nv
                per_block = []
                for es in blocks:
                    badj = [0] * nv
                    for u, v in es:
                        if rnd.random() < dens:
                            adj[u] |= 1 << v; adj[v] |= 1 << u
                            badj[u] |= 1 << v; badj[v] |= 1 << u
                    per_block.append(badj)
                assert has_clique(nv, adj, k) == any(has_clique(nv, ba, k) for ba in per_block)
                tested += 1
        if found >= 12:
            break
    print(f"T3 blow-up over F_5 (b = 2, 50 vertices): {found} thinned hosts with the triangle property; blocks "
          f"edge-disjoint; CLIQUE(k) = OR of the block functions for k = 3, 4 on {tested} random graphs")


def T4():
    for lam in (1.0, 3.0, 10.0):
        for a in (5.0, 40.0, 400.0):               # a = log M
            best = max(j * a - lam / 2 * comb(j, 2) for j in range(0, 5000))
            assert best <= a * a / lam + a / 2 + lam / 16 + 1e-9
    # exponent of the non-rich count, with the unknown constant c1 set to 1 and theta = 2^-lam
    print("T4: max_j [ j log M - (lambda/2) binom(j,2) ] <= (log M)^2/lambda + (log M)/2 + lambda/16: OK")
    for lam in (4.0, 20.0):
        first = None
        for e in range(4, 400):
            q = 2.0 ** e
            k = q / 2
            M = q * q
            expo = k + (math.log2(M)) ** 2 / lam + math.log2(M) + k * math.log2(k * k * q) - lam / 2 * k ** (8 / 7)
            if expo + math.log2(k + 1) < 0 and first is None:
                first = e
        print(f"T4: with c1 = 1, lambda = {lam:g}: the bound on the exponent of the non-rich count becomes negative from q = 2^{first}")


def T5():
    for i in range(1, 100):
        tau = i / 200          # 0 < tau < 1/2
        new = min(tau / 2, (1 - tau) / 4)
        disjoint = 0.25 - tau / 2
        complete = 0.125
        if 0.25 < tau < 0.5:
            assert new > max(disjoint, complete)
        if tau <= 0.25:
            assert disjoint >= new - 1e-15
        assert abs(new - (tau / 2 if tau <= 1 / 3 else (1 - tau) / 4)) < 1e-15
    print("T5 exponents: min(tau/2, (1-tau)/4) > max(1/4 - tau/2, 1/8) exactly for 1/4 < tau < 1/2; for tau <= 1/4 the "
          "disjoint-block exponent is at least as large")


T1(); T2(); T3(); T4(); T5()
print("all tests passed")
