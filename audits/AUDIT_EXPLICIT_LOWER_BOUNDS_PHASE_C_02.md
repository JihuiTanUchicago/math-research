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

## Audit pass 2 (2026-12-18, run 276, second AI audit)

- Audited file: proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md, blob ddd67b7813,
  last commit touching it 5e57c9d (unchanged since pass 1 apart from the
  auditor revision of run 13). 90 lines, reread completely.
- Scope: LB12, LB13, LB14 (both versions). New angles, taken from the
  "for a later pass" list of pass 1: LB13 outside its hypothesis (Z/9, F_9,
  other fourth columns); every inequality of LB14 on decompositions with
  non-invariant components, including the Fourier-charge version over F_4.
  Not in scope, as in pass 1: the randomized XOR8 search, the cited papers,
  experiments/exterior-lb/phase_c2_check.py (not re-run, not read).

### Findings by statement

- LB12: OK. Rederived: gamma_2(F_c) = codeword monomial (three perfect
  matchings of K_4), A = sum_{i<j} L_i L_j, gamma_2(A) = BD, hence
  Q = BD + sum_{c<d} F_c F_d; the all-ones-off-diagonal matrix of odd size N
  has kernel the all-ones line. The identity was executed for ten
  orthogonal arrays (below), which also covers the sentence "the same
  construction applies to any four-column orthogonal array of strength two
  and index one with odd side".
- LB13: OK. Every step rederived by hand: the (2,2) rectangle identity for
  the types 13, 14, 23, 24 (no B, D contribution), the two (2,1,1) steps
  with the stated parameter pairs and midpoint differences
  (u-v)(1,-1)/2 and (0,(v-u)/4), the flattening argument (rank <= 2 against
  rank N), f_c = f and g_c = g by pair projection, the relation
  eta + lambda + f + g = 0, sufficiency by AB = AD = BD, and the rank count
  (W = W_even + span(A) because N is odd; a nonzero bivector on
  span(A, B, D) has rank two). No gap found.
  MINOR (remark, no change to the statement): the hypotheses "p prime" and
  "fourth form a + 2b" are used by the proof (transitivity of SL_2(F_p) on
  nonzero vectors) but are not needed for the conclusion in the cases
  tested: kernel dimension 2, the kernel of the theorem, injectivity on
  Lambda^2 W and four lifts of rank N + 1 also hold for Z/9 with the same
  four forms (where SL_2(Z/9) has two orbits on nonzero vectors, so the
  printed proof does not apply as written), for F_9 with (a, b, a+b, a+wb),
  and for p = 5, 7 with every admissible fourth form a + mb. This is an
  observation on finitely many cases, not a proof; the statement of LB13 is
  unchanged and remains restricted to odd primes.
- LB14, binary version: OK. Chain rederived: r_i >= d_i^2/(d_i + 2 e_i)
  (Caro-Wei on the graph of nonzero off-diagonal entries; an independent
  set gives a diagonal, hence nonsingular, principal submatrix),
  weighted Cauchy-Schwarz, monotonicity of D^2/R - D for D >= R/2,
  sum e_i = 2Z because three binary entries with sum zero have 0 or 2
  nonzero terms and every off-diagonal position of a flattening is an
  off-code position. R <= 6t: each T_i is the off-diagonal block
  (E_ab, E_cd) of the alternating matrix of the lift. Tested on 4000
  decompositions at p = 3; 15 of them have R = 8 < N = 9, the range in
  which the bound says Z >= 1 (this also confirms incidentally that
  balanced rank-sum 8 occurs at p = 3, as the note reports).
- LB14, Fourier-charge version: OK. Rederived: the Fourier transform of Q
  is N times the indicator of the N charge-zero positions (N is odd, so
  nonzero in characteristic two); row and column charges of each balanced
  flattening are bijections onto G*; a column meets at most s_i rows; the
  nonzero rows lie in the supports of r_i basis columns. Tested at p = 3
  over F_4 on 9000 decompositions whose components are not invariant
  (arbitrary charges): min of sum s_i r_i found is 9 = N (attained, the
  bound is tight), never below; a nonzero charge never occurs in exactly
  one component.

### Tests

    $ python3 audits/scripts/audit_lb_phase_c_02_pass2.py
    note, p=3     q=3 N=9  dimS=11 kernel dim=2 (on Lambda^2 W: 0) kernel as in LB13: True lift ranks: [(10, 4)]
    note, p=5     q=5 N=25 dimS=27 kernel dim=2 (on Lambda^2 W: 0) kernel as in LB13: True lift ranks: [(26, 4)]
    p=5, a+3b     q=5 N=25 dimS=27 kernel dim=2 (on Lambda^2 W: 0) kernel as in LB13: True lift ranks: [(26, 4)]
    p=5, a+4b     (same)
    p=7, a+3b     q=7 N=49 dimS=51 kernel dim=2 (on Lambda^2 W: 0) kernel as in LB13: True lift ranks: [(50, 4)]
    p=7, a+4b / a+5b / a+6b   (same)
    F_9, a+wb     q=9 N=81 dimS=83 kernel dim=2 (on Lambda^2 W: 0) kernel as in LB13: True lift ranks: [(82, 4)]
    Z/9, a+2b     q=9 N=81 dimS=83 kernel dim=2 (on Lambda^2 W: 0) kernel as in LB13: True lift ranks: [(82, 4)]
    (under 2 s in total; the script asserts the orthogonal-array property
    and the LB12 identity in every case)

    $ python3 audits/scripts/audit_lb_phase_c_02_pass2_lb14.py
    part 1 (binary, p = 3): {'trials': 4000, 'R<N': 15, 'minR': 8, 'tight_e': 0}
    part 2 (Fourier, F_4, p = 3): 9000 decompositions checked, min of sum s_i r_i: random 9 ([1, 1, 0], [7, 2, 0]), greedy 9 (bound N = 9)
      smallest values of sum s_i r_i seen in the random part: [(9, 5), (10, 5), (11, 13), (12, 22), (13, 16)]
    (0.7 s)

Limits of the tests: part 1 never reaches equality in the diagonal rank
inequality with e_i > 0, and R < N occurs in 15 trials only, so the final
bound on Z is exercised nontrivially only there. Part 2 is p = 3 only.

### Verdict

Second AI audit, pass 2: no gap found. Proof file not modified. One remark
(LB13 conclusion observed beyond the prime case).

### For a later pass

- A proof of LB13 for Z/9 or for general odd side (the midpoint steps seem
  to connect the two SL_2(Z/9)-orbits; not worked out), if the research
  session ever wants the statement.
- Fourier-charge inequality at p = 5 (needs F_16).
