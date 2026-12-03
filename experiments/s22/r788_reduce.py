# Round 785: R181 followed by an exact Groebner check of the REDUCED system (remaining equations in the remaining
# variables), with all variables, all solved values and all SDR entries nonzero, and optionally the independence
# determinant of the diagonals nonzero. Sound: the substitutions are exact on the torus.
import sys, pickle, time, signal, sympy as sp
from r788_subst import rule
class TO(BaseException): pass
def _h(a, b): raise TO()
def diagonals(H, q, circ, pat, others, r, syms):
    co = lambda k, v, i: syms.get((k, v, i), 0) if pat.get((k, v, i), 0) else 0
    qc = [x for x in H if x[0] == q]; D = []
    for p in circ:
        Np = syms[('N', p)]
        cells = [(x, 1) for x in H if x[0] == p] + [(x, Np) for x in qc]
        D.append([sum(w * co('b', x[1], i) * co('c', x[2], i) for x, w in cells) for i in range(r)])
    for g in others: D.append([sum(co('b', x[1], i) * co('c', x[2], i) for x in H if x[0] == g) for i in range(r)])
    return D
def safe_call(fn, *a, tl=30, default=(False, None)):
    signal.signal(signal.SIGALRM, _h); signal.alarm(tl)
    try: return fn(*a)
    except TO: return default
    finally: signal.alarm(0)
def safe_rule(*a, tl=30):
    signal.signal(signal.SIGALRM, _h); signal.alarm(tl)
    try: return rule(*a)
    except TO: return False, ('timeout',)
    finally: signal.alarm(0)
def decide(H, q, circ, pat, sdr, others, r, indep=True, tl=300):
    f, info = safe_rule(H, q, circ, pat, sdr, others, r)
    if f: return 'infeasible (R181)', info[0]
    if info[0] != 'stuck': return 'unknown', info[0]
    _, ns, ne, eqs, sub, nonz, V = info
    syms = {}
    for v in V:
        n = v.name
        key = ('N', int(n[1:])) if n[0] == 'N' else (n[0], int(n[1:].split('_')[0]), int(n.split('_')[1]))
        syms[key] = v
    free = [v for v in V if v not in sub]
    signal.signal(signal.SIGALRM, _h); signal.alarm(tl)
    try:
        num = lambda e: sp.numer(sp.together(sp.expand(e)))
        nz = list(free) + [num(val) for val in sub.values()] + [num(e.subs(sub)) for e in nonz]
        if indep and len(circ) + len(others) == r:
            D = diagonals(H, q, circ, pat, others, r, syms)
            nz.append(num(sp.Matrix(D).det().subs(sub)))
        for z in nz:
            if sp.expand(z) == 0: return 'infeasible', 'zero required factor'
        T = sp.Symbol('T_'); pr = sp.Integer(1)
        for z in nz: pr = pr * z
        sys_ = [sp.expand(e) for e in eqs] + [sp.expand(pr * T - 1)]
        G = sp.groebner(sys_, *(free + [T]), order='grevlex'); signal.alarm(0)
        return ('infeasible' if G.exprs == [1] else 'feasible'), (len(free), len(eqs))
    except TO:
        return 'timeout', (len(free), len(eqs))
    finally:
        signal.alarm(0)
if __name__ == '__main__':
    for fn in sys.argv[1:]:
        t = pickle.load(open(fn, 'rb')); H, q, circ, pat, sdr, r = t[:6]
        others = t[6] if len(t) > 6 else {}
        for ind in (True, False):
            t0 = time.time(); v = decide(H, q, circ, pat, sdr, others, r, indep=ind)
            print(fn, 'indep' if ind else 'no-indep', v, round(time.time() - t0, 1), flush=True)
