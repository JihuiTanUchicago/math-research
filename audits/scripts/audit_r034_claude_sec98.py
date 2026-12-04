#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, section 98 (R067).
Independent of r444c.py, r445.py, r446.py.  Python 3 standard library only;
imports the helpers of audit_r034_claude_sec74_77.py.

usage: audit_r034_claude_sec98.py p lam [xy]

P' = s(x + y), P = sigma(x + y) + s l + eps x y, sigma = g^d s (d != 0),
s in S, x in X, y in Y (all six assignments of the groups y, z, w), all
positions of x, y, all d, both eps, and
   default : all l in (X u Y) minus {x, y}      (hypothesis of R067)
   'xy'    : l in {x, y}  (outside the hypothesis of R067): checks the auditor's
             remark: the units are exactly K0 and [sigma x y], and at most one is a row
For every configuration (default mode) the script checks, with (u, v) := [s u v]
and the notation of section 98 after exchanging the roles of X and Y when l in Y:
 (1) the yzw-span of each group of generators separately, and the yzw-span of
     ALL generators (elimination with the non-yzw classes as pivots), equal the
     spans written in the proof:
        eps = 1                      : X: <K0, W1>, Y: <K0, W1>, S: <K0>, all: <K0, W1>
        eps = 0, Y-group             : <K0, W1, Z>;  S-group: 0
        eps = 0, X-group, generic l  : <K0, W1>
                          l = g^d x  : <K0, W1, V>
                          l = g^-2d x: <K0, W1, U>
                          l = g^-d x : <K0, W1, V'>
 (2) the unit vectors of the full yzw-span (all 2^dim combinations) are K0, and
     U exactly for eps = 0 and l in {g^d x, g^-2d x}, U = (l, y + c) resp. (l, y - c);
 (3) K0 and U are both rows only if l = g^-2d x and lam in {2, 1/2, -1};
     rows <= 1 for non-harmonic lam, <= 2 always.  It also records whether, for
     harmonic lam, two rows actually occur, and for which group assignments.
"""
import sys, os, itertools
from collections import Counter
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r034_claude_sec74_77 import setup, mk, gen, yzw_span, inspan

def reduce_basis(vs):
    bas = {}
    for v in vs:
        v = set(v)
        while v:
            h = min(v)
            if h in bas: v ^= bas[h]
            else: bas[h] = v; break
    return bas

def same_span(b1, vs):
    """b1: list of (comb, vector) from yzw_span; vs: list of vectors."""
    A = reduce_basis([v for _, v in b1]); B = reduce_basis(vs)
    if len(A) != len(B): return False
    for v in vs:
        v = set(v)
        while v:
            h = min(v)
            if h in A: v ^= A[h]
            else: return False
    return True

def units(b):
    vs = [v for _, v in b]; out = set()
    for m in range(1, 1 << len(vs)):
        acc = set()
        for i, v in enumerate(vs):
            if m >> i & 1: acc ^= v
        if len(acc) == 1: out |= acc
    return out

def main(p, lam, mode):
    sh, var, act, canon, isyzw = setup(p, lam)
    harmonic = lam % p in {2 % p, pow(2, p - 2, p), p - 1}
    rowset = {canon((var(0, 0), var(1, a), var(2, a))) for a in range(p)}
    stat = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0)
        for i in range(p):
            for j in range(p):
                x0, y0 = var(GX, i), var(GY, j)
                Pp = (mk(s, x0), mk(s, y0))
                gens_Pp = {t: gen(canon, t, Pp) for t in range(3 * p)}
                K0 = {canon((s, x0, y0))}
                for d in range(1, p):
                    sg = act(s, d)
                    if mode == 'xy': Ls = [x0, y0]
                    else: Ls = [v for G in (GX, GY) for v in range(G * p, G * p + p) if v not in (x0, y0)]
                    for l in Ls:
                        for eps in (0, 1):
                            P = [mk(sg, x0), mk(sg, y0), mk(s, l)] + ([mk(x0, y0)] if eps else [])
                            G = {}
                            for H in range(3):
                                G[H] = []
                                for t in range(H * p, H * p + p):
                                    v = gen(canon, t, P)
                                    if v: G[H].append((('E', t), v))
                                    if gens_Pp[t]: G[H].append((("E'", t), gens_Pp[t]))
                            bA, basA = yzw_span(G[0] + G[1] + G[2], isyzw)
                            un = units(bA); rows = un & rowset
                            n += 1
                            if mode == 'xy':
                                # auditor remark: span = <K0, A, ...>, units exactly K0 and A = [sigma x y]
                                Acl = {canon((sg, x0, y0))}
                                assert un == K0 | Acl and len(rows) <= 1, ('xy', GS, GX, GY, i, j, d, l, eps)
                                stat[('l in {x,y}', 'eps', eps, 'dim', len(bA), 'units', len(un), 'rows', len(rows))] += 1
                                continue
                            # roles: l in X (else exchange X and Y)
                            if l // p == GX: A, x, B, y = GX, x0, GY, y0
                            else: A, x, B, y = GY, y0, GX, x0
                            X = lambda k: act(x, k * d)        # x + k e
                            Y = lambda k: act(y, k * d)        # y + k c
                            cl = lambda u, v: canon((s, u, v))
                            W1 = {cl(X(-1), Y(-1))} ^ {cl(l, y)}
                            Z = {cl(x, Y(-1))} ^ {cl(X(-1), y)} ^ {cl(l, Y(1))}
                            bS, _ = yzw_span(G[GS], isyzw); bX, _ = yzw_span(G[A], isyzw); bY, _ = yzw_span(G[B], isyzw)
                            U = None
                            if eps:
                                assert same_span(bX, [K0, W1]) and same_span(bY, [K0, W1]) and same_span(bS, [K0]), ('eps=1', GS, GX, GY, i, j, d, l)
                                assert same_span(bA, [K0, W1])
                                kind = 'eps=1'
                            else:
                                assert not bS
                                assert same_span(bY, [K0, W1, Z]), ('Y', GS, GX, GY, i, j, d, l)
                                if l == X(1):
                                    V = {cl(x, Y(-1))} ^ {cl(X(-1), y)}; extra = [V]; U = {cl(l, Y(1))}; kind = 'l=g^d x'
                                elif l == X(-2):
                                    U = {cl(l, Y(-1))}; extra = [U]; kind = 'l=g^-2d x'
                                elif l == X(-1):
                                    Vp = {cl(X(-1), y)}
                                    for t in range(A * p, A * p + p):
                                        if t != x: Vp ^= {canon((sg, t, y))}
                                    extra = [Vp]; kind = 'l=g^-d x'
                                else: extra = []; kind = 'generic'
                                assert same_span(bX, [K0, W1] + extra), ('X', kind, GS, GX, GY, i, j, d, l, len(bX))
                                assert same_span(bA, [K0, W1, Z] + extra), ('all', kind)
                            pred = set(K0) | (U if U else set())
                            assert un == pred, ('units', kind, GS, GX, GY, i, j, d, l, eps, len(un))
                            assert len(rows) <= (2 if harmonic else 1), ('rows', kind, len(rows))
                            if len(rows) == 2:
                                assert kind == 'l=g^-2d x' and harmonic
                                stat[('two rows', 'S,X,Y =', 'yzw'[GS] + 'yzw'[A] + 'yzw'[B])] += 1
                            stat[(kind, 'dim', len(bA), 'units', len(un), 'rows', len(rows))] += 1
    print('p %d lambda %d (%sharmonic), mode %s: %d configurations; all assertions hold' % (p, lam, '' if harmonic else 'non-', mode or 'R067', n))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else '')
