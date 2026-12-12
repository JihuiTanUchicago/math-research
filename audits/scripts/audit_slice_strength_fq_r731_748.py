#!/usr/bin/env python3
"""Second AI audit, run 176: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 731 to 748 (C714: R164, R165).
Own complete backtracking solver of the reduced C712 system (case zeroing, diagonal carrier, SDR, off-diagonal
pairing) for case assignments with EXACTLY ONE rank-2 group p (S_p = {i, j}, SDR index i = p after relabelling the
coordinates, so the SDR is the identity and j is the index of q = j), all other groups rank one with a type.
t1 N: random all-pairs linear value-degree-2 supports (d = 3, 4; not necessarily tight) and for every case
      (p, j, types) up to K randomly ordered solutions. Checks, per solution:
      main    the support has a PIM (R165), counted separately for tight / non-tight supports;
      obs1    Observation 1 of round 747; lemS: Lemma S of round 748 (and its dual);
      sel     selection rule: picks = non-vanishing non-bad cell in every typed group, cell z of p (any z without
              cross-type contact; the contact-free cell with contact), pairwise distinct b- and c-values;
              'pick is a PIM <=> (ii)' and 'some pick is a PIM';
      cyc     both edges e_c, e_b on cycles (R164 hypothesis; round 748 claims it never happens);
              cross-type contact and the H_b' (dual H_c') component of p a cycle => it consists of p and q.
t2:   the non-tight support of C707 (no PIM): complete search for one-rank-2 solutions.
t3 N: supports WITHOUT a PIM only (d = 3, 4, tight or not): complete search over all cases with exactly one
      rank-2 group; any solution is a counterexample to R165 as stated in the registry (no tightness hypothesis).
t4 N: no cross-type contact: cycles through e_c / e_b and the one-path Lemma of round 747 by brute force.
t6 N: R162 (pattern-level Laplace deletion) on the one-rank-2 solutions, every output index.
t5:   the auditor's 3-group example with a cycle p, g, q through e_c.
Usage: python3 -u audit_slice_strength_fq_r731_748.py t1 [N [ds]] | t2 | t3 [N [ds]] | t4 [N [ds]] | t5 | t6 [N [ds]]   (ds = string of digits: the values of d
to draw from, default 344)"""
import itertools, random, sys
from audit_slice_strength_fq_r691_696 import groups, is_pim
from audit_slice_strength_fq_r708_713 import random_support, has_pim
from audit_slice_strength_fq_r704_707 import is_tight

def solutions(Z, dims, d, case, rng, K):
    """case[g] = ('b',) | ('c',) | ('2', j): group g has SDR index g; rank-2 support {g, j}. Complete search."""
    g = groups(Z); st = {(f, v, j): None for f in (1, 2) for v in range(dims[f]) for j in range(d)}
    for q, G in g.items():
        cs = case[q]
        for x in G:
            for j in range(d):
                if cs[0] == '2':
                    if j not in (q, cs[1]): st[(1, x[1], j)] = 0; st[(2, x[2], j)] = 0
                elif j != q: st[(1 if cs[0] == 'b' else 2, x[(1 if cs[0] == 'b' else 2)], j)] = 0
    cons = []
    for q, G in g.items():
        S = (q,) if case[q][0] != '2' else (q, case[q][1])
        for l in S: cons.append(('car', [((1, x[1], l), (2, x[2], l)) for x in G]))
        for j in range(d):
            for k in range(d):
                if j == k: continue
                ts = [((1, x[1], j), (2, x[2], k)) for x in G]
                if all(st[a] == 0 or st[b] == 0 for a, b in ts): continue
                cons.append(('pair', ts))
    free = [k for k, v in st.items() if v is None]; rng.shuffle(free)
    occ = {k: [] for k in free}
    for c in cons:
        for a, b in c[1]:
            for k in (a, b):
                if k in occ: occ[k].append(c)
    free.sort(key=lambda k: -len(occ[k]))
    def prod(a, b):
        x, y = st[a], st[b]
        if x == 0 or y == 0: return 0
        if x == 1 and y == 1: return 1
        return None
    def ok(c):
        ps = [prod(a, b) for a, b in c[1]]
        if c[0] == 'car': return any(p != 0 for p in ps)
        return None in ps or ps[0] == ps[1]
    if not all(ok(c) for c in cons): return
    found = [0]
    def rec(i):
        if found[0] >= K: return
        if i == len(free):
            found[0] += 1; yield dict(st); return
        k = free[i]
        for v in rng.sample((0, 1), 2):
            st[k] = v
            if all(ok(c) for c in occ[k]): yield from rec(i + 1)
        st[k] = None
    yield from rec(0)

def cases(d):
    for p in range(d):
        for j in range(d):
            if j == p: continue
            for ts in itertools.product('bc', repeat=d - 1):
                it = iter(ts); yield p, j, {q: (('2', j) if q == p else (next(it),)) for q in range(d)}

def on_cycle(edges, e):
    """edges: dict name -> (u, v) (multigraph); is edge e on a cycle?"""
    u, v = edges[e]
    if u == v: return True
    seen = {u}; todo = [u]
    while todo:
        a = todo.pop()
        for n, (s, t) in edges.items():
            if n == e: continue
            for s2, t2 in ((s, t), (t, s)):
                if s2 == a and t2 not in seen: seen.add(t2); todo.append(t2)
    return v in seen

def component_edges(edges, e):
    comp = {e}; verts = set(edges[e]); ch = True
    while ch:
        ch = False
        for n, (s, t) in edges.items():
            if n not in comp and (s in verts or t in verts): comp.add(n); verts |= {s, t}; ch = True
    return comp

def check(Z, d, p, j, case, s, st, pim):
    g = groups(Z); q = j
    B = lambda x: frozenset(k for k in range(d) if s[(1, x[1], k)])
    C = lambda x: frozenset(k for k in range(d) if s[(2, x[2], k)])
    nonvan = lambda x: bool(B(x)) and bool(C(x))
    typ = {a: case[a][0] for a in range(d)}
    assert all(nonvan(x) for x in g[p]) or st.__setitem__('F1_fail', st.get('F1_fail', 0) + 1)
    def bad(x):
        if typ[x[0]] == '2' or not nonvan(x): return False
        f = 1 if typ[x[0]] == 'c' else 2; other = 'b' if f == 1 else 'c'
        return any(y != x and y[f] == x[f] and typ[y[0]] == other and nonvan(y) for y in Z)
    # Observation 1
    for w in Z:
        if typ[w[0]] in 'bc' and nonvan(w):
            f = 1 if typ[w[0]] == 'b' else 2
            if any(z[f] == w[f] for z in g[p]) and w[0] != q: st['obs1_fail'] += 1
    f = 1 if typ[q] == 'b' else 2
    contact = [z for z in g[p] if any(w[f] == z[f] and nonvan(w) for w in g[q])]
    st['contact' if contact else 'nocontact'] += 1
    if len(contact) > 1: st['two_contact_cells'] += 1
    Ec = {a: (g[a][0][1], g[a][1][1]) for a in range(d) if typ[a] in 'c2'}
    Eb = {a: (g[a][0][2], g[a][1][2]) for a in range(d) if typ[a] in 'b2'}
    cc, cb = on_cycle(Ec, p), on_cycle(Eb, p)
    if cc and cb: st['both_cycles'] += 1
    if len(contact) == 1:
        x = contact[0]; y = next(u for u in g[p] if u != x)
        (V1, V2) = (B, C) if f == 1 else (C, B)
        if not (V1(x) == {j} and V2(y) == {p} and j in V2(x) and p in V1(y)): st['lemS_fail'] += 1
        E = Eb if f == 1 else Ec
        if on_cycle(E, p):
            st['contact_cycle'] += 1
            if component_edges(E, p) != {p, q}: st['contact_cycle_not_pq'] += 1
        zs = [y]
    else: zs = list(g[p])
    usable = [[x for x in g[a] if nonvan(x) and not bad(x)] if a != p else zs for a in range(d)]
    anyp = False
    for I in itertools.product(*usable):
        if len(set(x[1] for x in I)) < d or len(set(x[2] for x in I)) < d: continue
        z = I[p]; zb = next(u for u in g[p] if u != z)
        ii = not (any(u[1] == zb[1] for u in I) and any(u[2] == zb[2] for u in I))
        ispim = is_pim(Z, list(I), list(range(d))); st['picks'] += 1
        if ispim != ii: st['pick_pim_neq_ii'] += 1
        anyp |= ispim
    if not anyp:
        st['no_pick_pim'] += 1
        if cc and cb: st['no_pick_pim_both_cycles'] += 1
        if st['no_pick_pim'] <= 3: print('   no admissible pick is a PIM:', Z, 'p, j =', p, j, 'types', typ, 'pim', pim,
                                         {x: (sorted(B(x)), sorted(C(x))) for x in Z})

KEYS = ('supports solutions tight_sol nontight_sol sol_no_pim_tight sol_no_pim_nontight obs1_fail contact nocontact '
        'two_contact_cells both_cycles lemS_fail contact_cycle contact_cycle_not_pq picks pick_pim_neq_ii no_pick_pim '
        'no_pick_pim_both_cycles').split()

def t1(N, K=3):
    rng = random.Random(748); st = {k: 0 for k in KEYS}; byd = {}
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d); st['supports'] += 1; byd[d] = byd.get(d, 0) + 1
        pim = has_pim(Z, d); tg = is_tight(Z)
        for p, j, case in cases(d):
            for s in solutions(Z, dims, d, case, rng, K):
                st['solutions'] += 1; st['tight_sol' if tg else 'nontight_sol'] += 1
                if not pim:
                    st['sol_no_pim_tight' if tg else 'sol_no_pim_nontight'] += 1
                    if st['sol_no_pim_tight'] + st['sol_no_pim_nontight'] <= 3: print('   solution without PIM:', Z, 'tight', tg, 'p, j =', p, j, case)
                check(Z, d, p, j, case, s, st, pim)
    print('  ', st, 'supports by d:', sorted(byd.items()))

Z0 = [(0, 3, 3), (0, 2, 0), (1, 2, 1), (1, 0, 2), (2, 0, 0), (2, 1, 1), (3, 1, 2), (3, 4, 4)]

def t2():
    rng = random.Random(1); d = 4; Z = sorted(Z0); dims = [4, 5, 5]
    print('   Z0 tight:', is_tight(Z), 'PIM:', has_pim(Z, d))
    n = 0
    for p, j, case in cases(d):
        for s in solutions(Z, dims, d, case, rng, 1):
            n += 1
            if n <= 2: print('   one-rank-2 solution on Z0: p, j =', p, j, case,
                             {x: (''.join(str(s[(1, x[1], k)]) for k in range(d)), ''.join(str(s[(2, x[2], k)]) for k in range(d))) for x in Z})
    print('   cases with a solution on Z0: %d of %d' % (n, 96))

def t3(N):
    rng = random.Random(3); st = dict(supports=0, tight=0, nontight=0, solvable_tight=0, solvable_nontight=0); shown = 0
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d)
        if has_pim(Z, d): continue
        st['supports'] += 1; tg = is_tight(Z); st['tight' if tg else 'nontight'] += 1
        for p, j, case in cases(d):
            if any(True for _ in solutions(Z, dims, d, case, rng, 1)):
                st['solvable_tight' if tg else 'solvable_nontight'] += 1
                if shown < 3: shown += 1; print('   COUNTEREXAMPLE support (no PIM, one-rank-2 solution):', Z, 'tight', tg, 'p, j =', p, j, case)
                break
    print('  ', st)

def t4(N, K=3):
    """no cross-type contact: (a) cycles through e_c / e_b: component == {p, q}? q on it with the matching type?
    (b) path case, orientation problem of the component of e_c (dually e_b) alone, by brute force: feasible z;
    for each feasible z whether the value of zbar can stay uncovered; 'one-sided' = exactly one feasible z."""
    rng = random.Random(747); keys = ('supports solutions nocontact cyc cyc_not_pq cyc_q_missing_or_wrong_type cyc_with_forced cyc_free cyc_free_not_pq '
            'path no_z one_sided one_sided_zbar_uncoverable one_sided_zbar_always_covered one_sided_q_wrong two_sided '
            'two_sided_zbar_not_uncoverable both_one_sided').split()
    st = {k: 0 for k in keys}; shown = [0, 0]
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d); st['supports'] += 1; g = groups(Z)
        for p, j, case in cases(d):
            q = j; typ = {a: case[a][0] for a in range(d)}
            for s in solutions(Z, dims, d, case, rng, K):
                st['solutions'] += 1
                B = lambda x: frozenset(k for k in range(d) if s[(1, x[1], k)])
                C = lambda x: frozenset(k for k in range(d) if s[(2, x[2], k)])
                nonvan = lambda x: bool(B(x)) and bool(C(x))
                def bad(x):
                    if typ[x[0]] == '2' or not nonvan(x): return False
                    f = 1 if typ[x[0]] == 'c' else 2; other = 'b' if f == 1 else 'c'
                    return any(y != x and y[f] == x[f] and typ[y[0]] == other and nonvan(y) for y in Z)
                fq = 1 if typ[q] == 'b' else 2
                if any(w[fq] == z[fq] and nonvan(w) for w in g[q] for z in g[p]): continue
                st['nocontact'] += 1; ones = 0
                for f, t in ((1, 'c'), (2, 'b')):
                    E = {a: (g[a][0][f], g[a][1][f]) for a in range(d) if typ[a] in t + '2'}
                    comp = component_edges(E, p); usable = {a: [x for x in g[a] if nonvan(x) and not bad(x)] for a in comp if a != p}
                    forced = [a for a in usable if len(usable[a]) < 2]
                    if on_cycle(E, p):
                        st['cyc'] += 1
                        if comp != {p, q}:
                            st['cyc_not_pq'] += 1
                            if shown[0] < 2: shown[0] += 1; print('   cycle through p with other groups:', Z, 'p, q =', p, q, 'types', typ, 'side', t, 'component', sorted(comp), {x: (sorted(B(x)), sorted(C(x))) for x in Z})
                        if q not in comp or typ[q] != t: st['cyc_q_missing_or_wrong_type'] += 1
                        if forced: st['cyc_with_forced'] += 1
                        else:
                            st['cyc_free'] += 1
                            if comp != {p, q}: st['cyc_free_not_pq'] += 1
                        continue
                    st['path'] += 1; order = sorted(usable); res = {}
                    for z in g[p]:
                        zb = next(u for u in g[p] if u != z); res[z] = []
                        for I in itertools.product(*[usable[a] for a in order]):
                            vals = [z[f]] + [u[f] for u in I]
                            if len(set(vals)) == len(vals): res[z].append(zb[f] not in vals)
                    feas = [z for z in g[p] if res[z]]
                    if not feas: st['no_z'] += 1
                    elif len(feas) == 1:
                        st['one_sided'] += 1; ones += 1
                        if any(res[feas[0]]): st['one_sided_zbar_uncoverable'] += 1
                        else:
                            st['one_sided_zbar_always_covered'] += 1
                            if shown[1] < 1: shown[1] += 1; print('   one-sided path, zbar value always covered:', Z, 'p, q =', p, q, 'types', typ, 'side', t, 'feasible z', feas, {x: (sorted(B(x)), sorted(C(x))) for x in Z})
                        if typ[q] != t or q not in comp: st['one_sided_q_wrong'] += 1
                    else:
                        st['two_sided'] += 1
                        if not all(any(res[z]) for z in g[p]): st['two_sided_zbar_not_uncoverable'] += 1
                if ones == 2: st['both_one_sided'] += 1
    print('  ', st)

Z1 = [(0, 1, 0), (0, 0, 1), (1, 0, 2), (1, 2, 3), (2, 2, 4), (2, 1, 5)]
def t5():
    """auditor's example: no cross-type contact, the cycle of H_c' through e_c is p, g, q (three groups)"""
    rng = random.Random(5); d = 3; Z = sorted(Z1); dims = [3, 3, 6]; case = {0: ('2', 2), 1: ('c',), 2: ('c',)}
    want = {(0, 1, 0): ('001', None), (1, 0, 2): (None, '000'), (1, 2, 3): ('010', '010'), (2, 2, 4): ('010', '000'), (2, 1, 5): ('001', '001')}
    n = 0
    for s in solutions(Z, dims, d, case, rng, 10 ** 6):
        pat = {x: (''.join(str(s[(1, x[1], k)]) for k in range(d)), ''.join(str(s[(2, x[2], k)]) for k in range(d))) for x in Z}
        if all((wb is None or pat[x][0] == wb) and (wc is None or pat[x][1] == wc) for x, (wb, wc) in want.items()):
            n += 1
            if n == 1: print('   solution (cell: b-pattern, c-pattern):', pat)
    print('   solutions of the predicted shape: %d; PIM of Z1: %s; tight: %s' % (n, has_pim(Z, d), is_tight(Z)))

def holds(Zr, idx, case, s):
    """the four rules on the cells Zr with coordinate set idx (identity SDR on idx)"""
    for q, G in groups(Zr).items():
        cs = case[q]; S = (q,) if cs[0] != '2' else (q, cs[1])
        if not set(S) <= set(idx): return False
        for x in G:
            for k in idx:
                if k in S: continue
                if cs[0] in 'b2' and s[(1, x[1], k)]: return False
                if cs[0] in 'c2' and s[(2, x[2], k)]: return False
        for l in S:
            if not any(s[(1, x[1], l)] and s[(2, x[2], l)] for x in G): return False
        for k in idx:
            for m in idx:
                if k != m and len(set(bool(s[(1, x[1], k)] and s[(2, x[2], m)]) for x in G)) > 1: return False
    return True

def t6(N, K=3):
    """R162 (pattern-level Laplace deletion) on one-rank-2 solutions: every output index l, owner l"""
    rng = random.Random(732); st = dict(supports=0, solutions=0, deletions=0, fail=0, p_becomes_rank1=0)
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d); st['supports'] += 1
        for p, j, case in cases(d):
            for s in solutions(Z, dims, d, case, rng, K):
                st['solutions'] += 1; assert holds(Z, range(d), case, s)
                for l in range(d):
                    Zr = [x for x in Z if x[0] != l]; idx = [k for k in range(d) if k != l]
                    if l == j:
                        st['p_becomes_rank1'] += 1; variants = [{**case, p: ('b',)}, {**case, p: ('c',)}]
                    else: variants = [case]
                    for cs in variants:
                        st['deletions'] += 1
                        if not holds(Zr, idx, cs, s): st['fail'] += 1
    print('  ', st)

DS = (3, 4, 4)
if __name__ == '__main__':
    a = sys.argv
    if len(a) > 3: DS = tuple(int(c) for c in a[3])
    if a[1] == 't1': t1(int(a[2]) if len(a) > 2 else 200)
    if a[1] == 't2': t2()
    if a[1] == 't3': t3(int(a[2]) if len(a) > 2 else 200)
    if a[1] == 't4': t4(int(a[2]) if len(a) > 2 else 200)
    if a[1] == 't5': t5()
    if a[1] == 't6': t6(int(a[2]) if len(a) > 2 else 200)
