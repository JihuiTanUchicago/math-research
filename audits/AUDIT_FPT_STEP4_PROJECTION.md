# Audit of proofs/FPT_STEP4_PROJECTION.md (R008, step 4, Vandermonde-type family)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 0fa3486; repository HEAD 1779f04.
- Scope: whole file, lines 1 to 137, read line by line. Interface checked:
  the use of "P3/P4" and of the "two-stage family" in
  FPT_STEP5_EXTENSION.md sections 3 to 5. The archived fragment
  universal_projection.tex was not re-read.
- Auditor: a Claude session of the same model family as the author.
- Role of this file: it is the second route (exponent 2^{O(t^4 log t)}).
  papers/fpt_theorem.tex does not use it.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Target | Sum of dim S_j <= N and dim W_3 <= N; in R008 both are <= 24 t^2. Injective on each S_j is what Lemma X1 of step 5 uses. | OK |
| P0 | Expansion of pi(v_1) pi(v_2) pi(v_3) with f_i^2 = 0; coefficient is the 3x3 permanent, equal to the iterated contraction. Tested (200 random cases). | OK |
| P1 | Three successive nonzero linear maps, each nonzero with probability >= 1/2 conditionally on the earlier choices. Exhaustive for n = 4: minimum 1344 of 4096, bound 512. | OK |
| P2 | (7/8)^{D/3} <= 2^{-N-1}; fewer than 2^N nonzero w; number of nonzero vectors of the S_j is at most sum (2^{k_j} - 1) < 2^N; D >= N + 2. Both unions are strictly below 1/2, so the failure probability is below 1. Constant 15.6 N + 19 correct (3/log2(8/7) = 15.57). | OK |
| P3 (i) | The F_2-linear map Lambda^3_{F_2}(K^R) -> Lambda^3_K(K^R) exists (the K-wedge is F_2-trilinear and alternating). Only the direction "K-injective implies F_2-injective" is used. Tested directly in Lambda^3 F_2^{66} for 216 pairs. | OK |
| P3 (ii) | The coordinate is a 3x3 minor; the exponent sum is minimized by a unique bijection (strict rearrangement inequality, the exponents in R and the indices being distinct positive integers); omega is injective because indices are <= n < B. Tested formally. | OK |
| P3 (iii) | Echelon basis with distinct minimal omega; lowest term of the entry (r, s) is alpha^{r mu_s} with coefficient 1; unique minimizing permutation; other permutations contribute only higher exponents. Degree: row r has degree <= r n (B^2 + B + 1) <= 3 r B^2 n, and sum of r up to N is <= N^2. Tested formally (310 random targets, n = 4, 5, 6). | OK |
| P3 (iv) | Same argument with exponents r = 1..k_j (these belong to R since k_j <= N); degree <= k_j^2 n; sum over j <= N^2 n. | OK |
| P3 statement | R may have fewer than 3N elements when N >= n + 1; alpha = 0 is always bad and is counted; q may be compared with Delta formally. | MINOR, remarks 1 and 2 added |
| P4 | Images under a good map keep their dimensions, so P3 applies again. Constant number of stages: O(N log N + N log log n), correct. "Iterating until the dimension stops decreasing gives O(N log N)": correct, but the number of stages is not constant and the family size of the full iteration is not bounded in the text. | MINOR, quantified in remark 3 |
| Last section, bullet 2 | "Enumerating all linear maps from dimension O(t^2 log t) to O(t^2), at cost 2^{O(t^4 log t)}": needs the full iteration, hence remark 3; with it the claim holds (family size f(N) n^{O(1)} is dominated). | OK with remark 3 |
| Interface with step 5 | Step 5 uses two stages only: size O(N^2 n^3) O(N^2 n_1^3), dimension O(t^2 (log t + log log n)), tuples 2^{O(t^4 log t)} (log n)^{O(t^4)}. These follow from P3 applied twice. (log n)^{O(t^4)} <= f(t) + n, so the bound is fixed-parameter, but it is not literally of the form 2^{O(t^4 log t)} poly(n) unless this standard estimate is added; FPT_STEP5_EXTENSION.md section 5 should be read with that in mind. | OK (note for item 20) |

No GAP, no ERROR.

### Repair made

proofs/FPT_STEP4_PROJECTION.md: section "Auditor revision (2026-11-30,
second AI audit)" appended, three remarks, no statement changed.

### Tests

`python3 audits/scripts/audit_fpt_step4_projection.py` (about 20 s):

```
P1: n=4, min over 15 nonzero w of #{(x,y,z): w(x,y,z)=1} = 1344 of 4096; bound 512: OK
P0: identity holds in 200 of 200 random cases (n=5, D=6)
P3 formal: n=5 N=3: 150 random targets, lowest terms, nonvanishing and degree bounds all as claimed
P3 formal: n=6 N=4: 60 random targets, lowest terms, nonvanishing and degree bounds all as claimed
P3 formal: n=4 N=4: 100 random targets, lowest terms, nonvanishing and degree bounds all as claimed
field F_2048 (modulus 0b100000000101), Delta = 1216, R = [1, 2, 5, 10, 25, 50]
P3 over F_2048, n=4, N=2: 6 random targets, all 2048 alpha each; max number of bad alpha = 2 (bound Delta = 1216); K-good => F_2-good confirmed for 216 pairs (alpha, w)
P4: stage(n) <= n/2 whenever n >= 200 N (1 + log2 N): 1806 cases OK; from n = 2^4000 at most 6 stages reach n <= n*
```

"P3 formal": the matrix of T_r-coordinates is built with entries as formal
polynomials in alpha over F_2 and the determinant is expanded over all
permutations; checked: lowest exponent of every entry, nonvanishing,
lowest exponent of the determinant equal to the predicted minimum, degree
bound; the same for the supports. Limitations: N <= 4 and n <= 6; the case
N >= n + 1 (collisions in R) was examined by hand only; the field test has
a single (n, N).

### Verdict

second AI audit: no gap found (three remarks added).

### For a later pass

1. Rederive (iii) for a W_3 whose K-span is larger than expected: not
   needed (injectivity on the K-span is proved), but the converse of (i)
   is false in general and must never be used.
2. A formal test with N >= n + 1.

## Pass 2, 2026-12-18 (second AI audit, run 265)

- Audited file revision: blob 98ad4c34d8 (the text of pass 1 with its auditor
  section); repository HEAD 5668aec.
- Scope: whole file, lines 1 to 179, reread line by line; P0, P1, P2 and the
  four parts of P3 rederived by hand from the statements; the arithmetic of
  auditor remark 3 of pass 1 rechecked (Delta + 1 <= 4 N^2 (n+1)^3 because
  4 N^2 (n+1)^3 - Delta = N^2 ((n+1)^2 (n+4) - n) >= 1; hence the ceiling is
  below 3 + 2 log2 N + 3 log2 (n+1)). New angle: item 2 of "For a later
  pass" of pass 1, the regime N >= n + 1 with collisions in R, by a formal
  test; and claim (ii) on ALL triples of R.
- Not done: no test over an actual field in this pass (pass 1 has one);
  P4 beyond the arithmetic above; universal_projection.tex not opened.

### Findings by statement

| Statement | Check in this pass | Finding |
|---|---|---|
| P0, P1, P2 | Rederived: permanent = iterated contraction in characteristic 2; three conditional halvings; (7/8)^{D/3} <= 2^{-N-1}, both unions strictly below 1/2. | OK |
| P3 (i) | Only "K-independent implies F_2-independent" is used, for vectors and for Lambda^3. | OK |
| P3 (ii) | Checked for every triple i < j < l of R (not only the T_r) and every a < b < c, with collisions in R: the lowest exponent is l a + j b + i c. | OK |
| P3 (iii) | With collisions in R the T_r remain N distinct 3-subsets of R (asserted). Lowest term of every entry, determinant nonzero, its lowest exponent equal to the predicted minimum, degree <= 3 N^2 B^2 n: 362 targets, N' up to 7. | OK |
| P3 (iv) | Rows r = 1..k_j; lowest terms, nonzero determinant, degree <= k_j^2 n, sum <= N^2 n. | OK |
| P4 and auditor remark 3 | Arithmetic rechecked by hand as above. | OK |

No GAP, no ERROR, no MINOR. The proof file is not modified in this pass.

Reading note: "B > n" is sufficient for the injectivity of omega, not
necessary (omega is still injective for n = 5 with B = 2 or 3). The note
does not claim necessity.

### Tests

`python3 audits/scripts/audit_fpt_step4_projection_pass2.py` (2 s, fixed seed):

```
n=3 N=4 B=4 |R|=10 (3N=12): (ii) on all 120 triples of R; 20 targets: (iii), (iv) as claimed; max degree 57 <= 2304
n=3 N=6 B=4 |R|=16 (3N=18): (ii) on all 560 triples of R; 20 targets: (iii), (iv) as claimed; max degree 57 <= 5184
n=4 N=5 B=5 |R|=13 (3N=15): (ii) on all 286 triples of R; 150 targets: (iii), (iv) as claimed; max degree 1124 <= 7500
n=4 N=7 B=5 |R|=19 (3N=21): (ii) on all 969 triples of R; 100 targets: (iii), (iv) as claimed; max degree 1124 <= 14700
n=5 N=6 B=6 |R|=16 (3N=18): (ii) on all 560 triples of R; 60 targets: (iii), (iv) as claimed; max degree 4283 <= 19440
n=5 N=7 B=6 |R|=19 (3N=21): (ii) on all 969 triples of R; 12 targets: (iii), (iv) as claimed; max degree 5657 <= 26460
control n=5 N=3 B=3 (omega injective: True): determinant of (iii) identically zero in 0 of 100 targets
control n=5 N=3 B=2 (omega injective: True): determinant of (iii) identically zero in 0 of 100 targets
control B=2 n=7, w = z1z2z7 + z1z3z5: lowest term alpha^{15 r} cancels for r = 1..5 (as expected)
all assertions passed
```

Honest record of the controls: the first two "control" lines come from a
first draft that expected the determinant to vanish for B <= n at n = 5;
that expectation was wrong (omega is injective there) and the lines are
kept as they are. The third control was derived from (ii) before running.

Limitations: n <= 5 and N <= 7 for the determinant test; formal
polynomials only.

### Verdict

second AI audit: no gap found (pass 2; proof file not modified).

### For a later pass

Nothing specific. This file is the second route (exponent
2^{O(t^4 log t)}) and papers/fpt_theorem.tex does not use it.
