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

## Pass 2, 2026-12-18 (run 272, second AI audit)

- Audited blob: a7bb9a512b (the pass 1 text plus the auditor note; no
  change by the research session since pass 1). HEAD abd7315.
- Scope: the expanded proof (sections 1 to 7) rederived line by line from
  the statements, without rereading the pass 1 table first; the short first
  version compared again. New angle: the smallest case t = 1, s = 0, r = 1
  worked out by hand from the five bidegree equations, and the one
  quantitative input that this case needs (section 2 with a = 1) decided
  exhaustively. NOT done: the cited theorem (Quinlan 2011) was not read;
  the theorem was not tested on adversarial decompositions for t >= 2; the
  necessity of the threshold was not tested.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Part | Check in this pass | Finding |
|---|---|---|
| 1 | h(h+1)/2 <= d from h^2 - d <= h(h-1)/2; xi_M has rank 2 rank M because the x_i, y_j are jointly independent; over F_2 "no eigenvalue 1" is "no nonzero eigenvalue". | OK, conditional on the citation |
| 2 | Leibniz expansion of the double contraction (signs irrelevant); K^sharp factors through S^*; a dual bivector of rank 2q is a sum of q decomposables. | OK |
| 4 | Expansion recomputed; squares vanish in characteristic two; count (t-s-r) + s + r = t. | OK |
| 5 | (0,4), (2,2), (4,0) parts recomputed; (id tensor lambda_i) R = 0 follows from lambda_i(M) = 0 by pairing with an arbitrary xi; h = sum omega(h,f_j) e_j + omega(h,e_j) f_j; Gram identity; K(lambda_i, lambda_j) = lambda_j(K^sharp lambda_i) = 0. | OK |
| 5, case t = 1, s = 0, r = 1 | With F = alpha + gamma + beta, G = alpha' + gamma' + beta': if beta, beta' are independent then lambda kills both and the (2,2) contraction gives A = 0, a contradiction; so beta, beta' are dependent, a symplectic change gives beta' = 0, then lambda(beta) = 1, alpha' = A and Q_X = alpha A. The numbers: span(beta, beta') has ranks <= 4 (section 2, a = 1), im R^sharp has ranks <= 4 q(3) = 8, total 12 = Theta(1,0,1). | OK, agrees with the general proof and with remark 2 of pass 1 |
| 6 | Index range of the v_j, rank 2l, dim Y = 2l + k - 1 <= Theta + 2t + 1. | OK (test C) |
| 7 | 4t q(2t) + 4t q(3t) <= (8 + 4 sqrt 6) t^{3/2}; exact strengths from budgets a + r and a + r - 1. | OK (test B) |

No GAP, no ERROR. No change to the proof file.

Observation (not in the proof file, no action needed): at a = 1 the bound
of section 2 is attained. Test A finds independent F, G with F G = 0 and an
element of rank 4 = 4 a q(2a) in span(F, G) (for example
F = x1x2 + x3x4, G = x1x3 + x2x4 type pairs; the kernel of multiplication
by a rank 4 form has dimension 5). For rank F >= 6 the kernel of
multiplication by F on Lambda^2 is {0, F} in dimensions 6, 7, 8.

### Tests

`python3 audits/scripts/audit_r006_pass2.py` (about 100 s, deterministic;
almost all the time is test B):

```
A: n=6 rank F=2: dim ker(F.)=9, independent G: 510, max rank in span(F,G): 4  [ok]
A: n=6 rank F=4: dim ker(F.)=5, independent G: 30, max rank in span(F,G): 4  [ok]
A: n=6 rank F=6: dim ker(F.)=1, independent G: 0, max rank in span(F,G): -  [ok]
A: n=7 rank F=2: dim ker(F.)=11, independent G: 2046, max rank in span(F,G): 4  [ok]
A: n=7 rank F=4: dim ker(F.)=5, independent G: 30, max rank in span(F,G): 4  [ok]
A: n=7 rank F=6: dim ker(F.)=1, independent G: 0, max rank in span(F,G): -  [ok]
A: n=8 rank F=2: dim ker(F.)=13, independent G: 8190, max rank in span(F,G): 4  [ok]
A: n=8 rank F=4: dim ker(F.)=5, independent G: 30, max rank in span(F,G): 4  [ok]
A: n=8 rank F=6: dim ker(F.)=1, independent G: 0, max rank in span(F,G): -  [ok]
A: n=8 rank F=8: dim ker(F.)=1, independent G: 0, max rank in span(F,G): -  [ok]
B: q closed form and q(d)^2 <= 2d for d < 5000; 10827400 triples (t,s,r), t <= 400: bounds of Sections 6, 7 and monotonicity in t: ok; Theta(1,0,1) = 12, Theta(1,1,2) = 24
C: probes, 1 <= k, l <= 5: 285 nonzero combinations, all of rank 2l: ok
ALL OK
```

Test A is exhaustive in the stated dimensions: by GL_n invariance one F per
rank suffices, and the whole kernel of G -> F G is enumerated. It decides
section 2 for a = 1 in ambient dimension <= 8 only.

### Verdict

second AI audit: no gap found (pass 2; still conditional on the cited
theorem of Quinlan through section 1).

### For a later pass

1. Section 2 with a = 2 (bound 16) cannot be reached exhaustively; a
   randomized search for kernel elements of rank 4 with a support element
   of large rank in dimension 10 to 12 would at least probe it.
2. Necessity of a rank hypothesis: no example is known to the auditor where
   the equivalence fails for probes of small rank; a short search at
   s = 1, r = 0, t = 1 found none by hand. Not a defect of the proof.
3. The cited paper itself has still not been read by any auditor pass.
