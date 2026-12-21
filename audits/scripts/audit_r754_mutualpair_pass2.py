#!/usr/bin/env python3
"""Second AI audit, run 332 (pass 2 of row 26c-21ag): round 754 (R169) on the ABSTRACT mutual owner pair, written
from the statements only. Groups p (SDR index 0) and p' (index 1), both rank 2 with plane {0, 1}, cells x1, x2 and
y1, y2; optionally one typed group g (index 2, type c) with a cell u at a b-value of the pair and a cell u' at a
private value. ALL sharing patterns between {x1, x2} and {y1, y2} (a partial matching for the b-values, one for
the c-values, no two cells sharing both values) and ALL support patterns of the value vectors satisfying case
zeroing, the carriers and the pairing rule of the model groups are enumerated (relaxation of the reduced system).
Checks:
 Lempty      patterns with a model solution whose pair-local set L (picks z_p, z_p' with distinct b- and c-values,
             no unpicked pair cell with both values among the picks' values) is empty: must be exactly the crossed
             four-share (both matchings perfect, crossed);
 crossed_sol the crossed four-share HAS model solutions (info: so the rules alone do not exclude it and the
             tightness hypothesis of R169 is used);
 F1          a pair cell vanishes (must be 0);
 g-test      (auditor's remark of run 332) for the typed neighbour g: u vanishing => b_u' = {2} (g is forced AWAY
             from the pair value);  u non-vanishing => u' non-vanishing and b_u' = b_u + {2} (two indices, so u'
             is not bad and g is free unless u is bad, which needs a cross contact at the pair value).
Usage: python3 audit_r754_mutualpair_pass2.py"""
import itertools
from collections import Counter
D = 4
def ok(b1, c1, b2, c2, S):
    for l in S:
        if not ((b1 & c1) | (b2 & c2)) >> l & 1: return False
    for j in range(D):
        for k in range(D):
            if j != k and ((b1 >> j) & (c1 >> k) & 1) != ((b2 >> j) & (c2 >> k) & 1): return False
    return True
pm = [(), ((0, 0),), ((0, 1),), ((1, 0),), ((1, 1),), ((0, 0), (1, 1)), ((0, 1), (1, 0))]   # x_a ~ y_b
st = Counter(); lempty = set(); allpat = 0
for mb in pm:
    for mc in pm:
        if set(mb) & set(mc): continue
        allpat += 1
        # value ids: x_a has (f, a); y_b has (f, 2 + b) unless matched to x_a
        vid = {}
        for f, m in ((0, mb), (1, mc)):
            for a in (0, 1): vid[('x', a, f)] = (f, a)
            for b in (0, 1): vid[('y', b, f)] = next(((f, a) for a, bb in m if bb == b), (f, 2 + b))
        keys = sorted(set(vid.values()))
        cells = [('x', 0), ('x', 1), ('y', 0), ('y', 1)]
        # L
        def L():
            out = []
            for a in (0, 1):
                for b in (0, 1):
                    if any(vid[('x', a, f)] == vid[('y', b, f)] for f in (0, 1)): continue
                    taken = {vid[('x', a, f)] for f in (0, 1)} | {vid[('y', b, f)] for f in (0, 1)}
                    un = [('x', 1 - a), ('y', 1 - b)]
                    if any(all(vid[(n, t, f)] in taken for f in (0, 1)) for n, t in un): continue
                    out.append((a, b))
            return out
        Lset = L(); nsol = 0
        for vals in itertools.product(range(4), repeat=len(keys)):
            val = dict(zip(keys, vals)); V = lambda n, t, f: val[vid[(n, t, f)]]
            if not ok(V('x', 0, 0), V('x', 0, 1), V('x', 1, 0), V('x', 1, 1), (0, 1)): continue
            if not ok(V('y', 0, 0), V('y', 0, 1), V('y', 1, 0), V('y', 1, 1), (0, 1)): continue
            nsol += 1; st['sol'] += 1
            if any(V(n, t, f) == 0 for n, t in cells for f in (0, 1)): st['F1'] += 1
        if nsol and not Lset:
            lempty.add((mb, mc))
        if nsol: st['patterns_with_solution'] += 1
        crossed = len(mb) == 2 and len(mc) == 2
        if crossed: st['crossed_sol(info)'] += nsol
print('sharing patterns', allpat, dict(st))
print('patterns with a solution and L empty:', sorted(lempty))
# typed neighbour g of type c, index 2, cell u at a b-value v of the pair (v nonzero, inside {0, 1})
g = Counter()
for v in (1, 2, 3):
    for cu in (0, 4):
        for bu2 in range(16):
            for cu2 in (0, 4):
                if not ok(v, cu, bu2, cu2, (2,)): continue
                g['sol'] += 1
                if cu == 0:
                    g['u_vanishing'] += 1
                    if bu2 != 4 or cu2 != 4: g['FAIL_forced_away'] += 1
                else:
                    if bu2 == 0 or cu2 == 0: g['FAIL_uprime_vanishing'] += 1
                    if bu2 != v | 4: g['FAIL_agreement'] += 1
print('typed neighbour:', dict(g))
