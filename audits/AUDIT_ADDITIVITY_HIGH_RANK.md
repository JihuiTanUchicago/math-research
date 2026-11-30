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
