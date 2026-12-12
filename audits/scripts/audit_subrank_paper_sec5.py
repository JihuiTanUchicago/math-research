#!/usr/bin/env python3
"""Audit run 179 (third item): papers/subrank_complexity.tex Section 5 and Appendix A, as written in the paper.
Standard library only.  python3 audit_subrank_paper_sec5.py
Builds G(phi), the colouring of lem:A1 in the variant of prop:acyclic (every segment contains colour 1),
the support Z(phi) and the labels of lem:A2, for clauses given as lists of three literals (multisets allowed,
'Small instances' paragraph).  Checks, per formula:
 c1 colouring proper, clause edge to the i-th literal has colour i, cycle edges at that attachment avoid i,
    every segment between consecutive attachments contains colour 1;
 c2 Z linear of degree two, cells share a value iff adjacent;
 c3 the bipartite graph on second / third coordinate values (one edge per cell) is a forest;
 c4 labels of lem:A2: all cell sums 0, labels injective in each coordinate at a random integer point,
    and all labels distinct as linear forms;
 c5 nu_ind by exact search (independent sets of the cycles x subsets of clause cells, lem:A0 criterion,
    with lem:A0 itself compared with the definition) : nu_ind <= t, with equality iff satisfiable.
Also: support of <2,2,2>: tight, degree two, two cells per group, nu_ind = 2;
      the slice-deletion step of the graph tensor paragraph on random tensors over Q.
"""
import itertools, random
from fractions import Fraction
random.seed(17903)

def build(clauses):
    """clauses: list of 3-lists of literals (var, sign) ; returns dict with graph, colours, cells"""
    occ = {}                                   # var -> list of (clause index, literal index, sign)
    for ci, cl in enumerate(clauses):
        for li, (x, s) in enumerate(cl): occ.setdefault(x, []).append((ci, li, s))
    V = []; col = {}                           # vertices ('v', x, i) and ('c', ci); col[frozenset(edge)] = colour
    att = {}                                   # (x, position) -> (ci, li)
    for x, oc in occ.items():
        k = len(oc); n = 4 * k
        for i in range(n): V.append(('v', x, i))
        for j, (ci, li, s) in enumerate(oc): att[(x, 4 * j + 1 if s else 4 * j)] = (ci, li)
    for ci in range(len(clauses)): V.append(('c', ci))
    E = lambda a, b: frozenset((a, b))
    for (x, pos), (ci, li) in att.items(): col[E(('v', x, pos), ('c', ci))] = li + 1
    for x, oc in occ.items():
        n = 4 * len(oc); ap = sorted(p for (y, p) in att if y == x)
        cyc = [None] * n                       # cyc[i] = colour of e_i = v_i v_{i+1}
        for p in ap:
            r = att[(x, p)][1] + 1; others = [c for c in (1, 2, 3) if c != r]
            random.shuffle(others)
            cyc[(p - 1) % n], cyc[p] = others  # edge before and edge after the attachment
        for idx, p in enumerate(ap):           # segment from p to the next attachment
            q = ap[(idx + 1) % len(ap)]; d = (q - p) % n or n
            es = [(p + i) % n for i in range(d)]            # edges of the segment, first and last prescribed
            a, b = cyc[es[0]], cyc[es[-1]]
            if d == 3:
                cyc[es[1]] = ({1, 2, 3} - {a, b}).pop() if a != b else (1 if a != 1 else 2)
                if 1 not in (a, b): cyc[es[1]] = 1
                assert cyc[es[1]] not in (a, b)
            else:
                start = 1
                if 1 not in (a, b): cyc[es[1]] = 1; start = 2
                for i in range(start, d - 1):
                    forb = {cyc[es[i - 1]]} | ({b} if i == d - 2 else set())
                    cyc[es[i]] = min({1, 2, 3} - forb)
            assert 1 in [cyc[e] for e in es]
        for i in range(n): col[E(('v', x, i), ('v', x, (i + 1) % n))] = cyc[i]
    return V, col, att, occ

def check(clauses, exact=True):
    V, col, att, occ = build(clauses)
    nb = {v: {} for v in V}
    for e, c in col.items():
        a, b = tuple(e)
        assert c not in nb[a] and c not in nb[b], 'colouring not proper'          # c1
        nb[a][c] = b; nb[b][c] = a
    for (x, pos), (ci, li) in att.items():
        a = ('v', x, pos)
        assert nb[a][li + 1] == ('c', ci) and len(nb[a]) == 3
    for ci in range(len(clauses)): assert sorted(nb[('c', ci)]) == [1, 2, 3]
    # cells: coordinate f = edge of colour f or private
    cell = {v: tuple(('e', frozenset((v, nb[v][f]))) if f in nb[v] else ('p', v, f) for f in (1, 2, 3)) for v in V}
    for u, v in itertools.combinations(V, 2):                                      # c2
        sh = sum(cell[u][f] == cell[v][f] for f in range(3))
        assert sh == (1 if frozenset((u, v)) in col else 0)
    for f in range(3):
        cnt = {}
        for v in V: cnt[cell[v][f]] = cnt.get(cell[v][f], 0) + 1
        assert max(cnt.values()) <= 2
    # c3 forest: union-find on values of coordinates 2, 3
    par = {}
    def find(a):
        while par.setdefault(a, a) != a: par[a] = par[par[a]]; a = par[a]
        return a
    for v in V:
        a, b = find((2, cell[v][1])), find((3, cell[v][2]))
        assert a != b, 'cycle in the bipartite graph of coordinates 2, 3'
        par[a] = b
    # c4 labels (linear forms: dict edge -> coefficient over the free cycle edges)
    cyc_edges = [e for e in col if all(w[0] == 'v' for w in e)]
    form = {e: {e: 1} for e in cyc_edges}
    def addf(*fs):
        r = {}
        for s, f in fs:
            for k, c in f.items():
                r[k] = r.get(k, 0) + s * c
                if r[k] == 0: del r[k]
        return r
    gh = {}
    for (x, pos), (ci, li) in att.items():
        n = 4 * len(occ[x]); a = ('v', x, pos)
        gh[(ci, li)] = (frozenset((a, ('v', x, (pos - 1) % n))), frozenset((a, ('v', x, (pos + 1) % n))))
    for ci in range(len(clauses)):
        six = [gh[(ci, li)][s] for li in range(3) for s in range(2)]
        assert len(set(six)) == 6
        form[six[0]] = addf(*[(-1, {e: 1}) for e in six[1:]])                      # dependent edge g_1
    lab = {}
    for e in cyc_edges: lab[('e', e)] = form[e]
    for (x, pos), (ci, li) in att.items():
        g, h = gh[(ci, li)]
        lab[('e', frozenset((('v', x, pos), ('c', ci))))] = addf((-1, form[g]), (-1, form[h]))
    for v in V:
        for f in (1, 2, 3):
            if f not in nb[v]:
                assert v[0] == 'v'
                g, h = [frozenset((v, w)) for w in nb[v].values()]
                lab[('p', v, f)] = addf((-1, form[g]), (-1, form[h]))
    for v in V: assert addf(*[(1, lab[c]) for c in cell[v]]) == {}, 'cell sum not zero'
    keys = [tuple(sorted((str(k), c) for k, c in f.items())) for f in lab.values()]
    assert len(set(keys)) == len(keys), 'two labels coincide as forms'
    shapes = {}
    for f in lab.values():
        s = (sum(c > 0 for c in f.values()), sum(c < 0 for c in f.values())); shapes[s] = shapes.get(s, 0) + 1
    assert set(shapes) <= {(1, 0), (0, 5), (4, 0), (5, 1), (0, 2)}, shapes
    pt = {e: random.randint(1, 10 ** 9) for e in cyc_edges}
    val = {k: sum(c * pt[e] for e, c in f.items()) for k, f in lab.items()}
    for f in range(3):
        vs = [val[c] for c in {cell[v][f] for v in V}]
        assert len(set(vs)) == len(vs)
    if not exact: return None
    # c5 exact nu_ind
    t = sum(2 * len(oc) for oc in occ.values())
    def ind_sets(n):                                         # independent subsets of the n-cycle, as bitmasks
        out = []
        for m in range(1 << n):
            if m & (m << 1) == 0 and not (m & 1 and m >> (n - 1) & 1): out.append(m)
        return out
    per_var = [(x, ind_sets(4 * len(oc))) for x, oc in occ.items()]
    best = 0
    nc = len(clauses)
    for choice in itertools.product(*[s for _, s in per_var]):
        S = {('v', x, i) for (x, _), m in zip(per_var, choice) for i in range(4 * len(occ[x])) if m >> i & 1}
        base = len(S)
        if base + nc <= best: continue
        for cm in range(1 << nc):
            T = S | {('c', ci) for ci in range(nc) if cm >> ci & 1}
            if len(T) <= best: continue
            if any(nb[v][f] in T for v in T for f in nb[v]): continue                       # independent
            if any(len(nb[v]) == 3 and all(w in T for w in nb[v].values()) for v in V if v not in T): continue
            best = len(T)
    sat = any(all(any(a[x] == s for x, s in cl) for cl in clauses) for a in
              [dict(zip(occ, bits)) for bits in itertools.product([0, 1], repeat=len(occ))])
    assert best <= t and (best == t) == sat, (clauses, best, t, sat)
    return len(V), t, best, sat

def lemma_A0_check():
    """lem:A0 against the definition on random subsets, on one instance"""
    clauses = [[('x', 1), ('y', 0), ('z', 1)]]
    V, col, att, occ = build(clauses)
    nb = {v: {} for v in V}
    for e, c in col.items():
        a, b = tuple(e); nb[a][c] = b; nb[b][c] = a
    cell = {v: tuple(('e', frozenset((v, nb[v][f]))) if f in nb[v] else ('p', v, f) for f in (1, 2, 3)) for v in V}
    n = 0
    for trial in range(20000):
        S = [v for v in V if random.random() < 0.4]
        d1 = all(len({cell[v][f] for v in S}) == len(S) for f in range(3)) and \
             not any(all(cell[y][f] in {cell[v][f] for v in S} for f in range(3)) for y in V if y not in S)
        Ss = set(S)
        d2 = not any(nb[v][f] in Ss for v in S for f in nb[v]) and \
             not any(len(nb[y]) == 3 and all(w in Ss for w in nb[y].values()) for y in V if y not in Ss)
        assert d1 == d2; n += d1
    print('A0 OK: lem:A0 == definition on 20000 random subsets of a 13-cell instance (', n, 'induced matchings )')

def mm222():
    cells = [((i, j), (j, k), (k, i)) for i in range(2) for j in range(2) for k in range(2)]
    for f in range(3):
        cnt = {}
        for c in cells: cnt[c[f]] = cnt.get(c[f], 0) + 1
        assert set(cnt.values()) == {2}
    x, y, z = [3, 17], [100, 1000], [20000, 500000]
    u = [lambda a: x[a[0]] - y[a[1]], lambda a: y[a[0]] - z[a[1]], lambda a: z[a[0]] - x[a[1]]]
    assert all(sum(u[f](c[f]) for f in range(3)) == 0 for c in cells)
    for f in range(3): assert len({u[f](c[f]) for c in cells}) == 4
    best = 0
    for m in range(1 << 8):
        S = [cells[i] for i in range(8) if m >> i & 1]
        if all(len({c[f] for c in S}) == len(S) for f in range(3)) and not any(all(y[f] in {c[f] for c in S} for f in range(3)) for y in cells if y not in S):
            best = max(best, len(S))
    assert best == 2
    print('mm222 OK: support of <2,2,2> tight (explicit labels), degree two, two cells per group, nu_ind = 2')

def slice_deletion():
    """<q> = B' + a (x) M  =>  (P (x) I (x) I) B' with coordinate i0 deleted in factors 2, 3 is <q-1>"""
    for trial in range(200):
        q = random.randint(2, 4)
        a = [Fraction(random.randint(-3, 3)) for _ in range(q)]
        if not any(a): continue
        i0 = random.choice([i for i in range(q) if a[i]])
        M = [[Fraction(random.randint(-3, 3)) for _ in range(q)] for _ in range(q)]
        B = [[[Fraction(int(i == j == k)) - a[i] * M[j][k] for k in range(q)] for j in range(q)] for i in range(q)]
        P = [[Fraction(int(i == l)) - (a[i] / a[i0] if l == i0 else 0) for l in range(q)] for i in range(q)]
        R = [[[sum(P[i][l] * B[l][j][k] for l in range(q)) for k in range(q)] for j in range(q)] for i in range(q)]
        for i in range(q):
            for j in range(q):
                for k in range(q):
                    if j != i0 and k != i0: assert R[i][j][k] == int(i == j == k)
    print('slice OK: projection step of the graph tensor paragraph (200 random decompositions over Q)')

if __name__ == '__main__':
    lemma_A0_check(); mm222(); slice_deletion()
    X = ('x', 1); NX = ('x', 0)
    for name, cl in [('(x v x v x)', [[X, X, X]]), ('(x v x v x)(~x v ~x v ~x)', [[X, X, X], [NX, NX, NX]]),
                     ('(x v x v ~x)(~x v ~x v x)', [[X, X, NX], [NX, NX, X]]),
                     ('(x v y v y)(~x v ~y v ~y) ...', [[X, ('y', 1), ('y', 1)], [NX, ('y', 0), ('y', 0)]]),
                     ('(x v y v y)(~x v y v y)(x v ~y v ~y)(~x v ~y v ~y)', None)]:
        if cl is None: continue
        for rep in range(3):
            r = check(cl)
        print('c1-c5 OK:', name, '-> cells, t, nu_ind, satisfiable =', r)
    n = 0
    for trial in range(12):                     # distinct variables, 1 or 2 clauses: exact nu_ind
        m = random.choice([1, 1, 2])
        cl = [[(v, random.randint(0, 1)) for v in 'xyz'] for _ in range(m)]
        for c in cl: random.shuffle(c)
        r = check(cl); n += 1
    print('c1-c5 OK:', n, 'formulas with distinct variables (1 or 2 clauses on x, y, z), last:', r)
    n = 0
    for trial in range(300):                    # larger formulas: c1 to c4 only
        nv = random.randint(3, 6); m = random.randint(1, 10)
        cl = []
        for _ in range(m):
            vs = random.sample(range(nv), 3)
            cl.append([(v, random.randint(0, 1)) for v in vs])
        check(cl, exact=False); n += 1
    print('c1-c4 OK:', n, 'random formulas with 3 to 6 variables and up to 10 clauses (colouring, linearity, forest, labels)')
