#!/usr/bin/env python3
"""Audit run 182: Step 4 of the unsatisfiable direction of Theorem 6.3 (papers/quartic_strength_hardness_full.tex),
exact linear algebra modulo a prime (the paper's check (d) is floating point with a random D).
Formula (x or x or x): m = 1, N = 1, s = 3 blocks, the true D of the paper (dimension 2).
y-part: unknown linear forms u_i, v_i in the 36 local variables other than y, z. Condition:
  y * sum_i (A_i v_i + B_i u_i) in I   <=>   sum_i (A_i v_i + B_i u_i) in J_y = U'_0 * L + sum_i r'_i * S^2,
(the y-degree one, z-degree zero, anchor-free part of I). Claim tested: in every solution v_i(x) = 0 for all outputs x
and u_i(x) = 0 for outputs x outside {c_i, d_i}; and the coordinates u_i(c_i), u_i(d_i) are free.
z-part: the same with u'_i, v'_i, J_z = U'_0 * L + sum_i p'_i * S^2; claim u'_i(x) = 0, v'_i(x) = 0 outside {a_i, b_i}."""
import sys
p = 1000003
s = 3
names = []
for i in range(s):
    names += ['a%d' % i, 'b%d' % i, 'c%d' % i, 'd%d' % i, 'p%d' % i, 'q%d' % i, "p'%d" % i, "q'%d" % i,
              'r%d' % i, 's%d' % i, "r'%d" % i, "s'%d" % i]
idx = {n: j for j, n in enumerate(names)}
outs = [n for n in names if n[0] in 'abcd']
def mon(*vs): return tuple(sorted(idx[v] for v in vs))
# blocks of the formula (x or x or x): false-indicator 1 - x three times
# M1 = [[1, 1-x],[1-x, w]], M2 = [[1, w],[1-x, 0]], Mx = [[1, x],[x, x]]
Dx = {mon('a0', 'd0'): -1, mon('b0', 'c0'): -1, mon('b1', 'c1'): -1, mon('a2', 'd2'): 1, mon('b2', 'c2'): 1, mon('b2', 'd2'): 1}
Dw = {mon('b0', 'd0'): 1, mon('a1', 'd1'): 1}
gen2 = set()
for i in range(s):
    for g in [('p%d' % i, 'a%d' % i), ('p%d' % i, 'b%d' % i), ('r%d' % i, 'c%d' % i), ('r%d' % i, 'd%d' % i)]:
        gen2.add(mon(*g))
def test(kill, lab):
    killv = set(idx[kill % i] for i in range(s))
    def inmono(m):  # monomial part of J
        if len(set(m)) < 3: return True
        if set(m) & killv: return True
        return any(set(g) <= set(m) for g in gen2)
    def red(poly):
        return {m: c % p for m, c in poly.items() if c % p and not inmono(m)}
    def times(poly, v):
        r = {}
        for m, c in poly.items():
            mm = tuple(sorted(m + (idx[v],))); r[mm] = r.get(mm, 0) + c
        return r
    A = [{mon('p%d' % i, 'q%d' % i): 1, mon("p'%d" % i, "q'%d" % i): 1} for i in range(s)]
    B = [{mon('r%d' % i, 's%d' % i): 1, mon("r'%d" % i, "s'%d" % i): 1} for i in range(s)]
    cols = []  # (label, vector)
    for i in range(s):
        for x in names:
            cols.append((('withA', i, x), red(times(A[i], x))))   # coefficient of x in v_i (resp. v'_i)
            cols.append((('withB', i, x), red(times(B[i], x))))   # coefficient of x in u_i (resp. u'_i)
    for x in names:
        cols.append((('D', 'x', x), red(times(Dx, x)))); cols.append((('D', 'w', x), red(times(Dw, x))))
    # elimination with tracking: find all linear relations
    basis = {}  # pivot monomial -> (vector, combo)
    rels = []
    for lab_c, vec in cols:
        v = dict(vec); combo = {lab_c: 1}
        while v:
            piv = min(v)
            if piv not in basis: break
            bv, bc = basis[piv]; f = v[piv] * pow(bv[piv], p - 2, p) % p
            for m, c in bv.items():
                nv = (v.get(m, 0) - f * c) % p
                if nv: v[m] = nv
                else: v.pop(m, None)
            for l, c in bc.items():
                nc = (combo.get(l, 0) - f * c) % p
                if nc: combo[l] = nc
                else: combo.pop(l, None)
        if v: basis[min(v)] = (v, combo)
        else: rels.append(combo)
    return rels
def allowed_y(l):
    kind, i, x = l
    if kind == 'D' or x not in outs: return True
    if kind == 'withA': return False
    return x in ('c%d' % i, 'd%d' % i)
def allowed_z(l):
    kind, i, x = l
    if kind == 'D' or x not in outs: return True
    if kind == 'withB': return False
    return x in ('a%d' % i, 'b%d' % i)
for kill, allowed, lab in [("r'%d", allowed_y, 'y-part'), ("p'%d", allowed_z, 'z-part')]:
    rels = test(kill, lab)
    bad = [l for r in rels for l in r if not allowed(l)]
    free = set(l for r in rels for l in r if l[0] != 'D' and l[2] in outs)
    print(lab, ': solution space dimension', len(rels), '; forbidden coordinates in solutions:', len(bad),
          '; output coordinates occurring in solutions:', sorted(free))
    assert not bad
