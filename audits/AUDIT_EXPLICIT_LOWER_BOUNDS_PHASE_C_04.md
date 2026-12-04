# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md (LB17, LB18)

## Pass 1, 2026-12-04 (run 14)

- Audited blob: dbd7868add3a91aae831270b3d446ce427844cd7 (file not
  modified by the auditor).
- Scope: every line read; the reduction of LB17 (projected affine fiber)
  and the Schur-complement argument of LB18 checked by hand; ALL finite
  data of LB17 at p=3 (three placements of P, 511 directions each) and
  the three p=5 directions recomputed with an independent implementation
  (written without reading phase_c4_check.py); the R034 witness, the
  printed masks, the 255 annihilators and the 18 outside dimensions
  recomputed. NOT in scope: the Z3 runs (all reported as unknown), the
  heuristic walks, the balanced-rank UNSAT answers of the other session
  (the file itself says they were not re-executed), the repository script
  phase_c4_check.py (not re-run, not read).
- Verdict: **second AI audit: no gap found.**

### Findings by statement

- **LB17, reduction.** OK. E in E_13 is not in S0 (coefficient functions
  on 13 and 14 would have to coincide). H = H0 + E∧v uniquely; mu(H)=Q
  iff Ev in im mu0. pi(ker mu0)=0 is LB15 step 3 applied to target 0
  (confirmed on the complete kernel, see the C_03 audit), so pi o mu0^{-1}
  is a well-defined linear map on im mu0; pi(E∧v)=0 because no monomial
  of E lies in E_12 or E_34. Hence the set of selected blocks of all lifts
  in Lambda^2 S_E is exactly I + span{pi(K_v)}, and rank H >= min rank on
  that affine space; H has even rank. The file is careful to say that a
  drop of the projected rank is not a drop of the lift rank.
- **LB17, data.** OK, all reproduced: P={2,4}: (0,9) x 501, (1,8) x 10,
  the ten exceptions are the nine monomials and the all-ones matrix,
  rank classes 39/10/294/168; P={1,2} and P={1,3}: the printed
  distributions; full kernel dimensions 176, 169, 177 (p=3) and 1152,
  1141, 1153 (p=5); block ranks on the fiber {N, N-1}, {N}, {N}.
  Arithmetic: 459+3+9 = 471.
- **R034 witness paragraph.** OK. A1B1+...+A4B4 = Q_3 by multiplication;
  dim U = 8; the eight printed masks equal the witness file in the
  convention bit = lexicographic rank of the variable pair; outside
  dimensions 8, 8, 6 for the splits 12|34, 13|24, 14|23, for all six P.
- **LB18.** OK. A rank-two kernel element is A∧B with AB=0. D∩U=0: ranks
  add. D∩U a line: bordered matrix [[H_U, a],[a^T, 0]] has rank
  8 + rank(a^T H_U^{-1} a) = 8 (alternating inverse). D in U: excluded,
  since {B in U : AB=0} = span(A) for all 255 nonzero A. The statement is
  explicitly local.

### Tests

Command: `python3 audits/scripts/audit_lb_phase_c_03_04.py` and
`... --p5 --skip15` for the p=5 directions. Output (abridged):

```
== LB17, p = 3, split 12|34, all 511 nonzero E in E_13
  P = {2,4}: [((0, 9), 501), ((1, 8), 10)]
     by rank of E: [((1,0,9),39), ((1,1,8),10), ((2,0,9),294), ((3,0,9),168)]
     exceptional masks: [1, 2, 4, 8, 16, 32, 64, 128, 256, 511]
     dim ker mu0 = 169 ; full kernel dimension for the three directions: 176 169 177
  P = {1,2}: [((0,9),459), ((1,7),15), ((1,8),4), ((1,9),3), ((2,9),9), ((3,6),3), ((3,7),9), ((3,8),9)]
  P = {1,3}: [((9,5),27), ((9,6),396), ((9,7),78), ((9,8),10)]
== LB17, p = 5, P = {2,4}: [(1152, 1, [24, 25]), (1141, 0, [25]), (1153, 0, [25])]
== LB18 and the R034 witness
  A1B1 + A2B2 + A3B3 + A4B4 == Q_3: True ; dim U = 8 ; masks agree: True
  dim of {B in U : AB = 0} over the 255 nonzero A in U: [(1, 255)]
  outside dimensions: [8]*6, [8]*6, [6]*6
  bordered matrix has rank 8 for all 255 nonzero a: True
```

### For a later pass

- The ten exceptional directions keep the interval [4,5] (p=3); nothing
  to audit until a certificate exists.
