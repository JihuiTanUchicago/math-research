# Audit of proofs/S6_CHAIN_CLAUDE.md (the 6-clique parity has bias exp(-c n^2); consolidation of R633 to R642, R645, R646)

## Audit pass 2026-12-09 (run 130)

Audited file: proofs/S6_CHAIN_CLAUDE.md at commit 19ace02 (blob 82147fbf7f, 108 lines; repository HEAD 5f06ad8). Scope: whole
file, line by line, with Sections 462 to 464 of proofs/MILESTONE_B_FILTERS_CLAUDE.md read in parallel (R640, R641, R642).
Every identity and probability step rederived by hand. Not checked: R574 (SPARSE-VDC, degree 9, biased and planted
forms), R575 (RANDOM-RANK), R622 (AFFINE-EXP-MOMENT; audited in run 126), R643 (Section 465, used only in Section 10);
the author's scripts and the tables 462.3, 463.4 were not rerun.

Findings by section.
- 0, 1: OK given R574. Leftover vertices and 6-sets not of type (3,3) have at most 8 free cross edges; no quadratic
  part after seven derivatives.
- 2 (DET-FORM): OK (run 128). F is an off-diagonal block of M; E 2^(-rank M/2) <= sqrt(E 2^(-rank F)).
- 3: OK. An edge of A2 x E can only be the edge xg (part types of the other six slots checked). K has no graph bits.
- 4: OK. AFFINE-EXP-MOMENT is used in the character form 2^(-rank F) = E_(x,y) (-1)^(x^T F y) (with the indicator
  form one would only get P + 1/2). The factorization over x0 uses only the independence of (nA(x0), nB(x0)).
- 5: OK for the typicality count. MINOR (M3): 'indices outside C1 give zero rows of every cofactor below' is true only
  for k = 0 (rows e_0 and v_c dependent); for k != 0 a counterexample is v = e_0, w = e_2, (i, k1, j, k) = (3, 4, 5, 1)
  (test A2b). Consequence: 'L_g = sum over c in C1' of 7.2 holds for the rows (b,0) of L_g. Reading: apply the selection
  to that submatrix; 7.3 already works on rows (b,0); rank L_g >= rank of the submatrix. Annotated.
- 6: OK. Composed expansion K = sum h_k(bg) h_k1(ag) h_j(bc) h_i(ad) det[e_i, e_k1, e_j, e_k, v, w] (test A1).
- 7.1: OK. Given H_g, the column is uniform on the coordinate space of {b : z_b != 0}; a subspace of dimension rho m
  has at most C(m, s) 2^(6s) vectors with at most s nonzero blocks, so P(fewer than 2 eps m nonzero blocks) <=
  2^((H(2 eps) + 12 eps - rho) m); then P(column in V) <= 2^(-eps m). Column count and the union 2^m: OK.
- 7.2: OK (selection lemma 462.1 rederived; ball argument; test A4 with Bernoulli(p)); see M3 for the row set.
- 7.3: OK. r_b is uniform on the image of Gamma_b given (F1, G_L[A1,b], y[b,.]); P(r_b in V) <= 2^(dim V - rank).
  Privacy of (G_L[A1,b], y[b,.], h(b,C)) checked against F1.
- 7.4: OK. Y_b = sum over d in 'D1 and delta' of y[b,d] Xi_d; block argument R/6, then R/24 except exp(-c R).
- 7.5: OK. Theta_a contains the block (x-masked G_R[Delta_v, Delta1_w]) Kronecker M_vw (test A3); TYPE lemma (test A2:
  a nonzero mu exists iff v|S5, w|S5 are nonzero and distinct; 3720 pairs). Union bounds: 4^m pairs (I, J), 8^m
  triples (Delta, Delta1, delta), 2^m vectors u, m apices: all against exp(-c m^2).
- 8: OK, and it is the corrected form C1467' of run 129 (typical apex from x0-local bits, shared bad event exp(-c m^2)).
- 9: MINOR (M1): 'any eps < rho/24 with rho = 1/8' fails near rho/24 (H(2 eps) + 12 eps = 0.146 > 0.125); eps <= rho/30
  is fine. MINOR (M2): rho = 1/8 contradicts 7.3 and 7.4 (3 rho m = 3m/8 against R/24 with R <= 0.001 m); take
  rho = c gamma/72 and eps with H(2 eps) + 12 eps < rho. Remark (M4): F334 (beta = 0.15) is sufficient, not necessary,
  once type counts inside 'D1 and delta' are typical (which 7.2 assumes). Annotated.
- 10: items 1, 3, 4 OK as modifications (pivot bound; two-type argument with beta_gamma = 0.08; types among S).
  MINOR (M5): item 2 omits the S-mask on the entries h(bg) of 7.1 (factor q/2 on eps). Annotated. R643 not audited.
- 11: OK. A 6-set meeting K has at most 6 free cross edges outside K.

Tests.
$ python3 audits/scripts/audit_s6_chain.py
A1 composed Laplace (6.1-6.4): 300 random, mismatches 0 ; nonzero K: 92
A2 TYPE lemma (k = 0): 4096 pairs, mismatches 0 ; pairs with a nonzero mu: 3720 (expected 64*... = 4*31*30 = 3720 )
A2b cofactor with k != 0 and v|S5 = 0 that is nonzero (k, v, w, i, k1, j): (1, 1, 4, 3, 4, 5)
A2c omega_(0,k1) with v|S5 = 0: 6000 random, nonzero: 0
A3 Kronecker block (7.5): 200 instances, violations 0 ; instances with rank G[I,J] > 0: 186 ; min(rank Theta - rank G[I,J]) = 0
A4 RANK-CODE SELECTION (462.1), Bernoulli(p): cases with the code property: 603 ; violations of the bound: 0
A5 rho = 1/8, eps = rho/24: H(2 eps) + 12 eps = 0.1460  (needs < rho = 0.1250): FAILS
A5 rho = 1/8, eps = rho/30: H(2 eps) + 12 eps = 0.1195  (needs < rho = 0.1250): ok
A5 rho = 1/8, eps = rho/40: H(2 eps) + 12 eps = 0.0923  (needs < rho = 0.1250): ok
A5 rho = 1/8, eps = rho/60: H(2 eps) + 12 eps = 0.0639  (needs < rho = 0.1250): ok
A5 rho = 0.01: largest admissible eps about rho/37
A5 rho = 0.001: largest admissible eps about rho/44
A5 rho = 0.0001: largest admissible eps about rho/51
A5 rho = 1e-05: largest admissible eps about rho/58
A5 H(0.15) - 0.85 = -0.2402 ; H(0.1) - 0.9 = -0.4310 ; H(0.07) - 0.93 = -0.5641
A5 type margin, delta typical (|D1 and delta| ~ |D1|/2): 0.15/2 - 1.1/62 = 0.0573 ; delta only non-light (|D1|/4): 0.15/4 - 1.1/31 = 0.0020
A5 0.07: 0.07/2 - 1.1/62 = 0.0173 (F334: with half of D1 the value 0.07 leaves 0.0173, positive but against 2(1.1)/31 = 0.0710)

Verdict: second AI audit: no gap found; three MINOR points repaired by annotation (M3; M1, M2, M4; M5). Conditional on
R574 in degree 9 (never audited line by line in general degree), R575, R622, R643. Not an independent human review.

A later pass should look at: R574 from scratch in degree 9 with S-masks; Section 465 (R643) before Section 10 can be
relied on; a lower-tail simulation of 7.3 to 7.5 at moderate m (the author's tables 463.4 show rank 0 instances at
m <= 6); explicit c(1/2).
