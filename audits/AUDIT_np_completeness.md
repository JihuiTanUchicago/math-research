# Audit of papers/np_completeness.tex (checklist item 27)

## Pass 1, 2026-12-11 (second AI audit, run 159)

- Audited file revision: blob 2e10ed4478, last modified in commit 8739bc6; HEAD 41b3084.
- Scope: the whole file, lines 1 to 468, read line by line; every lemma rederived by hand.
  Note on the checklist wording ("against R006, R007"): the manuscript does NOT follow the 3-SAT route of
  R006 and R007. It is the CLIQUE route of proofs/HARD02_CLIQUE_HARDNESS.md (audited in row 22c), with the
  elementary forcing theorem (threshold 8t^2 + 2tp, no cited rank theorem). It was compared with that note
  (same statements, same constants) and, for the one sentence that mentions it, with
  proofs/R007_LINEAR_HARDNESS.md (Remark 3, "t <= 86m": agrees with line 7 of the note).
- Auditor: a Claude session of the same model family as the author; not the independent human review.

### Findings by statement (numbering of the compiled paper)

| Statement | Check | Finding |
|---|---|---|
| Section 3, membership | sigma <= C(n,4) since a quartic monomial is one product; certificate of t < C(n,4) pairs; t in binary handled by the first test. | OK |
| Lemma 3 (CLIQUE to SBVC) | Chain C(q,2) <= M - abs(R_0) <= abs(E(G[L_0])) <= C(abs(L_0),2) <= C(q,2); q >= 2 forces abs(L_0) = q. b_R >= 0 by the assumption M >= C(q,2). | OK |
| Lemma 5 (SBVC to TSC) | Arbitrary subspaces B_0, C_0; independence of the a_e; a pure tensor vanishes in the quotient iff a factor does. | OK |
| Lemma 6 (equal budgets) | Contraction by alpha vanishing on the first subspace has matrix rank <= 2K; projection to (U_{A,i}, V_{A,i}) kills T, T_B (second factor in P_B), T_C (second factor in a V_{C,i'}), T_A for i' != i; L = 2K + 1 > 2K. Double annihilator gives P_A in the subspace. Projection pi kills every padding term; dimension count K - (K - a). | OK |
| Proposition 7 (relative strength) | I_4 is the monomial ideal part "two factors in one block"; complement z A B C; product formula (1) rederived term by term; reduction to reduced factors changes the sum inside I_4; pairing of indices 2i - 1, 2i in the converse checked (f_A = a_{2i-1} meets G_BC = M_{2i-1}^{BC}). k = 0 is consistent (T = 0). | OK |
| Lemma 8 (double contraction) | Leibniz twice; R is 2a products of two vectors. Same identity as in FPT step 1, verified numerically there today (963 pairs). | OK |
| Lemma 9 (kernel bound) | Applied later to K_Y of rank 2a with a <= t; the support is spanned by the K(phi_{x,y}), each of rank <= 4a, and has dimension 2a. | OK |
| Lemma 10 (symplectic completion) | Formula for h'_j checked: omega(h_i, h'_j) = delta_ij, omega(h'_j, h'_l) = 0; Omega is determined by the map it induces. | OK |
| Theorem 11 (forcing) | Each bidegree rederived: (0,4) gives K_Y in ker mu_Y; (2,2) has exactly the three kinds of terms alpha beta, beta alpha, gamma gamma (alpha gamma has bidegree (3,1), beta gamma (1,3)); gamma(e)gamma(f) lies in Lambda^2 X (x) Lambda^2 M; the lambda_i exist because S_Y + Lambda^2 M contains no nonzero combination of the P_i and the P_i are independent; D_i = alpha(h_i); isotropy through K_Y(lambda_j) in S_Y; (4,0) part with k = t - r. | OK |
| Lemma 12 (probes) | Index range of the v_m; polynomial argument. | OK |
| Section 9 (composition, sizes) | a = 0, b = q, c = M - C(q,2), K = 2k >= max; 2l = 8t^2 + 2tp + 2; dim A = 2M (edges of the incidence graph), p = O(N^4), r = O(N^8), t = O(N^8), l = O(N^16), number of variables p + 2l + r - 1. Trivial cases need one fixed yes and one fixed no instance (exist: Q = 0; a monomial with t = 0). | OK |
| Source line 18 | Comment says the review status is in Section 9; it is Section 10. Invisible in the PDF. | MINOR, annotated |

No GAP, no ERROR. The mathematical text is unchanged.

### Tests

1. `python3 audits/scripts/audit_np_completeness_forcing.py` (standard library, under 1 s). New: a planted
   test of the CONVERSE of Theorem 11 that follows the proof (this was the open item of row 22c). A
   decomposition of Q* into t products is built with one zero product having mixed parts (three kinds), then
   scrambled by a random symplectic change of basis; the proof's extraction (S_Y, M, lambda_i, h_i, completion,
   degree (4,0) identity) is executed and every intermediate claim asserted.

```
S  invariance of sum Psi(e_j)Psi(f_j) under symplectic change of basis: 200 cases OK (n = 7, t <= 3)
F  p=4 r=1 k=1 t=2 threshold=48 zero product=shared: 6 instances OK; (n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = [(54, 25, 2, 3, 2, 3), (54, 25, 2, 3, 2, 4)]
F  p=4 r=1 k=1 t=2 threshold=48 zero product=square: 4 instances OK; (n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = [(54, 25, 0, 3, 2, 1), (54, 25, 0, 3, 2, 3), (54, 25, 0, 4, 4, 2)]
F  p=4 r=1 k=1 t=2 threshold=48 zero product=probe: 4 instances OK; (n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = [(54, 25, 0, 1, 0, 2), (54, 25, 0, 2, 2, 1), (54, 25, 0, 2, 2, 2), (54, 25, 0, 2, 2, 3)]
F  p=4 r=1 k=1 t=2 threshold=48 zero product=None: 4 instances OK; (n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = [(54, 25, 0, 0, 0, 0)]
F  p=4 r=1 k=2 t=3 threshold=96 zero product=shared: 3 instances OK; (n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = [(102, 49, 2, 3, 2, 5), (102, 49, 2, 3, 2, 6)]
F  p=5 r=2 k=1 t=3 threshold=102 zero product=shared: 2 instances OK; (n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = [(110, 52, 2, 3, 2, 4)]
F  p=5 r=2 k=1 t=3 threshold=102 zero product=probe: 2 instances OK; (n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = [(110, 52, 0, 2, 2, 3), (110, 52, 0, 2, 2, 5)]
F  p=5 r=2 k=2 t=4 threshold=168 zero product=None: 1 instances OK; (n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = [(176, 85, 0, 0, 0, 0)]
control: functional not vanishing on S_Y + Lambda^2 M: alpha(h_i) != D_i in 7 of 31
ALL CHECKS PASSED
```

   Honest limitation: the decompositions are symplectic scrambles of an aligned decomposition plus one zero
   product; dim S_Y <= 2 and dim M <= 4 in all instances, far below the bounds 2t and 2tp. A decomposition
   with a large kernel part K_Y is not produced by this generator. The control shows the vanishing condition on
   S_Y + Lambda^2 M is used (7 failures of 31 without it).
2. Lemma 3, Lemma 5, Lemma 6 and Proposition 7 were tested on small instances in the audit of the note
   (audits/AUDIT_HARD02_CLIQUE_HARDNESS.md, script audit_hard02.py); the statements in the manuscript are the
   same and the tests were not repeated.
3. `pdflatex np_completeness.tex` twice: compiles, 6 pages, no undefined reference (three font-shape
   warnings for small capitals inside emphasized text).

### Verdict

second AI audit: no gap found (one source comment corrected).

### For a later pass

- A decomposition of some Q* with dim S_Y close to 2t (a genuinely non-aligned solution), for instance from an
  exhaustive search at very small size with low-rank P_i, to see the role of the threshold.
- Lemma 6 with K = 2 has not been tested exhaustively anywhere (only K = 1 sizes are feasible).
- This manuscript most needs a human reader for Theorem 11; everything else is routine.
