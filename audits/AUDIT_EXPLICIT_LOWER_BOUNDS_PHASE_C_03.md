# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md (LB15, LB16)

## Pass 1, 2026-12-04 (run 14)

- Audited blob: 178f801b6e2a06864aeff5d3180818c59d79f31c (before the
  auditor's appended remarks).
- Scope: every line read; LB15 (upper bound, steps 1 to 3) and LB16
  rederived by hand; LB15 verified through the COMPLETE kernel of mu on
  Lambda^2 S for p=3 (all 33 spaces: 3 splits, all P with |P|<=2) and for
  p=5 (9 spaces: 3 splits, P = empty, {1,2}, {1,3}); LB16 ranks recomputed
  for p=3,5,7,11,13; the repository script phase_c3_check.py re-run (same
  output as phase_c3_results.txt). NOT in scope: the side remark of the
  computational section on the mixed W x E_ij kernels of dimension N+1 was
  only reproduced by re-running the repository script, not rederived (the
  text says it is not used); p=7 for LB15 only through the repository
  script; the literature sentence at the end; the author-family file
  EXPLICIT_LOWER_BOUNDS_PHASE_C_03_04_AUDIT.md (not read).
- Verdict: **second AI audit: no gap found.** Two remarks appended to the
  proof file (no change to statements).

### Findings by statement

- **LB15, set-up.** OK. Directness: an element of W has the same
  coefficient function on all six pair bases, the other summands vanish
  on a cross pair. dim = 3N + |P| p(p-1)/2; for |P|=2 it is 4p^2-p =
  (1/2) binom(4p,2). Upper bound: J + B∧D with B=L_iL_j in E_ij, D=L_kL_l
  in E_kl; rank N-1+2.
- **Step 1.** OK. A product of two basis elements of S of multidegree
  (2,2) in groups r,s (opposite sides) is (rs)(rs) or (rr)(ss); rs terms
  occur only in the F_c; (rr)(ss) needs r,s both in P. Rectangle identity
  h_cd = h_c'd' with equal midpoints; invariance of v -> h_{m+v,m-v}
  under the reflection R_rs (and under v -> -v by symmetry). The four
  cross pairs form a 4-cycle; a contaminated pair needs P = {r,s}, so at
  most one; the three clean ones form a path, e.g. ik, il, jk. Checked:
  R_il R_ik = (a, b + 2a(alpha/beta - gamma/delta)), a nontrivial shear
  with axis a=0; R_jk maps that axis to the line spanned by
  (2 beta/alpha, -1), a different line; two transvection groups with
  different axes generate SL_2(F_p), transitive on nonzero vectors.
- **Step 2.** OK. Multidegree r^2 u v with r not in P and u,v the other
  side: only (ru)(rv), both cross, so only H_WW. The two contributing
  pairs have midpoints differing by a nonzero vector of ker l_r, and every
  (midpoint, displacement) occurs (one of s,t is enough to reach any first
  coordinate, the l_r value fixes the rest because beta != 0). Two
  indices r outside P give two distinct directions.
- **Step 3.** OK. Four-partite part of mu(H) = lambda [ (ik|jl part of J)
  + (il|jk part of J) ] + selected block; each J part is
  sum_{c != d} e_ik,c e_jl,d = L_1L_2L_3L_4 + Q; they cancel. The selected
  block of the coefficient matrix of H is then the 12|34-type flattening
  of Q, a permutation matrix of rank N; rank H is even.
- **Necessary condition paragraph.** OK (restatement of membership in S).
- **LB16.** OK. (K^Gamma X)_{ab} = (X^T P + P X^T)_{ab}; K^Gamma is
  symmetric; kernel = {X : X^T commutes with P}, dimension p; I and P lie
  in it; Gram matrix of vec(I), vec(P) is the identity (p odd, disjoint
  supports), so im K meets im K^Gamma = (ker K^Gamma)^perp trivially.
  Remark: the centralizer dimension needs no splitting field.
  Modelling sentence checked: the (2,2) coefficient of F.E at
  x_a x_c y_b y_d is (K + K^Gamma)_{ab,cd} (verified by multiplication at
  p=3).

### Tests

Command: `python3 audits/scripts/audit_lb_phase_c_03_04.py` (p=3 part,
well under a minute of CPU) and the same with `--p5` (several minutes).
Output (abridged):

```
== LB15, p = 3: all 3 partitions x 11 sets P with |P| <= 2
   ... dim S 27 / 30 / 33, ker mu 75 / 122 / 169 or 178 ...
  spaces passing all checks: 33 of 33
== LB15 controls, p = 3: |P| = 3, 4
   P (0,1,2) dim S 36 ker mu 236 | pi(ker)=0 False, WW(ker) in <J> False   (same for the other three)
   P (0,1,2,3) dim S 39 ker mu 316 | pi(ker)=0 False, WW(ker) in <J> False
== LB15, p = 5
   9 spaces: dim S 75 / 95, ker mu 453 / 1241 / 1141 / 1151
  spaces passing all checks: 9 of 9
== sum_{c<d} G_c G_d, G_c = F_c + alpha e_ij,c + beta e_kl,c: as stated (p = 3, 5)
== LB16: p = 3,5,7,11,13: rank K^Gamma = N - p, rank(K + K^Gamma) = N - p + 2
```

The checks per space: Q is in the image; every kernel element has zero
selected block and W-W block in {0, J}; the computed lift has selected
block = identity (codeword indexing).

### For a later pass

- Whether the minimum half-rank is still (N+1)/2 for |P| = 3 (the proof
  does not extend; undecided).
- LB15 at p=7 through the complete kernel (heavy in Python; use C).

## Audit pass 2 (2026-12-18, run 276, second AI audit)

- Audited file: proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md, blob c4ee33b6e4,
  last commit touching it 5e57c9d (unchanged since pass 1 apart from the
  auditor revision). 75 lines, reread completely.
- Scope: LB15 (theorem, three steps, "necessary condition" paragraph) and
  LB16 (claim and realizability remark). New angle, from the list of
  pass 1: the COMPLETE kernel of mu on Lambda^2 S at p = 7 (pass 1 had the
  complete kernel for p = 3 and for 9 spaces at p = 5), with a test that
  follows the structure of the proof instead of enumerating ranks.
  Not in scope: phase_c3_check.py and pilot.py (not re-run, not read), the
  "Computational verification" paragraph about W (x) E_ij kernels of
  dimension N + 1 (not used by the proof), the literature remarks.

### Findings by statement

- LB15, dimension and upper bound: OK. dim S = 3N + |P| p(p-1)/2; at
  |P| = 2 this is 4p^2 - p = dim Lambda^2 V / 2. B = L_iL_j lies in E_ij.
- LB15, step 1: OK. Rederived for the split 12|34: a (2,2) monomial on the
  groups r, s of a cross pair receives E_rs x E_rs (only W has E_rs
  components) and E_rr x E_ss (needs r, s both in P). With |P| <= 2 at most
  one of 13, 14, 23, 24 is contaminated; any three of them contain two
  pairs with a common group; the two reflections compose to a nontrivial
  shear because alpha/beta != gamma/delta; the third reflection moves its
  fixed line; two nontrivial transvections with different fixed lines
  generate SL_2(F_p), p prime.
- LB15, step 2: OK. Multidegree (2,1,1) with r repeated, r not in P:
  E_ru x E_rv (only from W) or E_rr x E_uv (absent); W ^ E_uv terms do not
  have this multidegree. Parameter pairs and midpoint difference
  ((b-b')/(2 alpha), (b'-b)/(2 beta)) checked; two different r give two
  different kernel lines.
- LB15, step 3: OK, and this is the step that carries the bound. The
  blocks (E_13, E_24) and (E_14, E_23) of the alternating matrix of H come
  from H_W only and both equal lambda (all-ones minus identity) in codeword
  coordinates, with tensor lambda (L_1L_2L_3L_4 + Q) each, so they cancel.
  The monomials e e' (e in E_ij, e' in E_kl) are pairwise distinct, so the
  block (E_ij, E_kl) is exactly the flattening of Q, a permutation matrix
  of rank N; rank H >= N, rank even, N odd.
- "Necessary condition for improvement": OK as a restatement of the
  theorem (first sentence); the second sentence is a loose paraphrase and
  is not used anywhere.
- LB16: OK. K^Gamma X = X^T P + P X^T rederived from the index convention;
  kernel = {X : X^T commutes with P}, dimension p; I and P lie in it;
  Gram matrix of vec(I), vec(P) on {I, P} is the identity because p is
  odd; im K meets im K^Gamma trivially. Ranks recomputed for
  p = 3, 5, 7, 9, 11, 13, 15, 21 (the proof uses only that p is odd, and
  the claim indeed holds for the composite values).
- MINOR (remark only, statement unchanged): as for LB13, the conclusion of
  steps 1 to 3 also holds in the tested cases with fourth form a + 3b and
  a + 4b at p = 5 (the proof covers them too: it uses only pairwise
  independence of the four forms). The theorem is stated for the code of
  LB09 only.

### Tests

The test is linear, so it is complete for the spaces listed: on a basis of
the whole kernel of mu on Lambda^2 S, (a) the W-W block is a multiple of J
and (b) the block (E_ij, E_kl) in monomial coordinates is zero; for the
explicit lift H0 = J + L_iL_j ^ L_kL_l the block is the permutation matrix
of Q and mu(H0) = Q is checked by multiplication. Hence every lift in
Lambda^2 S has rank >= N, so N + 1.

    $ python3 audits/scripts/audit_lb_phase_c_03_pass2.py 7
    == LB16: rank K^Gamma, rank (K + K^Gamma), expected N - p, N - p + 2
       p=3: 6 8 ... p=21: 420 422   (all eight True)
    == LB15: complete kernels, all spaces with |P| <= 2
    p=3 ... 12|34 P=[1, 2] dimS=33 dim Lambda^2 S=528 kernel dim=178  W-W block not in span(J): 0  selected block nonzero: 0
    p=3 ... 12|34 P=[1, 3] ... kernel dim=169 ... 0 ... 0
       p=3: 33 spaces, (a) and (b) hold on every kernel basis element
    p=5 ... 12|34 P=[1, 2] dimS=95 dim Lambda^2 S=4465 kernel dim=1241 ... 0 ... 0
    p=5 ... 12|34 P=[1, 3] ... kernel dim=1141 ... 0 ... 0
       p=5: 33 spaces, (a) and (b) hold on every kernel basis element
    == LB15 controls, |P| = 3 and 4 (p = 3): failures expected
    P=[1, 2, 3] dimS=36 kernel dim=236  W-W block not in span(J): 12  selected block nonzero: 12
    P=[1, 2, 4] / [1, 3, 4]: 12, 12;  P=[2, 3, 4]: 13, 13;  P=[1, 2, 3, 4]: kernel dim=316, 38, 38
    == LB15 with other fourth forms, p = 5, P = {1,3}
    a+3b 12|34 kernel dim=1141; a+3b 13|24 1268; a+4b 12|34 1151; a+4b 13|24 1241; (a), (b) hold in all four
    == LB15, p = 7, complete kernels
    p=7 12|34 P=[1, 2] dimS=189 dim Lambda^2 S=17766 kernel dim=4548 ... 0 ... 0
    p=7 12|34 P=[1, 3] ... kernel dim=4089 ... 0 ... 0
    p=7 14|23 P=[2, 4] ... kernel dim=4117 ... 0 ... 0
    (47 s in total)

One-off call of `lb15(7, part, P)` for all 18 spaces with |P| = 2 at p = 7
(2 min 40 s, not part of the default run): (a) and (b) hold in all 18;
kernel dimensions 4548 (P = one side) and 4089 (P across) for the splits
12|34 and 13|24, 4645 and 4117 for 14|23. The kernel dimension is not
claimed by the note; the asymmetry of the split 14|23 was not investigated.

### Verdict

Second AI audit, pass 2: no gap found. Proof file not modified.

### For a later pass

- Still open from pass 1: is the minimum half-rank (N+1)/2 for |P| = 3?
  The controls show that the proof method fails there (kernel elements
  with nonzero selected block), which decides nothing about the minimum.
  At p = 3 this is a minimum-rank problem on an affine space of dimension
  236 and needs a real argument or a SAT run; it is a research question
  rather than an audit item.
