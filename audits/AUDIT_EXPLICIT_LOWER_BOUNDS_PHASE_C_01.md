# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md (LB08 to LB11)

## Pass 1, 2026-12-04 (run 13)

- Audited blob: 8627de4933be6b523443899746c917557e832683 (last commit
  touching the file: b225077), before the auditor's appended remarks.
- Scope: every line read; LB08, LB09, LB10, LB11 rederived by hand step by
  step; numerical claims recomputed with independent code. NOT in scope: the
  "Phase B computational follow-up" paragraph (Z3 timeouts, no claim follows
  from them), the scripts check.py and mds_gamma.py (not run), the literature
  paragraph (preprint and repository not opened), and the author-family file
  EXPLICIT_LOWER_BOUNDS_PHASE_C_01_AUDIT.md (not read, for independence).
- Verdict: **second AI audit: no gap found.** Two MINOR wording points
  (clarified in an "Auditor revision" section of the proof file).

### Findings by statement

- **LB08**. OK. Tensor T[i,j,k,l]=δ_ij δ_kl+δ_ik M_jl. 12|34: I⊗M+vec(I)vec(I)^T,
  M invertible, determinant factor 1+vec(I)^T(I⊗M⁻¹)vec(I)=1+tr(M⁻¹).
  13|24: I+vec(I)vec(M)^T, factor 1+tr(M). 14|23: X↦X+X^T M; a kernel
  element has X=M^T X M; the eigenvalues of X↦M^T X M are the products
  α^{i}α^{j}, i,j∈{1,2,4}, exponents {2,3,4,5,6,8≡1}, never ≡0 mod 7.
  γ_2(Q)=ABCD: the stated monomial is forced term by term and M_45=1 for the
  stated block. MINOR: the sentence on the two traces (tr(M)=0 always; only
  tr(M⁻¹) needs an even number of blocks).
  Test: ranks for m=6, 12 are (m²,m²,m²); negative control m=3, 9 gives
  (m²−1,m²,m²). For m=6, γ_2(Q) computed from the monomials of Q (without
  R010) equals ABCD (832 monomials) and contains the stated monomial.
- **LB09**. OK. Pairwise determinants of the forms a, b, a+b, a+2b are
  1, 1, 2, −1, −1, 1: units for odd p. The restriction x_a=0 (a≠0) gives
  x_0 times p disjoint cubic monomials; LB05 (audited in run 12) gives ≥p;
  monotonicity under linear images is immediate from the definition.
- **LB10**. OK. Coefficients of γ_j of a sum of monomials are parities of
  j-matchings (definition of R010). The involution is the hypergraph
  automorphism x_a↦x_a, y_b↦z_{−b}, z_c↦y_{−c}, w_d↦w_{−d}; an invariant
  matching consists of fixed edges, which all contain w_0, so no perfect
  matching is invariant and N is even. A (p−1)-matching misses one label per
  group and the missing labels form a codeword (sums over F_p vanish), so
  such matchings covering V∖e correspond to perfect matchings containing e,
  N/p of them by edge transitivity: even. MINOR: the involution is written
  as if it were coordinatewise.
  Test: h_γ(Q_p)=1, 3, 5 for p=3, 5, 7. Numbers of matchings of sizes
  p−2, p−1, p: (9,0,0), (100,50,10), (882,196,28); every coefficient of
  γ_{p−1}, γ_p is even; γ_5(Q_7) has 588 odd coefficients.
- **LB11**. OK. Translation eigenvalues, C^⊥ of size p², coefficients of Q_p
  equal to the indicator of C^⊥ (p odd, so p²=1 in K), bijective pair
  projections of C^⊥, partial permutation shape of invariant tensors,
  covering of the p² positions. Lift part: only the three blocks
  E_12⊗E_34, E_13⊗E_24, E_14⊗E_23 of Λ²E have multidegree (1,1,1,1); each
  flattening is an off-diagonal block of the matrix of H. Orbit tradeoff:
  d odd, sum of the orbit is an invariant lift of d·Q_p=Q_p.
  Test (p=3, K=F_4): Fourier coefficients of Q_3 are the indicator of C^⊥
  (81 positions); minimum of r_12+r_13+r_14 over all 2^18 invariant binary
  decompositions is 9.

### Tests run

    python3 audits/scripts/audit_lb_phase_c_01_02.py        (p = 3, 5)
    python3 audits/scripts/audit_lb_phase_c_01_02.py --p7   (adds LB13 at p = 7)

Output (C_01 part):

    == LB08: ranks of the 12|34, 13|24, 14|23 flattenings
      m = 3 ranks (8, 9, 9) m^2 = 9 (claim only for 6 | m)
      m = 6 ranks (36, 36, 36) m^2 = 36
      m = 9 ranks (80, 81, 81) m^2 = 81 (claim only for 6 | m)
      m = 12 ranks (144, 144, 144) m^2 = 144
      m = 6: ABCD has 832 monomials; stated monomial present: True
      gamma_2(Q) from monomials equals ABCD: True
    == LB10: ...
      p = 3 h_gamma = 1
      p = 5 j = 3 matchings: 100 odd coefficients: 100
      p = 5 j = 4 matchings: 50 odd coefficients: 0
      p = 5 j = 5 matchings: 10 odd coefficients: 0
      p = 5 h_gamma = 3
      p = 7 j = 5 matchings: 882 odd coefficients: 588
      p = 7 j = 6 matchings: 196 odd coefficients: 0
      p = 7 j = 7 matchings: 28 odd coefficients: 0
      p = 7 h_gamma = 5
    == LB11, p = 3
      Fourier coefficients of Q_3 are the indicator of C-perp: True |C-perp| = 9
      exhaustive min of r12 + r13 + r14 over the 2^18 invariant decompositions of Q_3: 9

### For a later pass

- The lift bound of LB11 was not tested numerically (invariant lifts of
  Q_3 form a large affine space); a search for an invariant lift of rank
  below 2p² would show how far p²/3 is from the truth.
- The literature paragraph cites a preprint dated 2026-11-15 that the
  auditor did not open.
