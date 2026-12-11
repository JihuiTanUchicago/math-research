# Audit of proofs/BASIC_IDENTITIES.md (R001; R011 first statement)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit aca1a31; repository HEAD dc2540e.
- Scope: whole file, lines 1 to 103, read line by line; all statements
  rederived by hand and tested numerically. The statements of R011 about
  elementary sums S_j and slice strengths are not in the file and were not
  audited.
- Auditor: a Claude session of the same model family as the author.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Preamble, P^2 = 0 on E^+ | Frobenius in a commutative F2-algebra and m_S^2 = 0. | OK |
| Lemma A1 (Leibniz) | Three cases on the overlap of S and T, including S or T empty (iota_x(1) = 0). | MINOR, fixed: in the case of overlap {k} the surviving term is x(z_k) m_{S u T}, not x(z_k) m_{(S u T) minus k} as written, because k stays in T. Both sums give the same term, so the cancellation stands. |
| Rank, subadditivity, rank(l l') <= 2 | Rank = dim of the image of u -> iota_u F, as in MASTER.md. | OK |
| Theorem A2 (R001) | Two applications of A1 give four terms; A(x,y) := iota_y iota_x A. E is a sum of 2t products of two vectors. Matches the registry row R001 (L in the factor span, rank E <= 4t). | OK |
| (implicit) basis independence of iota_x | Not stated in the file; needed whenever a later file contracts after a change of basis. | MINOR, fixed: remark with proof added in the Auditor revision. |
| Lemma B1 | g m_S is a product of two elements of E^+ when the degree is >= 2, so Lemma 3 applies in the fixed basis; then Lemma 2 for families and multiplicativity of g. | OK |
| Warning after B1 | gamma_2(z_1 + z_2) = z_1 z_2. | OK |
| Theorem B2, lower bound | j pairwise disjoint monomials p_a p_b = perfect matching on a 2j-set; (2j-1)!! is odd. | OK |
| Theorem B2, upper bound | gamma_2(p_1+p_2+R) = (p_1+R)(p_2+R) + gamma_2(R) from Lemma 2 and R^2 = 0; induction, base r <= 1. The hypothesis that R avoids x_1, y_1, x_2, y_2 is not needed for the identity (harmless). | OK |

### Repair made

proofs/BASIC_IDENTITIES.md: the wrong index set in Lemma A1 struck through
and corrected in place; section "Auditor revision (2026-11-30)" appended
with the correction and the basis-independence remark.

### Tests

`python3 audits/scripts/audit_basic_dp.py`. Relevant output:

```
T4 Leibniz: 500 cases OK
T4b overlap case: each term is m_{S u T} (not m_{(S u T) minus k})
T5 contraction commutes with base change: 100 cases OK
T6 R001 identity and rank bound: 300 cases OK (max rank E / 4t = 1.00)
T7 Lemma B1: 120 cases OK; warning example confirmed
T8 r=0: h_gamma=0, explicit decomposition with 0 products OK
...
T8 r=8: h_gamma=4, explicit decomposition with 4 products OK
T8b random bases: 40 cases OK
ALL CHECKS PASSED
```

T6: t <= 3, n <= 10; the bound 4t is attained. T8 checks the formula for
gamma_j(gamma_2(A)) and the explicit decomposition for rank 0 to 16; T8b
repeats the invariance for A of rank 2r <= 8 in random bases, n <= 8.

### Verdict

second AI audit: no gap found (one misprint in a proof step corrected).

### For a later pass

The lower bound in B2 is only as good as R010; an exhaustive check that
sigma(gamma_2(A)) is not 1 for rank 8 exists in AUDIT.md (round 306), not
redone here. The remaining statements of R011 have no proof in the
repository.

## Pass 2, 2026-12-11 (second AI audit, run 158; new angle)

- Audited file: proofs/BASIC_IDENTITIES.md, blob ae942ffd9a (repository HEAD 1ec77a5; text unchanged since the
  auditor revision of pass 1).
- Scope: whole file read again line by line; Lemma A1, Theorem A2, Lemma B1, Theorem B2 rederived; new program
  with no code from pass 1; a route to "sigma(gamma_2(A)) >= 2 at rank >= 8" that does not use divided powers.
- Interface checked: strength as in MASTER.md (products of two elements of Lambda^2 V); Lemmas 1 to 3 as in
  DIVIDED_POWER_BOUND.md (Lemma 3 for arbitrary A, B in E^+).

### Findings

| Statement | Finding |
|---|---|
| Lemma A1 | OK. Exhaustive for n = 5 (all pairs of monomials, all x), which proves it for n = 5 by bilinearity. |
| Theorem A2 | OK. Identity exhaustive in A, x at n = 4, t = 1; rank E <= 4t attained at n = 12. |
| Lemma B1 | OK. g m_S lies in E^+ and is a product of two elements of E^+ when the degree is >= 2; Lemma 2 for families then gives Gamma(gQ) = g Gamma(Q). |
| Theorem B2, lower bound | OK. gamma_j(Q) = e_(2j)(p_1, .., p_r) confirmed from the definition for r <= 7. Independent of R010 for the first nontrivial step: if Q = AB with A, B in Lambda^2 V then AQ = A^2 B = 0, so A lies in K = {A in Lambda^2 V : AQ = 0}; for Q = gamma_2(p_1 + .. + p_r) with r = 4, 5, 6 (on V of dimension 2r) K = 0, so Q is not a single product (computation P3). For r >= 6 the bound floor(r/2) >= 3 still rests on R010. |
| Theorem B2, upper bound | OK. Explicit decomposition with floor(r/2) products verified for r <= 9. |

No GAP, no ERROR, no change to the proof file.

### Tests

`python3 audits/scripts/audit_basic_identities_pass2.py` (0.7 s):

```
P1 Leibniz, n = 5, all monomial pairs and all x: 32768 cases OK
P2 identity of A2, t = 1, n = 4: 157696 cases OK (all A, every third B, all x, a subset of y)
P2 rank E <= 4t, n = 12, t <= 3: 150 cases OK, max rank E / 4t = 1.0
P3 r = 2 (rank 4): dim K = 6; pairs (A, B) in K x K with AB = Q: 2016 of 4096
P3 r = 3 (rank 6): dim K = 14
P3 r = 4 (rank 8): dim K = 0; pairs (A, B) in K x K with AB = Q: 0 of 1
P3 r = 5 (rank 10): dim K = 0; pairs (A, B) in K x K with AB = Q: 0 of 1
P3 r = 6 (rank 12): dim K = 0; pairs (A, B) in K x K with AB = Q: 0 of 1
P4 gamma_j(gamma_2(p_1 + .. + p_r)) = e_{2j}(p), r <= 7, j <= 4: OK (so h_gamma = floor(r/2))
P4 gamma_2(AB) = 0 and gamma_3(A1 B1 + A2 B2) = 0: 60 random cases OK (gamma_2 of the sum nonzero in 24)
P5 explicit decomposition with floor(r/2) products, r <= 9: OK
```

P3 is computed on V of dimension exactly 2r; extra coordinates were not tested (the statement is basis
independent, but K can grow when V is larger than the support, so P3 excludes a single product only inside
Lambda^2 of the support; the general statement is the one proved through R010).

### Verdict

second AI audit: no gap found (pass 2).

### For a later pass

A hand proof that multiplication by gamma_2(A) is injective on Lambda^2 of the support for rank >= 8; P3 with
V larger than the support; the remaining statements of R011 still have no proof in the repository.
