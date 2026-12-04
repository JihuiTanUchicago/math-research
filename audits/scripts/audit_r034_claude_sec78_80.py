#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 78 to 80
(R066: P' = s(x+y), P = sL + eps xy).  Independent of r433.py, r434.py.
Python 3 standard library only.  Imports the helpers of
audit_r034_claude_sec74_77.py (same directory).

usage: audit_r034_claude_sec78_80.py X p lam          exhaustive over L (p = 5; x at index 0 or 1,
                                                       which is all positions up to the scaling i -> u i)
       audit_r034_claude_sec78_80.py S p lam n [seed]  n random (L, eps), |L| <= 6

L ranges over ALL subsets of the 2p variables of the groups of x and y,
INCLUDING x and y themselves (the text of section 79 excludes them, the
statement of R066 does not).  Checks, per configuration:
  rows <= 2 (R066);
  eps = 0, x, y not in L, L_X and L_Y nonempty: yzw-span of all generators
     = <K_0, Y_1, Y_2> (section 79);
  eps = 0, x, y not in L, L_Y empty: span = K_0 + copies of B on the lines l(sl);
     dimension p + 1 (minus overlaps: checked as  K_0 not in the line part);
  eps = 1: every unit vector of the span is a point of l(xy), or the vector
     Y_1 when it has weight one; in particular rows <= 1 when x, y not in L
     and |L| != 1 (auditor remark 2).
Prints the histogram of rows by case.
"""
import sys, itertools, random, os
from collections import Counter
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r034_claude_sec74_77 import setup, mk, gen, yzw_span, inspan

def check(p, var, act, canon, isyzw, GS, GX, GY, s, x, y, L, eps, stat):
    Pp = (mk(s, x), mk(s, y)); K0 = {canon((s, x, y))}
    P = tuple(mk(s, l) for l in L) + ((mk(x, y),) if eps else ())
    if not P: return
    G = []
    for t in range(3 * p):
        for nm, Q in (('E', P), ("E'", Pp)):
            v = gen(canon, t, Q)
            if v: G.append(((nm, t), v))
    b, bas = yzw_span(G, isyzw)
    rows = [a for a in range(p) if inspan({canon((var(0, 0), var(1, a), var(2, a)))}, bas)]
    LX = [l for l in L if l // p == GX]; LY = [l for l in L if l // p == GY]
    special = (x in L) + (y in L)
    assert len(rows) <= 2, ('R066 violated', L, eps)
    case = ('eps', eps, 'x or y in L' if special == 1 else 'x and y in L' if special == 2 else
            '|L|=1' if len(L) == 1 else 'L empty' if not L else 'LX, LY nonempty' if LX and LY else 'one of LX, LY empty')
    stat[case + ('rows', len(rows))] += 1
    Y1 = set()
    for l in LX:
        if l != x: Y1 ^= {canon((y, s, l))}
    for l in LY:
        if l != y: Y1 ^= {canon((x, s, l))}
    if special == 0 and not eps:
        if LX and LY:
            Y2 = set()
            for l in LX:
                for l2 in LY: Y2 ^= {canon((s, l, l2))}
            assert len(b) == 3 and inspan(K0, bas) and inspan(Y1, bas) and inspan(Y2, bas)
        else:
            M, Gr = (LX, GY) if LX else (LY, GX)
            assert len(b) == p + 1 and inspan(K0, bas)
            for t in range(Gr * p, Gr * p + p):
                v = set()
                for l in M: v ^= {canon((t, s, l))}
                assert inspan(v, bas)
    if eps:
        # the span is contained in <Y_1> + points of l(xy); units = rows already bounded; check containment
        line = {canon((act(s, c), x, y)) for c in range(p)}
        for comb, v in b:
            w = set(v) - line
            assert not w or w == Y1, ('eps = 1 structure', L)
        if special == 0 and len(L) != 1: assert len(rows) <= 1

def testX(p, lam):
    sh, var, act, canon, isyzw = setup(p, lam); stat = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0); V = [var(G, k) for G in (GX, GY) for k in range(p)]
        for i in (0, 1):
            for j in range(p):
                x, y = var(GX, i), var(GY, j)
                for mask in range(1 << (2 * p)):
                    L = [V[k] for k in range(2 * p) if mask >> k & 1]
                    for eps in (0, 1):
                        check(p, var, act, canon, isyzw, GS, GX, GY, s, x, y, L, eps, stat); n += 1
    print('X: p %d lambda %d: %d configurations, all assertions hold' % (p, lam, n))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

def testS(p, lam, n, seed):
    sh, var, act, canon, isyzw = setup(p, lam); stat = Counter(); rnd = random.Random(seed)
    for _ in range(n):
        GS, GX, GY = rnd.sample(range(3), 3)
        s, x, y = var(GS, 0), var(GX, rnd.randrange(p)), var(GY, rnd.randrange(p))
        V = [var(G, k) for G in (GX, GY) for k in range(p)]
        L = rnd.sample(V, rnd.randint(0, 6))
        r = rnd.random()
        if r < .2 and x not in L: L.append(x)
        elif r < .4 and y not in L: L.append(y)
        check(p, var, act, canon, isyzw, GS, GX, GY, s, x, y, L, rnd.randint(0, 1), stat)
    print('S: p %d lambda %d: %d random configurations, all assertions hold' % (p, lam, n))
    for k, v in sorted(stat.items(), key=str): print('     ', k, v)

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if T == 'X': testX(p, lam)
    if T == 'S': testS(p, lam, int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 1)
