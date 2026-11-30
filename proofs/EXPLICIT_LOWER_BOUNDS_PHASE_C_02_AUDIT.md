# Cross-check of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md by the Claude research session

Date: 2026-11-30 (round 333). File audited as of commit 21b1e88. AI
cross-check.

## Verdict

LB12 and LB14 (first inequality): checked, no gap. LB13: the structure of
the proof was followed and its conclusion is consistent with the owner's
exhaustive elimination for p = 3, 5, 7, but the rectangle and
shear-generation steps were NOT re-derived line by line in this round.
LB14 Fourier-charge version: read, not re-derived. No statement of the
file is contradicted by R034.

## Findings

| Item | Finding |
|---|---|
| LB12, \(Q=BD+\sum_{c<d}F_cF_d\), \(\sigma(Q_p)\le(p^2+1)/2\) | OK. \(\gamma_2(F_c)\) is the codeword monomial (three disjoint pairings, odd); \(A=\sum_cF_c=\sum_{i<j}L_iL_j\) by bijectivity of pair projections; \(\gamma_2(A)=L_1L_2L_3L_4\) (three pairings); additivity of \(\Gamma\) gives the identity; the all-ones off-diagonal alternating matrix of odd size \(N\) has rank \(N-1\). |
| LB13 rigidity inside \(S=W+\langle B,D\rangle\) | Not fully re-derived (see verdict). Consistency check with R034: for p = 3 every lift supported in \(S\) has rank 10, i.e. five products, while \(\sigma(Q_3)\le4\). So for p = 3 **no minimum lift is supported in \(S\)**. This settles, at p = 3, the question left open in the file's limitation paragraph: the canonical space is not where optimal decompositions live. |
| LB14 off-support count \(Z\ge(N^2/R-N)/4\) | OK. Independent set of the conflict graph gives a diagonal nonsingular principal submatrix; Caro–Wei; weighted Cauchy–Schwarz; monotonicity for \(\sum d_i\ge N\ge R\); each off-code position is nonzero in 0 or 2 components. Check against R034: p = 3, R = 5 gives \(Z\ge1.8\), no conflict. |
| LB14 Fourier-charge inequality | Read; plausible; not re-derived. |
| Computations | Not rerun in this round. |

## Searches of this round (all inconclusive)

See `experiments/a-strength/r333_results.txt`: \(\sigma(Q_5)\le12\),
three-pairing ranks (4,4,4) for \(Q_5\), and an orbit ansatz (sum of the
p translates of a block of k products; p = 3, k = 1 and p = 5, k = 2) all
ended UNKNOWN at the time limits. The instances for p = 5 are beyond the
session's solver; a structural construction or a different search method
is needed.
