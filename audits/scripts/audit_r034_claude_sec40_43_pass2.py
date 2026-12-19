#!/usr/bin/env python3
"""Auditor script, pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md sections 40 to 43.
Python 3 standard library only.  New angles (not in audit_r034_claude_sec40_43.py):

 (A) Lemma 1 (graph criterion of section 41) tested on its own: union-find on cubic classes
     against F2 elimination, for every valid P with |P| <= 2 (m0 = y0z0, y0w0, z0w0).
 (B) Census of the |P| = 2 products by the cases of section 41 with the closed conditions
     derived in the audit file (Proposition C):
        Case S and Case D with type(m0) = {a,b}: exactly 1 row;
        D(i):  rows = {r0} + {r1 if E0},        E0: d(m1) = [a2 m1]   (m2 = (s0, a2))
        D(ii): rows = {r0} + {r1 if E1} + {r2 if E2},
               E1: d(m1) = [(g^c a0) m1],  E2: d(m2) = [b1 m2]
     and the resulting counts per m0: D(i) 2(p-1), E1 2(p-1), E2 2(p-1).
 (D) share3: the row set of EVERY share3 product equals the closed description of
     Proposition D of the audit file (kinds alpha beta gamma, alpha gamma delta and their mirror
     images; one row for every other kind multiset).
 (C) Census of share3 products with >= 2 rows by multiset of kinds (alpha, beta, gamma, delta),
     per m0, divided by p - 1.

usage: audit_r034_claude_sec40_43_pass2.py p [lam ...]
"""
import sys, itertools
from collections import Counter

def setup(p, lam):
    sh = (1, 1, lam % p)
    def tr(v, j): return (v[0], (v[1] + j * sh[v[0]]) % p)
    memo = {}
    def cl(vs):
        vs = tuple(sorted(vs))
        if vs not in memo:
            memo[vs] = min(tuple(sorted(tr(v, j) for v in vs)) for j in range(p))
        return memo[vs]
    V = [(G, i) for G in range(3) for i in range(p)]
    return sh, tr, cl, V

def elim_rows(p, cl, V, m0, P):
    gr = set(cl(m0 + (t,)) for t in V if t not in m0)
    basis = {}
    for t in V:
        v = set()
        for m in P:
            if t not in m:
                c = cl(m + (t,))
                if c not in gr: v ^= {c}
        while v:
            h = min(v)
            if h in basis: v ^= basis[h]
            else: basis[h] = v; break
    out = set()
    for a in range(p):
        r = cl(((0, 0), (1, a), (2, a)))
        v = set() if r in gr else {r}
        while v:
            h = min(v)
            if h in basis: v ^= basis[h]
            else: break
        if not v: out.add(a)
    return frozenset(out)

def graph_rows(p, cl, V, m0, P):
    """Lemma 1 literally; |P| in {1, 2}."""
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    grounded = set(cl(m0 + (t,)) for t in V if t not in m0)
    if len(P) == 1:
        grounded |= set(cl(P[0] + (t,)) for t in V if t not in P[0])
    else:
        m1, m2 = P
        for t in V:
            i1, i2 = t in m1, t in m2
            if not i1 and not i2: par[find(cl(m1 + (t,)))] = find(cl(m2 + (t,)))
            elif i1 and not i2: grounded.add(cl(m2 + (t,)))
            elif i2 and not i1: grounded.add(cl(m1 + (t,)))
    gcomp = set(find(c) for c in grounded)
    return frozenset(a for a in range(p) if find(cl(((0, 0), (1, a), (2, a)))) in gcomp)

def run(p, lam):
    sh, tr, cl, V = setup(p, lam)
    rowcl = {cl(((0, 0), (1, a), (2, a))): a for a in range(p)}
    monos = [((G, i), (H, j)) for G, H in ((0, 1), (0, 2), (1, 2)) for i in range(p) for j in range(p)]
    def typ(m): return (m[0][0], m[1][0])
    def d(m):
        third = 3 - sum(typ(m))
        hits = [rowcl[cl(m + ((third, i),))] for i in range(p) if cl(m + ((third, i),)) in rowcl]
        assert len(hits) == 1          # every line meets the diagonal in exactly one point
        return hits[0]
    def shift_of(G, i, j):             # c with g^c (G,i) = (G,j)
        return (j - i) * pow(sh[G], p - 2, p) % p
    dis = 0; ncfg = 0
    cen = Counter(); cnt = Counter(); kinds = Counter(); three = 0
    for m0 in (((0, 0), (1, 0)), ((0, 0), (2, 0)), ((1, 0), (2, 0))):
        S = [m for m in monos if set(m) & set(m0) and m != m0]
        r0 = d(m0)
        # (A) |P| = 1 and |P| = 2 sharing, and non-sharing pairs
        for m in S:
            ncfg += 1
            R = elim_rows(p, cl, V, m0, (m,))
            dis += (R != graph_rows(p, cl, V, m0, (m,)))
            assert R == frozenset({r0, d(m)})
            cnt['s1 two-row'] += (len(R) == 2)
        qc = {}
        for m in monos:
            if not set(m) & set(m0): qc.setdefault(cl(m + m0), []).append(m)
        for L in qc.values():
            for P in itertools.combinations(L, 2):
                ncfg += 1
                R = elim_rows(p, cl, V, m0, P); dis += (R != graph_rows(p, cl, V, m0, P))
                assert R == frozenset({r0})
        for P in itertools.combinations(S, 2):
            ncfg += 1
            R = elim_rows(p, cl, V, m0, P)
            dis += (R != graph_rows(p, cl, V, m0, P))
            # (B) census by case
            m1, m2 = P
            if typ(m1) == typ(m2):
                cen['S'] += 1; assert R == frozenset({r0}); continue
            if typ(m1) != typ(m0) and typ(m2) != typ(m0):
                cen['D ab'] += 1; assert R == frozenset({r0}); continue
            if typ(m1) == typ(m0): m1, m2 = m2, m1      # now type(m2) = type(m0) = B, m1 = (s0, b1)
            s0 = (set(m1) & set(m0)).pop(); b1 = [v for v in m1 if v != s0][0]
            a0 = [v for v in m0 if v != s0][0]
            if s0 in m2:
                cen['D(i)'] += 1
                a2 = [v for v in m2 if v != s0][0]
                E0 = rowcl.get(cl((a2,) + m1)) == d(m1)
                assert R == (frozenset({r0, d(m1)}) if E0 else frozenset({r0})) and (not E0 or d(m1) != r0)
                cnt['D(i) two-row'] += (len(R) == 2)
            else:
                cen['D(ii)'] += 1
                s2 = [v for v in m2 if v != a0][0]
                c = shift_of(s0[0], s0[1], s2[1]); assert c != 0 and tr(s0, c) == s2
                E1 = rowcl.get(cl((tr(a0, c),) + m1)) == d(m1)
                E2 = rowcl.get(cl((b1,) + m2)) == d(m2)
                exp = {r0} | ({d(m1)} if E1 else set()) | ({d(m2)} if E2 else set())
                assert R == frozenset(exp) and len(exp) == 1 + E1 + E2
                cnt['E1'] += E1; cnt['E2'] += E2; cnt['E1&E2'] += (E1 and E2)
            cnt['s2 two-row'] += (len(R) == 2); cnt['s2 three-row'] += (len(R) == 3)
        # (C) share3 by kinds
        u0, v0 = m0
        def kind(m):
            if typ(m) == typ(m0): return 'a' if u0 in m else 'b'
            return 'c' if u0 in m else 'd'
        for P in itertools.combinations(S, 3):
            R = elim_rows(p, cl, V, m0, P)
            ks = ''.join(sorted(map(kind, P)))
            if len(R) >= 2: kinds[(ks, len(R))] += 1
            # (D) closed row sets of Proposition D of the audit file
            exp = {r0}
            for (U0, V0, ka, kb, kc, kd) in ((u0, v0, 'a', 'b', 'c', 'd'), (v0, u0, 'b', 'a', 'd', 'c')):
                by = {}
                for m in P: by.setdefault(kind(m), []).append(m)
                if sorted(by) == sorted((ka, kb, kc)) and len(P) == 3:
                    al, be, ga = by[ka][0], by[kb][0], by[kc][0]
                    v1 = [x for x in al if x != U0][0]; u1 = [x for x in be if x != V0][0]
                    e = shift_of(U0[0], U0[1], u1[1])
                    if v1 == tr(V0, e):
                        for c in (cl(ga + (u1, V0)) if False else cl((u1, V0) + ([x for x in ga if x != U0][0],)), cl((v1,) + ga)):
                            if c in rowcl: exp.add(rowcl[c])
                    if v1 == tr(V0, -2 * e):
                        c = cl((tr(V0, -e),) + ga)
                        if c in rowcl: exp.add(rowcl[c])
                if sorted(by) == sorted((ka, kc, kd)) and len(P) == 3:
                    al, ga, de = by[ka][0], by[kc][0], by[kd][0]
                    wg = [x for x in ga if x != U0][0]; wd = [x for x in de if x != V0][0]
                    if wg == wd and cl((wg,) + al) in rowcl: exp.add(rowcl[cl((wg,) + al)])
            assert R == frozenset(exp), (m0, P, sorted(R), sorted(exp))
    return ncfg, dis, cen, cnt, kinds

if __name__ == '__main__':
    p = int(sys.argv[1]); lams = [int(a) for a in sys.argv[2:]] or list(range(2, p))
    harm = {2 % p, (p + 1) // 2, p - 1}
    for lam in lams:
        ncfg, dis, cen, cnt, kinds = run(p, lam)
        q = p - 1
        print('p %d lambda %d%s' % (p, lam, ' (harmonic)' if lam in harm else ''))
        print('  (A) configurations |P| <= 2: %d, graph criterion != elimination: %d' % (ncfg, dis))
        print('  (B) cases:', dict(cen), '| all case assertions passed')
        print('      counts / (p-1):', {k: v / q for k, v in sorted(cnt.items())})
        assert dis == 0
        assert cnt['s1 two-row'] == 12 * q and cnt['D(i) two-row'] == 6 * q and cnt['E1'] == 6 * q and cnt['E2'] == 6 * q
        assert cnt['s2 two-row'] == 18 * q - 2 * cnt['E1&E2'] and cnt['s2 three-row'] == cnt['E1&E2']
        assert cnt['E1&E2'] == (2 * q if lam in harm else 0)
        print('  (C) share3 with >= 2 rows, (kinds, rows) -> count / (p-1):', {k: v / q for k, v in sorted(kinds.items())},
              '| total two-row / (p-1):', sum(v for k, v in kinds.items() if k[1] == 2) / q)
