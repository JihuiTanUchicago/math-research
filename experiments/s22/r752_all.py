# Round 752: check selection rules against ALL reduced solutions (models projected to cases, SDR, statuses).
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r752_enumlib import enum_models
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
CAP = int(sys.argv[4])
st = Counter(); t0 = time.time(); seen = set(); shown = Counter()
def check(H, cases, opts, z, sdr, rule):
    R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
    typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
    nzb = lambda v: any(z[('b', v, i)] for i in range(d)); nzc = lambda u: any(z[('c', u, i)] for i in range(d))
    nonvan = {x: nzb(x[1]) and nzc(x[2]) for x in H}
    bad = {}
    for x in H:
        if x[0] in R2: bad[x] = False; continue
        if typ[x[0]] == 'c': bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'b' and nonvan[y] and y[1] == x[1] for y in H)
        else: bad[x] = nonvan[x] and any(y[0] in typ and typ[y[0]] == 'c' and nonvan[y] and y[2] == x[2] for y in H)
    G = [[x for x in H if x[0] == g] for g in range(d)]
    own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
    def degen(x, p):
        jp = [s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]
        sb = [i for i in range(d) if z[('b', x[1], i)]]; sc = [i for i in range(d) if z[('c', x[2], i)]]
        return sb == [jp] or sc == [jp]
    cand = []
    for g in range(d):
        if g not in R2: cand.append([x for x in G[g] if nonvan[x] and not bad[x]]); continue
        nd = [x for x in G[g] if not degen(x, g)]
        if rule == 'plain': cand.append(G[g])
        elif rule == 'V4':
            isowner = any(own[h] == g for h in R2 if h != g)
            cand.append(G[g] if isowner or not nd else nd)
        else: cand.append(nd if nd else G[g])   # 'nondeg' (R165 / R167 rule when applicable)
    for pick in itertools.product(*cand):
        if len({x[1] for x in pick}) < d or len({x[2] for x in pick}) < d: continue
        Bs = {x[1] for x in pick}; Cs = {x[2] for x in pick}; P = set(pick)
        if any(x not in P and x[1] in Bs and x[2] in Cs for x in H): continue
        return True
    return False
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen: continue
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    seen.add(key); st['supports'] += 1; nm = 0
    for cases, opts, z, sdr in enum_models(H, cap=CAP):
        nm += 1
        R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
        if not R2: st['models rank-1 only'] += 1; continue
        own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
        ownrel = any(own[p] in R2 for p in R2)
        cls = 'one rank-2 (R165)' if len(R2) == 1 else ('no owner relation (R167)' if not ownrel else 'owner relation (V4)')
        st[(cls, 'plain', check(H, cases, opts, z, sdr, 'plain'))] += 1
        rule = 'V4' if cls == 'owner relation (V4)' else 'nondeg'
        ok = check(H, cases, opts, z, sdr, rule)
        st[(cls, rule, ok)] += 1
        if not ok and shown[cls] < 2:
            shown[cls] += 1; print('FAIL', cls, H, [(sorted(opts[c][0]), opts[c][1]) for c in cases], 'sdr', sdr, 'z', sorted(k for k, v in z.items() if v), flush=True)
    st[('models capped', nm >= CAP)] += 1
print('d', d, 'STATS'); [print(v, k) for k, v in sorted(st.items(), key=str)]
