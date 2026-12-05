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
