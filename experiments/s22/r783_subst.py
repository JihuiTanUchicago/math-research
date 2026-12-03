# Round 783: R181, linear substitution propagator on the torus. All pattern coordinates and N_p are nonzero.
# Repeatedly pick an entry equation (smallest first) that is linear in some variable v whose coefficient is a monomial
# (times a nonzero integer), solve v = -rest/coeff and substitute everywhere (exact: monomials are invertible on the
# torus). Contradiction if: an equation becomes a single nonzero monomial; a required-nonzero quantity (an SDR entry, a
# solved variable, optionally the independence determinant) becomes 0. Divisions by integers other than +-1 are
# recorded (then the conclusion is stated in characteristic 0 / coprime characteristics only).
import sympy as sp, itertools
from r780_binom import entries
def rule(H, q, circ, pat, sdr, others, r, indep=False, verbose=False, maxsteps=60):
    syms, offd, need = entries(H, q, circ, pat, sdr, others, r)
    offd = [e for e, _ in offd] if offd and isinstance(offd[0], tuple) else offd
    need = [e for e, _ in need] if need and isinstance(need[0], tuple) else need
    V = list(syms.values()); Vs = set(V)
    eqs = [e for e in offd if e != 0]; nonz = list(need)
    if indep:
        # diagonals of all lists, in the order of entries(): rebuild them
        pass
    sub = {}; badconst = set()
    def num(e): return sp.numer(sp.together(sp.expand(e)))
    for step in range(maxsteps):
        eqs = [num(e.subs(sub)) for e in eqs]; eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
        for e in eqs:
            P = sp.Poly(e, *V)
            if len(P.terms()) == 1:
                if verbose: print('monomial equation', e)
                return True, ('monomial', sorted(badconst))
        for e in nonz:
            if sp.simplify(e.subs(sub)) == 0:
                if verbose: print('required-nonzero entry vanishes', e)
                return True, ('zero entry', sorted(badconst))
        for v, val in sub.items():
            if val == 0:
                if verbose: print('solved variable forced zero', v)
                return True, ('zero variable', sorted(badconst))
        best = None
        for e in sorted(eqs, key=lambda e: len(sp.Add.make_args(e))):
            P = sp.Poly(e, *V)
            for v in V:
                if v in sub or P.degree(v) != 1: continue
                co = sp.expand(e.coeff(v, 1)); rest = sp.expand(e - co * v)
                if rest.has(v): continue
                if len(sp.Add.make_args(co)) == 1:
                    best = (v, co, rest); break
            if best: break
        if not best: return False, ('stuck', len(sub), len(eqs))
        v, co, rest = best
        c0 = sp.Poly(co, *V).coeffs()[0]
        if c0 not in (1, -1): badconst.add(int(c0) if c0.is_integer else str(c0))
        val = sp.together(-rest / co)
        sub = {k: sp.together(x.subs(v, val)) for k, x in sub.items()}; sub[v] = val
        if verbose: print('solve', v, '=', val)
    return False, ('maxsteps', len(sub))
if __name__ == '__main__':
    import pickle, sys
    for fn in sys.argv[1:]:
        t = pickle.load(open(fn, 'rb')); H, q, circ, pat, sdr, r = t[:6]
        others = t[6] if len(t) > 6 else {g: [i for i in range(r) if i not in set(sdr.values())][0] for g in set(x[0] for x in H) if g != q and g not in circ}
        print(fn, rule(H, q, circ, pat, sdr, others, r), flush=True)
        if fn == 'r773_dump_0.pkl':
            print('  circuit-only part (feasible point):', rule([x for x in H if x[0] != 3], q, circ, pat, sdr, {}, r), flush=True)
