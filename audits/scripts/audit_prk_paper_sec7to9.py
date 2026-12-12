#!/usr/bin/env python3
"""Audit run 183: papers/partition_rank_hardness.tex lines 263 to 328 (Sections 7 to 9).
 T1  Example after Corollary R110: T = x0 y1 za + x1 y1 z2 + x2 y0 z2 + x2 y2 zb.
     slice cover number and largest induced matching of supp(T^{(x)n}) for n = 1, 2, 3
     (cover number exact by branch and bound; induced matching: exact for n <= 2, a matching of
     the size of the cover number found by search for n = 3).
 T2  R112 digit extraction on the level of covering numbers: sc is additive on disjoint unions, and
     sc((A + <m>)^(x)2) = m^2 + 2 m sc(A) + sc(A^(x)2) for a small A (exact).
 T3  Fullness statement of Section 7: over F_2 and F_3, every decomposition of <2> into 2 slice-rank-one
     terms has leg vectors forming bases of complementary coordinate subspaces (exhaustive for q = 2).
 T4  C_{3k}: H of the uniform distribution on the 3k cells equals log2 k + h(1/3); random distributions
     never exceed it (k = 2, 3).
"""
import itertools, math, random, sys
random.seed(18307)
sys.setrecursionlimit(10000)
BASE = [(0, 1, 'a'), (1, 1, 2), (2, 0, 2), (2, 2, 'b')]

def power(cells, n):
    out = [((), (), ())]
    for _ in range(n):
        out = [(x + (c[0],), y + (c[1],), z + (c[2],)) for (x, y, z) in out for c in cells]
    return out

def cover_number(cells):
    best = [len(cells)]
    def rec(rem, used):
        if not rem:
            best[0] = min(best[0], used); return
        # lower bound: greedy disjoint cells
        lb = 0; sx = set(); sy = set(); sz = set()
        for c in rem:
            if c[0] not in sx and c[1] not in sy and c[2] not in sz:
                lb += 1; sx.add(c[0]); sy.add(c[1]); sz.add(c[2])
        if used + lb >= best[0]: return
        c = rem[0]
        for i in range(3):
            rec([d for d in rem if d[i] != c[i]], used + 1)
    rec(sorted(cells, key=repr), 0)
    return best[0]

def conflicts(cells):
    S = set(cells); n = len(cells); conf = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            a, b = cells[i], cells[j]
            bad = a[0] == b[0] or a[1] == b[1] or a[2] == b[2]
            if not bad:
                for pt in itertools.product((a[0], b[0]), (a[1], b[1]), (a[2], b[2])):
                    if pt != a and pt != b and pt in S: bad = True; break
            if bad: conf[i].add(j); conf[j].add(i)
    return conf

def is_induced(cells, sel):
    S = set(cells)
    xs = {cells[i][0] for i in sel}; ys = {cells[i][1] for i in sel}; zs = {cells[i][2] for i in sel}
    if not (len(xs) == len(ys) == len(zs) == len(sel)): return False
    inside = [c for c in S if c[0] in xs and c[1] in ys and c[2] in zs]
    return len(inside) == len(sel)

def induced_search(cells, target, tries=4000):
    """randomized greedy with full box check (pairwise conflicts are necessary, not sufficient)."""
    conf = conflicts(cells); n = len(cells); best = []
    for _ in range(tries):
        order = list(range(n)); random.shuffle(order); sel = []
        for i in order:
            if any(i in conf[j] for j in sel): continue
            if is_induced(cells, sel + [i]): sel.append(i)
        if len(sel) > len(best): best = sel
        if len(best) >= target: break
    return len(best)

def induced_exact(cells):
    n = len(cells); best = 0
    for r in range(n, 0, -1):
        for sel in itertools.combinations(range(n), r):
            if is_induced(cells, list(sel)): return r
    return 0

def T1():
    for n in (1, 2, 3):
        cells = power(BASE, n)
        sc = cover_number(cells)
        if n == 1: nu = induced_exact(cells)
        else: nu = induced_search(cells, sc)
        print('T1 n =', n, ': cells', len(cells), '; slice cover number', sc, '; induced matching found of size', nu)
        assert sc == {1: 2, 2: 6, 3: 14}[n] and nu == sc
    # entropy: the marginal on x or on y has an atom >= 1/2 on three points, so min_i H <= 3/2; uniform gives 3/2
    P = [.25] * 4
    def H(m): return -sum(p * math.log2(p) for p in m if p > 0)
    mx = [P[0], P[1], P[2] + P[3]]; my = [P[2], P[0] + P[1], P[3]]; mz = [P[0], P[1] + P[2], P[3]]
    print('   marginal entropies of the uniform distribution:', H(mx), H(my), H(mz), '(Q~ = 2^1.5 = %.4f; 6^(1/2) = %.4f, 14^(1/3) = %.4f)' % (2**1.5, 6**.5, 14**(1/3)))

def T2():
    A = [(0, 0, 0), (0, 1, 1), (1, 0, 2), (1, 2, 0)]   # a small tight-looking support, sc = 2
    a1 = cover_number(A); a2 = cover_number(power(A, 2))
    for m in (1, 2):
        T = A + [(('d', i), ('d', i), ('d', i)) for i in range(m)]
        s2 = cover_number(power(T, 2))
        assert s2 == m * m + 2 * m * a1 + a2, (m, s2, a1, a2)
    print('T2 sc((A + <m>)^(x)2) = m^2 + 2 m sc(A) + sc(A^(x)2) for m = 1, 2 with sc(A) =', a1, ', sc(A^(x)2) =', a2)

def T3():
    res = []
    for p in (2, 3):
        vecs = [v for v in itertools.product(range(p), repeat=2) if any(v)]
        mats = [m for m in itertools.product(range(p), repeat=4)]
        unit = {(0, 0, 0): 1, (1, 1, 1): 1}
        def term(leg, v, m):
            t = {}
            for i in range(2):
                for j in range(2):
                    for k in range(2):
                        idx = (i, j, k)
                        a = idx[leg]; rest = [idx[l] for l in range(3) if l != leg]
                        val = v[a] * m[2 * rest[0] + rest[1]] % p
                        if val: t[idx] = val
            return t
        terms = [(leg, v, term(leg, v, m)) for leg in range(3) for v in vecs for m in mats if any(m)]
        found = 0; ok = True
        from collections import defaultdict
        table = defaultdict(list)
        for leg, v, t in terms: table[tuple(sorted(t.items()))].append((leg, v))
        for leg, v, t in terms:
            comp = dict(unit)
            for k_, val in t.items():
                comp[k_] = (comp.get(k_, 0) - val) % p
            comp = tuple(sorted((k_, val) for k_, val in comp.items() if val))
            for leg2, v2 in table.get(comp, []):
                found += 1
                # leg vectors: each must be a multiple of a coordinate vector, with complementary supports
                s1 = {i for i in range(2) if v[i]}; s2 = {i for i in range(2) if v2[i]}
                if leg == leg2:
                    pass   # two vectors in the same leg: must span F^2 = coordinate subspace of J = {0,1}
                    if (v[0] * v2[1] - v[1] * v2[0]) % p == 0: ok = False
                else:
                    if not (len(s1) == 1 and len(s2) == 1 and s1 != s2): ok = False
        res.append((p, found, ok))
    print('T3 fullness for <2> = sum of 2 slice terms, (p, ordered decompositions, statement holds):', res)

def T4():
    def H(m): return -sum(p * math.log2(p) for p in m if p > 1e-15)
    for k in (2, 3):
        n = 3 * k
        # cells: edge i = (v_i, v_{i+1}) with a private index in the third class
        def margs(P):
            M = [dict(), dict(), dict()]
            for i in range(n):
                a, b = i % 3, (i + 1) % 3; c = 3 - a - b
                for part, key in ((a, ('v', i)), (b, ('v', (i + 1) % n)), (c, ('p', i))):
                    M[part][key] = M[part].get(key, 0) + P[i]
            return [list(m.values()) for m in M]
        uni = min(H(m) for m in margs([1 / n] * n))
        target = math.log2(k) - (1/3) * math.log2(1/3) - (2/3) * math.log2(2/3)
        assert abs(uni - target) < 1e-9
        worst = 0
        for _ in range(20000):
            P = [random.random() ** random.choice((1, 3)) for _ in range(n)]; s = sum(P); P = [x / s for x in P]
            worst = max(worst, min(H(m) for m in margs(P)))
        assert worst <= target + 1e-9
        print('T4 C_%d: uniform gives %.6f = log2 k + h(1/3); best of 20000 random distributions %.6f' % (n, uni, worst))

if __name__ == '__main__':
    import sys
    for f in (T1, T2, T3, T4):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
