# Audit of proofs/FPT_STEP4_ALTERNATIVE.md (R008, step 4, three-point evaluation)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 8af9449; repository HEAD 4929c71.
- Scope: whole file, lines 1 to 111, read line by line, and compared with
  the supplied note sources/chatgpt-r008-step4-alternative.md, part one
  (projection) and the first lines of part three (application). The part of
  the note about step 5 is not audited here. Interface checked: what
  FPT_STEP5_EXTENSION.md section 1 calls a "good projection" (injective on
  every S_j, Lambda^3 pi injective on im J).
- Auditor: a Claude session of the same model family as the author. Note
  that the file calls itself "audited"; that audit was by the session that
  wrote the file.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Statement | Universality: the family does not depend on W_1, W_3. Target m <= 256(D+1); size 2^{2 n_1} <= 2^{6D+28} n^6. | OK |
| A1 | A nonzero polynomial of degree <= n-1 has at most n-1 roots; only a_1 is used. | OK |
| A2 | The six monomials of one determinant are distinct, different triples give different exponent sets, so P_T is a nonzero polynomial over F_2, hence over K; total degree <= 3(n-1); Schwartz-Zippel with independent uniform a_1, a_2, a_3. | OK |
| A3 | theta exists because the K-wedge is F_2-trilinear and alternating. The identity was re-tested independently (below). Only "P_T(a) != 0 implies Lambda^3 pi_a (T) != 0" is used. | OK |
| A4 | (2^{d_1} + 3 * 2^{d_3}) n / K <= 4 n 2^D / K <= 1/3 since K >= 12 n 2^D; 2^h < 24 n 2^D. | OK |
| A5 | 3 ceil(x) <= 3x + 3 and 3 log2(12) + 3 < 14; the inequality 3 log2(x) + 14 <= x/4 holds from x = 256 on (checked numerically up to 2 * 10^5, and the difference is increasing). | OK |
| A6 | Dimensions are preserved by an injective map; functoriality. | OK |
| A6, A7 | Later rounds need a fixed F_2-basis of K_j^3 to define the polynomial p_v of a vector; not said. Any fixed basis works because A1 to A3 hold for every basis of the source. | MINOR, remark added |
| A7 | Round j has exactly K_j^3 = 2^{n_{j+1}} maps; halving holds in every performed round after the first, so the sum is <= 2 n_1. | OK |
| Use in R008 | dim of the sum of the S_j <= 2t * 12t; dim im J <= dim of the direct sum of the S_j^* <= 24 t^2 (this bound does not need G4; G4 is needed in step 5). Injectivity on the sum gives injectivity on each S_j, which is what Lemma X1 uses. | OK |
| Running time | m <= 2t forms of rank <= 12t on a space of dimension <= 256(48 t^2 + 1): 2^{O(t^4)}. | OK, to be rechecked with step 5 (item 6) |

No GAP, no ERROR.

### Repair made

proofs/FPT_STEP4_ALTERNATIVE.md: section "Auditor revision (2026-11-30)"
appended (two remarks; no statement changed).

### Tests

`python3 audits/scripts/audit_fpt_step3_4alt.py`, step 4 part of the output:

```
A3: theta(Lambda^3 pi_a (T)) = P_T(a) in 300 of 300 random cases (F_8 n=6, F_16 n=7)
exhaustive F_8, n=5: all 512 a; max #bad a over nonzero T in Lambda^3: 170 (bound 3(n-1)|K|^2 = 768, |K|^3 = 512); max #a with pi_a(v)=0: 64 (bound 256); a injective on everything: 306
exhaustive F_16, n=5: all 4096 a; max #bad a over nonzero T in Lambda^3: 208 (bound 3(n-1)|K|^2 = 3072, |K|^3 = 4096); max #a with pi_a(v)=0: 64 (bound 1024); a injective on everything: 3840
A4/A5/A7 arithmetic: recursion halves, sum n_{j+1} <= 2 n_1, final <= 256(D+1); max rounds seen 2
```

"Exhaustive": for every a in K^3 the kernel of Lambda^3 pi_a on
Lambda^3 F_2^5 is computed by linear algebra in Lambda^3 F_2^{3h} (no use
of P_T), then (i) kernel elements are checked to satisfy P_T(a) = 0 and
(ii) for every one of the 1023 nonzero T the number of bad a is counted and
compared with the Schwartz-Zippel bound. The bound is far from tight, as
expected. Limitation: the fields are much smaller than the 12 n 2^D of the
construction, so the union bound itself is not exercised, only the
per-element bounds and the identity.

### Verdict

second AI audit: no gap found (one remark added).

### For a later pass

1. Total running time with this family belongs to step 5 (item 6): the text
   of step 5 still names the two-stage family of FPT_STEP4_PROJECTION.md
   and uses the letter D for the target dimension, while here D is the
   dimension budget. Check that papers/fpt_theorem.tex (item 7) uses one
   convention.
2. A stronger test would take a field of the prescribed size for n = 4,
   D = 2 (K = 256, 2^24 values of a): feasible in C, not done.

## Pass 2, 2026-12-18 (second AI audit, run 264, re-audit with a new angle)

- Audited file revision: last commit touching the file f3af79d (an auditor commit; the text of the
  statements is unchanged since pass 1, commit 8af9449); repository HEAD 59e9c5c.
- Scope: whole file, lines 1 to 125, reread line by line. New angle: (i) A1 to A7 rederived on
  paper before rereading the checks; (ii) tests that never use the polynomial P_T (pass 1 leaned
  on the identity theta(Lambda^3 pi_a T) = P_T(a)); (iii) the recursion actually executed for two
  rounds with explicit coordinates; (iv) the interface items left by pass 1 (letter D, family named
  in step 5 and in the paper).
- Not in scope: step 5 itself, the source note's step 5 part, novelty.

### Findings by statement

| Statement | Check in this pass | Finding |
|---|---|---|
| A1 | p_v has at most n - 1 roots in K; the event needs all three coordinates to vanish, only the first is used. Negative control: over F_8 with n = 8, v = e_0 + e_7 is killed by exactly the 343 triples with all a_r nonzero. | OK |
| A2 | Rederived: the monomial z_1^x z_2^y z_3^w with x, y, w distinct occurs in det for the triple {x, y, w} only, with coefficient T_{xyw}; so P_T determines T. Total degree of every monomial is i + j + k <= 3n - 6 (the note's 3(n - 1) is a valid upper bound). | OK |
| A3 | Rederived: over F_2 a trilinear map that vanishes when two arguments coincide factors through Lambda^3 (this is the definition of the exterior power as a quotient; in characteristic two 'alternating' must be read as 'vanishing on repeated arguments', which is what the note says). | OK |
| A4 | 2^{d_1} + 3 * 2^{d_3} <= 1 + 3 * 2^D <= 4 * 2^D with d_1 + d_3 <= D (maximum at d_3 = D). T1, T3: at the prescribed field size, 112 of 112 random (W_1, W_3, a) are good, decided by linear algebra only. | OK |
| A5 | 3 ceil(x) <= 3x + 3, 3 log2(12) + 3 = 13.75...; T4 on 145770 pairs (n, D) up to n = 2^399, D up to 120000. | OK |
| A6 | T2: both rounds executed (F_2^8 -> K_0^3 = F_2^27 -> K_1^3 = F_2^33, second round in the monomial coordinates of K_0^3): Lambda^3(pi_2 pi_1) = Lambda^3 pi_2 Lambda^3 pi_1 on the nose, and 'good then good' implies 'composite good' in 25 of 25 cases. | OK |
| A7 | Sum over performed rounds only; halving holds for every performed round. Family size <= 2^{2 n_1} <= (24 n 2^D)^6 confirmed in T4. | OK |
| Recursion, new remark | A second round is performed only if 3 ceil(log2(12 n 2^D)) > 256(D + 1), which forces log2 n > 80 + 84 D (first values: D = 0: n >= 2^82; D = 1: n >= 2^166; D = 48: n >= 2^4130). For every instance that can be written down, the construction is: no round if n <= 256(D + 1), exactly ONE round otherwise, with target dimension n_1 <= 256(D + 1) and family size at most (24 n 2^D)^3. The recursion is needed only for the uniform statement m = O(D). | MINOR, remark added |
| Use in R008 | Pass 1 items closed by reading: FPT_STEP5_EXTENSION.md lines 154 to 158 (auditor note) and papers/fpt_theorem.tex (lines 227 to 300, 375, 412, 452) use D = 48 t^2 as the budget and d for the target dimension, with the same constants 12, 256, 14. | OK |

No GAP, no ERROR, one MINOR.

### Tests

`python3 audits/scripts/audit_fpt_step4alt_pass2.py` (about 1 min, standard library):

```
T0 negative controls (the tester must be able to see a failure)
  F_8, n=8, W_1 = <e_0 + e_7>, all 512 a: failures 343 (expected 7^3 = 343), mismatches 0
  F_16 (far below the prescribed 2048), n=8, dim W_3 = 4: failures 3 of 40 (expected > 0)
T1 one round at the prescribed field size (no use of P_T)
  n=8 D=3 h=10 |K|=1024: good a in 40 of 40 samples (claim >= 2/3)
  n=8 D=4 h=11 |K|=2048: good a in 30 of 30 samples (claim >= 2/3)
  n=10 D=5 h=12 |K|=4096: good a in 12 of 12 samples (claim >= 2/3)
T2 two composed rounds, explicit monomial coordinates in round 2
  n=8 D=2: n_1=27 (h=9), n_2=33 (h=11); composite good in 25 of 25; violations of A6 / functoriality: 0
T3 structured W_3 (decomposables on a common 4-space) and W_1 inside that 4-space
  n=8 D=4 |K|=2048: good a in 30 of 30 (claim >= 2/3)
T4 arithmetic of A5, A7 and d <= min(n, 256(D+1)) when a round is performed
  145770 pairs (n, D): violations 0; largest number of rounds 2
ALL CHECKS PASSED
```

Limitations, stated exactly: T1 to T3 are random samples, not exhaustive; since the true failure
probability at the prescribed field size is far below the bound 1/3, no failure was observed there,
so these tests confirm the direction of A4 but cannot detect a constant that is too optimistic by a
small factor (the proof, not the test, carries A4). T0 shows the tester does report failures. T2
runs two rounds at parameters where the stopping rule would perform none (n = 8 < 256(D + 1)); it
tests the mechanism of A6, not the halving. A first-draft control in this pass wrongly expected
failure for all a (it fails exactly when all three a_r are nonzero); corrected before recording.

### Verdict

second AI audit: no gap found (pass 2; one remark added).

### For a later pass

Nothing specific is left for this file. The remaining risk of R008 sits in steps 3 and 5 and in
the absence of an end-to-end implementation (item 6).
