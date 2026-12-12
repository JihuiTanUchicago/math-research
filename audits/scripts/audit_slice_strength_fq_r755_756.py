#!/usr/bin/env python3
"""Second AI audit, run 178: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 755, 756 (structure lemma S1 to S3, R171,
Corollary C718, rule RC5 and the sketch R172).
Uses the complete solver of audit_slice_strength_fq_r731_748.py (identity SDR; case[g] = ('b',) | ('c',) | ('2', j)).
t0: structure lemma, exhaustive: all 2^8 zero patterns of one rank-2 group (cells x, y; b, c on {i, j}) that satisfy
    the diagonal carrier and the pairing rule at (i, j), (j, i); checks S1 (four forms), S2, S3 on each.
t1: the non-linear 6-cell example (R171 needs linearity): four rules hold, the rule's picks are not a PIM, the
    support has no PIM at all.
t2 N [ds [K]]: random linear supports, random case assignments with ANY number of rank-2 groups and any owner map.
    Per solution:
    S        the structure lemma on every rank-2 group;
    cyc      every owner cycle of length >= 3: the non-i-cell rule (every admissible choice) is a PIM of the cycle's
             cells; flip = picking the i-cell in one group that has one (non-vacuity);
    share    (R172 (b)) a value shared by p and its rank-2 owner r (not mutual): the cell of p is its j-cell, the
             cell of r is its i-cell;
    shield   (R172 (a)) for p with rank-2 owner: non-vanishing typed cells in cross contact (expected 0); typed
             non-vanishing cells on the edge side at a value of p (allowed: ordinary typed neighbours); among them
             the A1 configuration: a FREE typed group g with one cell at a value of p and the other at a value of
             another rank-2 group p'. Lemma T says g is an owner; a1_ok counts g = q_{q_p}, p' = q_p, a1_other the rest;
    jcell    (R172 (c)) the unpicked j-cell x of a shielded group: values of x shared with typed groups
             (x_typed_share), i.e. 'x has values only toward its owner and siblings' read literally;
    rc5      RC5 (all admissible readings of 'either cell'; all choices on 2-cycles) against the feasible set F
             (rank-2 choices extending to a PIM with typed groups on non-vanishing non-bad cells):
             rc5_meets = some RC5 choice in F, rc5_all = every RC5 choice in F; split by 'has a 2-cycle'
             (rc5_notall_no2cyc: without 2-cycle, some reading of 'either cell' is not in F); tight supports only;
             Fempty by tight / non-tight.
Usage: python3 -u audit_slice_strength_fq_r755_756.py t0 | t1 | t2 [N [ds [K]]]"""
import itertools, random, sys
from audit_slice_strength_fq_r691_696 import groups, is_pim, selections
from audit_slice_strength_fq_r708_713 import random_support, has_pim
from audit_slice_strength_fq_r704_707 import is_tight
from audit_slice_strength_fq_r731_748 import solutions, holds

def t0():
    n = 0; fails = dict(S1=0, S2=0, S3=0); shapes = set()
    for bits in itertools.product((0, 1), repeat=8):
        bx, cx, by, cy = bits[0:2], bits[2:4], bits[4:6], bits[6:8]      # index 0 = i, 1 = j
        cells = ((bx, cx), (by, cy))
        if not all(any(b[l] and c[l] for b, c in cells) for l in (0, 1)): continue
        if any(len(set(bool(b[k] and c[m]) for b, c in cells)) > 1 for k, m in ((0, 1), (1, 0))): continue
        n += 1
        ex = lambda v, l: v[l] == 1 and v[1 - l] == 0            # supported exactly on {l}
        inn = lambda v, l: v[1 - l] == 0                         # supported in {l} (zero allowed)
        for (bz, cz), (bw, cw) in (cells, cells[::-1]):
            for l in (0, 1):
                if inn(bz, l) and not ex(cw, 1 - l): fails['S1'] += 1
                if inn(cz, l) and not ex(bw, 1 - l): fails['S1'] += 1
            if (inn(bz, 1) and inn(cz, 0)) or (inn(bz, 0) and inn(cz, 1)): fails['S2'] += 1
        icells = [t for t, (b, c) in enumerate(cells) if ex(b, 0) or ex(c, 0)]
        jcells = [t for t, (b, c) in enumerate(cells) if ex(b, 1) or ex(c, 1)]
        if len(icells) > 1 or len(jcells) > 1 or (icells and jcells and icells == jcells): fails['S3'] += 1
        shapes.add((len(icells), len(jcells)))
    print('   patterns satisfying carrier + pairing:', n, ' failures:', fails, ' (#i-cells, #j-cells) seen:', sorted(shapes))

def t1():
    Z = [(0, 0, 0), (0, 1, 1), (1, 1, 1), (1, 2, 2), (2, 2, 2), (2, 0, 0)]
    case = {0: ('2', 1), 1: ('2', 2), 2: ('2', 0)}
    s = {(f, v, k): int(v == k) for f in (1, 2) for v in range(3) for k in range(3)}
    picks = [(0, 1, 1), (1, 2, 2), (2, 0, 0)]       # the non-i-cells
    print('   four rules hold:', holds(Z, range(3), case, s), ' rule picks are a PIM:', is_pim(Z, picks, [0, 1, 2]),
          ' support has a PIM:', has_pim(Z, 3), ' tight:', bool(is_tight(Z)))

def rand_case(rng, d):
    case = {}
    for g in range(d):
        r = rng.random()
        if r < 0.55: case[g] = ('2', rng.choice([j for j in range(d) if j != g]))
        else: case[g] = (rng.choice('bc'),)
    return case

def local(cells, choice):
    bs = [z[1] for z in choice]; cs = [z[2] for z in choice]
    if len(set(bs)) < len(bs) or len(set(cs)) < len(cs): return False
    return not any(u not in choice and u[1] in bs and u[2] in cs for u in cells)

KEYS = ('supports tight_supports cases sol rank2_groups S_fail cycles3 cyc_len3 cyc_len4 cyc_len5 cyc_rule_choices cyc_rule_fail '
        'flip flip_pim share_pairs share_fail shielded cross_contact edge_typed a1 a1_ok a1_other x_typed_share '
        'rc5_sol rc5_meets rc5_all rc5_fail rc5_fail_2cyc rc5_sol_2cyc rc5_sol_chain3 killers rc5_notall_no2cyc Fempty_tight Fempty_nontight').split()

def check(Z, d, case, s, st, tightZ, rng):
    g = groups(Z); typ = {a: case[a][0] for a in range(d)}
    P = [a for a in range(d) if typ[a] == '2']
    if not P: return
    B = lambda x: frozenset(m for m in range(d) if s[(1, x[1], m)])
    C = lambda x: frozenset(m for m in range(d) if s[(2, x[2], m)])
    nonvan = lambda x: bool(B(x)) and bool(C(x))
    own = {p: case[p][1] for p in P}
    st['rank2_groups'] += len(P)
    icell = {}; jcell = {}
    for p in P:
        ic = [x for x in g[p] if B(x) == {p} or C(x) == {p}]
        jc = [x for x in g[p] if B(x) == {own[p]} or C(x) == {own[p]}]
        mixed = any((B(x) == {p} and C(x) == {own[p]}) or (B(x) == {own[p]} and C(x) == {p}) for x in g[p])
        if len(ic) > 1 or len(jc) > 1 or (ic and jc and ic == jc) or mixed or not all(nonvan(x) for x in g[p]): st['S_fail'] += 1
        icell[p] = ic[0] if ic else None; jcell[p] = jc[0] if jc else None
    # owner cycles
    oncyc = {}
    for p in P:
        seq = [p]
        while own[seq[-1]] in P and own[seq[-1]] not in seq: seq.append(own[seq[-1]])
        if own[seq[-1]] == p: oncyc[p] = tuple(seq)
    cycles = set(tuple(sorted(c)) for c in oncyc.values())
    for cyc in cycles:
        if len(cyc) < 3: continue
        st['cycles3'] += 1; st['cyc_len%d' % min(len(cyc), 5)] += 1
        cells = [x for p in cyc for x in g[p]]
        opts = [[x for x in g[p] if x != icell[p]] for p in cyc]
        for ch in itertools.product(*opts):
            st['cyc_rule_choices'] += 1
            if not local(cells, list(ch)): st['cyc_rule_fail'] += 1
        base = [o[0] for o in opts]
        for t, p in enumerate(cyc):
            if icell[p] is not None:
                ch = list(base); ch[t] = icell[p]; st['flip'] += 1; st['flip_pim'] += local(cells, ch)
    # shares with a rank-2 owner
    for p in P:
        r = own[p]
        if r in P and own[r] != p:
            for x in g[p]:
                for w in g[r]:
                    if x[1] == w[1] or x[2] == w[2]:
                        st['share_pairs'] += 1
                        if x != jcell[p] or w != icell[r]: st['share_fail'] += 1
    def bad(x):
        if typ[x[0]] == '2' or not nonvan(x): return False
        f = 1 if typ[x[0]] == 'c' else 2; other = 'b' if f == 1 else 'c'
        return any(y != x and y[f] == x[f] and typ[y[0]] == other and nonvan(y) for y in Z)
    free = {a: all(nonvan(x) and not bad(x) for x in g[a]) for a in range(d) if typ[a] != '2'}
    ZP = [x for x in Z if x[0] in P]
    for p in P:
        if own[p] not in P: continue
        st['shielded'] += 1
        for u in Z:
            if typ[u[0]] == '2' or not nonvan(u): continue
            fx = 1 if typ[u[0]] == 'b' else 2           # cross side
            fe = 3 - fx                                  # edge side
            if any(x[fx] == u[fx] for x in g[p]): st['cross_contact'] += 1
            for x in g[p]:
                if x[fe] == u[fe]:
                    st['edge_typed'] += 1
                    if x == jcell[p] and (p not in oncyc): st['x_typed_share'] += 1
                    a = u[0]
                    if free[a]:
                        u2 = next(v for v in g[a] if v != u)
                        for w in ZP:
                            if w[0] != p and w[fe] == u2[fe]:
                                st['a1'] += 1
                                if w[0] == own[p] and own[own[p]] == a: st['a1_ok'] += 1
                                else: st['a1_other'] += 1
    # RC5
    children = {p: [c for c in P if own[c] == p and c not in oncyc] for p in P}
    def kills(p):
        w = icell[p]; q = own[p]
        if w is None: return False
        for c in children[p]:
            x = jcell[c]
            if x is None: continue
            for f in (1, 2):
                if w[f] == x[f]:
                    f2 = 3 - f
                    if any(u[f2] == w[f2] for u in g[q]) and any(u[f2] == x[f2] for u in g[q]): return True
        return False
    opts = []; has2 = False
    for p in P:
        if p in oncyc:
            if len(oncyc[p]) == 2: has2 = True; opts.append(list(g[p]))
            else: opts.append([x for x in g[p] if x != icell[p]])
        elif own[p] in P or not children[p]: opts.append([x for x in g[p] if x != jcell[p]])
        else:
            if kills(p): st['killers'] += 1; opts.append([x for x in g[p] if x != icell[p]])
            else: opts.append([x for x in g[p] if x != jcell[p]])
    typed = [a for a in range(d) if a not in P]
    usable = {a: [x for x in g[a] if nonvan(x) and not bad(x)] for a in typed}
    F = set()
    for ch in itertools.product(*[g[p] for p in P]):
        for I in itertools.product(*[usable[a] for a in typed]):
            if is_pim(Z, list(I) + list(ch), list(range(d))): F.add(ch); break
    if not F: st['Fempty_tight' if tightZ else 'Fempty_nontight'] += 1
    if not tightZ: return
    rc = set(itertools.product(*opts))
    st['rc5_sol'] += 1; st['rc5_sol_2cyc'] += has2
    chain3 = any(own[p] in P and own[own[p]] in P and p not in oncyc for p in P); st['rc5_sol_chain3'] += chain3
    if rc & F: st['rc5_meets'] += 1
    else:
        st['rc5_fail'] += 1; st['rc5_fail_2cyc'] += has2
        if st['rc5_fail'] <= 3: print('   RC5 misses F:', Z, case, sorted(rc), sorted(F), {u: (sorted(B(u)), sorted(C(u))) for u in Z})
    if rc <= F: st['rc5_all'] += 1
    elif not has2: st['rc5_notall_no2cyc'] += 1

def t2(N, K=3):
    rng = random.Random(755); st = {k: 0 for k in KEYS}
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d); st['supports'] += 1; tz = bool(is_tight(Z)); st['tight_supports'] += tz
        for _ in range(NC):
            case = rand_case(rng, d); st['cases'] += 1
            for s in solutions(Z, dims, d, case, rng, K):
                st['sol'] += 1; check(Z, d, case, s, st, tz, rng)
    print('  ', {k: v for k, v in st.items()})

DS = (3, 4, 4); NC = 120
if __name__ == '__main__':
    a = sys.argv
    if len(a) > 3: DS = tuple(int(c) for c in a[3])
    if len(a) > 5: NC = int(a[5])
    if a[1] == 't0': t0()
    if a[1] == 't1': t1()
    if a[1] == 't2': t2(int(a[2]) if len(a) > 2 else 200, int(a[4]) if len(a) > 4 else 3)

def t3(N):
    """negative check of round 755: supports whose values are shared only between cyclically adjacent groups:
    how many are tight without a PIM (the skeleton alone does not give a PIM)"""
    rng = random.Random(7551); st = {}
    for d in DS:
        n = tight = nopim = 0
        while n < N:
            Z, dims = random_support(rng, d)
            if any((x[1] == y[1] or x[2] == y[2]) and (x[0] - y[0]) % d not in (1, d - 1) for x, y in itertools.combinations(Z, 2)): continue
            n += 1
            if is_tight(Z):
                tight += 1; nopim += not has_pim(Z, d)
        st[d] = dict(sampled=n, tight=tight, tight_without_pim=nopim)
    print('  ', st)
if __name__ == '__main__' and sys.argv[1] == 't3': t3(int(sys.argv[2]) if len(sys.argv) > 2 else 500)
