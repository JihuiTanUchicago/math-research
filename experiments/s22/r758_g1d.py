# Round 758: realize the two abstract G1 failures with the four rules.
import itertools
from r752_enumlib import enum_models
from r666_lin import tight_lp
opts = [(frozenset(s), '') for s in itertools.combinations(range(4), 2)] + [(frozenset([i]), f) for i in range(4) for f in 'bc']
kidx = lambda S, f='': next(k for k, o in enumerate(opts) if o == (frozenset(S), f))
def build(kids, bs, cs):
    cells = ['x', 'xb', 'y', 'yb', 'u', 'ub', 'v', 'vb']
    grp = {'x': 0, 'xb': 0, 'y': 1, 'yb': 1, 'u': 2, 'ub': 2, 'v': 3, 'vb': 3}
    bl = {c: c for c in cells}; cl = {c: c for c in cells}
    names = ['u', 'v']
    for (a, b), nm in zip(kids, names):
        bl[nm] = a; cl[nm] = b
    if bs: bl[bs[1]] = bl[bs[0]]
    if cs: cl[cs[1]] = cl[cs[0]]
    bv = {v: k for k, v in enumerate(sorted(set(bl.values())))}; cv = {v: k for k, v in enumerate(sorted(set(cl.values())))}
    return cells, [(grp[c], bv[bl[c]], cv[cl[c]]) for c in cells]
def pims(H, d):
    G = [[x for x in H if x[0] == g] for g in range(d)]; out = []
    for pick in itertools.product(*G):
        if len({x[1] for x in pick}) < d or len({x[2] for x in pick}) < d: continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
        out.append(pick)
    return out
for kids, bs, cs in [((('x', 'y'), ('yb', 'xb')), ('xb', 'y'), ('x', 'yb')), ((('y', 'x'), ('xb', 'yb')), ('x', 'yb'), ('xb', 'y'))]:
    cells, H = build(kids, bs, cs)
    print('support', H, 'tight', tight_lp(H), 'PIMs', pims(H, 4))
    nsol = 0; wanted = 0
    for cases, op, z, sdr in enum_models(H, cap=200000):
        nsol += 1
        if [sorted(op[c][0]) for c in cases[:2]] == [[0, 1], [0, 1]] and sdr[:2] in ([0, 1], [1, 0]):
            wanted += 1
    print('reduced solutions', nsol, 'with p, p\' a 2-cycle', wanted)
