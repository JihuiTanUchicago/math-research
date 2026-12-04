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
