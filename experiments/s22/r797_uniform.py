# Round 797: uniform R186 CEGAR with short-core pre-checks.
#  pair checks: for groups g != h with u_g, u_h nonzero: offdiag(M_g) - w offdiag(M_h) = 0 with w = u_g/u_h a nonzero
#    variable (two-group subsystem); single checks: u_g = 0 forces offdiag(M_g) = 0 and X_ij = 0 forces
#    offdiag(M_g)_ij = 0 for every g with u_g != 0 (one-group subsystems). These use only the literals of the groups
#    involved (term structure of each equation) plus the u / X bits, so their cores are short.
#  full check: X eliminated (r796_uelim.build) with the R186 determinant; whole-pattern block.
import sys, itertools, pickle, time, sympy as sp
from pysat.solvers import Minisat22
from r792_split import solve as csolve
from r790_split import solve
from r789_hard import hard_call
exec(open('r796_uelim.py').read().split('for fn in sorted')[0])
def run(H, r, tag, cap=200000, tl=60):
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
    def term(x, i, j):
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
                for k in range(len(ts)): cl.append([-ts[k]] + [ts[l] for l in range(len(ts)) if l != k])
    dg = {}
    for g in groups:
        cells = [x for x in H if x[0] == g]
        for i in range(r):
            t = V(('dg', g, i)); cl.append([-t] + [term(x, i, i) for x in cells]); dg[(i, g)] = t
    perms = []
    for p in itertools.permutations(groups):
        z = V(('perm', p)); perms.append(z)
        for i in range(r): cl.append([-z, dg[(i, p[i])]])
        cl.append([-z, var[('u', p[r])]])
    cl.append(perms)
    keys = [k for k in var if k[0] in ('b', 'c', 'u', 'X')]
    Sy = lambda k: sp.Symbol('_'.join(map(str, k)))
    def lit_block(core):
        return [-var[k] if bit else var[k] for k, bit in core.items()]
    def entry(pat, cells, i, j, w=1, wkey=None):
        """expression and term-structure literals of sum_{cells} w b[i] c[j]"""
        e = 0; lit = {}
        for x in cells:
            kb, kc = ('b', x[1], i), ('c', x[2], j)
            if pat[kb] and pat[kc]:
                e += w * Sy(kb) * Sy(kc); lit[kb] = 1; lit[kc] = 1
                if wkey: lit[wkey] = 1
            elif not pat[kb]: lit[kb] = 0
            else: lit[kc] = 0
        return sp.expand(e), lit
    cache = {}
    def prechecks(pat):
        # single-group: u_g = 0 => offdiag(M_g) = 0 ; X_ij = 0 => offdiag(M_g)_ij = 0 when u_g != 0
        for g in groups:
            cells = [x for x in H if x[0] == g]
            for i in range(r):
                for j in range(r):
                    if i == j: continue
                    if not pat[('u', g)] or not pat[('X', i, j)]:
                        e, lit = entry(pat, cells, i, j)
                        lit[('u', g) if not pat[('u', g)] else ('X', i, j)] = 0
                        if e != 0 and len(sp.Add.make_args(e)) == 1: return lit
        # two-group subsystems
        for g, h in itertools.combinations(groups, 2):
            if not (pat[('u', g)] and pat[('u', h)]): continue
            cg = [x for x in H if x[0] == g]; ch = [x for x in H if x[0] == h]
            key = ('pair', g, h, tuple(pat[k] for k in keys if (k[0] in 'bc')))
            if key in cache:
                if cache[key] is not None: return cache[key]
                continue
            w = sp.Symbol('w_%d_%d' % (g, h)); eqs, lits = [], []
            for i in range(r):
                for j in range(r):
                    if i == j: continue
                    e1, l1 = entry(pat, cg, i, j); e2, l2 = entry(pat, ch, i, j)
                    e = sp.expand(e1 - w * e2)
                    if e != 0:
                        l = dict(l1); l.update(l2); l[('u', g)] = 1; l[('u', h)] = 1; eqs.append(e); lits.append(l)
            Vs = [Sy(k) for k in keys if k[0] in 'bc' and pat[k] and k[1] in set(x[1 if k[0] == 'b' else 2] for x in cg + ch)] + [w]
            res = hard_call(csolve, eqs, lits, [], {}, {}, Vs, 0, 3, [0], tl=20, default=('timeout', None))
            core = res[1] if res[0] == 'infeasible' else None
            cache[key] = core
            if core is not None: return core
        return None
    S = Minisat22(bootstrap_with=cl); st = {'models': 0, 'pre blocks': 0, 'full infeasible': 0, 'undecided': 0}; t0 = time.time()
    for it in range(cap):
        if not S.solve(): break
        m = set(l for l in S.get_model() if l > 0)
        pat = {k: int(var[k] in m) for k in keys}
        st['models'] += 1
        core = prechecks(pat)
        if core is not None:
            st['pre blocks'] += 1; S.add_clause(lit_block(core))
        else:
            if not any(pat[('u', g)] for g in groups): res = ('infeasible',)
            else:
                e2, nz2, V2 = build(H, r, pat)
                res = ('infeasible',) if any(e == 0 for e in nz2) else hard_call(solve, e2, nz2, {}, V2, 0, 4, None, [0], tl=tl, default=('timeout', None))
            if res[0] == 'infeasible': st['full infeasible'] += 1
            else:
                st['undecided'] += 1; fn = 'r797u_dump_%s_%d.pkl' % (tag, st['undecided'])
                pickle.dump((H, r, pat, res[0]), open(fn, 'wb')); print('UNDECIDED', fn, res[0], flush=True)
            S.add_clause(lit_block(pat))
        if it % 100 == 0: print('ITER', it, st, round(time.time() - t0), flush=True)
    else:
        print('CAP', st, flush=True); return 'cap', st
    print('DONE', st, round(time.time() - t0), flush=True)
    return ('certified' if st['undecided'] == 0 else 'unsat-mod-%d' % st['undecided']), st
if __name__ == '__main__':
    H = [(0, 1, 2), (0, 3, 1), (1, 2, 0), (1, 1, 3), (2, 0, 1), (2, 2, 2), (3, 3, 3), (3, 0, 0)]
    print('RESULT', run(H, 3, sys.argv[1] if len(sys.argv) > 1 else 'test'), flush=True)
