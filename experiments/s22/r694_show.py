# Round 694: show explicit N1 repairs (which columns change) for a few hard-core cases.
import sys, random, time
from collections import Counter
import numpy as np
from pysat.solvers import Cadical153
import r663_claw as R
from r666_lin import tight_lp
from r676_model import Q_format_model
import r693_s, r694_repair as P
captured = []; orig_S = r693_s.S
def S2(H, B, C, rows, X, st):
    if not X:
        groups = Counter(x[0] for x in H)
        if H and not any(groups[x[0]] == 1 for x in H) and all(r693_s.vec(M, x[f], rows).any() for x in H for f, M in ((1, B), (2, C))):
            captured.append((list(H), B, C, list(rows)))
    return orig_S(H, B, C, rows, X, st)
r693_s.S = S2
def repair_model(H, Bs, Cs, rows, x, xp):
    rows_d = len(rows); bvals = sorted({y[1] for y in H}); cvals = sorted({y[2] for y in H})
    pool, cl, B, C = P.encode(H, rows_d, bvals, cvals)
    Nb = {x[1], xp[1]}; Nc = {x[2], xp[2]}
    for z in (x, xp):
        for f in (1, 2):
            part = next((y for y in H if y != z and y[f] == z[f]), None)
            if part: Nb.add(part[1]); Nc.add(part[2])
    for b in bvals:
        if b not in Nb:
            for k, r in enumerate(rows): cl.append([B[(k, b)]] if Bs[r, b] else [-B[(k, b)]])
    for c in cvals:
        if c not in Nc:
            for k, r in enumerate(rows): cl.append([C[(k, c)]] if Cs[r, c] else [-C[(k, c)]])
    zs = [P.zero_lit(pool, cl, B, z[1], rows_d, 'B') for z in (x, xp)] + [P.zero_lit(pool, cl, C, z[2], rows_d, 'C') for z in (x, xp)]
    cl.append(zs); S = Cadical153(bootstrap_with=cl)
    if not S.solve(): return None
    m = set(l for l in S.get_model() if l > 0)
    nb = {b: [int(B[(k, b)] in m) for k in range(rows_d)] for b in bvals}; nc = {c: [int(C[(k, c)] in m) for k in range(rows_d)] for c in cvals}
    return nb, nc
rng = random.Random(7); shown = 0
while shown < 3:
    n = rng.randint(3, 6); m = rng.randint(4, min(12, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    f = min(range(3), key=lambda k: dims[k]); H = [tuple(x[k] for k in [f] + [k for k in range(3) if k != f]) for x in H]
    if not tight_lp(H): continue
    out = Q_format_model(H)
    if out is None: continue
    Hp, Bm, Cm = out; captured.clear()
    try: r693_s.S(Hp, np.array(Bm), np.array(Cm), list(range(len(Bm))), [], Counter())
    except r693_s.Fail: pass
    for (Hr, B, C, rows) in captured:
        cg = P.canc_groups(Hr, B, C, rows)
        if not cg: continue
        x, xp = cg[0]; res = repair_model(Hr, B, C, rows, x, xp)
        if res is None: continue
        nb, nc = res
        print('remainder cells', Hr, 'rows', rows, 'cancellation group', (x, xp))
        for b in sorted(nb):
            old = [int(B[r, b]) for r in rows]
            if old != nb[b]: print('  B column', b, old, '->', nb[b])
        for c in sorted(nc):
            old = [int(C[r, c]) for r in rows]
            if old != nc[c]: print('  C column', c, old, '->', nc[c])
        print('  unchanged B', {b: [int(B[r, b]) for r in rows] for b in sorted(nb) if [int(B[r, b]) for r in rows] == nb[b]})
        print('  unchanged C', {c: [int(C[r, c]) for r in rows] for c in sorted(nc) if [int(C[r, c]) for r in rows] == nc[c]}, flush=True)
        shown += 1; break
