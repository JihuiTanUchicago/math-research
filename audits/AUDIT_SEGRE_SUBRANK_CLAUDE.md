# Audit of proofs/SEGRE_SUBRANK_CLAUDE.md (R190, R191, R192)

## Pass 1: 2026-12-05, run 34

Audited: blob 732f405901 (last author commit 346a6c1, HEAD 54dcacd), before the auditor revision. Scope: the whole file (133 lines)
read line by line; every step of R190 and R191 recomputed by hand; R192 reproduced by an independent enumeration.
NOT checked: the literature paragraph (border subrank 3, novelty claim), R188, and the results R135, R172 used in
the last sentence of R192.

### Findings by step

- R190 section 1. <Phi, a c^T + d b^T> = a^T Phi c + b^T Phi^T d, so R(Phi) = A Phi C^T + B Phi^T D^T. beta is onto,
  dim ker = 1; for Phi = sum t_m beta_m in k^perp, R(Phi)_ij = t_i delta_ij. The action (a, b, c, d) -> (ga, hb, hc, gd)
  maps S to g S h^T and k to g k h^T. OK.
- Section 2. x^T [[0, Phi], [Phi^T, 0]] z with x = (a, b), z = (d, c) equals the entry above. Cauchy-Binet for
  (3 x 4)(4 x 4)(4 x 3). Block lemma: if |I_1| != |J_2| then one of the two blocks has more rows than columns
  (|I_1| < |J_2| forces |I_2| > |J_1|), so the minor is 0; otherwise the sizes are (2, 1) or (1, 2). OK; also
  confirmed numerically (exact integers): every minor is 0 or +-det(Phi) Phi_rs, 8 of the 16 are nonzero.
  The identity t_1 t_2 t_3 = det L holds as polynomials (see the auditor revision, point 2). OK.
- Section 3. All six coefficient equations rechecked; the argument is characteristic free (in characteristic 2,
  a^2 + bc is still irreducible). OK.
- Section 4. R(E_12) = alpha_1 gamma_2^T + beta_2 delta_1^T, R(E_21) = alpha_2 gamma_1^T + beta_1 delta_2^T,
  R(E_22) = alpha_2 gamma_2^T + beta_2 delta_2^T: recomputed. nu != 0 because t_3 is independent of Phi_12, Phi_21.
  Cases I and II rechecked row by row and column by column. OK.
- Setting: MINOR. The listed support is isomorphic to the support of S only after a permutation of the legs
  (exchange legs 2 and 3); index permutations alone do not suffice. Annotated. nu_ind = 2 confirmed.
- R191. R(Phi) = A Phi C^T + B Phi D^T = X^T diag(Phi, Phi) Z; equations (1) to (3) recomputed; both cases OK.
  The normalisation paragraph (beta' = beta(g^-1 N h^-T)) is correct. M(x, y) = X^T Y is <2,2,2> up to a change of
  variables. OK.
- R192. Independent enumeration: 513 partitions per leg (matches the 513 of r805_enum.txt), 192 supports with
  nu_ind = 2 in the class, 144 of Segre type and 48 of <2,2,2> type, no other type. MINOR: "60 labeled supports" is
  not reproduced under the plain convention; the convention of r805_enum.py is not stated (the script could not be
  run: pysat, numpy, scipy are not available). The conclusion is unchanged.

### Tests

    gcc -O2 -o seg audits/scripts/audit_segre_subrank.c && ./seg        (17 s)
    polarized Segre p=2 method A: configurations giving <3>: 0
    <2,2,2> p=2 method A: configurations giving <3>: 0
    polarized Segre p=2 method B: (x1,x2;k) giving <2>: 2214 ; (x1,x2,x3;k) giving <3>: 0
    <2,2,2> p=2 method B: (x1,x2;k) giving <2>: 1836 ; (x1,x2,x3;k) giving <3>: 0
    polarized Segre p=3 method B: (x1,x2;k) giving <2>: 155648 ; (x1,x2,x3;k) giving <3>: 0
    <2,2,2> p=3 method B: (x1,x2;k) giving <2>: 131328 ; (x1,x2,x3;k) giving <3>: 0

Method A: all 16^6 choices over F_2, no normalisation. Method B: all x_1, x_2, x_3 and all kernel lines k over F_2
and F_3, the z_j by exhaustion; the <2> column is a positive control of the same code. These are complete searches
for Q >= 3 over F_2 and F_3 and do not use the proof.

    python3 audits/scripts/audit_segre_r210.py
    (1) isomorphic to the listed support (leg permutations only): False ; nu_ind = 2 2
        [with leg permutations: isomorphic, via exchanging legs 2 and 3]
    (2) block lemma on 20 random integer Phi per case: True ; nonzero minors (of 16): [8, 8]

    python3 audits/scripts/audit_r192_enum.py                            (27 s)
    partitions per leg: 513
    {'pairs': 263169, 'linear': 193033, 'connected': 182064, 'nu2': 624, 'tight_nu2': 192, 'nu2_not_tight': 432}
    value counts (b, c) of the survivors: {(4, 4): 192}
    48 labeled supports of type <2,2,2> ; 144 labeled supports of type SEGRE

### Verdict

Second AI audit: no gap found (R190, R191); R192's classification reproduced independently. Two MINOR wording
points annotated in the proof file. A later pass could: rederive the split-determinant step for R211
(Q(<n,n,n>) <= n^2 - n), which reuses this scheme; check R135 and R172.

## Pass 2: 2026-12-19, run 295

Audited: blob 4437f9a2b4 (last commit touching the file 333c5ac; HEAD 347319d). Scope: the whole file (156 lines, including
the run 34 auditor revision) read line by line. Angle of this pass: every equation of R190 sections 1 to 4 and of
R191 recomputed by hand without the pass 1 notes, and a complete search over two NEW fields (F_4: non-prime,
characteristic 2; F_5: quoted from R188 in "Checks" but not reproduced in pass 1) with a new method that uses no
step of the proof. NOT checked: R192 (reproduced in pass 1, not redone), R135 and R172 used in its last sentence,
the literature paragraph and the value border Q(<2,2,2>) = 3.

### Findings

- R190 section 1. <Phi, a c^T + d b^T> = a^T Phi c + b^T Phi^T d, so R = A Phi C^T + B Phi^T D^T. A restriction of a
  4 x 4 x 4 tensor to <3> has an onto map on the output leg, kernel of dimension 1; the action of GL_2 x GL_2 sends
  k to g k h^T, and every nonzero 2 x 2 matrix is equivalent to I or E_11. OK.
- Section 2. Block lemma rederived: a 3 x 3 minor of an (anti)diagonal block matrix with 2 x 2 blocks is 0 unless
  the selected blocks are square of sizes (2, 1) or (1, 2). The identity t_1 t_2 t_3 = det * L is an identity of
  polynomials in three variables (run 34 note 2), which is what unique factorization needs over a finite field. OK.
- Section 3. The six coefficient equations of a^2 + bc = (linear)(linear) rechecked, both branches (beta != 0,
  beta = 0); valid in characteristic 2, where k^perp = {Phi_11 = Phi_22} and det = a^2 + bc. OK.
- Section 4. Phi_12 and Phi_21 each divide one t_i, and not the same one (t_i is linear); nu != 0 by independence.
  (1), (2), (3) recomputed: A E_12 C^T = alpha_1 gamma_2^T, B E_12^T D^T = beta_2 delta_1^T, and so on. In Case I,
  "alpha_2 = s e_3, beta_2 = t e_3" uses that not both are 0 (nu != 0) and that the column space of (3) is e_3;
  rows 1, 2 of (1) and row 2 of (2) give gamma_2 in F* e_1 and delta_2 in F* e_2. Case II is the transpose. OK.
- R191. R = A Phi C^T + B Phi D^T; (1) to (3) recomputed; in the first case rows 1, 2 of (2) vanish (mu sits in
  row 2), in the second columns 1, 2 of (1) vanish (lambda sits in column 1). OK.

No GAP, no ERROR, no MINOR finding.

### Tests

    gcc -O2 -o seg2 audits/scripts/audit_segre_subrank_pass2.c && ./seg2          (34 s)
    polarized Segre  q=2: ({x1,x2};k) tested 1575, with a <2>-type solution 1107 ; ({x1,x2,x3};k) tested 6825, giving <3>: 0
    <2,2,2>          q=2: ({x1,x2};k) tested 1575, with a <2>-type solution 918 ; ({x1,x2,x3};k) tested 6825, giving <3>: 0
    control <4>      q=2: ({x1,x2};k) tested 1575, with a <2>-type solution 843 ; ({x1,x2,x3};k) tested 6825, giving <3>: 280
    polarized Segre  q=3: ({x1,x2};k) tested 31200, with a <2>-type solution 19456 ; ({x1,x2,x3};k) tested 395200, giving <3>: 0
    <2,2,2>          q=3: ({x1,x2};k) tested 31200, with a <2>-type solution 16416 ; ({x1,x2,x3};k) tested 395200, giving <3>: 0
    control <4>      q=3: ({x1,x2};k) tested 31200, with a <2>-type solution 18160 ; ({x1,x2,x3};k) tested 395200, giving <3>: 3660
    polarized Segre  q=4: ({x1,x2};k) tested 303450, with a <2>-type solution 156625 ; ({x1,x2,x3};k) tested 8395450, giving <3>: 0
    <2,2,2>          q=4: ({x1,x2};k) tested 303450, with a <2>-type solution 135000 ; ({x1,x2,x3};k) tested 8395450, giving <3>: 0
    control <4>      q=4: ({x1,x2};k) tested 303450, with a <2>-type solution 194043 ; ({x1,x2,x3};k) tested 8395450, giving <3>: 22000
    polarized Segre  q=5: ({x1,x2};k) tested 1886040, with a <2>-type solution 809136 ; ({x1,x2,x3};k) tested 96816720, giving <3>: 0
    <2,2,2>          q=5: ({x1,x2};k) tested 1886040, with a <2>-type solution 710100 ; ({x1,x2,x3};k) tested 96816720, giving <3>: 0

Method: <3> is a restriction iff there are x_1, x_2, x_3, a line k of the output space and z_1, z_2, z_3 with
T(x_i, z_j) in k for i != j and T(x_j, z_j) independent modulo k. The x_i run over all unordered triples of projective
points and k over all lines (no normalisation of k); for each, the z_j are handled exactly by linear algebra
(solution spaces Z_j, images U_j in the quotient, Rado's condition for independent representatives). Controls: the
unit tensor <4> is found to contain <3> over F_2, F_3, F_4; the <2> counts agree with pass 1 after the change of
convention (ordered pairs, all scalings): 2 * 1107 = 2214, 2 * 918 = 1836, 8 * 19456 = 155648, 8 * 16416 = 131328.
So Q < 3 for both tensors over F_2, F_3, F_4, F_5 by complete search (F_4 and F_5 are new; F_5 agrees with the R188
value quoted in "Checks").

### Verdict

Second AI audit: no gap found (pass 2; R190, R191). Proof file not changed. A later pass could: audit R135 and R172
(used by the last sentence of R192) if they have no audit of their own; check the cited border subrank value.
