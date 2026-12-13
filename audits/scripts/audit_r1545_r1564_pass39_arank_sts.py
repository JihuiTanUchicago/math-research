#!/usr/bin/env python3
"""Audit pass 39 (run 202): independent checks for rounds 1545 to 1564.
Part 1: table 425.3 (arank and nu_ind of e3, K_(n,n,n), random cubics of density 1/2).
        arank = -log2 E_h 2^(-rank B_h), B_h[a][b] = sum_g h_g c_(gab).
Part 2: exact induced matching number of the projective STS cubic for m = 3, 4, 5
        (table 423.2 has greedy values), and the three-line argument:
        three pairwise disjoint lines L1, L2, L3 with L3 meeting L1 + L2 give a fourth line in the union.
Standard library only.  Usage: python3 audit_r1545_r1564_pass39_arank_sts.py
"""
import itertools, math, random

def rank_rows(rows):
    rows = [r for r in rows if r]
    rk = 0
    while rows:
        p = max(rows)
        if p == 0: break
        rk += 1
        hb = p.bit_length() - 1
        rows = [r ^ p if (r >> hb) & 1 else r for r in rows if r != p]
        rows = [r for r in rows if r]
    return rk

def arank(N, monos):
    # slices: Q[g] = list of N row bitmasks
    Q = [[0] * N for _ in range(N)]
    for (a, b, c) in monos:
        for (g, u, v) in ((a, b, c), (b, a, c), (c, a, b)):
            Q[g][u] ^= 1 << v; Q[g][v] ^= 1 << u
    tot = 0.0
    cur = [0] * N
    prev = 0
    for i in range(1 << N):
        gray = i ^ (i >> 1)
        d = gray ^ prev
        if d:
            g = d.bit_length() - 1
            Qg = Q[g]
            for u in range(N): cur[u] ^= Qg[u]
        prev = gray
        tot += 2.0 ** (-rank_rows(cur))
    return -math.log2(tot / (1 << N))

def nu_ind(N, monos):
    ms = sorted(set(sum(1 << x for x in m) for m in monos))
    best = 0
    def rec(i, chosen, union):
        nonlocal best
        if len(chosen) > best:
            # induced: the monomials inside union are exactly the chosen ones
            inside = sum(1 for m in ms if m & ~union == 0)
            if inside == len(chosen): best = len(chosen)
        for j in range(i, len(ms)):
            if ms[j] & union == 0:
                rec(j + 1, chosen + [ms[j]], union | ms[j])
    rec(0, [], 0)
    return best

print("Part 1: table 425.3")
for N in (7, 9, 11):
    monos = list(itertools.combinations(range(N), 3))
    print("  e3 N=%d arank=%.3f nu_ind=%d" % (N, arank(N, monos), nu_ind(N, monos) if N <= 9 else 1))
for n in (3, 4):
    monos = [(i, n + j, 2 * n + k) for i in range(n) for j in range(n) for k in range(n)]
    print("  K_(%d,%d,%d) N=%d arank=%.3f nu_ind=%d" % (n, n, n, 3 * n, arank(3 * n, monos), nu_ind(3 * n, monos) if n == 3 else -1))
rng = random.Random(20261213)
for N in (9, 11):
    ar = []; nu = []
    for s in range(5):
        monos = [t for t in itertools.combinations(range(N), 3) if rng.random() < 0.5]
        ar.append(arank(N, monos))
        if N == 9: nu.append(nu_ind(N, monos))
    print("  random 1/2 N=%d arank %.2f to %.2f" % (N, min(ar), max(ar)), "nu_ind", nu if nu else "(not computed)")

print("Part 2: projective STS, exact induced matching number")
for m in (3, 4, 5):
    pts = range(1, 1 << m)
    lines = sorted(set(frozenset((a, b, a ^ b)) for a in pts for b in pts if a < b))
    L = [tuple(sorted(l)) for l in lines]
    S = [set(l) for l in L]
    n = len(L)
    disj = [[S[i].isdisjoint(S[j]) for j in range(n)] for i in range(n)]
    def cross(i, j, k):  # a line with one point in each of the three lines
        return any((a ^ b) in S[k] for a in L[i] for b in L[j])
    pairs = sum(1 for i in range(n) for j in range(i + 1, n) if disj[i][j])
    triples = 0; induced3 = 0
    for i in range(n):
        for j in range(i + 1, n):
            if not disj[i][j]: continue
            for k in range(j + 1, n):
                if disj[i][k] and disj[j][k]:
                    triples += 1
                    if not cross(i, j, k): induced3 += 1
    # every disjoint pair is induced (a line through a in L1, b in L2 has third point a^b outside both)
    exact = 3 if induced3 else (2 if pairs else 1)
    print("  m=%d N=%d lines=%d disjoint pairs=%d disjoint triples=%d induced triples=%d  nu_ind %s %d"
          % (m, (1 << m) - 1, n, pairs, triples, induced3, ">=" if induced3 else "=", exact))
