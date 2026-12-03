# Round 771: exact check and greedy cores for a circuit pair (p, q): cells of p (weight 1) and q (weight N),
# off-diagonal entries of M_p + N M_q vanish, entry (i, i) nonzero (i = SDR index of p). Literals: ('b'|'c', value, coord)
# -> 0/1; missing literal = free coordinate.
import sympy as sp, signal
class TOp(Exception): pass
def _hp(a, b): raise TOp()
def pair_feasible(pc, qc, lits, i0, r, tl):
    syms = {}; nz = []
    def co(kind, v, i):
        b = lits.get((kind, v, i))
        if b == 0: return 0
        nm = '%s%d_%d' % (kind, v, i)
        if nm not in syms:
            syms[nm] = sp.Symbol(nm)
            if b == 1: nz.append(syms[nm])
        return syms[nm]
    N = sp.Symbol('N'); s = sp.Symbol('s'); nz += [N] + ([s] if i0 is not None else [])
    cells = [(x, 1) for x in pc] + [(x, N) for x in qc]
    eqs = []
    for i in range(r):
        for j in range(r):
            e = sum(w * co('b', x[1], i) * co('c', x[2], j) for x, w in cells)
            if i != j: eqs.append(sp.expand(e))
            elif i == i0: eqs.append(sp.expand(e - s))
    T_ = sp.Symbol('T_'); pr = sp.Integer(1)
    for z in nz: pr *= z
    eqs.append(pr * T_ - 1)
    gens = list(syms.values()) + [N] + ([s] if i0 is not None else []) + [T_]
    signal.signal(signal.SIGALRM, _hp); signal.alarm(tl)
    try:
        G = sp.groebner(eqs, *gens, order='grevlex'); signal.alarm(0)
        return G.exprs != [1]
    except TOp:
        return None
def pair_core(pc, qc, lits, i0, r):
    v = pair_feasible(pc, qc, lits, i0, r, 10)
    if v is not False: return v, None
    cur = dict(lits)
    for key in sorted(lits, key=lambda t: (lits[t], t)):
        trial = dict(cur); del trial[key]
        if pair_feasible(pc, qc, trial, i0, r, 1) is False: cur = trial
    return False, cur
