# Round 694: local repair of cancellation groups. Collect r693 fallback remainders (all-pairs, no vanishing cell,
# genuine cancellation groups in the inherited restriction). For each, search (F2 SAT) for a full restriction of
# the remainder that agrees with the inherited one outside a neighbourhood N of a cancellation group and in which
# a cell of that group vanishes. N0 = the four columns of x, x'; N1 = N0 + columns of the partners of x, x';
# N2 = all columns (any full restriction with a vanishing cell in that group).
import sys, random, time, itertools
from collections import Counter
import numpy as np
from pysat.solvers import Cadical153
from pysat.formula import IDPool
import r663_claw as R
from r666_lin import tight_lp
from r676_model import Q_format_model
import r693_s
def encode(H, rows_d, bvals, cvals):
    pool = IDPool(); cl = []
    B = {(i, b): pool.id(('B', i, b)) for i in range(rows_d) for b in bvals}
    C = {(i, c): pool.id(('C', i, c)) for i in range(rows_d) for c in cvals}
    def AND(*xs):
        v = pool.id(('and',) + xs); cl.extend([[-v, x] for x in xs]); cl.append([v] + [-x for x in xs]); return v
    def xor_chain(lits):
        if not lits:
            z = pool.id(('zero',)); cl.append([-z]); return z
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        return cur
    avals = sorted({x[0] for x in H}); D = {}
    for p in avals:
        cells = [x for x in H if x[0] == p]
        for i in range(rows_d):
            for j in range(rows_d):
                s = xor_chain([AND(B[(i, x[1])], C[(j, x[2])]) for x in cells])
                if i != j: cl.append([-s])
                else: D[(p, i)] = s
    E = {(i, q): pool.id(('E', i, q)) for i in range(rows_d) for q in avals}
    for p in avals:
        for q in avals:
            s = xor_chain([AND(D[(p, i)], E[(i, q)]) for i in range(rows_d)]); cl.append([s] if p == q else [-s])
    return pool, cl, B, C
def zero_lit(pool, cl, M, col, rows_d, key):
    z = pool.id(('zc', key, col))
    for i in range(rows_d): cl.append([-z, -M[(i, col)]])
    cl.append([z] + [M[(i, col)] for i in range(rows_d)]); return z
def repair(H, Bsub, Csub, rows, x, xp, level):
    rows_d = len(rows); bvals = sorted({y[1] for y in H}); cvals = sorted({y[2] for y in H})
    pool, cl, B, C = encode(H, rows_d, bvals, cvals)
    Nb = {x[1], xp[1]}; Nc = {x[2], xp[2]}
    if level >= 1:
        for z in (x, xp):
            for f in (1, 2):
                part = next((y for y in H if y != z and y[f] == z[f]), None)
                if part: Nb.add(part[1]); Nc.add(part[2])
    if level < 2:
        for b in bvals:
            if b not in Nb:
                for k, r in enumerate(rows): cl.append([B[(k, b)]] if Bsub[r, b] else [-B[(k, b)]])
        for c in cvals:
            if c not in Nc:
                for k, r in enumerate(rows): cl.append([C[(k, c)]] if Csub[r, c] else [-C[(k, c)]])
    zs = [zero_lit(pool, cl, B, z[1], rows_d, 'B') for z in (x, xp)] + [zero_lit(pool, cl, C, z[2], rows_d, 'C') for z in (x, xp)]
    cl.append(zs)
    S = Cadical153(bootstrap_with=cl); r = S.solve(); S.delete(); return r
def canc_groups(H, B, C, rows):
    out = []
    for p in sorted({y[0] for y in H}):
        g = [y for y in H if y[0] == p]
        if len(g) != 2: continue
        terms = [np.outer(B[rows, y[1]], C[rows, y[2]]) % 2 for y in g]
        M = (terms[0] + terms[1]) % 2
        if all(t.any() for t in terms) and np.linalg.matrix_rank(M) == 1: out.append(tuple(g))
    return out
if __name__ == '__main__':
    captured = []
    orig_S = r693_s.S
    def S2(H, B, C, rows, X, st):
        if not X:
            groups = Counter(x[0] for x in H)
            if H and not any(groups[x[0]] == 1 for x in H) and all(r693_s.vec(M, x[f], rows).any() for x in H for f, M in ((1, B), (2, C))):
                captured.append((list(H), B, C, list(rows)))
        return orig_S(H, B, C, rows, X, st)
    r693_s.S = S2
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 7); m = rng.randint(4, min(14, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        f = min(range(3), key=lambda k: dims[k]); H = [tuple(x[k] for k in [f] + [k for k in range(3) if k != f]) for x in H]
        if not tight_lp(H): continue
        out = Q_format_model(H)
        if out is None: continue
        Hp, Bm, Cm = out; captured.clear()
        try: r693_s.S(Hp, np.array(Bm), np.array(Cm), list(range(len(Bm))), [], Counter())
        except r693_s.Fail: st['fail'] += 1
        for (Hr, B, C, rows) in captured:
            cg = canc_groups(Hr, B, C, rows)
            if not cg: st['captured without cancellation'] += 1; continue
            x, xp = cg[0]; res = [repair(Hr, B, C, rows, x, xp, lv) for lv in (0, 1, 2)]
            st[('repair N0,N1,N2', tuple(res))] += 1
    print('STATS', dict(st))
