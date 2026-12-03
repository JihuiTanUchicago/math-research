# Round 791: R183 with cores. Same procedure as r790_split.py, but every equation carries the term-structure literals
# of the entries it was derived from; the core of a contradiction is the union of the literals of the R181 pivots, the
# R183 pivots, the equations closing each branch, and all SDR entries (whose factors may be used as nonzero).
import sympy as sp
from r792_subst import rule as r181
def _num(e): return sp.expand(sp.numer(sp.together(e)))
def _nzfactors(exprs):
    out = set()
    for e in exprs:
        e = _num(e)
        if e == 0: continue
        for g, k in sp.factor_list(e)[1]:
            if len(sp.Add.make_args(g)) > 1: out.add(sp.expand(g)); out.add(sp.expand(-g))
    return out
def _u(*ds):
    o = {}
    for d in ds: o.update(d)
    return o
def solve(eqs, lits, nonz, base, sub, V, depth, maxdepth, steps):
    used = {}
    while True:
        steps[0] += 1
        if steps[0] > 400: return 'stuck', None
        new = [(_num(e.subs(sub)), l) for e, l in zip(eqs, lits)]
        new = [(e, l) for e, l in new if e != 0]
        for e, l in new:
            if len(sp.Add.make_args(e)) == 1: return 'infeasible', _u(base, used, l)
        for e in nonz:
            if _num(e.subs(sub)) == 0: return 'infeasible', _u(base, used)
        for v, val in sub.items():
            if _num(val) == 0: return 'infeasible', _u(base, used)
        NZ = _nzfactors([e.subs(sub) for e in nonz] + list(sub.values()))
        fac = []
        for e, l in new:
            fl = [sp.expand(g) for g, k in sp.factor_list(e)[1] if len(sp.Add.make_args(g)) > 1]
            fl = list(dict.fromkeys(g for g in fl if g not in NZ))
            if not fl: return 'infeasible', _u(base, used, l)
            fac.append((fl, l))
        piv = None
        for fl, l in sorted(fac, key=lambda z: len(z[0])):
            if len(fl) != 1: continue
            g = fl[0]
            for v in V:
                if v in sub or sp.Poly(g, v).degree() != 1: continue
                co = sp.expand(g.coeff(v, 1)); rest = sp.expand(g - co * v)
                if rest.has(v) or len(sp.Add.make_args(co)) != 1: continue
                piv = (v, sp.together(-rest / co), l); break
            if piv: break
        if piv:
            v, val, l = piv; used.update(l)
            sub = {k: sp.together(x.subs(v, val)) for k, x in sub.items()}; sub[v] = val
            eqs = [fl[0] if len(fl) == 1 else sp.Mul(*fl) for fl, _ in fac]; lits = [l_ for _, l_ in fac]
            continue
        multi = [(fl, l) for fl, l in fac if len(fl) > 1]
        if not multi or depth >= maxdepth: return 'stuck', None
        fl, l = min(multi, key=lambda z: len(z[0]))
        rest = [(f[0] if len(f) == 1 else sp.Mul(*f), l_) for f, l_ in fac if f is not fl]
        core = _u(base, used, l)
        for g in fl:
            v_, c_ = solve([e for e, _ in rest] + [g], [l_ for _, l_ in rest] + [l], nonz, base, dict(sub), V, depth + 1, maxdepth, steps)
            if v_ != 'infeasible': return 'stuck', None
            core.update(c_)
        return 'infeasible', core
def rule(H, q, circ, pat, sdr, others, r, maxdepth=4):
    f, info = r181(H, q, circ, pat, sdr, others, r)
    if f: return True, ('R181', info[0], info[2])
    if info[0] != 'stuck': return False, info[:1]
    _, ns, ne, eqs, sub, nonz, V, lits, used, nlits = info
    base = _u(*used.values(), *nlits)
    v, core = solve(eqs, lits, nonz, base, dict(sub), V, 0, maxdepth, [0])
    return v == 'infeasible', ('R183', v, core)
if __name__ == '__main__':
    import pickle, sys, random, time
    for fn in sys.argv[1:]:
        t = pickle.load(open(fn, 'rb')); H, q, circ, pat, sdr, r = t[:6]; others = t[6] if len(t) > 6 else {}
        t0 = time.time(); f, info = rule(H, q, circ, pat, sdr, others, r)
        print(fn, f, info[0], info[1], 'core', None if not f else len(info[2]), 'of', len(pat), round(time.time() - t0, 1), flush=True)
        if f:
            bad = 0
            for _ in range(30):
                p2 = {k: random.randint(0, 1) for k in pat}; p2.update(info[2])
                if not rule(H, q, circ, p2, sdr, others, r)[0]: bad += 1
            print('  completions not firing', bad, 'of 30', flush=True)
