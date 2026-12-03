# Round 731: reduced solutions with exactly one rank-2 group p. (1) radius 0: other cases fixed, p forced rank 1.
# (2) plain deletion move (F080) at either index and type, all other statuses unchanged.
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
    if r is None: st['no solution with exactly one rank-2 group'] += 1; continue
    cases, opts, z, sdr = r
    p = next(q for q in range(d) if len(opts[cases[q]][0]) == 2)
    r1 = [k for k, o in enumerate(opts) if len(o[0]) == 1]
    rad0 = reduced_model(H, fix={q: cases[q] for q in range(d) if q != p}, force=(p, r1)) is not None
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
    st[('radius 0', rad0, 'plain deletion', dele)] += 1
    if not rad0 and shown < 2:
        shown += 1; print('NORAD0', H, 'cases', [(sorted(opts[c][0]), opts[c][1]) for c in cases], 'sdr', sdr, flush=True)
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
