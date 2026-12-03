# Round 795: per-support CEGAR on the uniform R186 system. Pattern bits: b, c coordinates, u_g, X_ij (i != j).
# Equations: for every group g and i != j: sum_{cells (g,b,c)} b[i] c[j] - u_g X_ij = 0. Required nonzero: the R186
# determinant det[diag(M_g)_g ; u]. SAT constraints: no entry equation with exactly one nonzero term; the determinant
# matrix has a nonzero permutation term. Each SAT model is decided by the R183 engine (r790_split.solve) on the torus;
# infeasible models are blocked (whole pattern), undecided ones are dumped and blocked.
import sys, itertools, pickle, time, sympy as sp
from pysat.solvers import Minisat22
from r790_split import solve
import importlib.util as _iu
_sp = _iu.spec_from_file_location('uel', 'r796_uelim.py')
exec(open('r796_uelim.py').read().split('for fn in sorted')[0])
from r789_hard import hard_call
def run(H, r, tag, cap=20000, tl=60):
    groups = sorted(set(x[0] for x in H)); bv = sorted(set(x[1] for x in H)); cv = sorted(set(x[2] for x in H))
    n = [0]; var = {}
    def V(key):
        if key not in var: n[0] += 1; var[key] = n[0]
        return var[key]
    for v in bv:
        for i in range(r): V(('b', v, i))
    for v in cv:
        for i in range(r): V(('c', v, i))
    for g in groups: V(('u', g))
    for i in range(r):
        for j in range(r):
            if i != j: V(('X', i, j))
    cl = []
    def term(x, i, j):   # aux var = b[i] and c[j]
        t = V(('t', x, i, j)); a, b = var[('b', x[1], i)], var[('c', x[2], j)]
        cl.extend([[-t, a], [-t, b], [t, -a, -b]]); return t
    for g in groups:
        cells = [x for x in H if x[0] == g]
        for i in range(r):
            for j in range(r):
                if i == j: continue
                ts = [term(x, i, j) for x in cells]
                ux = V(('ux', g, i, j)); a, b = var[('u', g)], var[('X', i, j)]
                cl.extend([[-ux, a], [-ux, b], [ux, -a, -b]]); ts.append(ux)
                for k in range(len(ts)):   # not exactly one nonzero term
                    cl.append([-ts[k]] + [ts[l] for l in range(len(ts)) if l != k])
    # determinant: rows i = 0..r-1 diag(M_g)[i], row r = u; need a permutation with all entries possibly nonzero
    dg = {}
    for g in groups:
        cells = [x for x in H if x[0] == g]
        for i in range(r):
            t = V(('dg', g, i)); ts = [term(x, i, i) for x in cells]
            cl.append([-t] + ts)
            dg[(i, g)] = t
    perms = []
    for p in itertools.permutations(groups):   # row i -> group p[i], row r -> group p[r]
        z = V(('perm', p)); perms.append(z)
        for i in range(r): cl.append([-z, dg[(i, p[i])]])
        cl.append([-z, var[('u', p[r])]])
    cl.append(perms)
    keys = [k for k in var if k[0] in ('b', 'c', 'u', 'X')]
    syms = {k: sp.Symbol('_'.join(map(str, k))) for k in keys}
    S = Minisat22(bootstrap_with=cl); stats = {'models': 0, 'infeasible': 0, 'undecided': 0}; t0 = time.time()
    for it in range(cap):
        if not S.solve(): break
        m = set(l for l in S.get_model() if l > 0)
        pat = {k: int(var[k] in m) for k in keys}
        val = lambda k: syms[k] if pat[k] else 0
        eqs = []
        for g in groups:
            cells = [x for x in H if x[0] == g]
            for i in range(r):
                for j in range(r):
                    if i == j: continue
                    e = sp.expand(sum(val(('b', x[1], i)) * val(('c', x[2], j)) for x in cells) - val(('u', g)) * val(('X', i, j)))
                    if e != 0: eqs.append(e)
        D = sp.Matrix([[sum(val(('b', x[1], i)) * val(('c', x[2], i)) for x in H if x[0] == g) for g in groups] for i in range(r)] + [[val(('u', g)) for g in groups]])
        det = sp.expand(D.det())
        Vs = [syms[k] for k in keys if pat[k]]
        stats['models'] += 1
        if det == 0 or not any(pat[('u', g)] for g in groups): res = ('infeasible', 'det')
        else:
            e2, nz2, V2 = build(H, r, pat)
            res = ('infeasible', 'zero required') if any(e == 0 for e in nz2) else hard_call(solve, e2, nz2, {}, V2, 0, 4, None, [0], tl=tl, default=('timeout', None))
        if res[0] == 'infeasible': stats['infeasible'] += 1
        else:
            stats['undecided'] += 1; fn = 'r796u_dump_%s_%d.pkl' % (tag, stats['undecided'])
            pickle.dump((H, r, pat, res[0]), open(fn, 'wb')); print('UNDECIDED', fn, res[0], flush=True)
        S.add_clause([-var[k] if pat[k] else var[k] for k in keys])
        if it % 50 == 0: print('ITER', it, stats, round(time.time() - t0), flush=True)
    else:
        print('CAP', stats, flush=True); return 'cap', stats
    print('DONE', stats, round(time.time() - t0), flush=True)
    return ('certified' if stats['undecided'] == 0 else 'unsat-mod-%d' % stats['undecided']), stats
if __name__ == '__main__':
    H = [(0, 1, 2), (0, 3, 1), (1, 2, 0), (1, 1, 3), (2, 0, 1), (2, 2, 2), (3, 3, 3), (3, 0, 0)]
    print(run(H, 3, sys.argv[1] if len(sys.argv) > 1 else 'test'))
