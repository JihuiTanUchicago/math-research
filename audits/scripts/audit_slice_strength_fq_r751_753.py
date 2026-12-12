#!/usr/bin/env python3
"""Second AI audit, run 177: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 751 to 753 (Lemma S2, rules V3 / V4, R168).
Uses the complete solver of audit_slice_strength_fq_r731_748.py (identity SDR; case[g] = ('b',) | ('c',) | ('2', j)).

t1 N [ds]: the setting of R168: exactly two rank-2 groups p, p' with j_p = p' and k = j_p' typed (q' = k). Random
   supports, every such case (sampled when > 250), up to K solutions per case. Checks per solution:
   main      the support has a PIM (pair_no_pim would refute R168; tight or not);
   S2        Lemma S2: a value shared by p and p' has support exactly {j} (degenerate for p, not for p');
   deg       number of degenerate cells of p (b- or c-support exactly {j}); two would break 'the other cell';
   step1     p without degenerate cell: no shared value with p';  y (non-degenerate cell of p, when x is
             degenerate) shares no value with p';  no non-vanishing typed cell has cross contact with p
             (type b sharing a b-value, type c sharing a c-value);
   lemS      b_x = {j} => c_y = {i}, j in c_x (and dually);
   killer    structural killer w in p' as in Steps 2, 3: for both sides f, w shares the f-value of x directly or
             q' (of the type whose edges are f-values) has cells at the f-value of w and at the f-value of x;
             C1: at most one;  C2: shape of w-bar (one vector {k}, the other {j, k});
   opkill    operational: w in p' such that NO PIM pick (typed groups: non-vanishing non-bad cells) contains y, w;
             'op_not_struct' counts operational killers that are not structural AND whose exclusion is caused by x
             (some distinct-value pick with y, w exists whose only induced violations are cells of p);
   V5        p takes y; p' takes w-bar if a structural killer exists, otherwise its non-degenerate cell if it has
             a degenerate one (degenerate for p': support exactly {k}), otherwise any cell; typed groups
             non-vanishing non-bad cells; some such pick is a PIM (v5_fail);
   step5     no structural killer: every distinct-value pick with y has x not doubly covered BY FORCE, tested as:
             for every w in p' that occurs in some distinct-value pick, some distinct-value pick with y, w leaves
             a value of x free (step5_fail otherwise);
   A1        (gap F109 of the research session) x_surroundable: some admissible distinct-value pick with y and the
             V5 cell of p' has both values of x taken (so 'x is safe whatever p' takes' is not literally true and
             an orientation argument is needed); x_both_values_typed: both other holders of x's values are typed
             cells; x_surround_unavoidable: no PIM avoids it (would refute R168);
   controls  greedy rule (both take the non-degenerate cell): greedy_fail (F090 / F091 type, expected > 0);
             'p takes its degenerate cell x' (p_takes_x_fail, informational).
t2 N [ds]: supports WITHOUT a PIM (tight or not), complete search over all R168 cases: a solution refutes R168.
t3: the F091 configuration: search d = 3 supports for a solution with a killer whose w-bar is degenerate and the
   greedy rule failing; prints the first one (positive control for the killer test).
Usage: python3 -u audit_slice_strength_fq_r751_753.py t1 [N [ds]] | t2 [N [ds]] | t3"""
import itertools, random, sys
from audit_slice_strength_fq_r691_696 import groups, is_pim
from audit_slice_strength_fq_r708_713 import random_support, has_pim
from audit_slice_strength_fq_r704_707 import is_tight
from audit_slice_strength_fq_r731_748 import solutions, holds

def cases(d):
    """(p, p', k, case): j_p = p', j_p' = k typed"""
    for p, pp in itertools.permutations(range(d), 2):
        for k in range(d):
            if k in (p, pp): continue
            others = [a for a in range(d) if a not in (p, pp)]
            for ts in itertools.product('bc', repeat=len(others)):
                case = {a: (t,) for a, t in zip(others, ts)}
                case[p] = ('2', pp); case[pp] = ('2', k)
                yield p, pp, k, case

def check(Z, d, p, pp, k, case, s, st, show=False):
    g = groups(Z); typ = {a: case[a][0] for a in range(d)}; i, j = p, pp
    sup = {x: (frozenset(m for m in range(d) if s[(1, x[1], m)]), frozenset(m for m in range(d) if s[(2, x[2], m)])) for x in Z}
    nonvan = lambda x: bool(sup[x][0]) and bool(sup[x][1])
    if not all(nonvan(x) for x in g[p] + g[pp]): st['rank2_vanishing'] += 1
    def bad(x):
        if typ[x[0]] == '2' or not nonvan(x): return False
        f = 1 if typ[x[0]] == 'c' else 2; other = 'b' if f == 1 else 'c'
        return any(y != x and y[f] == x[f] and typ[y[0]] == other and nonvan(y) for y in Z)
    deg = lambda x: any(sup[x][f] == {case[x[0]][1]} for f in (0, 1))
    typed = [a for a in range(d) if a not in (p, pp)]
    usable = {a: [x for x in g[a] if nonvan(x) and not bad(x)] for a in typed}
    def picks(zp, zpp):
        for I in itertools.product(*[usable[a] for a in typed]):
            I = list(I) + [zp, zpp]
            if len(set(x[1] for x in I)) == d and len(set(x[2] for x in I)) == d: yield I
    pim_with = lambda zp, zpp: any(is_pim(Z, I, list(range(d))) for I in picks(zp, zpp))
    # Lemma S2
    for x in g[p]:
        for w in g[pp]:
            for f in (1, 2):
                if x[f] == w[f]:
                    st['shared'] += 1
                    if sup[x][f - 1] != {j}: st['S2_fail'] += 1
    # cross contact of p with typed cells
    for u in Z:
        if typ[u[0]] in 'bc' and nonvan(u):
            f = 1 if typ[u[0]] == 'b' else 2
            if any(x[f] == u[f] for x in g[p]): st['cross_contact_p'] += 1
    dg = [x for x in g[p] if deg(x)]
    if len(dg) == 2: st['p_two_degenerate'] += 1; return
    dgp = [w for w in g[pp] if deg(w)]
    if len(dgp) == 2: st['pp_two_degenerate'] += 1
    r165 = [w for w in g[pp] if not deg(w)] if dgp else list(g[pp])
    if not dg:
        st['p_no_degenerate'] += 1
        if any(x[f] == w[f] for x in g[p] for w in g[pp] for f in (1, 2)): st['step1_share_fail'] += 1
        if not any(pim_with(x, w) for x in g[p] for w in r165): st['v5_fail_nodeg'] += 1
        return
    x = dg[0]; y = next(u for u in g[p] if u != x); st['p_one_degenerate'] += 1
    if any(y[f] == w[f] for w in g[pp] for f in (1, 2)): st['step1_y_share_fail'] += 1
    for f in (0, 1):
        if sup[x][f] == {j} and not (sup[y][1 - f] == {i} and j in sup[x][1 - f]): st['lemS_fail'] += 1
    # structural killers
    def takes(w, f):
        if w[f] == x[f]: return 'direct'
        t = 'c' if f == 1 else 'b'
        if typ[k] == t and any(u[f] == w[f] for u in g[k]) and any(u[f] == x[f] for u in g[k]): return 'through'
        return None
    kill = [w for w in g[pp] if takes(w, 1) and takes(w, 2)]
    if len(kill) > 1: st['C1_fail'] += 1
    for w in kill:
        st['killers'] += 1; wb = next(u for u in g[pp] if u != w)
        how = (takes(w, 1), takes(w, 2)); st['killer_%s_%s' % how] = st.get('killer_%s_%s' % how, 0) + 1
        fd = 0 if how[0] == 'direct' else 1   # side of the direct share
        if how[0] == how[1]: st['C2_fail'] += 1
        elif not (sup[wb][1 - fd] == {k} and sup[wb][fd] == {j, k} and sup[w][fd] == {j} and sup[w][1 - fd] == {j, k}): st['C2_fail'] += 1
        if deg(wb): st['wbar_degenerate'] += 1
        if any(nonvan(u) and u[fd + 1] == wb[fd + 1] for u in g[k]): st['wbar_cross_contact'] += 1
        if pim_with(y, w): st['killer_but_pim'] += 1
        if not all(nonvan(u) and not bad(u) for u in g[k]): st['killer_qprime_not_free'] += 1
    # operational killers
    for w in g[pp]:
        if not pim_with(y, w):
            st['opkill'] += 1
            if w not in kill:
                # is the exclusion caused by x?  some distinct-value pick whose only induced violation is x
                def viol(I):
                    bs = set(u[1] for u in I); cs = set(u[2] for u in I)
                    return [u for u in Z if u not in I and u[1] in bs and u[2] in cs]
                if any(viol(I) == [x] for I in picks(y, w)):
                    st['op_not_struct'] += 1
                    if st['op_not_struct'] <= 2: print('   operational killer that is not structural:', Z, case, 'x', x, 'w', w, {u: (sorted(sup[u][0]), sorted(sup[u][1])) for u in Z})
    # V5
    choice = [next(u for u in g[pp] if u != kill[0])] if kill else r165
    if not any(pim_with(y, w) for w in choice):
        st['v5_fail'] += 1
        if st['v5_fail'] <= 3: print('   V5 gives no PIM:', Z, case, 'x', x, 'killers', kill, {u: (sorted(sup[u][0]), sorted(sup[u][1])) for u in Z})
    # gap A1 (F109): can an admissible pick with y and the V5 cell surround x (both values of x taken)?
    surr = lambda I: any(u[1] == x[1] for u in I) and any(u[2] == x[2] for u in I)
    if any(surr(I) for w in choice for I in picks(y, w)):
        st['x_surroundable'] += 1
        hold = [[u for u in Z if u != x and u[f] == x[f]] for f in (1, 2)]
        if all(h and typ[h[0][0]] in 'bc' for h in hold):
            st['x_both_values_typed'] += 1
            if not any(h[0][0] == k for h in hold): st['x_both_typed_not_qprime'] += 1
        if not any(not surr(I) and is_pim(Z, I, list(range(d))) for w in choice for I in picks(y, w)): st['x_surround_unavoidable'] += 1
    # Step 5
    if not kill:
        for w in g[pp]:
            P = list(picks(y, w))
            if P and all(any(u[1] == x[1] for u in I) and any(u[2] == x[2] for u in I) for I in P): st['step5_fail'] += 1
    # controls
    nd = [w for w in g[pp] if not deg(w)]
    if dgp and not any(pim_with(y, w) for w in nd):
        st['greedy_fail'] += 1
        if show and st['greedy_fail'] == 1: print('   greedy rule fails (F091 type), tight = %s:' % is_tight(Z), Z, case, 'x', x, 'killers', kill, {u: (sorted(sup[u][0]), sorted(sup[u][1])) for u in Z})
    if not any(pim_with(x, w) for w in g[pp]): st['p_takes_x_fail'] += 1

KEYS = 'supports sol pair_no_pim pair_no_pim_tight rank2_vanishing shared S2_fail cross_contact_p p_two_degenerate pp_two_degenerate p_no_degenerate step1_share_fail v5_fail_nodeg p_one_degenerate step1_y_share_fail lemS_fail killers C1_fail C2_fail wbar_degenerate wbar_cross_contact killer_but_pim killer_qprime_not_free opkill op_not_struct v5_fail x_surroundable x_both_values_typed x_both_typed_not_qprime x_surround_unavoidable step5_fail greedy_fail p_takes_x_fail'.split()

def t1(N, K=3, show=False, seed=753):
    rng = random.Random(seed); st = {k: 0 for k in KEYS}
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d); st['supports'] += 1; pim = has_pim(Z, d)
        cs = list(cases(d))
        if len(cs) > 250: cs = rng.sample(cs, 250)
        for p, pp, k, case in cs:
            for s in solutions(Z, dims, d, case, rng, K):
                assert holds(Z, range(d), case, s)
                st['sol'] += 1
                if not pim:
                    st['pair_no_pim'] += 1
                    if is_tight(Z): st['pair_no_pim_tight'] += 1
                    if st['pair_no_pim'] <= 3: print('   solution without PIM:', Z, case)
                check(Z, d, p, pp, k, case, s, st, show)
    print('  ', {k: v for k, v in st.items()})

def t2(N):
    rng = random.Random(3); st = dict(supports=0, tight=0, nontight=0, solvable=0, cases=0)
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d)
        if has_pim(Z, d): continue
        st['supports'] += 1; st['tight' if is_tight(Z) else 'nontight'] += 1
        for p, pp, k, case in cases(d):
            st['cases'] += 1
            if any(True for _ in solutions(Z, dims, d, case, rng, 1)):
                st['solvable'] += 1; print('   COUNTEREXAMPLE to R168:', Z, case); break
    print('  ', st)

DS = (3, 4, 4)
if __name__ == '__main__':
    a = sys.argv
    if len(a) > 3: DS = tuple(int(c) for c in a[3])
    if a[1] == 't1': t1(int(a[2]) if len(a) > 2 else 200)
    if a[1] == 't2': t2(int(a[2]) if len(a) > 2 else 200)
    if a[1] == 't3': DS = (3,); t1(int(a[2]) if len(a) > 2 else 400, K=40, show=True, seed=91)
