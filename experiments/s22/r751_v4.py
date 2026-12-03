# Round 748: reduced solutions with exactly two rank-2 groups: does the direct selection rule (non-vanishing non-bad
# cell in every typed group, any cell of each rank-2 group) give a PIM?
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
    r = reduced_model(H, need_r2=True, maxr2=3, want_z=True)
    if r is None: continue
    cases, opts, z, sdr = r
    R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
    if len(R2) < 2: continue
    typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
    nzb = lambda v: any(z[('b', v, i)] for i in range(d)); nzc = lambda u: any(z[('c', u, i)] for i in range(d))
    nonvan = {x: nzb(x[1]) and nzc(x[2]) for x in H}
    bad = {}
    for x in H:
        if x[0] in R2: bad[x] = False; continue
        t = typ[x[0]]
        if t == 'c': bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'b' and nonvan[y] and y[1] == x[1] for y in H)
        else: bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'c' and nonvan[y] and y[2] == x[2] for y in H)
    G = [[x for x in H if x[0] == g] for g in range(d)]
    def degen(x, p):
        jp = [s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]
        sb = [i for i in range(d) if z[('b', x[1], i)]]; sc = [i for i in range(d) if z[('c', x[2], i)]]
        return sb == [jp] or sc == [jp]
    rcand = {}
    for p in R2:
        own_ = {g: sdr.index([s_ for s_ in opts[cases[g]][0] if s_ != sdr[g]][0]) for g in R2}
        g_ = p; seen_ = []
        while g_ in R2 and g_ not in seen_: seen_.append(g_); g_ = own_[g_]
        oncycle = g_ in R2 and p in seen_[seen_.index(g_):]
        isowner = any(own_[h] == p for h in R2 if h != p)
        nd = [x for x in G[p] if not degen(x, p)] if not isowner else list(G[p])
        st[('owns a rank-2 group', isowner)] += 1
        st[('degenerate cells in rank-2 group', 2 - len(nd))] += 1
        rcand[p] = nd if nd else G[p]
    cand = [rcand[g] if g in R2 else [x for x in G[g] if nonvan[x] and not bad[x]] for g in range(d)]
    found = False
    for pick in itertools.product(*cand):
        if len({x[1] for x in pick}) < d or len({x[2] for x in pick}) < d: continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
        found = True; break
    st[('rank-2 count', len(R2), 'found with V4 (non-degenerate unless owner of a rank-2 group)', found)] += 1
print('d', d, 'STATS', dict(st))
