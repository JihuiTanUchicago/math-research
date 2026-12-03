# Round 729: Lemma K on tight two-cell-group supports (random matchings generator), larger d and deficiency.
# r = nu_ind (= Q on these supports, C642 data); check over F2 by SAT that Q(Z) >= r (sanity) and that some group
# can be deleted with Q(Z - G_p) >= r. Record deficiency d - r.
import sys, random, time
from collections import Counter
import r663_claw as R
from r666_lin import tight_lp
from r723_fast import twosat_fast
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
st = Counter(); t0 = time.time()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.75), rand_matching(0.75)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or twosat_fast(H, d) or not tight_lp(H): continue
    r = R.nuind(H)
    if r < 2: continue
    ok = any(R.Qge([x for x in H if x[0] != p], r) for p in range(d))
    st[('deficiency', d - r, 'Lemma K (some group deletable, F2)', ok)] += 1
    if not ok: print('LEMMA K FAILS?', H, r, flush=True)
    if sum(st.values()) % 10 == 0: print('PARTIAL', dict(sorted(st.items(), key=str)), flush=True)
print('d', d, 'STATS', dict(sorted(st.items(), key=str)))
