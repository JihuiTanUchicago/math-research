# Status, rounds 579-591 (Claude, 2026-12-02)

## Proved (PENDING AUDIT)
- R110/R111: graph tensors are tight (constant-sum labelling = tightness certificate); asymptotic subrank = asymptotic slice rank = asymptotic geometric rank = 2^{max_P min_i H(P_i)}, polynomial-time; explicit 4-term tensor with GR(T^n) = 2, 6, 14 (n = 1, 2, 3).
- R112: every fixed tensor power remains exactly NP-hard (padding + digit extraction); cycle formula h*(C_3k) = log2 k + h(1/3).
- R113: W-additivity Q(A (+) W) <= Q(A) + 1 reduced to a disjoint-support case (proved r = 3; F2 r <= 4, F3 r = 4 evidence).
- R114: via k-partite hypergraph vertex cover with private indices, sr, prk, S_{D-1,1}, GR_D of order-D tensors are NP-hard within k/2 - 1 + 1/(2k) and UG-hard within k/2 (D = k + 1).
- R115: analytic-rank version of R114.
- R116: strength of degree-D forms within (k/2 - 1 + 1/(2k))/2 (NP) and k/4 (UG), via codim of the singular locus.
- R117: border slice rank, border partition rank and border strength inherit these factors.

## Failed
F039 (padding kills gaps for squares), F040 (hyperplane route for (L)), F041 (order 3 without private indices), F042 (factor 2 in R116; tied to Question 6.1 of arXiv:2607.21015).

## Open
C582 (approximation for fixed powers), C584 / (L) (subrank of direct sums of W), C572, C576, Question 6.1 at D >= 4.

## Literature (checked round 592)
Known before: exact NP-hardness of slice rank (Blaser et al. SODA 2021; also Pandey's thesis / arXiv:1911.02534), exact NP-hardness of slice strength S_{d-1,1} and two-slice strength in characteristic zero (Brand-Kaski-Wang, arXiv:2607.02241, no approximation results, no partition rank, strength, geometric rank or border ranks), tensor rank hard to approximate within 1 + 1/1852 (Swernofsky). Not found elsewhere: inapproximability of slice/partition rank, any hardness of geometric or analytic rank, hardness of strength (Schmidt rank), border-rank versions, linear-in-order factors, and the asymptotic/fixed-power dichotomy.

## Impact (honest)
These results show that the rank measures used for lower bounds in algebraic complexity and additive combinatorics are themselves hard to compute and approximate, with the hardness disappearing exactly in the asymptotic limit. This constrains algorithmic use of these measures; it is not progress toward P != NP.
