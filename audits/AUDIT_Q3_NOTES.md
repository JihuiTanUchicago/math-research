# Audit of proofs/Q3_STRENGTH_STATUS.md and proofs/Q3_CASE_54.md

## Pass 1, 2026-12-04 (run 11)

Audited blobs c31655d6c7 (STATUS) and d23d812572 (CASE_54), HEAD f0d636e.
Both are frozen working notes without registry rows of their own (R034
covers 3 <= sigma(Q_3) <= 4). Scope: all hand statements; NO solver
computation was re-run (pycryptosat is not installed); LB25 to LB32 are
taken as cited.

Q3_STRENGTH_STATUS.md
- Fact 1 (linear extension by one variable): OK; identity tested on 200
  random instances.
- Counts 396, 495, 528, 3.75, caps: OK. The "counting" paragraph is
  already retracted by the author's correction.
- Correction: D_t = t(2N - 2t - 1), values 375, 492, 605, 309, 170, 249:
  OK. Probabilities recomputed exactly over F2: P(sigma <= 4) <= 0.1813,
  P(sigma <= 3) <= 0.72 * 2^-119. OK.
- MINOR: "n = 10: generic strength 3" is only a lower bound for most
  forms; annotated.
- MINOR: basis-free equivalence needs sigma(Q') >= 3 for the "if"
  direction (true here, stated one line earlier); annotated.
- Both four-product witnesses (r332, r341) multiply to Q_3: OK.

Q3_CASE_54.md
- Section 2 identity gamma_3(T(c)) = l(c) C_0 gamma_2(T(c)): OK (given
  Theorem M = LB05); expansion tested on random data.
- ERROR (count only): "seven equations, of which three are
  inhomogeneous". Four are: gamma_3(T(111)) is the top form (three
  translations pi(b) = b + k; odd). Weight two gives 0. Annotated in the
  file. Not used elsewhere.
- Section 4 (contraction, gauge change by U_4): OK; the gauge identity
  A_1(B_1+u) + (A_2 + beta A_1)(B_2 + alpha A_1) = A_1B_1 + A_2B_2 tested.
  w is unchanged because U_4 lies in Lambda^2 ker(lambda).
- Section 5 (splitting along e, items 1 to 4, isotropic / non-isotropic
  forms of the kernel relation, triple products of U_4 vanish): OK,
  assuming dim D = 2 and dim U_4 = 4.
- Sections 1, 3, 6, 7: data, not re-run.

Tests: `python3 audits/scripts/audit_item23.py`, output (Q3 part):

```
== Q3_STRENGTH_STATUS.md, Q3_CASE_54.md
  r332_Q3_t4_witness.txt: four products multiply to Q_3: OK
  r341_Q3_t4_second_witness.txt: four products multiply to Q_3: OK
  n = 12: P(sigma <= 4) <= 0.1813 (claim: sigma >= 5 with prob > 3/4), P(sigma <= 3) <= 2^-119 * 0.7224 (claim < 2^-119)
  n = 11: #lifts of rank <= 6 < 2^330 (strength >= 4 exists); n = 10: #lifts of rank <= 4 < 2^210: OK
  n = 10: #lifts of rank <= 6 / 2^210 = 2^40.0 (counting does NOT show that strength <= 3 is generic)
  fact 1 (one variable at a time is linear): identity OK on 200 random instances
  gamma_3(T(c)) = top form for the 3 weight-one c AND for c = 111; 0 for the 3 weight-two c:
     so FOUR of the seven equations are inhomogeneous (the note says three): ERROR in Q3_CASE_54 section 2
  gamma_3(T + l C_0) = gamma_3(T) + gamma_2(T) l C_0: OK on 20 random (l, C_0)
  gauge change of section 4 preserves the sum of products: OK
```

Verdict: second AI audit: no gap found in the hand arguments; one false
count corrected (CASE_54 section 2); two reading remarks (STATUS).

## Pass 2, 2026-12-18 (run 274, second AI audit, re-audit rule (b), new angle)

- Files: proofs/Q3_CASE_54.md blob 511cd5d357, proofs/Q3_STRENGTH_STATUS.md blob
  f6de941dae (last modifying commit b2c16ef; both unchanged by this pass). Both
  are frozen working notes (owner instruction), without registry rows.
- Scope: both files reread line by line; all hand statements rederived.
  NOT re-run: every solver computation (STATUS facts 2, 3, 4; CASE_54
  sections 1, 3, 6, 7; scripts r339 to r347). LB25 to LB32 and Theorem M
  (LB05) are taken as cited.
- New angle: the two steps that pass 1 checked only as identities are now
  tested as statements: (i) CASE_54 section 2, "by Theorem M the third
  divided power vanishes", on random kernel lifts; (ii) STATUS fact 1 as
  a complete decision procedure, compared with an independent exact
  decision.
- Verdict: **second AI audit: no gap found.** No new finding; the count
  correction of pass 1 (four inhomogeneous equations) is reconfirmed by a
  different routine.

### Findings, Q3_CASE_54.md

- Section 2: OK. Substituting x_a = c_a x gives
  x T(c) = x l(c) C_0 + P with P = A_2B_2 + A_3B_3 restricted, whose pure
  part F_2G_2 + F_3G_3 is 0, so P = x T' with
  T' = sum (a_i G_i + b_i F_i) and sigma(xT') <= 2, hence gamma_3(T') = 0
  by Theorem M. Test A: 0 of 4000 cubics T' built on 1000 kernel lifts
  (893 with four independent factors) have gamma_3 != 0; control without
  the kernel condition: 190 of 400. Seven equations, bilinear in
  (l, C_0); four inhomogeneous (Test B).
- Section 4: OK, rederived: iota_lambda is a derivation, kills U_4 and
  l(c)w has no further term, so B(c) = b(c)C_0 + l(c)w + V(c); the gauge
  moves C_0 by U_4 and leaves w fixed.
- Section 5: OK, rederived: with lambda = e^*, B(c) has no e, so
  C_0^H = B(c^*) + hw; H-part of the c^* equation is item 1, of the k
  equations item 2, e-part item 3; e U_4 + H U_4 is direct because
  U_4 lies in Lambda^2 H. Isotropic and non-isotropic normal forms of the
  rank-four lift: OK. Count of triples (lambda, b, w) in section 6:
  511 * 7 * 256 = 915,712, "about 9 * 10^5": OK.
- Sections 1, 3, 6, 7: data, not re-run (as in pass 1).

### Findings, Q3_STRENGTH_STATUS.md

- Fact 1: OK. Test: used as a decision procedure for t = 1, n = 7 (all
  2^30 pairs (A', B') on six variables, membership of iota_{x_7}Q in
  A'V' + B'V'), it agrees with the exact annihilator decision on 24 of 24
  quartics (15 products, 9 not).
- Correction section: D_t values OK; the count formula for alternating
  matrices of given rank checked by brute force for N = 4, 5; log2 of the
  exact counts is D_t + 0.5 in every quoted case.
- Remark 1 of the pass 1 revision (dimension counts do not prove that a
  strength is generic) now has an exact example: n = 7, D_1 = 39 >= 35,
  yet 42 per cent of the quartics are not a single product
  (audits/AUDIT_R009_DEFINITION.md, pass 2).
- Facts 2 to 4, pipeline r341: data, not re-run. The equality
  sigma(Q_3|_{x_2=0}) = 3 rests on fact 2 (solver witness not archived as
  a file) and on LB09.

### Tests

`python3 audits/scripts/audit_item23_pass2b_q3.py` (0.2 s):

```
== Test A: gamma_3(aG + bF + a'G' + b'F') = 0 on kernel lifts FG + F'G' = 0
  kernel dimension of (G, G') between 7 and 51; samples with dim <F,G,F',G'> = 4: 893 of 1000
  gamma_3 nonzero in 0 of 4000 cubics (claim: 0)
  control (FG + F'G' != 0): gamma_3 nonzero in 190 of 400 cubics
== Test B: gamma_3(T(c)) on the data of Q_3, variables y_b = b, z_k = 3 + k, w_j = 6 + j
  c = 001: gamma_3(T(c)) = top form
  c = 010: gamma_3(T(c)) = top form
  c = 100: gamma_3(T(c)) = top form
  c = 011: gamma_3(T(c)) = 0
  c = 101: gamma_3(T(c)) = 0
  c = 110: gamma_3(T(c)) = 0
  c = 111: gamma_3(T(c)) = top form
  inhomogeneous equations: 4 of 7 (original text: three; auditor correction of 2026-12-04: four)
== Test C: D_t = t(2N - 2t - 1) against exact counts of alternating matrices of rank 2t
  N = 4: count formula against brute force over all alternating matrices: OK
  N = 5: count formula against brute force over all alternating matrices: OK
  N = 66, t = 3: D_t = 375 (note: 375) OK; log2(#rank exactly 6) = 375.531
  N = 66, t = 4: D_t = 492 (note: 492) OK; log2(#rank exactly 8) = 492.537
  N = 66, t = 5: D_t = 605 (note: 605) OK; log2(#rank exactly 10) = 605.538
  N = 55, t = 3: D_t = 309 (note: 309) OK; log2(#rank exactly 6) = 309.531
  N = 45, t = 2: D_t = 170 (note: 170) OK; log2(#rank exactly 4) = 170.508
  N = 45, t = 3: D_t = 249 (note: 249) OK; log2(#rank exactly 6) = 249.531
```

`gcc -O2 -o fact1 audits/scripts/audit_item23_pass2b_fact1.c && ./fact1` (20 s):

```
fact 1 as a decision procedure (t = 1, n = 7): agrees with the direct decision on 24 of 24 quartics (15 of them with sigma <= 1)
```

### For a later pass

The solver data (needs a SAT solver; a small CDCL in C would do for
fact 2: a 3-product decomposition of Q_3|_{x_2=0} is a witness that can
be archived and multiplied back). Fact 1 at t = 2.
