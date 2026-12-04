# Lemma K in codimension one via a merged diagonal form (queue item 9, from round 850)

Status: PENDING AUDIT.

Context. Route B for NP-hardness of order-3 subrank needs Lemma K (C698): if Q(T_Z) < d for a tight support Z with d
groups, some group can be deleted without lowering Q. With Lemma F proved (R172, R204-R206, Appendix B of
papers/partition_rank_hardness.pdf), Lemma K by induction gives C642 (Q = nu_ind on tight degree-2 supports), hence,
with R136, NP-hardness of order-3 subrank. The first case is codimension one: Q(T_Z) = d - 1 implies nu_ind(Z) >= d - 1
(call it K1). Earlier pattern work on K1 (R174-R190) used the circuit and uniform forms; F098 shows the pure zero
pattern of the uniform form is not enough (independence of the diagonals is essential).

## R207: merged diagonal form (any field)

Let T have slices T_1, ..., T_d, and let B, C (d - 1 rows) and u, X be as in R186: M_g = B T_g C^T, offdiag(M_g) = u_g X
for every g, and det[diag(M_1) ... diag(M_d); u^T] != 0. Let U = {g : u_g != 0} (nonempty) and fix h in U. For g != h put
T'_g = T_g - (u_g / u_h) T_h. Then the d - 1 matrices M'_g = B T'_g C^T (g != h) are diagonal, and their diagonals are
linearly independent; i.e. the tensor T' with the d - 1 slices T'_g has a full restriction to <d - 1> with the same B, C.
Proof. offdiag(M'_g) = u_g X - (u_g / u_h) u_h X = 0. In the d x d matrix [diag(M_g); u^T] (columns indexed by g),
subtract (u_g / u_h) times column h from column g for every g != h: column g becomes (diag(M'_g); 0) and column h stays
(diag(M_h); u_h). Expanding along the last row, the determinant equals +- u_h det[diag(M'_g)]_{g != h}, which is
nonzero. QED.
Conversely, a full restriction of such a T' (for some h and scalars lambda_g, zero for g outside a set U) gives
Q(T) >= d - 1 (T' is a restriction of T by the first-factor map that eliminates h).

Shape of T'. For g not in U, T'_g = T_g (support G_g). For g in U minus {h}, T'_g is supported on G_g u G_h, with the
cells of h carrying the coefficient -u_g / u_h. So T' is a tensor with d - 1 'merged groups'; the cells of G_h belong to
|U| - 1 of them.

## Consequences

(a) |U| = 1 (U = {h}): T'_g = T_g for all g != h, so T_{Z - G_h} itself has a full restriction with diagonal group
matrices; by Lemma F, Z - G_h has a perfect induced matching, which is an induced matching of Z of size d - 1 (cells of
G_h have the unused first coordinate h, so they are never surrounded). So K1 holds whenever some optimal restriction has
|U| = 1. (This is the known 'diagonal' case of Lemma K, now in the uniform language.)
Exact weak-PIM notion (round 851). Let W = G_g0 u G_h be the merged group (|U| = 2). Choose one cell per group of T'
(d - 1 cells): w in W and one cell in every unmerged group; let k be the original group of W not containing w (so k is
the unused first coordinate in Z). The choice is an induced matching of Z of size d - 1 iff the picks have distinct
second and third coordinates and no cell y of Z outside the picks has its first coordinate used (y not in G_k) and its
second and third coordinates both among the picks' values. So the cells of G_k are exempt; the other cell of w's own
original group and all cells of unmerged groups must not be surrounded. This is the 'weak sense' of (F4).

(b) |U| = 2 (U = {g0, h}): T' has the d - 2 untouched two-cell groups and one four-cell merged group W = G_g0 u G_h,
all group matrices diagonal with independent diagonals. A 'perfect induced matching' of T' in the weak sense (one cell
per group of T', distinct values, no cell of an UNMERGED group surrounded, and no surrounded cell among the two cells of
the merged group that share the picked cell's original group) is an induced matching of Z of size d - 1. So K1 for
|U| = 2 follows from the statement
  (F4) Lemma F for supports with exactly one four-cell group W = G u G' (union of two two-cell groups of Z, both cells of
  G' scaled by a common nonzero coefficient), in the weak sense above.
(c) General |U| = m: the merged groups G_g u G_h (g in U minus {h}) all contain G_h; the target is the corresponding
Lemma F with m - 1 groups sharing the two cells of h.

## Plan (item 9, rounds 850-859)
1. Test (F4) on small tight supports (F_2, F_3 exhaustive restrictions or the Lemma F pattern solver adapted to one
   four-cell diagonal group), looking for counterexamples.
2. Derive the single-group lemma for a four-cell diagonal group (the analogue of R154's two-cell case split; rank of the
   merged matrix is at most 4).
3. Prove (F4) by extending the Lemma F pattern proof (Appendix B), then the general m.

## Round 851: data on |supp u|
experiments/s22/r851_supp.py (F_2, d = 4, random tight connected two-cell-group supports without a perfect induced
matching, so Q <= 3 by Lemma F; Q >= 3 decided exactly as in r799_ff.py, u ordered by support size): 520 supports
(seed 8511, 480 s); 508 have Q = 3, and in all 508 some codimension-one restriction has |supp u| = 1; 11 have Q < 3, and
those have nu_ind < 3; 1 skipped (more than 6 b-values). No counterexample to K1.
Reading: |supp u| = 1 means Z - G_h itself is full, i.e. exactly the Lemma K deletion step; so at d = 4 over F_2 the
Lemma K step is always available directly, and the test does not distinguish (F4) from K1. A useful next statement is an
exchange lemma: from a codimension-one restriction with |supp u| = m >= 2, produce one with smaller support (data: at
d = 4 the minimum is always 1). Literature (round 851 search: Derksen-Makam-Zuiddam, Christandl-Gesmundo-Zuiddam,
Kopparty-Moshkovitz-Zuiddam, symmetric subrank and induced-matching barrier papers): no deletion lemma of this kind.
