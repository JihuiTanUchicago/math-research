#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 85 to 91:
re-computation of the rows covered by the displayed pairs of orbit products
(rows = classes [y_0 z_a w_a] in the yzw-part of the span of all generators
Tr(t P'_i), Tr(t P_i)).  Independent of r436.py to r442.py.  No argument."""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r034_claude_sec74_77 import setup, mk, gen, yzw_span, inspan

def rows(p, lam, prods):
    sh, var, act, canon, isyzw = setup(p, lam)
    V = lambda m: tuple(mk(var('yzw'.index(a[0]), a[1]), var('yzw'.index(b[0]), b[1])) for a, b in m)
    G = []
    for k, (Pp, P) in enumerate(prods):
        for t in range(3 * p):
            for nm, Q in (('E', V(P)), ("E'", V(Pp))):
                v = gen(canon, t, Q)
                if v: G.append(((k, nm, t), v))
    b, bas = yzw_span(G, isyzw)
    return [a for a in range(p) if inspan({canon((var(0, 0), var(1, a), var(2, a)))}, bas)]

y = lambda i: ('y', i); z = lambda i: ('z', i); w = lambda i: ('w', i)
cases = [
 ('sec 85, p=13 lam=3', 13, 3, [([(y(10), w(4))], [(y(10), z(0)), (y(10), z(3))]), ([(z(12), w(7))], [(y(6), w(7)), (z(12), w(8))])], [0, 1, 2, 3, 6, 8]),
 ('sec 85, p=13 lam=5', 13, 5, [([(y(9), z(12))], [(y(8), z(12)), (y(9), z(12)), (y(9), w(8))]), ([(y(2), w(9))], [(z(7), w(9)), (z(10), w(9))])], [0, 2, 3, 4, 7, 12]),
 ('sec 85, p=13 lam=8', 13, 8, [([(y(5), z(3))], [(z(3), w(1)), (z(3), w(2))]), ([(y(4), w(1))], [(y(4), z(3)), (y(11), w(1))])], [4, 5, 7, 8, 11, 12]),
 ('sec 89, p=7 lam=3', 7, 3, [([(z(3), w(4))], [(y(1), w(4)), (z(3), w(1))]), ([(y(5), w(4))], [(y(5), w(6)), (y(6), w(4))])], [0, 1, 3, 4, 5, 6]),
 ('sec 89, p=13 lam=3', 13, 3, [([(z(1), w(7))], [(y(5), w(7)), (z(1), w(8))]), ([(y(4), w(2))], [(y(4), w(5)), (y(4), w(8))])], [3, 4, 5, 6, 9, 11]),
 ('sec 86, single product', 13, 3, [([(y(0), z(4))], [(y(0), z(6)), (y(0), w(6))])], [4, 6]),
 ('sec 87, four products', 11, 3, [([(z(7), w(8))], [(y(1), w(8))]), ([(y(0), w(6))], [(y(0), w(10)), (y(3), w(6))]),
     ([(z(5), w(8))], [(y(9), z(5)), (z(1), w(8)), (z(5), w(8))]), ([(y(2), z(4))], [(y(2), w(10)), (y(4), z(4)), (z(4), w(5))])], list(range(11))),
 ('sec 91, p=11 lam=3 (a)', 11, 3, [([(z(0), w(8))], [(y(5), w(8)), (z(0), w(2))]), ([(y(0), w(0))], [(y(0), w(1)), (y(0), w(5))])], [0, 1, 4, 5, 7, 10]),
 ('sec 91, p=11 lam=3 (b)', 11, 3, [([(z(0), w(6))], [(y(1), w(6)), (z(0), w(7))]), ([(y(0), w(0))], [(y(0), w(1)), (y(0), w(9))])], [0, 1, 2, 3, 8, 9]),
]
ok = True
for name, p, lam, prods, claim in cases:
    r = rows(p, lam, prods); sep = [rows(p, lam, [q]) for q in prods]
    print('%-24s rows %s  claimed %s  %s   separately %s' % (name, r, claim, 'OK' if r == claim else 'DIFFERENT', sep))
    ok &= r == claim
print('all claimed row sets reproduced' if ok else 'MISMATCH')
