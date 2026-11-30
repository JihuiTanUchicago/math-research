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
