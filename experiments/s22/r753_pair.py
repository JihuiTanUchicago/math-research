# Round 753: owner pair p -> p' = q_p, q' = q_p' typed, exactly two rank-2 groups. All reduced solutions (capped).
# Claims: C1 at most one cell of p' kills x (p's degenerate cell); C2 a killer w forces w-bar to have one vector on
# <e_k> and the other on {j,k}; C3 rule V5 (p non-degenerate; p' takes w-bar if a killer exists, else its
# non-degenerate cell) gives a PIM.
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r752_enumlib import enum_models
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
CAP = int(sys.argv[4])
st = Counter(); t0 = time.time(); seen = set(); shown = 0
while time.time() - t0 < T:
    mb, mc = rand_matching(0.7), rand_matching(0.7)
    if set(map(frozenset, mb)) & set(map(frozenset, mc)): continue
    lb, lc = labels(mb), labels(mc); H = [(grp(x), lb[x], lc[x]) for x in range(n)]
    key = tuple(sorted(H))
    if key in seen: continue
    if not connected(H) or not twosat_fast(H, d) or not tight_lp(H): continue
    seen.add(key)
    G = [[x for x in H if x[0] == g] for g in range(d)]
    for cases, opts, z, sdr in enum_models(H, cap=CAP):
        R2 = [g for g in range(d) if len(opts[cases[g]][0]) == 2]
        if len(R2) != 2: continue
        own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
        pr = [(p, own[p]) for p in R2 if own[p] in R2 and own[own[p]] not in R2]
        if not pr: continue
        p, pp = pr[0]; qq = own[pp]
        i, j = sdr[p], sdr[pp]; k = sdr[qq]
        typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
        sup = lambda kind, v: frozenset(t for t in range(d) if z[(kind, v, t)])
        degen = lambda x, jj: sup('b', x[1]) == {jj} or sup('c', x[2]) == {jj}
        nd = [x for x in G[p] if not degen(x, j)]
        if len(nd) != 1: st[('p non-degenerate cells', len(nd))] += 1; continue
        y = nd[0]; x = [c for c in G[p] if c != y][0]
        def kills(w):
            def taken(kind, idx):
                val = x[idx]
                if w[idx] == val: return True
                t = 'c' if kind == 'b' else 'b'
                if typ[qq] == t and {G[qq][0][idx], G[qq][1][idx]} == {w[idx], val}: return True
                return False
            return taken('b', 1) and taken('c', 2)
        K = [w for w in G[pp] if kills(w)]
        st[('C1 killers of x', len(K))] += 1
        if K:
            wb = [c for c in G[pp] if c != K[0]][0]
            sb, sc = sup('b', wb[1]), sup('c', wb[2])
            st[('C2 w-bar shape ok', (sb == {k} and sc == {j, k}) or (sc == {k} and sb == {j, k}))] += 1
            choice = wb
        else:
            ndp = [c for c in G[pp] if not degen(c, k)]
            choice = ndp[0] if len(ndp) == 1 else None
        nzb = lambda v: bool(sup('b', v)); nzc = lambda u: bool(sup('c', u))
        nonvan = {c: nzb(c[1]) and nzc(c[2]) for c in H}
        bad = {}
        for c in H:
            if c[0] in R2: bad[c] = False; continue
            if typ[c[0]] == 'c': bad[c] = nonvan[c] and any(e[0] in typ and typ[e[0]] == 'b' and nonvan[e] and e[1] == c[1] for e in H)
            else: bad[c] = nonvan[c] and any(e[0] in typ and typ[e[0]] == 'c' and nonvan[e] and e[2] == c[2] for e in H)
        cand = [[y] if g == p else ([choice] if (g == pp and choice) else (G[g] if g == pp else [c for c in G[g] if nonvan[c] and not bad[c]])) for g in range(d)]
        ok = False
        for pick in itertools.product(*cand):
            if len({c[1] for c in pick}) < d or len({c[2] for c in pick}) < d: continue
            Bs = {c[1] for c in pick}; Cs = {c[2] for c in pick}; P = set(pick)
            if any(c not in P and c[1] in Bs and c[2] in Cs for c in H): continue
            ok = True; break
        st[('C3 rule V5', 'killer' if K else ('no killer, p\' non-degenerate unique' if choice else 'no killer, p\' any'), ok)] += 1
        if not ok and shown < 3: shown += 1; print('FAIL', H, [(sorted(opts[c][0]), opts[c][1]) for c in cases], sdr, flush=True)
print('d', d, 'supports', len(seen)); [print(v, k_) for k_, v in sorted(st.items(), key=str)]
