# Round 727b: why the concrete move fails: check the four rules directly on the modified pattern and report which
# rule is violated in which group (p itself or another group), for the best of the four concrete variants.
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
def violations(H, cases, opts, z):
    out = []
    G = [[x for x in H if x[0] == p] for p in range(d)]
    nzb = lambda x, i: z[('b', x[1], i)]; nzc = lambda x, i: z[('c', x[2], i)]
    for p in range(d):
        S, f = opts[cases[p]]
        for x in G[p]:
            for i in range(d):
                if i in S: continue
                if (len(S) == 2 or f == 'b') and nzb(x, i): out.append(('zero', p))
                if (len(S) == 2 or f == 'c') and nzc(x, i): out.append(('zero', p))
        for i in S:
            if not any(nzb(x, i) and nzc(x, i) for x in G[p]): out.append(('diag', p))
        for j, k in itertools.permutations(range(d), 2):
            t = [nzb(x, j) and nzc(x, k) for x in G[p]]
            if len(t) == 2 and t[0] != t[1]: out.append(('offdiag', p))
    return out
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    assert not violations(H, cases, opts, z)
    for p in [p for p in range(d) if len(opts[cases[p]][0]) == 2]:
        S = sorted(opts[cases[p]][0]); G = [x for x in H if x[0] == p]
        best = None
        for idx in S:
            oth = S[0] if S[1] == idx else S[1]
            for t in 'bc':
                k = next(k for k, o in enumerate(opts) if o[0] == frozenset([idx]) and o[1] == t)
                za = dict(z)
                for x in G:
                    if t == 'b': za[('b', x[1], oth)] = False
                    else: za[('c', x[2], oth)] = False
                cs = list(cases); cs[p] = k
                v = violations(H, cs, opts, za)
                kinds = tuple(sorted({(a, 'p' if q == p else 'other') for a, q in v}))
                if best is None or len(v) < best[0]: best = (len(v), kinds)
        st[('best concrete variant violations', best[1])] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=lambda kv: -kv[1])))
