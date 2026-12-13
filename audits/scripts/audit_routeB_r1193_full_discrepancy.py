#!/usr/bin/env python3
# Audit run 191 (second AI audit). proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 52 (round 1193): the test
#   g = [deg v >= theta] OR OR_u (x_vu AND [codeg(v, u) >= theta2])
# on SPW (q = 4, wa = 0.3, rho = 0.5, p uniform on [0.4, 0.6]) is reported with 'n * discrepancy = 0.00 at every grid
# point'. The author's script counts only planted pairs vu' whose OWN codegree is >= theta2 and discards the samples
# with deg v = theta - 1. This script computes E[g(X + e) - g(X)] with all three ways a planted pair vu' can flip g:
#   (A) codeg(v, u') >= theta2                       (the author's count)
#   (B) deg v = theta - 1                            (every planted pair at v flips the degree gate)
#   (C) a present edge vu with codeg(v, u) = theta2 - 1 and u adjacent to u' (the new neighbour u' raises codeg(v, u))
# Independent sampler (own seed), numpy as in the author's experiment. Usage: python3 <this file> [m] [T]
import sys, numpy as np
m = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
T = int(sys.argv[2]) if len(sys.argv) > 2 else 300
q, wa, rho = 4, 0.3, 0.5
rng = np.random.default_rng(191)
recs = []
for t in range(T):
    p = 0.4 + 0.2 * rng.random()
    lab = np.where(rng.random(m) < wa, 0, 1 + rng.integers(0, q, m)); lab[0] = 0      # condition on v = 0 in part a
    P = np.full((q + 1, q + 1), p); P[0, :] = rho * p; P[:, 0] = rho * p; np.fill_diagonal(P, 0.0)
    U = rng.random((m, m)); U = np.triu(U, 1); U = U + U.T
    A = U < P[lab[:, None], lab[None, :]]; np.fill_diagonal(A, False)
    N = np.nonzero(A[0])[0]; deg = len(N)
    cod = A[:, N].sum(1)                     # codeg(v, x) for every x
    Mx = int(cod[N].max())
    top = N[cod[N] == Mx]
    ua = np.nonzero(lab == 0)[0]; ua = ua[ua != 0]
    inc = A[np.ix_(ua, top)].any(1)          # u' adjacent to a present neighbour of maximal codegree
    recs.append((deg, Mx, cod[ua], inc, len(ua)))
na = wa * m; Ga = na * (na - 1) / 2; n = m * (m - 1) / 2
degs = np.array([r[0] for r in recs])
thetas = np.unique(np.quantile(degs, np.linspace(0.05, 1, 12)).astype(int) + 1)
maxc = max(r[1] for r in recs) + 2
bestA = bestB = bestC = bestAll = (0.0, None)
viol = sum(int((c >= Mx).any()) for (_, Mx, c, _, _) in recs)
for th in thetas:
    for th2 in range(0, maxc + 1):
        a = b = c = 0.0
        for deg, Mx, cs, inc, k in recs:
            if deg >= th or Mx >= th2: continue                 # g(X) = 1
            if deg + 1 >= th: b += k; continue                  # (B)
            fa = cs >= th2; a += fa.sum()
            if Mx == th2 - 1: c += (inc & ~fa).sum()            # (C)
        # the event 'v in part a' has probability wa; e uniform among the pairs inside part a
        sc = wa * n / T / Ga
        for name, val in (('A', a), ('B', b), ('C', c), ('all', a + b + c)):
            v = val * sc
            if name == 'A' and v > bestA[0]: bestA = (v, (int(th), th2))
            if name == 'B' and v > bestB[0]: bestB = (v, (int(th), th2))
            if name == 'C' and v > bestC[0]: bestC = (v, (int(th), th2))
            if name == 'all' and v > bestAll[0]: bestAll = (v, (int(th), th2))
print(f"SPW m={m} q={q} wa={wa} rho={rho} T={T}: samples in which some planted codegree at v >= max present-edge codegree: {viol}")
print(f"  max over (theta, theta2) of n * discrepancy, by flip type: (A) own codegree {bestA[0]:.2f} at {bestA[1]}; "
      f"(B) degree gate {bestB[0]:.2f} at {bestB[1]}; (C) raised codegree {bestC[0]:.2f} at {bestC[1]}; total {bestAll[0]:.2f} at {bestAll[1]}")
# The maxima above are maxima of noisy estimates (one sample with deg v = theta - 1 contributes m/T). Unbiased summaries:
sc = wa * n / T / Ga
Bth = [sum(k for deg, Mx, cs, inc, k in recs if deg == th - 1) * sc for th in range(int(degs.min()) + 1, int(degs.max()) + 2)]
Mxs = [r[1] for r in recs]; R = max(Mxs) - min(Mxs) + 1
Cavg = sum(int(inc.sum()) for deg, Mx, cs, inc, k in recs) * sc / R
print(f"  (B) averaged over all theta in the observed degree range [{degs.min() + 1}, {degs.max() + 1}] (theta2 = infinity): {np.mean(Bth):.2f}")
lo, hi = int((1 - wa) * rho * 0.42 * m), int((1 - wa) * rho * 0.58 * m)
Bin = [sum(k for deg, Mx, cs, inc, k in recs if deg == th - 1) * sc for th in range(lo, hi + 1)]
print(f"  (B) averaged over theta in the central window [{lo}, {hi}] (mean degree of v for p in [0.42, 0.58]): {np.mean(Bin):.2f}")
print(f"  (C) averaged over theta2 in the observed range of the maximal codegree (width {R}, theta = infinity): {Cavg:.2f}")
print(f"  first-order prediction for (B) averaged over theta in the degree range: 1/(Delta (1 - wa) rho) = {1 / (0.2 * (1 - wa) * rho):.2f}"
      f"   (single-probe scale of R280: O(1/(rho Delta n)))")
