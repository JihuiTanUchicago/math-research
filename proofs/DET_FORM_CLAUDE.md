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


## 6. From DET-FORM to the flattening of R647 (R676, round 1635)

Setting (SGEN Section 0). Parts P1, ..., Ps of size m; the free variables are the edges between distinct parts; the edges inside parts are fixed. P = sum over s-sets X of product over pairs in X of the edge indicator, a polynomial in the free edges with fixed coefficients. D = C(s, 2), d0 = D - 2.

6.1 Which monomials have degree D. An s-set X with n_i vertices in P_i contributes the monomial (product of its free edges) times the product of its fixed edges; its degree is D - sum C(n_i, 2). It equals D iff every n_i <= 1, i.e. iff X is a transversal (one vertex in each part); then all C(s, 2) edges of X are free and the coefficient is 1. Distinct transversals give distinct monomials (the vertex set is recovered from the edges).

6.2 The entry. By Lemma DET-FORM (Section 1) the coefficient of z_e z_f, e = p1 p3 in P1 x P3 and f = p2 p4 in P2 x P4, in D_(h_1) ... D_(h_d0) P is the sum over the transversals X containing the edges e and f, i.e. containing p1, p2, p3, p4, of det[h_j(g)] over the d0 free edges g of X other than e, f. Such X are exactly X = {p1, p2, p3, p4} u tau with tau = (v5, ..., vs) in P5 x ... x Ps.

6.3 Grouping of the rows. The d0 edges of X other than p1p3 and p2p4 are: p1p2, p1p4, p3p2, p3p4 (the rows u, v, w, z of R647), the 4 (s - 4) edges p_i v_t (rows alpha_t, beta_t, gamma_t, delta_t, grouped by the apex vertex v_t), and the C(s - 4, 2) edges v_t v_t1 (rows eta). Their count is 4 + 4 (s - 4) + C(s - 4, 2) = C(s, 2) - 2 = d0, so the matrix is square. Over F2 a permutation of rows does not change the determinant, hence
  F[(p1 p3), (p2 p4)] = sum over tau of det[u(p1p2), v(p1p4), w(p3p2), z(p3p4), A_tau],
with A_tau the d0 - 4 apex rows. This is MULTIPARTITE-FLAT (R647). Nothing else enters: the non-transversal s-sets have degree < D and contribute no quadratic term (Section 2, Degree), and the fixed edges inside parts only multiply such lower-degree monomials.

6.4 Exact check (experiments/s41/r1635_flatcheck.py). The entry computed from the clique parity polynomial itself (random fixed edges inside parts, random directions, D_(h_1) ... D_(h_d0) P evaluated by the subset-sum formula over the 2^d0 sums of directions, coefficient by Moebius inversion on {e, f}) versus the formula of 6.3:

| s | m | d0 | entries | mismatches |
|---|---|---|---|---|
| 4 | 2 | 4 | 96 | 0 |
| 5 | 2 | 8 | 32 | 0 |
| 6 | 1 | 13 | 6 | 0 |


## Auditor revision (second AI audit, run 133, 2026-12-09)

Scope: the whole file (Sections 1 to 6, R675 and R676) at blob 22ec82c011. No statement was changed or deleted. Verdict: second AI audit: no gap found in Lemma DET-FORM (Sections 1, 2) and in the derivation of MULTIPARTITE-FLAT (Section 6). Not PROVEN: AI audit only. Three clarifications (MINOR; they complete the interface with SGEN_MULTIPARTITE_CLAUDE.md Section 0 and SPARSE_VDC_CLAUDE.md, which Section 6 states in a narrower setting than those documents use):

D1 (the setting of Section 6 is narrower than SGEN Section 0). SGEN conditions on 'everything else': the edges inside parts, the edges at the n1 - s m leftover vertices outside the parts, and in the planted case every edge meeting K. Section 6.1 only treats s-sets inside P1 u ... u Ps. The general statement is the same and has the same proof: an s-set X with n_i vertices in P_i and n_0 >= 0 vertices outside the parts (leftover or in K) has exactly C(s - n_0, 2) - sum C(n_i, 2) free edges, all its other edges being constants, so its monomial has degree D iff n_0 = 0 and every n_i = 1. Hence the degree-D monomials of the conditioned polynomial are exactly the transversals, each with coefficient 1, whatever the conditioned values are. (Tested with leftover vertices and a planted K: T2 of audits/scripts/audit_det_form.py.)

D2 (S-masks, p < 1/2). SPARSE-VDC uses M[S, S] for directions h_j supported in S, and derivatives of P rather than of the restriction P_S. For e, f in S the two agree: in the formula of Section 1 a monomial m with a variable i outside S has the zero row h(i) = 0 in its (D - 2) x (D - 2) matrix (D >= 3), so its determinant vanishes; for D = 2 there are no rows and no directions, and the entry is the coefficient of z_e z_f itself. So F[(p1p3), (p2p4)] at p < 1/2 is the sum over the tau all of whose d0 other edges lie in S, which is how SGEN Section 12 reads it.

D3 (Section 3, wording). 'The top free degree D is attained by the monomials of the cliques whose free edges number D' is a tautology as written; what is used is D1 (multipartite) and, for the bipartite chains S4/S5/S6, the corresponding count audited in those files. The lemma itself needs no such input: it holds for every polynomial of degree <= D, and for dependent directions it gives quadratic part 0 (tested).

Tests: audits/scripts/audit_det_form.py (3 s). T1: the lemma with n = D + 3 variables, D = 2..6, full normal form of g (degree <= 2 and every quadratic coefficient; zero, repeated and dependent directions included): 18520 checks, 0 failures. T2: the flattening against the clique parity itself with unequal parts, leftover vertices and a planted K, s = 4, 5, and s = 6 with four tau per entry: 77 entries, 0 mismatches. T3: negative control (one tau dropped): 6 of 24 entries disagree, so T2 is sensitive.
