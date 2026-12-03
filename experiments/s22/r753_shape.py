# Round 753: shapes of the owner forest inside P over all reduced solutions (capped).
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
        if len(R2) < 2: continue
        own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
        edges = sum(own[p] in R2 for p in R2)
        if not edges: continue
        cyc = 0; maxch = 0
        for p in R2:
            g, path = p, []
            while g in R2 and g not in path: path.append(g); g = own[g]
            if g in R2: cyc = max(cyc, len(path) - path.index(g))
            else: maxch = max(maxch, len(path))
        st[('rank-2', len(R2), 'owner edges', edges, 'max cycle', cyc, 'max chain to typed', maxch)] += 1
print('d', d, 'supports', len(seen)); [print(v, k) for k, v in sorted(st.items(), key=lambda t: -t[1])]
