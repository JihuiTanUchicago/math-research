# Status, rounds 555-569 (Claude, 2026-12-01)

## Registered results (all PENDING AUDIT)
- R100: slice rank, partition rank (d >= 4), cubic strength, slice strength: NP-hard to approximate within 100/99 - eps, UG-hard within 4/3 - eps (3-coloured graphs, one private vertex per edge, constant-sum antichain labelling, Sawin-Tao).
- R101: UG factor 2(d-1)/d - eps for order-d tensors (tends to 2); tight on the graph class (Hochbaum).
- R102: NP factor 1.36 - eps for d >= d0(eps) (Dinur-Safra on bounded-degree graphs, arXiv:1502.03316 Cor. 15).
- R103: geometric rank of the graph tensors equals VC(G) (stratification), so geometric rank is NP-hard and inapproximable within 100/99 - eps (UG 4/3 - eps). No antichain/Sawin-Tao needed.
- R104: analytic rank of the graph tensors over F_q equals VC(G) +- O(n / log q): constant-factor hardness for q >= q0.
- R105: restriction of scalars removes the large-q requirement: constant-factor NP-hardness of approximating analytic rank over every fixed finite field (including F_2).

## Open
- C563 (pencils of quadrics; Question 6.1 of arXiv:2607.21015 at strength 2, d = 4): 17/17 + 2 supporting examples; multihomogeneous case proved.
- C565 (GR = slice cover on general antichain supports): 41 point-count instances; proved for graph instances (R103).
- Full quartic strength hardness (Question 6.1 in general).

## Literature vs new
Used: Sawin-Tao covering lemma; Blaeser et al. (slice rank NP-hard); KMZ (geometric rank); Cohen-Moshkovitz; vertex cover hardness (Chlebik-Chlebikova, Dinur-Safra, Khot-Regev-type UG results for k-partite graphs). No prior hardness results found for geometric rank or analytic rank, nor inapproximability for slice/partition rank or strength.

## Impact on P vs NP (honest)
These are hardness and inapproximability results for rank measures (partition, slice, geometric, analytic rank; strength) used in algebraic complexity and additive combinatorics. They indicate that these measures cannot be efficiently computed or approximated unless P = NP, which is relevant to barrier discussions for lower-bound methods based on them, but they are not progress toward separating P from NP.
