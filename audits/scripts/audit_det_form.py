#!/usr/bin/env python3
"""Second AI audit, run 133: independent tests for proofs/DET_FORM_CLAUDE.md (R675, R676).
T1  Lemma DET-FORM with n = D + 3 variables, full ANF of g (degree <= 2 and every quadratic coefficient),
    including degenerate directions (zero, repeated, sums).
T2  Section 6 (flattening) in a setting wider than the author's check: unequal parts, several tau at s = 6,
    leftover vertices outside the parts and a planted set K whose incident edges are conditioned.
T3  negative control: the formula with one tau dropped must disagree somewhere.
Standard library only.  Usage: python3 audit_det_form.py
"""
import random, itertools, sys
rnd = random.Random(133)

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r
def det(rows):
    return 1 if rank(rows) == len(rows) else 0

def moebius(tt, n):
    a = list(tt)
    for i in range(n):
        b = 1 << i
        for x in range(1 << n):
            if x & b: a[x] ^= a[x ^ b]
    return a

def T1():
    tot = bad = 0
    for D in (2, 3, 4, 5, 6):
        n = D + 3; k = D - 2
        for trial in range(30 if D < 6 else 10):
            # random ANF of degree <= D, dense in the top degree
            anf = [0] * (1 << n)
            for m in range(1 << n):
                w = bin(m).count('1')
                if w <= D and rnd.random() < (0.6 if w == D else 0.4): anf[m] = 1
            tt = moebius(anf, n)          # zeta = Moebius over F2
            mode = trial % 5
            hs = [rnd.randrange(1 << n) for _ in range(k)]
            if k >= 1 and mode == 1: hs[0] = 0
            if k >= 2 and mode == 2: hs[1] = hs[0]
            if k >= 3 and mode == 3: hs[2] = hs[0] ^ hs[1]
            sums = []
            for S in range(1 << k):
                v = 0
                for j in range(k):
                    if S >> j & 1: v ^= hs[j]
                sums.append(v)
            g = [0] * (1 << n)
            for x in range(1 << n):
                t = 0
                for v in sums: t ^= tt[x ^ v]
                g[x] = t
            ganf = moebius(g, n)
            for m in range(1 << n):
                w = bin(m).count('1')
                if w > 2:
                    tot += 1
                    if ganf[m]: bad += 1
            for e in range(n):
                for f in range(e + 1, n):
                    pred = 0
                    for m in range(1 << n):
                        if anf[m] and bin(m).count('1') == D and m >> e & 1 and m >> f & 1:
                            rest = [i for i in range(n) if m >> i & 1 and i not in (e, f)]
                            rows = [sum(((hs[j] >> i) & 1) << j for j in range(k)) for i in rest]
                            pred ^= det(rows)
                    tot += 1
                    if pred != ganf[(1 << e) | (1 << f)]: bad += 1
    print("T1 lemma, n = D + 3, D = 2..6, degenerate directions included: checks", tot, "failures", bad)
    return bad

def clique_parity(adj, s, nv):
    # parity of the number of s-cliques; adj[v] bitmask of neighbours
    def rec(cand, need):
        if need == 0: return 1
        c = 0
        while cand:
            lb = cand & -cand; v = lb.bit_length() - 1; cand ^= lb
            if need == 1: c ^= 1
            else: c ^= rec(cand & adj[v], need - 1)   # cand now holds only vertices > v
        return c
    return rec((1 << nv) - 1, s)

def flat_instance(s, sizes, nleft, nK, entries, drop=False):
    parts = []; v = 0
    for sz in sizes:
        parts.append(list(range(v, v + sz))); v += sz
    left = list(range(v, v + nleft)); v += nleft
    K = list(range(v, v + nK)); v += nK
    nv = v
    part_of = {}
    for i, P in enumerate(parts):
        for x in P: part_of[x] = i
    free = [(a, b) for a in range(nv) for b in range(a + 1, nv)
            if a in part_of and b in part_of and part_of[a] != part_of[b]]
    idx = {e: i for i, e in enumerate(free)}
    def E(a, b): return idx[(min(a, b), max(a, b))]
    D = s * (s - 1) // 2; d0 = D - 2
    fixed = {}
    for a in range(nv):
        for b in range(a + 1, nv):
            if (a, b) not in idx:
                fixed[(a, b)] = 1 if (a in K and b in K) else rnd.randrange(2)
    hs = [rnd.getrandbits(len(free)) for _ in range(d0)]
    sums = [0] * (1 << d0)
    for S in range(1, 1 << d0):
        lb = S & -S
        sums[S] = sums[S ^ lb] ^ hs[lb.bit_length() - 1]
    def P(z):
        adj = [0] * nv
        for (a, b), val in fixed.items():
            if val: adj[a] |= 1 << b; adj[b] |= 1 << a
        for i, (a, b) in enumerate(free):
            if z >> i & 1: adj[a] |= 1 << b; adj[b] |= 1 << a
        return clique_parity(adj, s, nv)
    def hrow(g): return sum(((hs[j] >> g) & 1) << j for j in range(d0))
    bad = 0; done = 0
    cells = [(p1, p2, p3, p4) for p1 in parts[0] for p2 in parts[1] for p3 in parts[2] for p4 in parts[3]]
    rnd.shuffle(cells)
    for (p1, p2, p3, p4) in cells[:entries]:
        e = E(p1, p3); f = E(p2, p4)
        truth = 0
        for T in (0, 1 << e, 1 << f, (1 << e) | (1 << f)):
            for S in range(1 << d0):
                truth ^= P(T ^ sums[S])
        pred = 0
        taus = list(itertools.product(*parts[4:]))
        if drop: taus = taus[1:]
        for tau in taus:
            X = [p1, p2, p3, p4] + list(tau)
            edges = [E(a, b) for a, b in itertools.combinations(X, 2)]
            rows = [hrow(g) for g in edges if g not in (e, f)]
            assert len(rows) == d0
            pred ^= det(rows)
        done += 1
        if pred != truth: bad += 1
    return done, bad

def T2():
    tb = 0
    for (s, sizes, nl, nK, ent, rep) in [(4, (2, 2, 2, 2), 1, 2, 8, 4), (4, (3, 1, 2, 2), 2, 1, 6, 3),
                                         (5, (2, 2, 1, 2, 3), 1, 1, 4, 3), (5, (1, 2, 2, 1, 2), 1, 2, 4, 3),
                                         (6, (1, 1, 1, 1, 2, 2), 1, 1, 1, 3)]:
        d = b = 0
        for _ in range(rep):
            x, y = flat_instance(s, sizes, nl, nK, ent); d += x; b += y
        print("T2 flattening s =", s, "parts", sizes, "leftover", nl, "K", nK, ": entries", d, "mismatches", b)
        sys.stdout.flush(); tb += b
    return tb

def T3():
    d = b = 0
    for _ in range(6):
        x, y = flat_instance(5, (2, 2, 1, 2, 3), 1, 1, 4, drop=True); d += x; b += y
    print("T3 negative control (one tau dropped, s = 5): entries", d, "mismatches", b, "(must be > 0)")
    return 0 if b > 0 else 1

if __name__ == "__main__":
    r = T1() + T2() + T3()
    print("ALL OK" if r == 0 else "FAILURES")
