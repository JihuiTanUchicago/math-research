# High-order tensor rank and algebraic lower bounds (queue item 56)

## 1. Round 1144: strength-type measures cannot reach VP vs VNP (Lemma ST, F151)
Lemma ST. (a) Every homogeneous degree-d polynomial f in n variables has strength <= n (f = sum_i x_i f_i with f_i of
degree d - 1); hence a strength lower bound bounds the top fan-in of homogeneous Sigma Pi Sigma Pi circuits (each top
product of >= 2 non-constant factors splits as g h with deg g, deg h < d) only by n. (b) Depth reduction (Tavenas)
writes VP polynomials as homogeneous Sigma Pi^[O(sqrt d)] Sigma Pi^[sqrt d] formulas of top fan-in 2^(O(sqrt d log n));
grouping each top product into two factors gives f = sum_{i <= s} g_i h_i with s = 2^(O(sqrt d log n)), but the factors
are products of about sqrt d / 2 sparse polynomials and have up to n^(Theta(d)) monomials, i.e. no useful sparsity; so
"sparse strength" (Sigma Pi^[2] Sigma Pi size) lower bounds are not implied to be necessary for VP != VNP and strength
alone is capped at n. (c) Slice rank and partition rank of an order-d tensor in (F^n)^(tensor d) are <= n; flattening
ranks are <= n^(floor(d/2)). Raz's route needs rank n^(d(1 - o(1))).
Proof. (a) Euler/Taylor decomposition by variables. (b) Substitution count. (c) Definitions. []
Consequence (F151). The repository's strength/partition-rank toolkit, built for quartic forms over F2, measures
quantities capped at n or n^(floor(d/2)); none of them can certify the tensor ranks or circuit sizes needed for
superpolynomial algebraic lower bounds. Item 56 must look for a non-flattening measure. Literature check pending
(rank-method barriers of Efremenko-Garg-Oliveira-Wigderson, Alexeev-Forbes-Tsimerman explicit tensor-rank bounds:
to be confirmed by web search before use). Bearing: direct (negative, scoping).

## Auditor revision (2026-12-06, second AI audit, run 66)
Scope: whole file (round 1144, blob ace66ec840). No original text changed. Lemma ST (a), (b), (c): second AI audit: no
gap found. MINOR: (1) in (a) the decomposition f = sum_i x_i f_i should be justified by assigning every monomial to its
least variable (valid over every field); Euler's identity sum_i x_i df/dx_i = d f is useless when the characteristic
divides d. (2) "Raz's route" gives superpolynomial FORMULA lower bounds (tensors of order r <= log n / log log n and
rank n^(r(1 - o(1)))), so F151 concerns formula size / VP_e, not VP versus VNP directly. The literature items marked
"to be confirmed" in the file remain unconfirmed.

