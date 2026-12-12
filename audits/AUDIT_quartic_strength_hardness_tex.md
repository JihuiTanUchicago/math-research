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
