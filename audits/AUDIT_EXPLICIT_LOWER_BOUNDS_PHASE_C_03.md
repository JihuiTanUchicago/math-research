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
