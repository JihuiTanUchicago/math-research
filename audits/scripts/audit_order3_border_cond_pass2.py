#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/BORDER_SUBRANK_ORDER3_CLAUDE.md (F123, F124)
and proofs/ORDER3_CONDITIONAL_CLAUDE.md (R201).  Standard library only.

A. Orbit dimensions in C^2 (x) C^2 (x) C^2 (exact rank over Q of the
   tangent map of gl_2^3): 8 at <2>, 7 at W.  New route to border Q(W) = 1.
B. Geometric rank by point counts over F_q of {(x, y) : T(x, y, .) = 0}:
   W (closed formula 3q^2 - 2q, codimension 2) and <2,2,2>
   (q^5 + 3q^4 - 2q^3 - 2q^2 + q, from the rank strata of x; codimension 3).
C. A combinatorial degeneration of supp <2,2,2> to a matching of size 3
   (integer weights, zero on the matching, positive elsewhere), found by
   search and re-checked: border Q(<2,2,2>) >= 3 (BCS97 Prop. 15.30).
   Control: no such degeneration of supp W to a matching of size 2.
D. Graph tensors: every set of cells pairwise distinct in all three
   coordinates comes from pairwise disjoint edges (so a combinatorial
   degeneration in the given basis never beats nu(G)); C_5, K_4, triangle.
E. Other unsatisfiable formulas with 8 clauses (not the 8 sign patterns on
   3 variables): t = 48, nu_ind = 47 by the exact algorithm of
   audit_nu_ind_pass2.py.
"""
import itertools, sys, os, time
from fractions import Fraction
T0 = time.time()

def rank_q(rows):
    rows = [[Fraction(x) for x in r] for r in rows]
    r = 0
    ncol = len(rows[0])
    for c in range(ncol):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r

def tangent_rank(T):
    """T: dict (i,j,k) -> coefficient on 2x2x2.  Rows: E_ab acting in leg l."""
    rows = []
    for leg in range(3):
        for a in range(2):
            for b in range(2):
                img = {}
                for cell, v in T.items():
                    if cell[leg] == b:
                        c2 = list(cell); c2[leg] = a
                        img[tuple(c2)] = img.get(tuple(c2), 0) + v
                rows.append([img.get(c, 0) for c in itertools.product(range(2), repeat=3)])
    return rank_q(rows)

W = {(0, 0, 1): 1, (1, 0, 0): 1, (0, 1, 0): 1}
U2 = {(0, 0, 0): 1, (1, 1, 1): 1}
ra, rb = tangent_rank(U2), tangent_rank(W)
print("A  orbit dimension: <2>:", ra, " W:", rb)
assert (ra, rb) == (8, 7)

# ---- B
def count_zero(cells, dims, q):
    n1, n2, n3 = dims
    cnt = 0
    for x in itertools.product(range(q), repeat=n1):
        # bilinear forms in y, one per k
        rowsk = [[0] * n2 for _ in range(n3)]
        for (i, j, k) in cells:
            rowsk[k][j] = (rowsk[k][j] + x[i]) % q
        for y in itertools.product(range(q), repeat=n2):
            if all(sum(a * b for a, b in zip(r, y)) % q == 0 for r in rowsk):
                cnt += 1
    return cnt

mm = [(2 * i + j, 2 * j + k, 2 * k + i) for i in range(2) for j in range(2) for k in range(2)]
for q in (2, 3, 5):
    cw = count_zero(list(W), (2, 2, 2), q)
    assert cw == 3 * q * q - 2 * q, (q, cw)
    if True:
        cm = count_zero(mm, (4, 4, 4), q)
        # strata: x = 0: q^4; rank 1: (q^2-1)(q+1) matrices, q^2 solutions y; rank 2: 1
        formula = q ** 4 + (q * q - 1) * (q + 1) * q * q + (q * q - 1) * (q * q - q)
        assert cm == formula, (q, cm, formula)
    print("B  q = %d: W zero set %d = 3q^2-2q (dim 2 of 4, GR = 2); <2,2,2> zero set %d = q^5+3q^4-2q^3-2q^2+q (dim 5 of 8, GR = 3)" % (q, cw, cm))
    assert formula == q**5 + 3*q**4 - 2*q**3 - 2*q**2 + q

# ---- C
def comb_degeneration(cells, size, wmax):
    """search weights a, b, c in [-wmax, wmax] with a+b+c >= 0 on cells,
    zero set = a set of `size` cells pairwise distinct in every coordinate."""
    cells = list(cells)
    I = sorted({c[0] for c in cells}); J = sorted({c[1] for c in cells}); K = sorted({c[2] for c in cells})
    byk = {k: [c for c in cells if c[2] == k] for k in K}
    rng = range(-wmax, wmax + 1)
    for a in itertools.product(rng, repeat=len(I)):
        A = dict(zip(I, a))
        for b in itertools.product(rng, repeat=len(J)):
            Bd = dict(zip(J, b))
            zero = []
            ok = True
            # for each k choose c_k = -min (zeros appear) or larger (no zero): take all options
            opts = []
            for k in K:
                s = [A[c[0]] + Bd[c[1]] for c in byk[k]]
                m = min(s)
                opts.append((k, -m, [c for c, v in zip(byk[k], s) if v == m]))
            for mask in itertools.product((0, 1), repeat=len(K)):
                Z = [c for use, (k, ck, zs) in zip(mask, opts) if use for c in zs]
                if len(Z) != size:
                    continue
                if all(len({c[f] for c in Z}) == size for f in range(3)):
                    Cd = {k: (ck if use else ck + 1) for use, (k, ck, zs) in zip(mask, opts)}
                    return A, Bd, Cd, Z
    return None

res = comb_degeneration(mm, 3, 1)
assert res is not None
A, Bd, Cd, Z = res
vals = {c: A[c[0]] + Bd[c[1]] + Cd[c[2]] for c in mm}
assert all(v >= 0 for v in vals.values()) and sorted(c for c in mm if vals[c] == 0) == sorted(Z)
assert len(Z) == 3 and all(len({c[f] for c in Z}) == 3 for f in range(3))
print("C  supp <2,2,2> -> matching of size 3: weights a =", A, "b =", Bd, "c =", Cd)
print("   zero cells", sorted(Z), " other values", sorted(v for v in vals.values() if v))
r4 = comb_degeneration(mm, 4, 2)
print("   matching of size 4 by weights in [-2, 2]:", "found" if r4 else "none (consistent with GR = 3)")
assert r4 is None
assert comb_degeneration(list(W), 2, 3) is None
print("   control: supp W has no combinatorial degeneration to a matching of size 2 (weights in [-3, 3])")

# ---- D
def graph_cells(edges, col):
    cells = []
    for e, (u, v) in enumerate(edges):
        c = [None] * 3
        c[col[u]] = ('v', u); c[col[v]] = ('v', v)
        third = ({0, 1, 2} - {col[u], col[v]}).pop()
        c[third] = ('p', e)
        cells.append(tuple(c))
    return cells

graphs = {
    'triangle': ([(0, 1), (1, 2), (0, 2)], {0: 0, 1: 1, 2: 2}),
    'C_5': ([(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], {0: 0, 1: 1, 2: 0, 3: 1, 4: 2}),
    'K_4 minus an edge': ([(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)], {0: 0, 1: 1, 2: 2, 3: 0}),
}
for name, (edges, col) in graphs.items():
    assert all(col[u] != col[v] for u, v in edges)
    cells = graph_cells(edges, col)
    best = 0; nu = 0
    for r in range(1, len(edges) + 1):
        for S in itertools.combinations(range(len(edges)), r):
            diag = all(len({cells[i][f] for i in S}) == r for f in range(3))
            disj = len({x for i in S for x in edges[i]}) == 2 * r
            assert diag == disj
            if disj:
                nu = max(nu, r)
    print("D  %s: sets of cells distinct in every coordinate = sets of disjoint edges; largest %d" % (name, nu))

# ---- E
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_argv = sys.argv; sys.argv = [sys.argv[0], 'import']
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit_nu_ind_pass2.py')).read()
cut = src.index('# ------------------------------------------------------- explicit support')
ns = {}
exec(compile(src[:cut], 'audit_nu_ind_pass2_head', 'exec'), ns)
P, Ng = True, False
def four(v0, s0, v1, v2):
    return [((v0, s0), (v1, a), (v2, b)) for a in (P, Ng) for b in (P, Ng)]
forms = {
    'split on x1, (x2,x3) and (x4,x5)': four(1, P, 2, 3) + four(1, Ng, 4, 5),
    'split on x1, (x2,x3) and (x2,x4)': four(1, P, 2, 3) + four(1, Ng, 2, 4),
    'two-level split': [((1, P), (2, P), (3, P)), ((1, P), (2, P), (3, Ng)),
                        ((1, P), (2, Ng), (4, P)), ((1, P), (2, Ng), (4, Ng))] + four(1, Ng, 5, 6),
    'control: 8 sign patterns on 3 variables': four(1, P, 2, 3) + four(1, Ng, 2, 3),
}
for name, phi in forms.items():
    assert len(phi) == 8 and not ns['satisfiable'](phi)
    nu, t = ns['nu_ind_exact'](phi)
    print("E  %s: t = %d, nu_ind = %d   (%.0f s)" % (name, t, nu, time.time() - T0))
    assert t == 48 and nu == 47
    sub = phi[:-1]
    assert ns['satisfiable'](sub)
print("all tests passed, %.0f s" % (time.time() - T0))
