# Audit of proofs/RANK_GAP_DECODING.md (R005)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 375ae81; repository HEAD d8fc761.
- Scope: whole file, lines 1 to 113, read line by line. Interfaces checked:
  R001 (BASIC_IDENTITIES.md, Theorem A2), Lemma H4 of HALF_DIMENSION.md
  (audited in this run, item 9), the registry row R005. Not checked:
  agreement with the unrecovered original procedure
  (proofs/coordinate_inversion.tex is a fragment).
- Auditor: a Claude session of the same model family as the author.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Notation | phi_p(C) = C(e_a, e_b) is the coefficient of z_a z_b; c_p = L_p + E_p with L_p = H(phi_p) is R001 for x = e_a, y = e_b; E_p depends on the decomposition but L_p does not; the L_p span U because H maps E^* onto U. | OK |
| Step 1 / Claim 1 | Applied to P' = P + {p} with |P'| <= 2t (loop condition |P| < 2t), threshold 4t|P'| as in the claim. Dependent => rank <= 4t * (number of nonzero lambda_q) <= 4t|P'|. Conversely rank(sum lambda L) <= 4t|P'| + 4t|P'| <= 16t^2 < R, so it is zero. Greedy selection therefore returns a basis of U (2t pairs exist because the L_p span U). | OK |
| Step 2 / Claim 2 | True coordinates give rank <= 4t(2t+1) = 8t^2+4t. Any other vector gives (nonzero u in U) + (error of rank <= 8t^2+4t), rank > R - (8t^2+4t) = 8t^2+4t. Existence and uniqueness hold with exactly the registry threshold. | OK |
| Claim 3 | H(phi) = sum over ordered (j,k) of Omega_jk phi(u_j) u_k (Omega symmetric, zero diagonal). lambda_{p,k} = sum_j Omega_jk phi_p(u_j); D_k = sum_j Omega_jk u_j since sum_p phi_p(u) m_p = u. Matrix of H in the basis D: Omega^{-1} Omega Omega^{-T} = Omega^{-1}. Recomputed by hand. | OK |
| Claim 4 | T in Lambda^2 U of rank 2r has r <= t; its support (dimension 2r >= r) is a subspace of itself to which H4 applies, giving a nonzero element of rank <= 4r <= 4t < R inside U. So mu is injective on Lambda^2 U and step 4 has exactly one solution. | OK |
| Step 5 | Symplectic normal form of an invertible alternating matrix; mu(H) = Q. | OK |
| Runtime | O(n^2) pairs, at most 2^(2t+1) rank computations each, then linear algebra on O(n^4) coordinates. 2^O(t) poly(n). | OK |
| Remarks 1 to 4 | Thresholds as stated; r313.py exists and reproduces its recorded output (0.3 s). | OK |

Observations (no change needed): t is an input of the algorithm. Under
the promise, R004 (8t < R) shows that H is the only lift of rank at most
2t, so sigma(Q) = t and the output is the planted lift; the note does not
claim this and does not need it.

No GAP, no ERROR, no change to the proof file.

### Tests

`python3 experiments/a-strength/r313.py` (author's test, t = 1, n = 28):
output as recorded in the note.

`python3 audits/scripts/audit_rank_gap_decoding.py` (independent
implementation of steps 1 to 5 working from the coordinates of Q only;
seeded, about 40 s). The t = 2 instance (n = 82, R = 80) is new: the
planted support is spanned by four forms built from multiplication
matrices of the field with 2^41 elements, after a random change of basis;
all 15 nonzero elements have rank 82 (checked).

```
t=1 n=26 R=24: planted U, minimum nonzero rank 26; |Q| = 7217 monomials
  step 1: basis pairs [(0, 1), (0, 3)] after examining 3 pairs
  step 2: unique coordinate vector for all 325 pairs; threshold 12; largest accepted rank 8, smallest rejected rank 22
  step 4: products D_j D_k independent; unique solution G = [[0, 1], [1, 0]]
  step 5: recovered 1 products with sum exactly Q
  hidden-data comparison: basis independent, coordinates true, <D> = U, recovered lift = planted lift
t=1 n=26 R=24: planted U, minimum nonzero rank 26; |Q| = 7341 monomials
  step 1: basis pairs [(0, 2), (0, 3)] after examining 3 pairs
  step 2: unique coordinate vector for all 325 pairs; threshold 12; largest accepted rank 8, smallest rejected rank 22
  step 4: products D_j D_k independent; unique solution G = [[0, 1], [1, 0]]
  step 5: recovered 1 products with sum exactly Q
  hidden-data comparison: basis independent, coordinates true, <D> = U, recovered lift = planted lift
t=1 n=26 R=24: planted U, minimum nonzero rank 26; |Q| = 7321 monomials
  step 1: basis pairs [(0, 1), (0, 2)] after examining 2 pairs
  step 2: unique coordinate vector for all 325 pairs; threshold 12; largest accepted rank 8, smallest rejected rank 22
  step 4: products D_j D_k independent; unique solution G = [[0, 1], [1, 0]]
  step 5: recovered 1 products with sum exactly Q
  hidden-data comparison: basis independent, coordinates true, <D> = U, recovered lift = planted lift
t=2 n=82 R=80: planted U, minimum nonzero rank 82; |Q| = 873326 monomials
  step 1: basis pairs [(0, 1), (0, 2), (0, 3), (0, 4)] after examining 4 pairs
  step 2: unique coordinate vector for all 3321 pairs; threshold 40; largest accepted rank 16, smallest rejected rank 74
  step 4: products D_j D_k independent; unique solution G = [[0, 1, 1, 1], [1, 0, 1, 0], [1, 1, 0, 0], [1, 0, 0, 0]]
  step 5: recovered 2 products with sum exactly Q
  hidden-data comparison: basis independent, coordinates true (400 sampled pairs), <D> = U
ALL CHECKS PASSED
```

The gap predicted by Claim 2 is visible: accepted ranks are at most 8t
(here 8 and 16, bound 8t^2+4t = 12 and 40), rejected ranks at least 22 and
74. For t = 2 the recovered matrix G is not in normal form, so step 5 is
exercised. Limits: instances with rank n only; nothing tested for t >= 3
(n >= 170 would be needed); behaviour without the promise not tested.

### Verdict

Second AI audit: no gap found. A later pass should: compare with
coordinate_inversion.tex if the original is recovered; test an instance
whose ranks are just above R rather than maximal.

## Pass 2, 2026-12-18 (second AI audit, run 266)

- Audited file revision: blob 67f1c0df9a (repository HEAD 055338b); unchanged
  since pass 1.
- Scope: whole file, lines 1 to 113, reread line by line; Claims 1 to 4
  rederived (thresholds 4t|P'|, 8t|P'| <= 16t^2 < R, 8t^2 + 4t and
  R - (8t^2 + 4t); the congruence Omega^{-1} Omega Omega^{-T} = Omega^{-1},
  alternating because congruence preserves zero diagonal; Claim 4 with
  r <= t and H4 as audited today). New angle, asked for by pass 1: instances
  with minimum rank just above R. Not checked: coordinate_inversion.tex
  (fragment); t >= 2 near the threshold (would need rank 82 in n > 82 with
  the 15 combinations controlled).

No finding. No change to the proof file.

### Test

`python3 audits/scripts/audit_rank_gap_decoding_pass2.py` (seeded, 2 s; reuses
the pass-1 implementation, which sees only Q; planted A, B = M N M^T of rank
exactly 26 = R + 2 with independent random radicals):

```
t=1 n=28 R=24: planted U, minimum nonzero rank 26; |Q| = 9696 monomials  [0s]
  step 1: basis pairs [(0, 1), (0, 2)] after examining 2 pairs
  step 2: unique coordinate vector for all 378 pairs; threshold 12; largest accepted rank 8, smallest rejected rank 22  [0s]
  step 4: products D_j D_k independent; unique solution G = [[0, 1], [1, 0]]  [0s]
  step 5: recovered 1 products with sum exactly Q
  hidden-data comparison: basis independent, coordinates true, <D> = U, recovered lift = planted lift
  ranks of A, B, A + B: (26, 26, 28)
t=1 n=30 R=24: planted U, minimum nonzero rank 26; |Q| = 13598 monomials  [0s]
  step 1: basis pairs [(0, 2), (0, 4)] after examining 4 pairs
  step 2: unique coordinate vector for all 435 pairs; threshold 12; largest accepted rank 8, smallest rejected rank 22  [0s]
  step 4: products D_j D_k independent; unique solution G = [[0, 1], [1, 0]]  [0s]
  step 5: recovered 1 products with sum exactly Q
  hidden-data comparison: basis independent, coordinates true, <D> = U, recovered lift = planted lift
  ranks of A, B, A + B: (26, 26, 28)
t=1 n=30 R=24: planted U, minimum nonzero rank 26; |Q| = 13478 monomials  [0s]
  step 1: basis pairs [(0, 1), (0, 2)] after examining 2 pairs
  step 2: unique coordinate vector for all 435 pairs; threshold 12; largest accepted rank 8, smallest rejected rank 24  [0s]
  step 4: products D_j D_k independent; unique solution G = [[0, 1], [1, 0]]  [0s]
  step 5: recovered 1 products with sum exactly Q
  hidden-data comparison: basis independent, coordinates true, <D> = U, recovered lift = planted lift
  ranks of A, B, A + B: (26, 26, 28)
ALL CHECKS PASSED
```

The gap of Claim 2 is still wide at the threshold: accepted ranks <= 8,
rejected ranks >= 22 (the proof guarantees > 26 - 12 = 14).

### Verdict

Second AI audit: no gap found (pass 2).
