# Round 736: rank-2 groups in reduced solutions. For a rank-2 group p on {i, j} with SDR index i, let q be the SDR
# owner of j. Questions: is q a neighbour of p (shares a b- or c-value with a cell of p)? Is q rank 1 or rank 2? Which
# of p's cells carry i and j (b[k] c[k] nonzero), and are p's cells 'pure' (vectors supported on one index)?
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
    for p in range(d):
        S = opts[cases[p]][0]
        if len(S) != 2: continue
        i = sdr[p]; j = next(k for k in S if k != i); q = sdr.index(j)
        cells = [x for x in H if x[0] == p]
        nbr = any(w[0] == q and (w[1] == x[1] or w[2] == x[2]) for x in cells for w in H)
        st[('owner q of other index is a neighbour', nbr, 'q rank', len(opts[cases[q]][0]))] += 1
        carry = tuple(sorted(tuple(k for k in (i, j) if z[('b', x[1], k)] and z[('c', x[2], k)]) for x in cells))
        st[('p cells carry (by index own=i, other=j)', tuple(tuple('i' if k == i else 'j' for k in c) for c in carry))] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
