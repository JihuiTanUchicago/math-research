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

## Pass 2, 2026-12-18 (run 275)

- Audited blob: 3ecf044371ed4568f2f10afd01dabee74889e090 (the file with the
  pass 1 auditor section; proof text unchanged since pass 1).
- Scope: all 90 lines reread; LB08 to LB11 rederived by hand again. New
  tests: the lift part of LB11 (left untested by pass 1), LB10 beyond p=7,
  LB08 for m=18, 24. NOT in scope, as in pass 1: the "Phase B computational
  follow-up" paragraph, check.py, mds_gamma.py, the literature paragraph
  (the 2026 preprint and its repository were again not opened).
- Verdict: **second AI audit: no gap found.** No GAP, no ERROR, no new
  MINOR; the proof file is not modified.

### Findings by statement

- **LB08.** OK (same derivation as pass 1, redone: the three operators,
  1+tr(M⁻¹), 1+tr(M), X=MᵀXM with eigenvalue products α^{2,3,4,5,6,8};
  the monomial x_0x_3y_0y_4z_1z_3w_1w_5 has a unique splitting into terms of
  A, B, C, D). Ranks for m=18, 24: (m², m², m²).
- **LB09.** OK. Restriction x_a=0 (a≠0) leaves x_0Σ_b y_bz_bw_{2b}; b↦2b is a
  bijection, so the p cubic monomials are disjoint and LB05 applies.
- **LB10.** OK. Perfect matchings are the maps a↦b(a) with b, a+b, a+2b
  bijective. Exact counts (C program): N = 0, 10, 28, 88, 4524, 140692 for
  p = 3, 5, 7, 11, 13, 17; in every case N is even, the number containing a
  fixed edge is exactly N/p and is even (0, 2, 4, 8, 348, 8276), and no
  perfect matching is invariant under the involution. This is the content
  of the proof (γ_p=0 and γ_{p−1}=0), now for three more primes.
- **LB11.** OK. Theorem part as in pass 1. Lift part rederived: for a
  basis of E adapted to the ten multidegree spaces, the only blocks of Λ²E
  of multidegree (1,1,1,1) are E_12⊗E_34, E_13⊗E_24, E_14⊗E_23; their
  components T_12, T_13, T_14 are G-invariant when H is, sum to Q_p, and each
  flattening is a submatrix of the Gram matrix of H; so
  p² ≤ r_12+r_13+r_14 ≤ 3 rank(H). Orbit tradeoff: the orbit sum of H has
  d (odd) terms, each a lift of Q_p, so it is an invariant lift; 2td ≥ p²/3.
  Test: random invariant lifts (one of the three monomial lifts plus orbit
  sums of random kernel elements of μ; the kernel elements are two pairings
  of one monomial, or a product with a common variable): every check of the
  chain holds for p = 3, 5, 7. Remark (not a finding): on these samples the
  block rank sum is never below p² (as proved) and rank(H) is never below
  2p², far above the proved p²/3; the lift bound is weaker than LB09
  (σ ≥ p) for p ≤ 5 and exceeds it only from p = 7 (9 > 7).
  Note on controls: no control "non-invariant lift with block rank sum < p²"
  exists at present; producing one would be a statement about unrestricted
  balanced partition rank, which the file says is open. A first draft of the
  script contained such a "control" that was not a lift of Q_p; it was
  removed before commit.

### Tests

`python3 audits/scripts/audit_lb_phase_c_01_pass2.py` (0.5 s):

```
LB11 lift part, p = 3: 300 random invariant lifts, all checks pass; block rank sum min 9 max 27 (bound p^2 = 9); rank(H) min 18 max 56 (bound p^2/3 = 3.00)
   checker control: non-invariant lifts detected 20 of 20
LB11 lift part, p = 5: 120 random invariant lifts, all checks pass; block rank sum min 25 max 75 (bound p^2 = 25); rank(H) min 50 max 160 (bound p^2/3 = 8.33)
   checker control: non-invariant lifts detected 20 of 20
LB11 lift part, p = 7: 30 random invariant lifts, all checks pass; block rank sum min 49 max 147 (bound p^2 = 49); rank(H) min 98 max 302 (bound p^2/3 = 16.33)
   checker control: non-invariant lifts detected 20 of 20
LB08, m = 18: flattening ranks (324, 324, 324), m^2 = 324
LB08, m = 24: flattening ranks (576, 576, 576), m^2 = 576
ALL PASS
```

`gcc -O2 -o lb10 audits/scripts/audit_lb_phase_c_01_pass2.c && ./lb10`
(18 s, almost all for p=17):

```
p =  3: N = 0 (even), containing a fixed edge: 0 = N/p yes (even), invariant under the involution: 0
p =  5: N = 10 (even), containing a fixed edge: 2 = N/p yes (even), invariant under the involution: 0
p =  7: N = 28 (even), containing a fixed edge: 4 = N/p yes (even), invariant under the involution: 0
p = 11: N = 88 (even), containing a fixed edge: 8 = N/p yes (even), invariant under the involution: 0
p = 13: N = 4524 (even), containing a fixed edge: 348 = N/p yes (even), invariant under the involution: 0
p = 17: N = 140692 (even), containing a fixed edge: 8276 = N/p yes (even), invariant under the involution: 0
```

### For a later pass

The random invariant lifts all have rank ≥ 2p²; they are sums of monomial
type terms and do not explore low-rank invariant lifts (a search for an
invariant lift of rank < 2p² would be research). h_γ(Q_11) is not computed
by any auditor run. Literature paragraph still unopened.
