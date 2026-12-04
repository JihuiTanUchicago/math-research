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
