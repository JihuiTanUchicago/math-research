# Round 758: G3 targeted count. Groups p with typed owner and >= 2 rank-2 children: is RC5's choice for p consistent
# (killer -> w-bar has no vector exactly on e_{i_p}; no cross contact of the typed owner with w-bar)?
import sys, random, time, itertools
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
    seen.add(key); G = [[x for x in H if x[0] == g] for g in range(d)]
    for cases, opts, z, sdr in enum_models(H, cap=CAP):
        R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
        if len(R2) < 3: continue
        own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
        sup = lambda kind, v: frozenset(t for t in range(d) if z[(kind, v, t)])
        typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
        for p in R2:
            q = own[p]
            if q in R2: continue
            kids = [r for r in R2 if own[r] == p]
            if len(kids) < 2: continue
            i, j = sdr[p], sdr[q]
            ic = [c for c in G[p] if sup('b', c[1]) == {i} or sup('c', c[2]) == {i}]
            killed = []
            for r in kids:
                for xr in [c for c in G[r] if sup('b', c[1]) == {i} or sup('c', c[2]) == {i}]:
                    for w in ic:
                        for a, bb in ((1, 2), (2, 1)):
                            if w[a] == xr[a] and {G[q][0][bb], G[q][1][bb]} == {w[bb], xr[bb]}: killed.append(r)
            if killed:
                wbar = [c for c in G[p] if c not in ic][0]
                no_ei = not (sup('b', wbar[1]) == {i} or sup('c', wbar[2]) == {i})
                contact = any(x[0] == q and ((typ[q] == 'b' and x[1] == wbar[1]) or (typ[q] == 'c' and x[2] == wbar[2])) for x in H)
                st[('killer present', 'w-bar has no e_i vector', no_ei, 'cross contact with w-bar', contact)] += 1
            else:
                st[('no killer', 'children', len(kids))] += 1
print('d', d, 'supports', len(seen)); [print(v, k) for k, v in sorted(st.items(), key=str)]
