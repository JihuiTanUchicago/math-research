# Audit run 181 (second AI audit): tests for audits/AUDIT_LEMMA_F_COMPLETE_CLAUDE.md
# (proofs/LEMMA_F_COMPLETE_CLAUDE.md read against Appendix B of papers/subrank_complexity.tex).
# Standard library only.
#   python3 audit_lemma_f_complete.py e1    counterexample to the sentences of 4.2 / 4.3 'a forced group on the cycle is q',
#                                           'a cycle through e_c contains only p and possibly q'
#   python3 audit_lemma_f_complete.py e2    counterexample to the last clause of 4.1 (one-sided p: 'b_y can still be left uncovered')
#   python3 audit_lemma_f_complete.py g1    abstract census of a 2-cycle pair with children (5.6 / Lemma B-G1): all failing
#                                           configurations, with exact tightness test
#   python3 audit_lemma_f_complete.py s     exhaustive test of 1.2 (S1)(S2)(S3) and of 'both cells non-vanishing' on supports
#   python3 audit_lemma_f_complete.py all
import sys, itertools
from fractions import Fraction

# ---------- exact linear algebra over Q ----------
def nullspace(rows, n):
    M = [[Fraction(v) for v in r] for r in rows]; piv = []; r = 0
    for c in range(n):
        k = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; inv = 1 / M[r][c]; M[r] = [v * inv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    basis = []
    for c in range(n):
        if c in piv: continue
        v = [Fraction(0)] * n; v[c] = Fraction(1)
        for i, pc in enumerate(piv): v[pc] = -M[i][c]
        basis.append(v)
    return basis

def tight(cells):
    """cells: list of (g, b, c). Tight iff injective integer labels with u1+u2+u3 = 0 on every cell exist, i.e. iff no
    two values of one coordinate are equal on the whole rational solution space."""
    vals = [sorted({x[f] for x in cells}) for f in range(3)]
    idx = {}; n = 0
    for f in range(3):
        for v in vals[f]: idx[(f, v)] = n; n += 1
    rows = []
    for x in cells:
        r = [0] * n
        for f in range(3): r[idx[(f, x[f])]] = 1
        rows.append(r)
    B = nullspace(rows, n)
    for f in range(3):
        for a, b in itertools.combinations(vals[f], 2):
            if all(v[idx[(f, a)]] == v[idx[(f, b)]] for v in B): return False, (f, a, b)
    return True, None

def linear_deg2(cells):
    for f in (1, 2):
        for v in {x[f] for x in cells}:
            if sum(1 for x in cells if x[f] == v) > 2: return False
    for x, y in itertools.combinations(cells, 2):
        if sum(1 for f in range(3) if x[f] == y[f]) > 1: return False
    return True

def group_matrices(cells, Bv, Cv, d):
    M = {}
    for (g, b, c) in cells:
        m = M.setdefault(g, [[0] * d for _ in range(d)])
        for k in range(d):
            for l in range(d): m[k][l] += Bv[b][k] * Cv[c][l]
    return M

def det(m):
    n = len(m); m = [[Fraction(v) for v in r] for r in m]; dt = Fraction(1)
    for c in range(n):
        k = next((i for i in range(c, n) if m[i][c] != 0), None)
        if k is None: return Fraction(0)
        if k != c: m[c], m[k] = m[k], m[c]; dt = -dt
        dt *= m[c][c]
        for i in range(c + 1, n):
            f = m[i][c] / m[c][c]; m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return dt

def is_full(cells, Bv, Cv, d):
    M = group_matrices(cells, Bv, Cv, d)
    for g in M:
        for k in range(d):
            for l in range(d):
                if k != l and M[g][k][l] != 0: return False, None
    D = [[M[g][k][k] for k in range(d)] for g in sorted(M)]
    return det(D) != 0, D

def induced_matchings(cells, groups, allowed=None):
    """all perfect induced matchings (one cell per group); allowed: optional set of cells that may be picked."""
    res = []
    by = {g: [x for x in cells if x[0] == g and (allowed is None or x in allowed)] for g in groups}
    for pick in itertools.product(*[by[g] for g in groups]):
        if len({x[1] for x in pick}) < len(pick) or len({x[2] for x in pick}) < len(pick): continue
        bs = {x[1] for x in pick}; cs = {x[2] for x in pick}
        if any(x not in pick and x[1] in bs and x[2] in cs for x in cells): continue
        res.append(pick)
    return res

E = lambda k, d=3: [1 if i == k else 0 for i in range(d)]
Z0 = [0, 0, 0]

def example(kind):
    # groups: 0 = p (rank 2, S_p = {0, 1}, i_p = 0, j_p = 1), 1 = o (type c, index 1), 2 = f (type c, index 2)
    # cells: x = (0,A,c1) the j-cell of p, y = (0,C,c2); o1 = (1,A,c3), o2 = (1,B,c4) vanishing (c = 0);
    #        f1 = (2,B,c5), f2 = (2,C,c6) vanishing (c = 0).  kind 'e2': f2 = (2,C2,c6), so that H_c' is a path.
    C2 = 'C' if kind == 'e1' else 'C2'
    cells = [(0, 'A', 'c1'), (0, 'C', 'c2'), (1, 'A', 'c3'), (1, 'B', 'c4'), (2, 'B', 'c5'), (2, C2, 'c6')]
    Bv = {'A': E(1), 'B': E(2), 'C': E(0), 'C2': E(0)}
    Cv = {'c1': E(1), 'c2': E(0), 'c3': E(1), 'c4': Z0, 'c5': E(2), 'c6': Z0}
    return cells, Bv, Cv

def run_example(kind):
    cells, Bv, Cv = example(kind)
    print(kind, 'cells', cells)
    print('  linear, degree two:', linear_deg2(cells), ' tight (exact):', tight(cells)[0])
    ok, D = is_full(cells, Bv, Cv, 3)
    print('  group matrices diagonal and D invertible (full restriction over Q, entries 0/1, so over every field):', ok, 'D =', D)
    # H_c' : vertices = b-values, edges = groups (all three: p rank 2, o and f of type c)
    edges = {g: tuple(x[1] for x in cells if x[0] == g) for g in (0, 1, 2)}
    print("  edges of H_c' (group: b-values):", edges)
    deg = {}
    for g, (u, v) in edges.items(): deg[u] = deg.get(u, 0) + 1; deg[v] = deg.get(v, 0) + 1
    print('  degrees of the b-values:', deg, '-> component of p is a', 'cycle through p, o, f' if all(v == 2 for v in deg.values()) else 'path')
    nonvan = {x for x in cells if any(Bv[x[1]]) and any(Cv[x[2]])}
    print('  non-vanishing cells:', sorted(nonvan))
    print('  forced typed groups (one vanishing cell):', [g for g in (1, 2) if sum(1 for x in cells if x[0] == g and x in nonvan) == 1])
    pm = induced_matchings(cells, (0, 1, 2), allowed=nonvan)
    print('  perfect induced matchings using admissible cells only:', pm)
    print('  cell of p in all of them:', {m[0] for m in pm}, ' b-value A (of the unpicked x) covered in all of them:', all('A' in {x[1] for x in m} for m in pm))

def g1_census():
    """Pair cells x, xb (group 0), y, yb (group 1); optional child cells u (group 2; needs one value of x and the other
    value of y), v (group 3; one value of xb, the other of yb). Values are labels; every b-/c-value in at most two cells,
    two cells share at most one value. A choice (X, Y) fails if X, Y share a value or it is the killing choice of a
    present child ((x, y) for u, (xb, yb) for v). List all configurations in which all four choices fail."""
    names = ['x', 'xb', 'y', 'yb']; fails = {}
    # sharing structure inside the pair: for each cross pair (x or xb, y or yb): share nothing, the b-value or the c-value
    cross = [(0, 2), (0, 3), (1, 2), (1, 3)]
    for sh in itertools.product((None, 1, 2), repeat=4):
        # build values by union-find over (cell, coord)
        par = {(i, f): (i, f) for i in range(6) for f in (1, 2)}
        def find(a):
            while par[a] != a: a = par[a]
            return a
        def union(a, b): par[find(a)] = find(b)
        for (a, b), s in zip(cross, sh):
            if s: union((a, s), (b, s))
        for cu in (None, 1, 2):        # child u: shares coordinate cu with x and the other coordinate with y
            for cv in (None, 1, 2):    # child v: shares coordinate cv with xb and the other with yb
                par2 = dict(par); par_backup = par
                par = par2
                cells_idx = [0, 1, 2, 3]
                if cu: union((4, cu), (0, cu)); union((4, 3 - cu), (2, 3 - cu)); cells_idx.append(4)
                if cv: union((5, cv), (1, cv)); union((5, 3 - cv), (3, 3 - cv)); cells_idx.append(5)
                grp = {0: 0, 1: 0, 2: 1, 3: 1, 4: 2, 5: 3}
                cells = [(grp[i], find((i, 1)), find((i, 2))) for i in cells_idx]
                par = par_backup
                if len(set(cells)) < len(cells) or not linear_deg2(cells): continue
                def shares(a, b): return cells[a][1] == cells[b][1] or cells[a][2] == cells[b][2]
                bad = {(0, 2): shares(0, 2) or bool(cu), (0, 3): shares(0, 3), (1, 2): shares(1, 2), (1, 3): shares(1, 3) or bool(cv)}
                if all(bad.values()):
                    key = (len(cells), tuple(sh), cu, cv)
                    fails[key] = cells
    print('g1: configurations in which all four pair choices fail:', len(fails))
    for key, cells in sorted(fails.items(), key=str):
        t, w = tight(cells)
        print('  cells', key[0], 'pair shares (x-y, x-yb, xb-y, xb-yb; 1 = b, 2 = c)', key[1], 'child of p via', key[2], 'child of p\' via', key[3], 'tight:', t, 'forced equal:', w)
    print('  all failing configurations non-tight:', all(not tight(c)[0] for c in fails.values()))
    print('  failing configurations with exactly one child (mixed case of Lemma B-G1):', sum(1 for k in fails if (k[2] is None) != (k[3] is None)))

def s_test():
    """All patterns (supports of b_x, c_x, b_y, c_y inside {i, j}) of one two-cell group obeying (D) at i and j and
    (O) at (i, j), (j, i): check non-vanishing, (S1) in its four forms, (S2), (S3)."""
    subs = [0, 1, 2, 3]  # bit 0 = i, bit 1 = j
    n = 0; viol = {'vanishing': 0, 'S1': 0, 'S2': 0, 'S3': 0}
    for bx, cx, by, cy in itertools.product(subs, repeat=4):
        D_ok = all(((bx & cx) | (by & cy)) >> k & 1 for k in (0, 1))
        O_ok = all(((bx >> k) & (cx >> l) & 1) == ((by >> k) & (cy >> l) & 1) for k, l in ((0, 1), (1, 0)))
        if not (D_ok and O_ok): continue
        n += 1
        if 0 in (bx, cx, by, cy): viol['vanishing'] += 1
        for (a, b2) in ((bx, cy), (cx, by), (by, cx), (cy, bx)):
            for k in (1, 2):
                if a & ~k == 0 and b2 & k: viol['S1'] += 1     # a supported in {k}  =>  b2 supported in the other index
        for (a, b2) in ((bx, cx), (by, cy)):
            if (a | 1 == 1 and b2 | 2 == 2) or (a | 2 == 2 and b2 | 1 == 1): viol['S2'] += 1
        icell = [1 in (bx, cx), 1 in (by, cy)]; jcell = [2 in (bx, cx), 2 in (by, cy)]
        if all(icell) or all(jcell) or (icell[0] and jcell[0]) or (icell[1] and jcell[1]): viol['S3'] += 1
    print('s: patterns of one rank-2 group obeying (D), (O):', n, 'violations:', viol)

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('e1', 'all'): run_example('e1')
    if cmd in ('e2', 'all'): run_example('e2')
    if cmd in ('g1', 'all'): g1_census()
    if cmd in ('s', 'all'): s_test()
