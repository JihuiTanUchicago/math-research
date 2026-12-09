# DET-FORM in general degree (R633 general D; R675, round 1634)

Status: PENDING AUDIT. Self-contained statement and proof of the derivative-determinant identity used by the
flattening of SGEN_MULTIPARTITE_CLAUDE.md (Section 1, MULTIPARTITE-FLAT R647) and by SPARSE_VDC_CLAUDE.md for every
clique size s, with degree D = top free degree and d0 = D - 2 derivative directions.

## 1. Statement

Lemma DET-FORM. Let P be a polynomial over F2 in variables z_1, ..., z_n of degree at most D (D >= 2), written in
its multilinear normal form P = sum over m in M of z^m (M a set of subsets of [n]). Let h_1, ..., h_(D-2) be vectors
of F2^n and D_h f(z) = f(z + h) + f(z). Put g = D_(h_1) ... D_(h_(D-2)) P. Then g has degree at most 2, and for
e != f the coefficient of z_e z_f in g is

  sum over m in M with abs(m) = D and {e, f} subset m of det[h_j(i)] (i in m - {e, f}, j = 1, ..., D - 2),

where the determinant is of a (D-2) x (D-2) matrix over F2 (empty determinant = 1 for D = 2).

## 2. Proof

Linearity: D_h is F2-linear, so it suffices to treat one monomial z^m.

One derivative. For h in F2^n, D_h z^m = product over i in m of (z_i + h_i) + z^m = sum over nonempty A subset m of
h^A z^(m - A), where h^A = product over i in A of h_i.

Iteration. Applying D_(h_2) to h_1^(A_1) z^(m - A_1) only touches the variables of m - A_1, so by induction

  D_(h_1) ... D_(h_k) z^m = sum over sequences (A_1, ..., A_k) of nonempty pairwise disjoint subsets of m of
                            product over j of h_j^(A_j) times z^(m - (A_1 u ... u A_k)).

Degree. Each A_j is nonempty, so the union has size >= k = D - 2 and every term has degree <= abs(m) - (D - 2) <= 2.

Coefficient of z_e z_f. A term equals z_e z_f iff the union B = A_1 u ... u A_k equals m - {e, f}. If abs(m) < D
then abs(B) <= D - 3 < k, impossible for k nonempty disjoint sets. If abs(m) = D then abs(B) = k, so every A_j is a
singleton {sigma(j)} with sigma a bijection from [k] onto m - {e, f}. The coefficient is therefore the permanent
sum over sigma of product over j of h_j(sigma(j)), which over F2 equals the determinant (signs are 1). QED.

## 3. Use for the s-clique parity

For the s-clique parity with the free edges, the top free degree D is attained by the monomials of the cliques
whose free edges number D, and the flattening entry (MULTIPARTITE-FLAT, R647) is the coefficient of z_e z_f summed
over the apex completions; Lemma DET-FORM gives each completion the factor det[h_j(e_i)] over its other D - 2 free
edges, which is the det[u, v, w, z, A] of R647 after the rows are grouped by apex vertex. Lower-degree monomials
(cliques with fewer free edges) contribute nothing to the quadratic part (Section 2, Degree). This is the only
property of the derivatives used in SGEN and SPARSE_VDC.

## 4. Exact check

experiments/s41/r1634_detform.py: D = 2, ..., 6, n = D + 2, random P containing monomials of every degree up to D,
random directions; the coefficient of every z_e z_f computed from g by Moebius inversion (g evaluated by the
subset-sum formula over the 2^(D-2) sums of directions) equals the formula: 0 mismatches in 175 random instances
(40 each for D <= 5, 15 for D = 6, all pairs e, f).

## 5. Referee self-criticism

1. Section 3 relies on the grouping of rows by apex vertex in R647; that grouping is not re-derived here.
2. The lemma is elementary; its role is to make the general-degree dependency auditable on its own.
3. The check uses n = D + 2 only; extra variables do not change the argument but are not tested beyond two.
