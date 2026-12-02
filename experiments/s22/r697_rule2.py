# Round 697: in hard-core remainders, for the cancellation index i, count the picked cells with a vector proportional
# to e_i in each perfect induced matching (PIM) of the remainder; and whether such a cell is from the cancellation group.
import sys, random, time
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r676_model import Q_format_model
import r693_s, r694_repair as P
from r695_canc import captured, all_pims
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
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
        cg = P.canc_groups(Hr, B, C, rows)
        if not cg: continue
        x, xp = cg[0]
        vc = [r693_s.vec(C, z[2], rows) for z in (x, xp)]; vb = [r693_s.vec(B, z[1], rows) for z in (x, xp)]
        if all(v.sum() == 1 for v in vc) and (vc[0] == vc[1]).all(): k = int(np.nonzero(vc[0])[0][0])
        elif all(v.sum() == 1 for v in vb) and (vb[0] == vb[1]).all(): k = int(np.nonzero(vb[0])[0][0])
        else: continue
        def pure(z):
            out = []
            for M, col in ((B, z[1]), (C, z[2])):
                v = r693_s.vec(M, col, rows); out.append(v.sum() == 1 and v[k] == 1)
            return any(out)
        rest = [y for y in Hr if y not in (x, xp)]
        pr = all_pims(rest)
        ext = [I for I in pr if any(r693_s.induced_full(Hr, I + [z]) for z in (x, xp))]
        st[('Z - group: has PIM', bool(pr), 'some PIM extends', bool(ext))] += 1
        if pr: st[('fraction of rest-PIMs extending == 1', len(ext) == len(pr))] += 1
        pims = all_pims(Hr)
        if not pims: st['no PIM (Lemma F counterexample!)'] += 1; continue
        for I in pims:
            cnt = sum(pure(z) for z in I); grp = any(z in (x, xp) for z in I if pure(z))
            st[('pure-e_i picked count', cnt, 'includes group cell', grp)] += 1
        st[('remainder', 'some PIM picks a group cell')] += any(any(z in (x, xp) for z in I) for I in pims)
        st[('remainder', 'total')] += 1
print('STATS', dict(sorted(st.items(), key=str)))
