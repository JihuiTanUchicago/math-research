# Audit of papers/fpt_theorem.tex (R008, self-contained manuscript)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 291a50f; repository HEAD 1779f04.
- Scope: whole file, lines 1 to 449, read line by line, every lemma
  rechecked from its own text (not by reference to the notes), then
  compared with FPT_STEP1_CLUSTERING.md, FPT_STEP3_GAUGE.md,
  FPT_STEP4_ALTERNATIVE.md, FPT_STEP5_EXTENSION.md, FPT_SUMMARY.md and
  FPT_REFEREE_NOTES.md for constants and interfaces. Compilation checked.
- Auditor: a Claude session of the same model family as one of the two
  systems named in the provenance paragraph.
- Not done: no end-to-end implementation (none can be run at the
  parameters of the theorem; with the identity projection, n <= 256(D+1),
  the extension step is empty, so a toy run would not exercise Section 6).

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Section 1 | Squarefree commutative model; P^2 = 0 without constant term; support and rank as in MASTER.md; lift formula (rank 2r tensor = r products, t products give rank <= 2t); pairing of Lambda^2 V^* with E. | OK |
| Lemma 2 (Leibniz) | Three cases by size of S cap T; the two surviving terms for a single common index are equal. | OK |
| Lemma 3 (contraction) | Two applications of Leibniz; error is 2t products of two vectors. | OK |
| Prop. 4 (clustering) | Equal L-values give distance <= 8t, so at most one center per element of U; every c_p is within 8t of a center; L_p span U; 4t + 8t = 12t; H in Lambda^2 U. | OK |
| Def. 5, count | Number of skeletons: the stated product bounds the exact sum (checked for t < 30). m = 0 reads Q = 0. | OK |
| Cor. 6 | Both directions; the converse needs no rank condition on E_j. | OK |
| Lemmas 7 to 9, Prop. 10 (gauge) | J depends only on restrictions to S_j; G1 expansion; support of the image lies in g(S(C)); G3 uses symmetry and zero diagonal of M; minimality is among legal solutions of the same skeleton, which is how Section 7 uses it. | OK |
| Prop. 12 statement | True; the proof gives the simpler d <= min(n, 256(D+1)). | MINOR, noted in the appended paragraph |
| Lemma 13 (P_T) | Six distinct monomials per triple, exponent multisets separate triples; degree <= 3n - 6. | OK |
| Lemma 14 (theta) | Well defined; value on a basis triple is the 3x3 determinant. | OK |
| Lemma 15 (one round) | n/K and 3n/K per element; (2^{d_1} + 3 2^{d_3}) n <= 4 n 2^D; K >= 12 n 2^D. Exhaustive test at the prescribed field size (below). | OK |
| Proof of Prop. 12 | Recursion, halving for n_j >= 256, goodness by induction with preserved dimensions, size 2^{sum n_j} with sum <= 2 n_1; irreducible polynomial by search. Later rounds need a fixed basis of K^3. | OK; MINOR (basis), noted |
| Lemma 16 (graph lift) | pi injective on S_j gives the graph; Lambda^2(id + L_j) Lambda^2 pi is the identity on Lambda^2 S_j; expansion by bidegree. | OK |
| Lemma 17 (extension equations) | (3,1) part arises only from (2,0) x (1,1); coefficient comparison in Lambda X tensor Lambda O. | OK |
| Lemma 18 | pi(iota_{l pi} C) = iota_l(Lambda^2 pi C); Phi is an isomorphism; injectivity from Prop. 10 and goodness. | OK |
| Algorithm, soundness | Only the verified identity in step (c) is used. | OK |
| Completeness | Budget D = 48 t^2 covers dim sum S_j + dim im J; e_j has rank rk E_j <= 12t and support T_j; uniqueness of the solution of each system; (0,2) terms are rebuilt by Lambda^2(id + L_j). | OK |
| Running time | d <= 256(48 t^2 + 1); 2^{12 t d} elements of rank <= 12t, 2^{24 t^2 d} tuples; per candidate polynomial work. Step 1 must stop once more than 2^{2t} centers exist. | OK; MINOR (wording), noted |
| Against the notes | Constants 8t, 12t, 24 t^2, 48 t^2 agree. The paper asks injectivity on the sum of the S_j (notes: on each S_j): stronger, covered by the budget. The paper drops the (4,0) pre-test of step 5 (not needed, step (c) decides). One convention for D (budget) and d (dimension) throughout. | OK |
| Remarks | Scripts r315.py, r318a.py, r318b.py exist under experiments/a-strength/. MASTER.md says six pages: confirmed. | OK |

No GAP, no ERROR.

### Repair made

papers/fpt_theorem.tex: a paragraph "Auditor revision (2026-11-30, second
AI audit)" appended at the end of Section 8 (four notes, no statement
changed). The file still compiles.

### Tests

`pdflatex fpt_theorem.tex` twice (output directory outside the
repository): no error, no undefined reference on the second run, 6 pages
before and after the appended paragraph; two overfull boxes (1.0pt at
lines 190 to 193, 7.1pt at lines 242 to 245).

`python3 audits/scripts/audit_fpt_paper.py` (about 8 s):

```
n=4 D=1: K=F_128, 2097152 values of a, 4 distinct kernels; 31 pairs (W_1,W_3); worst number of bad a: 8 (lemma: <= 699050); non-injective a: 8
n=4 D=2: K=F_256, 16777216 values of a, 7 distinct kernels; 326 pairs (W_1,W_3); worst number of bad a: 52 (lemma: <= 5592405); non-injective a: 52
n=5 D=1: K=F_128, 2097152 values of a, 4 distinct kernels; 1055 pairs (W_1,W_3); worst number of bad a: 8 (lemma: <= 699050); non-injective a: 8
n=5 D=2: K=F_256, 16777216 values of a, 11 distinct kernels; 207174 pairs (W_1,W_3); worst number of bad a: 256 (lemma: <= 5592405); non-injective a: 256
Proposition (projection family): recursion, halving, final dimension <= min(n, 256(D+1)), sum of exponents <= 2 n_1: OK on the grid
skeleton count bound: OK for t < 30
```

This is the test left open by the audit of FPT_STEP4_ALTERNATIVE.md: the
field has the size prescribed by the paper, all a in K^3 and all pairs
(W_1, W_3) within the budget are covered. It does not use P_T or theta:
ker pi_a is computed from the zero sets of the p_v, and
ker Lambda^3 pi = (ker pi) Lambda^2 V (itself confirmed by brute force on
200 random maps per case). Limitation: n <= 5 and D <= 2, where almost
every a is injective, so the lemma holds with a very large margin and the
test says little about tightness.

### Verdict

second AI audit: no gap found (one paragraph of notes appended).

### For a later pass

1. Rederive Lemma 17 with a planted instance in which pi is not
   injective on V (the scripts r318a/b do this; an independent
   reimplementation by the auditor does not exist).
2. The provenance paragraph should be updated by the owner if the status
   of the cross-reading changes; the auditor did not edit it.
