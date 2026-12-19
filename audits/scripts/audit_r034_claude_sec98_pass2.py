#!/usr/bin/env python3
"""Auditor script, pass 2 of section 98 (R067) of
proofs/R034_GENERALIZATION_CLAUDE_01.md (run 292).  R067 and the auditor
remark of run 30 (l in {x, y}) as ONE exact statement about the set of unit
vectors of the yzw-span, computed jointly over the three groups (no
separation by group, unlike the pass 1 script audit_r034_claude_sec98.py,
with which no code is shared).  Uses the class Model of
audit_r034_claude_sec69_73_pass2.py and prep / yzw_span of
audit_r034_claude_sec74_80_pass2.py.

P' = s(x+y), P = sigma(x+y) + s l + eps x y, sigma = g^d s, d != 0, l in X u Y.
Predicted set of units (classes whose unit vector is in the yzw-span):
   l not in {x, y}:  K_0 = [s x y], and for eps = 0 only
        l = g^d x:   [s, l, g^d y]        l = g^{-2d} x:  [s, l, g^{-d} y]
        l = g^d y:   [s, g^d x, l]        l = g^{-2d} y:  [s, g^{-d} x, l]
   l in {x, y}:      K_0 and [sigma x y]   (eps = 0 or 1)
Predicted dimension of the yzw-span, l not in {x, y}: eps = 1: 2; eps = 0: 3,
or 4 when l is g^d, g^{-d} or g^{-2d} of x or y.
Rows: both units are rows iff l = g^{-2d} x or g^{-2d} y, eps = 0, and lambda
satisfies the harmonic condition of the group assignment (computed from the
line map, not from a list of lambda values).

usage:  ... U p lam [n]    all group assignments, x, y, d, l, eps (or n random
                           configurations per group assignment)
"""
import sys, itertools, random
from collections import Counter
sys.dont_write_bytecode = True
from audit_r034_claude_sec69_73_pass2 import Model
from audit_r034_claude_sec74_80_pass2 import prep, yzw_span, mk

def units(B):
    """unit vectors of the span of an echelon basis: fully reduce, keep weight one"""
    hs = sorted(B)
    R = {}
    for h in hs:                       # increasing leading bit: lower pivots already final
        v = B[h]
        for h2 in hs:
            if h2 < h and v >> h2 & 1: v ^= R[h2]
        R[h] = v
    return {v for v in R.values() if v & (v - 1) == 0}

def line_point(M, vs):
    p = M.p; lam = M.sh[2]
    i = [v % p for v in vs if v // p == 0][0]; j = [v % p for v in vs if v // p == 1][0]; k = [v % p for v in vs if v // p == 2][0]
    return ((j - i) % p, (k - lam * i) % p)

def testU(p, lam, nsamp=None, seed=1):
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    rowset = set(M.rows)
    H = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        conf = [(i, j, d, l, eps) for i in range(p) for j in range(p) for d in range(1, p)
                for l in [GX * p + a for a in range(p)] + [GY * p + a for a in range(p)] for eps in (0, 1)]
        if nsamp: conf = rnd.sample(conf, nsamp)
        for i, j, d, l, eps in conf:
            x, y = GX * p + i, GY * p + j
            sg = M.act(s, d)
            Pp = (mk(s, x), mk(s, y))
            P = [mk(sg, x), mk(sg, y), mk(s, l)] + ([mk(x, y)] if eps else [])
            B = yzw_span(M, P, Pp)
            got = units(B)
            K0 = M.bit3((s, x, y)); pred = {K0}; kind = 'generic'; dim = 2 if eps else 3
            if l in (x, y):
                pred.add(M.bit3((sg, x, y))); kind = 'l in {x,y}'; dim = 2 if eps else 4
            else:
                for a, b, tag in ((x, y, 'x'), (y, x, 'y')):
                    if l == M.act(a, d):
                        kind = 'l = g^d ' + tag
                        if not eps: pred.add(M.bit3((s, l, M.act(b, d)))); dim = 4
                    if l == M.act(a, -2 * d):
                        kind = 'l = g^-2d ' + tag
                        if not eps: pred.add(M.bit3((s, l, M.act(b, -d)))); dim = 4
                    if l == M.act(a, -d):
                        kind = 'l = g^-d ' + tag
                        if not eps: dim = 4
            assert got == pred, ('units', (GS, GX, GY), i, j, d, l, eps, kind)
            assert len(B) == dim, ('dimension', (GS, GX, GY), i, j, d, l, eps, kind, len(B), dim)
            r = len(got & rowset)
            # row prediction from the displacement of the second unit on the line map
            if r == 2: assert kind.startswith('l = g^-2d') and not eps, ('two rows outside the second family', kind, eps)
            if kind.startswith('l = g^-2d') and not eps and K0 in rowset:
                # U is K_0 with X moved by -2d and Y by -d g-steps (or the reverse when l is in Y)
                a, b = (x, y) if kind.endswith('x') else (y, x)
                q = line_point(M, (s, M.act(a, -2 * d), M.act(b, -d)))
                assert (q[0] == q[1]) == (r == 2)
            n += 1
            H[(kind, 'eps %d' % eps, 'units %d' % len(got), 'dim %d' % dim, 'rows %d' % r)] += 1
    tot2 = sum(v for k, v in H.items() if k[-1] == 'rows 2')
    print('U: p %d lambda %d: %d configurations%s; unit set and dimension as predicted in all; configurations with 2 rows: %d' % (p, lam, n, ' (sampled)' if nsamp else '', tot2))
    for kk, v in sorted(H.items()): print('     ', kk, v)

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if T == 'U': testU(p, lam, int(sys.argv[4]) if len(sys.argv) > 4 else None)
