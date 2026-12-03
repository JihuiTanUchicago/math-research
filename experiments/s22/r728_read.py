# Round 728: direct read-off from reduced-system solutions (C712). Candidates: (A) some choice of SDR-index carriers
# (b[i_p] c[i_p] nonzero) is a PIM; (B) every such choice is a PIM.
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
from r708_rule import is_pim
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    for need in (True, False):
        r = reduced_model(H, need_r2=need, want_z=True)
        if r is None: continue
        cases, opts, z, sdr = r
        car = [[x for x in H if x[0] == p and z[('b', x[1], sdr[p])] and z[('c', x[2], sdr[p])]] for p in range(d)]
        res = [is_pim(H, list(I)) for I in itertools.product(*car)]
        k2 = sum(len(opts[c][0]) == 2 for c in cases)
        st[('rank-2 groups', min(k2, 2), 'some carrier choice PIM', any(res), 'all', all(res))] += 1
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
