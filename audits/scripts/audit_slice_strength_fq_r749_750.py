#!/usr/bin/env python3
"""Second AI audit, run 176 (second item): proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 749, 750 (R166, R167).
Uses the complete solver of audit_slice_strength_fq_r731_748.py (identity SDR; case[g] = ('b',) | ('c',) | ('2', j)).
Cases here: a set P of >= 2 rank-2 groups; 'norel' = no rank-2 group owns the second index of another one
(j_p not in P for all p in P), the hypothesis of R167; 'rel' = the other cases with |P| >= 2 (sampled).
t1 N [ds]: random supports, up to K solutions per case. Checks per solution:
   main     the support has a PIM (sol_no_pim; sol_no_pim_tight: on a tight support, would refute C712;
            sol_no_pim_norel: without owner relation, would refute R167);
   deg      at most one degenerate cell per rank-2 group (degenerate: b- or c-support exactly {j_p});
   share    (norel) a value shared by cells of two rank-2 groups: same owner, both cells degenerate;
   seg      R166: walks from a vertex of a rank-2 edge through free typed groups to another rank-2 edge:
            interior inside {q_p, q_p'}; (norel, p != p') number of length-2 segments, whether they are
            'crossed' (g_1 = q_p', g_2 = q_p), and whether both end cells are degenerate;
   rule     (norel) R167 rule: typed groups take a non-vanishing non-bad cell, a rank-2 group with a degenerate
            cell takes the other cell, otherwise any cell; some such pick with distinct values is a PIM.
t2 N [ds]: supports WITHOUT PIM (tight or not), complete search over all norel cases: any solution refutes R167.
Usage: python3 -u audit_slice_strength_fq_r749_750.py t1 [N [ds]] | t2 [N [ds]]"""
import itertools, random, sys
from audit_slice_strength_fq_r691_696 import groups, is_pim
from audit_slice_strength_fq_r708_713 import random_support, has_pim
from audit_slice_strength_fq_r704_707 import is_tight
from audit_slice_strength_fq_r731_748 import solutions, holds

def cases(d, norel=True):
    for m in range(2, d + 1):
        for P in itertools.combinations(range(d), m):
            others = [a for a in range(d) if a not in P]
            jopts = [[j for j in range(d) if j != p and ((j not in P) if norel else True)] for p in P]
            for js in itertools.product(*jopts):
                if not norel and all(j not in P for j in js): continue
                for ts in itertools.product('bc', repeat=len(others)):
                    case = {a: (t,) for a, t in zip(others, ts)}
                    case.update({p: ('2', j) for p, j in zip(P, js)})
                    yield P, case

def check(Z, d, P, case, s, st, norel):
    g = groups(Z); typ = {a: case[a][0] for a in range(d)}
    sup = {x: (frozenset(k for k in range(d) if s[(1, x[1], k)]), frozenset(k for k in range(d) if s[(2, x[2], k)])) for x in Z}
    nonvan = lambda x: bool(sup[x][0]) and bool(sup[x][1])
    def bad(x):
        if typ[x[0]] == '2' or not nonvan(x): return False
        f = 1 if typ[x[0]] == 'c' else 2; other = 'b' if f == 1 else 'c'
        return any(y != x and y[f] == x[f] and typ[y[0]] == other and nonvan(y) for y in Z)
    deg = lambda x: any(sup[x][f] == {case[x[0]][1]} for f in (0, 1))
    usable = {}
    for a in range(d):
        if a in P:
            dg = [x for x in g[a] if deg(x)]
            if len(dg) > 1: st['two_degenerate'] += 1
            usable[a] = [x for x in g[a] if not deg(x)] if dg else list(g[a])
        else: usable[a] = [x for x in g[a] if nonvan(x) and not bad(x)]
    free = lambda a: a not in P and len(usable[a]) == 2
    if norel:
        for x, y in itertools.combinations([x for x in Z if x[0] in P], 2):
            if x[0] != y[0] and (x[1] == y[1] or x[2] == y[2]):
                st['shared'] += 1
                if case[x[0]][1] != case[y[0]][1] or not (deg(x) and deg(y)): st['shared_fail'] += 1
    # R166 walks
    for f, t in ((1, 'c'), (2, 'b')):
        for p in P:
            for x in g[p]:
                cur = x; inter = []
                while True:
                    nxt = [y for y in Z if y != cur and y[f] == cur[f] and (typ[y[0]] == t or y[0] in P)]
                    if not nxt: break
                    y = nxt[0]
                    if y[0] in P:
                        st['walks'] += 1
                        if not set(inter) <= {case[p][1], case[y[0]][1]}: st['walk_fail'] += 1
                        if norel and y[0] != p:
                            st['walks_norel_pp'] += 1
                            if len(inter) > 1:
                                st['walk_len2'] += 1
                                if inter != [case[y[0]][1], case[p][1]]: st['walk_len2_not_crossed'] += 1
                                if st['walk_len2'] == 1: print('   length-2 segment (side %s) from cell %s of p = %d to cell %s of p\' = %d through groups %s:' % (t, x, p, y, y[0], inter), Z, case, {u: (sorted(sup[u][0]), sorted(sup[u][1])) for u in Z})
                            if not (deg(x) and deg(y)): st['walk_end_not_degenerate'] += 1
                        break
                    if not free(y[0]) or y[0] in inter: break
                    inter.append(y[0]); cur = next(u for u in g[y[0]] if u != y)
    if norel:
        ok = False
        for I in itertools.product(*[usable[a] for a in range(d)]):
            if len(set(x[1] for x in I)) < d or len(set(x[2] for x in I)) < d: continue
            if is_pim(Z, list(I), list(range(d))): ok = True; break
        if not ok:
            st['rule_fail'] += 1
            if st['rule_fail'] <= 3: print('   R167 rule gives no PIM:', Z, case, {x: (sorted(sup[x][0]), sorted(sup[x][1])) for x in Z})

def t1(N, K=2):
    rng = random.Random(750); keys = 'supports norel_sol rel_sol sol_no_pim sol_no_pim_tight sol_no_pim_norel two_degenerate shared shared_fail walks walk_fail walks_norel_pp walk_len2 walk_len2_not_crossed walk_end_not_degenerate rule_fail'.split()
    st = {k: 0 for k in keys}; byP = {}
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d); st['supports'] += 1; pim = has_pim(Z, d)
        for norel in (True, False):
            cs = list(cases(d, norel))
            if len(cs) > 250: cs = rng.sample(cs, 250)
            for P, case in cs:
                for s in solutions(Z, dims, d, case, rng, K):
                    assert holds(Z, range(d), case, s)
                    st['norel_sol' if norel else 'rel_sol'] += 1; byP[(norel, len(P))] = byP.get((norel, len(P)), 0) + 1
                    if not pim:
                        st['sol_no_pim'] += 1
                        if is_tight(Z): st['sol_no_pim_tight'] += 1
                        if norel: st['sol_no_pim_norel'] += 1
                        if st['sol_no_pim'] <= 3: print('   solution without PIM:', Z, case)
                    check(Z, d, P, case, s, st, norel)
    print('  ', st, 'solutions by (norel, |P|):', sorted(byP.items()))

def t2(N):
    rng = random.Random(2); st = dict(supports=0, tight=0, nontight=0, solvable=0, cases=0)
    while st['supports'] < N:
        d = rng.choice(DS); Z, dims = random_support(rng, d)
        if has_pim(Z, d): continue
        st['supports'] += 1; st['tight' if is_tight(Z) else 'nontight'] += 1
        for P, case in cases(d, True):
            st['cases'] += 1
            if any(True for _ in solutions(Z, dims, d, case, rng, 1)):
                st['solvable'] += 1; print('   COUNTEREXAMPLE to R167:', Z, case); break
    print('  ', st)

DS = (3, 4, 4)
if __name__ == '__main__':
    a = sys.argv
    if len(a) > 3: DS = tuple(int(c) for c in a[3])
    if a[1] == 't1': t1(int(a[2]) if len(a) > 2 else 200)
    if a[1] == 't2': t2(int(a[2]) if len(a) > 2 else 200)
