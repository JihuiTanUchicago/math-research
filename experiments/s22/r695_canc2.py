# Round 695: cancellation step. In a hard-core remainder (all-pairs, no vanishing, cancellation group {x, x'} with
# parallel c-vectors ~ e_i or parallel b-vectors ~ e_i), delete every value whose vector is a multiple of e_i and drop
# index i: the rest is full with d - 1 a-values (both x, x' vanish). Get a PIM I'' of the rest (brute force) and test
# whether I'' + x or I'' + x' is a PIM of the remainder; also test 'some PIM of the rest extends'.
import sys, random, time, itertools
from collections import Counter
import numpy as np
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
def all_pims(H):
    groups = [[x for x in H if x[0] == a] for a in sorted({x[0] for x in H})]
    return [list(s) for s in itertools.product(*groups) if r693_s.induced_full(H, list(s))]
if __name__ == '__main__':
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
            any_ok = False; ng = 0
            for (x, xp) in P.canc_groups(Hr, B, C, rows):
                ng += 1
                # find the index i: parallel pure vectors
                vc = [r693_s.vec(C, z[2], rows) for z in (x, xp)]; vb = [r693_s.vec(B, z[1], rows) for z in (x, xp)]
                if all(v.sum() == 1 for v in vc) and (vc[0] == vc[1]).all(): k = int(np.nonzero(vc[0])[0][0]); mode = 'c-parallel'
                elif all(v.sum() == 1 for v in vb) and (vb[0] == vb[1]).all(): k = int(np.nonzero(vb[0])[0][0]); mode = 'b-parallel'
                else: st['cancellation not pure-parallel'] += 1; continue
                i = rows[k]; rows2 = [r for r in rows if r != i]
                def pure(M, col):
                    v = r693_s.vec(M, col, rows); return v.sum() == 1 and v[k] == 1
                H2 = [y for y in Hr if not (pure(B, y[1]) or pure(C, y[2]))]
                if len({y[0] for y in H2}) != len({y[0] for y in Hr}) - 1: st[('a-values after deletion != d-1', mode)] += 1; continue
                pims = all_pims(H2)
                if not pims: st['rest has no PIM (would contradict Lemma F for smaller)'] += 1; continue
                first = pims[0]
                ext1 = any(r693_s.induced_full(Hr, first + [z]) for z in (x, xp))
                extall = any(r693_s.induced_full(Hr, I + [z]) for I in pims for z in (x, xp))
                st[(mode, 'first PIM extends', ext1, 'some PIM extends', extall)] += 1
                any_ok |= extall
            if ng: st[('remainder: some cancellation group works', any_ok)] += 1
    print('STATS', dict(st))
