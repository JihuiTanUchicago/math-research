# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md (LB25, LB26)

## Pass 1, 2026-12-04 (run 16, checklist item 24c-7)

Audited blob: fd01ed74a4 (HEAD at audit time dbc3354). Scope: the whole
file, line by line. The heavy enumeration of LB25 was NOT taken from the
repository: it was re-implemented from the text of the proof in C
(audits/scripts/audit_lb_phase_c_07.c) without reading
experiments/exterior-lb/phase_c7_zero_pure.cpp; phase_c7_check.py was read
only for the mask convention of the certificate. Not in scope: the
enumeration of four-dimensional subspaces of the pure projections of the
known witness (counts 651, 11811, 200787, 200787; nothing rests on it; the
counts equal the Gaussian binomials [6,4], [7,4], [8,4], [8,4], consistent
with the projection dimensions 6, 7, 8, 8); author-family *_AUDIT.md files
and proofs/R034_ZERO_PURE_LIFT_EXCLUSION.md were not read.

### Findings

- Structural lemma: OK. Each case checked (three nonzero images: the two
  first supports are complementary in W/L and a sum of two volume forms on
  complementary 3-spaces is not decomposable; two nonzero images: L equals
  the kernel on W_i + W_j, so the third W_k injects; one: impossible).
  Confirmed by brute force over all 788,035 three-dimensional subspaces of
  F_2^9, for each of T_0, T_1, T_2: exactly 343 subspaces kill the slice
  and each is a sum of one line per block.
- Completeness, first paragraph: OK, one MINOR point. gamma_3 is applied to
  a cubic (odd degree), and "R010 product/addition rules" is quoted. The
  addition rule (Lemma 2 of DIVIDED_POWER_BOUND.md) holds for all elements
  without constant term. What is needed in addition is gamma_2(lB) = 0 for
  l linear and B a quadric; direct proof: lB = sum_i x_i B over the
  variables of l, gamma_2(x_i B) = 0 because all its monomials contain x_i,
  and the cross terms are x_i x_k B^2 = 0. Hence gamma_3(l_1B_1 + l_2B_2 +
  l_3B_3) = l_1B_1 l_2B_2 l_3B_3. Written into the proof file as a remark.
  The rest (independence of the l_j and of the B_j, dim B = 3, L_a kills
  T_a) follows.
- Completeness, "the image of B_{a,j} is exactly d_{a,j}": OK. With a
  complement C = sum of the block complements, T_a = sum_j l_{a,j} d_j is
  homogeneous of L-degree one (over F_2 every basis of a block gives the
  same volume form); the L-degree-one part of sum_j l_{a,j} B_{a,j} is
  sum_j l_{a,j} B^0_{a,j} and l_{a,j} (x) Lambda^2 C -> Lambda^3 W is
  injective. So B^0_{a,j} = d_j.
- Completeness of the enumeration: OK. Every B gives a triple (L_0, L_1,
  L_2) passing the three surjectivity tests, lies in P, and has a unique
  basis normalized on D_0. The number 9,550,572 equals sum over the
  histogram of 8^(dim P - 3): checked by hand.
- Executed computation: reproduced exactly (see Tests): 5004 pairs,
  1,716,372 triple tests, 1788 survivors, histogram 3:108 4:432 5:180
  6:720 7:270 8:54 9:24, 9,550,572 normalized bases, 384 with the exact
  T_0 identity. The auditor's final test is STRONGER than the one in the
  file: for each of the 384 records, T_1 and T_2 were tested for
  membership in W.B (all nine linear forms, 27 generators), not only in
  L_a.B for the enumerated L_a: none is a member. The 384 records span 381
  distinct spaces B. Positive control: with the three slices replaced by
  T_0, T_0, T_0 and L = span(y), span(z), span(w) (planted solution: B
  spanned by the block quadrics yz + yw + zw), the same code finds 64
  solutions.
- Upper bound: OK. The certificate multiplies back to Q3; first factors
  have exactly one x variable in every monomial, second factors none; the
  second factors span a 5-dimensional space covering T_0, T_1, T_2.
- LB26, first paragraph: OK. Degree-one part in the deleted group of
  sum A_iB_i gives T_a in W.im(beta). All 24 coordinate permutations of
  the code are realized by monomial automorphisms; each was checked to
  give a permutation of the 12 variables fixing Q3.
- LB26, (rho, r) table: OK. r is the rank of the restriction of the
  symplectic form of H (on S*) to im(beta*), of dimension rho; radical
  inside the orthogonal, of dimension 6 - rho. Sampled subspaces of a
  6-dimensional symplectic space give exactly (4,2), (4,4), (5,4), (6,6)
  for rho >= 4, so the table is also sharp as linear algebra.
- LB26, rank-two case: OK. h >= 3: for a monomial m that is not a full
  pair there is a full pair disjoint from m, and it is the only full pair
  dividing the product (another one would have to equal m). h = 2, h = 1:
  as written. Machine: exhaustive in 5 variables for h = 1, 2 (156 pairs
  with FG = 0, none with combined support above 4); for h = 3 in 7
  variables the kernel of G -> FG is spanned by F.
- Comparison data of the rank-eight witness: reproduced, (6,8,8,7) and
  (6,8,8,6) for x, y, z, w.

No GAP, no ERROR. One MINOR (remark appended to the proof file, "Auditor
revision"; no statement changed).

### Tests

```
gcc -O2 -o /tmp/a7 audits/scripts/audit_lb_phase_c_07.c && /tmp/a7 && /tmp/a7 control
python3 audits/scripts/audit_lb_phase_c_07.py
```

Output:

```
P1 3-dim subspaces of F_2^9: 788035 ; with T_a = 0 in Lambda^3(W/L): 343 343 343 ; of these not a sum of one line per block: 0
P2 pairs passing 5004 / 117649 ; triple tests 1716372 ; triple survivors 1788
P2 dim histogram: 3:108 4:432 5:180 6:720 7:270 8:54 9:24
P2 normalized ordered bases 9550572 ; exact T0 384 ; of these with T_a in W*B (full membership, 27 generators): a=0 384 a=1 0 a=2 0 ; all three 0
P2 surviving triples skipped because dim P > 9 (only in the control): 0
P2 distinct spaces B among the exact-T0 records: 381
(control)
P2 pairs passing 1 / 117649 ; triple tests 1 ; triple survivors 1
P2 dim histogram: 9:1
P2 normalized ordered bases 262144 ; exact T0 64 ; of these with T_a in W*B (full membership, 27 generators): a=0 64 a=1 64 a=2 64 ; all three 64
(python)
certificate multiplies back to Q3: True
first factors mixed (exactly one x): True
second factors pure (no x): True
dim of the span of the second factors: 5
T_a in W*B5: [True, True, True]
coordinate permutations realized by a variable permutation fixing Q3: 24 of 24
rank-eight witness multiplies back to Q3: True
delete group x : rho = 6 , pure lift rank = 6
delete group y : rho = 8 , pure lift rank = 8
delete group z : rho = 8 , pure lift rank = 8
delete group w : rho = 7 , pure lift rank = 6
(rho, r) pairs seen for subspaces of a 6-dim symplectic space: [(0, 0), (1, 0), (2, 0), (2, 2), (3, 0), (3, 2), (4, 2), (4, 4), (5, 4), (6, 6)]
with rho >= 4: [(4, 2), (4, 4), (5, 4), (6, 6)]
n = 5, F = e1f1 or e1f1+e2f2: pairs with FG = 0: 156 ; with combined support > 4: 0
n = 7, F of rank 6: kernel of G -> FG is spanned by ['F']
```

The main C run takes on the order of a minute; do not run the control
without the single-triple restriction (the unrestricted T_0, T_0, T_0
problem has huge intersections).

### Not checked / for a later pass

- kappa = 4 is neither proved nor excluded here; an exhaustive test of
  four-dimensional covers would need a new structural reduction (gamma_3
  no longer forces dim L_a = 3).
- The auditor's enumeration follows the same reduction as the author's
  (structural lemma, then P). The lemma itself is confirmed exhaustively,
  so the remaining common-mode risk is in the hand argument "B inside P_a
  and B -> D_a an isomorphism", checked by hand only.

Verdict: second AI audit: no gap found.

## Pass 2, 2026-12-18 (run 278, checklist item 24c-7, re-audit rule (b))

Audited blob: a25c116ded (file unchanged since the auditor revision of pass 1).
Scope: the whole file (60 lines) reread line by line; structural lemma,
completeness paragraphs, the (rho, r) table and the rank-two case (h >= 3,
h = 2, h = 1) rederived by hand. New machine angle: the one step of LB25
that pass 1 had checked by hand only ("B inside P_a and B -> D_a is an
isomorphism"), and the first paragraph of LB26 on actual lifts. NOT redone:
the enumeration (5004 / 1788 / 9,550,572 / 384), the certificate, the 24
permutations, the witness data (all reproduced in pass 1). Not in scope:
the four-dimensional subspace counts of the "Upper bound" paragraph.

### Findings

- Structural lemma: OK (hand; exhaustive confirmation is in pass 1). U2
  adds: for 400 random three-dimensional L that are not one line per
  block, T_a is not in L.Lambda^2 W.
- Completeness, "the image of B_{a,j} in Lambda^2(W/L_a) is exactly
  d_{a,j}": OK, now by exact linear algebra without the reduction (U1).
  For each a and each of the 343 spaces L_a with its block generators, the
  complete affine solution space of T_a = l_0 B_0 + l_1 B_1 + l_2 B_2 over
  (Lambda^2 W)^3 was computed (kernel dimension 44 in all 1029 cases); the
  particular solution maps to (d_0, d_1, d_2) and every kernel solution
  maps to 0 in Lambda^2(W/L_a); d_0, d_1, d_2 are independent. Hence every
  B with T_a in L_a.B lies in P_a and maps onto D_a, which is what the
  enumeration uses. The sentence "change the basis of the original three
  linear factors and compensate" was tested on 300 random bases of
  admissible L (U2): the transformed images are the d_j.
- Completeness of the enumeration and executed computation: OK by hand as
  in pass 1; not recomputed.
- LB26, first paragraph: OK. Degree-one part of sum A_i B_i in the deleted
  group is sum (A_i^1 B_i^0 + A_i^0 B_i^1) with A_i^1 in X (x) W. Tested on
  lifts (U3): the rank-eight witness for all four groups, and 60 random
  rank-six lifts of random quartics (all pass; with six unrelated quadrics
  in place of the support none passes).
- LB26, (rho, r) and rank-two case: OK (hand; h >= 3: a full pair disjoint
  from a non-full monomial m is the only full pair dividing the product;
  h = 2 with a variable outside the support of F: same; h = 1 as written).

No GAP, no ERROR, no MINOR. Proof file not modified.

### Tests

`python3 audits/scripts/audit_lb_phase_c_07_pass2.py` (1 s). Output:

```
U1 (a, L_a) cases: 1029 ; solution-kernel dimensions: {44: 1029} ; cases violating "image of B_j is d_j": 0
U2 random L not of the form one line per block: 400 ; T_a not in L.Lambda^2 W: 400
U2 random bases of admissible L: 300 ; violations of the transformed statement: 0
U3 rank-eight witness, degree-one cubics in W.im(beta) for groups x, y, z, w: [True, True, True, True]
U3 random rank-six lifts: 60 ; all four groups pass: 60 ; control (unrelated six quadrics) passes: 0
```

### For a later pass

- kappa = 4 or 5 remains open (research, not audit).
- The enumeration itself has two implementations sharing the reduction;
  with U1 the reduction is now machine-checked, so nothing specific is
  left for LB25 >= 4 short of a human reading.

Verdict: second AI audit: no gap found.
