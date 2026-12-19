# Audit of proofs/R034_GENERALIZATION_03.md (LB35, LB36, LB37: code parameters and row subforms)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 45

- Audited blob: 0495634fe8 (last commit touching the file: ce349e2; HEAD f14e734).
- Scope: the whole file, read line by line. Conventions used for the tests: T_a = sum_b y_b z_{a+b} w_{a+lambda b},
  Q_p^(lambda) = sum_a x_a T_a, tau_b shifts the labels of y, z, w by (b, b, lambda b) and fixes x; the criterion of R035
  (row a is available iff T_a lies in Tr(W F + W G), W the 3p-dimensional space of y, z, w variables) is taken from
  R034_GENERALIZATION_CLAUDE_01.md sections 1 to 4 (item 25b-1), not re-audited here.
- Script: audits/scripts/audit_r034_gen_02_03_04.py (standard library; 22 s). Output is quoted in
  audits/AUDIT_R034_GENERALIZATION_03.md.
- Second script: audits/scripts/audit_r034_gen_03_fibers.py (3 s).

### Findings by section

1. Section 1, exact statement (LB35). OK. Hand proof read step by step: the w_j coefficient of u produces z_0 w_t w_j,
   which no term of vF (always containing y_0) and no other term of uG can cancel; the y_j coefficient produces the
   repeated-y term y_j y_0 z_1, cancellable by vF only for j = 1; z-coefficients give no y z w monomial. Independent
   test stronger than the one in the file: for p = 5, 7, 11, 13, EVERY lambda != 0, 1 and every offset t, the set of rows a
   with T_a in Tr(WF + WG) equals {0} plus 1 iff t = 1 plus -1 iff t = lambda - 1, and the image rank is 6p - 4 (the file
   reports lambda = 2, 3, 4 at p = 11, 13 only).
2. Section 1, anharmonic classes. OK. Brute force over the 6 permutations of the moving groups and all scalings
   (p = 7, 11, 13): the codes of lambda and lambda' are equivalent exactly when lambda' is in the anharmonic orbit; the
   classes are those listed in the file (p = 11: {2,6,10}, {3,4,5,7,8,9}; p = 13: {2,7,12}, {3,5,6,8,9,11}, {4,10}).
3. Section 2, two-row gadget. OK. Identity verified by multiplication for p = 5, 7, 11, all lambda != 0, 1, all r.
   Count p(p+1)/2 + 1: (p-1)/2 adjacent pairs with p products each, one row alone with p, one product
   (sum of x_r x_{r+1}) J; 67 and 92 at p = 11, 13. (p^2+1)/2 = 61, 85.
4. Section 2, three-row harmonic gadget (LB36). OK. Identity with the corrections x_{c-1}x_c Y_{c-2},
   x_{c-1}x_{c+1} Y_{c+3}, x_c x_{c+1} J verified for p = 5, 7, 11, 13, all c. Counts: p = 5 gives 5 + 2 = 7 (the two Y
   coincide) and 7 + 5 = 12 for five rows with J shared; p = 7 gives 10.
5. Section 2, last paragraph. Fibers of size 16: OK, equivalent to rank 6p - 4 (kernel dimension 4, reproduced).
   "Nonzero correction for every one of the 16^2 choices, even modulo Tr F, Tr G": reproduced for p = 5, 7, 11 and all
   lambda (0 exceptions among 256 in each of 17 cases). NOT reproduced: the 16^3 search and the minimum correction
   counts 2 (p = 5) and 3 (p = 7, 11, 13) for the three-row harmonic template (restricted model; a data statement).
6. Section 3, lower bound p and heights. Height table reproduced exactly (p = 5: 1,2,3,3,3; p = 7: 1,2,3,4,5,5; the
   same for lambda = 2, 3, 4) with an independent enumeration of disjoint monomial sets. sigma(R_k) >= p rests on
   Theorem M (item 24b). NOT checked: "the full x-line projection maximum cubic height is p for every k".
7. Section 3, no common linear factor for k >= 2. OK. The four multidegree components of v R_k vanish separately;
   for fixed labels of the other three groups the remaining label is determined, so v_g annihilates each participating
   variable of group g, and two different variables force v_g = 0. LB06 arithmetic: floor((3p+k-1)/3) - 1 =
   p + floor((k-1)/3) - 1 <= p for k <= 6. OK.
8. Section 3, generalized LB22 (LB37). OK. gamma_t(Q - P) = 0 because Q - P is a sum of t - 1 products; if
   gamma_{t-1}(Q) = 0 then P gamma_{t-2}(Q) is the product of the other pairs. "Annihilated by every C, by either
   expression" is correct but terse: write C = a A_1 + b B_1 + C', C' in the span of the other pairs; C' kills the
   product of the other pairs and A_1, B_1 kill P gamma_{t-2}(Q). Extension to all pairs: for A != 0 the B with pairing 1
   form an affine hyperplane off the origin, which spans the support. Random test: 300 instances (t = 3, 4, n = 9),
   no violation. Only decompositions with gamma_{t-1} = 0 forced by a common vector were sampled.
9. Table of upper bounds. Arithmetic consistent with the gadgets (p = 5: 5, 6, 7, 11, 12; p = 7: 7, 8, 10, 15, 17, 18;
   the last value is quoted from LB34). The k = 2 and k = 4 entries are superseded by LB39 of file 04 for lambda = 2
   (p and 2p); the file predates LB39, no error.

### Tests (python3 audits/scripts/audit_r034_gen_02_03_04.py)

    LB39 two-row identity (lambda=2): OK for p=3..17, all ordered pairs of distinct rows
    03 sec 2 two-row gadget with correction x_r x_{r+1} J: OK for p=5,7,11, all lambda != 0,1, all r
    03 sec 2 three-row harmonic gadget with the three stated corrections: OK for p=5,7,11,13, all c
    LB38 counts p=11: [42, 866, 11690, 116245] total 128843
    LB38 counts p=13: [50, 1231, 19900, 237665] total 258846
    3*(sum p11 + sum p13) = 1163067
    03 sec 1 exact statement (covered labels) and image rank 6p-4: OK for p=5,7,11,13, ALL lambda != 0,1, all t
    02 fixed seed p=11: image dim 62, admissible rows [0, 1, 2]
    02 fixed seed p=13: image dim 74, admissible rows [0, 1, 2]
    anharmonic classes p=7 (group permutations + scalings, x fixed): [[2, 4, 6], [3, 5]]
    anharmonic classes p=11 (group permutations + scalings, x fixed): [[2, 6, 10], [3, 4, 5, 7, 8, 9]]
    anharmonic classes p=13 (group permutations + scalings, x fixed): [[2, 7, 12], [3, 5, 6, 8, 9, 11], [4, 10]]
    h_gamma(R_k) p=5 lambda=2,3,4 k=1..5: [1, 2, 3, 3, 3]
    h_gamma(R_k) p=7 lambda=2,3,4 k=1..6: [1, 2, 3, 4, 5, 5]
    generalized LB22 trilinear identity: 300 random instances (t=3,4), no violation

python3 audits/scripts/audit_r034_gen_03_fibers.py: kernel dim 4, 256 choices, 0 zero-correction choices, in each of
the 17 cases p = 5 (lambda 2..4), p = 7 (2..6), p = 11 (2..10).

### Verdict

Second AI audit: no gap found. No change to the proof file. A later pass could reproduce the 16^3 search and the
x-line projection claim.

## Pass 2: 2026-12-19, run 301

- Audited blob: 0495634fe8 (unchanged since pass 1; HEAD a19c31e). The proof file was not changed.
- Scope: the whole file (55 lines) re-read. Angle: the two items pass 1 left unreproduced (the 16^3 search of
  Section 2; the x-line projection sentence of Section 3). LB35, the gadget identities, the height table and LB37
  were not re-tested (pass 1 tests stand).
- Script: audits/scripts/audit_r034_gen_02_03_pass2.py, mode s16.

### Findings

1. Section 2, 16^3 search (lambda = 2, t = 1, rows -1, 0, 1). REPRODUCED. Model as read from the file: seed
   A = F + sum_a x_a alpha_a, B = G + sum_a x_a beta_a without pure x terms; for each row the pairs (alpha_a, beta_a)
   with Tr(G alpha_a + F beta_a) = T_a form a coset of the 4-dimensional kernel (16 elements; image rank 6p - 4
   confirmed); the residual is sum_{a < a'} x_a x_a' Tr(alpha_a beta_a' + alpha_a' beta_a), and the number of
   corrections of the form (element of Lambda^2 X)(quadric in y, z, w) is the dimension of the span of its three
   coefficients. Over all 4096 choices:

       p =  5: rank 2 for 16 choices, rank 3 for 4080; minimum 2
       p =  7: rank 3 for all 4096; minimum 3
       p = 11: rank 3 for all 4096; minimum 3
       p = 13: rank 3 for all 4096; minimum 3

   This is the file's "2 at p = 5, 3 at p = 7, 11, 13". Reading note: "Lambda^2 W" in the file must mean quadrics
   in all y, z, w variables (the corrections Y_h of the gadget are of type y w); with that reading the restriction
   to Lambda^2 X times Lambda^2 W is automatic for a seed without pure x terms, and the scope sentence of the file
   (no claim for other factorizations or seeds) is accurate.
2. Section 3, "the full x-line projection maximum cubic height is p for every k". OK by reasoning: a projection of
   the x variables to a line gives x times a cubic in the 3p variables y, z, w, and gamma_j of a cubic has degree
   3j, so the height is at most p; a coordinate slice gives T_a, p pairwise disjoint monomials, with gamma_p(T_a)
   their product, nonzero. So the maximum is exactly p and the sentence "this family of tests cannot improve p" is
   correct. No computation needed.
3. Everything else: re-read, no new finding.

### Tests

    python3 audits/scripts/audit_r034_gen_02_03_pass2.py support     (2000 seeds, 0 violations; see the audit of file 02)
    python3 audits/scripts/audit_r034_gen_02_03_pass2.py s16         (table above)

### Verdict

Second AI audit: no gap found. Both items left by pass 1 are closed.
