# Audit of papers/quartic_strength_hardness_full.tex

## Pass 1, 2026-12-12 (run 182): the whole paper (313 lines, 8 pages), read as a text of its own

Audited blob: 4861ff4 (before the auditor revision; last research commit touching the file is older than
f076111). Companion audits: audits/AUDIT_quartic_strength_hardness_tex.md (short version, run 181), rows 26c-18a
to 26c-18c of audits/STATUS.md (source notes, rounds 462 to 482 of proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md).
Every proof of Sections 2 to 7 was rederived line by line from this tex alone. Section 8 (characteristic two) was
read for its logic only; it is conditional by its own statement (R007, R087; see row 26c-18c).

Section 2 to 7 of this paper are copied verbatim (heading levels apart) as Section 2 of
papers/strength_hardness_survey.tex (checked by diff: no other difference), so the findings and both repairs
below apply to the survey as well and were made in both files.

### Findings by statement

- Lemma 2.2 (rho <= 2 str; hyperbolic lifts). OK.
- Lemma 3.1 (dual representatives). OK. E + tN invertible for all t gives: E^{-1}N has no nonzero eigenvalue in F;
  the cited bound h(h-1)/2 for such linear spaces (Quinlan) gives h <= d. Algebraically closed case: nilpotent,
  tr(NN') = 0 by polarisation (char != 2), totally isotropic for a nondegenerate form on S_h. The citation is still
  not read in full (see the audit of the short version: corroborated by the abstract of arXiv:1102.2493 for
  fields with at least three elements). Conditional on it for general fields; unconditional for algebraically
  closed fields.
- Lemma 3.2 (kernel bound). OK: second derivative of sum c_j Phi_j^2 = 0; K^sharp(u.u) has rank <= 2a; a functional
  on supp K is the restriction of a sum of f_F(a) squares.
- Theorem 4.1 (forcing). OK, with one MINOR repaired: the statement says rho(Qhat) <= rho, the proof starts 'let T
  be a lift of rank rho'. A lift of smaller rank rho' is covered by the same proof because Theta is nondecreasing;
  one sentence added at the end of the proof (needed below for the lower bound on satisfiable instances).
  Checked: R lies in W (x) S^2Y with W = U + im alpha; (u.v (x) id)R is a multiple of
  sum c_j d_u gamma_j d_v gamma_j; D and M are linear spaces, so D + M consists of forms of rank <= Theta(rho);
  Omega(h_i, h_l) = 4 (lambda_i (x) lambda_l)(K) = 0; pure-X part after the Witt splitting.
- Lemma 4.2 (probes). OK (rows z^j g(z)).
- Proposition 5.1 (anchor). OK: rank of K = T - T_0 at most 4s, supp K has ranks <= 8s f_F(4s) < 2l, so a
  functional vanishing on supp T vanishes on B; equality by dimension; mu injective on S^2(B) by block supports.
- Lemma 6.1 (rank-one encoding). OK; tested on a grid of non-Boolean values (script below).
- Lemma 6.2 (ideal criterion). OK.
- Theorem 6.3, satisfiable direction. OK; machine checked with explicit cofactors (script below).
- Theorem 6.3, unsatisfiable direction. OK. The points the previous pass asked about:
  Step 3 defines U'_0 (span of D, the four monomial generators of each block, squares of local variables other
  than y, z) and says why the other generators do not contribute in the (2 anchor, 2 local, no y, z) component;
  the y, z terms of the local parts are then put in the normal form y u_i + z u'_i + alpha_i yz (y^2, z^2 are in
  U'), and Step 4 carries alpha_i, beta_i through (they only occur in yz times A_i, B_i, which vanish when the
  guards are set to 0 in Step 5). Step 2 uses Lemma 6.4 with d = 2s: ranks > 4s are implied by 2l > 8s f_F(4s).
  Step 4 table: each of the four monomials has a single source; membership in the kinds of Lemma 6.2 as stated.
  Step 5: the component of the ideal of bidegree (y, z) = (1, 1) and output degree 2 is yz (D + output squares);
  no squares on the other side.
- Lemma 6.4 (linear syzygy). OK (the bound obtained is 2(e - 1) <= 2d).
- Section 7, proof of the main theorem. GAP (one missing line, the same as in the short version), repaired in the
  tex: Theorem 1.1 states str = t on satisfiable instances, the text proved str <= t there and nothing about
  str >= t. Added sentence: str < t gives rho <= 2s + 2k - 2, Theorem 4.1 gives rho_{U'}(Q_*) <= 2s - 2, and
  setting the local variables to 0 gives a lift of Q_Z of rank < 2s, against Proposition 5.1. NP-hardness of the
  decision problem never depended on it.
- Section 7, coefficients and parameters. OK: every count rederived (|Z| = 4sl, 12s + 2 local variables,
  k <= (N + m) + 6s + 2|Z| + 12s + 2, Theta(rho) = 4 rho^2 + 2 rho k <= 6 rho^2 in general, n = O(s^6), t = O(m^3));
  k equals that bound exactly in the three test instances; coefficients of f in {0, 1, -1} confirmed there.
- Section 8 (characteristic two). Logic OK and conditional as stated: sigma(theta f) <= str(f); a decomposition
  whose factor pairs have disjoint variable supports lifts to the polynomial ring. The disjointness of every
  generator from its cofactor in the forward decomposition of this paper is confirmed by the script (the
  identity holds over Z and uses no square generator). The F_{2^k} paragraph is a summary of R087 (row 26c-18c);
  not re-audited here.
- Appendix A. The scripts r465, r468, r471, r478 exist; they were not re-run (sympy / numpy); the two checks
  below replace (b) and (d) by exact arithmetic.

### Tests (Python 3 standard library)

    python3 audits/scripts/audit_quartic_full_forward.py      (0.9 s)
    formula [(1, -2, 3), (-1, 2, -3)]: s=7 k=245 t=252 vars=390 terms(f)=640, satisfying assignments 6: identity, disjointness, s+k products OK; Lemma 6.1 grid: 6 rank-one points; Step 4 table OK
    formula [(1, 1, 2), (-1, -2, -2)]: s=6 k=210 t=216 vars=335 terms(f)=549, satisfying assignments 2: identity, disjointness, s+k products OK; Lemma 6.1 grid: 2 rank-one points; Step 4 table OK
    formula [(1, 2, 3), (-1, -2, 3), (1, -2, -3), (-1, 2, -3)]: s=11 k=295 t=306 vars=474 terms(f)=433, satisfying assignments 4: identity, disjointness, s+k products OK; Lemma 6.1 grid: 4 rank-one points; Step 4 table OK

Built from the paper text: Q_*, the basis of U', probes, f; for every satisfying assignment the identity
sum F_i G_i - Q_* = sum (generator) (cofactor) over Z with explicit cofactors, f as a sum of exactly s + k
products, disjoint supports of generator and cofactor, independence of the generators, coefficients of f.
(Small l, l': the thresholds play no role in these identities.)

    python3 audits/scripts/audit_quartic_full_step4.py        (0.02 s)
    y-part : solution space dimension 36 ; forbidden coordinates in solutions: 0 ; output coordinates occurring in solutions: u_i(c_i), u_i(d_i), i = 0, 1, 2
    z-part : solution space dimension 36 ; forbidden coordinates in solutions: 0 ; output coordinates occurring in solutions: v'_i(a_i), v'_i(b_i), i = 0, 1, 2

Exact linear algebra modulo 1000003 for the formula (x or x or x) (s = 3, the true D): all solutions of
sum (A_i v_i + B_i u_i) in (y-degree-one part of I) / y, and of the z analogue, have the output parts stated in
Step 4. (The paper's own check (d) is floating point with a random D.)

Not tested by machine: Theorems 4.1 and 5.1 (thresholds far beyond brute force), Steps 1 to 3 and 5 of the
unsatisfiable direction (hand only, as the paper says).

### Verdict of pass 1

second AI audit: gap repaired (one sentence in Section 7: lower bound str >= t in every case; one sentence at
the end of the proof of Theorem 4.1: lifts of rank below rho; both marked by comment lines, original text
untouched; the same two sentences in the verbatim copy inside papers/strength_hardness_survey.tex). No other
gap found. General-field statements remain conditional on the cited matrix-space bound; Section 8 conditional
on R007 / R087 as stated. Both tex files compile (8 and 11 pages); the PDFs in the repository were not rebuilt.

A later pass should look at: Sections 3 to 5 of papers/strength_hardness_survey.tex if not done in the same run
(see STATUS); a small brute-force test of Proposition 5.1 over F_3 is out of reach (l must exceed 16 s^2);
the citation (Quinlan 2011 / de Seguins Pazzis) in full text.

## Addendum of the same run: papers/strength_hardness_survey.tex (blob 7c1a0f7 before the auditor revision)

- Section 2 is the detailed quartic paper, Sections 2 to 8, verbatim (diff: heading levels and one cross-reference
  only). Both repairs above were made there too.
- Section 3 is papers/slice_strength_all_fields.tex verbatim (diff empty after the heading level); audited in
  run 161 (row 26c-5d, no gap found, four reading notes). A comment pointing to those notes was added.
- Section 4 (open problems) is a record of obstacles, not proofs. Checkable statements:
  'tr <= 6 pr': OK (the trilinear part of a product of three linear forms is a sum of six rank-one tensors).
  'pr = tr on all 255 nonzero 2x2x2 tensors over F_2' (F034): reproduced exactly,

      python3 audits/scripts/audit_survey_f034.py     (0.8 s)
      distinct products of three linear forms: 43680
      tensor rank distribution: [(1, 27), (2, 162), (3, 66)]
      product rank distribution: [(1, 27), (2, 162), (3, 66)]
      pr == tr on all 255: True

  ERROR (remark, no consequence): 'The hardness instances distinguish t from t + 1 with t = Theta(m)'. For the
  S_{2,2} instances t = s + k and k >= 2|Z| = 8 s l with l = 16 s^2 + 1, so t = Theta(m^3) over general fields
  (Theta(m^{5/2}) over algebraically closed fields), as Section 2.6 of the same survey says. Annotated in the tex
  (a visible auditor note; the original sentence is kept). The point of the paragraph (no constant-factor gap) is
  unaffected.
  The restriction formula (R084) and the F_q gauge remark (F029) were audited with the notes (row 26c-18c); the
  citations (Shitov, Hastad, Arvind-Joglekar-Raja) were not read.
- Section 5 (checklist table): consistent with the registry rows it names; no claim of its own.

Verdict for the survey: second AI audit: gap repaired (the two sentences of the quartic part); one false remark
annotated. Compiles (11 pages).

## Pass 2, 2026-12-21 (run 340): the whole paper again (317 lines), second reading with new tests

Audited blob: be9db406e9 (the file after the two auditor sentences of run 182; `git log` shows no research commit
touching it since; shallow clone). Angle of this pass: every proof of Sections 2 to 7 rederived once more from the
tex alone, with attention to the points where a grading or a linear-space argument is used silently, and machine
tests for two lemmas that had none (Lemma 4.2, Lemma 6.4). Section 8 read for logic only, as in pass 1.

### Findings by statement

- Lemma 2.2. OK.
- Lemma 3.1. OK as a deduction from the cited bound. Checked again: L^T (E + N) L is an extension of rank
  rk(E + N) because L has full row rank, so minimality gives E + N invertible on the whole affine space; an
  eigenvector of E^{-1}N with eigenvalue c != 0 is a kernel vector of E - c^{-1} N. Algebraically closed case:
  h(h+1)/2 - d <= h(h+1)/4, complete as written (uses char != 2 twice: polarisation and nondegeneracy of tr(NN')
  on S_h). MINOR (not changed, needs a human with library access): the general-field bound is attributed to
  Quinlan (2011) alone. To the auditor's recollection, which could NOT be verified in this run (page fetches were
  not permitted), the statement for every field with at least three elements is due to de Seguins Pazzis
  (arXiv:1004.0298 and arXiv:1102.2493), and Quinlan's own theorem may carry a hypothesis on the size of the
  field. Since the main theorem is claimed for F_3, F_5, ... with h up to 4s, the paper should cite the
  all-fields version. This is a citation question, not a gap in the deduction.
- Lemma 3.2. OK. The pairing gives d_u d_v Phi = 2 <u.v, Phi>, so the left side is 2 K^sharp(u.v); a symmetric
  matrix of rank r is a sum of r terms c u.u in characteristic != 2.
- Theorem 4.1. OK, including the sentence of run 182. Points rechecked: D = supp K and M are linear subspaces of
  S^2 Y, which is what makes 'elements of D + M have rank <= Theta(rho)' true; rank K may be smaller than rho and
  dim W smaller than k + rho, and f_F is nondecreasing; Witt's extension needs only that the h_i span a totally
  isotropic space of a nondegenerate form in characteristic != 2; rho_U is computed with H_i in S^2 X, and a lift
  over X + Y restricts to one over X (set Y = 0), so the two readings of rho agree.
- Lemma 4.2. OK; first machine test (below).
- Proposition 5.1. OK. Remark: for s = 1 the uniqueness already holds for l >= 2 by unique factorisation (a lift
  of rank <= 2 of P R is a product g h or a norm form), and fails for l = 1 (u u' v v' = (u v)(u' v')), in
  agreement with the need for a rank hypothesis.
- Lemma 6.1, Lemma 6.2. OK. C_0 + D is exactly the set of tuples given by parameter values (affine map), which is
  what Step 5 uses.
- Theorem 6.3, satisfiable direction. OK (y c r s = (r c)(y s), y c r' s' = (y r')(c s'), and so on).
- Theorem 6.3, unsatisfiable direction. OK. The silent point of Steps 2 to 5: every generator of U' is
  homogeneous for the grading by (anchor degree, y-degree, z-degree, degree in the other local variables), so I
  is a graded ideal and its components may be taken degree by degree; this is what justifies 'the ideal is
  U'_0 (x) S^2 Z' in Step 3 and 'the same component of the ideal is yz (D + output squares)' in Step 5. In
  Steps 2 and 4 only Lemma 6.2 is used (a coefficient on a monomial of none of the four kinds vanishes), which
  does not need I to be a monomial ideal. Step 1: the image tensor has rank 2s, so psi composed with the
  projection is injective and dim H = 2s. Step 4: the four monomials were checked again against kinds (a) to (d);
  the vanishing u_i(x) = 0 holds for outputs x of the other blocks too, which Step 5 needs.
- Lemma 6.4. OK; the proof gives the threshold 2(d - 1). First machine test (below).
- Section 7. OK, all three cases and all counts (k, Theta(rho) = 4 rho^2 + 2 rho k <= 6 rho^2, n = O(s^6),
  t = O(s^3)); the basis of D can be chosen among the parameter directions, which have entries 0, 1, -1.
- Section 8. Logic OK, conditional as stated (R007, R087; row 26c-18c). Not re-audited.
- Section 9, remarks (1), (2). OK (pairing squares over an algebraically closed field; restriction formula in
  both directions).
- Introduction. NOT CHECKED: the statements attributed to arXiv:2607.02241 (fetch not permitted again).

### Tests run

    python3 audits/scripts/audit_quartic_full_pass2_syz_probes.py        (8 s)
    (A) Lemma 4.2: 10 parameter sets (p = 3, 5, 7; l' <= 5; k <= 5), 1570 nonzero combinations,
        rank != 2 l' in 0 (rank of the full symmetric matrix by elimination)
    (B) Lemma 6.4, sharper form (a nonzero linear syzygy forces a nonzero combination of rank <= 2(d - 1)):
        exhaustive p = 3, n = 3, d = 2: 264992 pairs, 4056 independent pairs with a syzygy, minimum rank of a
        combination there 1 (1248 pairs) or 2 (2808 pairs), violations 0
        random tuples, (p, n, d) = (3,5,2), (3,6,3), (5,5,2), (5,6,3): 788 tuples with all combinations of rank
        > 2(d - 1), none has a syzygy; 224 planted syzygies (H_k = sum_m s_m l_km, l antisymmetric), all detected,
        all with a combination of rank <= 2(d - 1)
    pdflatex (two runs, copy in a scratch directory): 8 pages, no error, no undefined reference.

Not tested by machine (unchanged): Proposition 5.1 for s >= 2 and the thresholds of Theorem 4.1 (out of reach);
Steps 1 to 3 and 5 of the unsatisfiable direction; the algebraically closed half of Lemma 3.1.

### Survey (row 26c-5l)

papers/strength_hardness_survey.tex, blob 2638165912: lines 42 to 293 are still lines 49 to 300 of this paper
(diff after normalising heading levels: one comment line differs). So this pass covers Section 2 of the survey;
Section 3 was covered by pass 2 of row 26c-5d (run 336). Section 4 reread: no new checkable statement
(arithmetic 'binom(n - 2s, 2) < 2s for s = 2, n = 6' is 1 < 4). No separate pass.

### Verdict of pass 2

second AI audit: no gap found (the repairs of run 182 stand). One MINOR recorded (attribution and field
hypothesis of the cited bound on spaces of matrices: needs a human with access to the two papers); paper not
touched, PDF not rebuilt. General-field statements remain conditional on that bound; Section 8 conditional on
R007 / R087. The part that most deserves a human reader is the unsatisfiable direction of Theorem 6.3 (Steps 1
to 5), which has machine support only for Step 4.
