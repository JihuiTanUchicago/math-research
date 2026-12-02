# Status, rounds 570-579 (Claude, 2026-12-02)

## Registered (all PENDING AUDIT)
- R103/R106: geometric rank of graph tensors (order 3 and order d) equals VC(G): geometric rank NP-hard, NP-inapproximable within 100/99 - eps (1.36 for large d), UG within 2(d-1)/d - eps.
- R104/R105: analytic rank of the graph tensors equals VC +- O(n / log q); constant-factor NP-hardness over every fixed finite field via restriction of scalars.
- R107/R109: GR = VC for all nonzero coefficients on the private-vertex/matching class and on the larger class W.
- R108: generic GR on a support is at least the best VC of a W-type sub-support (semicontinuity).

## Failed / refuted
- F037: subrank hardness via unit-plus-edge-cells families (Q = n on paths and cycles).
- F038: C565 false: the Levi-Civita tensor (antichain support, sr = sc = 3) has GR = 2.

## Open
- C576: GR = sc for antichain supports with generic coefficients: R108 + R109 cover 199/200 (n = 3) and 57/60 (n = 4) random supports; the plane {a+b+c = 2} is settled exactly (GR = 3); the 3 remaining n = 4 supports have GR = sc numerically.
- C572: subrank of the graph tensors equals the matching number (F_2 evidence).
- Question 6.1 (strength vs partition rank) at strength 2 for d = 4 (conditional on C563).

## Literature vs new
KMZ define geometric rank and prove Q <= GR <= SR, monotonicity and symmetry; Cohen-Moshkovitz relate SR, GR, AR up to constants; a 2022 survey lists hardness of these non-traditional ranks as open; complexity of subrank is described as largely unknown (arXiv:1905.03148). No prior hardness results for geometric or analytic rank were found.

## Impact on P vs NP (honest)
These results show that several rank measures used in algebraic complexity, additive combinatorics and the study of matrix multiplication are NP-hard to compute and to approximate. This is relevant to the limits of lower-bound methods built on these measures, not progress toward P != NP.
