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

## Pass 2, 2026-12-18 (run 277), new angle

- Audited blob: dbd7868add3a91aae831270b3d446ce427844cd7 (unchanged since
  pass 1; file not modified by the auditor).
- Scope: the 39 lines reread completely; LB17 reduction and LB18 argument
  rederived by hand. New tests, both by a route different from pass 1 and
  from the file. NOT in scope: the p = 5 directions (not recomputed in
  this pass), the Z3 runs, the heuristic walks, the balanced-rank UNSAT
  answers, the repository script phase_c4_check.py.
- Verdict: **second AI audit: no gap found.**

### Findings

- **LB17.** OK. The file and pass 1 compute the fiber through the map
  v -> Ev mod im mu0. This pass computes, for each of the 511 directions
  E and each of the three placements, the COMPLETE kernel of mu on
  Lambda^2(S0 + span(E)) (561 pairs) by elimination with combination
  masks; all lifts are H0 + kernel, so the selected blocks of all lifts
  are I + span(blocks of a kernel basis). The (dimension, minimum rank)
  distributions agree with the file in all three placements; the ten
  exceptions for P = {2,4} are the nine monomials and the all-ones
  matrix; the full kernel dimensions 176, 169, 177 quoted for the three
  particular directions occur (176 for exactly ten directions; that these
  are the ten exceptions was not checked).
  E not in S0 confirmed for all 511 E (rank of S0 + E is 34);
  pi(ker mu0) = 0 confirmed on the base kernel (dimension 169, 178, 169).
  The logical chain (lift rank >= block rank, parity, upper bound 5 from
  the LB12 lift in S0) is as in pass 1.
- **LB18.** OK. Direct test on the 66 x 66 alternating matrix of H:
  dim Ann_E(A) = 1 for 254 of the 255 nonzero A in U and 5 for one A (six
  monomials, on x and w variables only), so there are exactly 30
  rank-two kernel elements A^B with A in U; none has B in U; all 30 give
  rank(H + A^B) = 8 by direct elimination (the Schur-complement case).
  3000 sampled A^B with AB = 0 and D cap U = 0: rank 10 in all cases.
  Remark (no change needed): by the later file C_05, mu_2 is injective
  on Lambda^2 U, so the case D inside U is empty for kernel elements of
  any rank, not only rank two.
- R034 paragraph and "Decision": no mathematical claim beyond pass 1.

### Tests

`python3 audits/scripts/audit_lb_phase_c_04_pass2.py` (3 s). Output:

```
== LB18, direct ranks of H + A^B
   sum f_2i f_2i+1 == Q_3: True ; dim U = 8
   rank H = 8
   the exceptional A has 6 monomials; support variables: 0b111000000111
   dim Ann_E(A) over the 255 nonzero A in U: [(1, 254), (5, 1)]
   rank-two kernel elements A^B with A in U, B != A (all of them): 30 ; B in U: 0 ; rank(H + A^B): [(8, 30)]
   3000 sampled A^B with AB = 0 (A = l1 l2, B = l1 l3 or l1 l3 + l2 l4): (dim (U + D) / U, rank(H + A^B)) = [((2, 10), 3000)]
== LB17 from the complete kernel of mu on Lambda^2(S0 + E), p = 3, split 12|34, all 511 E
   P = {2,4}: dim ker mu0 = 169 ; (dim, min rank) = [((0, 9), 501), ((1, 8), 10)] ; agrees with the file: True ; full kernel dims [(169, 384), (171, 72), (175, 12), (176, 10), (177, 18), (181, 15)]
      exceptional E (min rank 8): [1, 2, 4, 8, 16, 32, 64, 128, 256, 511] ; nine monomials and the all-ones matrix: True
   P = {1,2}: dim ker mu0 = 178 ; (dim, min rank) = [((0, 9), 459), ((1, 7), 15), ((1, 8), 4), ((1, 9), 3), ((2, 9), 9), ((3, 6), 3), ((3, 7), 9), ((3, 8), 9)] ; agrees with the file: True ; full kernel dims [(178, 168), (179, 216), (182, 72), (187, 7), (189, 21), (190, 15), (191, 3), (194, 9)]
   P = {1,3}: dim ker mu0 = 169 ; (dim, min rank) = [((9, 5), 27), ((9, 6), 396), ((9, 7), 78), ((9, 8), 10)] ; agrees with the file: True ; full kernel dims [(178, 168), (180, 216), (181, 72), (188, 46), (190, 9)]
```

### For a later pass

- The ten exceptional directions (P = {2,4}) still have the interval
  [4, 5]; deciding it is a MinRank question on an affine space of
  dimension 176 (research, not audit).
- p = 5 directions were recomputed only in pass 1.
