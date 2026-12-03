# Round 764: infeasibility cores for the single-pair condition M_{p} + N M_q = s E_kk (cells: two of p, two of q).
# Literals: (kind, value, coord, bit) for b/c coordinates; a literal can be relaxed to "free". Greedy deletion.
import sympy as sp, signal, itertools
class TO2(Exception): pass
def _h2(s, f): raise TO2()
signal.signal(signal.SIGALRM, _h2)
def feasible(cells, gp, lits, k, r, tlim=8):
    # lits: dict (kind, val, i) -> 0/1 ; missing = free
    syms = {}; eqs = []; nzl = []
    def sym(name, nonzero):
        if name not in syms:
            syms[name] = sp.Symbol(name)
            if nonzero: nzl.append(syms[name])
        return syms[name]
    def coord(kind, val, i):
        b = lits.get((kind, val, i))
        if b == 0: return 0
        return sym('%s%d_%d' % (kind, val, i), b == 1)
    N = sym('N', True); s = sym('s', True)
    for i in range(r):
        for j in range(r):
            e = sum((1 if x[0] == gp else N) * coord('b', x[1], i) * coord('c', x[2], j) for x in cells)
            eqs.append(sp.expand(e - (s if i == k and j == k else 0)))
    T_ = sp.Symbol('T_'); prod = sp.Integer(1)
    for z in nzl: prod = prod * z
    eqs.append(prod * T_ - 1)
    try:
        signal.signal(signal.SIGALRM, _h2); signal.alarm(tlim)
        G = sp.groebner(eqs, *(list(syms.values()) + [T_]), order='grevlex')
        signal.alarm(0)
        return not (len(G.exprs) == 1 and G.exprs[0] == 1)
    except TO2:
        return None
def core(cells, gp, lits, k, r):
    cur = dict(lits)
    if feasible(cells, gp, cur, k, r) is not False: return None
    for key in sorted(lits, key=lambda t: (lits[t], t)):   # try relaxing zeros first
        trial = dict(cur); del trial[key]
        if feasible(cells, gp, trial, k, r, tlim=1) is False: cur = trial
    return cur
