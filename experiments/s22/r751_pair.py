# Round 751: owner-related pairs p -> p' = q_p (j_p = i_p'). Signature of supports relative to (i, j, k) with
# S_p = {i, j}, S_p' = {j, k}; shared values; feasible choices (F projected to (p, p')).
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r725_red import reduced_model
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
st = Counter(); sig = Counter(); t0 = time.time()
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
    own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
    pairs = [(p, own[p]) for p in R2 if own[p] in R2]
    if not pairs: continue
    typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
    nzb = lambda v: any(z[('b', v, i)] for i in range(d)); nzc = lambda u: any(z[('c', u, i)] for i in range(d))
    nonvan = {x: nzb(x[1]) and nzc(x[2]) for x in H}
    bad = {}
    for x in H:
        if x[0] in R2: bad[x] = False; continue
        if typ[x[0]] == 'c': bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'b' and nonvan[y] and y[1] == x[1] for y in H)
        else: bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'c' and nonvan[y] and y[2] == x[2] for y in H)
    G = [[x for x in H if x[0] == g] for g in range(d)]
    base = [None if g in R2 else [x for x in G[g] if nonvan[x] and not bad[x]] for g in range(d)]
    def ok(zz):
        cand = [[G[g][zz[R2.index(g)]]] if g in R2 else base[g] for g in range(d)]
        for pick in itertools.product(*cand):
            if len({x[1] for x in pick}) < d or len({x[2] for x in pick}) < d: continue
            Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
            if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
            return True
        return False
    F = {zz for zz in itertools.product((0, 1), repeat=len(R2)) if ok(zz)}
    st[('F nonempty', bool(F))] += 1
    for p, pp in pairs:
        i, j = sdr[p], sdr[pp]; k = [s_ for s_ in opts[cases[pp]][0] if s_ != j][0]
        name = {i: 'i', j: 'j', k: 'k'}
        def sup(kind, v):
            return ''.join(sorted(name.get(t, '?') for t in range(d) if z[(kind, v, t)]))
        mutual = own[pp] == p
        def cs(x):
            return (sup('b', x[1]), sup('c', x[2]))
        # orient cells of p and p' canonically by sorting signatures
        Sp = sorted(cs(x) for x in G[p]); Spp = sorted(cs(x) for x in G[pp])
        shares = tuple(sorted(('b' if x[1] == y[1] else 'c', cs(x), cs(y)) for x in G[p] for y in G[pp] if x[1] == y[1] or x[2] == y[2]))
        a, b = R2.index(p), R2.index(pp)
        feas = tuple(sorted({(cs(G[p][zz[a]]), cs(G[pp][zz[b]])) for zz in F}))
        sig[('mutual', mutual, 'p', tuple(Sp), "p'", tuple(Spp), 'shares', shares, 'feasible (p cell, p\' cell)', feas)] += 1
print('d', d, dict(st))
for k_, v in sorted(sig.items(), key=lambda t: -t[1]): print(v, k_)
