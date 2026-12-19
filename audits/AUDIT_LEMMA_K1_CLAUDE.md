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

## Pass 2, 2026-12-19 (run 297, checklist item 26c-5b)

Audited blob: 33dbc79aec (file with the pass 1 revision; last research commit touching it: 4d00cbb; repository
HEAD 1ea8f96). Scope: the whole file (140 lines) reread line by line. Angle: rederive R207 and the round 853
converse from the statements; write the K1 test that pass 1 could not do (d = 4 over F_2).

### Findings

- R207: OK. Column operations on [diag(M_g); u^T]: column g minus (u_g/u_h) column h is (diag(M'_g); 0), column h
  is (diag(M_h); u_h); expansion along the last row. Converse (first-factor map eliminating h): OK.
- (a), weak-PIM notion, (b), (c): OK as in pass 1 (conditional on Lemma F where used; remark 3 of pass 1 on
  one-cell groups stands).
- Round 852: the correction of pass 1 (remark 1) reread and rederived: for X != 0 the M_g are independent, A is
  unique with row space u^perp, column p of A is zero iff u is a multiple of e_p. OK.
- R208 (2) (Z4), (D4), (O4), (S): OK ((O4): the entry (k, l) of the diagonal matrix M_W is a sum of four terms
  with nonzero coefficients, so exactly one nonzero product is impossible).
- Round 853 converse: OK (a second cell of a used group with both values among the picks would be surrounded;
  M_g = E_ii, u = e_h, X = offdiag(M_h), determinant 1).
- K1 itself (open statement): tested exactly at d = 4 over F_2, see below. No violation.
- NOT reproduced: the author's data of rounds 851 (508 supports, |supp u| = 1) and 853 (F111, pattern system);
  the present test addresses K1 directly, not the pattern system. Lemma F is used as a black box.

### Tests

    python3 audits/scripts/audit_lemma_k1_pass2_gen.py 2971 2500 200 > supports.txt     (about 1 min)
    tried 1748086  distinct kept by nu_ind: [(2, 2500), (3, 200)]
    gcc -O2 -o k1p2 audits/scripts/audit_lemma_k1_pass2.c && ./k1p2 < supports.txt      (about 6 min)
    rank-3 matrices B: 2520 (of 4096)  supports read: 2700
    nu_ind = 1: 0 supports, Q >= 3 for 0, Q < 3 for 0
    nu_ind = 2: 2500 supports, Q >= 3 for 0, Q < 3 for 2500
    nu_ind = 3: 200 supports, Q >= 3 for 200, Q < 3 for 0
    supports with nu_ind <= 2 and all three flattening ranks >= 3 (Q <= 2 not forced by a flattening): 2386

Generator: 4 groups with 1 or 2 cells, values in {0..3}, positions distinct, degree two, tight by an exact
rational test (the solution space of the label equations separates every pair of used values), nu_ind by
complete search. Q >= 3 over F_2 by complete search over B, C of rank 3 (2520^2 pairs) with E_11, E_22, E_33 in
the span of the four matrices M_g. Limits: F_2, at most 4 values per coordinate, d = 4, random sample (not a
census).

### Verdict

Second AI audit: no gap found (pass 2). K1 remains an open statement; evidence: 2500 of 2500. Note appended to
the proof file as "Auditor note (run 297)". No GAP, no ERROR.
