#!/usr/bin/env python3
"""Second AI audit, run 177 (second item): proofs/SLICE_STRENGTH_FQ_CLAUDE.md round 754 (R169, R170).
Uses the complete solver of audit_slice_strength_fq_r731_748.py (identity SDR; case[g] = ('b',) | ('c',) | ('2', j)).
Cases: a set P of >= 2 rank-2 groups whose owner map p -> j_p is a permutation of P without fixed point (every
rank-2 group on an owner cycle), all other groups typed. |P| = 2 is the mutual pair of R169.
t0: the enumeration of R169 'L nonempty': all sharing patterns of four cells x1, x2 (group p), y1, y2 (group p')
    (partial matchings on b-values and on c-values between the two groups, no two cells sharing both values);
    prints the patterns with L empty.
t1 N [ds]: random supports (tight or not), up to K solutions per case. Checks per solution:
    F_eq     F (choices of the rank-2 cells that extend to a PIM with typed groups on non-vanishing non-bad cells)
             equals the set of PIMs of Z_P (distinct values, no unpicked rank-2 cell with both values among the
             rank-2 picks' values); F_not_L / L_not_F count the two inclusions separately;
    Fempty   F empty, split by tight / non-tight support (tight would refute R169 / C718 in the sample);
    restr    the restriction to P and I_P satisfies the four rules (holds());
    cross    a non-vanishing typed cell in cross contact with a rank-2 cell (type b sharing a b-value, dually);
    seg      a typed group with cells at values of two rank-2 cells on its edge side (a length-1 segment);
    cycshare cells of rank-2 groups in different owner cycles sharing a value;
    crossed  (|P| = 2) the crossed four-share pattern, split by tight / non-tight.
t2 N [ds]: random supports: does any TIGHT support contain two groups in the crossed four-share pattern?
Usage: python3 -u audit_slice_strength_fq_r754.py t0 | t1 [N [ds [K]]] | t2 [N [ds]]"""
import itertools, random, sys
from audit_slice_strength_fq_r691_696 import groups, is_pim
from audit_slice_strength_fq_r708_713 import random_support, has_pim
from audit_slice_strength_fq_r704_707 import is_tight
from audit_slice_strength_fq_r731_748 import solutions, holds

def local(cells, choice):
    """PIM of the sub-support 'cells' (list of cells) by the picks 'choice'"""
    bs = [z[1] for z in choice]; cs = [z[2] for z in choice]
    if len(set(bs)) < len(bs) or len(set(cs)) < len(cs): return False
    return not any(u not in choice and u[1] in bs and u[2] in cs for u in cells)

def t0():
    n = 0; empty = []
    # b-labels: x1 = 0, x2 = 1; y1, y2 each either a fresh label or one of 0, 1 (distinct); same for c
    opts = [(a, b) for a in (0, 1, 2) for b in (0, 1, 3) if not (a == b)]
    for (b1, b2) in opts:
        for (c1, c2) in opts:
            Z = [(0, 0, 0), (0, 1, 1), (1, b1, c1), (1, b2, c2)]
            if any(sum(1 for f in (1, 2) if u[f] == v[f]) == 2 for u, v in itertools.combinations(Z, 2)): continue
            n += 1
            L = [(x, y) for x in Z[:2] for y in Z[2:] if local(Z, [x, y])]
            if not L: empty.append(Z)
    print('   sharing patterns (labelled, linear):', n, ' with L empty:', empty)

def cases(d):
    for m in range(2, d + 1):
        for P in itertools.combinations(range(d), m):
            others = [a for a in range(d) if a not in P]
            for perm in itertools.permutations(P):
                if any(a == b for a, b in zip(P, perm)): continue
                for ts in itertools.product('bc', repeat=len(others)):
                    case = {a: (t,) for a, t in zip(others, ts)}
                    case.update({p: ('2', j) for p, j in zip(P, perm)})
                    yield P, case

def crossed(G, H):
    return all(sum(1 for v in H if v[f] == u[f]) == 1 for u in G for f in (1, 2)) and not any(u[1] == v[1] and u[2] == v[2] for u in G for v in H)

def check(Z, d, P, case, s, st, tightZ):
    g = groups(Z); typ = {a: case[a][0] for a in range(d)}
    sup = {x: (frozenset(m for m in range(d) if s[(1, x[1], m)]), frozenset(m for m in range(d) if s[(2, x[2], m)])) for x in Z}
    nonvan = lambda x: bool(sup[x][0]) and bool(sup[x][1])
    def bad(x):
        if typ[x[0]] == '2' or not nonvan(x): return False
        f = 1 if typ[x[0]] == 'c' else 2; other = 'b' if f == 1 else 'c'
        return any(y != x and y[f] == x[f] and typ[y[0]] == other and nonvan(y) for y in Z)
    typed = [a for a in range(d) if a not in P]
    usable = {a: [x for x in g[a] if nonvan(x) and not bad(x)] for a in typed}
    ZP = [x for x in Z if x[0] in P]
    F = set(); L = set()
    for ch in itertools.product(*[g[p] for p in P]):
        if local(ZP, list(ch)): L.add(ch)
        for I in itertools.product(*[usable[a] for a in typed]):
            if is_pim(Z, list(I) + list(ch), list(range(d))): F.add(ch); break
    st['sol_P%d' % len(P)] = st.get('sol_P%d' % len(P), 0) + 1
    if not typed: st['all_rank2'] += 1
    if F != L:
        st['F_neq_L'] += 1
        if F - L: st['F_not_L'] += 1
        if L - F:
            st['L_not_F'] += 1
            if st['L_not_F'] <= 3: print('   L not in F:', Z, case, sorted(L - F), {u: (sorted(sup[u][0]), sorted(sup[u][1])) for u in Z})
    if not F: st['Fempty_tight' if tightZ else 'Fempty_nontight'] += 1
    if not L: st['Lempty_tight' if tightZ else 'Lempty_nontight'] += 1
    st['Fsize_%d' % len(F)] = st.get('Fsize_%d' % len(F), 0) + 1
    if not holds(ZP, list(P), {p: case[p] for p in P}, s): st['restr_fail'] += 1
    for u in Z:
        if typ[u[0]] in 'bc' and nonvan(u):
            f = 1 if typ[u[0]] == 'b' else 2
            if any(x[f] == u[f] for x in ZP): st['cross_contact'] += 1
    for a in typed:
        f = 1 if typ[a] == 'c' else 2
        if all(any(x[f] == u[f] for x in ZP) for u in g[a]): st['typed_segment_len1'] += 1
    # owner cycles
    cyc = {}
    for p in P:
        c = [p]
        while case[c[-1]][1] != p: c.append(case[c[-1]][1])
        cyc[p] = frozenset(c)
    for x, y in itertools.combinations(ZP, 2):
        if cyc[x[0]] != cyc[y[0]] and (x[1] == y[1] or x[2] == y[2]): st['cycshare_fail'] += 1
    if len(P) == 2 and crossed(g[P[0]], g[P[1]]): st['crossed_tight' if tightZ else 'crossed_nontight'] += 1

KEYS = 'supports tight_supports sol all_rank2 F_neq_L F_not_L L_not_F Fempty_tight Fempty_nontight Lempty_tight Lempty_nontight restr_fail cross_contact typed_segment_len1 cycshare_fail crossed_tight crossed_nontight'.split()

def t1(N, K=3):
    K = KK or K
    rng = random.Random(754); st = {k: 0 for k in KEYS}
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d); st['supports'] += 1; tz = is_tight(Z); st['tight_supports'] += tz
        cs = list(cases(d))
        if len(cs) > 250: cs = rng.sample(cs, 250)
        for P, case in cs:
            for s in solutions(Z, dims, d, case, rng, K):
                assert holds(Z, range(d), case, s)
                st['sol'] += 1; check(Z, d, P, case, s, st, tz)
    print('  ', dict(sorted(st.items(), key=lambda kv: (KEYS.index(kv[0]) if kv[0] in KEYS else 99, kv[0]))))

def t2(N):
    rng = random.Random(4); st = dict(supports=0, tight=0, crossed_pairs_tight=0, crossed_pairs_nontight=0)
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d); st['supports'] += 1; tz = is_tight(Z); st['tight'] += tz
        g = groups(Z)
        for a, b in itertools.combinations(range(d), 2):
            if crossed(g[a], g[b]): st['crossed_pairs_tight' if tz else 'crossed_pairs_nontight'] += 1
    print('  ', st)

DS = (3, 4, 4); KK = 0
if __name__ == '__main__':
    a = sys.argv
    if len(a) > 3: DS = tuple(int(c) for c in a[3])
    if len(a) > 4: KK = int(a[4])
    if a[1] == 't0': t0()
    if a[1] == 't1': t1(int(a[2]) if len(a) > 2 else 200)
    if a[1] == 't2': t2(int(a[2]) if len(a) > 2 else 200)
