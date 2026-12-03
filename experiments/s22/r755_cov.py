# Round 755: which reduced solutions are covered by the proved theorems (R158 rank-1 only, R165 one rank-2, R167 no
# owner relation, R168 single owner pair with exactly two rank-2 groups, R169-R171 all rank-2 groups on owner cycles).
import sys, random, time
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r752_enumlib import enum_models
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
CAP = int(sys.argv[4]); st = Counter(); t0 = time.time(); seen = set()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    seen.add(key)
    for cases, opts, z, sdr in enum_models(H, cap=CAP):
        R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
        if not R2: st['R158'] += 1; continue
        if len(R2) == 1: st['R165'] += 1; continue
        own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
        if not any(own[p] in R2 for p in R2): st['R167'] += 1; continue
        def oncyc(p):
            g, path = p, []
            while g in R2 and g not in path: path.append(g); g = own[g]
            return g in R2 and p in path[path.index(g):]
        if all(oncyc(p) for p in R2): st['R169-R171 (all on cycles)'] += 1; continue
        if len(R2) == 2: st['R168 (one pair)'] += 1; continue
        st['uncovered'] += 1
print('d', d, 'supports', len(seen), 'models', sum(st.values())); [print(v, k) for k, v in sorted(st.items(), key=str)]
