# Round 696: why do cancellation extensions fail?  For each failing (remainder, cancellation group), classify, over
# all PIMs I'' of the rest, why I'' + x and I'' + x' fail: conflict (a picked cell shares a value with x) or surround
# (an unpicked cell has all values covered); report the cells involved and their roles.
import sys, random, time, itertools
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r676_model import Q_format_model
import r693_s, r694_repair as P
from r695_canc import captured, all_pims
import r695_canc
def reasons(Hr, I, z):
    J = I + [z]; out = []
    for y in I:
        for f in range(3):
            if y[f] == z[f]: out.append(('conflict', f, y))
    vals = [{w[f] for w in J} for f in range(3)]
    for y in Hr:
        if y not in J and all(y[f] in vals[f] for f in range(3)): out.append(('surround', y))
    return out
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter(); shown = 0
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 7); m = rng.randint(4, min(14, n * n)); H = set()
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
        for (x, xp) in P.canc_groups(Hr, B, C, rows):
            vc = [r693_s.vec(C, z[2], rows) for z in (x, xp)]; vb = [r693_s.vec(B, z[1], rows) for z in (x, xp)]
            if all(v.sum() == 1 for v in vc) and (vc[0] == vc[1]).all(): k = int(np.nonzero(vc[0])[0][0]); mode = 'c'
            elif all(v.sum() == 1 for v in vb) and (vb[0] == vb[1]).all(): k = int(np.nonzero(vb[0])[0][0]); mode = 'b'
            else: continue
            def pure(M, col):
                v = r693_s.vec(M, col, rows); return v.sum() == 1 and v[k] == 1
            H2 = [y for y in Hr if not (pure(B, y[1]) or pure(C, y[2]))]
            pims = all_pims(H2)
            if not pims or any(r693_s.induced_full(Hr, I + [z]) for I in pims for z in (x, xp)): continue
            # failure: classify by role (in the c-parallel case the parallel coordinate is c, the 'free' coordinate b)
            free = 1 if mode == 'c' else 2
            roles = Counter()
            for I in pims:
                for z in (x, xp):
                    for r_ in reasons(Hr, I, z):
                        if r_[0] == 'conflict': roles[('conflict via', 'free coord' if r_[1] == free else 'other coord')] += 1
                        else: roles[('surround of', 'deleted cell' if r_[1] not in H2 else 'cell of rest')] += 1
            st[tuple(sorted(roles))] += 1
            if shown < 2:
                shown += 1; print('EXAMPLE mode', mode, 'remainder', Hr, 'group', (x, xp), 'rest', H2, 'PIMs of rest', pims, flush=True)
print('STATS (reason types per failure)', dict(st))
