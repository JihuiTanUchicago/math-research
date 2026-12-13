#!/usr/bin/env python3
"""Audit run 192: all flip types of the local codegree test g = OR_u (x_vu AND [codeg(v, u) >= theta]) at a fixed
vertex v on VTW blow-ups (MILESTONE_B_FILTERS_CLAUDE.md Sections 62 and 71; rounds 1203, 1212).
A planted pair e (uniform over pairs between distinct non-adjacent blobs) flips g from 0 to 1, when no present edge
vu has codeg >= theta, in three ways:
  (A)  e = vu' and codeg(v, u') >= theta                       (the only type counted by r1203 / r1212);
  (C)  e = vu', u' adjacent to a present neighbour u of v with codeg(v, u) = theta - 1   (added in audit run 191);
  (C') e = ub with u, b both present neighbours of v and codeg(v, u) = theta - 1 or codeg(v, b) = theta - 1
       (e does not contain v; new in run 192).
Output: n * disc for (A) maximised over theta, and (C), (C') averaged over theta in the central range of the maximal
present-edge codegree.  usage: python3 audit_r1212_codeg_flips.py [T]"""
import sys, numpy as np
T = int(sys.argv[1]) if len(sys.argv) > 1 else 200
rng = np.random.default_rng(192)
def circ(n, S0):
    S = set(S0) | {n - s for s in S0}
    return np.array([[((i - j) % n) in S for j in range(n)] for i in range(n)])
def h61():
    p = 61; g = 2; C0 = {pow(g, 6 * e, p) for e in range(10)}
    return np.array([[(i != j and ((i - j) % p) not in C0) for j in range(p)] for i in range(p)])
for name, H, B in [("H_61", h61(), 10), ("H_61", h61(), 20), ("C_18", circ(18, (1, 2, 4, 5, 6, 7, 9)), 40),
                   ("C_18", circ(18, (1, 2, 4, 5, 6, 7, 9)), 80), ("C_13", circ(13, (1, 2, 3, 5)), 60), ("C_13", circ(13, (1, 2, 3, 5)), 120)]:
    nH = len(H); m = nH * B; nonadj = (~H) & ~np.eye(nH, dtype=bool)
    nG = int(nonadj.sum() // 2) * B * B; n = m * (m - 1) / 2; recs = []
    for t in range(T):
        lab = rng.permutation(np.repeat(np.arange(nH), B)); p = 0.4 + 0.2 * rng.random()
        U = np.triu(rng.random((m, m)), 1); U = U + U.T
        A = (U < p) & H[lab[:, None], lab[None, :]]
        N = np.nonzero(A[0])[0]; cod = A[:, N].sum(1); Mx = int(cod[N].max()); top = N[cod[N] == Mx]
        cand = np.nonzero(nonadj[lab[0], lab])[0]
        fa_c = cod[cand]
        inc = A[np.ix_(cand, top)].any(1)                                   # (C)
        PT = nonadj[lab[N][:, None], lab[N][None, :]]                       # planted-type pairs inside N(v)
        istop = np.isin(N, top); cp = int(np.triu(PT & (istop[:, None] | istop[None, :]), 1).sum())   # (C')
        recs.append((Mx, fa_c, inc, cp))
    Mxs = [r[0] for r in recs]; lo, hi = np.quantile(Mxs, [0.1, 0.9]).astype(int)
    bestA = 0.0
    for th in range(0, max(max(r[0], int(r[1].max())) for r in recs) + 2):
        a = sum(int((cs >= th).sum()) for Mx, cs, inc, cp in recs if Mx < th); bestA = max(bestA, a / T / nG * n)
    cenC = np.mean([sum(int((inc & (cs < th)).sum()) for Mx, cs, inc, cp in recs if Mx == th - 1) / T / nG * n for th in range(lo + 1, hi + 2)])
    cenCp = np.mean([sum(cp for Mx, cs, inc, cp in recs if Mx == th - 1) / T / nG * n for th in range(lo + 1, hi + 2)])
    print(f"{name}, B = {B} (m = {m}), T = {T}: n * disc: (A) max over theta {bestA:.3f}; (C) central average {cenC:.3f}; "
          f"(C') central average {cenCp:.3f}; (C) + (C') {cenC + cenCp:.3f}", flush=True)
