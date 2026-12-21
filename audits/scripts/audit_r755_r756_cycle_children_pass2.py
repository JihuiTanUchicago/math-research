#!/usr/bin/env python3
"""Second AI audit, run 333 (pass 2 of row 26c-21ah): structure lemma S1 to S3, Theorem R171 and sentence (e) of
the sketch R172 (rounds 755, 756 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md), tested EXHAUSTIVELY on the abstract
model, written from the statements only (no support sampler, no solver, no code of an earlier run).

Model: an owner cycle p_0 .. p_{m-1} of rank-2 groups, S_{p_t} = {i_t, i_{t+1}} = {t, t+1 mod m} (SDR index t),
plus optional off-cycle rank-2 CHILDREN: child k attached to cycle group a_k has plane {m + k, a_k} (SDR index
m + k, second index a_k, so its owner is p_{a_k}). Every group has two cells x, y with support patterns b, c
(subsets of the plane, the empty set allowed). Rules imposed on each group (plane {i, j}):
  carrier   for l in {i, j}: b_x[l] c_x[l] != 0 or b_y[l] c_y[l] != 0
  pairing   for (l, l') in {(i, j), (j, i)}: b_x[l] c_x[l'] != 0  iff  b_y[l] c_y[l'] != 0
Sharing: for f in {b, c}, ALL set partitions of the 2 * (number of groups) f-slots such that the slots of a
block have the same support pattern (a value has one vector) and lie in different groups; blocks of any size
(value degree not bounded). LINEAR = no two cells in a common b-block and a common c-block.
Typed groups and outside groups are not in the model: what is checked is the rank-2 part of the statements.

Checks (counters must be 0 unless marked info):
 zero      a local pattern with an empty vector (F1)
 S1 S2 S3  structure lemma; ij_iff: an i-cell exists iff a j-cell exists (remark of run 178)
 r171      some choice of non-i-cells in the cycle groups is not a perfect induced matching of the cycle cells
 dual      same for the non-j-cells (mirror statement, not in the text)
 e_only    (info) a cell of a child shares a value with a cycle cell that is NOT the i-cell of its owner
           (sentence (e) of R172 says this does not happen)
 e_pick    (info) ... and that cycle cell is picked by the rule of R171
 rc5       cycle groups non-i-cells, children non-j-cells: not a perfect induced matching of all model cells
 lost2     an unpicked cell of a child has BOTH values held by picks (must be 0; part of rc5)
Usage: python3 audit_r755_r756_cycle_children_pass2.py m [a_0 a_1 ...] [nonlinear]
"""
import sys, itertools
from collections import Counter
args = [a for a in sys.argv[1:] if a != 'nonlinear']
LINEAR = 'nonlinear' not in sys.argv
m = int(args[0]); att = [int(a) for a in args[1:]]
G = m + len(att)
plane = [(t, (t + 1) % m) for t in range(m)] + [(m + k, a) for k, a in enumerate(att)]
st = Counter()
# local patterns: (bx, cx, by, cy), bit 0 = i (SDR index), bit 1 = j
LOC = []
for bx, cx, by, cy in itertools.product(range(4), repeat=4):
    if not all(((bx & cx) | (by & cy)) >> l & 1 for l in (0, 1)): continue
    if any(((bx >> l) & (cx >> (1 - l)) & 1) != ((by >> l) & (cy >> (1 - l)) & 1) for l in (0, 1)): continue
    LOC.append((bx, cx, by, cy))
st['local patterns(info)'] = len(LOC)
INFO = []
for P in LOC:
    cells = ((P[0], P[1]), (P[2], P[3]))
    if 0 in P: st['zero'] += 1
    for x in (0, 1):
        y = 1 - x
        for f in (0, 1):
            for s in (1, 2):
                if cells[x][f] == s and cells[y][1 - f] != 3 - s: st['S1'] += 1
        if cells[x] in ((2, 1), (1, 2)): st['S2'] += 1
    ic = [x for x in (0, 1) if 1 in cells[x]]; jc = [x for x in (0, 1) if 2 in cells[x]]
    if len(ic) > 1 or len(jc) > 1 or (ic and jc and ic == jc): st['S3'] += 1
    if bool(ic) != bool(jc): st['ij_iff'] += 1
    INFO.append((ic[0] if ic else None, jc[0] if jc else None))
def glob(g, mask):
    i, j = plane[g]
    return ((1 << i) if mask & 1 else 0) | ((1 << j) if mask & 2 else 0)
def partitions(slots):
    """set partitions of slots (list of (group, cell)) with no two slots of one group in a block"""
    if not slots: yield []; return
    s, rest = slots[0], slots[1:]
    for p in partitions(rest):
        yield [[s]] + p
        for n, blk in enumerate(p):
            if all(u[0] != s[0] for u in blk): yield p[:n] + [[s] + blk] + p[n + 1:]
PCACHE = {}
def parts_for(vec):                      # vec: tuple over cells of global masks for one f
    if vec in PCACHE: return PCACHE[vec]
    by = {}
    for n, v in enumerate(vec): by.setdefault(v, []).append((n // 2, n))
    res = [[]]
    for v, sl in by.items():
        res = [r + [b for b in p if len(b) > 1] for r in res for p in partitions(sl)]
    out = []
    for r in res:
        lab = list(range(len(vec)))
        for blk in r:
            for (_, n) in blk: lab[n] = blk[0][1]
        out.append(tuple(lab))
    PCACHE[vec] = out
    return out
def is_pim(pick, lb, lc, cells):
    pk = [2 * g + pick[g] for g in cells]
    sb = [lb[c] for c in pk]; sc = [lc[c] for c in pk]
    if len(set(sb)) < len(sb) or len(set(sc)) < len(sc): return False
    sb = set(sb); sc = set(sc)
    for g in cells:
        u = 2 * g + 1 - pick[g]
        if lb[u] in sb and lc[u] in sc: return False
    return True
for combo in itertools.product(range(len(LOC)), repeat=G):
    bv = []; cv = []
    for g, n in enumerate(combo):
        P = LOC[n]
        bv += [glob(g, P[0]), glob(g, P[2])]; cv += [glob(g, P[1]), glob(g, P[3])]
    cyc_choices = [[1 - INFO[combo[t]][0]] if INFO[combo[t]][0] is not None else [0, 1] for t in range(m)]
    dual_choices = [[1 - INFO[combo[t]][1]] if INFO[combo[t]][1] is not None else [0, 1] for t in range(m)]
    ch_choices = [[1 - INFO[combo[g]][1]] if INFO[combo[g]][1] is not None else [0, 1] for g in range(m, G)]
    for lb in parts_for(tuple(bv)):
        for lc in parts_for(tuple(cv)):
            if LINEAR and any(lb[a] == lb[b] and lc[a] == lc[b] for a in range(2 * G) for b in range(a)): continue
            st['solutions(info)'] += 1
            if any(lb.count(v) > 2 for v in set(lb)) or any(lc.count(v) > 2 for v in set(lc)): st['with a value of degree 3+(info)'] += 1
            for pc in itertools.product(*cyc_choices):
                st['rule choices(info)'] += 1
                if not is_pim(pc, lb, lc, range(m)): st['r171'] += 1
            for pc in itertools.product(*dual_choices):
                if not is_pim(pc, lb, lc, range(m)): st['dual'] += 1
            if not att: continue
            for k, a in enumerate(att):
                g = m + k; io = INFO[combo[a]][0]
                for cc in (2 * g, 2 * g + 1):
                    for c2 in range(2 * m):
                        if (lb[cc] == lb[c2] or lc[cc] == lc[c2]) and c2 != (2 * a + io if io is not None else -1):
                            st['e_only'] += 1
                            if any(pc[c2 // 2] == c2 % 2 for pc in itertools.product(*cyc_choices)): st['e_pick'] += 1
            for pc in itertools.product(*(cyc_choices + ch_choices)):
                if not is_pim(pc, lb, lc, range(G)):
                    st['rc5'] += 1
                    pk = [2 * g + pc[g] for g in range(G)]
                    sb = {lb[c] for c in pk}; sc = {lc[c] for c in pk}
                    if any(lb[2 * g + 1 - pc[g]] in sb and lc[2 * g + 1 - pc[g]] in sc for g in range(m, G)): st['lost2'] += 1
print('m =', m, 'children at', att, 'linear' if LINEAR else 'NONLINEAR (control)')
for k in sorted(st): print('  %-34s %d' % (k, st[k]))
