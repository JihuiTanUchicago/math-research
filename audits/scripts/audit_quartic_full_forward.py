#!/usr/bin/env python3
"""Audit run 182: papers/quartic_strength_hardness_full.tex, built from the paper text only.
Exact integer arithmetic. For small 3-CNF formulas and every satisfying assignment:
 (1) sum F_i G_i - Q_* = sum (generator of U') * (explicit cofactor)   [Theorem 6.3, satisfiable]
 (2) f = Q_* + sum A'_j B'_j is then a sum of exactly s + k products, coefficients of f in {0, 1, -1}
 (3) the chosen generators are linearly independent, k = dim U' = (N+m) + 6s + 2|Z| + 12s + 2
 (4) Lemma 6.1 matrices: rank <= 1 for all blocks iff Boolean satisfying (checked over values in {-1,0,1,2})
 (5) the four guard monomials of the Step 4 table: membership in the monomial kinds of Lemma 6.2
Thresholds on l, l' are not needed for these identities; l = 2, l' = 2 are used."""
import itertools, sys
from collections import defaultdict

def P(d=None):
    r = defaultdict(int)
    if d:
        for k, v in d.items():
            if v: r[k] += v
    return r
def mono(*vs): return P({tuple(sorted(vs)): 1})
def add(a, b, c=1):
    r = P(a)
    for k, v in b.items():
        r[k] += c * v
        if r[k] == 0: del r[k]
    return r
def mul(a, b):
    r = defaultdict(int)
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(sorted(k1 + k2)); r[k] += v1 * v2
    return P(r)
def scal(a, c): return P({k: c * v for k, v in a.items()})
def ssum(ps):
    r = P()
    for p in ps: r = add(r, p)
    return r

def run(clauses, N, L=2, LP=2):
    m = len(clauses); s = 2 * m + N
    params = ['x%d' % v for v in range(1, N + 1)] + ['w%d' % c for c in range(m)]
    # affine entries: dict param->coef, with key 1 for the constant
    def lit(l):  # false-indicator
        return {1: 1, 'x%d' % l: -1} if l > 0 else {'x%d' % (-l): 1}
    blocks = []
    for c, (l1, l2, l3) in enumerate(clauses):
        w = {'w%d' % c: 1}
        blocks.append([[{1: 1}, lit(l1)], [lit(l2), w]])
        blocks.append([[{1: 1}, w], [lit(l3), {}]])
    for v in range(1, N + 1):
        x = {'x%d' % v: 1}
        blocks.append([[{1: 1}, x], [x, x]])
    assert len(blocks) == s
    row = lambda i: ('a%d' % i, 'b%d' % i); col = lambda i: ('c%d' % i, 'd%d' % i)
    def coefquad(key):
        r = P()
        for i, M in enumerate(blocks):
            for e in range(2):
                for h in range(2):
                    cf = M[e][h].get(key, 0)
                    if cf: r = add(r, mono(row(i)[e], col(i)[h]), cf)
        return r
    C0 = coefquad(1); Dbasis = {p: coefquad(p) for p in params}
    Pq, Rq, Aq, Bq = [], [], [], []
    Z = []
    for i in range(s):
        us = [('u%d_%d' % (i, j), "u'%d_%d" % (i, j)) for j in range(L)]
        vs = [('v%d_%d' % (i, j), "v'%d_%d" % (i, j)) for j in range(L)]
        Z += [t for pr in us + vs for t in pr]
        Pq.append(ssum(mono(*pr) for pr in us)); Rq.append(ssum(mono(*pr) for pr in vs))
        Aq.append(add(mono('p%d' % i, 'q%d' % i), mono("p'%d" % i, "q'%d" % i)))
        Bq.append(add(mono('r%d' % i, 's%d' % i), mono("r'%d" % i, "s'%d" % i)))
    Qstar = add(ssum(mul(add(Pq[i], Aq[i]), add(Rq[i], Bq[i])) for i in range(s)), mul(mono('y', 'z'), C0))
    local = ['y', 'z']
    for i in range(s):
        local += ['a%d' % i, 'b%d' % i, 'c%d' % i, 'd%d' % i, 'p%d' % i, 'q%d' % i, "p'%d" % i, "q'%d" % i,
                  'r%d' % i, 's%d' % i, "r'%d" % i, "s'%d" % i]
    assert len(local) == 12 * s + 2 and len(Z) == 4 * s * L
    # generators of U' (a basis: distinct monomials, plus D on output products a c, a d, b c, b d)
    gens = {}
    for p in params: gens[('D', p)] = Dbasis[p]
    for i in range(s):
        for g in [('p%d' % i, 'a%d' % i), ('p%d' % i, 'b%d' % i), ('r%d' % i, 'c%d' % i), ('r%d' % i, 'd%d' % i),
                  ('y', "r'%d" % i), ('z', "p'%d" % i)]:
            gens[('m',) + tuple(sorted(g))] = mono(*g)
    for zz in Z:
        gens[('m',) + tuple(sorted(('y', zz)))] = mono('y', zz); gens[('m',) + tuple(sorted(('z', zz)))] = mono('z', zz)
    for v in local: gens[('m', v, v)] = mono(v, v)
    k = len(gens)
    assert k == (N + m) + 6 * s + 2 * len(Z) + 12 * s + 2
    # independence: monomial generators are distinct monomials not in the support of D; D basis independent
    monos = [list(g.keys())[0] for key, g in gens.items() if key[0] == 'm']
    assert len(set(monos)) == len(monos)
    dsupp = set().union(*[set(d.keys()) for d in Dbasis.values()])
    assert not dsupp & set(monos)
    # each parameter has a private monomial or the D basis is triangular: check rank by elimination over Q
    from fractions import Fraction
    cols = sorted(dsupp); rows = [[Fraction(Dbasis[p].get(c, 0)) for c in cols] for p in params]
    rk = 0
    for c in range(len(cols)):
        piv = next((r for r in range(rk, len(rows)) if rows[r][c] != 0), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for r in range(len(rows)):
            if r != rk and rows[r][c] != 0:
                fct = rows[r][c] / rows[rk][c]; rows[r] = [x - fct * yv for x, yv in zip(rows[r], rows[rk])]
        rk += 1
    assert rk == N + m, rk
    for d in Dbasis.values(): assert set(d.values()) <= {1, -1}
    # probes in fresh variables
    keys = list(gens.keys())
    probes = {}
    for idx, key in enumerate(keys):  # i = idx + 1
        probes[key] = ssum(mono('U%d' % j, 'V%d' % (j + idx)) for j in range(LP))
    f = add(Qstar, ssum(mul(gens[key], probes[key]) for key in keys))
    assert set(f.values()) <= {1, -1}, set(f.values())
    nvars = len(set(v for mn in f for v in mn))
    nsat = 0
    for bits in itertools.product([0, 1], repeat=N):
        val = {'x%d' % (v + 1): bits[v] for v in range(N)}
        def ev(e): return sum(cf * (1 if kk == 1 else val[kk]) for kk, cf in e.items())
        for c, (l1, l2, l3) in enumerate(clauses): val['w%d' % c] = ev(lit(l1)) * ev(lit(l2))
        Mv = [[[ev(M[e][h]) for h in range(2)] for e in range(2)] for M in blocks]
        ok = all(M[0][0] * M[1][1] - M[0][1] * M[1][0] == 0 for M in Mv)
        sat = all(any((bits[abs(l) - 1] == 1) == (l > 0) for l in cl) for cl in clauses)
        assert ok == sat
        if not sat: continue
        nsat += 1
        H = {key: P() for key in keys}  # cofactors: sum F G - Q_* = sum gens * H
        FG = P()
        for i, M in enumerate(Mv):
            u2, v2 = M[0][1], M[1][0]
            assert M[1][1] == u2 * v2 and M[0][0] == 1
            ut = add(mono('c%d' % i), mono('d%d' % i), u2); vt = add(mono('a%d' % i), mono('b%d' % i), v2)
            F = add(add(Pq[i], Aq[i]), mul(mono('y'), ut)); G = add(add(Rq[i], Bq[i]), mul(mono('z'), vt))
            FG = add(FG, mul(F, G))
            for j in range(L):
                kk = ('m',) + tuple(sorted(('y', 'v%d_%d' % (i, j)))); H[kk] = add(H[kk], mul(ut, mono("v'%d_%d" % (i, j))))
                kk = ('m',) + tuple(sorted(('z', 'u%d_%d' % (i, j)))); H[kk] = add(H[kk], mul(vt, mono("u'%d_%d" % (i, j))))
            ys = mono('y', 's%d' % i); zq = mono('z', 'q%d' % i)
            kk = ('m',) + tuple(sorted(('r%d' % i, 'c%d' % i))); H[kk] = add(H[kk], ys)
            kk = ('m',) + tuple(sorted(('r%d' % i, 'd%d' % i))); H[kk] = add(H[kk], ys, u2)
            kk = ('m',) + tuple(sorted(('y', "r'%d" % i))); H[kk] = add(H[kk], mul(ut, mono("s'%d" % i)))
            kk = ('m',) + tuple(sorted(('p%d' % i, 'a%d' % i))); H[kk] = add(H[kk], zq)
            kk = ('m',) + tuple(sorted(('p%d' % i, 'b%d' % i))); H[kk] = add(H[kk], zq, v2)
            kk = ('m',) + tuple(sorted(('z', "p'%d" % i))); H[kk] = add(H[kk], mul(vt, mono("q'%d" % i)))
        for p in params: H[('D', p)] = add(H[('D', p)], mono('y', 'z'), val[p])
        E = add(FG, Qstar, -1)
        E2 = ssum(mul(gens[key], H[key]) for key in keys)
        assert not add(E, E2, -1), "identity fails"
        # disjoint variable supports of generator and cofactor (used in Section 8 for multilinearity)
        for key in keys:
            gv = set(v for mn in gens[key] for v in mn); hv = set(v for mn in H[key] for v in mn)
            assert not gv & hv
        # f as a sum of s + k products
        tot = add(FG, ssum(mul(gens[key], add(probes[key], H[key], -1)) for key in keys))
        assert not add(tot, f, -1)
    # Lemma 6.1 over non-Boolean values
    cnt = 0
    for vals in itertools.product([-1, 0, 1, 2], repeat=N + m):
        val = dict(zip(params, vals))
        def ev(e): return sum(cf * (1 if kk == 1 else val[kk]) for kk, cf in e.items())
        ok = all(ev(M[0][0]) * ev(M[1][1]) - ev(M[0][1]) * ev(M[1][0]) == 0 for M in blocks)
        xb = all(val['x%d' % v] in (0, 1) for v in range(1, N + 1))
        good = xb and all(any((val['x%d' % abs(l)] == 1) == (l > 0) for l in cl) for cl in clauses) and \
            all(val['w%d' % c] == ev(lit(cl[0])) * ev(lit(cl[1])) for c, cl in enumerate(clauses))
        assert ok == good; cnt += ok
    # Step 4 table: kinds of Lemma 6.2 for the four monomials, every block i and every output x
    outs = [o for i in range(s) for o in ('a%d' % i, 'b%d' % i, 'c%d' % i, 'd%d' % i)]
    gm = set(tuple(sorted(mn)) for key, g in gens.items() if key[0] == 'm' for mn in g if mn[0] != mn[1])
    def inkinds(mn):
        st = set(mn)
        if ({'y', 'z'} & st) and (st & set(Z)): return True
        if len(st) < len(mn): return True
        if sum(1 for v in mn if v in outs) >= 2: return True
        return any(set(g) <= st for g in gm if not (set(g) & set(Z)))
    for i in range(s):
        for x in outs:
            assert not inkinds(('y', "p'%d" % i, "q'%d" % i, x))
            assert inkinds(('y', 'r%d' % i, 's%d' % i, x)) == (x in ('c%d' % i, 'd%d' % i))
            assert not inkinds(('z', "r'%d" % i, "s'%d" % i, x))
            assert inkinds(('z', 'p%d' % i, 'q%d' % i, x)) == (x in ('a%d' % i, 'b%d' % i))
    print("formula %s: s=%d k=%d t=%d vars=%d terms(f)=%d, satisfying assignments %d: identity, disjointness, s+k products OK; "
          "Lemma 6.1 grid: %d rank-one points; Step 4 table OK" % (clauses, s, k, s + k, nvars, len(f), nsat, cnt))

run([(1, -2, 3), (-1, 2, -3)], 3)
run([(1, 1, 2), (-1, -2, -2)], 2)
run([(1, 2, 3), (-1, -2, 3), (1, -2, -3), (-1, 2, -3)], 3, L=1, LP=1)
