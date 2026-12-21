#!/usr/bin/env python3
"""Second AI audit, run 331 (pass 2 of row 26c-21ae): Lemma T (R166) and step (2) of R167 with the auditor's
length-2 case of run 176, tested exhaustively on ABSTRACT segments (written from the statements only).
Model: a path v_0, g_1, v_1, ..., g_k, v_k of H_c'; v_0 is a b-value of the rank-2 group p (SDR index 0, case
{0, jp}), v_k a b-value of the rank-2 group p' != p (SDR index 1, case {1, jq}); g_t is a FREE type-c group with
SDR index t + 1 (both cells non-vanishing: c nonzero at its index, b-vectors nonzero). Coordinates > k + 1 are
indices of groups off the segment. Imposed: supp v_0 inside {0, jp}, supp v_k inside {1, jq}, both nonzero
(rank-2 cells are non-vanishing), and for each g_t the carrier at its index and the pairing rule (the b-vectors at
its two vertices agree outside its index). This is a relaxation of the reduced system, so what holds for all
model solutions holds for all reduced solutions.
Checks: T    every g_t is q_p or q_p' (index in {jp, jq}), for ALL (jp, jq);
        R167 under 'no owner relation' (jp != 1, jq != 0): k = 1: both ends degenerate (supp v_0 = {jp},
             supp v_1 = {jq}) and jp = jq; k = 2: the order is g_1 = q_p', g_2 = q_p, supp v_1 = {jp, jq},
             supp v_0 = {jp}, supp v_2 = {jq}.
        ctl  the same without the pairing rule: violations must appear.
Usage: python3 audit_r749_r750_segments_pass2.py"""
import itertools
def run(k, d, pairing=True):
    res = dict(sol=0, T_viol=0, r167_cases=0, r167_viol=0, crossed=0)
    for jp in range(1, d):
        for jq in [a for a in range(d) if a != 1]:
            m0, mk = (1 << 0) | (1 << jp), (1 << 1) | (1 << jq)
            def rec(t, vs):
                if t == k:
                    yield vs; return
                idx = t + 2; last = vs[-1]
                for f in range(1, 1 << d):
                    if t + 1 == k and f & ~mk: continue
                    if pairing and (f ^ last) & ~(1 << idx): continue
                    if not ((f | last) >> idx) & 1: continue
                    yield from rec(t + 1, vs + [f])
            for f0 in range(1, 1 << d):
                if f0 & ~m0: continue
                for vs in rec(0, [f0]):
                    res['sol'] += 1
                    if any(t + 1 not in (jp, jq) for t in range(1, k + 1)): res['T_viol'] += 1
                    if jp != 1 and jq != 0:
                        res['r167_cases'] += 1
                        if k == 1 and not (vs[0] == 1 << jp and vs[1] == 1 << jq and jp == jq): res['r167_viol'] += 1
                        if k == 2:
                            good = (jq == 2 and jp == 3 and vs[1] == (1 << jp) | (1 << jq) and vs[0] == 1 << jp and vs[2] == 1 << jq)
                            if good: res['crossed'] += 1
                            else: res['r167_viol'] += 1
    return res
for k in (1, 2, 3, 4):
    for d in (k + 2, k + 3):
        print('k=%d d=%d' % (k, d), run(k, d))
print('control (no pairing) k=2 d=4', run(2, 4, False))
