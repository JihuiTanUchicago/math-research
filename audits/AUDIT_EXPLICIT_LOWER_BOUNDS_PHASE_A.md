# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md (LB01 to LB04, Phase B table of section B)

## Pass 1, 2026-12-04 (run 12)

- Audited blob: 9606d837ec6cb3496a5d2a3875e7b6e0226b581a (HEAD 1aae836),
  before the auditor's appended remarks.
- Scope: every line of the file read. Hand check of LB01, LB02, LB03, LB04,
  the XOR-plane and cyclic-AP paragraphs, and the logic of section B.
  NOT in scope: the content of the cited papers (section A is a literature
  record, not a proof); the author's own audit file
  EXPLICIT_LOWER_BOUNDS_PHASE_A_AUDIT.md was not read (independence).
- Verdict: **second AI audit: no gap found.** Remarks only.

### Findings by statement

- **LB01** (σ(πf) ≤ multiplicative complexity). OK. Induction checked
  including constant components: for a product gate and d ≥ 2 the terms
  g_a h_b with a+b=d have a ≥ 2, b ≥ 2, or a=b=1 (if a=0 then b=d ≥ 2).
  π is a ring homomorphism onto F2[x]/(x_i²), which is the exterior algebra
  in characteristic two. Tested on 60 random circuits in 4 variables with
  constants: the degree-4 part of the output always lies in the span of
  g_{i,1}h_{i,1} times quadratic monomials.
- **LB02** (generic lower bound, universal upper bound). OK.
  |GL_j(F2)| ≥ 2^{j(j−1)} since each factor 2^j−2^i ≥ 2^{j−1}. Per-rank
  bound 2^{jM−j²/2+j/2} is increasing for j ≤ M (MINOR: not said; remark
  added). Constant: c−2c² < 1/24 iff c < (1−sqrt(2/3))/4 = 0.045875854...
  Finite-n caveat (remark added): for c=0.045 the count is below 2^D only
  from n=287 on; the statement is asymptotic so nothing is wrong. Upper
  bound: pigeonhole on three classes; decomposition built and multiplied
  out for a random quartic with n=9.
- **LB03**. OK. (1,1,1,1) projection of A_iB_i has exactly six terms
  A^{ab}B^{cd}. Mixed contraction block has rank dim X dim Y (checked,
  n=8, rank 16). Wedge ratio: each factor (n−i)/(n−k−i) ≤ 2 needs
  2k ≤ n−i, true for i ≤ 3 when 2k ≤ n−4; numerically max ratio 15.21 for
  n < 200. S4=γ_2(S2) and rank(J−I)=2 floor(n/2) checked for n=4..10;
  h_γ(S4)=floor(n/4) computed for n=4..10. Dependency: first statement of
  R011 only (remark added).
- **LB04**. OK. γ_2(A)=Σ h_ii γ_2(A_i)+Σ_{i<j} h_ii h_jj A_iA_j by
  Lemma 2 of R010; the map e_i∧e_j ↦ A_iA_j is well defined on Λ² because
  A_i²=0. Three forms of Q (definition by coloured disjoint pairs, the
  displayed formula, the γ_2(A)+C form) agree on 40 random colour rules.
- **XOR planes**. OK. Q_xor=Σγ_2(A_i) and colour count < 2n checked for
  n=4..16. Fixed-point argument for h_γ=n/4 is correct (block of 0 is a
  subgroup; number of 2-dimensional subspaces is odd). Independent count of
  partitions into planes: 1, 7, 1505 for n=4, 8, 16 (all odd).
- **Cyclic AP, n=2^h**. OK. Unique subgroup of order four; partitions of
  Z/n into 4-APs: 1, 9, 305 for n=4, 8, 16 (all odd).
- **Section B table**. Monomial counts and h_γ reproduced for all rows.
  All seven witness lists multiply out to the stated forms (bit k of a mask
  = k-th pair in lexicographic order). The two exhaustive lower bounds
  (XOR7, AP7 are not one product) reproduced with an independent
  implementation: dim Ann_2 = 14, all 16383 nonzero elements tested, no
  product; positive control S4(7) found. The sampling failures are
  correctly labelled as not being exclusions.

### Tests

Command: `python3 audits/scripts/audit_lb_phase_ab.py` (about a minute).
Output for this file: 27 lines PASS (tables, witnesses, LB01 to LB04,
n=7 exhaustion), final line `ALL PASS`. A first version of my finite
LB02 test used n=200..400 and failed at n=200, 250; this was my test's
range (lower-order terms), not the proof; the committed test asserts the
exact threshold behaviour.

### For a later pass

The O(n log n) recursion remark; an exact σ for AP9, AP10, XOR10 is open
in the file itself (see Phase B and R032).

## Pass 2, 2026-12-18 (run 274, second AI audit, re-audit rule (b), new angle)

- File: proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md, blob 4014aa6c46 (last
  modifying commit b2c16ef, contains the pass 1 auditor revision);
  unchanged by this pass.
- Scope: whole file reread line by line; LB01 to LB04, the XOR and AP
  parity arguments and the monomial counts of the table rederived by
  hand. NOT redone: the witnesses and the n = 7 exhaustion (reproduced in
  pass 1), the sampled searches, the cited papers of section A (never
  opened by an auditor run).
- New angle: every construction is executed from its statement on new
  instances (pass 1 checked the author's witnesses and tables).
- Verdict: **second AI audit: no gap found.** No new finding. The item
  left by pass 1 (O(n log n) recursion remark) is closed.

### Findings

- LB01: OK. Induction rederived: in the degree-d part of a product gate,
  d >= 2, a term g_a h_b has a >= 2 or b >= 2 (then in I by induction,
  including a = 0 or b = 0) or a = b = 1 (a generator).
- LB02 count: OK. |GL_j(2)| >= 2^{j(j-1)} and the subspace bound checked
  exactly for M <= 12; exponent 2tM - 2t^2 + t at j = 2t; the constant is
  the smaller root of c - 2c^2 = 1/24.
- LB02 upper bound: OK; executed on random quartics for n = 8..13 (the
  bound sum C(n_i, 2) is attained by the grouping).
- LB03 comparison: OK; the (1,1,1,1) part of a product is the sum of the
  six terms A^{pq}B^{rs}, checked on 60 random products with unequal
  blocks. Flattenings: contraction rank of one product at least
  dim X dim Y (n = 8, 10, 12); wedge multiplication by a monomial has rank
  C(n-4, k) (n <= 10) and the ratio is at most 16 (all n < 400).
- LB04: OK; identity and an explicit decomposition into rank(C)/2
  products (symplectic reduction of C) on 40 random rules, generated from
  the definition as a parity sum over disjoint pairs of pair monomials.
- XOR family: each XOR-zero 4-set is counted once in each of three
  different colour classes (the note's "all three partitions have equal
  colour" means: within each partition the two pairs have the same
  colour); Q_xor = sum gamma_2(A_i) confirmed for n = 8, 16. Parity
  arguments: number of partitions into XOR-zero 4-sets 1, 7, 1505 and
  into AP 4-sets 1, 9, 305 for n = 4, 8, 16, all odd, as proved.
- High-bit recursion: Q(n) = Q_L + Q_H + sum over the n/2 - 1 nonzero
  colours of A^L_c A^H_c, so sigma(n) <= 2 sigma(n/2) + n/2 - 1 =
  O(n log n): OK, identity confirmed for n = 8, 16, 32.
- Table: monomial counts 7, 14, 14, 18 and 21, 18, 27, 30 recomputed.
  Independent support for the rows "S4, n = 4 to 7: 1; n = 8: 2" from the
  exact decider of audits/scripts/audit_item23_pass2b_nmin.c.

### Tests

`python3 audits/scripts/audit_lb_phase_a_pass2.py` (0.4 s):

```
== LB02 upper bound: three balanced sets, one product per pair inside a set
  n =  8:   7 products <=   7 = sum C(n_i, 2); multiplies back: OK
  n =  9:   9 products <=   9 = sum C(n_i, 2); multiplies back: OK
  n = 10:  12 products <=  12 = sum C(n_i, 2); multiplies back: OK
  n = 11:  15 products <=  15 = sum C(n_i, 2); multiplies back: OK
  n = 12:  18 products <=  18 = sum C(n_i, 2); multiplies back: OK
  n = 13:  22 products <=  22 = sum C(n_i, 2); multiplies back: OK
== LB02 count: |GL_j(2)| >= 2^(j(j-1)) and #subspaces <= 2^(j(M-j)+j)
  M <= 12, all j: OK
  constant (1 - sqrt(2/3))/4 = 0.04587585 (note: 0.04587585); root of c - 2c^2 = 1/24: residual 0.00e+00
== LB03: (1,1,1,1) projection of a product is a sum of six balanced rank-one terms
  60 random products on blocks of sizes 2, 3, 2, 3: OK
== LB03 flattenings
  n =  8: contraction rank of one product AB (blocks 4, 4) = 18 >= 16 = dim X dim Y; C(n,2) = 28, ratio 1.556
  n = 10: contraction rank of one product AB (blocks 4, 6) = 26 >= 24 = dim X dim Y; C(n,2) = 45, ratio 1.731
  n = 12: contraction rank of one product AB (blocks 6, 6) = 38 >= 36 = dim X dim Y; C(n,2) = 66, ratio 1.737
  wedge multiplication by x1x2x3x4, n = 4..10, all k: rank = C(n-4, k): OK; largest ratio min/rank = 6.000 (claim <= 16)
  ratio <= 16 for all 4 <= n < 400, all k: OK
== LB04: pair-colour identity and product count, random rules
  40 random rules: identity Q = gamma_2(A) + sum C_ij A_i A_j and rank(C)/2 explicit products: OK
== XOR and AP families: monomial counts, colour structure, parity of block partitions
  monomials XOR n = 7, 8, 9, 10: [7, 14, 14, 18] (table: 7, 14, 14, 18)
  monomials AP  n = 7, 8, 9, 10: [21, 18, 27, 30] (table: 21, 18, 27, 30)
  n =  8: Q_xor = sum_i gamma_2(A_i) over 7 colours: OK
  n = 16: Q_xor = sum_i gamma_2(A_i) over 15 colours: OK
  n =  4: partitions into XOR-zero 4-sets: 1 (odd); into AP 4-sets: 1 (odd)  [claim: both odd, so h_gamma = n/4]
  n =  8: partitions into XOR-zero 4-sets: 7 (odd); into AP 4-sets: 9 (odd)  [claim: both odd, so h_gamma = n/4]
  n = 16: partitions into XOR-zero 4-sets: 1505 (odd); into AP 4-sets: 305 (odd)  [claim: both odd, so h_gamma = n/4]
  (2^h - 1)(2^(h-1) - 1)/3 is an odd integer for h = 2..11: OK
  n = 12 (not claimed in the note): partitions into AP 4-sets: 33 (odd)
== XOR family, high-bit recursion (the O(n log n) remark): Q(n) = Q_L + Q_H + sum_c A^L_c A^H_c
  n =  8: identity OK; products: sigma(n) <= 2 sigma(n/2) + n/2 - 1
  n = 16: identity OK; products: sigma(n) <= 2 sigma(n/2) + n/2 - 1
  n = 32: identity OK; products: sigma(n) <= 2 sigma(n/2) + n/2 - 1
```

### For a later pass

Cited papers (needs a human or a session with web access); exact sigma
for the bracketed rows is treated in Phase B / R032, not here.
