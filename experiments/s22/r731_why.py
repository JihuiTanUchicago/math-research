# Round 731b: one rank-2 group, plain deletion fails: what changes in the radius-0 re-solve? Compare statuses of the
# re-solved pattern with the original: which vectors (p's own / neighbours' / others) change coordinates, and how.
import sys, random, time
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
st = Counter(); t0 = time.time(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, maxr2=1, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    p = next(q for q in range(d) if len(opts[cases[q]][0]) == 2)
    r1 = [k for k, o in enumerate(opts) if len(o[0]) == 1]
    S = sorted(opts[cases[p]][0]); G = [x for x in H if x[0] == p]; dele = False
    for idx in S:
        oth = S[0] if S[1] == idx else S[1]
        for t in 'bc':
            k = next(k for k, o in enumerate(opts) if o[0] == frozenset([idx]) and o[1] == t)
            za = dict(z)
            for x in G:
                if t == 'b': za[('b', x[1], oth)] = False
                else: za[('c', x[2], oth)] = False
            fix = {q: cases[q] for q in range(d) if q != p}; fix[p] = k
            if reduced_model(H, fix=fix, zassign=za) is not None: dele = True
    if dele: continue
    # minimal-change re-solve: try to keep all statuses except those of vectors in p's cells (b and c values)
    pv = {('b', x[1]) for x in G} | {('c', x[2]) for x in G}
    za = {key: val for key, val in z.items() if (key[0], key[1]) not in pv}
    rr = reduced_model(H, fix={q: cases[q] for q in range(d) if q != p}, force=(p, r1), zassign=za, want_z=True)
    st[('re-solve changing only the statuses of p\'s own vectors', rr is not None)] += 1
    if rr is not None and shown < 2:
        shown += 1
        cs2, _, z2, sdr2 = rr
        print('EX', H, 'p', p, 'S_p', S, 'sdr', sdr[p], '->', sorted(opts[cs2[p]][0]), opts[cs2[p]][1], flush=True)
        for key in sorted(pv):
            print('   ', key, ''.join('1' if z[(key[0], key[1], i)] else '.' for i in range(d)), '->', ''.join('1' if z2[(key[0], key[1], i)] else '.' for i in range(d)), flush=True)
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
