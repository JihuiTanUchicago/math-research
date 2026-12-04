#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 44 to 52
(R057, R058: one orbit product with P' = m0 + m0', P = m1 + m2, cross monomials).
Independent of r405.py to r416.py.  Python 3 standard library only.

usage: audit_r034_claude_sec44_52.py p lam [literal]

Configurations: m0 in {y0z0, y0w0, z0w0} (classes under g and the row
translation), m0' any other cross monomial, {m1, m2} any unordered pair of
distinct cross monomials with Tr(P P') = 0 (tested literally: the XOR of the
orbit classes of the squarefree quartics m m' is empty).

Rows: default = component criterion (a row is covered iff its connected
component, in the graph of the generators Tr(t P'), Tr(t P) of weight two,
contains a class carried by a generator of weight one).  With 'literal' the
row criterion is ALSO evaluated by Gaussian elimination over F2 on the
generators themselves, and the two answers are compared on every
configuration.
"""
import sys, itertools
from collections import Counter, defaultdict
sys.dont_write_bytecode = True

def run(p, lam, literal=False):
    sh = (1, 1, lam % p)
    var = lambda G, i: G * p + i % p
    def act(v, j): G = v // p; return G * p + (v % p + j * sh[G]) % p
    cid = {}
    def canon(vs):
        best = min(tuple(sorted(act(v, j) for v in vs)) for j in range(p))
        return cid.setdefault(best, len(cid))
    monos = [(var(G, i), var(H, j)) for G, H in ((0, 1), (0, 2), (1, 2)) for i in range(p) for j in range(p)]
    V = range(3 * p)
    cls = {m: [None if t in m else canon(m + (t,)) for t in V] for m in monos}
    inv = {}
    for m in monos:
        d = defaultdict(list)
        for t in V:
            if cls[m][t] is not None: d[cls[m][t]].append(t)
        inv[m] = d
    rows = {canon((var(0, 0), var(1, a), var(2, a))): a for a in range(p)}
    def gens(pair):
        a, b = pair; out = []
        for t in V:
            v = set()
            for m in pair:
                c = cls[m][t]
                if c is not None: v ^= {c}
            if v: out.append(v)
        return out
    def grounds(pair):
        a, b = pair
        return {cls[b][t] for t in a if t not in b} | {cls[a][t] for t in b if t not in a}
    def comp(start, ms):
        """component of class start; edges: t outside m and its partner"""
        seen = {start}; todo = [start]; edges = defaultdict(set)
        while todo:
            C = todo.pop()
            for i, m in enumerate(ms):
                o = ms[i ^ 1]
                for t in inv[m].get(C, ()):
                    if t in o: continue
                    D = cls[o][t]
                    if D == C: continue
                    edges[C].add((D, i // 2)); edges[D].add((C, i // 2))
                    if D not in seen: seen.add(D); todo.append(D)
        return seen, edges
    def lit_rows(a, b, c, d):
        basis = {}
        for v in gens((a, b)) + gens((c, d)):
            v = set(v)
            while v:
                h = min(v)
                if h in basis: v ^= basis[h]
                else: basis[h] = v; break
        out = set()
        for r, i in rows.items():
            v = {r}
            while v:
                h = min(v)
                if h in basis: v ^= basis[h]
                else: break
            if not v: out.add(i)
        return out
    st = Counter(); hist = Counter(); compst = Counter(); occ = Counter(); c2 = Counter(); ex = {}
    nconf = 0; bad = 0
    for m0 in ((var(0, 0), var(1, 0)), (var(0, 0), var(2, 0)), (var(1, 0), var(2, 0))):
        for m0p in monos:
            if m0p == m0: continue
            a, b = m0, m0p
            def q(m, n): return None if set(m) & set(n) else canon(m + n)
            sig = defaultdict(list)
            for m in monos:
                s_ = set()
                for n in (a, b):
                    c_ = q(m, n)
                    if c_ is not None: s_ ^= {c_}
                sig[frozenset(s_)].append(m)
            g0 = grounds((a, b)); sh0 = bool(set(a) & set(b))
            for L in sig.values():
                for c, d in itertools.combinations(L, 2):
                    nconf += 1
                    g1 = grounds((c, d)); sh1 = bool(set(c) & set(d))
                    ms = (a, b, c, d)
                    cov = set(); comps = {}
                    for G in g0 | g1:
                        S, E = comp(G, ms); comps[G] = (S, E)
                        cov |= {rows[x] for x in S if x in rows}
                    if literal and lit_rows(a, b, c, d) != cov: bad += 1
                    n = len(cov); hist[n] += 1
                    kind = ('both share' if sh0 and sh1 else 'a pair does not share')
                    st[(kind, n)] += 1
                    if n == 2 and 'two' not in ex: ex['two'] = (ms, sorted(cov))
                    for G, (S, E) in comps.items():          # C1
                        k = sum(1 for x in S if x in rows)
                        st[('rows in one grounded component', k)] += 1
                    if not (sh0 and sh1):
                        if n:
                            pat = 'P = P\'' if {a, b} == {c, d} else ('ssss' if all(set(m) & set(n_) for m in (c, d) for n_ in (a, b)) else 'OTHER')
                            c2[(pat, n)] += 1
                        continue
                    # both pairs share: sections 48 to 52
                    (s,) = set(a) & set(b); x = a[0] if a[1] == s else a[1]; y = b[0] if b[1] == s else b[1]
                    (s2,) = set(c) & set(d)
                    K0 = canon((s, x, y)); K1 = canon(tuple(set(c) | set(d)))
                    assert g0 == {K0} and g1 == {K1}
                    S, E = comps[K0]
                    nr = sum(1 for z in S if z in rows)
                    if len(S) == 1: compst['{K0}'] += 1
                    else:
                        path = (len(S) == 3 and K1 in S and K1 != K0 and len(E[K0]) == 1 and len(E[K1]) == 1
                                and [l for _, l in E[K0]] == [1] and [l for _, l in E[K1]] == [0]
                                and not any(D == K1 for D, _ in E[K0]))
                        compst['path K0 -pi1- v -pi0- K1' if path else 'OTHER SHAPE size %d' % len(S)] += 1
                        compst[('rows in joined component', nr)] += 1
                        if path and nr == 1:
                            r = [z for z in S if z in rows][0]
                            compst['the row is ' + ('K0' if r == K0 else 'K1' if r == K1 else 'v')] += 1
                    if any(D == K0 and l == 0 for Ds in E.values() for D, l in Ds): compst['pi0-edge at K0 (Step 1 violated)'] += 1
                    # section 51: occurrences of a translate of c or d inside K0
                    for m, o in ((c, d), (d, c)):
                        for t in inv[m].get(K0, ()):
                            if t in o: occ['grounding'] += 1; continue
                            if cls[o][t] == K0: occ['loop (generator zero)'] += 1; continue
                            e = [j for j in range(p) if tuple(sorted(act(v, j) for v in m + (t,))) == tuple(sorted((s, x, y)))]
                            assert len(e) == 1
                            pr = frozenset(act(v, e[0]) for v in m)
                            if act(s2, e[0]) == s and pr == frozenset((s, x)): occ['pair {s,x}, g^e s\' = s'] += 1
                            elif act(s2, e[0]) == s and pr == frozenset((s, y)): occ['pair {s,y}, g^e s\' = s'] += 1
                            else: occ['OTHER (pair {x,y} or g^e s\' != s)'] += 1
    return nconf, bad, hist, st, compst, occ, c2, ex

if __name__ == '__main__':
    p, lam = int(sys.argv[1]), int(sys.argv[2]); literal = 'literal' in sys.argv
    nconf, bad, hist, st, compst, occ, c2, ex = run(p, lam, literal)
    nm = lambda v: 'yzw'[v // p] + str(v % p)
    print('p %d lambda %d: %d configurations; rows -> number: %s; two-row / (p-1) = %s' % (p, lam, nconf, dict(sorted(hist.items())), hist[2] / (p - 1)))
    if literal: print('    literal elimination vs component criterion: %d disagreements' % bad)
    for k in sorted(st, key=str): print('    %s: %d' % (k, st[k]))
    for k in sorted(compst, key=str): print('    component of K0: %s: %d' % (k, compst[k]))
    for k in sorted(occ): print('    occurrences in K0: %s: %d' % (k, occ[k]))
    for k in sorted(c2): print('    non-sharing pair with a covered row, pattern %s: %d' % (k, c2[k]))
    if 'two' in ex: print('    example:', ' | '.join(''.join(map(nm, m)) for m in ex['two'][0]), 'rows', ex['two'][1])
    assert max(hist) <= 2 and not bad
