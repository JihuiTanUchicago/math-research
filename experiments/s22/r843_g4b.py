# Round 843: census of G4 (two rank-2 groups p, p2 with typed owners joined by a walk of free typed groups in
# {q_p, q_p2} of length <= 2 in the type coordinate) and RC5 vs feasible set there.
# Round 841: Rule A1-R' joint test: in every dangerous A1 model force ALL opposite-type groups h (partner z of p's j-cell value)
# to avoid z simultaneously, rank-2 groups by RC5; does a PIM exist? Also per-h test as in r840.
# Round 840: test of the extended killer rule on ALL A1 models (free g): the rank-2 owner r of p takes w-bar (its cell
# not sharing a value with g's cell away from p's j-cell value), g takes that away cell; other rank-2 groups follow RC5,
# typed groups free among admissible cells. Does a PIM exist?
# Round 837: in the dangerous A1 models (free g; partner z of p's j-cell in a typed group h of the opposite type), test
# local rules: does a PIM consistent with the RC5 rank-2 choices exist with g picking its cell away from p's j-cell
# value? with h not picking z? with both? (typed groups otherwise free among admissible cells)
# Round 836b: as r836_a1.py but counting only free typed groups g (both cells non-vanishing and not bad).
# Round 836: classify, in A1 models, the group of the partner of p's shared cell x in the other coordinate (the cell
# that could take x's second value): rank-2 sibling / 2-cycle, type b, type c, none. Based on r835_a1.py.
# Round 835: r757_all.py plus detection of the A1 configuration of the Lemma F audit (finding A1, Lemma 3.3 (iii)):
# p rank 2 with rank-2 owner r = q_p, and a typed group g with i_g = j_r (g = q_r) of type c whose two b-values are
# shared with a cell of p and a cell of r (dually type b with c-values). Counts occurrences and whether the RC5 rule
# set still meets the feasible set F in those models.
# Round 756: uncovered class (>= 3 rank-2 groups, owner relation, not all on cycles). Feasible set F of rank-2 choices;
# test candidate restrictions: RC1 = leaves non-degenerate + cycle groups non-i-cell (cycles >= 3); RC2 = RC1 + every
# off-cycle group non-degenerate; RC3 = RC1 + off-cycle non-leaf groups avoid killing (take the cell whose values are
# not shared with the unpicked cell of an owned predecessor), else non-degenerate.
import sys, random, time, itertools
from collections import Counter
from r666_lin import tight_lp
from r723_fast import twosat_fast
from r752_enumlib import enum_models
exec(open('r725_local.py').read().split('st = Counter()')[0].split('from r725_red import reduced_model')[1])
CAP = int(sys.argv[4]); st = Counter(); t0 = time.time(); seen = set()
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
        if len(R2) < 1: continue
        own = {p: sdr.index([s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0]) for p in R2}
        def cyc_of(p):
            g, path = p, []
            while g in R2 and g not in path: path.append(g); g = own[g]
            return path[path.index(g):] if g in R2 else None
        oncyc = {p: (cyc_of(p) is not None and p in cyc_of(p)) for p in R2}
        typ = {g: opts[cases[g]][1] for g in range(d) if g not in R2}
        sup = lambda kind, v: frozenset(t for t in range(d) if z[(kind, v, t)])
        nonvan = {c: bool(sup('b', c[1])) and bool(sup('c', c[2])) for c in H}
        bad = {}
        for c in H:
            if c[0] in R2: bad[c] = False; continue
            if typ[c[0]] == 'c': bad[c] = nonvan[c] and any(e[0] in typ and typ[e[0]] == 'b' and nonvan[e] and e[1] == c[1] for e in H)
            else: bad[c] = nonvan[c] and any(e[0] in typ and typ[e[0]] == 'c' and nonvan[e] and e[2] == c[2] for e in H)
        base = [None if g in R2 else [c for c in G[g] if nonvan[c] and not bad[c]] for g in range(d)]
        F = set()
        for zz in itertools.product((0, 1), repeat=len(R2)):
            cand = [[G[g][zz[R2.index(g)]]] if g in R2 else base[g] for g in range(d)]
            if any(isPIM(list(pk), H) for pk in itertools.product(*cand)): F.add(zz)
        pass
        def degen(c, p): return sup('b', c[1]) == {own_j[p]} or sup('c', c[2]) == {own_j[p]}
        own_j = {p: [s_ for s_ in opts[cases[p]][0] if s_ != sdr[p]][0] for p in R2}
        icell = lambda c, p: sup('b', c[1]) == {sdr[p]} or sup('c', c[2]) == {sdr[p]}
        isleaf = {p: not any(own[h] == p for h in R2 if h != p) for p in R2}
        def allowed(p, mode):
            cells = [0, 1]
            if oncyc[p]:
                if len(cyc_of(p)) >= 3:
                    ni = [k for k in cells if not icell(G[p][k], p)]
                    return ni if ni else cells
                return cells
            if mode == 'RC5' and own[p] not in R2 and not isleaf[p]:
                ic = [k for k in cells if icell(G[p][k], p)]
                q = own[p]; kill = False
                if ic:
                    w = G[p][ic[0]]
                    for ch in R2:
                        if own[ch] != p or oncyc[ch]: continue
                        xs = [c for c in G[ch] if degen(c, ch)]
                        for x in xs:
                            for a, bidx in ((1, 2), (2, 1)):
                                if w[a] == x[a] and any({G[q][0][bidx], G[q][1][bidx]} == {w[bidx], x[bidx]} for _ in [0]):
                                    kill = True
                if kill: return [k for k in cells if k not in ic]
                nd = [k for k in cells if not degen(G[p][k], p)]
                return nd if nd else cells
            if isleaf[p] or mode == 'RC2' or (mode in ('RC4', 'RC5') and own[p] in R2):
                nd = [k for k in cells if not degen(G[p][k], p)]
                return nd if nd else cells
            return cells
        for p in R2:
            i_, j_ = sdr[p], own_j[p]
            ts = [(sup('b', c[1]), sup('c', c[2])) for c in G[p]]
            mixed = any((b == {j_} and c == {i_}) or (b == {i_} and c == {j_}) for b, c in ts)
            ic = [k for k in (0, 1) if icell(G[p][k], p)]; jc = [k for k in (0, 1) if degen(G[p][k], p)]
            st[('structure lemma S2/S3', (not mixed) and len(ic) <= 1 and len(jc) <= 1 and not (ic and ic == jc))] += 1
        a1 = False
        dang = []
        a1list = []
        for p in R2:
            r = own[p]
            if r not in R2 or r == p: continue
            for g in range(d):
                if g in R2 or sdr[g] != own_j[r]: continue
                if not all(nonvan[c] and not bad[c] for c in G[g]): continue  # free g only (segment lemma setting)
                k = 1 if typ[g] == 'c' else 2
                vs = [c[k] for c in G[g]]
                pv = {c[k] for c in G[p]}; rv = {c[k] for c in G[r]}
                hit = None
                if vs[0] in pv and vs[1] in rv: hit = vs[0]
                elif vs[1] in pv and vs[0] in rv: hit = vs[1]
                if hit is not None:
                    a1 = True
                    a1list.append((p, r, g, [c for c in G[p] if c[k] == hit][0], hit))
                    x = [c for c in G[p] if c[k] == hit][0]
                    k2 = 3 - k
                    zs = [c for c in H if c != x and c[k2] == x[k2]]
                    if not zs: cls = 'none'
                    else:
                        zp = zs[0]
                        cls = "owner r" if zp[0] == r else ("rank2 other" if zp[0] in R2 else "type " + typ[zp[0]])
                    st[('A1 partner of x in other coordinate', 'g type ' + typ[g], cls)] += 1
                    if cls.startswith('type') and cls != 'type ' + typ[g]:
                        dang.append((p, r, g, x, zp, hit))
                    jc = sup('b' if k == 1 else 'c', x[k]) == {own_j[p]}
                    st[('A1 shared cell of p is its j-cell (vector on j_p)', jc)] += 1
        st[('A1 configuration present', a1)] += 1
        g4 = []
        tow = [p_ for p_ in R2 if own[p_] not in R2]
        for p_ in tow:
            for p2 in tow:
                if p2 <= p_: continue
                Q = {own[p_], own[p2]}
                for g_ in Q:
                    if not all(nonvan[c] and not bad[c] for c in G[g_]): continue
                    k = 1 if typ[g_] == 'c' else 2
                    vp = {c[k] for c in G[p_]}; v2 = {c[k] for c in G[p2]}; vs = [c[k] for c in G[g_]]
                    if (vs[0] in vp and vs[1] in v2) or (vs[1] in vp and vs[0] in v2):
                        g4.append((p_, p2, 1, typ[g_]))
                        jc = all(degen([c for c in G[pp] if c[k] in vs][0], pp) for pp in (p_, p2))
                        st[('PRED len1: same owner, both joined cells j-cells', own[p_] == own[p2], jc)] += 1
                if len(Q) == 2:
                    a_, b_ = sorted(Q)
                    if typ[a_] == typ[b_] and all(nonvan[c] and not bad[c] for c in G[a_] + G[b_]):
                        k = 1 if typ[a_] == 'c' else 2
                        va = [c[k] for c in G[a_]]; vb = [c[k] for c in G[b_]]
                        vp = {c[k] for c in G[p_]}; v2 = {c[k] for c in G[p2]}
                        for (x1, x2) in ((a_, b_), (b_, a_)):
                            v1 = [c[k] for c in G[x1]]; w1 = [c[k] for c in G[x2]]
                            for s0 in (0, 1):
                                for s1 in (0, 1):
                                    if v1[s0] in vp and v1[1 - s0] == w1[s1] and w1[1 - s1] in v2:
                                        g4.append((p_, p2, 2, typ[a_]))
                                        jc = degen([c for c in G[p_] if c[k] == v1[s0]][0], p_) and degen([c for c in G[p2] if c[k] == w1[1 - s1]][0], p2)
                                        st[('PRED len2: crossed (group at p is q_p2), both j-cells', x1 == own[p2], jc)] += 1
        st[('G4 present', bool(g4))] += 1
        for t_ in set((x[2], x[3]) for x in g4): st[('G4 walk length/type', t_)] += 1
        for mode in ('RC5',):
            A = set(itertools.product(*[allowed(p, mode) for p in R2]))
            st[(mode, 'classes', 'rank-2 count', min(len(R2), 4), 'F meets rule set', bool(F & A))] += 1
            if a1: st[('A1 models', 'F meets RC5 set', bool(F & A))] += 1
            if g4: st[('G4 models', 'F meets RC5 set', bool(F & A))] += 1
            if g4 and not (F & A) and st[('g4dump',)] < 3: st[('g4dump',)] += 1; print('G4FAIL', H, g4, flush=True)
        if a1list:
            A5 = [allowed(p_, 'RC5') for p_ in R2]
            base2 = [list(b_) if b_ is not None else None for b_ in base]
            ok_rule = True
            for (p_, r_, g_, x_, hit_) in a1list:
                kk = 1 if typ[g_] == 'c' else 2
                away = [c for c in G[g_] if c[kk] != hit_][0]
                wcells = [k_ for k_ in (0, 1) if G[r_][k_][kk] == away[kk]]
                if not wcells: continue
                wbar = 1 - wcells[0]
                A5[R2.index(r_)] = [k_ for k_ in A5[R2.index(r_)] if k_ == wbar] or [wbar]
                base2[g_] = [c for c in base2[g_] if c == away]
            found = False
            for zz in itertools.product(*A5):
                cand = [[G[gg][zz[R2.index(gg)]]] if gg in R2 else base2[gg] for gg in range(d)]
                if any(not c_ for c_ in cand): break
                if any(isPIM(list(pk), H) for pk in itertools.product(*cand)): found = True; break
            st[('EXTENDED KILLER RULE: PIM exists', found)] += 1
        if dang:
            A5 = set(itertools.product(*[allowed(p_, 'RC5') for p_ in R2]))
            base3 = [list(b_) if b_ is not None else None for b_ in base]
            for (p_, r_, g_, x_, zp_, hit_) in dang:
                base3[zp_[0]] = [c for c in base3[zp_[0]] if c != zp_]
            found = False
            for zz in A5:
                cand = [[G[gg][zz[R2.index(gg)]]] if gg in R2 else base3[gg] for gg in range(d)]
                if any(not c_ for c_ in cand): break
                if any(isPIM(list(pk), H) for pk in itertools.product(*cand)): found = True; break
            st[("A1-R' JOINT: PIM exists", found)] += 1
            if not found and st[('fail dump',)] < 3:
                st[('fail dump',)] += 1; print('FAIL', H, dang, flush=True)
            for (p_, r_, g_, x_, zp_, hit_) in dang:
                h_ = zp_[0]; ok = False
                for zz in A5:
                    cand = [[G[gg][zz[R2.index(gg)]]] if gg in R2 else base[gg] for gg in range(d)]
                    cand[h_] = [c for c in cand[h_] if c != zp_]
                    if any(isPIM(list(pk), H) for pk in itertools.product(*cand)): ok = True; break
                st[("A1-R' single h: PIM exists", ok)] += 1
        st[('F nonempty', bool(F))] += 1
print('d', d, 'supports', len(seen)); [print(v, k) for k, v in sorted(st.items(), key=str)]
