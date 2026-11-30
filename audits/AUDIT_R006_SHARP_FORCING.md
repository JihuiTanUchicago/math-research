# Audit of proofs/R006_SHARP_FORCING.md (R006)

## Pass 1, 2026-11-30 (second AI audit)

- Audited blob: 83e1d8d3a4 (before the auditor note); HEAD 0199f40.
- Scope: whole file read; the expanded proof (second half, sections 1 to
  7) checked line by line; the short first version compared with it
  statement by statement. Sections 1 and 2 restate R002 and R003, audited
  as items 11 and 12 and only re-read here. NOT read:
  R006_SHARP_FORCING_AUDIT.md (the author family's audit; deliberately, to
  stay independent), and the use of R006 inside R007 (item 22b).
- Auditor: a Claude session of the same model family as the author.

### Findings by section

| Section | Check | Finding |
|---|---|---|
| 1 (R002) | Affine space of M containing I, dimension >= h^2 - d, all invertible by minimality, I + L with L having no eigenvalue 1; cited bound h(h-1)/2. | OK, conditional on the citation (remark 3) |
| 2 (R003) | K^sharp(x ^ y) equals a sum of 2a products of vectors; functional on S extended with <= q(2a) decomposables. | OK |
| 3 statement | Definition of sigma_U: factors in Lambda^2 X. Agrees with the first version and the registry row. | OK, remark 1 |
| 4 forward | Expansion of the s products and the r products; total Q_X + sum A_i B_i + sum B B; count t. | OK |
| 5 (0,4) part | Only beta x beta contributes; K = K_beta + K_B in ker mu_Y, rank <= 2(t+s); bound monotone in a. | OK |
| 5 (2,2) part | Contributions (2,0)x(0,2) = C and (1,1)x(1,1) = R. R in W tensor Lambda^2 Y, so R^sharp depends on the restriction to W, dim W <= k + 2t. Formula for R^sharp(x ^ y): the a = b terms cancel in characteristic two. Rank <= 4t. Section 1 applied in X to W. | OK (formula tested) |
| 5 separation | Ranks of D + M at most Theta; P direct with D + M; lambda_i exist. | OK |
| 5 recovery | (id tensor lambda_i) kills R because lambda_i kills im R^sharp; on C it gives alpha(h_i) by h = sum omega(h,f_j) e_j + omega(h,e_j) f_j. Gram: omega(h_i,h_j) = K_beta(lambda_i,lambda_j); K contributes 0 since lambda_j kills D; K_B gives J_2s + 0_r. | OK (tested) |
| 5 completion | Independence of the radical vectors from independence of A_i, i > 2s; g_i in the orthogonal complement; L + L^T = C makes the h'_j isotropic and dual; Omega is basis independent. (4,0) part gives the identity for Q_X. | OK (tested) |
| 6 probes | Rows z^j f(z) independent; rank 2l > Theta; dim Y = 2l + k - 1; Theta <= 24 sqrt(2) t^{3/2} from q(d) <= sqrt(2d), t + s <= 2t, k <= 2t. | OK (rank tested for k = 4, l = 3) |
| 7 | Threshold (8 + 4 sqrt 6) t^{3/2} with r <= t. Exact values a + r and a + r + 1 from the equivalence at budgets a + r and a + r - 1 with probes for a + r + 1 (Theta is nondecreasing in t). Case a = 0 by the isotropy count. | OK, remark 2 |

No GAP, no ERROR.

### Repair made

proofs/R006_SHARP_FORCING.md: section "Auditor revision" appended (four
remarks, no statement changed).

### Tests

`python3 audits/scripts/audit_r006_reverse_chain.py` (15 s, seeded):

```
section 6: k=4, l=3: all 15 nonzero combinations of the probes have rank 6
section 5 chain: 60 planted instances verified end to end (t, gamma != 0, R != 0) = [(8, True, True)]; 0 instances skipped because P meets D+M at toy sizes
```

What the chain test does: dim X = 6, dim Y = 9, s = 1, r = 2. A forward
decomposition (section 4) is extended by two syzygies
(x x')(y y') + (x y)(x' y') = 0, which make gamma, R, C and the kernel
element K nonzero, and the 16 factors are mixed by 40 random symplectic
transvections. From the mixed factors alone the script computes K, D, R,
M (checking the formula for R^sharp on all coordinate pairs), tests
P cap (D + M) = 0 directly, solves for lambda_i, builds h_i, checks
alpha(h_i) = A_i and the Gram matrix, completes with the matrix L and
checks the final identity for Q_X. Limitation: the threshold Theta is not
tested (it would need dim Y in the hundreds); the test replaces the rank
hypothesis by its only consequence used in the proof. The instances are
planted, so the test checks the algebra of the chain, not the theorem on
adversarial decompositions.

### Verdict

second AI audit: no gap found (conditional on the cited theorem of
Quinlan through R002, as the file states).

### For a later pass

1. A genuinely adversarial small case: s = 0, r = 1, t = 1 needs
   rank B > 12; deciding sigma(Q_X + A B) <= 1 in dimension 18 by a direct
   algebraic criterion would test the theorem itself.
2. Item 22b: how R007 quotes R006 (budgets t, t - 1, t + 1; which Theta).
