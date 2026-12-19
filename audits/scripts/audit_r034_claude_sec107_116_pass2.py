#!/usr/bin/env python3
"""Auditor script, pass 2 of sections 107 to 116 (data of 108, 109, 111, 112;
R072 to R076) of proofs/R034_GENERALIZATION_CLAUDE_01.md (run 293).  No code
shared with the pass 1 script audit_r034_claude_sec107_116.py.  Uses Model
(audit_r034_claude_sec69_73_pass2.py), prep / yzw_span / mk
(audit_r034_claude_sec74_80_pass2.py), units (audit_r034_claude_sec98_pass2.py)
and group_kernel (audit_r034_claude_sec99_106_pass2.py).  Standard library only.

P' = s(x+y), P = sigma(x+y) + s L + eps x y.

usage:
  ... U3 p lam [n]   |sigma| = 1 (sigma = g^d s), every 3-subset L of X u Y
        (x, y allowed), both eps; unit set of the joint yzw-span against:
          x, y not in L: K_0, plus [sigma x y] exactly for eps = 0 and
             L = {g^-d a, g^-2d a, g^-2d b}, {a, b} = {x, y}   (sections 108, 109)
          x, y both in L: the R067 set for l = the third element
          exactly one of x, y in L: no prediction; rows <= 1 asserted,
             unit sets reported by type.
        Asserts rows <= 1 when x, y are not both in L.  Mismatches of the unit
        prediction are COUNTED and reported (the prediction is data, not a
        theorem of the file).
  ... R6 p lam [n]   R074 / R076 as exact statements: sigma = g^C s, all C
        with 2 <= |C| <= p-1 (or n random C per size), L inside X or inside Y,
        1 <= |L| <= 2 (x, y allowed), eps = 0; and eps = 1 with |C| = 2,
        |L| = 1.  Asserts for |C| <= p-2: unit set = {K_0}; for eps = 0 the
        Y-group (resp. X-group when L is in Y) solution space has beta
        supported on the base variable (lemma of section 116) .  |C| = p-1 is
        reported, not asserted.
  ... R7 p lam [n]   auditor proposition: |C| = p-1, eps = 0, L a nonempty
        proper subset of X (or Y), any size: unit set = {K_0}.
  ... S2 p lam [n]   section 112: |sigma| = 2, |L| = 2 (x, y not in L), both
        eps: number of two-unit configurations, maximal number of unit rows.
"""
import sys, itertools, random
from collections import Counter
sys.dont_write_bytecode = True
from audit_r034_claude_sec69_73_pass2 import Model
from audit_r034_claude_sec74_80_pass2 import prep, yzw_span, mk
from audit_r034_claude_sec98_pass2 import units
from audit_r034_claude_sec99_106_pass2 import group_kernel

def r067_units(M, s, x, y, d, l, eps):
    pred = {M.bit3((s, x, y))}
    if not eps:
        for a, b in ((x, y), (y, x)):
            if l == M.act(a, d): pred.add(M.bit3((s, l, M.act(b, d))))
            if l == M.act(a, -2 * d): pred.add(M.bit3((s, l, M.act(b, -d))))
    return pred

def testU3(p, lam, nsamp=None, seed=5):
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    rowset = set(M.rows)
    H = Counter(); bad = Counter(); n = 0; maxrows = Counter()
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        XY = [GX * p + a for a in range(p)] + [GY * p + a for a in range(p)]
        trip = list(itertools.combinations(XY, 3))
        conf = [(i, j, d, L, eps) for i in range(p) for j in range(p) for d in range(1, p) for L in trip for eps in (0, 1)]
        if nsamp:
            conf = rnd.sample(conf, nsamp)
            for _ in range(max(4, nsamp // 100)):
                i, j, d = rnd.randrange(p), rnd.randrange(p), rnd.randrange(1, p)
                x, y = GX * p + i, GY * p + j
                a, b = rnd.choice(((x, y), (y, x)))
                conf.append((i, j, d, tuple(sorted((M.act(a, -d), M.act(a, -2 * d), M.act(b, -2 * d)))), 0))
        for i, j, d, L, eps in conf:
            x, y = GX * p + i, GY * p + j
            sg = M.act(s, d)
            Pp = (mk(s, x), mk(s, y))
            P = [mk(sg, x), mk(sg, y)] + [mk(s, l) for l in L] + ([mk(x, y)] if eps else [])
            B = yzw_span(M, P, Pp)
            got = units(B); r = len(got & rowset)
            K0 = M.bit3((s, x, y)); LS = set(L)
            nin = (x in LS) + (y in LS)
            if nin == 2:
                l = (LS - {x, y}).pop(); kind = 'x, y in L (R067 for the third element)'
                pred = r067_units(M, s, x, y, d, l, eps)
            elif nin == 0:
                kind = 'x, y not in L'; pred = {K0}
                if not eps:
                    for a, b in ((x, y), (y, x)):
                        if LS == {M.act(a, -d), M.act(a, -2 * d), M.act(b, -2 * d)}:
                            pred.add(M.bit3((sg, x, y))); kind = 'x, y not in L, family of section 108'
                assert r <= 1, ('two rows, x, y not in L', (GS, GX, GY), i, j, d, L, eps)
            else:
                kind = 'exactly one of x, y in L'; pred = None
                assert r <= 1, ('two rows, one of x, y in L', (GS, GX, GY), i, j, d, L, eps)
                if len(got) > 1:
                    a = x if x in LS else y; b = y if a == x else x
                    rest = sorted(LS - {a})
                    desc = []
                    for l in rest:
                        base = x if l // p == GX else y
                        k = [k for k in range(p) if M.act(base, k) == l][0]
                        kk = k * pow(d, -1, p) % p
                        desc.append(('x' if base == x else 'y') + ('%+d' % (kk if kk <= p // 2 else kk - p)) + 'd')
                    sec = (got - {K0}).pop()
                    which = 'second unit [sigma x y]' if sec == M.bit3((sg, x, y)) else 'second unit other'
                    H[('  two units, one of x, y in L: in L: %s; others %s; eps %d; %s' % ('x' if a == x else 'y', ' '.join(sorted(desc)), eps, which))] += 1
            if pred is not None and got != pred: bad[(kind, 'eps %d' % eps, 'units %d' % len(got))] += 1
            maxrows[kind] = max(maxrows[kind], r)
            H[(kind, 'eps %d' % eps, 'units %d' % len(got))] += 1
            n += 1
    print('U3: p %d lambda %d: %d configurations%s; rows <= 1 whenever x, y are not both in L; mismatches of the predicted unit set: %d'
          % (p, lam, n, ' (sampled + planted)' if nsamp else '', sum(bad.values())))
    print('      max unit rows by kind:', dict(maxrows))
    for kk, v in sorted(bad.items(), key=str): print('      MISMATCH', kk, v)
    for kk, v in sorted(H.items(), key=str): print('     ', kk, v)

def testR6(p, lam, nsamp=None, seed=6):
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    H = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        X = [GX * p + a for a in range(p)]; Y = [GY * p + a for a in range(p)]
        for k in range(2, p):
            Cs = list(itertools.combinations(range(1, p), k))
            if nsamp and len(Cs) > nsamp: Cs = rnd.sample(Cs, nsamp)
            for C in Cs:
                sc = [M.act(s, c) for c in C]
                pos = [(i, j) for i in range(p) for j in range(p)]
                if nsamp: pos = rnd.sample(pos, 3)
                for i, j in pos:
                    x, y = X[i], Y[j]
                    Pp = (mk(s, x), mk(s, y)); K0 = M.bit3((s, x, y))
                    base = [mk(u, x) for u in sc] + [mk(u, y) for u in sc]
                    Ls = [(G, L) for G in (X, Y) for r in (1, 2) for L in itertools.combinations(G, r)]
                    if nsamp: Ls = rnd.sample(Ls, 8)
                    for G, L in Ls:
                        for eps in ((0, 1) if (k == 2 and len(L) == 1) else (0,)):
                            P = base + [mk(s, l) for l in L] + ([mk(x, y)] if eps else [])
                            got = units(yzw_span(M, P, Pp))
                            if k <= p - 2:
                                assert got == {K0}, ('R076', (GS, GX, GY), C, i, j, L, eps)
                                H[('|C| <= p-2', 'eps %d' % eps, 'units = {K_0}')] += 1
                            else:
                                H[('|C| = p-1', 'eps %d' % eps, 'units = {K_0}' if got == {K0} else 'units %d' % len(got))] += 1
                            n += 1
                        if True:
                            # the group NOT containing L: solution space supported on its base variable (eps = 0)
                            O, o = (Y, y) if G is X else (X, x)
                            P = base + [mk(s, l) for l in L]
                            ker = group_kernel(M, P, Pp, O)
                            supp = 0
                            for g, a in ker: supp |= g
                            sup = {O[q] for q in range(p) if supp >> q & 1}
                            if k <= p - 2: assert sup == {o}, ('lemma 116', C, L)
                            else: H[('|C| = p-1', 'other-group beta support size %d' % len(sup))] += 1
    print('R6: p %d lambda %d: %d configurations%s; for |C| <= p-2: unit set {K_0} in all, other-group solution space supported on the base variable in all' % (p, lam, n, ' (sampled)' if nsamp else ''))
    for kk, v in sorted(H.items()): print('     ', kk, v)

def testS2(p, lam, nsamp=None, seed=7):
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    rowset = set(M.rows); H = Counter(); n = 0; mr = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        conf = [(i, j, C, eps) for i in range(p) for j in range(p) for C in itertools.combinations(range(1, p), 2) for eps in (0, 1)]
        if nsamp: conf = rnd.sample(conf, nsamp)
        for i, j, C, eps in conf:
            x, y = GX * p + i, GY * p + j
            XY = [v for v in [GX * p + a for a in range(p)] + [GY * p + a for a in range(p)] if v not in (x, y)]
            sc = [M.act(s, c) for c in C]
            Pp = (mk(s, x), mk(s, y))
            base = [mk(u, x) for u in sc] + [mk(u, y) for u in sc] + ([mk(x, y)] if eps else [])
            for L in itertools.combinations(XY, 2):
                got = units(yzw_span(M, base + [mk(s, l) for l in L], Pp))
                r = len(got & rowset); mr = max(mr, r)
                assert r <= 1
                H[('eps %d' % eps, 'units %d' % len(got), 'L in one group' if L[0] // p == L[1] // p else 'L in two groups')] += 1
                n += 1
    print('S2: p %d lambda %d: %d configurations%s; max unit rows %d; two-unit configurations %d' % (p, lam, n, ' (sampled)' if nsamp else '', mr, sum(v for k, v in H.items() if k[1] == 'units 2')))
    for kk, v in sorted(H.items()): print('     ', kk, v)

def testR7(p, lam, nsamp=None, seed=8):
    """auditor proposition (run 293): |C| = p-1 (sigma = S - s), eps = 0, L a nonempty
    proper subset of X (or of Y): the only unit is K_0.  All L, all x, y, six assignments
    (n random L per size if given).  L = whole group is reported."""
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    H = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        X = [GX * p + a for a in range(p)]; Y = [GY * p + a for a in range(p)]
        sc = [M.act(s, c) for c in range(1, p)]
        for i in range(p):
            for j in range(p):
                x, y = X[i], Y[j]
                Pp = (mk(s, x), mk(s, y)); K0 = M.bit3((s, x, y))
                base = [mk(u, x) for u in sc] + [mk(u, y) for u in sc]
                for G in (X, Y):
                    for r in range(1, p + 1):
                        Ls = list(itertools.combinations(G, r))
                        if nsamp and len(Ls) > nsamp: Ls = rnd.sample(Ls, nsamp)
                        for L in Ls:
                            got = units(yzw_span(M, base + [mk(s, l) for l in L], Pp))
                            if r < p:
                                assert got == {K0}, ('k = p-1', (GS, GX, GY), i, j, L)
                                H['L proper: units = {K_0}'] += 1
                            else:
                                H['L = whole group: %d units%s' % (len(got), ', K_0 among them' if K0 in got else '')] += 1
                            n += 1
    print('R7: p %d lambda %d: %d configurations%s; sigma = S - s, eps = 0: unit set {K_0} for every nonempty proper L' % (p, lam, n, ' (sampled L)' if nsamp else ''))
    for kk, v in sorted(H.items()): print('     ', kk, v)

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    a = int(sys.argv[4]) if len(sys.argv) > 4 else None
    {'U3': testU3, 'R6': testR6, 'S2': testS2, 'R7': testR7}[T](p, lam, a)
