# Round 754: models where every rank-2 group lies on an owner cycle. Claim: the feasible set F of choices for P equals
# the set of PIMs of the sub-support Z_P (cells of rank-2 groups only).
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r752_enumlib import enum_models
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
CAP = int(sys.argv[4]); st = Counter(); t0 = time.time(); seen = set(); shown = 0
def isPIM(pick, cells):
    if len({c[1] for c in pick}) < len(pick) or len({c[2] for c in pick}) < len(pick): return False
    Bs = {c[1] for c in pick}; Cs = {c[2] for c in pick}; P = set(pick)
    return not any(c not in P and c[0] in {q[0] for q in pick} and c[1] in Bs and c[2] in Cs for c in cells)
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    seen.add(key); G = [[x for x in H if x[0] == g] for g in range(d)]
    for cases, opts, z, sdr in enum_models(H, cap=CAP):
        R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
        if len(R2) < 2: continue
        own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
        def oncyc(p):
            g, path = p, []
            while g in R2 and g not in path: path.append(g); g = own[g]
            return g in R2 and p in path[path.index(g):]
        if not all(oncyc(p) for p in R2): continue
        typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
        nonvan = {c: any(z[('b', c[1], t)] for t in range(d)) and any(z[('c', c[2], t)] for t in range(d)) for c in H}
        bad = {}
        for c in H:
            if c[0] in R2: bad[c] = False; continue
            if typ[c[0]] == 'c': bad[c] = nonvan[c] and any(e[0] in typ and typ[e[0]] == 'b' and nonvan[e] and e[1] == c[1] for e in H)
            else: bad[c] = nonvan[c] and any(e[0] in typ and typ[e[0]] == 'c' and nonvan[e] and e[2] == c[2] for e in H)
        base = [None if g in R2 else [c for c in G[g] if nonvan[c] and not bad[c]] for g in range(d)]
        ZP = [c for c in H if c[0] in R2]
        F = set(); L = set()
        for zz in itertools.product((0, 1), repeat=len(R2)):
            pk = [G[g][zz[R2.index(g)]] for g in R2]
            if isPIM(pk, ZP): L.add(zz)
            cand = [[G[g][zz[R2.index(g)]]] if g in R2 else base[g] for g in range(d)]
            for pick in itertools.product(*cand):
                if isPIM(list(pick), H): F.add(zz); break
        allr2 = len(R2) == d
        st[('all rank-2', allr2, 'F == PIMs of Z_P', F == L, 'nonempty', bool(F))] += 1
        if F != L and shown < 3: shown += 1; print('DIFF', H, R2, own, sorted(F), sorted(L), flush=True)
print('d', d, 'supports', len(seen)); [print(v, k) for k, v in sorted(st.items(), key=str)]
