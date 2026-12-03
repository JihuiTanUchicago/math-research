# Round 749: configurations in reduced solutions with exactly two rank-2 groups p1, p2.
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
def comp(edges, k0):
    seen = {k0}; ch = True
    while ch:
        ch = False
        for k, e in edges.items():
            if k not in seen and set(e) & {v for kk in seen for v in edges[kk]}: seen.add(k); ch = True
    return seen
st = Counter(); t0 = time.time(); tot = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    r = reduced_model(H, need_r2=True, maxr2=2, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
    if len(R2) != 2: continue
    tot += 1
    typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
    G = [[x for x in H if x[0] == g] for g in range(d)]
    own = {}
    for p in R2:
        jp = [s for s in opts[cases[p]][0] if s != sdr[p]][0]; own[p] = sdr.index(jp)
    p1, p2 = R2
    ownrel = ('q1 is p2', own[p1] == p2, 'q2 is p1', own[p2] == p1, 'same owner', own[p1] == own[p2])
    shareb = any(x[1] == y[1] for x in G[p1] for y in G[p2]); sharec = any(x[2] == y[2] for x in G[p1] for y in G[p2])
    ec = {g: (G[g][0][1], G[g][1][1]) for g in range(d) if g in R2 or typ[g] == 'c'}
    eb = {g: (G[g][0][2], G[g][1][2]) for g in range(d) if g in R2 or typ[g] == 'b'}
    samec = p2 in comp(ec, p1); sameb = p2 in comp(eb, p1)
    st[(ownrel, 'share b,c', (shareb, sharec), 'same comp Hc,Hb', (samec, sameb))] += 1
print('d', d, 'TOTAL', tot)
for k, v in sorted(st.items(), key=lambda t: -t[1]): print(v, k)
