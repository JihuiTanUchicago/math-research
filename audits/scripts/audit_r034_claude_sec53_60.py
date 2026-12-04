#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 53 to 60
(R059 = R057 for all primes: one orbit product, P' = a + b, P = c + d, cross
monomials, Tr(P P') = 0, covers at most two rows).  Independent of r417.py to
r423.py (not read).  Python 3 standard library only.

usage: audit_r034_claude_sec53_60.py p lam

Configurations: a in {y0z0, y0w0, z0w0}, b any other cross monomial, {c, d}
any unordered pair of distinct cross monomials with Tr(P P') = 0 (tested
literally).  The author's counts are over six representatives of a, so every
count printed here should be HALF of the corresponding count in the note.

Rows are computed by Gaussian elimination over F2 on the generators
Tr(t P'), Tr(t P) themselves (class vectors), not by the graph criterion.
Every statement of sections 53 to 60 is tested on every configuration; a
violated statement is counted under a key starting with 'VIOLATION'.
"""
import sys, itertools
from collections import Counter, defaultdict
sys.dont_write_bytecode = True

def run(p, lam):
    sh = (1, 1, lam % p)
    var = lambda G, i: G * p + i % p
    grp = lambda v: v // p
    def act(v, j): G = v // p; return G * p + (v % p + j * sh[G]) % p
    cid = {}; cprof = []
    def canon(vs):
        best = min(tuple(sorted(act(v, j) for v in vs)) for j in range(p))
        if best not in cid:
            cid[best] = len(cid); cprof.append(tuple(sorted(grp(v) for v in best)))
        return cid[best]
    isyzw = lambda C: cprof[C] == (0, 1, 2)
    monos = [(var(G, i), var(H, j)) for G, H in ((0, 1), (0, 2), (1, 2)) for i in range(p) for j in range(p)]
    typ = lambda m: (grp(m[0]), grp(m[1]))
    V = range(3 * p)
    cls = {m: [None if t in m else canon(m + (t,)) for t in V] for m in monos}
    rows = {canon((var(0, 0), var(1, a), var(2, a))): a for a in range(p)}
    def q(m, n): return None if set(m) & set(n) else canon(m + n)
    def gens(pair):
        out = []
        for t in V:
            v = set()
            for m in pair:
                c = cls[m][t]
                if c is not None: v ^= {c}
            out.append(v)
        return out
    def grounds(pair):
        a, b = pair
        return {cls[b][t] for t in a if t not in b} | {cls[a][t] for t in b if t not in a}
    # elimination with non-yzw classes first: key orders coordinates
    key = lambda C: (isyzw(C), C)
    def eliminate(vectors):
        basis = {}
        for v in vectors:
            v = set(v)
            while v:
                h = min(v, key=key)
                if h in basis: v ^= basis[h]
                else: basis[h] = v; break
        return basis
    def reduce(basis, v):
        v = set(v)
        while v:
            h = min(v, key=key)
            if h in basis: v ^= basis[h]
            else: return v
        return v
    st = Counter(); ex = {}
    def note(k, e=None):
        st[k] += 1
        if e is not None and k not in ex: ex[k] = e
    nm = lambda v: 'yzw'[v // p] + str(v % p)
    show = lambda ms: ' | '.join(''.join(map(nm, m)) for m in ms)
    for a in ((var(0, 0), var(1, 0)), (var(0, 0), var(2, 0)), (var(1, 0), var(2, 0))):
        for b in monos:
            if b == a: continue
            sig = defaultdict(list); flag = {}
            for m in monos:
                s_ = set()
                for n in (a, b):
                    c_ = q(m, n)
                    if c_ is not None: s_ ^= {c_}
                sig[frozenset(s_)].append(m)
                sa, sb = bool(set(m) & set(a)), bool(set(m) & set(b))
                flag[m] = 'SS' if sa and sb else 'S0' if sa else '0S' if sb else ('00c' if not s_ else '00')
            G0 = gens((a, b)); g0 = grounds((a, b))
            sh0 = bool(set(a) & set(b)); eq0 = typ(a) == typ(b)
            for L in sig.values():
                for c, d in itertools.combinations(L, 2):
                    ms = (a, b, c, d)
                    st['configurations'] += 1
                    G1 = gens((c, d)); g1 = grounds((c, d))
                    sh1 = bool(set(c) & set(d)); eq1 = typ(c) == typ(d)
                    basis = eliminate(G0 + G1)
                    cov = {r for r in rows if not reduce(basis, {r})}
                    n = len(cov)
                    st[('rows', n)] += 1
                    if n > 2: note('VIOLATION R059: more than two rows', show(ms))
                    same = {a, b} == {c, d}
                    # ---- section 53: partner classes (pi0 disjoint) and section 54 counts
                    if not sh0:
                        fc, fd = sorted((flag[c], flag[d]))
                        if (fc, fd) == ('SS', 'SS'): k = 'class 1 SS/SS, pi1 ' + ('sharing' if sh1 else 'disjoint')
                        elif (fc, fd) == ('00c', 'SS'): k = 'class 1 SS/self-cancelling'
                        elif (fc, fd) == ('00c', '00c'): k = 'class 1 self-cancelling/self-cancelling'
                        elif fc == fd and fc in ('S0', '0S'): k = 'class 2'
                        elif (fc, fd) == ('0S', 'S0'): k = "class 3, P = P'" if same else "class 3, P != P'"
                        elif (fc, fd) == ('00', '00'): k = 'class 4'
                        else: k = 'VIOLATION section 53: outside classes 1 to 4 (%s/%s)' % (fc, fd)
                        note(('pi0 disjoint', k, 'rows', n))
                        if (same or (fc, fd) == ('SS', 'SS')) and n > 1: note("VIOLATION: P = P' or SS/SS with more than one row", show(ms))
                        if not (same or (fc, fd) == ('SS', 'SS')) and n: note('VIOLATION section 53: row outside P = P\' and SS/SS', show(ms))
                    # ---- Lemma Z
                    if eq0 and eq1:
                        note(('equal/equal types', 'rows', n))
                        if n: note('VIOLATION Lemma Z', show(ms))
                    # ---- Lemma E (strong form: the other pair has the SAME type) and its mirror
                    if not sh0 and eq0 and not (typ(c) == typ(d) == typ(a)): note('VIOLATION Lemma E (pi0 disjoint of equal type)', show(ms))
                    if not sh1 and eq1 and not (typ(a) == typ(b) == typ(c)): note('VIOLATION Lemma E (pi1 disjoint of equal type)', show(ms))
                    # ---- Lemma M (mixed configurations)
                    if eq0 != eq1:
                        note(('mixed equal/different', 'rows', n))
                        (pE, GE), (pD, GD) = (((a, b), G0), ((c, d), G1)) if eq0 else (((c, d), G1), ((a, b), G0))
                        LD = {cls[m][t] for m in pD for t in V if cls[m][t] is not None and isyzw(cls[m][t])}
                        adj = defaultdict(set)
                        for v in GE:
                            if len(v) == 2:
                                x, y = v; adj[x].add(y); adj[y].add(x)
                        for r in cov:
                            seen = {r}; todo = [r]
                            while todo:
                                C = todo.pop()
                                for D in adj[C]:
                                    if D not in seen: seen.add(D); todo.append(D)
                            if not (seen & LD): note('VIOLATION Lemma M', show(ms))
                    # ---- sections 56 to 59: remaining configurations
                    if (not sh0 or not sh1) and not eq0 and not eq1 and not same:
                        note(('remaining (a disjoint pair, different/different, P != P\')', 'rows', n))
                        gr = g0 | g1
                        note(('remaining: number of grounded classes', len(gr)))
                        if any(r not in gr for r in cov): note('VIOLATION section 56: covered row that is not grounded', show(ms))
                        # every generator of weight two meeting a grounded class stays inside the grounded classes
                        e_in = e_out = 0
                        for v in G0 + G1:
                            if len(v) == 2 and v & gr:
                                if v <= gr: e_in += 1
                                else: e_out += 1
                        st['remaining: generators of weight two with both ends grounded'] += e_in
                        if e_out: note('VIOLATION section 58: edge from a grounded to a non-grounded class', show(ms))
                        allsh = all(set(m) & set(n_) for m in (c, d) for n_ in (a, b))
                        if not allsh: note('VIOLATION section 59: remaining configuration not all-sharing', show(ms))
                        fam = 'A' if (not sh0 and not sh1) else 'B'
                        note(('remaining: family ' + fam, 'rows', n))
                        if n > 1: note('VIOLATION Steps 2, 3: more than one row in family ' + fam, show(ms))
                    # ---- Step 1 (stated for a disjoint pair of different types, nothing assumed on the other pair)
                    for (u, w), (cc, dd), s_other in (((a, b), (c, d), sh1), ((c, d), (a, b), sh0)):
                        if set(u) & set(w) or typ(u) == typ(w): continue
                        S = (set(typ(u)) & set(typ(w))).pop()
                        us = [x for x in u if grp(x) == S][0]; ua = [x for x in u if grp(x) != S][0]
                        ws = [x for x in w if grp(x) == S][0]; wb = [x for x in w if grp(x) != S][0]
                        three = [tuple(sorted(m)) for m in ((us, wb), (ua, ws), (ua, wb))]
                        if {cc, dd} == {u, w}: note(('Step 1', "P = P'"))
                        elif {tuple(sorted(cc)), tuple(sorted(dd))} == set(three[:2]):
                            note(('Step 1', 'family (A)'))
                            g1_, g2_ = canon((wb, us, ua)), canon((wb, ws, ua))
                            units = {C for C in list(basis) + list(rows) if isyzw(C)}
                            yz = [v for h, v in basis.items() if isyzw(h)]      # combinations with zero non-yzw part
                            sup = set().union(*yz) if yz else set()
                            u1 = {C for C in sup if not reduce(basis, {C})}
                            st[('Step 2', 'rank of the yzw-part of the span', len(yz))] += 1
                            if not u1 <= {g1_, g2_}: note('VIOLATION Step 2: unit vector other than g1, g2', show(ms))
                            if not {g1_, g2_} <= u1: note('VIOLATION Step 2: g1 or g2 not in the span', show(ms))
                        elif {tuple(sorted(cc)), tuple(sorted(dd))} <= set(three):
                            note(('Step 1', 'family (B)'))
                            sv = (set(cc) & set(dd)).pop()
                            if sv == ua: a1, a2, bY, bZ = ua, us, ws, wb
                            else: a1, a2, bY, bZ = wb, ws, us, ua
                            K, Q = canon((a1, bY, bZ)), canon((a2, a1, bZ))
                            yz = [v for h, v in basis.items() if isyzw(h)]
                            bb = eliminate([{K}, {Q}])
                            if len(yz) != 2 or any(reduce(bb, v) for v in yz): note('VIOLATION Step 3: yzw-span is not <K, Q>', show(ms))
                        else: note('VIOLATION Step 1: valid partner outside P = P\', (A), (B)', show(ms))
    return st, ex

if __name__ == '__main__':
    p, lam = int(sys.argv[1]), int(sys.argv[2])
    st, ex = run(p, lam)
    print('p %d lambda %d' % (p, lam))
    for k in sorted(st, key=str): print('   ', k, ':', st[k], ('   e.g. ' + ex[k]) if k in ex else '')
    nv = sum(v for k, v in st.items() if str(k).startswith('VIOLATION'))
    print('    total violations:', nv)
