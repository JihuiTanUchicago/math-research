#!/usr/bin/env python3
"""Audit run 349 (row 26c-5za, pass 2): the exact minimum circuit size of SAT_10 under encodeCNF is 11.

Round 1112 left n = 10 open; audit run 60 proved 'minimum is 10 or 11' (9 essential bits, Markov decrease 2,
an 11-gate formula).  Closing argument (by hand, see audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md, run 349): a circuit
of size 10 would have exactly 8 binary gates and 2 NOT gates; 8 binary gates on 9 essential variables force
fan-out one everywhere (16 input slots = 9 variables + 7 non-output binary gates), i.e. a read-once formula,
which is unate in every variable; SAT_10 is not unate in x2.
This script checks the facts the argument uses, from the decoder of audit_r1109_r1113_thrdeg_sat.py
(written by audit run 60 from the description of the encoding): essential bits, Markov decrease, the
11-gate formula, non-unateness in x2, and (as a sanity check of the read-once step) that every read-once
formula over AND, OR with negations on 3 variables is unate while the multiplexer is not.
Usage: python3 audit_routeB_r1112_sat10_min_pass2.py   (run from audits/scripts)
"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_r1109_r1113_thrdeg_sat import decode, sat

n = 10
tt = {x: int((lambda c: c is not None and sat(c))(decode(x))) for x in itertools.product((0, 1), repeat=n)}
g = lambda x: x[0] & x[4] & x[7] & ((x[2] & x[5]) | ((1 - x[2]) & x[3])) & (1 - (x[6] | x[8] | x[9]))
assert all(g(x) == tt[x] for x in tt)
flip = lambda x, i: x[:i] + (1 - x[i],) + x[i + 1:]
ess = [i for i in range(n) if any(tt[x] != tt[flip(x, i)] for x in tt)]
up = {i: any(x[i] == 0 and tt[x] < tt[flip(x, i)] for x in tt) for i in range(n)}
down = {i: any(x[i] == 0 and tt[x] > tt[flip(x, i)] for x in tt) for i in range(n)}
nonunate = [i for i in range(n) if up[i] and down[i]]
dec = {}
for x in sorted(tt, key=sum):
    dec[x] = max([dec[flip(x, i)] + (1 if tt[flip(x, i)] == 1 and tt[x] == 0 else 0) for i in range(n) if x[i]] or [0])
d = max(dec.values())
print('SAT_10: %d strings; essential bits %s (%d); Markov decrease %d, so >= %d NOT gates; 11-gate formula verified'
      % (sum(tt.values()), ess, len(ess), d, d.bit_length()))
print('SAT_10 is not unate in the variables %s' % nonunate)
assert len(ess) == 9 and d == 2 and nonunate == [2]

# sanity check of the read-once step on 3 variables: all read-once formulas (AND, OR, NOT anywhere) are unate
def tables(vars_):
    if len(vars_) == 1:
        v = vars_[0]
        t = tuple(x[v] for x in itertools.product((0, 1), repeat=3))
        return {t, tuple(1 - a for a in t)}
    out = set()
    for r in range(1, len(vars_)):
        for L in itertools.combinations(vars_, r):
            R = tuple(v for v in vars_ if v not in L)
            for a in tables(L):
                for b in tables(R):
                    for t in (tuple(p & q for p, q in zip(a, b)), tuple(p | q for p, q in zip(a, b))):
                        out.add(t); out.add(tuple(1 - z for z in t))
    return out
pts = list(itertools.product((0, 1), repeat=3))
def unate(t):
    f = dict(zip(pts, t))
    for i in range(3):
        u = any(x[i] == 0 and f[x] < f[x[:i] + (1,) + x[i + 1:]] for x in pts)
        dn = any(x[i] == 0 and f[x] > f[x[:i] + (1,) + x[i + 1:]] for x in pts)
        if u and dn: return False
    return True
ro = tables((0, 1, 2))
mux = tuple((x[0] & x[1]) | ((1 - x[0]) & x[2]) for x in pts)
print('read-once formulas on 3 variables: %d functions, all unate: %s; multiplexer unate: %s; multiplexer among them: %s'
      % (len(ro), all(unate(t) for t in ro), unate(mux), mux in ro))
assert all(unate(t) for t in ro) and not unate(mux) and mux not in ro
print('conclusion: no circuit of size 10 (8 binary + 2 NOT would be read-once); minimum circuit size of SAT_10 = 11')
