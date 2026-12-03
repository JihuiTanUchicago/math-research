# Round 755: owner cycles of length >= 3. Rule: every group of the cycle takes its non-i-cell (the cell without a
# vector supported exactly on {i_p}; any cell if none). Check: (a) no mixed cell (b on {j}, c on {i} or vice versa),
# (b) at most one i-cell and one j-cell per group, i-cell != j-cell, (c) the rule gives a PIM of the cycle's cells.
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
    return not any(c not in P and c[1] in Bs and c[2] in Cs for c in cells)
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
        done = set()
        for p in R2:
            if p in done: continue
            g, path = p, []
            while g in R2 and g not in path: path.append(g); g = own[g]
            if g not in R2: continue
            cyc = path[path.index(g):]
            if p not in cyc: continue
            done |= set(cyc)
            if len(cyc) < 3: continue
            pick = []; okstruct = True
            for q in cyc:
                i, j = sdr[q], sdr[own[q]]
                types = [(sup('b', c[1]), sup('c', c[2])) for c in G[q]]
                mixed = any((b == {j} and c == {i}) or (b == {i} and c == {j}) for b, c in types)
                icells = [c for c, (b, cc) in zip(G[q], types) if b == {i} or cc == {i}]
                jcells = [c for c, (b, cc) in zip(G[q], types) if b == {j} or cc == {j}]
                if mixed or len(icells) > 1 or len(jcells) > 1 or (icells and icells == jcells): okstruct = False
                non_i = [c for c in G[q] if c not in icells]
                pick.append(non_i[0])
            cells = [c for c in H if c[0] in cyc]
            ok = isPIM(pick, cells)
            alt = [([c for c in G[q] if c != pk][0] if k == 0 else pk) for k, (q, pk) in enumerate(zip(cyc, pick))]
            st[('mixed pick (first group flipped) is PIM', isPIM(alt, cells))] += 1
            st[('cycle length', len(cyc), 'structure lemma', okstruct, 'rule gives PIM of cycle', ok)] += 1
            if not ok and shown < 3: shown += 1; print('FAIL', H, cyc, flush=True)
print('d', d, 'supports', len(seen)); [print(v, k) for k, v in sorted(st.items(), key=str)]
