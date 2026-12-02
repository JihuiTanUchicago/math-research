# Round 693: executable version of the R149 induction S(Z, X) over F2, checked on random full tight supports.
import sys, random, time, itertools
from collections import Counter
import numpy as np
import r663_claw as R
from r666_lin import tight_lp
from r676_model import Q_format_model
from r683_pim import brute
class Fail(Exception): pass
def vec(M, col, rows): return np.array([M[r, col] for r in rows]) % 2
def induced_full(H, I):
    if len({x[0] for x in I}) != len({x[0] for x in H}) or len(I) != len({x[0] for x in H}): return False
    for f in range(3):
        if len({x[f] for x in I}) < len(I): return False
    vals = [{x[f] for x in I} for f in range(3)]
    return not any(y not in I and all(y[f] in vals[f] for f in range(3)) for y in H)
def S(H, B, C, rows, X, st):
    if not X:
        groups = Counter(x[0] for x in H)
        single = [x for x in H if groups[x[0]] == 1]
        if single:
            X = [single[0]]
        else:
            for x in H:
                for f, M in ((1, B), (2, C)):
                    if not vec(M, x[f], rows).any():
                        st['vanishing deletion'] += 1
                        H2 = [y for y in H if y[f] != x[f]]
                        return S(H2, B, C, rows, [], st)
            if not H: st['finished (empty)'] += 1; return []
            st['fallback brute force on nonempty all-pairs remainder'] += 1
            H2, d2 = R.relabel(H)
            # brute PIM on H directly
            groups = [[x for x in H if x[0] == a] for a in sorted({x[0] for x in H})]
            for sel in itertools.product(*groups):
                if induced_full(H, list(sel)): return list(sel)
            raise Fail('no PIM in fallback (Lemma F counterexample?)')
    x = X[0]; ri = [k for k, r in enumerate(rows) if B[r, x[1]] and C[r, x[2]]]
    if len(ri) != 1: raise Fail('singleton cell not covering exactly one index')
    i = rows[ri[0]]
    def pure_i(M, col):
        v = vec(M, col, rows); return v.any() and v.sum() == 1 and v[ri[0]]
    H2 = [y for y in H if not (pure_i(B, y[1]) or pure_i(C, y[2]))]
    rows2 = [r for r in rows if r != i]
    if len({y[0] for y in H2}) != len({y[0] for y in H}) - 1: raise Fail('a-values lost in Z\'\'')
    Xn = [z for z in X[1:] if z in H2]
    if len(Xn) != len(X) - 1: raise Fail('other singleton deleted')
    for f, other in ((1, 2), (2, 1)):
        part = next((y for y in H if y != x and y[f] == x[f]), None)
        if part is None: continue
        mate = next((y for y in H if y != part and y[0] == part[0]), None)
        if mate is None or mate not in H2: raise Fail('partner group lost its mate')
        Mo = C if other == 2 else B; Mf = B if f == 1 else C
        if Mf[i, mate[f]]:  # case (ii): mate's f-vector has an i-component
            if mate not in Xn: Xn.append(mate); st['case (ii)'] += 1
        else: st['case (i)'] += 1
    I2 = S(H2, B, C, rows2, Xn, st)
    return I2 + [x]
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
        Hp, Bm, Cm = out; B, C = np.array(Bm), np.array(Cm); d = len(Bm)
        try:
            I = S(Hp, B, C, list(range(d)), [], st)
            ok = induced_full(Hp, I); st[('output is PIM', ok)] += 1
            if not ok: print('NOT PIM', Hp, Bm, Cm, I, flush=True)
        except Fail as e:
            st[('FAIL', str(e))] += 1; print('FAIL', e, Hp, Bm, Cm, flush=True)
    print('STATS', dict(st))
