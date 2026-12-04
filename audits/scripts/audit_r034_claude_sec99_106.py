#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 99 to 106
(R068, R069, R070, R071).  Independent of r447.py to r452b.py.  Python 3 standard
library only; imports the helpers of audit_r034_claude_sec74_77.py.

usage: audit_r034_claude_sec99_106.py T p lam [GS [imax]]   R071 (and R069 through the units);
          imax: only the positions 0 .. imax-1 of x (all positions of y)
       audit_r034_claude_sec99_106.py X p lam        R068 (X-group support lemma)
       audit_r034_claude_sec99_106.py S p lam        R069, R070 (S-group)

Setting: P' = s(x + y), P = sigma(x + y) + s L + eps x y, sigma = g^d s, d != 0.

Test T.  s in group GS (all three, or the one given), X < Y the other two groups
(the exchange of X and Y is a symmetry of the statement), all x, y, d, both eps,
ALL 2-subsets L of X u Y (x and y included).  For every configuration: the
yzw-span of all generators, its unit vectors (membership test for every class)
and the unit rows.
  x, y not in L (hypothesis of the proof of R071): asserts that the units are
     K0 and exactly the unit of the four families of the statement, and the
     row bound (1 non-harmonic, 2 harmonic); records where two rows occur.
  x or y in L (not covered by the proof): statistics only (units, rows).
Test X.  All L_X of size 1, 2, 3 in X (x allowed), L_Y = empty: formal kernel of
the X^2 S part of the X-group generators; supp(gamma) minus {x} against T*, and
the formula for alpha.  Reports separately x not in L_X (must hold under the
hypothesis of R068) and x in L_X.
Test S.  eps = 1, all K_X, K_Y subsets of {0..p-1} of size <= 2 (0 = x resp. y
in L): formal kernel of the S-group; R070 (a), (b); the set of t with delta_t a
solution (R069 for K_X = K_Y = {k}).
"""
import sys, os, itertools
from collections import Counter
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r034_claude_sec74_77 import setup, mk, gen, yzw_span, inspan

def kernel(cols):
    piv = {}; ker = []
    for lab, v in cols:
        v = set(v); c = {lab}
        while v:
            h = min(v)
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); break
        if not v: ker.append(c)
    return ker

def makeP(s, sg, x, y, L, eps):
    P = set()
    for m in [mk(sg, x), mk(sg, y)] + [mk(s, l) for l in L] + ([mk(x, y)] if eps else []):
        P ^= {m}
    return tuple(P)

def group_gens(canon, p, H, P, Pp):
    out = []
    for t in range(H * p, H * p + p):
        v = gen(canon, t, P)
        if v: out.append((('E', t), v))
        v = gen(canon, t, Pp)
        if v: out.append((("E'", t), v))
    return out

def testT(p, lam, GSs, imax=None):
    sh, var, act, canon, isyzw = setup(p, lam)
    harmonic = lam % p in {2 % p, pow(2, p - 2, p), p - 1}
    rowset = {canon((var(0, 0), var(1, a), var(2, a))) for a in range(p)}
    half = pow(2, p - 2, p)
    stat = Counter(); n = 0
    for GS in GSs:
        GX, GY = [G for G in range(3) if G != GS]
        s = var(GS, 0)
        V = list(range(GX * p, GX * p + p)) + list(range(GY * p, GY * p + p))
        for i in range(p if imax is None else imax):
            for j in range(p):
                x, y = var(GX, i), var(GY, j)
                Pp = (mk(s, x), mk(s, y))
                K0 = canon((s, x, y))
                for d in range(1, p):
                    sg = act(s, d)
                    kh = (-d * half) % p          # k = -d/2
                    fam = {
                        (0, frozenset((act(x, -d), act(x, -2 * d)))): canon((s, act(x, -2 * d), act(y, -d))),
                        (0, frozenset((act(y, -d), act(y, -2 * d)))): canon((s, act(x, -d), act(y, -2 * d))),
                        (1, frozenset((act(x, d), act(y, d)))): canon((sg, x, y)),
                        (1, frozenset((act(x, kh), act(y, kh)))): canon((act(s, -kh), x, y)),
                    }
                    assert len(fam) == 4
                    for L in itertools.combinations(V, 2):
                        for eps in (0, 1):
                            P = makeP(s, sg, x, y, L, eps)
                            G = []
                            for H in range(3): G += group_gens(canon, p, H, P, Pp)
                            bA, basA = yzw_span(G, isyzw)
                            coords = set()
                            for _, v in bA: coords |= v
                            un = {h for h in coords if inspan({h}, basA)}
                            rows = un & rowset
                            n += 1
                            nxy = len({x, y} & set(L))
                            if nxy == 0:
                                pred = {K0}
                                f = fam.get((eps, frozenset(L)))
                                if f is not None: pred.add(f)
                                assert un == pred, ('units', GS, i, j, d, L, eps, len(un))
                                assert len(rows) <= (2 if harmonic else 1), ('rows', GS, i, j, d, L, eps)
                                if len(rows) == 2:
                                    assert eps == 0
                                    stat[('x,y not in L: two rows, S =', 'yzw'[GS])] += 1
                                stat[('x,y not in L', 'eps', eps, 'units', len(un), 'rows', len(rows))] += 1
                            else:
                                stat[('|L & {x,y}| =', nxy, 'eps', eps, 'units', len(un), 'rows', len(rows))] += 1
                                if len(rows) > (2 if harmonic else 1):
                                    stat[('ROW BOUND VIOLATED', nxy, eps)] += 1
                                    if stat[('ROW BOUND VIOLATED', nxy, eps)] <= 3:
                                        print('  violation:', 'S=' + 'yzw'[GS], 'x', i, 'y', j, 'd', d, 'L', L, 'eps', eps, 'rows', len(rows), flush=True)
    print('T: p %d lambda %d (%sharmonic), GS %s, x positions %s: %d configurations; assertions for x, y not in L hold' % (p, lam, '' if harmonic else 'non-', GSs, 'all' if imax is None else '< %d' % imax, n))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

def testX(p, lam):
    sh, var, act, canon, isyzw = setup(p, lam)
    stat = Counter(); shown = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0); y = var(GY, 1)
        for i in range(p):
            x = var(GX, i); Pp = (mk(s, x), mk(s, y))
            for d in range(1, p):
                sg = act(s, d); xm, xp = act(x, -d), act(x, d)
                for size in (1, 2, 3):
                    for LX in itertools.combinations(range(GX * p, GX * p + p), size):
                        P = makeP(s, sg, x, y, LX, 0)
                        cols = [(lab, {h for h in v if not isyzw[h]}) for lab, v in group_gens(canon, p, GX, P, Pp)]
                        ker = kernel(cols)
                        supp = set()
                        for c in ker: supp |= {t for nm, t in c if nm == 'E'}
                        S = set(LX)
                        Tstar = ({xm} | S) & ({xp} | {act(l, d) for l in S})
                        hyp = size >= 2 or LX[0] != xm
                        ok = (supp - {x}) <= Tstar
                        okal = True
                        for c in ker:
                            gm = {t for nm, t in c if nm == 'E'}; al = {t for nm, t in c if nm == "E'"} - {x}
                            pr = set()
                            if x in gm: pr ^= S - {x}
                            if xp in gm: pr ^= {xm}
                            if al != pr: okal = False
                        key = ('x in L_X' if x in S else 'x not in L_X', 'hypothesis' if hyp else 'L_X = {x-e}', 'size', size)
                        stat[key + ('support in T*', ok)] += 1
                        stat[key + ('alpha formula', okal)] += 1
                        if x not in S and hyp: assert ok and okal, (GS, GX, i, d, LX)
                        if x in S and not ok and shown < 3:
                            shown += 1
                            print('  counterexample with x in L_X: S,X =', 'yzw'[GS] + 'yzw'[GX], 'x index', i, 'd', d, 'L_X indices', [l % p for l in LX],
                                  'supp gamma minus x:', sorted(t % p for t in supp - {x}), 'T*:', sorted(t % p for t in Tstar))
    print('X: p %d lambda %d' % (p, lam))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

def testS(p, lam):
    sh, var, act, canon, isyzw = setup(p, lam)
    stat = Counter(); shown = 0
    Ks = [()] + [(k,) for k in range(p)] + list(itertools.combinations(range(p), 2))
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0); x = var(GX, 2); y = var(GY, 3); Pp = (mk(s, x), mk(s, y))
        idx = {act(s, j): j for j in range(p)}
        for d in range(1, p):
            sg = act(s, d)
            for KX0 in Ks:
                for KY0 in Ks:
                    L = [act(x, k) for k in KX0] + [act(y, k) for k in KY0]
                    P = makeP(s, sg, x, y, L, 1)
                    cols = [(lab, {h for h in v if not isyzw[h]}) for lab, v in group_gens(canon, p, GS, P, Pp)]
                    ker = kernel(cols)
                    gam = [frozenset(idx[t] for nm, t in c if nm == 'E') for c in ker]
                    supp = set().union(*gam) if gam else set()
                    xy = (0 in KX0) or (0 in KY0)
                    KX = set(KX0) - {0}; KY = set(KY0) - {0}       # definition of section 105
                    a_ok = not (supp & (KX ^ KY))
                    coupled = ((-d) % p in KX | KY)
                    b_ok = supp <= {0, d} | {(-k) % p for k in KX & KY}
                    tag = 'x or y in L' if xy else 'x, y not in L'
                    stat[(tag, '(a)', a_ok)] += 1
                    if not coupled: stat[(tag, '(b) uncoupled', b_ok)] += 1
                    if not xy: assert a_ok and (coupled or b_ok), (GS, GX, GY, d, KX0, KY0)
                    elif not (a_ok and (coupled or b_ok)) and shown < 3:
                        shown += 1
                        print('  counterexample with x or y in L: S,X,Y =', 'yzw'[GS] + 'yzw'[GX] + 'yzw'[GY], 'd', d, 'K_X', KX0, 'K_Y', KY0, 'supp gamma', sorted(supp))
                    # singletons: delta_t in the projection of the kernel to gamma
                    bas = {}
                    for g_ in gam:
                        v = set(g_)
                        while v:
                            h = min(v)
                            if h in bas: v ^= bas[h]
                            else: bas[h] = v; break
                    def insp(v):
                        v = set(v)
                        while v:
                            h = min(v)
                            if h in bas: v ^= bas[h]
                            else: return False
                        return True
                    sing = {t for t in range(p) if insp({t})}
                    if not xy and len(KX0) == 1 and KX0 == KY0:
                        k = KX0[0]; pred = {0}
                        if k == d: pred.add(d)
                        if (2 * k + d) % p == 0: pred.add((-k) % p)
                        assert sing == pred, ('R069', d, k, sing)
                        stat[('R069 K_X = K_Y = {k}: singletons as stated', len(sing))] += 1
                    if not xy and len(L) == 2:
                        # R071, eps = 1: delta_t (t != 0) a solution only in the two families
                        pred = {0}
                        if KX0 == KY0 == (d,): pred.add(d)
                        if len(KX0) == 1 and KX0 == KY0 and (2 * KX0[0] + d) % p == 0: pred.add((-KX0[0]) % p)
                        assert sing == pred, ('R071 eps=1', d, KX0, KY0, sing)
                        stat[('|L| = 2: singletons as in R071', len(sing))] += 1
    print('S: p %d lambda %d' % (p, lam))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

if __name__ == '__main__':
    mode, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if mode == 'T': testT(p, lam, [int(sys.argv[4])] if len(sys.argv) > 4 else [0, 1, 2], int(sys.argv[5]) if len(sys.argv) > 5 else None)
    elif mode == 'X': testX(p, lam)
    else: testS(p, lam)
