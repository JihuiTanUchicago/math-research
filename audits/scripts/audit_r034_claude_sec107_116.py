#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 107 to 116
(R072, R073, R074, R075, R076; data of 108, 109, 112).  Independent of r453.py
to r462.py.  Python 3 standard library only; imports the helpers of
audit_r034_claude_sec74_77.py and audit_r034_claude_sec99_106.py.

usage: ... N p lam                 R072: singletons of the X-group, all L_X of size <= 3 (x allowed)
       ... C pmax                  R075/R076 lemma, pure combinatorics, all C, 2 <= k <= p-1
       ... Y p lam                 R075/R076: formal kernel of the Y-group, all C (p <= 7) : beta on {y} only
       ... K p lam [ny]            R074/R076: units of the full span, |sigma| = k >= 2, L in X
                                   (x allowed), sizes 1, 2; eps = 0 all k, eps = 1 with |L| = 1, k = 2
       ... M p lam size imax [GS]  |sigma| = 1, all L of the given size in X u Y (x, y allowed):
                                   units and rows, split by |L & {x, y}|
       ... D p lam size imax       |sigma| = 2, all L of the given size (x, y allowed): units and rows
"""
import sys, os, itertools
from collections import Counter
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r034_claude_sec74_77 import setup, mk, gen, yzw_span, inspan
from audit_r034_claude_sec99_106 import kernel, group_gens

def makeP(s, sigs, x, y, L, eps):
    P = set()
    for sg in sigs: P ^= {mk(sg, x)}; P ^= {mk(sg, y)}
    for l in L: P ^= {mk(s, l)}
    if eps: P ^= {mk(x, y)}
    return tuple(P)

def units(canon, isyzw, p, P, Pp):
    G = []
    for H in range(3): G += group_gens(canon, p, H, P, Pp)
    bA, bas = yzw_span(G, isyzw)
    coords = set()
    for _, v in bA: coords |= v
    return {h for h in coords if inspan({h}, bas)}, len(bA)

def testN(p, lam):
    sh, var, act, canon, isyzw = setup(p, lam); stat = Counter(); shown = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0); y = var(GY, 1)
        for i in range(p):
            x = var(GX, i); Pp = (mk(s, x), mk(s, y))
            for d in range(1, p):
                sg = act(s, d); xm, xm2, xp = act(x, -d), act(x, -2 * d), act(x, d)
                for size in (0, 1, 2, 3):
                    for LX in itertools.combinations(range(GX * p, GX * p + p), size):
                        P = makeP(s, [sg], x, y, LX, 0)
                        cols = [(lab, {h for h in v if not isyzw[h]}) for lab, v in group_gens(canon, p, GX, P, Pp)]
                        ker = kernel(cols)
                        # singletons: t != x such that some kernel vector has gamma = delta_t (gamma_x = 0)
                        bas = {}
                        for c in ker:
                            v = {t for nm, t in c if nm == 'E'}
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
                        sing = {t for t in range(GX * p, GX * p + p) if t != x and insp({t})}
                        S = frozenset(LX); pred = set()
                        if S in (frozenset({xm2}), frozenset({xm, xm2})): pred.add(xm)
                        if S in (frozenset(), frozenset({xp})): pred.add(xp)
                        S2 = S - {x}; pred2 = set()          # auditor: statement with L_X minus {x}
                        if S2 in (frozenset({xm2}), frozenset({xm, xm2})): pred2.add(xm)
                        if S2 in (frozenset(), frozenset({xp})): pred2.add(xp)
                        tag = 'x in L_X' if x in S else 'x not in L_X'
                        stat[(tag, 'lemma as stated', sing == pred)] += 1
                        stat[(tag, 'lemma with L_X minus {x}', sing == pred2)] += 1
                        if x not in S: assert sing == pred, (GS, GX, i, d, LX)
                        assert sing == pred2, (GS, GX, i, d, LX)
                        if x in S and sing != pred and shown < 2:
                            shown += 1
                            print('  counterexample (x in L_X): x index', i, 'd', d, 'L_X', [l % p for l in LX], 'singletons', sorted(t % p for t in sing))
    print('N: p %d lambda %d' % (p, lam))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

def solutionsC(p, C):
    Cp = set(C) | {0}
    T = [t for t in range(1, p) if all((c - t) % p in Cp for c in C)]
    sols = []
    for r in range(len(T) + 1):
        for B in itertools.combinations(T, r):
            Bs = set(B)
            if all((((ci - cj) % p in Bs) == ((cj - ci) % p in Bs)) for ci in C for cj in C if ci != cj):
                sols.append(Bs)
    return T, sols

def testC(pmax):
    for p in (5, 7, 11, 13, 17):
        if p > pmax: break
        for k in range(2, p):
            n = 0; maxT = 0; bad = 0
            for C in itertools.combinations(range(1, p), k):
                T, sols = solutionsC(p, C); n += 1; maxT = max(maxT, len(T))
                if len(sols) > 1: bad += 1
            if k <= p - 2: assert bad == 0, (p, k)
            print('C: p %2d k %2d: %6d sets C, max |T| = %d, sets with a nonempty solution B\': %d' % (p, k, n, maxT, bad))

def testY(p, lam):
    sh, var, act, canon, isyzw = setup(p, lam); stat = Counter()
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0); x = var(GX, 1); y = var(GY, 2); Pp = (mk(s, x), mk(s, y))
        for k in range(2, p):
            for C in itertools.combinations(range(1, p), k):
                for L in ((act(x, 1),), (x, act(x, 3))):
                    P = makeP(s, [act(s, c) for c in C], x, y, L, 0)
                    cols = [(lab, {h for h in v if not isyzw[h]}) for lab, v in group_gens(canon, p, GY, P, Pp)]
                    ker = kernel(cols); supp = set()
                    for c in ker: supp |= {(nm, t) for nm, t in c}
                    ok = supp <= {('E', y), ("E'", y)}
                    stat[('k', k, 'Y-kernel supported on y', ok)] += 1
                    if k <= p - 2: assert ok, (GS, GX, C)
    print('Y: p %d lambda %d' % (p, lam))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

def testK(p, lam, ny):
    sh, var, act, canon, isyzw = setup(p, lam); stat = Counter()
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0)
        for i in range(p):
            for j in range(ny):
                x, y = var(GX, i), var(GY, j); Pp = (mk(s, x), mk(s, y)); K0 = canon((s, x, y))
                for k in range(2, p):
                    for C in itertools.combinations(range(1, p), k):
                        sigs = [act(s, c) for c in C]
                        for size in (1, 2):
                            for L in itertools.combinations(range(GX * p, GX * p + p), size):
                                for eps in ((0, 1) if (size == 1 and k == 2) else (0,)):
                                    un, dim = units(canon, isyzw, p, makeP(s, sigs, x, y, L, eps), Pp)
                                    tag = ('k<=p-2' if k <= p - 2 else 'k=p-1', 'eps', eps, 'x in L' if x in L else 'x not in L')
                                    stat[tag + ('units == {K0}', un == {K0})] += 1
                                    if k <= p - 2: assert un == {K0}, (GS, GX, i, j, C, L, eps)
                                    if eps == 1: assert dim == 2
    print('K: p %d lambda %d, y positions < %d' % (p, lam, ny))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

def testMD(p, lam, size, imax, nsig, GSs):
    sh, var, act, canon, isyzw = setup(p, lam); stat = Counter(); shown = Counter()
    rowset = {canon((var(0, 0), var(1, a), var(2, a))) for a in range(p)}
    for GS in GSs:
        GX, GY = [G for G in range(3) if G != GS]
        s = var(GS, 0)
        V = list(range(GX * p, GX * p + p)) + list(range(GY * p, GY * p + p))
        for i in range(imax):
            for j in range(p):
                x, y = var(GX, i), var(GY, j); Pp = (mk(s, x), mk(s, y))
                for C in itertools.combinations(range(1, p), nsig):
                    sigs = [act(s, c) for c in C]
                    for L in itertools.combinations(V, size):
                        nxy = len({x, y} & set(L))
                        for eps in (0, 1):
                            un, dim = units(canon, isyzw, p, makeP(s, sigs, x, y, L, eps), Pp)
                            r = len(un & rowset)
                            stat[('|L & {x,y}| =', nxy, 'units', len(un), 'rows', r)] += 1
                            if r >= 2 and shown[nxy] < 2:
                                shown[nxy] += 1
                                print('  two rows: S=%s X=%s x %d y %d shifts %s L %s eps %d' % ('yzw'[GS], 'yzw'[GX], i, j, C,
                                      [('X' if l // p == GX else 'Y', l % p) for l in L], eps), flush=True)
    print('%s: p %d lambda %d, |sigma| = %d, |L| = %d, x positions < %d, GS %s' % ('M' if nsig == 1 else 'D', p, lam, nsig, size, imax, GSs))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

if __name__ == '__main__':
    m = sys.argv[1]; a = [int(v) for v in sys.argv[2:]]
    if m == 'N': testN(*a)
    elif m == 'C': testC(*a)
    elif m == 'Y': testY(*a)
    elif m == 'K': testK(a[0], a[1], a[2] if len(a) > 2 else a[0])
    elif m == 'M': testMD(a[0], a[1], a[2], a[3], 1, [a[4]] if len(a) > 4 else [0, 1, 2])
    elif m == 'D': testMD(a[0], a[1], a[2], a[3], 2, [0, 1, 2])
