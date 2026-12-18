# Audit of proofs/ADDITIVITY_HIGH_RANK.md (R028)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 44eaa4b; repository HEAD 76d59f9.
- Scope: whole file read line by line. Interfaces checked: R001
  (BASIC_IDENTITIES.md), R003 (KERNEL_SUPPORT_RANK.md, item 12), registry
  row R028, the lift formulation of MASTER.md. Not checked: the comparison
  with R006 in Remark 3 beyond the formulas quoted.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| Lemma K, first bound | The x ^ y span E^*, so the T(x ^ y) span S; each equals L(x,y) = E(x,y) of rank <= 4r by R001 with r products and Q = 0; a basis of S among them, every element a sum of at most 2r. 8r^2. | OK |
| Lemma K, second bound | R003 verbatim. kappa nondecreasing in both versions. | OK |
| Upper bound | sigma(Q_X + P) <= t_X + s by concatenating representations. | OK |
| Step 1 | mu(T) = (Q_X+P) + Q_X + P = 0; rank T <= 2t' + 2t_X + 2s <= 4t; so r <= 2t and ranks in S are <= kappa(2t) <= R. | OK |
| Step 2 | sigma = b + u with b in Lambda^2 Y, u in Lambda^2 X: rank additive in disjoint variables (tested), so rank sigma >= rank b > R if b != 0. | OK |
| Step 3 | H' = H_1 + H_P, supp H_1 inside U_X + S, which meets the span of the B_k trivially; rank additive for independent supports (functionals can be prescribed independently on the two supports; tested). | OK |
| Step 4 | mu(H_1) = Q_X, so Q_X is a sum of rank(H_1)/2 products of elements of Lambda^2 V. The inequality t_X <= rank(H_1)/2 needs that the strength of Q_X over V equals the strength over X. True (project along Y), but not stated. | MINOR, clarified in the proof file |
| Thresholds | kappa(2t) = 32t^2, resp. 8t q(4t); hypothesis "rank > R" with R >= kappa(2t). Matches the registry row. | OK |
| Remark 1 | rank H_1 = 2t' - 2s = 2t_X, so H_1 is a minimal lift; it is a lift over V. | OK (wording clarified) |
| Remark 2 | The substitute hypothesis does not give step 2. | ERROR (in the remark only), see below; corrected |
| Remark 3 | Formula comparison only. | OK |

### ERROR in Remark 2 (does not affect the theorem)

Remark 2 claims that the proof works for Q' + P whenever Q' has a minimal
lift with support U' such that no element of U' + B outside U' has rank at
most R (B the span of the B_k). Counterexample: Q' = P = B_1 B_2, s = 1,
U' = B. The hypothesis is vacuous, Q' + P = 0, so sigma(Q' + P) = 0 while
sigma(Q') + s = 2. The failing step: b = u + sigma gives sigma in U', then
b in U' cap B, and b need not vanish. With the additional hypothesis
U' cap B = 0 the remark is correct (proof written in the "Auditor
revision" of the proof file). Nothing else in the repository uses the
remark (grep over *.md and *.tex). In the theorem U' lies in Lambda^2 X
and B in Lambda^2 Y, so the theorem is unaffected.

No GAP in the theorem. One ERROR in Remark 2, repaired.


### Tests

`python3 audits/scripts/audit_r002_r003_r028.py`, lines for this file:

```
(4a) rank additivity for alternating tensors with independent supports: 3000 random cases ok
(4b) rank(b + u) = rank b + rank u for 2-forms in disjoint variables: 2000 random cases ok
```

Lemma K for r = 1 is covered by test (3b) of the same script (ranks <= 4).
The theorem itself cannot be tested by enumeration: R >= 32 forces more
than 32 variables in Y. This is the author's statement too.

### Verdict

Second AI audit: no gap found in the theorem; one unstated fact in step 4
written out; Remark 2 was false as written and has been corrected (gap
repaired).

### For a later pass

Rederive the theorem from scratch through R004 (half-dimension) instead
of Lemma K and compare thresholds; check Remark 3 against
R006_SHARP_FORCING.md once that file is audited.


## Pass 2, 2026-12-18 (second AI audit, run 268; new angle)

- Audited file revision: git blob 7662245b48 (unchanged since the auditor
  revision of 2026-11-30). Repository HEAD 8676760.
- Scope: whole file reread line by line (131 lines), including the auditor
  revision of pass 1. New in this pass: (a) theorem rederived by a second
  route (R029 with A_i = 0), thresholds compared; (b) the route through
  R004 proposed by pass 1 tried; (c) Remark 3 compared with
  R006_SHARP_FORCING.md Section 3; (d) Lemma K and steps 2 to 4 tested on
  actual kernel elements of rank 4 to 8 and on non-minimal lifts.

### Findings

| Item | Check | Finding |
|---|---|---|
| Lemma K | T(x^y) = L(x,y) = E(x,y) when mu(T) = 0 (R001), rank <= 4r; the monomial functionals are a basis of E^*; dim S = 2r; 2r * 4r = 8r^2. | OK |
| Steps 1 to 4 | Reread; nothing to add to pass 1. The minimal lift H' enters only through rank T <= 4t; the high-rank hypothesis only through step 2. | OK |
| (a) second route | PROBE_GADGET.md with k = 2s, A_i = 0, r = 0: Q_res = Q_X, U_rad = 0, sigma_mod = sigma(Q_X); its item 2 gives sigma(Q_X + P) = sigma(Q_X) + s as soon as R >= 8(t' + s)^2, and t' <= t_X + s. Since 8(t_X + 2s)^2 <= 32(t_X + s)^2, the unconditional statement of this file follows from R029 (audited separately, row 14), with a better constant when t_X > 0. The two proofs are different (auxiliary lift H_X and rank additivity in disjoint variables here; projection p to Lambda^2 Y there), so they confirm each other. | OK |
| (b) route through R004 | With H = H_X + H_P (support U = U_X + B) and T = H' + H, Lemma H4 of HALF_DIMENSION.md bounds by r - 1 the dimension of the image of S cap U in B, under the LINEAR hypothesis R >= 4r (so R >= 8t). This does not give step 2, which needs that image to be 0, and the auditor found no way to conclude t' = t from it. So no proof with a linear threshold was obtained; the quadratic (resp. t^{3/2}) threshold of the file stands as stated. Not a defect: nothing in the file claims more. | recorded |
| (c) Remark 3 | R006_SHARP_FORCING.md Section 3 with A_i = 0, r = 0, k = 2s: threshold Theta = 4(t+s)q(2t+2s) + 4t q(2t+2s), t there being the budget for sigma(Q_X + P), equal to t_X + s here. Remark 3 writes the second term as 4t q(2t+k), which is the same. So Theta = (8t + 4s) q(2t + 2s). Both are O(t^{3/2}) and neither dominates: for s = t (Q_X = 0) Theta = 12t q(4t) exceeds 8t q(4t); for s small against t, Theta is about 8t q(2t), below 8t q(4t). "Same order" in Remark 3 is correct. The sentence "its definitions are missing from the archive" is stale since R006_SHARP_FORCING.md was recovered (2026-11-29), where Q_res, U_rad and sigma_U are defined; they agree with R029. | MINOR (stale sentence; annotated in the proof file) |
| Corrected Remark 2 (pass 1) | Reread the repair: with U' cap B = 0 and "no element of U' + B outside U' has rank at most R", step 2 gives sigma in U', b in U' cap B = 0. Steps 3, 4 unchanged. | OK |

### Tests

`python3 audits/scripts/audit_probe_gadget_additivity_pass2.py`, lines (1)
and (4) (full output in AUDIT_PROBE_GADGET.md, pass 2):

- (1) kernel elements T of rank 2r = 2, 4, 6, 8 in dimension 14: the
  largest rank of T(x^y) found is 2, 8, 10, 14 against 4r = 4, 8, 12, 16.
  The bound of Lemma K for single contractions is attained at r = 2.
- (4) s = 2, A_i = 0: 1000 non-minimal lifts H' = H_1 + H_P with
  supp(H_1) cap B = 0: rank H' = rank H_1 + 2s and mu(H_1) = Q_X in all
  cases; 253 controls with an element of B planted in supp(H_1): the rank
  formula fails in all 253.

### Verdict

Second AI audit: no gap found (second pass). One stale sentence in
Remark 3 annotated. The theorem itself remains beyond enumeration.

### For a later pass

Whether additivity with a high-rank block holds under a linear threshold
R >= c t is an open question that the half-dimension lemma suggests but
does not settle (item (b)); this is research, not audit.
