#!/usr/bin/env python3
"""Second AI audit, run 164 (second item): proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 498 to 538 (rounds 573 to 579).
Standard library only.  Tests:
 T1  R107 / R109: for random members of the private-vertex/matching class and of class W (property (P) for the
     z-part), the minimum of |S| + #{c : |L(c)| >= 2} over admissible exact zero sets S equals VC(H); and how often
     the one-pass upper-bound recipe of round 575 (first coordinate of the surviving edge) needs to be iterated.
 T2  pieces over F_5 by brute force: a piece with a point is admissible, and has at most (q-1)^{N-|S|-nw} points;
     report how many admissible pieces are nonempty over F_5.
 T3  F038: Levi-Civita tensor, |Z(F_p)| = p^4 + p^3 - p (pairs of parallel vectors), so dim Z = 4, GR = 2.
 T4  round 579: plane a+b+c = 2: exponent matrix of the torus action has rank 6; |Z(F_p)| = 4p^3 - 3p^2 for all-ones.
 T5  round 577: the Levi-Civita support contains a matching of size 3.
"""
import itertools, random
from fractions import Fraction
random.seed(1640)

def gen(kind):
    """edges are triples (x, y, z) of vertex names (part, id).  kind 'M': R107 class; 'W': property (P) for z."""
    nb = [random.randint(1, 2) for _ in range(3)]
    base = [[(g, i) for i in range(nb[g])] for g in range(3)]
    fresh = [0]
    def priv(g):
        fresh[0] += 1; return (g, 'p%d' % fresh[0])
    E = set()
    if kind == 'M':
        k = random.randint(0, min(nb))
        perm = [random.sample(base[g], k) for g in range(3)]
        for i in range(k): E.add((perm[0][i], perm[1][i], perm[2][i]))
    else:
        for c in base[2]:
            if random.random() < 0.7: E.add((random.choice(base[0]), random.choice(base[1]), c))
    for _ in range(random.randint(1, 4)):
        e = [random.choice(base[g]) for g in range(3)]
        r = random.random()
        if kind == 'W':
            gs = [random.choice([0, 1])] if r < 0.8 else [0, 1]      # private x or y coordinate (keeps (P))
            if random.random() < 0.15: gs = gs + [2]
        else:
            gs = [random.randrange(3)] if r < 0.75 else random.sample(range(3), 2) if r < 0.92 else [0, 1, 2]
        for g in gs: e[g] = priv(g)
        E.add(tuple(e))
    return sorted(E, key=str)

def degrees(E):
    deg = {}
    for e in E:
        for v in e: deg[v] = deg.get(v, 0) + 1
    return deg

def in_W(E):
    deg = degrees(E)
    for c in set(e[2] for e in E):
        if deg[c] == 1: continue
        if sum(1 for e in E if e[2] == c and deg[e[0]] > 1 and deg[e[1]] > 1) > 1: return False
    return True

def vc(E):
    V = sorted(set(v for e in E for v in e), key=str)
    for k in range(len(V) + 1):
        for C in itertools.combinations(V, k):
            Cs = set(C)
            if all(any(v in Cs for v in e) for e in E): return k, Cs

def analyse(E):
    XY = sorted(set(e[0] for e in E) | set(e[1] for e in E), key=str)
    idx = {v: i for i, v in enumerate(XY)}
    Zs = sorted(set(e[2] for e in E), key=str)
    by = {c: [(idx[e[0]], idx[e[1]]) for e in E if e[2] == c] for c in Zs}
    return XY, idx, Zs, by

def adm(mask, Zs, by):
    nw = 0
    for c in Zs:
        L = sum(1 for (a, b) in by[c] if not (mask >> a) & 1 and not (mask >> b) & 1)
        if L == 1: return None
        if L >= 2: nw += 1
    return nw

def T1_T2():
    n = {'M': 0, 'W': 0}; iter_needed = 0; onepass_bad = 0; nb = 0; npos = 0; nadm = 0
    while min(n.values()) < 150:
        kind = 'M' if n['M'] <= n['W'] else 'W'
        E = gen(kind)
        if kind == 'W' and not in_W(E): continue
        XY, idx, Zs, by = analyse(E)
        N = len(XY)
        if N > 10: continue
        k, C = vc(E)
        best = min(bin(m).count('1') + a for m in range(1 << N) for a in [adm(m, Zs, by)] if a is not None)
        assert best == k, (E, best, k)
        # literal one-pass recipe of round 575 from a minimum cover
        deg = degrees(E)
        mask = 0
        for v in C:
            if v[0] < 2: mask |= 1 << idx[v]
        def Lc(c, m): return [(a, b) for (a, b) in by[c] if not (m >> a) & 1 and not (m >> b) & 1]
        m1 = mask
        for c in Zs:
            L = Lc(c, mask)
            if c in C and len(L) == 1: m1 |= 1 << L[0][0]
        if adm(m1, Zs, by) is None:
            onepass_bad += 1
        # iterated version
        m2 = mask; steps = 0
        while True:
            bad = [c for c in Zs if len(Lc(c, m2)) == 1]
            if not bad: break
            m2 |= 1 << Lc(bad[0], m2)[0][0]; steps += 1
        a2 = adm(m2, Zs, by)
        assert a2 is not None and bin(m2).count('1') + a2 <= k
        iter_needed += steps > 0
        n[kind] += 1
        # T2: brute force over F_5 for small N
        if N <= 6 and nb < 40:
            q = 5
            coef = {c: [random.randint(1, q - 1) for _ in by[c]] for c in Zs}
            cnt = {}
            for x in itertools.product(range(q), repeat=N):
                ok = True
                for c in Zs:
                    s = 0
                    for (a, b), co in zip(by[c], coef[c]): s += co * x[a] * x[b]
                    if s % q: ok = False; break
                if ok:
                    m = sum(1 << i for i in range(N) if x[i] == 0)
                    cnt[m] = cnt.get(m, 0) + 1
            for m in range(1 << N):
                a = adm(m, Zs, by)
                if a is None:
                    assert m not in cnt
                else:
                    nadm += 1; npos += m in cnt
                    assert cnt.get(m, 0) <= (q - 1) ** (N - bin(m).count('1') - a)
            nb += 1
    print("T1  R107 / R109: min admissible codimension = VC(H): %d members of the matching class, %d of class W ok" % (n['M'], n['W']))
    print("    one-pass recipe of round 575 gives a non-admissible zero set in %d instances; the iterated recipe always ends within VC (iteration used in %d)" % (onepass_bad, iter_needed))
    print("T2  F_5 brute force on %d instances: non-admissible pieces empty, admissible pieces within the bound; %d of %d admissible pieces nonempty over F_5" % (nb, npos, nadm))

def T3():
    for p in (3, 5, 7):
        cnt = 0
        for x in itertools.product(range(p), repeat=3):
            for y in itertools.product(range(p), repeat=3):
                if (x[1]*y[2]-x[2]*y[1]) % p == 0 and (x[2]*y[0]-x[0]*y[2]) % p == 0 and (x[0]*y[1]-x[1]*y[0]) % p == 0: cnt += 1
        assert cnt == p**4 + p**3 - p
    print("T3  F038: |Z(F_p)| = p^4 + p^3 - p for the Levi-Civita tensor, p = 3, 5, 7 ok (dim Z = 4, GR = 2)")

def rank_q(M):
    M = [[Fraction(a) for a in r] for r in M]; r = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def T4():
    cells = [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if a + b + c == 2]
    assert len(cells) == 6
    M = [[int(a == i) for i in range(3)] + [int(b == i) for i in range(3)] + [int(c == i) for i in range(3)] for a, b, c in cells]
    assert rank_q(M) == 6
    for p in (3, 5):
        cnt = 0
        for x in itertools.product(range(p), repeat=3):
            for y in itertools.product(range(p), repeat=3):
                if all(sum(x[a] * y[b] for a in range(3) for b in range(3) if a + b == 2 - c) % p == 0 for c in range(3)): cnt += 1
        assert cnt == 4 * p**3 - 3 * p**2
    print("T4  round 579: exponent matrix rank 6; |Z(F_p)| = 4p^3 - 3p^2 for p = 3, 5 ok (dim Z = 3, GR = 3)")

def T5():
    M = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
    perms = set(itertools.permutations(range(3)))
    assert all(m in perms for m in M) and all(len(set(m[g] for m in M)) == 3 for g in range(3))
    print("T5  round 577: the Levi-Civita support contains a matching of size 3 ok")

def T1b():
    """explicit instance where the one-pass upper-bound recipe of round 575 fails for both choices of coordinate"""
    X = lambda i: (0, i); Y = lambda i: (1, i); Z = lambda i: (2, i)
    E = [(X(1), Y(1), Z(0)),                      # matching edge, the only edge at c = Z(0)
         (X(1), Y('p'), Z(1)), (X(2), Y('pp'), Z(1)),
         (X('q'), Y(1), Z(2)), (X('qq'), Y(2), Z(2))]
    assert in_W(E)
    XY, idx, Zs, by = analyse(E)
    k, _ = vc(E); assert k == 3
    C = {Z(0), Z(1), Z(2)}                        # a minimum cover; S = empty; |L(Z0)| = 1
    assert adm(0, Zs, by) is None
    assert adm(1 << idx[X(1)], Zs, by) is None and adm(1 << idx[Y(1)], Zs, by) is None     # one pass: both fail
    m = (1 << idx[X(1)]) | (1 << idx[Y('pp')])                                               # iterate once more
    assert adm(m, Zs, by) == 1 and bin(m).count('1') + 1 == 3
    print("T1b explicit instance (5 edges, cover = the three z-vertices): one-pass recipe fails for both coordinates, one more step gives codimension 3 = VC ok")

T1_T2(); T1b(); T3(); T4(); T5()
