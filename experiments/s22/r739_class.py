# Round 739: split rank-2 groups classified by the sign pattern (b_x[j], c_x[j], b_y[i], c_y[i]) where x carries i
# (the SDR index) and y carries j. For each class: does the F080 single-group deletion (some index/type, everything
# else unchanged) succeed? does the F082 index-k move (k = j: all rank-2 groups with k as non-SDR index drop k)?
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
def f080(H, cases, opts, z, p):
    S = sorted(opts[cases[p]][0]); G = [x for x in H if x[0] == p]
    for idx in S:
        oth = S[0] if S[1] == idx else S[1]
        for t in 'bc':
            k = next(k for k, o in enumerate(opts) if o[0] == frozenset([idx]) and o[1] == t)
            za = dict(z)
            for x in G:
                if t == 'b': za[('b', x[1], oth)] = False
                else: za[('c', x[2], oth)] = False
            fix = {q: cases[q] for q in range(d)}; fix[p] = k
            if reduced_model(H, fix=fix, zassign=za) is not None: return True
    return False
def f082(H, cases, opts, z, sdr, k):
    Q = [q for q in range(d) if len(opts[cases[q]][0]) == 2 and k in opts[cases[q]][0] and sdr[q] != k]
    for types in itertools.product('bc', repeat=len(Q)):
        za = dict(z); fix = {q: cases[q] for q in range(d)}
        for q, t in zip(Q, types):
            fix[q] = next(i for i, o in enumerate(opts) if o[0] == frozenset([sdr[q]]) and o[1] == t)
            for x in H:
                if x[0] != q: continue
                if t == 'b': za[('b', x[1], k)] = False
                else: za[('c', x[2], k)] = False
        if reduced_model(H, fix=fix, zassign=za) is not None: return True
    return False
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    for p in range(d):
        S = opts[cases[p]][0]
        if len(S) != 2: continue
        i = sdr[p]; j = next(k for k in S if k != i); G = [x for x in H if x[0] == p]
        car = lambda x, k: z[('b', x[1], k)] and z[('c', x[2], k)]
        xs = [x for x in G if car(x, i) and not car(x, j)]; ys = [y for y in G if car(y, j) and not car(y, i)]
        if len(xs) != 1 or len(ys) != 1: st['not split'] += 1; continue
        x, y = xs[0], ys[0]
        cls = ''.join('1' if v else '0' for v in (z[('b', x[1], j)], z[('c', x[2], j)], z[('b', y[1], i)], z[('c', y[2], i)]))
        st[('class bx[j] cx[j] by[i] cy[i] =', cls, 'F080', f080(H, cases, opts, z, p), 'F082 at j', f082(H, cases, opts, z, sdr, j))] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
