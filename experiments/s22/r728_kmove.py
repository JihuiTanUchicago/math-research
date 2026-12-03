# Round 728c: index-k move. For an index k, every rank-2 group q with k in S_q and SDR index != k drops k: it becomes
# rank 1 at its SDR index with a type t_q (zero coordinate k of both b-vectors (t = b) or both c-vectors (t = c) of
# q); all other statuses and cases unchanged. Check the four rules + SDR (SAT with everything fixed). Question: for
# every solution with rank-2 groups, does some k and some choice of types work?
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    found = False
    for k in range(d):
        Q = [q for q in range(d) if len(opts[cases[q]][0]) == 2 and k in opts[cases[q]][0] and sdr[q] != k]
        if not Q: continue
        for types in itertools.product('bc', repeat=len(Q)):
            za = dict(z); fix = {q: cases[q] for q in range(d)}
            for q, t in zip(Q, types):
                fix[q] = next(i for i, o in enumerate(opts) if o[0] == frozenset([sdr[q]]) and o[1] == t)
                for x in H:
                    if x[0] != q: continue
                    if t == 'b': za[('b', x[1], k)] = False
                    else: za[('c', x[2], k)] = False
            if reduced_model(H, fix=fix, zassign=za) is not None: found = True; break
        if found: break
    st[('some index-k move works', found)] += 1
print('d', d, 'STATS', dict(st))
