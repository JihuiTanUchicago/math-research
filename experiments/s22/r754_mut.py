# Round 754: isolated mutual owner pairs (exactly two rank-2 groups p, p' with S_p = S_p'), all reduced solutions.
# Record: shares between p and p' (b/c), supports (relative to i = sdr[p], j = sdr[p']), feasible set F of (z_p, z_p').
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r752_enumlib import enum_models
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
CAP = int(sys.argv[4]); st = Counter(); sig = Counter(); t0 = time.time(); seen = set()
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen or not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    seen.add(key); G = [[x for x in H if x[0] == g] for g in range(d)]
    for cases, opts, z, sdr in enum_models(H, cap=CAP):
        R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
        if len(R2) != 2 or opts[cases[R2[0]]][0] != opts[cases[R2[1]]][0]: continue
        p, pp = R2; i, j = sdr[p], sdr[pp]
        typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
        sup = lambda kind, v: ''.join(sorted({i: 'i', j: 'j'}.get(t, '?') for t in range(d) if z[(kind, v, t)]))
        nonvan = {c: bool(sup('b', c[1])) and bool(sup('c', c[2])) for c in H}
        bad = {}
        for c in H:
            if c[0] in R2: bad[c] = False; continue
            if typ[c[0]] == 'c': bad[c] = nonvan[c] and any(e[0] in typ and typ[e[0]] == 'b' and nonvan[e] and e[1] == c[1] for e in H)
            else: bad[c] = nonvan[c] and any(e[0] in typ and typ[e[0]] == 'c' and nonvan[e] and e[2] == c[2] for e in H)
        base = [None if g in R2 else [c for c in G[g] if nonvan[c] and not bad[c]] for g in range(d)]
        def ok(a, b):
            cand = [[G[p][a]] if g == p else ([G[pp][b]] if g == pp else base[g]) for g in range(d)]
            for pick in itertools.product(*cand):
                if len({c[1] for c in pick}) < d or len({c[2] for c in pick}) < d: continue
                Bs = {c[1] for c in pick}; Cs = {c[2] for c in pick}; P = set(pick)
                if any(c not in P and c[1] in Bs and c[2] in Cs for c in H): continue
                return True
            return False
        F = tuple((a, b) for a in (0, 1) for b in (0, 1) if ok(a, b))
        st[('F size', len(F))] += 1
        # local pair-only feasibility: distinct values among the two picks and no unpicked pair cell with both values
        # taken by the two picks
        def loc(a, b):
            x, y = G[p][a], G[pp][b]
            if x[1] == y[1] or x[2] == y[2]: return False
            for u in (G[p][1 - a], G[pp][1 - b]):
                if u[1] in (x[1], y[1]) and u[2] in (x[2], y[2]): return False
            return True
        L = tuple((a, b) for a in (0, 1) for b in (0, 1) if loc(a, b))
        st[('F equals pair-local feasibility', F == L, 'F subset L', set(F) <= set(L))] += 1
        shares = tuple(sorted(('b' if c[1] == e[1] else 'c') for c in G[p] for e in G[pp] if c[1] == e[1] or c[2] == e[2]))
        sig[('shares', shares, 'F size', len(F), 'L size', len(L))] += 1
print('d', d, 'supports', len(seen)); [print(v, k) for k, v in sorted(st.items(), key=str)]
[print(v, k) for k, v in sorted(sig.items(), key=lambda t: -t[1])]
