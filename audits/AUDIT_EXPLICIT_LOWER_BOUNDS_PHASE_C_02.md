# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md (LB12 to LB14)

## Pass 1, 2026-12-04 (run 13)

- Audited blob: f820a9113116f0940873d86532a91e25fe5e9cd5 (last commit
  touching the file: b225077), before the auditor's appended remarks.
- Scope: every line read; LB12, LB13, LB14 (both versions) rederived by
  hand; LB12 and LB13 recomputed by an independent elimination for
  p=3, 5, 7; the repository script experiments/exterior-lb/phase_c2_check.py
  re-run (same numbers). NOT in scope: the randomized XOR8 search, the
  balanced rank-sum-eight witness for p=3, the cited papers, the
  author-family file EXPLICIT_LOWER_BOUNDS_PHASE_C_02_AUDIT.md (not read).
- Verdict: **second AI audit: no gap found.** One MINOR wording point in
  LB13 (sign of the printed reflections), clarified in the proof file.

### Findings by statement

- **LB12**. OK. γ_2(F_c)=codeword monomial (three perfect pairings of four
  variables). A=Σ_{i<j}L_iL_j by bijectivity of pair projections, γ_2(A)=
  L_1L_2L_3L_4=BD. Addition formula of R010: γ_2(ΣF_c)=Σγ_2(F_c)+Σ_{c<d}F_cF_d.
  All-ones-off-diagonal matrix of odd size N: kernel = all-ones line.
  Test: the identity Q=BD+Σ_{c<d}F_cF_d verified by multiplication for
  p=3, 5, 7.
- **LB13**. OK.
  - Directness of W+span(B,D): the 13 component of ΣhcFc determines h.
  - (2,2) step: for types 13, 14, 23, 24 only products of the (i,j) parts
    of two F's have that multidegree; the two diagonals of the rectangle
    give h_cd=h_c'd'. Same midpoint, ℓ_i(δ) kept, ℓ_j(δ) negated.
    MINOR: printed reflections are the negatives of the literal ones;
    harmless (h is symmetric). Products: lower shear with coefficient 1,
    upper shear with coefficient −2; F_p cyclic, 2 invertible, so all
    elementary shears; SL_2(F_p) is transitive on nonzero vectors.
  - (1,1,2,0) step: pairs (r,u−r),(v−q,q) and (r,v−r),(u−q,q); midpoints
    differ by (u−v)(−1,1)/2, common ℓ_3 value (u+v)/2; every midpoint and
    nonzero displacement occurs. (2,0,1,1) step: midpoints differ by
    (0,(v−u)/4). Both recomputed. Directions (1,−1), (0,1) independent.
  - (1,1,1,1) step: rank N>2 against rank ≤2; reduction modulo the B line
    and the D line; f_c=f, g_c=g by pair projection; η+λ+f+g=0.
    Converse: AB=AD=BD=L_1L_2L_3L_4.
  - Rank: support of J is the even-sum hyperplane of W, A is outside it,
    the remaining part lives on span(A,B,D) and is nonzero (η+f+g=1).
  Test: independent elimination over all basis pairs of S: kernel of μ on
  Λ²S has dimension 2 and meets Λ²W in 0; Q has exactly four lifts in Λ²S,
  ranks [10,10,10,10], [26,26,26,26], [50,50,50,50] for p=3, 5, 7.
- **LB14**. OK. Independent set ⇒ nonsingular diagonal principal submatrix;
  Caro-Wei and Cauchy-Schwarz give d²/(d+2e) ≤ r; weighted Cauchy-Schwarz;
  x²/R−x is increasing for x ≥ R/2 and Σd_i ≥ N ≥ R; at an off-code position
  0 or 2 of the three binary entries are nonzero, so Σe_i=2Z. R ≤ 6t for a
  lift of half-rank t. Fourier version: row and column pair charges are
  bijections onto G* (pair projections of C), so a column has at most s_i
  nonzero entries; the nonzero rows lie in the union of the supports of r_i
  basis columns; the charge-zero positions form a permutation matrix.
  Test: 2975 random low-rank binary matrices, no violation of
  e ≥ (d²/r−d)/2 (1732 of them with d>r).

### Tests run

    python3 audits/scripts/audit_lb_phase_c_01_02.py --p7
    (cd experiments/exterior-lb && python3 phase_c2_check.py)

Output (C_02 part of the auditor script):

    == LB12, LB13
      p = 3 : Q = BD + sum_{c<d} F_c F_d : True
      p = 3 : dim S = 11  dim ker(mu on Lambda^2 S) = 2
         kernel elements inside Lambda^2 W: 0
         ranks of the four lifts of Q in Lambda^2 S: [10, 10, 10, 10]  N + 1 = 10
      p = 5 : Q = BD + sum_{c<d} F_c F_d : True
      p = 5 : dim S = 27  dim ker(mu on Lambda^2 S) = 2
         kernel elements inside Lambda^2 W: 0
         ranks of the four lifts of Q in Lambda^2 S: [26, 26, 26, 26]  N + 1 = 26
      p = 7 : Q = BD + sum_{c<d} F_c F_d : True
      p = 7 : dim S = 51  dim ker(mu on Lambda^2 S) = 2
         kernel elements inside Lambda^2 W: 0
         ranks of the four lifts of Q in Lambda^2 S: [50, 50, 50, 50]  N + 1 = 50
    == LB14: diagonal sparse-rank inequality e >= (d^2/r - d)/2 on random low-rank matrices
      trials: 2975 violations: 0 (trials with d > r, where the bound is nontrivial: 1732 )
    ALL CHECKS PASSED

Repository script: kernel dimension 2, lift ranks 10, 26, 50, product
witnesses of lengths 5, 13, 25, "diagonal-rank inequalities 1200 passed".
Running it modifies a tracked file under experiments/exterior-lb/__pycache__;
restore it with git checkout before committing.

### For a later pass

- LB13 is stated for odd primes. The orthogonal array also exists over
  Z/9 (all six determinants are units); whether rigidity holds there is not
  claimed and was not tested (the shear argument uses that F_p is cyclic
  and a field).
- The Fourier-charge inequality of LB14 has no numerical test with
  non-invariant components.
