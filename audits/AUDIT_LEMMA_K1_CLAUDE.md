# Audit of proofs/LEMMA_K1_CLAUDE.md

## Pass 1, 2026-12-05 (run 36, checklist item 26c-5b)

Audited blob: 4c503c2e75 (last commit touching the file: 4d00cbb; repository HEAD ca23ee4). Scope: the whole file
(111 lines). Interfaces read in THEOREM_REGISTRY.md: R150, R186 (rederived by the auditor, see below), R172
(Lemma F, used as a black box, PENDING AUDIT).

### Findings

- R186 (interface, rederived): rows of A span v^perp for the kernel vector v; offdiag(sum lambda_g M_g) vanishes on
  v^perp, so equals (lambda.v) X; N = [diag(M_g); u^T] is injective (N lambda = 0 puts lambda in the row space of A,
  then the diagonal is the coefficient vector, so lambda = 0); converse by injectivity on u^perp. OK. u != 0 follows
  from det != 0.
- R207. offdiag(M'_g) = 0; column operations; determinant = +- u_h det[diag(M'_g)]. OK. Converse (T' is a
  restriction of T in the first factor). OK. Shape of T' uses linearity of the support (remark 4). OK.
- (a) |U| = 1: T_{Z - G_h} is full with the same B, C; Lemma F; cells of G_h have an unused first coordinate.
  OK, conditional on Lemma F.
- Weak-PIM notion (round 851) and (b), (c): bookkeeping checked against the definition of induced matching
  (first coordinate k unused exempts exactly G_k). OK. (F4) is a target statement, not a claim. MINOR: groups may
  have one cell (remark 3).
- Round 852, Observation. ERROR: "a group can be deleted keeping the same B, C iff the M_g are linearly dependent"
  misquotes R150 (the alternative "A has a zero column" is dropped), and "if X != 0, every deletion must change B
  or C" is false for |supp u| = 1. Counterexample: cells (1,a1,c1), (2,a2,c2), (3,a1,c2), tight with labels
  (0,-4,-3), (0,1), (0,3); M = E_11, E_22, E_12; u = e_3, X = E_12; A = [I_2 | 0]. Independence of the M_g for
  X != 0 is correct. Corrected statement in the Auditor revision of the proof file (for X != 0: group p deletable
  with the same B, C iff supp u = {p}); confirmed on random instances (T3). The same false clause is in registry
  row R208 (1) ("no group can be deleted keeping B, C"). The final equivalence (K1 iff a codimension-one
  restriction with |supp u| <= 1 exists whenever Q = d - 1) is unaffected.
- R208 (2): (Z4), (D4), (O4), (S). OK (remark 4 for the nonzero coefficients).
- Round 853 converse: an induced matching of size d - 1 gives M_g = E_ii for the used groups and u = e_h,
  X = offdiag(M_h), determinant 1. OK (the sentence in the file is rough but the argument is complete).
- Data of rounds 851 (508 supports) and 853 (F111: 6912 supports): NOT reproduced (scripts need pysat, numpy).

### Tests

    python3 audits/scripts/audit_lemma_k1.py
    T1 R186 (existence of A iff det != 0): True  R207 (merged matrices diagonal, independent): True  instances with det != 0: 295
    T3 X != 0: zero column p of A iff supp u = {p}: True
    T2 counterexample to 'X != 0 => no group can be deleted keeping B, C':
       M_1, M_2, M_3 = [[[1, 0], [0, 0]], [[0, 0], [0, 1]], [[0, 1], [0, 0]]]  tight: True  M_g independent: True  X = offdiag(M_3) != 0, u = e_3;
       A = [[1, 0, 0], [0, 1, 0]] restricts to <2> with column 3 zero: True
    gcc -O2 -o /tmp/audit_lemma_k1 audits/scripts/audit_lemma_k1.c && /tmp/audit_lemma_k1
    supports 4014  Q>=2: 4014  nu_ind>=2: 4014  tight: 3852 (Q>=2: 3852, nu_ind>=2: 3852)
    Q>=2 but nu_ind<2: 0 (tight among them: 0)   nu_ind>=2 but Q<2 (must be 0): 0
  (the C test is vacuous for K1: every support of that size has nu_ind >= 2; it only checks nu_ind >= 2 => Q >= 2.)

### Verdict

Second AI audit: no gap found for R207, R208 (2) and the round 853 converse (conditional on Lemma F where it is
used); one ERROR in the wording of R208 (1), first half, corrected by annotation, with no effect on later
statements. K1 itself is an open statement of the file, not a claim.
