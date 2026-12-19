#!/usr/bin/env python3
"""Auditor script, pass 2 of sections 69 to 73 of
proofs/R034_GENERALIZATION_CLAUDE_01.md (run 291).  Written from the
statements; shares no code with r410.py, r428.py to r430.py nor with the
pass 1 script (vectors are Python integers here).  Standard library only.

usage:
  ... E p lam      kernel of P -> Tr(P P') for every binomial P' up to
                   translation, by kind (sharing two types / sharing same
                   type / disjoint); compares with R064 (two types) and with
                   the auditor's normal form for the same type
  ... F p lam k    EXHAUSTIVE replacement of the hill climbing of section 69:
                   every binomial P' up to translation, every valid P with
                   1 <= |P| <= k; histogram of the number of covered rows by
                   |P|, also restricted to the P with |P| <= |P + P'| (P and
                   P + P' are both valid and cover the same rows)
"""
import sys, itertools
from collections import Counter, defaultdict
sys.dont_write_bytecode = True

class Model:
    def __init__(s, p, lam):
        s.p = p; s.sh = (1, 1, lam % p)
        s.monos = [(G * p + i, H * p + j) for G, H in ((0, 1), (0, 2), (1, 2)) for i in range(p) for j in range(p)]
        s.c3 = {}; s.c4 = {}
        s.rowbit = [1 << s.cls(s.c3, (a0, p + a0 * 0 + a, 2 * p + a)) for a0 in (0,) for a in range(p)]
        # generators: G[m][t] = bit of the cubic class [m t]
        s.G = {m: [0 if t in m else 1 << s.cls(s.c3, m + (t,)) for t in range(3 * p)] for m in s.monos}
    def act(s, v, j):
        G = v // s.p; return G * s.p + (v % s.p + j * s.sh[G]) % s.p
    def cls(s, d, vs):
        best = min(tuple(sorted(s.act(v, j) for v in vs)) for j in range(s.p))
        return d.setdefault(best, len(d))
    def sig(s, m, Pp):
        r = 0
        for n in Pp:
            if not set(m) & set(n): r ^= 1 << s.cls(s.c4, m + n)
        return r
    def tr(s, m, j): return tuple(sorted((s.act(m[0], j), s.act(m[1], j))))
    def binomials(s):
        """one representative of every translation orbit of pairs {a, b}"""
        seen = set()
        for a, b in itertools.combinations(s.monos, 2):
            key = min(tuple(sorted((s.tr(a, j), s.tr(b, j)))) for j in range(s.p))
            if key in seen: continue
            seen.add(key); yield key

def reduce_into(basis, v):
    while v:
        h = v.bit_length() - 1
        w = basis.get(h)
        if w is None: basis[h] = v; return True
        v ^= w
    return False

def in_span(basis, v):
    while v:
        w = basis.get(v.bit_length() - 1)
        if w is None: return False
        v ^= w
    return True

def kind(p, a, b):
    if not set(a) & set(b): return 'disjoint'
    return 'sharing, two types' if {v // p for v in a} != {v // p for v in b} else 'sharing, same type'

def testE(p, lam):
    M = Model(p, lam); idx = {m: i for i, m in enumerate(M.monos)}
    dims = defaultdict(Counter); nform = 0
    for a, b in M.binomials():
        Pp = (a, b); kd = kind(p, a, b)
        S = {m: M.sig(m, Pp) for m in M.monos}
        basis = {}; r = sum(reduce_into(basis, v) for v in S.values() if v)
        dim = 3 * p * p - r
        dims[kd][dim] += 1
        if kd == 'disjoint': continue
        s = (set(a) & set(b)).pop(); x = (set(a) - {s}).pop(); y = (set(b) - {s}).pop()
        mk = lambda u, v: (u, v) if u < v else (v, u)
        GS, GX, GY = s // p, x // p, y // p
        pred = []
        if kd == 'sharing, two types':
            for G in (GX, GY):
                for k in range(p): pred.append([mk(s, G * p + k)])
            pred.append([mk(x, y)])
            for k in range(p):
                if GS * p + k != s: pred.append([mk(GS * p + k, x), mk(GS * p + k, y)])
            want = (7 * p - 1) // 2
        else:
            GT = 3 - GS - GX
            for G in (GX, GT):
                for k in range(p): pred.append([mk(s, G * p + k)])
            for G in (GS, GT):
                for k in range(p):
                    if G * p + k != s: pred.append([mk(G * p + k, x), mk(G * p + k, y)])
            want = (9 * p - 3) // 2
        for f in range(1, (p - 1) // 2 + 1):
            pred.append([M.tr(m, e) for e in (f, -f) for m in Pp])
        assert len(pred) == want
        # predicted vectors are valid and independent
        ib = {}
        for g_ in pred:
            t = 0; w = 0
            for m in g_: t ^= S[m]; w ^= 1 << idx[m]
            assert t == 0, ('predicted vector not valid', kd, Pp, g_)
            assert reduce_into(ib, w), ('predicted vectors dependent', kd, Pp)
        assert dim == want, ('kernel dimension', kd, Pp, dim, want)
        nform += 1
    print('E: p %d lambda %d' % (p, lam))
    for kd in sorted(dims):
        print('   %-20s %5d binomials up to translation; kernel dimensions %s' % (kd, sum(dims[kd].values()), dict(sorted(dims[kd].items()))))
    print('   normal form = kernel in all %d sharing binomials (two types: (7p-1)/2 = %d; same type: (9p-3)/2 = %d)' % (nform, (7 * p - 1) // 2, (9 * p - 3) // 2))

def testF(p, lam, k):
    M = Model(p, lam); N = M.monos; n = len(N)
    best = defaultdict(lambda: defaultdict(int)); cnt = defaultdict(Counter); ess = defaultdict(Counter); wit = {}
    nb = 0
    for a, b in M.binomials():
        Pp = (a, b); kd = kind(p, a, b); nb += 1
        S = [M.sig(m, Pp) for m in N]
        ab = {N.index(a), N.index(b)}
        base = {}
        for t in range(3 * p):
            v = M.G[a][t] ^ M.G[b][t]
            if v: reduce_into(base, v)
        def rows(P):
            bs = dict(base)
            for t in range(3 * p):
                v = 0
                for i in P: v ^= M.G[N[i]][t]
                if v: reduce_into(bs, v)
            return sum(in_span(bs, rb) for rb in M.rowbit)
        def rec(P):
            r = rows(P); sz = len(P)
            cnt[(kd, sz)][r] += 1
            # essential size: P and P + P' span the same space with P', hence cover the same rows
            if sz <= len(set(P) ^ ab): ess[(kd, sz)][r] += 1
            if r > best[kd][sz]:
                best[kd][sz] = r; wit[(kd, sz)] = (Pp, tuple(N[i] for i in P))
        by = defaultdict(list)
        for i in range(n): by[S[i]].append(i)
        for i in by.get(0, ()): rec((i,))
        if k >= 2:
            for L in by.values():
                for P in itertools.combinations(L, 2): rec(P)
        pairs = defaultdict(list)
        if k >= 3:
            for i in range(n):
                Si = S[i]
                for j in range(i + 1, n):
                    sj = Si ^ S[j]
                    if k >= 4: pairs[sj].append((i, j))
                    for l in by.get(sj, ()):
                        if l > j: rec((i, j, l))
        if k >= 4:
            for L in pairs.values():
                if len(L) < 2: continue
                for (i, j), (l, m) in itertools.combinations(L, 2):
                    # pairs are listed with i increasing, so i < l (or i == l); a valid 4-set
                    # occurs in three partitions into pairs: keep the one where the pair of the
                    # smallest index i contains the second smallest index
                    if j < l: rec((i, j, l, m))
    print('F: p %d lambda %d: %d binomials P\' up to translation, every valid P with |P| <= %d' % (p, lam, nb, k))
    for kd in sorted(best):
        for sz in sorted(best[kd]):
            print('   %-20s |P| = %d: %8d valid P, rows histogram %s; with |P| <= |P + P\'|: %s' % (kd, sz, sum(cnt[(kd, sz)].values()), dict(sorted(cnt[(kd, sz)].items())), dict(sorted(ess[(kd, sz)].items()))))
    for key in sorted(wit):
        if best[key[0]][key[1]] >= 3: print('   witness of %d rows, %s, |P| = %d: P\' = %s, P = %s' % (best[key[0]][key[1]], key[0], key[1], wit[key][0], wit[key][1]))

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if T == 'E': testE(p, lam)
    if T == 'F': testF(p, lam, int(sys.argv[4]))
