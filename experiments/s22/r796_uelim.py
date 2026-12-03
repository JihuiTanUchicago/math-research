# Round 796: uniform R186 system with X eliminated: pick g0 with u_g0 != 0, scale u_g0 = 1, X = offdiag(M_g0).
import sys, glob, pickle, time, sympy as sp
from r790_split import solve
from r789_hard import hard_call
def build(H, r, pat):
    groups = sorted(set(x[0] for x in H))
    S = lambda k: sp.Symbol('_'.join(map(str, k)))
    val = lambda k: S(k) if pat[k] else 0
    M = {g: sp.Matrix(r, r, lambda i, j: sum(val(('b', x[1], i)) * val(('c', x[2], j)) for x in H if x[0] == g)) for g in groups}
    g0 = next(g for g in groups if pat[('u', g)])
    u = {g: (1 if g == g0 else val(('u', g))) for g in groups}
    eqs, nonz = [], []
    for i in range(r):
        for j in range(r):
            if i == j: continue
            x0 = sp.expand(M[g0][i, j])
            if pat[('X', i, j)]: nonz.append(x0)
            elif x0 != 0: eqs.append(x0)
            for g in groups:
                if g == g0: continue
                e = sp.expand(M[g][i, j] - u[g] * x0)
                if e != 0: eqs.append(e)
    D = sp.Matrix([[M[g][i, i] for g in groups] for i in range(r)] + [[u[g] for g in groups]])
    nonz.append(sp.expand(D.det()))
    V = [S(k) for k in pat if pat[k] and k[0] in ('b', 'c')] + [S(('u', g)) for g in groups if g != g0 and pat[('u', g)]]
    return eqs, nonz, V
for fn in sorted(glob.glob('r795u_dump_*.pkl')):
    H, r, pat, _ = pickle.load(open(fn, 'rb'))
    eqs, nonz, V = build(H, r, pat)
    t0 = time.time()
    if any(e == 0 for e in nonz): res = ('infeasible', 'zero required')
    else: res = hard_call(solve, eqs, nonz, {}, V, 0, 4, None, [0], tl=120, default=('timeout', None))
    print(fn, res[0], res[1] if res[0] != 'timeout' else '', round(time.time() - t0, 1), 'eqs', len(eqs), 'vars', len(V), flush=True)
