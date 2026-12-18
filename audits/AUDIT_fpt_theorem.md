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

## Pass 2, 2026-12-18 (second AI audit, run 265)

- Audited file revision: blob b9d48f5665 (unchanged since pass 1 apart from
  the auditor paragraph of pass 1); repository HEAD 5668aec (shallow clone,
  commit 291a50f of pass 1 is not reachable here).
- Scope: whole file, lines 1 to 463, reread line by line; every statement
  rechecked from its own text. New angle (item 1 of "For a later pass" of
  pass 1): an independent planted implementation of Sections 4 and 6 and of
  step 2 (a) to (c) of the algorithm, with a projection that is NOT
  injective on V and a complement X of ker pi that is NOT a coordinate
  subspace. No code was taken from experiments/a-strength/r318a.py, r318b.py.
- Not done: Section 5 was reread and its inequalities recomputed by hand
  (14 >= 3 log2 24, 38 <= 64 at n_j = 256, sum n_j <= 2 n_1) but not
  retested (pass 1 and items 5, 8 cover it). Step 1 of the algorithm
  (greedy centers) is not exercised: the planted skeleton is given, not
  found. The enumeration over all tuples (e_j) is not run; the correct tuple
  and one perturbed tuple are fed to step 2. The thresholds 8t, 12t play no
  role in the test.

### Findings by statement

| Statement | Check in this pass | Finding |
|---|---|---|
| Lemmas 2, 3 | Reread; used implicitly by the script (contraction of products). | OK |
| Prop. 4, Def. 5, Cor. 6 | Reread. The first pair is always kept as a center, also when c_p = 0; the case Q = 0 is then m = 0. Converse of Cor. 6 uses that the rank of an alternating tensor is even. | OK |
| Lemmas 7 to 9, Prop. 10 | The proof of Prop. 10 was run as an algorithm (`gauge_reduce`): whenever J has a kernel vector, the move E'_j = E_j + y iota_{l_j} E_j keeps the residual and lowers the total rank. 129 such steps, of which 60 on instances built to have a kernel (F_2 = v a, E_1 = v w + ...). | OK |
| Lemma 16 (graph lift) | rank e_j = rank E_j asserted on every good instance; the rebuilt Lambda^2(id + L_j)(e_j) equals E_j exactly (all bidegrees, including (0,2)). | OK |
| Lemma 17 (extension equations) | b_k computed from Q_k, g_j^k, F_i^X exactly as in the text; the systems are solvable on every good instance. | OK |
| Lemma 18 | J_X injective on every good instance. | OK |
| Step 2 (a) to (c), completeness | With the tuple e_j = Lambda^2 pi (E_j) of a gauge-reduced planted solution and a good pi: 324 of 324 instances accept and rebuild the planted tuple. | OK |
| Running time, Section 8 | Reread; nothing new. | OK |

No GAP, no ERROR, no MINOR. The paper file is not modified in this pass.

Reading note (no change needed). The script reports instances where pi is
"not good" in the sense of the paper and step 2 still rebuilds the planted
tuple. This is consistent: the paper asks injectivity on the sum of the
S_j, while Lemmas 16 to 18 only use injectivity on each S_j and of
Lambda^3 pi on im J (pass 1 already noted that the notes ask the weaker
condition). An accept with the planted tuple forces rank e_j = rank E_j and
J_X injective, hence the weaker condition; that this is the explanation is
an inference, the script does not record the weaker condition separately.

### Tests

`pdflatex fpt_theorem.tex` twice, output directory outside the repository:
no error, no undefined reference, the same two overfull boxes as in pass 1.

`python3 audits/scripts/audit_fpt_paper_pass2.py` (21 s, fixed seed):

```
n=12 d=8 m=2 trials=150 forced_kernel=False bad_pi=False
   control wrong e_1: b_k not in image                          115
   good pi                                                      115
   good pi: rebuilt = planted, (c) passes                       115
   pi not good (random)                                         35
   pi not good (random): accept, rebuilt = planted              24
   pi not good (random): b_k not in image                       11
n=12 d=7 m=3 trials=150 forced_kernel=False bad_pi=False
   control wrong e_1: J_X not injective                         9
   control wrong e_1: b_k not in image                          38
   gauge_steps                                                  69
   good pi                                                      47
   good pi: rebuilt = planted, (c) passes                       47
   pi not good (random)                                         103
   pi not good (random): J_X not injective                      19
   pi not good (random): accept, rebuilt = planted              59
   pi not good (random): b_k not in image                       25
n=13 d=6 m=2 trials=150 forced_kernel=False bad_pi=False
   control wrong e_1: J_X not injective                         3
   control wrong e_1: b_k not in image                          70
   good pi                                                      74
   good pi: rebuilt = planted, (c) passes                       74
   pi not good (random)                                         76
   pi not good (random): J_X not injective                      5
   pi not good (random): accept, rebuilt = planted              42
   pi not good (random): b_k not in image                       28
   pi not good (random): fails (c)                              1
n=12 d=8 m=2 trials=60 forced_kernel=True bad_pi=False
   control wrong e_1: J_X not injective                         8
   control wrong e_1: b_k not in image                          41
   gauge_steps                                                  60
   good pi                                                      51
   good pi: rebuilt = planted, (c) passes                       51
   pi not good (random)                                         9
   pi not good (random): J_X not injective                      2
   pi not good (random): accept, rebuilt = planted              6
   pi not good (random): b_k not in image                       1
n=12 d=8 m=2 trials=100 forced_kernel=False bad_pi=True
   bad pi                                                       100
   bad pi: b_k not in image                                     100
n=12 d=5 m=2 trials=150 forced_kernel=False bad_pi=False
   control wrong e_1: J_X not injective                         9
   control wrong e_1: b_k not in image                          27
   good pi                                                      37
   good pi: rebuilt = planted, (c) passes                       37
   pi not good (random)                                         113
   pi not good (random): J_X not injective                      30
   pi not good (random): accept, rebuilt = planted              37
   pi not good (random): b_k not in image                       41
   pi not good (random): fails (c)                              5
all assertions passed
```

What the instances are: m = 2 or 3 random F_j (sums of three products),
random errors E_j of rank 2 or 4, Q = sum M_jk F_j F_k, G_j = F_j + E_j;
the solution is gauge-reduced until J is injective; pi has a random kernel
O of dimension n - d and a random complement X, and the whole instance is
rewritten in the basis (x_i, o_k) by an honest substitution. Negative
controls: (1) a wrong candidate e_1 (one product of two vectors of X
added): rejected in 320 of 320 cases, never accepted; (2) pi killing a
nonzero vector of the sum of the S_j: 100 of 100 rejected at step (a).
Expected from the mathematics before running: control (2) can never
rebuild the planted tuple (rank e_j < rank E_j for some j); the script
asserts this.

Limitations: error ranks 2 and 4 only; m <= 3; random instances, not
adversarial ones; the minimality used is "J injective", which is what
Lemmas 16 to 18 use, not minimal total error rank itself.

### Verdict

second AI audit: no gap found (pass 2; paper not modified).

### For a later pass

1. A true end-to-end toy run (greedy centers with scaled thresholds, then
   enumeration of skeletons, projections and tuples) still does not exist;
   the pieces now exist separately (audit_fpt_step1_pass2.py for step 1,
   this script for step 2 with `algorithm_step2`).
2. The paper could state the weaker goodness condition (injective on each
   S_j); this is an optimization, not a correction.
