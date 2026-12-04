#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 69 to 73
(data of sections 70, 71; reduction of section 72; normal form R064).
Independent of r410.py, r428.py to r430.py.  Python 3 standard library only.

usage: audit_r034_claude_sec69_73.py A p lam      complete test of R064
       audit_r034_claude_sec69_73.py B p lam k    table of section 70
       audit_r034_claude_sec69_73.py C p lam      counts of section 71
       audit_r034_claude_sec69_73.py D p lam n    random normal forms, translates

Test A.  The map P -> Tr(P P') is F2-linear in the indicator vector of P
(3 p^2 cross monomials).  For P' = s(x + y), s, x, y in three groups, R064
says that its kernel is spanned by
    s l (l in the two other groups; 2p vectors),  x y  (1),
    s'(x + y), s' != s in the group of s  (p - 1),
    g^f P' + g^-f P', f = 1 .. (p-1)/2   ((p-1)/2)
(pairwise disjoint supports, hence independent).  The script checks that
each of them is valid and that rank(map) = 3 p^2 - (7p - 1)/2, for every
assignment of groups and every position of x, y (s at index 0).
"""
import sys, itertools, random
from collections import Counter, defaultdict
sys.dont_write_bytecode = True

def setup(p, lam):
    sh = (1, 1, lam % p)
    var = lambda G, i: G * p + i % p
    def act(v, j): G = v // p; return G * p + (v % p + j * sh[G]) % p
    cid = {}
    def canon(vs):
        best = min(tuple(sorted(act(v, j) for v in vs)) for j in range(p))
        return cid.setdefault(best, len(cid))
    monos = [(var(G, i), var(H, j)) for G, H in ((0, 1), (0, 2), (1, 2)) for i in range(p) for j in range(p)]
    return var, act, canon, monos

def mk(u, v): return (u, v) if u < v else (v, u)

def sig(canon, m, Pp):
    s_ = set()
    for n in Pp:
        if not set(m) & set(n): s_ ^= {canon(m + n)}
    return frozenset(s_)

def rank(vecs):
    basis = {}; r = 0
    for v in vecs:
        v = set(v)
        while v:
            h = min(v)
            if h in basis: v ^= basis[h]
            else: basis[h] = v; r += 1; break
    return r, basis

def rows_of(p, canon, P, Pp):
    gens = []
    for Q in (P, Pp):
        for t in range(3 * p):
            v = set()
            for m in Q:
                if t not in m: v ^= {canon(m + (t,))}
            if v: gens.append(v)
    _, basis = rank(gens)
    out = set()
    for a in range(p):
        v = {canon((0, p + a, 2 * p + a))}
        while v:
            h = min(v)
            if h in basis: v ^= basis[h]
            else: break
        if not v: out.add(a)
    return out

def testA(p, lam):
    var, act, canon, monos = setup(p, lam)
    nconf = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0)
        for i in range(p):
            for j in range(p):
                x, y = var(GX, i), var(GY, j)
                a, b = mk(s, x), mk(s, y); Pp = (a, b)
                S = {m: sig(canon, m, Pp) for m in monos}
                r, _ = rank(S.values())
                pred = []
                for G in (GX, GY):
                    for k in range(p): pred.append([mk(s, var(G, k))])
                pred.append([mk(x, y)])
                for k in range(1, p): pred.append([mk(var(GS, k), x), mk(var(GS, k), y)])
                for f in range(1, (p - 1) // 2 + 1):
                    pred.append([mk(act(u, e), act(v, e)) for e in (f, -f) for (u, v) in Pp])
                supp = [m for g_ in pred for m in g_]
                assert len(supp) == len(set(supp)), 'supports not disjoint'
                for g_ in pred:
                    t = set()
                    for m in g_: t ^= S[m]
                    assert not t, ('predicted vector not valid', g_)
                assert len(pred) == (7 * p - 1) // 2
                assert 3 * p * p - r == len(pred), ('kernel dimension', 3 * p * p - r, len(pred), GS, GX, GY, i, j)
                nconf += 1
    print('A: p %d lambda %d: %d products P\' = s(x+y) of three types; kernel of P -> Tr(P P\') has dimension (7p-1)/2 = %d and equals the R064 span in all of them' % (p, lam, nconf, (7 * p - 1) // 2))

def testB(p, lam, k):
    var, act, canon, monos = setup(p, lam)
    H = Counter(); H2 = Counter()
    for a in ((var(0, 0), var(1, 0)), (var(0, 0), var(2, 0)), (var(1, 0), var(2, 0))):
        for b in monos:
            if b == a or not set(a) & set(b): continue
            Pp = (a, b); two = ({v // p for v in a} != {v // p for v in b})
            N = [m for m in monos if m not in Pp and (set(m) & set(a) or set(m) & set(b))]
            S = {m: sig(canon, m, Pp) for m in N}
            for P in itertools.combinations(N, k):
                t = set()
                for m in P: t ^= S[m]
                if t: continue
                n = len(rows_of(p, canon, P, Pp)); H[n] += 1; H2[('two types' if two else 'same type', n)] += 1
    print('B: p %d lambda %d |P| = %d: rows histogram %s; by types %s' % (p, lam, k, dict(sorted(H.items())), dict(sorted(H2.items()))))

def testC(p, lam):
    var, act, canon, monos = setup(p, lam)
    ty = lambda m: frozenset(v // p for v in m)
    for k in (2, 3):
        C = Counter(); bad = 0
        for a in ((var(0, 0), var(1, 0)), (var(0, 0), var(2, 0)), (var(1, 0), var(2, 0))):
            for b in monos:
                if b == a or not set(a) & set(b): continue
                Pp = (a, b); same = ty(a) == ty(b)
                N = [m for m in monos if m not in Pp]
                S = {m: sig(canon, m, Pp) for m in N}
                by = defaultdict(list)
                for m in N: by[S[m]].append(m)
                idx = {m: i for i, m in enumerate(N)}
                def record(P):
                    nonlocal bad
                    for m in P:
                        pa = bool(set(m) & set(a)); pb = bool(set(m) & set(b))
                        if pa and pb: continue
                        if not pa and not pb: bad += 1
                        C[('same type' if same else 'two types', 'shares a' if pa else 'shares b' if pb else 'DISJOINT',
                           'type of a' if ty(m) == ty(a) and not same else 'type of b' if ty(m) == ty(b) and not same else
                           'common type' if ty(m) == ty(a) else 'other type')] += 1
                if k == 2:
                    for L in by.values():
                        for P in itertools.combinations(L, 2): record(P)
                else:
                    for m1, m2 in itertools.combinations(N, 2):
                        for m3 in by.get(frozenset(S[m1] ^ S[m2]), ()):
                            if idx[m3] > idx[m2]: record((m1, m2, m3))
        print('C: p %d lambda %d |P| = %d: disjoint monomials: %d' % (p, lam, k, bad))
        for kk, v in sorted(C.items()): print('     ', kk, v)

def testD(p, lam, n, seed=1):
    var, act, canon, monos = setup(p, lam); rnd = random.Random(seed)
    mx = 0; H = Counter()
    for _ in range(n):
        GS, GX, GY = rnd.sample(range(3), 3)
        s, x, y = var(GS, 0), var(GX, rnd.randrange(p)), var(GY, rnd.randrange(p))
        Pp = (mk(s, x), mk(s, y))
        P = set()
        for k in rnd.sample(range(1, p), rnd.randint(0, 3)): P ^= {mk(var(GS, k), x), mk(var(GS, k), y)}
        for l in rnd.sample([var(G, k) for G in (GX, GY) for k in range(p)], rnd.randint(0, 4)): P ^= {mk(s, l)}
        if rnd.random() < .5: P ^= {mk(x, y)}
        t = set()
        for m in P: t ^= sig(canon, m, Pp)
        assert not t
        r0 = rows_of(p, canon, tuple(P), Pp)
        Q = set(P)
        for f in rnd.sample(range(1, (p - 1) // 2 + 1), rnd.randint(1, 2)):
            for e in (f, -f): Q ^= {mk(act(u, e), act(v, e)) for (u, v) in Pp}
        t = set()
        for m in Q: t ^= sig(canon, m, Pp)
        assert not t
        assert rows_of(p, canon, tuple(Q), Pp) == r0, 'translates changed the rows'
        # one whole translate alone: P is no longer valid, but the span of the generators is unchanged
        f = rnd.randrange(1, p); Q1 = set(P) ^ {mk(act(u, f), act(v, f)) for (u, v) in Pp}
        assert rows_of(p, canon, tuple(Q1), Pp) == r0
        H[len(r0)] += 1
    print('D: p %d lambda %d: %d random normal forms all valid; adding whole translates never changes the covered rows; rows histogram %s' % (p, lam, n, dict(sorted(H.items()))))

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if T == 'A': testA(p, lam)
    if T == 'B': testB(p, lam, int(sys.argv[4]))
    if T == 'C': testC(p, lam)
    if T == 'D': testD(p, lam, int(sys.argv[4]))
