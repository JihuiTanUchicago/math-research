# Round 757: GAP G1. 2-cycles {p, p'} with children (rank-2 r with q_r in the pair). Count child j-cells sharing values
# with both pair groups, and whether some pair-local choice (distinct values, no unpicked pair cell induced) also leaves
# every child j-cell with at most one value taken by the pair picks.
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
        for p in R2:
            pp = own[p]
            if pp not in R2 or own[pp] != p or p > pp: continue
            kids = [r for r in R2 if own[r] in (p, pp) and r not in (p, pp)]
            if not kids: continue
            jcells = []
            for r in kids:
                jr = sdr[own[r]]
                jcells += [c for c in G[r] if sup('b', c[1]) == {jr} or sup('c', c[2]) == {jr}]
            both = any(any(c[1] == e[1] or c[2] == e[2] for e in G[p]) and any(c[1] == e[1] or c[2] == e[2] for e in G[pp]) for c in jcells)
            good = 0; total = 0
            for a, b in itertools.product((0, 1), repeat=2):
                x, y = G[p][a], G[pp][b]
                if x[1] == y[1] or x[2] == y[2]: continue
                if any(u[1] in (x[1], y[1]) and u[2] in (x[2], y[2]) for u in (G[p][1 - a], G[pp][1 - b])): continue
                total += 1
                if not any(c[1] in (x[1], y[1]) and c[2] in (x[2], y[2]) for c in jcells): good += 1
            st[('child j-cell touching both pair groups', both, 'pair-local choices', total, 'protecting', good)] += 1
print('d', d, 'supports', len(seen)); [print(v, k) for k, v in sorted(st.items(), key=str)]
