#!/usr/bin/env python3
"""Audit run 322, rows 26c-21l and 26c-21m pass 2 (proofs/SLICE_STRENGTH_FQ_CLAUDE.md,
rounds 611 to 626). Python 3 standard library only.

t1 (R123, annotation of run 167): annihilator algebra g_T of the multiplication
   tensor of Q(i) over Q by exact linear algebra: dimension 4, every X-component
   is a I + b J with J^2 = -1 (discriminant -4 b^2), so the discriminant test
   accepts while no element with distinct RATIONAL eigenvalues exists.
t2 (R126, R127): 3-partite 3-uniform H with every vertex in exactly three edges:
   tau(H) = n by brute force; uniform edge distribution has uniform marginals.
   Aharoni's bound tau <= 2 nu (used by the round 942 argument for R127) on
   random 3-partite hypergraphs (sanity test of the cited theorem).
t3 (R128 (2)): the distribution of round 625 on the 4-partite hypergraph: exact
   marginal entropies, min over the four parts = log2(2m).
t4 (R129): construction of round 626 with t <= n - 2: part 1 has 2k indices, each
   in a cell; VC(G'') = N0 iff VC(G0) > t (brute force); min marginal entropy of
   the stated distribution over the three parts = log2(2k).
"""
import itertools, random, math
from fractions import Fraction as Fr

def kernel(rows, ncol):
    rows = [r[:] for r in rows]; piv = []; r = 0
    for c in range(ncol):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = 1 / rows[r][c]; rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                m = rows[i][c]; rows[i] = [x - m * y for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for fcol in free:
        v = [Fr(0)] * ncol; v[fcol] = Fr(1)
        for i, c in enumerate(piv): v[c] = -rows[i][fcol]
        basis.append(v)
    return basis

def t1():
    # basis 1, i; T[a][b][c] = coefficient of e_c in e_a e_b
    T = [[[0] * 2 for _ in range(2)] for _ in range(2)]
    T[0][0][0] = 1; T[0][1][1] = 1; T[1][0][1] = 1; T[1][1][0] = -1
    # unknowns X[a'][a], Y[b'][b], Z[c'][c] (12); equation for each (a', b', c'):
    # sum_a X[a'][a] T[a][b'][c'] + sum_b Y[b'][b] T[a'][b][c'] + sum_c Z[c'][c] T[a'][b'][c] = 0
    rows = []
    for a, b, c in itertools.product(range(2), repeat=3):
        r = [Fr(0)] * 12
        for u in range(2):
            r[2 * a + u] += T[u][b][c]; r[4 + 2 * b + u] += T[a][u][c]; r[8 + 2 * c + u] += T[a][b][u]
        rows.append(r)
    ker = kernel(rows, 12)
    assert len(ker) == 4
    for v in ker:
        X = [[v[0], v[1]], [v[2], v[3]]]
        assert X[0][0] == X[1][1] and X[0][1] == -X[1][0]
    # generic element: X = a I + b J, char poly discriminant = tr^2 - 4 det = -4 b^2
    bs = {v[2] for v in ker}
    assert any(b != 0 for b in bs)
    print('t1 ok: g_T of the Q(i) tensor has dimension 4, X-components a I + b J (disc = -4 b^2): test accepts, no regular element diagonalizable over Q')

def tau_bf(edges, verts):
    for s in range(0, len(verts) + 1):
        for S in itertools.combinations(verts, s):
            S = set(S)
            if all(any(x in S for x in e) for e in edges): return s
def nu_bf(edges):
    best = 0
    def rec(i, used, k):
        nonlocal best
        best = max(best, k)
        if k + len(edges) - i <= best: return
        for j in range(i, len(edges)):
            if not (used & set(edges[j])): rec(j + 1, used | set(edges[j]), k + 1)
    rec(0, set(), 0); return best

def t2():
    rnd = random.Random(3); cnt = 0; pm = 0
    while cnt < 60:
        n = rnd.randint(3, 5)
        edges = set()
        s0 = [i for i in range(n) for _ in range(3)]; s1 = s0[:]; s2 = s0[:]
        rnd.shuffle(s1); rnd.shuffle(s2)   # configuration model, not a union of perfect matchings
        for i in range(3 * n): edges.add(((0, s0[i]), (1, s1[i]), (2, s2[i])))
        if len(edges) != 3 * n: continue
        edges = sorted(edges)
        verts = [(f, i) for f in range(3) for i in range(n)]
        assert all(sum(1 for e in edges if v in e) == 3 for v in verts)
        assert tau_bf(edges, verts) == n
        nu = nu_bf(edges); pm += (nu == n); cnt += 1
    a = 0
    for _ in range(300):
        n = rnd.randint(2, 4)
        cells = [((0, i), (1, j), (2, k)) for i in range(n) for j in range(n) for k in range(n)]
        edges = rnd.sample(cells, rnd.randint(1, min(len(cells), 9)))
        verts = [(f, i) for f in range(3) for i in range(n)]
        assert tau_bf(edges, verts) <= 2 * nu_bf(edges); a += 1
    print('t2 ok: tau = n on %d 3-regular 3-partite hypergraphs (%d with a perfect matching, %d without); tau <= 2 nu on %d random 3-partite hypergraphs' % (cnt, pm, cnt - pm, a))

def entropies(edges, weight, k):
    out = []
    for f in range(k):
        m = {}
        for e, w in zip(edges, weight): m[e[f]] = m.get(e[f], Fr(0)) + w
        assert sum(m.values()) == 1
        out.append(-sum(float(p) * math.log2(float(p)) for p in m.values()))
    return out

def spread(edges, part1):
    by = {}
    for i, e in enumerate(edges): by.setdefault(e[0], []).append(i)
    assert set(by) == set(part1), 'a part-1 index lies in no cell'
    w = [None] * len(edges)
    for v, l in by.items():
        for i in l: w[i] = Fr(1, len(part1) * len(l))
    return w

def colourings(n, E):
    for col in itertools.product(range(3), repeat=n):
        if all(col[u] != col[v] for u, v in E): return col
    return None

def vc(nv, E):
    for s in range(nv + 1):
        for S in itertools.combinations(range(nv), s):
            S = set(S)
            if all(u in S or v in S for u, v in E): return s

def t3():
    rnd = random.Random(4); cnt = 0
    while cnt < 40:
        n = rnd.randint(3, 6)
        E = [p for p in itertools.combinations(range(n), 2) if rnd.random() < 0.5]
        col = colourings(n, E)
        if not E or col is None: continue
        t = rnd.randint(0, n - 1); m = t + 1
        edges = []; fresh = itertools.count()
        for i in range(m):
            for (u, v) in E:
                e = [('z', i), None, None, None]
                e[1 + col[u]] = ('v', u); e[1 + col[v]] = ('v', v)
                e[e.index(None)] = ('p', next(fresh))
                edges.append(tuple(e))
        for j in range(m):
            for _ in range(2 * m):
                edges.append((('a', j),) + tuple(('f', next(fresh)) for _ in range(3)))
        part1 = [('z', i) for i in range(m)] + [('a', j) for j in range(m)]
        H = entropies(edges, spread(edges, part1), 4)
        L = math.log2(2 * m)
        assert abs(H[0] - L) < 1e-9 and min(H[1:]) >= L - 1e-9
        cnt += 1
    print('t3 ok: round 625 distribution: H(P_1) = log2(2m) and H(P_f) >= log2(2m) for f = 2, 3, 4 on %d instances' % cnt)

def t4():
    rnd = random.Random(5); cnt = 0; yes = 0
    while cnt < 40:
        n = rnd.randint(2, 4); t = rnd.randint(0, n - 2)
        E0 = [p for p in itertools.combinations(range(n), 2) if rnd.random() < 0.5]
        ny = n - t - 1
        # vertices of G'': ('A'|'B'|'C', name)
        gedges = []   # graph edges of G'' as pairs of (class, name)
        for (u, v) in E0:
            x = ('B', ('x', u, v)); y = ('C', ('y', u, v))
            gedges += [(('A', u), x), (x, y), (y, ('A', v))]
        for w in range(n):
            for j in range(ny):
                x = ('C', ('x', w, j)); y = ('A', ('yy', w, j))
                gedges += [(('A', w), x), (x, y), (y, ('B', ('Y', j)))]
        N0 = n + n * ny + len(E0)
        verts = sorted({v for e in gedges for v in e} | {('A', u) for u in range(n)}, key=repr)
        ix = {v: i for i, v in enumerate(verts)}
        vcg = vc(len(verts), [(ix[a], ix[b]) for a, b in gedges]) if len(verts) <= 22 else None
        if vcg is None: continue
        vc0 = vc(n, E0)
        assert vcg <= N0 and (vcg == N0) == (vc0 > t)
        k = N0
        for c in range(k):
            for l in range(2 * k):
                gedges.append((('A', ('star', c)), ('B', ('leaf', c, l))))
        # cells: one per graph edge, private index in the third class
        pos = {'A': 0, 'B': 1, 'C': 2}
        cells = []
        for i, (a, b) in enumerate(gedges):
            e = [None] * 3
            e[pos[a[0]]] = a; e[pos[b[0]]] = b
            assert a[0] != b[0]
            e[e.index(None)] = ('priv', i)
            cells.append(tuple(e))
        part1 = sorted({c[0] for c in cells} | {('A', u) for u in range(n)}, key=repr)
        assert len(part1) == 2 * k
        H = entropies(cells, spread(cells, part1), 3)
        L = math.log2(2 * k)
        assert abs(H[0] - L) < 1e-9 and min(H[1:]) >= L - 1e-9
        cnt += 1; yes += (vc0 > t)
    print('t4 ok: round 626 (t <= n - 2): |part 1| = 2k, every part-1 index in a cell, VC(G\'\') = N0 iff VC(G0) > t, min entropy = log2(2k) on %d instances (%d with VC(G0) > t)' % (cnt, yes))

if __name__ == '__main__':
    t1(); t2(); t3(); t4()
