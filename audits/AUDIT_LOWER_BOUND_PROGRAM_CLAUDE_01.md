# Second AI audit of proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md (R077 to R091; 942 lines, audited in slices)

## Pass 1, slice 1: 2026-12-05 (recurring audit session, run 52, checklist item 26c-18a)

Audited file: proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md, blob 61851c16d3 (last commit touching it: b8a5d96; HEAD 8c02864).
Scope: lines 1 to 131 (rounds 463 to 467: R077, R078, R079, R080) and the first two paragraphs of round 471
(the versions of R077 to R080 over an arbitrary field of characteristic not 2), read line by line. Every step
was rederived by hand; the reverse argument of R079 was also executed by a program on planted lifts.
Rounds 463 and 464 contain no theorem (plan and a transfer table); nothing to check beyond consistency.

### Findings by lemma

- R077 (algebraically closed, char not 2; f(d) = max{h : h(h+1) <= 4d}). OK. Rederived: a minimum-rank extension
  xi = L^T L; the admissible M form an affine space I + N of dimension >= h(h+1)/2 - d (d linear conditions,
  nonempty since it contains I); every element of I + N has rank h by minimality, so det(I + tN) has no root in
  k, so each N is nilpotent, tr(N^2) = 0 on the linear space N, polarization (char not 2) gives tr(NM) = 0 on
  N x N; the trace form on symmetric h x h matrices is nondegenerate in char not 2 (Gram matrix diag(1, .., 1,
  2, .., 2)); a totally isotropic subspace has dimension <= h(h+1)/4. Hence h(h+1) <= 4d and h < 2 sqrt d.
- R077 over any field of char not 2 (round 471, f(d) = d). OK, conditional on the cited theorem: E + N is an
  affine space of invertible h x h matrices, equivalently the linear space E^{-1}N has no nonzero eigenvalue in
  F, and the bound dim <= h(h-1)/2 is quoted from Quinlan (2011). The auditor could not read the paper in this
  run either (see audits/AUDIT_LOW_RANK_REPRESENTATIVE.md); for very small fields (F_3) a later pass or a human
  should confirm that the published statement has no hypothesis on |F|. The affine form of the statement
  (an affine subspace of nonsingular matrices of M_h(F) has dimension <= h(h-1)/2) is attributed in the
  literature to de Seguins Pazzis for every field; this second source was not read either.
- R078. OK. d_u d_v (Phi^2) = 2 (d_u d_v Phi) Phi + 2 d_u Phi d_v Phi and d_u d_v Phi_j is a nonzero constant
  multiple of <u.v, Phi_j>, so K#(u.v) is a multiple of sum_j d_u Phi_j d_v Phi_j (a sum of a products of linear
  forms). K# factors through restriction to S and is onto S since the Phi_j are independent.
  MINOR (sharpening, not needed): for u = v the right side is sum_j (d_u Phi_j)^2, of rank <= a, and R077 gives
  xi as a sum of f(a) terms u.u; so the bound is a f(a), not only 2a f(a). The same factor 2 can be removed from
  the M-part of R079 (ranks <= rho f(k + rho)). All thresholds in the file are stated with the weaker bound,
  which is correct.
- R079, forward. OK (H_i in S^2 X; each product A_i (B_i - H_i) has a lift of rank <= 2).
- R079, reverse. OK. Checked: bidegrees of psi_j^2 (alpha^2 | 2 alpha gamma | 2 alpha beta + gamma^2 |
  2 gamma beta | beta^2); S^4 in bidegree (2,2) is S^2X (x) S^2Y; R in W (x) S^2Y by its definition;
  R#(u.v) = c sum d_u gamma_j d_v gamma_j because gamma_j is linear in X (d_u d_v gamma_j = 0); (id (x) lambda_i)
  kills R because lambda_i vanishes on im R#; Omega(h_i, h_l) = 4 (lambda_i (x) lambda_l)(K) = 4 lambda_l(K# lambda_i) = 0;
  Witt completion; pure-X part. Three reading notes (MINOR, wording):
  (a) "rank T = rho": the hypothesis gives a lift of rank rho' <= rho; the argument is run at rho' and uses that
      Theta is nondecreasing in rho (true, f is nondecreasing), giving rho_U <= rho' - 2k <= rho - 2k.
  (b) D must be read as the support of K, that is im K#, which can be smaller than span(beta(e_j)) (K can even be
      0 with beta != 0). The proof only uses D = im K#: step (iii) needs lambda_i to kill im K# and im R#, not
      im beta, and step (iv) uses K# lambda_i in D. Correct as written.
  (c) the conclusion has H_i = -2 alpha(h'_i) in S^2 X, as the definition of rho_U requires.
- R079 over a general field (round 471). OK: T = (psi (x) psi)(Omega^{-1}) with Omega nondegenerate symmetric,
  R#(u.v) = c sum_{a,b} (Omega^{-1})_{ab} d_u gamma_a d_v gamma_b is a sum of rho products of linear forms, Witt's
  theorem (a totally isotropic subspace of a nondegenerate quadratic space lies in a hyperbolic subspace with
  nondegenerate orthogonal complement) holds in characteristic not 2. Theta = 2 rho (2 rho + k).
- R080. OK. Ranks add over disjoint blocks; K = T - T_0 has rank <= 4s and R078 (monotone in a) bounds its support
  ranks by 8s f(4s) < 2l; for xi vanishing on S_T, (xi (x) id)K = -(xi (x) id)T_0 lies in supp K and in B, hence is 0,
  so xi vanishes on B; B = S_T by dimension; mu is injective on S^2(B) because the products G_a G_b (a <= b) of the
  2s block forms are nonzero and have pairwise disjoint monomial supports (multiset {a, b} is read off the blocks
  of the variables). The factor 1/2 in T_0 (round 469) does not affect the argument.

No GAP, no ERROR. Verdict for R077 to R080: second AI audit: no gap found (the general-field versions conditional
on the cited matrix-space theorem; the algebraically closed versions are self-contained).

### Test (standard library)

audits/scripts/audit_r079_planted.py executes steps (ii) to (iv) of the reverse argument of R079, in the
general-field form, on planted lifts over F_p: Qhat = F_1 G_1 + sum_i A_i (B_i + H_i) plus the kernel element
(ab)(cd) - (ac)(bd) with mixed linear forms (so gamma, beta, K, R are nonzero), followed by a random change of
basis of H (rho = 10, k = 2, 3 + 5 variables). It computes R from its definition and compares with the (2,2)
part of the gamma-squares, computes D = im K#, M = im R#, the functionals lambda_i, the vectors h_i, checks
A_i = alpha(h_i) and the isotropy, performs the Witt completion and checks the final identity
Q_X = 2 sum A_i alpha(h'_i) + mu((alpha (x) alpha) Omega_0^{-1}) and rank Omega_0^{-1} = rho - 2k.

    $ for q in 3 5 7; do python3 audits/scripts/audit_r079_planted.py $q 150 $q; done
    p = 3 rho = 10, k = 2, nx = 3, ny = 5: {'ok': 144, 'degenerate': 6}
    dim(D + M): min 2 max 4
    p = 5 rho = 10, k = 2, nx = 3, ny = 5: {'ok': 149, 'degenerate': 1}
    dim(D + M): min 2 max 4
    p = 7 rho = 10, k = 2, nx = 3, ny = 5: {'ok': 150}
    dim(D + M): min 4 max 4

("degenerate": dependent A_i or psi_j, instance skipped.) Limits of the test: the rank thresholds (R077, R078,
the hypothesis on P) are trivial in these sizes and are not tested; P never met D + M.

The author's experiments/s22/r471.py (brute-force minimum rank of symmetric extensions over F_3, F_5) was re-run
(41 s) and reproduces r471_results.txt exactly (bound h <= d holds in all 745 trials). r465.py and r468.py need
sympy, which is absent in this environment: not run (r468 is replaced by the auditor script of slice 2).

## Pass 1, slice 2: 2026-12-05 (run 52, checklist item 26c-18b)

Same blob. Scope: lines 133 to 249 (rounds 468 to 473: R081, R082, the self-audit table of round 469, R083,
rounds 472 and 473), read line by line against proofs/R007_LINEAR_HARDNESS.md (sections 1 to 4, re-read
completely, since R081 is stated as a list of changes to it).

### Findings

- Changes to the construction. OK. [[1, x], [x, x]] has determinant x - x^2. Auditor remark (harmless): over a
  field the Boolean blocks are not needed: the clause blocks give alpha beta gamma = 0, so one of the three
  affine indicators vanishes, which makes that literal's variable Boolean with the literal true; variables with
  non-Boolean values satisfy no clause and can be reset arbitrarily. The blocks do no harm (s = 2m + N).
- Commutative ideal criterion. OK (containment only, as in R007). Checked by program for all products of a
  generator monomial with a quadratic monomial (mode crit below).
- R081 forward. OK, by hand and by an independent program over Z for every satisfying assignment of four
  formulas (mode forward).
- R081 reverse, step 1. OK. The projection to the anchor kills every generator of U' (each contains a local
  variable); the projected lift has rank <= 2s and lifts Q_Z, so it is T_0 by R080 and has rank exactly 2s; hence
  pi o psi is a bijection H -> B carrying Omega^{-1} to T_0, and the preimages of P_i, R_i give T = (1/2) sum (F_i (x)
  G_i + G_i (x) F_i) with pure anchor parts P_i, R_i. This also gives, over any field, that the lift is a sum of s
  products (used in round 471).
- Step 2. OK. Order of operations: first drop the terms y w, z w (w in Z) from the factors (they lie in U'),
  then for x != y, z the monomials (3 anchor, x) are outside the criterion. Lemma 2 in the polynomial ring:
  modulo the other s_m, H'_k s_k = 0 in a domain gives H'_k in the ideal of e - 1 <= d - 1 linear forms, rank
  <= 2(d - 1); needs min rank of B above 4s, and 2l > 8s f(4s) >= 24 s.
- Step 3. OK. U' is generated by elements homogeneous for (anchor degree, local degree); the (2, 2) component of
  the ideal is S^2 Z (x) (U'_0 + y Loc + z Loc) (the generators yZ, zZ contribute S^2 Z (x) y Loc). Independence of
  P_i, R_i gives the stated normal form; the squares y^2, z^2 are in U'.
- Step 4. OK. Checked by program with indeterminate coefficients (mode guards): each of the four guard
  monomials carries exactly the stated coefficient, the "allowed" column agrees with the criterion, and the
  output coefficients forced to vanish by monomials outside the criterion are exactly those of the table.
- Step 5. OK. The projected ideal is multigraded in (y, z, outputs); its component of degree (1, 1, 2) is
  yz (D + <output squares>); C_0, D and the products u^out v'^out are squarefree. Program: the projection of the
  difference is yz sum u_i^out v_i'^out up to squares of y, z.
- R082. OK. Probes: sum_i c_i B_i = sum_j u_j (sum_i c_i v_{j+i-1}) has a banded l' x (l' + k - 1) coefficient
  matrix of full row rank for c != 0, hence rank 2l' as a quadratic form in characteristic not 2. Coefficients
  stay in {0, 1, -1} (the Y-monomial u_l v_m determines j). k = dim U' = O(s l) = O(m^{5/2}) because of yZ + zZ.
  MINOR (missing line): the claim "str(f) = t on YES instances" needs the lower bound str >= s + k, which the
  proof does not state; it follows as in R007 section 4: str <= s + k - 1 would give rho <= 2s + 2k - 2, then by
  R079 at that value (Theta is monotone) rho_{U'}(Q_*) <= 2s - 2, while the projection to the anchor and R080
  give rho_{U'}(Q_*) >= 2s. NP-hardness itself does not need this line.
- Round 469 table. OK; every row was checked independently above.
- R083. OK given R077 with f(d) = d (conditional on the cited theorem, see slice 1). str_F <= t implies
  rho <= 2t over every field; hyperbolicity is forced by step 1; steps 2 to 5 are field independent; NP
  membership over a fixed finite field is immediate.
- Rounds 472, 473: no theorem; the scope correction ((2,2)-strength, not Schmidt rank) is consistent with the
  registry rows of R082, R083.

No GAP, no ERROR. Verdict for R081 to R083: second AI audit: no gap found (R082 over algebraically closed
fields self-contained given R007's construction; R083 conditional on the cited theorem). Reverse soundness of
R081 as a whole is not machine checked (only its steps 4 and 5 with indeterminate coefficients).

### Tests (standard library, under a second)

    $ python3 audits/scripts/audit_r081_guards.py
    crit: 22620 products generator-monomial x quadratic monomial, outside the criterion: 0
    guards: 1333 monomials in the anchor-free part, 378 outside the criterion
    guards: step 4 table (4 monomial types x 2 blocks x 8 outputs): mismatches 0
    guards: output coefficients forced to zero: 56, expected by step 4: 56, equal: True
    guards: step 5 projection equals yz * sum u_i^out v_i'^out: True
    forward: 1 clauses, s = 5 blocks: identity for 7 of 7 satisfying assignments; fails (as it must) for 1 of 1 others
    forward: 2 clauses, s = 7 blocks: identity for 6 of 6 satisfying assignments; fails (as it must) for 2 of 2 others
    forward: 3 clauses, s = 9 blocks: identity for 5 of 5 satisfying assignments; fails (as it must) for 3 of 3 others
    forward: 7 clauses, s = 17 blocks: identity for 1 of 1 satisfying assignments; fails (as it must) for 7 of 7 others

("fails for others" is only a negative control of the script: a non-satisfying assignment does not give
rank-one blocks.)

### For a later pass

Rounds 474 onward of the same file (R084 to R091). papers/quartic_strength_hardness.tex and
quartic_strength_hardness_full.tex against rounds 465 to 471. A human expert should read R079 and step 1 of
R081 (the only places where the symmetric setting differs in substance from R006 / R007), and confirm the
hypothesis-free form of the matrix-space theorem used for F_3.
