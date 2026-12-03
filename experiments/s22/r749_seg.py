# Round 749: segment lemma test. In reduced solutions with >= 2 rank-2 groups (maxr2 = 3), walk H_c' (type-c groups +
# rank-2 groups, on b-values) and H_b' from each rank-2 edge through FREE typed groups (both cells non-vanishing,
# non-bad). Claim: if the walk reaches another rank-2 edge p', the interior groups are among the owners q_p, q_p'.
import sys, random, time, itertools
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
    r = reduced_model(H, need_r2=True, maxr2=3, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
    if len(R2) < 2: continue
    st[('solutions with rank-2 count', len(R2))] += 1
    typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
    nzb = lambda v: any(z[('b', v, i)] for i in range(d)); nzc = lambda u: any(z[('c', u, i)] for i in range(d))
    nonvan = {x: nzb(x[1]) and nzc(x[2]) for x in H}
    bad = {}
    for x in H:
        if x[0] in R2: bad[x] = False; continue
        if typ[x[0]] == 'c': bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'b' and nonvan[y] and y[1] == x[1] for y in H)
        else: bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'c' and nonvan[y] and y[2] == x[2] for y in H)
    G = [[x for x in H if x[0] == g] for g in range(d)]
    free = {g: g in typ and all(nonvan[x] and not bad[x] for x in G[g]) for g in range(d)}
    own = {}
    for p in R2:
        jp = [s for s in opts[cases[p]][0] if s != sdr[p]][0]; own[p] = sdr.index(jp)
    for k, t in ((1, 'c'), (2, 'b')):
        E = {g: (G[g][0][k], G[g][1][k]) for g in range(d) if g in R2 or typ[g] == t}
        at = {}
        for g, e in E.items():
            for v in e: at.setdefault(v, []).append(g)
        for p in R2:
            for v0 in E[p]:
                v, prev, inter = v0, p, []
                while True:
                    nxt = [g for g in at[v] if g != prev]
                    if not nxt: res = 'end'; break
                    g = nxt[0]
                    if g in R2:
                        res = 'rank2' if g != p else 'self'; break
                    if not free[g]: res = 'forced'; break
                    inter.append(g); e = E[g]; v = e[1] if e[0] == v else e[0]; prev = g
                    if len(inter) > d: res = 'loop'; break
                if res == 'rank2':
                    ok = set(inter) <= {own[p], own[g]}
                    st[('H' + t, 'segment to rank2', 'interior within owners', ok, 'len', len(inter))] += 1
                    if not ok and shown < 3: shown += 1; print('BAD', H, R2, own, inter, flush=True)
                else:
                    st[('H' + t, res, 'len', len(inter))] += 1
print('d', d, 'STATS'); [print(v, k) for k, v in sorted(st.items(), key=str)]
