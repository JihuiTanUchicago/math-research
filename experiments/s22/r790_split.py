# Round 790: R183, substitution with factoring and case splits (extends R181/R182). Works on the torus: every pattern
# coordinate and N_p is nonzero. State = (equations, required-nonzero expressions, substitutions).
#  - substitute; contradiction if an equation is a nonzero monomial, or a required-nonzero expression / solved value is 0;
#  - factor every equation; drop monomial factors and factors that divide (up to sign) a required-nonzero quantity
#    (numerators of solved values and of SDR entries): those are nonzero; if nothing remains -> contradiction;
#  - pivot: a factor linear in a variable with monomial coefficient is solved and substituted (as R181);
#  - otherwise branch on an equation with several remaining factors (product = 0 iff some factor = 0); every branch must
#    close. Depth-limited; returns ('infeasible', info) or ('stuck', info).
import sympy as sp
from r788_subst import rule as r181
def _num(e): return sp.expand(sp.numer(sp.together(e)))
def _nzfactors(exprs):
    out = set()
    for e in exprs:
        e = _num(e)
        if e == 0: continue
        for g, k in sp.factor_list(e)[1]:
            if len(sp.Add.make_args(g)) > 1: out.add(sp.expand(g)); out.add(sp.expand(-g))
    return out
def solve(eqs, nonz, sub, V, depth=0, maxdepth=4, log=None, steps=[0]):
    while True:
        steps[0] += 1
        if steps[0] > 400: return 'stuck', 'steps'
        eqs = [_num(e.subs(sub)) for e in eqs]; eqs = [e for e in eqs if e != 0]
        for e in eqs:
            if len(sp.Add.make_args(e)) == 1: return 'infeasible', 'monomial'
        for e in nonz:
            if _num(e.subs(sub)) == 0: return 'infeasible', 'zero entry'
        for v, val in sub.items():
            if _num(val) == 0: return 'infeasible', 'zero variable'
        NZ = _nzfactors([e.subs(sub) for e in nonz] + list(sub.values()))
        new = []
        for e in eqs:
            fl = [sp.expand(g) for g, k in sp.factor_list(e)[1] if len(sp.Add.make_args(g)) > 1]
            fl = [g for g in fl if g not in NZ]
            fl = list(dict.fromkeys(fl))
            if not fl: return 'infeasible', 'product of nonzero factors'
            new.append(fl)
        piv = None
        for fl in sorted(new, key=len):
            if len(fl) != 1: continue
            g = fl[0]
            for v in V:
                if v in sub: continue
                P = sp.Poly(g, v)
                if P.degree() != 1: continue
                co = sp.expand(g.coeff(v, 1)); rest = sp.expand(g - co * v)
                if rest.has(v) or len(sp.Add.make_args(co)) != 1: continue
                piv = (v, sp.together(-rest / co)); break
            if piv: break
        if piv:
            v, val = piv
            sub = {k: sp.together(x.subs(v, val)) for k, x in sub.items()}; sub[v] = val
            eqs = [fl[0] if len(fl) == 1 else sp.Mul(*fl) for fl in new]
            continue
        multi = [fl for fl in new if len(fl) > 1]
        if not multi or depth >= maxdepth: return 'stuck', ('no pivot', len(new), len(sub))
        fl = min(multi, key=len)
        rest_eqs = [f[0] if len(f) == 1 else sp.Mul(*f) for f in new if f is not fl]
        for g in fl:
            v_, i_ = solve(rest_eqs + [g], nonz, dict(sub), V, depth + 1, maxdepth, log, steps)
            if v_ != 'infeasible': return 'stuck', ('branch open', str(g)[:80])
        return 'infeasible', 'all %d branches closed' % len(fl)
def rule(H, q, circ, pat, sdr, others, r, maxdepth=4):
    f, info = r181(H, q, circ, pat, sdr, others, r)
    if f: return True, ('R181', info[0])
    if info[0] != 'stuck': return False, info[:1]
    _, ns, ne, eqs, sub, nonz, V = info
    v, i = solve(eqs, nonz, dict(sub), V, maxdepth=maxdepth, steps=[0])
    return v == 'infeasible', (v, i)
if __name__ == '__main__':
    import pickle, sys, time
    for fn in sys.argv[1:]:
        t = pickle.load(open(fn, 'rb')); H, q, circ, pat, sdr, r = t[:6]
        others = t[6] if len(t) > 6 else {g: [i for i in range(r) if i not in set(sdr.values())][0] for g in set(x[0] for x in H) if g != q and g not in circ}
        t0 = time.time(); print(fn, rule(H, q, circ, pat, sdr, others, r), round(time.time() - t0, 1), flush=True)
