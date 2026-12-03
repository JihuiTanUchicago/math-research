# Round 763: check the blocked local patterns (Q-infeasible) over small prime fields.
import pickle, sys, signal, itertools
import sympy as sp
class TO(Exception): pass
def _h(s, f): raise TO()
signal.signal(signal.SIGALRM, _h)
cache = {}
for f in sys.argv[2:]: cache.update(pickle.load(open(f, 'rb')))
PR = [int(x) for x in sys.argv[1].split(',')]
r = 3
out = {}
for key, v in sorted(cache.items(), key=str):
    k, cells = key
    syms = {}; eqs = []
    def var(name):
        if name not in syms:
            syms[name] = sp.Symbol(name); t = sp.Symbol('t_' + name); eqs.append(syms[name] * t - 1)
        return syms[name]
    bvec = {}; cvec = {}
    for (bi, ci, bp, cp) in cells:
        bvec[bi] = [var('b%d_%d' % (bi, i)) if i in bp else 0 for i in range(r)]
        cvec[ci] = [var('c%d_%d' % (ci, i)) if i in cp else 0 for i in range(r)]
    N = var('N'); s = var('s')
    for i in range(r):
        for j in range(r):
            e = sum((1 if t < 2 else N) * bvec[c[0]][i] * cvec[c[1]][j] for t, c in enumerate(cells))
            eqs.append(sp.expand(e - (s if i == k and j == k else 0)))
    gens = list(syms.values()) + [sp.Symbol('t_' + n) for n in syms]
    res = {}
    for p in [0] + PR:
        try:
            signal.alarm(60)
            G = sp.groebner(eqs, *gens, order='grevlex', **({'modulus': p} if p else {}))
            signal.alarm(0)
            res[p] = 'feasible' if not (len(G.exprs) == 1 and G.exprs[0] == 1) else 'infeasible'
        except TO:
            res[p] = 'timeout'
    out[key] = res
    print(res, 'cached Q verdict', v, flush=True)
from collections import Counter
print('SUMMARY', len(out), Counter(tuple(sorted(r_.items())) for r_ in out.values()))
