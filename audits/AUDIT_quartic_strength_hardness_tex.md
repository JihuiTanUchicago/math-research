# Audit of papers/quartic_strength_hardness.tex

## Pass 1, 2026-12-12 (run 181): the whole paper (141 lines), against rounds 462 to 475 of proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md (R077 to R083)

Audited blob: 44bae05fc5 (before the auditor revision). The source notes were audited in runs 49, 50 (rows 26c-18a,
26c-18b: no gap found). This pass reads the paper as a compressed text of its own: every proof was rederived by
hand from the paper alone, without the notes. No new program was written (the forward direction and the guard
table were machine checked in run 50; nothing in the paper changes them).

### Findings

- Section 2, first lines. MINOR (wording, not changed): 'a symmetric tensor of rank rho is a sum of rho squares'
  holds with coefficients, T = sum c_j Phi_j (x) Phi_j, over a field that is not quadratically closed; the paper
  says so only inside the proof of Lemma 2 ('we display c_j = 1'). In the proof of Theorem 3 the form Omega is then
  diag(1 / c_j) instead of the standard form; Witt's theorem and the last line are unaffected.
- Lemma 1 (dual representatives). OK. General field: the affine space E + N consists of invertible matrices,
  so E^{-1}N has no nonzero eigenvalue in k, and the cited bound h(h-1)/2 gives h <= d. (a.c.): nilpotent,
  tr(NM) = 0 on the space (char != 2), totally isotropic, h(h+1) <= 4d. The citation: what the proof needs is
  exactly 'an affine space of nonsingular h x h matrices has dimension <= h(h-1)/2'. This run obtained the
  abstract of C. de Seguins Pazzis, Large affine spaces of non-singular matrices (arXiv:1102.2493v5): it states
  this bound for affine subspaces of M_n(K), K an arbitrary field with at least three elements, as 'recently
  proven' (and classifies the equality case). Fields of characteristic != 2 have at least three elements, so the
  scope fits; the abstract of Quinlan's paper itself could not be obtained (the repository page shows metadata
  only). The citation is therefore corroborated by a second source at the level of abstracts, still not read
  in full.
- Lemma 2 (kernel bound). OK (second derivative of sum Phi_j^2 = 0; rank <= 2a per square functional).
- Theorem 3 (forcing). OK, every line rederived: pure-Y part gives K in ker mu; S^2X (x) S^2Y is the space of
  forms of bidegree (2,2), so the tensor identity for the (2,2) part is legitimate; (id (x) lambda_i) R = 0
  because lambda_i vanishes on im R#; Omega(h_i, h_l) = 4 (lambda_i (x) lambda_l)(K) = 0; hyperbolic splitting.
  If the lift has rank rho' < rho the same proof gives rho' - 2k (thresholds are monotone).
- Probes. OK (rows z^j g(z), rank l, form of rank 2l).
- Proposition 4 (anchor). OK (B inside S_T by the rank gap, equality by dimension, injectivity of mu on S^2(B)
  by supports on blocks).
- Theorem 5 (relative construction), forward direction. OK, all eight cross terms checked against the generators.
- Theorem 5, converse. OK. Each of the five steps was expanded:
  (1) every generator of U' contains a non-anchor variable, so the restriction is a lift of Q_Z;
  (2) linear syzygy: if sum B_m l_m = 0 with linear forms l_m not all zero, then modulo all but one of a basis of
      their span a nonzero element of B lies in an ideal of at most 2s - 1 linear forms, so has rank <= 4s - 2,
      against 2l > 4s; the coordinates y, z are rightly excluded (y Z S^2Z lies in the ideal);
  (3) MINOR: the symbol U'_0 is not defined in the paper. The (2 anchor, 2 local) part of the ideal is
      (U'_0 + y Loc + z Loc) (x) S^2Z, where U'_0 is the span of the generators without anchor variables and Loc
      the local linear forms; with this reading the stated normal form of F_i, G_i modulo U' follows (the terms
      y a(Z), z a'(Z) lie in yZ + zZ, and y^2, z^2 lie in U');
  (4) the four monomials have exactly the stated coefficients (no other product of the normal form contains
      exactly one of y, z together with that guard pair), and a monomial with one output variable is in the
      support of an ideal element only through a monomial generator (multiples of D have two outputs);
  (5) with guards and anchors set to 0 the coefficient of yz is C_0 - sum (u_i v'_i + u'_i v_i) on outputs; step
      (4) gives v_i = u'_i = 0 on outputs, u_i in <c_i, d_i>, v'_i in <a_i, b_i>, which is the formula of the paper.
- Proof of Theorem 1. GAP (one missing line), repaired in the tex. Theorem 1 states str(f) = t on satisfiable
  instances, and the text proved only str <= s + k there. Added sentence: str < s + k would give
  rho <= 2s + 2k - 2, Theorem 3 a lift of rank <= 2s - 2 of Q_* modulo U'S^2, and its restriction to the anchor
  variables a lift of Q_Z of rank < 2s, against Proposition 4. (The same line was supplied for the notes in
  run 50; it had not reached the paper.) NP-hardness of the decision problem does not depend on it.
- Proof of Theorem 1, sizes. OK: k = dim U' = O(s l); 'Theta(2s + 2k) = O(k^{3/2})' in the first sentence is
  the algebraically closed value, the general value O(k^2) is given two lines later. The 's + k + 1 products'
  of the unsatisfiable case are the s block products, yz C_0 and the k probe products. Coefficients in
  {0, +-1}: every matrix entry contains at most one parameter, so the basis elements of D have coefficients +-1
  on distinct monomials.

### Verdict of pass 1

second AI audit: gap repaired (one sentence added in the proof of Theorem 1, marked by a comment line). All
other statements: no gap found; general-field statements remain conditional on the cited matrix-space bound.
The tex compiles with pdflatex (4 pages). Not covered: papers/quartic_strength_hardness_full.tex.

## Pass 2, 2026-12-21 (run 339): the whole paper again (144 lines), new angle: the forcing proof executed on data

Audited blob: c60e8ecced (the paper after the auditor sentence of run 181; unchanged since). Scope: all 144 lines
read from disk; every proof rederived by hand from the paper alone, without the notes and before rereading pass 1.
New in this pass: a program that executes the proof of Theorem 3 and a brute-force test of Lemma 1.

### Findings by statement

- Section 2, first lines. OK. rho(f) <= 2 str(f); over an algebraically closed field squares pair up, so
  str = ceil(rho / 2). (MINOR of pass 1 on the coefficients c_j stands.)
- Lemma 1 (dual representatives). OK. General field: the extensions L^T (E + N) L form an affine space of matrices
  of rank h, hence I + t E^{-1} N is invertible for every t and the linear space E^{-1} N has no nonzero eigenvalue
  in k; with the cited bound h(h-1)/2 this gives h(h+1)/2 - d <= h(h-1)/2, h <= d. (a.c.): det(I + tN) has no
  root, N nilpotent, tr(NM) = 0 on the space by polarization (2 invertible), the trace form on S_h is
  nondegenerate (2 invertible), so dim <= h(h+1)/4 and h(h+1) <= 4d. Still CONDITIONAL on the cited bound for
  the general field. Brute force over F_3 (below): no failure.
- Lemma 2 (kernel bound). OK. MINOR (not changed, the paper's bound is weaker and true): functionals are
  represented by sums of squares u_i . u_i, and for u = v the right side is - sum_j c_j (d_u Phi_j)^2, of rank <= a,
  so the support has ranks <= a f(a), not only 2a f(a). Tested: rank K#(u.u) <= rank K on all samples.
- Theorem 3 (forcing). OK. Points checked again with a hostile eye: (i) lambda_i exists exactly because
  span(B_i) meets D + M in 0, and ranks in D + M are <= 2 rho f(rho) + 2 rho f(k + rho) = Theta(rho);
  (ii) (id (x) lambda_i) R = 0 since lambda_i kills im R#; (iii) with coefficients c_j the vector is
  h_i = 2 sum_j c_j lambda_i(beta_j) e_j and Omega = diag(1 / c_j); Omega(h_i, h_l) = 4 (lambda_i (x) lambda_l)(K) = 0;
  (iv) the h_i are independent because the A_i are; (v) the final formula, including the factor 2, was multiplied
  out by the program. Remark (not in the paper): some rank hypothesis is necessary; k = 2, A_i = x_i^2,
  B_1 = y_1^2, B_2 = - y_2^2 gives Q-hat = (x_1 y_1)^2 - (x_2 y_2)^2 with rho = 2 < 2k and Q_X = 0.
- Probes. OK; rank 2 l of every nonzero combination confirmed over F_3, F_5, F_7 for (l, k) = (3, 2), (4, 3), (2, 1).
- Proposition 4 (anchor). OK. (xi (x) id) K = - T_0#(xi) for xi vanishing on S_T; it lies in B and in supp K,
  whose ranks are <= 8 s f(4s) < 2 l; so B is inside S_T, equality by dimension; mu is injective on S^2(B)
  (the products P_i P_j, P_i R_j, R_i R_j, squares included, are nonzero with pairwise disjoint supports).
- Theorem 5, forward. OK: the eight cross terms of F_i G_i against the generators; yz (C_0 - sum u_i v_i) in yz D.
- Theorem 5, converse. OK, steps (1) to (5) expanded independently; the result agrees with pass 1. Details that a
  reader needs and the paper leaves implicit: step (1) gives dim H = 2s exactly and the isometry with (B, T_0^{-1});
  step (3) uses step (2) (no anchor x local terms other than y Z, z Z, which lie in U'), and y^2, z^2 in U';
  in step (4) u_i(x) = 0 also for outputs x of the other blocks (the monomial y r_i s_i x is in the ideal only for
  x in {c_i, d_i}), which is what makes the matrices of step (5) block matrices.
  MINOR (not changed): 'v local' is not defined; it must mean every non-anchor variable, y and z included
  (y^2, z^2 in U' is used in step (3)). Together with the undefined U'_0 of pass 1 this is one definition line.
- Proof of Theorem 1. OK, including the sentence added in run 181 (Theta is monotone, so the probes serve for
  rho = 2s + 2k - 2 as well). Counting: s + k products on satisfiable instances, s + 1 + k on the others.
  Coefficients: Q_* has coefficients 0, 1 (C_0 has entries 0, 1); the basis of D has entries +-1 on distinct
  monomials; the monomials of A_i B_i are distinct for distinct i (the probes B_i have pairwise disjoint supports)
  and disjoint from Q_*; so Q-hat has coefficients in {0, +-1}.
- Introduction. NOT CHECKED: the statements attributed to arXiv:2607.02241 (the page fetch was not permitted in
  this unattended run; the paper appeared after the auditor's knowledge cutoff).

### Tests run

    cd audits/scripts && python3 audit_quartic_paper_pass2_force.py      (11 s)

Planted lift of Q-hat = Q_X + sum A_i B_i: T_0 (rank r0, random coefficients), the k products A_i (B_i - H_i), a
kernel element with mixed parts (gamma_1^2 - gamma_2^2 - a^2 + b^2 = 0) and a pure-Y kernel element (four squares),
then a random change of basis of H, so that Omega is a general nondegenerate form and every psi_j has all three
parts. The program checks mu(T) = Q-hat, K in ker mu, the tensor identity of the (2,2) part, R in W (x) S^2Y,
solves for lambda_i, checks A_i = alpha(h_i) and Omega(h_i, h_l) = 0, builds h'_i and H_0, and multiplies out
Q_X = 2 sum A_i alpha(h'_i) + mu((alpha (x) alpha) Omega_0^{-1}). Output (12 instances per line):

    p=3 nx=4 ell=3 k=2 r0=1 extraY=0: executed 12 of 12 ... rho=13 rank K in [4], dim M in [1], max rank K#(u.u)=2
    p=3 nx=4 ell=3 k=2 r0=2 extraY=3: executed 12 of 12 ... rho=14
    p=3 nx=5 ell=4 k=3 r0=2 extraY=2: executed 12 of 12 ... rho=16
    p=3 nx=4 ell=2 k=1 r0=3 extraY=4: executed 11 of 12 (hypothesis span(B) cap (D+M) = 0 fails in 1); rho=13
    p=5: 12, 12, 12, 12 of 12        p=7: 11 (hypothesis fails in 1), 12, 12, 12 of 12
    Lemma 1 over F_3: n=3 d=2, 66066 families of functionals, 261 matrices of rank <= d, failures 0
    Lemma 1 over F_3: n=4 d=2, 150 families of functionals, 2421 matrices of rank <= d, failures 0
    Lemma 1 over F_3: n=4 d=3, 150 families of functionals, 21141 matrices of rank <= d, failures 0

So 142 of 144 instances were executed with every assertion exact; in the other 2 the probes are too small for the
planted kernel parts (span(B) meets D + M), which the program detects and which is outside the hypothesis.
(For n = 3, d = 2 the 66066 ordered-normalised pairs cover each of the 11011 planes of functionals several times.)
Limits of the test: rank K = 4 and dim M = 1 in all instances; the rank thresholds themselves (Theta, 8 s f(4s))
are far beyond brute force and are checked by hand only; the (a.c.) half of Lemma 1 has no numerical test.

### Verdict of pass 2

second AI audit: no gap found (the gap of pass 1 stays repaired). General-field statements remain conditional on
the cited bound for spaces of matrices; the literature claims of the introduction are unchecked. Two MINOR, paper
not touched. The proof that most deserves a human reader in this paper is the converse of Theorem 5 (steps (1) to
(5) are compressed to one paragraph and have no machine check beyond the coefficient table of run 50).
