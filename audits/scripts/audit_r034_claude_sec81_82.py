#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 81, 82
(mixed normal form P = sigma(x+y) + sL, eps = 0: the Y^2 S equations and the
finite-support lemma).  Python 3 standard library only; imports the helpers
of audit_r034_claude_sec74_77.py.

usage: audit_r034_claude_sec81_82.py p lam n [seed]

For n random (C, L) (1 <= |C| <= 3, |L| <= 5, x, y allowed in L; half of
the samples are forced to have a coupled shift, y_0 - c in L_Y) it
computes the FORMAL kernel of the map
   (alpha_t, beta_t)_{t in Y}  ->  non-yzw part of sum alpha_t E'_t + beta_t E_t
(all formal combinations, including those with zero yzw-part) and checks
 (1) every kernel basis vector satisfies the displayed equation of
     section 81 for all c in C, d != 0;
 (2) if some c in C is uncoupled, the beta-support of every basis vector
     lies in {y_0} + ({0} u {d : c - d in C} u {c} u (L_Y - y_0 + c)) for
     each uncoupled c (Lemma of section 82), and has size <= |C| + |L_Y| + 2;
 (3) rows covered by all generators (statistics only).
"""
import sys, random, os
from collections import Counter
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r034_claude_sec74_77 import setup, mk, gen, yzw_span, inspan

def kernel(cols):
    """cols: list of (label, set of coordinates).  Basis of formal F2-dependencies, as sets of labels."""
    piv = {}; ker = []
    for lab, v in cols:
        v = set(v); c = {lab}
        while v:
            h = min(v)
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); break
        if not v: ker.append(c)
    return ker

def main(p, lam, n, seed):
    sh, var, act, canon, isyzw = setup(p, lam); rnd = random.Random(seed)
    stat = Counter()
    for it in range(n):
        GS, GX, GY = rnd.sample(range(3), 3)
        s, x, y = var(GS, 0), var(GX, rnd.randrange(p)), var(GY, rnd.randrange(p))
        inv = pow(sh[GY], p - 2, p); y0 = (y % p) * inv % p        # Y-index in g-steps
        yv = lambda i: var(GY, i * sh[GY])                           # variable of Y at step-index i
        C = rnd.sample(range(1, p), rnd.randint(1, 3))
        V = [var(G, k) for G in (GX, GY) for k in range(p)]
        L = set(rnd.sample(V, rnd.randint(0, 5)))
        if it % 2: L.add(yv(y0 - rnd.choice(C)))
        if not L: continue
        Pp = (mk(s, x), mk(s, y))
        P = set()
        for c in C: P ^= {mk(act(s, c), x), mk(act(s, c), y)}
        for l in L: P ^= {mk(s, l)}
        P = tuple(P)
        LY = {(l % p) * inv % p for l in L if l // p == GY}
        cols = []
        for i in range(p):
            t = yv(i)
            for nm, Q in (('a', Pp), ('b', P)):
                v = {h for h in gen(canon, t, Q) if not isyzw[h]}
                cols.append(((nm, i), v))
        ker = kernel(cols)
        unc = [c for c in C if (y0 - c) % p not in LY]
        Cs = set(C)
        for k in ker:
            al = lambda i: ('a', i % p) in k
            be = lambda i: ('b', i % p) in k
            for c in C:
                for d in range(1, p):
                    t = y0 + d
                    rhs = (((c - d) % p in Cs) and be(y0 - d)) ^ ((d == c) and al(y0 - c)) ^ \
                          (((y0 - c) % p in LY) and be(t - c)) ^ (((t - c) % p in LY) and be(y0 - c))
                    assert be(t) == rhs, ('equation of section 81', C, sorted(LY), y0, c, d)
            B = {i for nm, i in k if nm == 'b'}
            for c in unc:
                allowed = {y0 % p, (y0 + c) % p} | {(y0 + d) % p for d in range(1, p) if (c - d) % p in Cs} | {(l + c) % p for l in LY}
                assert B <= allowed, ('lemma of section 82', C, sorted(LY), y0, c, sorted(B))
                assert len(allowed) <= len(C) + len(LY) + 2
        G = []
        for t in range(3 * p):
            for nm, Q in (('E', P), ("E'", Pp)):
                v = gen(canon, t, Q)
                if v: G.append(((nm, t), v))
        b, bas = yzw_span(G, isyzw)
        rows = sum(inspan({canon((var(0, 0), var(1, a), var(2, a)))}, bas) for a in range(p))
        stat[('some shift uncoupled' if unc else 'all shifts coupled', 'rows', rows)] += 1
    print('p %d lambda %d: %d samples; equation of section 81 and lemma of section 82 hold on the formal kernel' % (p, lam, n))
    for k, v in sorted(stat.items()): print('     ', k, v)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 1)
