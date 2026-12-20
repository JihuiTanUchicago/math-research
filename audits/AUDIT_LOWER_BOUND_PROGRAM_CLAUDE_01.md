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

## Pass 1, slice 3: 2026-12-05 (run 52, checklist item 26c-18c)

Same blob. Scope: lines 251 to 461 (rounds 474 to 486: R084, R085, the negative notes of rounds 476, 479, 480,
484, 486, R086 with its verification round 481, R087, the survey of round 483), read line by line. For R086 and
R087 the files proofs/HALF_DIMENSION.md and proofs/R006_SHARP_FORCING.md were re-read completely with the field
F_q, q = 2^k, in mind (every count and every use of "F_2").

### Findings

- R084. OK. ">=": the common zero space of the l_i has codimension <= a; a subspace of codimension exactly a
  inside it exists when a <= n, and a minimal decomposition has a <= n (the l_i can be taken independent).
  "<=": in coordinates with V' = {x_1 = .. = x_a = 0}, every monomial of f - f o pi contains some x_i, i <= a
  (an identity of polynomials, as needed over finite fields); S_{2,2}(f o pi) <= S_{2,2}(f|V') by pull-back.
- R085. OK. An element of span(B_i) vanishing on Y' lies in the ideal of <= a linear forms (rank <= 2a);
  rank B <= rank B|Y' + 2a; the change of basis (A') = g (A|), (B') = g^{-T} (B|) keeps sum A_i| B_i|; R079 is
  applied with k' <= k probes, and its threshold is nondecreasing in k. Accounting re-derived:
  rho_{U|X'} <= 2b - 2k' = 2(a + b) - 2a - 2k + 2 delta, and the displayed robustness statement would suffice.
  Stated as open by the author; nothing claimed beyond the lemma.
- Rounds 476, 479, 486 (negative notes, no theorem). The gauge expansion of round 480 was recomputed:
  F_j -> F_j + lambda y a_j + lambda^2 y^2 c_j gives exactly the stated K_2, K_3, K_4. OK.
- R086. OK (conditional on R007, as stated). Checked: theta is an algebra homomorphism F_2[x] -> Lambda(V) and
  sends quadrics to Lambda^2; a sum of products of pairs with disjoint variable supports is multilinear, and a
  multilinear polynomial is determined by its image; the disjoint-block anchor has minimum rank 2l > 8s for
  l > 4s (hypothesis of R004) and > 4s (Lemma 2); F_i and G_i have disjoint supports only with this anchor
  (with the field-multiplication anchor P_i and R_i share variables, which is why it is replaced); the
  cofactors of the monomial generators are sums of monomials disjoint from the generator because Delta is
  multilinear; D-basis elements have cofactor yz. Both facts are asserted by the auditor script (mode forward).
  Remark (not an error; nothing in R086, R087 or their registry rows claims otherwise): with the disjoint-block
  anchor dim Z = 4 s l = O(s^2), so k = dim U = O(s^2) and the budget t = k + s is quadratic in m; the linear
  bound t <= 86m of R007 belongs to the field-multiplication anchor only.
- R087. OK (conditional on R004, R006, R007 and the cited matrix-space theorem). Field check redone
  independently: H2: the x lying in the radical of a nonzero C in U' number at most (q^u - 1) q^{n-4r-2}
  < q^{n-2r-2} < q^n (alternating ranks are even, u <= 2r); H4(iii): bad x at most (q^r - 1) q^{n-4r-2} < q^{n-1};
  H4(iv): the good set has more than q^n - q^{n-1} >= q^{n-1} elements, so it spans V^*; H1, H1', H3 and the
  final theorem use only R001 and linear algebra (T = H + H' in characteristic 2). R006: I + L invertible with
  L a linear space gives no nonzero eigenvalue in F for every element of L; the completion step (L + L^T = C
  with C alternating) and the probes (F[z] is a domain) are field free. mu: Lambda^2 E -> Lambda^4 is well
  defined over F_q because F^2 = 0 for F in Lambda^2 (Frobenius). The Boolean blocks are again redundant over
  a field (see slice 2) and harmless.
- Round 484, MINOR (justification of a side remark; no statement depends on it): "a quartic of strength t
  over F_q has bias at least q^{-O(t)} (it vanishes on the common zero set of the t factors)". Vanishing on a
  set of density delta does not by itself bound the bias from below (the remaining values could cancel). The
  standard route is analytic rank <= partition rank for the associated multilinear form, which needs the
  characteristic to exceed the degree 4. The remark is only a "candidate bridge" inside a negative finding.
- Round 483 (survey from abstracts): not checked against the papers; no result of the archive depends on it.

No GAP, no ERROR. Verdict for R084 to R087: second AI audit: no gap found (R086, R087 conditional as stated).

### Tests

    $ python3 audits/scripts/audit_r081_guards.py forward     # now also asserts the two facts used by R086
    (output as in slice 2)
    $ (cd experiments/s22 && python3 -B r478.py)              # author's script, numpy; 3 s
    s 2 unknowns 1536 equations 2600 nullity 174 | max |forbidden coordinate| over nullspace basis = 2.27e-15 | allowed u_i(c_i,d_i) free: 4.54e-01
    $ (cd experiments/s22 && python3 -B r486.py)              # author's script; reproduces r486_results.txt exactly
    kernel dims: 18 of 20 zero (independent supports), 12 of 20 zero (shared supports)

r478.py: only the default case s = 2 was run (nullity 174 as stored; the floating-point values differ in the last
digits). r481.py needs sympy: not run; its two structural claims are covered by the assertions above.

### For a later pass

Lines 463 to 942 (rounds 487 to 519: ADD-K2 and 2 + 2 additivity, R088 to R091, mostly computational; the
round 496 gap and the round 510 bug fix deserve a hostile read of the scripts). R087 has no end-to-end test
over F_4; an exhaustive check of R004 for tiny parameters over F_4 would be a useful datum.

## Audit pass 2026-12-05 (run 53), slice 4: lines 463 to 678 (rounds 487 to 499: ADD-K2, R088, R089, R090)

Audited blob: 8a5eae4832 (last commit touching the file: d2d02ed), before the auditor revision of this run.
Scope: the logic of the structured decision procedure (experiments/s22/r488.py, function decide, read completely),
the hand lemmas it rests on (SPLIT, FO, the Sp(4) gauge, in sources/claude-session/ADDITIVITY.md sections 1, 2, 4),
the round-496 gap, and every solver-free number of rounds 496 to 499 as corrected by round 510. NOT in scope:
anything that needs pysat (absent): the plain-SAT rows (s <= 1 orbits plus xuv), the 119 rank-4 killers of R089
class 7, all controls with planted decompositions, the orbit computations r490_orbits.py / r491_orbits7.py and the
cited orbit count of arXiv:2606.28473 (not read). Rounds 500 to 519 (lines 680 to 942): not audited yet.

### Findings

- Lemma SPLIT. OK. Re-derived: K-bar meets both sides trivially, so it is a graph; in the quotient by the graph the
  monomials containing a C_1 variable occur only in T_1-bar, hence T_1-bar is a cubic in D alone and c >= 3 if it is
  not zero.
- Lemma FO and the fixed-form step. OK. With f = M y the forced quadrics transform by C^f = M^{-T} C^y, so the
  pairing matrix in the y basis is pi = M^{-1} J M^{-T}: the forms are a symplectic basis of pi, any two such
  bases differ by Sp(4), which acts on decompositions. `symplectic_basis` and the slots [(1,2),(4,8)] implement
  exactly this.
- Rank <= 3 normal forms (`forms_for_rank`). OK and complete. Rank 3: the coefficient space W is a hyperplane
  n^perp, the image of Stab(n) in GL(H/n) is the full stabilizer of a plane (order 24), so the invariant is the
  plane <l_2, m_2> of K; the code lists every independent pair (21 per killer, three per plane: redundant, not
  wrong). MINOR (wording): round 488 says "7 slot choices per killer"; the counts of rounds 498 and 510 (1029 =
  49 x 21, 441 = 21 x 21) are per pair. Rank 2: isotropic or hyperbolic W, one representative each; rank 1: one.
- Killer enumeration after the round-496 fix. OK, and now confirmed by brute force, which is the main new test of
  this pass: for all seven s = 2 cases (two orbits of R088, classes 3, 6, 7, 9, 10 of R089) the list of ALL
  killers of T + xuv of dimension <= 4 was computed independently (every subspace U of the dual on which the
  alternating form vanishes; C program) and compared with the candidate sets of r488.decide: the candidate sets
  have the archived sizes, every candidate is a killer, there is no killer of dimension <= 2, and every
  brute-force killer of dimension 3 or 4 is carried into the candidate set by an element of GL_3(F_2) acting on
  <x,u,v>. So the case analysis (split (2,1), (2,2), (3,1); non-split (2,1,1); graph (1,0,3)) loses nothing.
- Round 496 (gap found by the author): the description is accurate; the fix is the one tested above.
- Rounds 498, 499, table of round 498. The archived files r498_linear.txt, r499_linear.txt and r496_recheck.txt
  still show the pre-510 numbers for orbit 166656 (FO3 377, 52 left; total 429, not 21 x 21). With the present
  code I get FO3 441 of 441, as round 510 states. MINOR (record keeping): lines 658, 665, 676 to 678 are
  superseded by round 510 and say so nowhere near the table; pointer added in the auditor revision. Consequence of
  the round-510 bug that the text does not spell out: before round 510 the rank-3 SAT calls of rounds 489 to 496
  ran on slot forms that were not always in K, so the "UNSAT" of the rank-3 path in those rounds proves nothing by
  itself; the rank-3 path now rests only on FO3 (and SO3 for class 7), which I re-ran.
- Hand proof replacing the rank-3 computation (new, by the auditor; details in the auditor revision of the proof
  file): if K_1 is a 2-dimensional killer of T with forced quadrics c_1, c_2 and c_1 c_2 != 0 mod (K_1), then FO3
  excludes every slot choice on K_1 + <x>; if c_1 c_2 = 0, exactly the slot choices whose plane <l_2, m_2>
  contains x are excluded (9 of 21). This predicts 441 / 0 for orbit 166656, 1029 / 0 for orbit 357120 and
  63 / 84 for class 7, in agreement with the corrected runs, and shows that the old figure 377 / 52 could not be
  right.
- s(T) = 2 for the two orbit representatives of R088: lower bound confirmed without a solver (lambda = 2 and
  C_0 C_1 != 0 mod (K) on all 21 resp. 49 killers of dimension 2); the upper bound is s <= lambda.
- Rounds 487, 489 (random sweeps), 492 to 495 (2 + 2, split rank-6 killers), 497: records of SAT runs; read, not
  reproducible here. Nothing in them is used by R088 to R090 except through the corrected procedure.

No GAP, no ERROR beyond the two the author found and repaired (round 496, round 510).
Verdict: R090 and R088 (s = 2 rows): second AI audit: no gap found (solver-free part reproduced; hand lemmas
re-derived). R088 s <= 1 rows and R089: not reproducible without a SAT solver; R089 also depends on an orbit
count quoted from a preprint that no audit run has read.

### Tests

    $ python3 -B audits/scripts/audit_r488_killers.py        # compiles audit_killers_bf.c; 107 s
    R088 orbit 166656: killers of T by dim {1: 0, 2: 21, 3: 675, 4: 651}; candidates k4=1683 k_small=21 (archived (1683, 21)); graph-only candidates 0; brute force: dim3=147 dim4=11487; brute-force killers NOT covered up to GL3: 0
    R088 orbit 357120: killers of T by dim {1: 0, 2: 49, 3: 707, 4: 651}; candidates k4=5411 k_small=49 (archived (5411, 49)); graph-only candidates 2352; brute force: dim3=343 dim4=23079; brute-force killers NOT covered up to GL3: 0
    R089 class 3: ... candidates k4=2595 k_small=13 ...; brute force: dim3=91 dim4=15967; ... NOT covered up to GL3: 0
    R089 class 6: ... candidates k4=1059 k_small=3 ...; brute force: dim3=21 dim4=7371; ... 0
    R089 class 7: ... candidates k4=1611 k_small=7 ...; brute force: dim3=49 dim4=10171; ... 0
    R089 class 9: ... candidates k4=651 k_small=0 ...; brute force: dim3=0 dim4=4557; ... 0
    R089 class 10: ... candidates k4=627 k_small=1 ...; brute force: dim3=7 dim4=4375; ... 0
    ALL OK
    $ python3 -B audits/scripts/audit_r490_strength2.py
    [(0, 1, 5), (0, 2, 4), (1, 2, 3)] -> 35 killers of dim 2, C_0 C_1 = 0 mod (K) on 35 of them
    [(0, 2, 4), (0, 2, 5), (0, 3, 5), (1, 2, 5), (1, 3, 4)] -> 21 killers of dim 2, C_0 C_1 = 0 mod (K) on 0 of them
    [(0, 4, 5), (1, 2, 3)] -> 49 killers of dim 2, C_0 C_1 = 0 mod (K) on 0 of them
    $ r498_linear.run (author's code, r487 replaced by a stub, no solver), all seven cases:
    orbit 166656: FO 1305, SO 378, survivors 0; rank 3: FO3 441, not excluded 0
    orbit 357120: FO 3843, SO 1568, survivors 0; rank 3: FO3 1029
    class 3: 2263 / 332 / 0; 273.  class 6: 1005 / 54 / 0; 63.  class 7: 736 / 756 / 119; FO3 63, SO3 84.
    class 9: 651 / 0 / 0.  class 10: 609 / 18 / 0; 21.

The second-order tests (so_test_gen, so3_passes) were re-run but their derivation was not rechecked term by term in
this pass.

### For a later pass

Lines 680 to 942 (rounds 500 to 519; the 2 + 2 case, R091): reuse audit_killers_bf.c for the 12-variable killer
lists (dimension 6: check feasibility first). Derive the K-graded second-order test (round 493) by hand and
compare with so_test_gen. A SAT-free treatment of the 119 rank-4 killers of class 7 would make R089 independent
of the solver except for the s <= 1 rows.

## Audit pass 2026-12-05, run 54 (slice 5): lines 680 to 942, rounds 500 to 519 (2 + 2 additivity, R091)

Audited blob 2494b2ff20 (last commit touching the file: 0a840d0, an auditor commit). Scope: rounds 500 to 519 read in full;
rounds 492 to 499 re-read for the definitions. Nothing imported from experiments/; pysat is absent, so no SAT run of
the author was repeated.

### What was rederived by hand

1. Killer classification (Lemma SPLIT as used in rounds 496, 507, 509, 512). For K in V1 + V2 with a = dim K cap V1,
   b = dim K cap V2, the quotient (V1 + V2)/K is W1 and W2 (Wi = Vi/(K cap Vi)) glued along a space C of dimension
   c = dim K - a - b, and Lambda^3 W1 cap Lambda^3 W2 = Lambda^3 C. So K kills T1 + T2 iff both reductions are the same
   element of Lambda^3 C: either both zero (K cap Vi are killers), or both nonzero with c >= 3 and at most c essential
   variables. This gives exactly the case list of the file: split, zero reductions with a graph part (case (i)),
   nonzero reductions (case (ii)); dimension <= 3: none; dimension 4: only K1 + K2 with dim 2 + 2; dimension 5: split
   (2,3), (3,2), one-vector superspaces of (2,2), and (1,1) + graph for B + B only. OK.
2. Counts: 10,795 = [8,2]_2; 12,096 = 168 * 3 * 3 * 8 graph killers of shape (1,1) per pair (P1, P2); 168 per pair for
   shape (2,1). OK.
3. Gauge: Sp(6) acts on the six factors because P^2 = 0 for P = a l + A in characteristic 2; kernels of the slot map
   of dimension 1 (rank 5) and 2 (rank 4: isotropic or symplectic, the two Sp-orbits of planes). OK.
4. Rank 4 tests of round 509 (first order with two formless slots, and W = A1 B1 for a formless pair) and the
   second-order conditions of rounds 493 and 511: necessary conditions, derived again from (L), (S). In basis-free form:
   with T = sum z_j Q_j and (S) = sum_{j<k} pi_jk Q_j Q_k, pi an alternating form on K^*, the K-degree 1 part of (S) is
   sum_{j != k} pi_jk C_j n_kl = 0 for every l, and (L) in K-degree 2 is n_jl + n_lj = t_jl. OK.
5. Round 514 observation (binom(n-d, 2) >= d is necessary for independent forced quadrics) and the identity
   ab * cd = ac * bd of round 515: OK. Rounds 517 to 519 contain decisions and no new claim.

### Tests (audits/scripts/audit_r500_r512_twoplustwo.py, standard library, own implementation)

| command | result | agrees with |
|---|---|---|
| `table` (1 s) | deficiency histograms A: {0:1}, {0:63}, {1:630, 4:21}, {0:720, 3:675}; B: {0:1}, {0:49, 2:14}, {1:602, 4:49}, {0:688, 3:707}; 651 killers of dimension 4 for both; admissible graph shapes from the table: dim 5: (1,1,3) for B+B only; dim 6: (0,0,6), (2,1,3) [A+B], (1,1,4) and (2,1,3)/(1,2,3) [B+B] | round 507 table and shape list, exactly ((0,0,6) for A+B is excluded because A and B are not isomorphic) |
| `diag` | diagonal killer of A+A and of B+B: 64 first-order solutions, none of full rank | round 507 |
| `control` | 12 planted 3-pair decompositions on 12 variables: the planted pairing passes FO and SO in 12 of 12 | (positive control of the audit code) |
| `graph 40 1512` (about 2 min) | A+B (2,1): 40 random planes, 168 killers each, all excluded by FO. B+B (2,1): 40 random planes: 17 with 168 of 168 FO-excluded, 23 with 0 of 168; 1512 random FO-passing killers (380,160 full-rank pi): none passes SO. B+B (1,1): 12,096 distinct killers, FO excludes 10,584, the other 1,512 have 112 full-rank pi each and all fail SO | round 508 table (the (1,1) row completely; the (2,1) rows on samples over all planes, not only the orbit representatives) |
| `rank4` (8 s) | for ALL pairs of 2-dim killers (441, 1029, 2401): isotropic kernel: every one of the 35 slot choices excluded. Symplectic kernel: W is never zero; W is not a product whenever its annihilator in Lambda^2 has dimension <= 10 (81 of 252, 729 of 756, 1053 of 2268 data); undecided by the audit (annihilator of dimension 12 or 16; enumeration too slow in the time box): 171, 27, 1215 | round 509 isotropic part completely; symplectic part partly |

Two errors of my own script were caught by the control (reduction modulo K that kept the pivot variables; pairing taken
on K instead of K^*); a third (a 10 minute timeout on the symplectic enumeration) cost the time for a third file.

### Not checked (exact scope)

- Split killers and case (i) (rounds 492 to 506): about 11,000 + several thousand fixed-form SAT calls; not reproducible
  here (pysat absent). Only the case analysis and the symmetry arguments (block swap) were read.
- Rank 5 (rounds 510 to 512: FO5 / SO5): derivation read, not re-implemented.
- Symplectic rank 4 for the data with annihilator dimension 12 or 16.
- Orbit representative claims under the stabilizers (rounds 492, 504) except where the audit ran over all objects.

### Verdict

Second AI audit: no gap found in the hand arguments of rounds 500 to 519; case (ii) of R091 (graph killers) and the
isotropic half of rank 4 are confirmed by an independent solver-free program; R091 as a whole still rests on the
author's SAT runs without proof logs (split killers, case (i)) and on FO5 / SO5, which no audit has reproduced.

## Pass 2, slice 1: 2026-12-20 (run 311, checklist item 26c-18a)

Audited file: proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md, blob 83fef7524d (HEAD 1fac062 at the start of the run).
Scope: lines 1 to 131 (R077, R078, R079, R080) and the first two paragraphs of round 471, re-read line by line.
Angle of this pass (different from pass 1, which executed the reverse argument of R079 on planted lifts): each
proof rederived again by hand, then the one external input (the matrix-space theorem behind f(d) = d over a
general field, the item pass 1 left to "a later pass or a human") attacked from two sides: an exhaustive
search over F_3 and F_5 in small size, and the abstract of a second published source.

### Findings

- R077 (algebraically closed). OK. Small cases of the bound checked by hand: d = 1 gives f = 1 (a nonzero
  quadratic form takes every value, so the functional is induced by one u.u); d = 2 gives f = 2.
- R078. OK (same derivation as pass 1; the sharpening a f(a) of pass 1 stands, not needed).
- R079. OK. Rechecked in particular: R lies in W (x) S^2 Y by its definition; every element of M = im R# is
  R#(xi') with xi' a sum of f(k + rho) squares, each giving a form of rank <= rho (so <= 2 rho as claimed);
  D + M has ranks <= Theta, so P meets it in 0 and the lambda_i exist; isotropy; Witt; pure-X part. The
  components of bidegree (3,1), (1,3) are not used and need not be.
- R080. OK. B is contained in S_T because every xi vanishing on S_T vanishes on B; equality by dimension;
  injectivity of mu on S^2(B) by disjoint monomial supports.
- Round 471, R077 with f(d) = d. OK as a deduction: E + N invertible for all N in the linear space is the same
  as "the linear space E^{-1} N contains no matrix with eigenvalue -1", and since the space is closed under
  scalars, "no nonzero eigenvalue in F". The quoted bound h(h-1)/2 is the only external input.

No GAP, no ERROR. Verdict: second AI audit: no gap found (general-field versions still conditional on the
cited matrix-space theorem; see the two data below).

### Data on the cited matrix-space theorem

1. Exhaustive search (new, audits/scripts/audit_quinlan_f3_pass2.c, gcc, 5 seconds): all linear subspaces of
   M_h(F_p) in which no matrix has a nonzero eigenvalue in F_p, by depth-first search over increasing
   normalised bases.

       $ gcc -O2 -o q audits/scripts/audit_quinlan_f3_pass2.c; ./q 3 2; ./q 3 3; ./q 5 2
       p = 3, h = 2: 27 of 81 matrices have no nonzero eigenvalue in F_p
       lines inside G: 13
       largest dimension of a subspace inside G: 1 (bound h(h-1)/2 = 1)
       p = 3, h = 3: 6291 of 19683 matrices have no nonzero eigenvalue in F_p
       lines inside G: 3145
       largest dimension of a subspace inside G: 3 (bound h(h-1)/2 = 3)
         increasing normalised bases reached at depth 1: 3145, depth 2: 445200, depth 3: 66924
       p = 5, h = 2: 225 of 625 matrices have no nonzero eigenvalue in F_p
       largest dimension of a subspace inside G: 1 (bound h(h-1)/2 = 1)

   So the theorem (and with it the affine form, and R077 with f(d) = d for minimal rank h <= 3) holds over F_3
   for h <= 3 and over F_5 for h = 2, with the bound attained. A first version of the program had a bug
   (candidates inside the current span were not removed, which inflated the depth); corrected before these
   runs; the strictly upper triangular space (dimension 3) is the positive control. Not done: h = 4 over F_3,
   h = 3 over F_5 (too large for the time box).
2. Second source (fetched this run): the abstract of C. de Seguins Pazzis, "Large affine spaces of non-singular
   matrices", arXiv:1102.2493v5 (DOI 10.1090/S0002-9947-2012-05705-9), reads: "Let K be an arbitrary
   (commutative) field with at least three elements. It was recently proven that an affine subspace of M_n(K)
   consisting only of non-singular matrices must have a dimension lesser than or equal to n(n-1)/2." Every
   field of characteristic not 2 has at least three elements, so the hypothesis of round 471 is inside the
   stated range, F_3 included. Only the abstract was read (the body and Quinlan's paper were not); the abstract
   does not name the author of the "recently proven" bound. The same abstract was already noted in row 26c-5j.

### For a later pass

The body of arXiv:1102.2493 or Quinlan (2011), for the proof itself: still a job for a human. The rank
thresholds of R078 to R080 remain untested (no feasible size).

## Pass 2, slice 2: 2026-12-20 (run 311, checklist item 26c-18b)

Same blob. Scope: lines 133 to 249 (R081, R082, R083, rounds 469, 472, 473) re-read line by line against
proofs/R007_LINEAR_HARDNESS.md sections 1 to 3 (re-read). Angle: the interfaces (what R082 needs from R079 and
R081, coefficients of the instance, the explicit upper bound) by hand, and a numerical test of the one lemma
of the reverse direction that pass 1 did not execute (Lemma 2 in the polynomial ring, step 2).

### Findings

- Interface R079 / R082. OK. Q_X = Q_* is a quartic in the X variables only, the A_j are a basis of U' (so
  independent), rho_U of R079 is the relative rank of R081 (cofactors H_j in S^2 X), probes on fresh variables.
- Coefficients in {0, 1, -1}. OK, by hand: the monomials of the products (P_i + A_i)(R_i + B_i) are pairwise
  distinct; C_0 can be taken as the point with all SAT variables and all w equal to 0 (entries 0 or 1); D has
  the basis "one vector per SAT variable (entries +1 or -1 at its literal occurrences, +1 in its Boolean block)
  and one per w (+1 at its two occurrences)"; the other generators of U' are monomials; in A_j B_j the
  Y-monomial u_l v_m determines j. Remark: the claim depends on this choice of basis of D, which the text does
  not name.
- Upper bound s + k + 1 on every instance. OK: Q_* is displayed as s + 1 products (yz times C_0 is one), plus
  the k products A_j B_j.
- R081 reverse, step 2 (order: drop yZ, zZ terms; then monomials (3 anchor, x), x local other than y, z, meet
  no pattern of the criterion). OK. Lemma 2 in the polynomial ring gives more than stated: a nontrivial syzygy
  forces a nonzero combination of rank <= 2(d - 1). Tested below.
- Steps 1, 3, 4, 5 and the forward direction: re-read, same conclusions as pass 1 (which checked steps 4, 5
  with indeterminate coefficients). Sign in step 5: C_0 - sum u_i v'_i in D.
- R083. OK given the cited theorem: rank exactly 2s and hyperbolicity come from R080 applied to the projected
  lift; thresholds 32 s^2 (R080) and 2 rho (2 rho + k) (R079).
- MINOR (unchanged from pass 1, already supplied there and in the papers by runs 181, 182): the lower bound
  str >= s + k on satisfiable instances is not written in round 468.

No GAP, no ERROR. Verdict: second AI audit: no gap found (R083 conditional on the cited theorem). The reverse
direction of R081 as a whole is still not machine checked.

### Test (standard library, about a second)

audits/scripts/audit_lemma2_commutative_pass2.py: a syzygy sum_j H_j w_j = 0 exists iff the d n cubics H_j x_i
are dependent; random d-tuples of quadratic forms over F_p classified by the minimum rank m of the pencil.

    $ python3 audits/scripts/audit_lemma2_commutative_pass2.py 3 2 4 3000 1
      m = 1: [37, 2]   m = 2: [1049, 33]   m = 3: [1484, 0]   m = 4: [369, 0]     ([independent, syzygy])
    syzygy with m > 2(d-1) = 2: NONE
    $ python3 audits/scripts/audit_lemma2_commutative_pass2.py 5 2 4 2000 2
      m = 1: [5, 0]   m = 2: [590, 3]   m = 3: [1035, 0]   m = 4: [366, 0]
    $ python3 audits/scripts/audit_lemma2_commutative_pass2.py 3 3 5 1500 3
      m = 1: [3, 0]   m = 2: [451, 16]   m = 3: [413, 0]   m = 4: [611, 0]   m = 5: [2, 0]
    planted control (H_1 = x1 x2, H_2 = -x0 x2): min rank 2, dependent: True   (all three runs)

Limits: small sizes; for d = 3 the sample has few tuples with m in the range 3, 4 that would separate the
bound 2(d - 1) = 4 from a smaller one (no syzygy was seen above m = 2).

### For a later pass

A scaled machine run of the whole reverse direction of R081 (steps 1 to 5 on a planted relative decomposition).

## Pass 2, slice 3: 2026-12-20 (run 312, checklist item 26c-18c)

Audited blob: 83fef7524d (unchanged since pass 2 of slices 1 and 2). Scope: lines 251 to 461 (rounds 474 to
486: R084, R085, R086, R087 and the negative notes), read again line by line; proofs/HALF_DIMENSION.md read
completely with F_q, q = 2^k, in mind. Angle of this pass: rederive R084, R085 and the accounting without the
pass 1 notes, and produce the datum pass 1 asked for (R004 / H4 over F_4).

### Findings

- R084. OK. Rederived. ">=": the l_i of a minimal decomposition cut out V' of codimension <= a; shrink V' to
  codimension exactly a (restriction does not increase S_{2,2}). "<=": f - f o pi lies in the ideal of the a
  coordinates defining V' (identity of polynomials), and S_{2,2}(f o pi) <= S_{2,2}(f|V') by pull-back.
- R085. OK. Rederived, with the interface to R079 (lines 78 to 106): the rank in R079 is the rank of a quadratic
  form in S^2 Y; an element of the ideal of <= a linear forms has rank <= 2a; restriction to codimension <= a
  lowers rank by <= 2a; Theta depends on k through f(k + rho) and is used with k' <= k. Accounting: the open
  robustness statement rho_{U|X'} >= 2s + 1 - 2(a' - delta) together with rho_{U|X'} <= 2b - 2k + 2 delta gives
  2(a + b) >= 2s + 2k + 1 + 2(a - a'), hence a + b >= s + k + 1. Correct as a conditional statement.
- R086, R087. OK (conditional as stated). theta is an algebra homomorphism over every field of characteristic
  two; mu is defined on Lambda^2 E because F^2 = 0; H2, H4 (iii), (iv): the three counts hold with q in place
  of 2 (q^n - q^{n-1} >= q^{n-1} needs only q >= 2). No new remark beyond pass 1 (quadratic budget with the
  disjoint-block anchor; MINOR on the bias sentence of round 484, which still stands).
- Negative notes (rounds 476, 479, 480, 484, 486): read; nothing claimed.

No GAP, no ERROR. Verdict: second AI audit: no gap found (R086, R087 conditional as stated).

### Test: R004 (t = 1) and H4 (r = 2) over F_4 (item of pass 1 closed in this form)

    $ python3 audits/scripts/audit_r087_f4_pass2.py          # standard library, 5 s
    Part A: kernel = <c1, c2> in 80 of 80 pencils; Part B: nullity 3 in 80 of 80
    structured n = 12 (c1 of rank exactly 10): 10 of 10 pencils with kernel dim 2 and nullity 3
    control (ranks 4, n = 8): Part A kernel dim 10 Part B nullity 11
    control (one element of rank 4, four of rank 10, n = 10): Part A kernel dim 6 Part B nullity 7

Part A: for c1, c2 in Lambda^2 F_4^n (n = 10, 11, 12) with every nonzero F_4-combination of rank > 8 and
Q = c1 c2, the kernel of c -> c Q on Lambda^2 is exactly <c1, c2>; since c3 c4 = Q implies c3 Q = c4 Q = 0, every
second decomposition has the same lift c1 ^ c2: R004 for t = 1 over F_4 on these 90 instances. Part B: the
solutions of c1 d1 + c2 d2 = 0 are exactly d = M c with M symmetric (the linear form of H4 for r = 2, see
AUDIT_HALF_DIMENSION.md). The second control shows the hypothesis is used over F_4 itself: one F_4-combination of
rank 4 is enough to enlarge both kernels. Scope: random pencils, not exhaustive; t = 1 and r = 2 only.

### For a later pass

R004 for t = 2 over F_4 has no feasible test (n >= 18). The whole chain R087 still has no end-to-end instance.

## Pass 2, slice 4: 2026-12-20 (run 312, checklist item 26c-18d-1)

Same blob. Scope: lines 463 to 678 (rounds 487 to 499), read again line by line. Angle of this pass (item left
by pass 1): derive the first-order and second-order tests by hand and implement them independently of
experiments/s22 (pass 1 had re-run the author's code), on ALL killers from the brute-force enumerator instead of
the candidate list of r488.decide. SAT-dependent rows remain out of scope (no solver).

### Derivation (by the auditor; no gauge to a symplectic basis)

A 2-pair decomposition of a cubic S: (L) l1 B1 + m1 A1 + l2 B2 + m2 A2 = S, (S) A1 B1 + A2 B2 = 0. If the four
forms are independent they span a 4-dimensional killer K. Let z be any basis of K, f = M z, and
Q = M^T (B1, A1, B2, A2). Then (L) sum_j z_j Q_j = S and (S) sum_{j<k} pi_jk Q_j Q_k = 0 with
pi = M^{-1} J M^{-T}, alternating of full rank (squares vanish in E, so only the alternating part of the pairing
matters); every full-rank alternating pi occurs (28 matrices). Choose a complement W and grade by K-degree:
Q_j = C_j + sum_l z_l n_jl + (K-quadratic), C_j in Lambda^2 W, n_jl in W.

    (L1)  S_1 = sum_j z_j C_j                        defines the C_j
    (L2)  n_jl + n_lj = t_jl (j < l)                 S_2 = sum_{j<l} z_j z_l t_jl
    (S0)  sum_{j<k} pi_jk C_j C_k = 0 in Lambda^4 W                              first order (Lemma FO)
    (S1)  for every l:  sum_k D_k n_kl = 0 in Lambda^3 W,  D_k = sum_j pi_jk C_j  second order

In the symplectic basis of the file (pi = J) this is exactly the system of round 493: "(L) in K-degree 2 gives
n_jl + n_lj = coefficients of T; (S) in K-degree 1 gives sum_k C_{2k+1} n_{2k,l} + C_{2k} n_{2k+1,l} = 0". The
diagonal unknowns n_ll occur in (S1) and not in (L2), which is the bug the author reports having fixed in
round 493. The rank-3 systems of rounds 489 (FO3) and 499 (SO3) were rederived the same way from
(L) m1 A1 + l2 B2 + m2 A2 = S, (S) A1 B1 + A2 B2 = 0: both agree with the text.

### Findings

- Rounds 488, 489: every nonzero form of <x,u,v> kills xuv, and a product of three independent forms of
  <x,u,v> is xuv (determinant 1 over F_2). OK.
- Round 490: orbit sizes add up to 2^20 (checked by hand); GL-invariance of s. OK.
- Round 496: dimension count (a >= 2, b >= 1, so c <= 1 for zero reductions) OK; coverage was confirmed by brute
  force in pass 1 and the same brute-force lists are the input of the test below.
- Rounds 493, 498: the second-order test is a correct necessary condition (derivation above), and the
  independent implementation reproduces the outcome of the round 498 table on the full killer lists:

| case | 4-dim killers (all) | no full-rank pi passes (S0) | excluded by (S1) | survivors | file (representatives up to GL_3) |
|---|---|---|---|---|---|
| R090, three xuv | 23079 | 12789 | 10290 | 0 | 5411: 3843 / 1568 / 0 |
| R088 orbit 166656 | 11487 | 9135 | 2352 | 0 | 1305 / 378 / 0 |
| R089 class 3 | 15967 | 13825 | 2142 | 0 | 2263 / 332 / 0 |
| R089 class 6 | 7371 | 7035 | 336 | 0 | 1005 / 54 / 0 |
| R089 class 7 | 10171 | 4144 | 5194 | 833 = 7 x 119 | 736 / 756 / 119 |
| R089 class 9 | 4557 | 4557 | 0 | 0 | 651 / 0 / 0 |
| R089 class 10 | 4375 | 4263 | 112 | 0 | 609 / 18 / 0 |

  The first three numeric columns are not comparable with the file's (all killers here, a redundant list of
  GL_3-representatives there); the survivor column is, and it agrees in all seven cases (class 9: 4557 = 7 x 651,
  class 7: 833 = 7 x 119). So "no 2-pair decomposition with four independent forms" is now confirmed for R090,
  orbit 166656 and classes 3, 6, 9, 10 by a program that shares no code and no candidate generation with the
  author's. With the hand proof of pass 1 for forms of rank 3 (FO3) and the absence of killers of dimension <= 2,
  R090 and the orbit 166656 row of R088 no longer depend on the author's scripts at all.
- R089 class 7: the 833 surviving killers (784 with 4 surviving pi out of 4, 49 with 12 out of 12) are not
  settled by first and second order; they rest on the author's SAT runs, as the file says. Data for a later
  pass: the affine solution space of (L2), (S1) has dimension 18 (3136 pairs (K, pi)) or 30 (588 pairs). The
  third-order step is: K-quadratic parts q_jlm (24 bits), (L3) 4 equations, (S2) for l < m:
  sum_{j<k} pi_jk (C_j q_klm + C_k q_jlm + n_jl n_km + n_jm n_kl) = 0, quadratic in n; so it is an enumeration
  over 2^18 resp. 2^30 values of n, not linear algebra. Not done.
- Rounds 487, 489, 491 (plain SAT rows, random sweeps), 492 to 495, 497: records of solver runs; read only.

No GAP, no ERROR. Verdict: R090 and R088 (s = 2 rows): second AI audit: no gap found (rank-4 part now
confirmed by independent code); R089 class 7 and all s <= 1 rows still rest on unreproduced SAT runs.

### Tests (standard library and gcc; 25 s per case at most)

    $ python3 audits/scripts/audit_r498_so_pass2.py control
    positive control: planted 2-pair decompositions on K = <x0..x3>, 9 variables: 300 of 300 pass FO and SO
    negative control x0 x4 x5 + x1 x6 x7 on K = <x0..x3> (hand: FO needs pi_01 = 0, so 28 - 16 = 12 pass FO): (12, 12)
    $ for c in xuv3 A class3 class6 class7 class9 class10; do python3 audits/scripts/audit_r498_so_pass2.py $c; done
    xuv3 ...: 4-dim killers (brute force) 23079 | excluded by FO 12789 | excluded by SO 10290 | survivors 0
      histogram (full-rank pi passing FO, passing FO and SO): [((0, 0), 12789), ((4, 0), 9261), ((12, 0), 1029)]
    A ...: 11487 | 9135 | 2352 | survivors 0          [((0, 0), 9135), ((4, 0), 2205), ((12, 0), 147)]
    class3 ...: 15967 | 13825 | 2142 | survivors 0    [((0, 0), 13825), ((4, 0), 1953), ((12, 0), 189)]
    class6 ...: 7371 | 7035 | 336 | survivors 0       [((0, 0), 7035), ((4, 0), 315), ((12, 0), 21)]
    class7 ...: 10171 | 4144 | 5194 | survivors 833   [((0, 0), 4144), ((4, 0), 4704), ((4, 4), 784), ((12, 0), 441), ((12, 12), 49), ((28, 0), 49)]
    class9 ...: 4557 | 4557 | 0 | survivors 0         [((0, 0), 4557)]
    class10 ...: 4375 | 4263 | 112 | survivors 0      [((0, 0), 4263), ((4, 0), 105), ((12, 0), 7)]

Limits of the test: the positive control plants decompositions of three special shapes on a coordinate killer
(it guards against a too strict test; a too lenient test cannot produce a false exclusion). Orbit 357120 of
R088 (T = 045 + 123) plus xuv is the case "xuv3". SO3 (round 499) was rederived, not re-implemented.

### For a later pass

R089 class 7 without a solver: the third-order enumeration described above in C (2^18 per pair is feasible;
the 588 pairs with a 30-dimensional space need a reduction first, e.g. by the stabilizer of (K, pi)). The plain
SAT rows (s <= 1 orbits plus xuv) could be replaced by the same FO / rank <= 1 analysis with one pair.

## Pass 2, slice 5: 2026-12-20 (run 313, checklist item 26c-18d-2)

Audited blob 83fef7524d (the blob of run 312; all commits touching the file since run 54 are auditor commits).
Scope: lines 680 to 942 (rounds 500 to 519) read again line by line. Angle of this pass (the two items left by
pass 1 that need no solver): (1) finish the symplectic half of rank 4 (round 509); (2) re-implement FO5 / SO5 of
rounds 510 to 512 independently. Out of scope as before (no SAT solver): split rank-6 killers (rounds 492 to 495)
and case (i) (rounds 500 to 506).

### Rederived by hand in this pass

- Case list for rank 6: zero reductions give (a, b, c) with a, b >= 2: split (2,4), (3,3), (4,2) and non-split
  (2,3,1), (3,2,1), (2,2,2). Counts: a 5-dim split killer has 127 one-vector superspaces, 15 + 7 split, 105 not
  (table of round 500: 210 = 2 x 105, 315 = 3 x 105, in agreement with 2 resp. 3 classes of 3-dim killers of A
  resp. B in the table of round 514); for w = w1 + w2 with w_i not in K_i the intersections K cap V_i do not grow.
  Shape (2,2): [8,2]_2 = 10,795 superspaces, of which 35 + 35 + 15 x 15 = 295 are split, 10,500 not (round 503). OK.
- Round 504: 166656 x 120960 = 357120 x 56448 = |GL_6(F_2)| = 20,158,709,760; 120960 / 21 = 5760,
  56448 / 49 = 1152. OK.
- Round 507: ideal(K-bar) cap Lambda(F) = ideal of K-bar cap F (adapted basis); a killer of e1e2e3 + f1f2f3 meeting
  both sides trivially is a graph of some theta in GL_3 and every theta works (determinant 1). Round 508, shape
  (1,1): the extra vector w runs over 127 - 31 - 31 + 7 = 72 classes modulo G_theta (those with trivial side
  intersections), and K-bar cap F = G_theta exactly, so the 168 x 72 = 12,096 killers are distinct. OK.
- Round 509: a plane of a symplectic space is isotropic or nondegenerate; the image of Stab(N) in GL(F^6 / N) is
  the full stabilizer of the plane N-perp / N (isotropic N: invariant = the plane <l3, m3>, 35 choices) resp.
  Sp(N-perp) (symplectic N: invariant = a nondegenerate alternating form, 28 choices). OK.
- Rounds 510 to 512, rank 5, basis-free (no symplectic basis). With l1 = 0, f = (m1, l2, m2, l3, m3) = M z,
  T = sum z_j Q_j: (S) reads (sum_j u_j Q_j) B1 + sum_{j<k} rho_jk Q_j Q_k = 0, u = first row of M^{-T},
  rho = N^T J N of rank 4 with radical r, u.r = 1. The gauge m1 -> m1 + p fixes u and moves r through the 16 vectors
  with u.r = 1: 31 x 28 classes per killer, the (hyperplane, pi) of the file. Grading:
  (S0) D0 b0 + sum rho_jk C_j C_k = 0 with D0 = sum u_j C_j; (L2) n_jl + n_lj = t_jl;
  (S1) D0 beta_l + (sum_j u_j n_jl) b0 + sum_{j != k} rho_jk C_j n_kl = 0 for every l. In the coordinates of the
  file (u = e_0, rho = J on z_1..z_4) this is the system of round 511. OK.
- Round 512: no killer of dimension <= 3; dimension 4 only (2,2) split; dimension 5: (2,3), (3,2), (2,2,1),
  and (1,1,3) for B+B: 259 = 255 + 2 + 2, 260 = 255 + 3 + 2, 429 = 255 + 3 + 3 + 168. OK.

### Findings

- MINOR (record keeping). Round 511 quotes "1913 hyperplane choices by FO5, 1152 (P, pi) by SO5" for A+A and
  round 512 "FO5 3208 hyperplane choices" for B+B. These are the summary lines of single partial runs
  (r511_AA5_part2.txt; r512_BB5_q0.txt / q1.txt), not totals. Adding the per-killer lines of the archived outputs
  (each killer index once) gives A+A 7261 / 3072, A+B 6160 / 9168, B+B 10699 / 13536 (259, 260, 429 killers:
  the index sets are complete, as round 512 says). Noted in an auditor revision of the proof file; no conclusion
  changes.
- Rank 5: confirmed. The independent program gives, for all three pairs, no surviving class and no b0 space over
  the cap, and reproduces the three pairs of totals above exactly (with other representatives of the split (2,3) /
  (3,2) killers and another gauge representative than the author's).
- Rank 4, symplectic kernel: confirmed completely (pass 1 had left the annihilator dimensions 12 and 16).
- No GAP, no ERROR.

### Tests (standard library and gcc)

    $ python3 -B audits/scripts/audit_r509_symp_pass2.py control
    planted products recognised: 188 of 188
    non-product controls: annihilator dimensions [16, 12, 14], C says [0, 0, 1]
    agreement with the Python test of pass 1 on 60 random W (annihilator <= 8): True; products among them: 0
    (the third control, q1 q2 + q1 q3 + q2 q3 = (q1 + q3)(q2 + q3), is a product: the program is right)
    $ python3 -B audits/scripts/audit_r509_symp_pass2.py run            # 2 s
    A+A: 441 killer pairs x 28 forms = 12348 data, 109 distinct W; W = 0: 0; annihilator dimensions {0: 36, 12: 48, 16: 25}; W a product of two quadrics: 0 of 109
    A+B: 1029 killer pairs x 28 forms = 28812 data, 109 distinct W; W = 0: 0; annihilator dimensions {0: 12, 4: 48, 8: 48, 16: 1}; W a product of two quadrics: 0 of 109
    B+B: 2401 killer pairs x 28 forms = 67228 data, 109 distinct W; W = 0: 0; annihilator dimensions {0: 4, 8: 48, 12: 48, 16: 9}; W a product of two quadrics: 0 of 109
    $ python3 -B audits/scripts/audit_r511_rank5_pass2.py control
    planted rank-5 decompositions passing FO5 and SO5: 4 of 8   (the other 4 have A1 = 0, b0 space 2^21 over the cap: not informative; none wrongly excluded)
    negative control x0x5x6 + x1x7x8: classes 868, FO5-excluded 112, disagreement with the hand criterion: 0
    $ for p in AA AB BB; do python3 -B audits/scripts/audit_r511_rank5_pass2.py run $p 500 1; done    # 4 s, 101 s, 364 s
    A+A rank 5: killers processed 259 of 259; classes (hyperplane, pi) 224812; FO5-excluded 221740; SO5-excluded 3072; SURVIVORS 0; over cap 0; hyperplanes with every pi FO5-excluded 7261
    A+B rank 5: killers processed 260 of 260; classes 225680; FO5-excluded 216512; SO5-excluded 9168; SURVIVORS 0; over cap 0; hyperplanes with every pi FO5-excluded 6160
    B+B rank 5: killers processed 429 of 429; classes 372372; FO5-excluded 358836; SO5-excluded 13536; SURVIVORS 0; over cap 0; hyperplanes with every pi FO5-excluded 10699
      (B+B graph (1,1,3): 168 killers, all 145,824 classes excluded by FO5)
    $ python3 -B audits/scripts/audit_r511_rank5_pass2.py gauge
    split(2,3) fq-rank 2: classes 13888, FO5 12352, SO5 1536 (= 16 x 96), pass 0
    gauge check: hyperplanes whose number of excluded forms depends on the radical: 0 of 124

The number 109 = 1 + 4 x 27 would be explained by two different spans of forced quadrics on each side with
W = x0123 + x4567 common to the four pairs of spans; this explanation was not checked.

Limits: the split (2,3) / (3,2) killers of the rank-5 run are one random 3-dim killer per forced-quadric-rank
class (classes of sizes 315, 360 for A and 98, 441, 168 for B); that these classes are single orbits of the
stabilizer is the author's claim (r492), consistent with the equal totals but not verified. The positive control
does not isolate a too lenient test (which could not cause a false exclusion anyway).

### Verdict

Second AI audit: no gap found. Of R091, case (ii), rank 4 (both kernels) and rank 5 are now confirmed by
independent solver-free programs; the split rank-6 killers and case (i) still rest on the author's fixed-form SAT
runs without proof logs.

### For a later pass

Split rank-6 killers and case (i): FO / SO are linear and can be re-run on all of them with
audit_r500_r512_twoplustwo.py (functions fo, so); the SO survivors then need an exhaustive search replacing the
fixed-form SAT (a third-order step as described in Pass 2, slice 4), or a SAT solver with proof logs. Orbit
representatives of rounds 492 and 504 (37 split killers; 8 / 26 / 32 superspace classes) by an own orbit
computation.
