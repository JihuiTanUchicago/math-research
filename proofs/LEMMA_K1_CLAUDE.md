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

## Round 852: fixed (B, C) never suffice when X != 0; the merged-group pattern rules (R208)

Observation (fixed B, C). By R150 a group can be deleted keeping the same B, C iff the d matrices M_g are linearly
dependent. In the uniform form M_g = D_g + u_g X, and with X != 0 the map M -> (diag M, coefficient of X) is injective on
their span, so the M_g are independent iff det[diag(M_g); u^T] != 0, which holds. Hence: if X = 0 the deletion is
immediate (all M_g diagonal, d vectors in F^{d-1}); if X != 0, every deletion must change B or C; and |supp u| = 1
gives the deletion of h directly (R207 (a)). So K1 is exactly the statement that some codimension-one restriction has
|supp u| <= 1.

R208 (merged-group rules; any field). In R207 let g, h in U and W = G_g u G_h, M_W = M_g - (u_g/u_h) M_h (diagonal),
S_W = supp diag(M_W). Then:
(Z4) |S_W| = rank M_W <= 4, and span{e_i : i in S_W} lies in the span of the four b-vectors of W and in the span of the
     four c-vectors of W (column and row spaces of a diagonal matrix of rank |S_W|);
(D4) for i in S_W some cell of W has b[i] c[i] != 0;
(O4) for k != l the number of cells x of W with b_x[k] c_x[l] != 0 is never exactly 1 (the four signed products sum to 0);
(S) the SDR rule holds for the d - 1 merged and unmerged groups (R207: their diagonals are independent).
Unmerged groups satisfy the two-cell rules (Z), (D), (O) of Lemma F. Proof: M_W is diagonal of rank |S_W| and a sum of
four rank-one terms; the entry (k, l) of M_W is the signed sum of the four products.
Weakening compared with Lemma F: (O) becomes (O4) (zero or at least two nonzero products), so the two-cell structure
lemma (S1-S3) does not transfer directly; the analogue for W has to be derived from (Z4), (D4), (O4).
Plan: test the pattern system {two-cell rules for unmerged groups, (Z4), (D4), (O4), (S)} on tight supports for the weak
PIM conclusion (adapt the SAT pattern solver of R160, experiments/s22/r724_sat.py); if it holds at the pattern level,
derive a four-cell structure lemma and extend Appendix B; if it fails, the counterexample patterns show what algebra
beyond zero patterns is needed (as F098 did for the uniform form).

## Round 853: converse of R208 (1), and the pattern test (F111)

Converse of R208 (1). If nu_ind(Z) >= d - 1, an induced matching M of size d - 1 avoiding the group h gives a
restriction of T_Z to <d - 1>: B and C select the second and third coordinates of M (B e_v = e_{i(v)} for the value v
of the i-th cell of M, zero on other values, likewise C), so M_g = E_{ii} for the group g of the i-th cell (the cell
of M contributes E_ii; another cell of g contributes b c^T with b or c zero, since it is not surrounded and its group
is used... precisely: a cell y != the picked cell with both values among M's values would be surrounded, contradicting
inducedness), and M_h = B T_h C^T is arbitrary. In uniform form u = e_h (up to scaling) and X = offdiag(M_h). So
'some restriction with |supp u| <= 1' is equivalent to nu_ind >= d - 1 given Lemma F, and K1 is equivalent to:
Q(T_Z) = d - 1 implies the existence of such a restriction.

Pattern test (experiments/s22/r853_merged.py, d = 4, seed 8530, 240 s): among 606971 random connected supports, 6912
are tight with nu_ind = 2 (<= d - 2); for every one of them the merged-group pattern system of R208 is satisfiable for
some merged pair (in the printed examples for 4 of the 12 ordered pairs). So the zero patterns of R208 cannot prove K1:
the pattern route fails already at d = 4 (F111). As for the uniform form (F098), the missing information is algebraic:
the rank of M_W equals |S_W| with its column space spanned by unit vectors, which the encoding expresses only through
(D4) and (O4); and the common scalar of the merged h-cells.

## Auditor revision (2026-12-05, second AI audit, recurring audit session, checklist item 26c-5b)

Nothing above was changed. Verdict: R207, R208 (2), the weak-PIM bookkeeping and the converse of round 853: second AI
audit: no gap found. R208 (1), first half: ERROR in the statement (corrected below; the second half, which is the part
used later, stands). Details and tests: audits/AUDIT_LEMMA_K1_CLAUDE.md, audits/scripts/audit_lemma_k1.py.

1. ERROR (round 852, "Observation (fixed B, C)", the title "fixed (B, C) never suffice when X != 0", and registry row
   R208 (1)). The sentence "by R150 a group can be deleted keeping the same B, C iff the d matrices M_g are linearly
   dependent" drops the first alternative of R150 (A has a zero column). ~~if X != 0, every deletion must change B or
   C~~ is false when |supp u| = 1, and contradicts the next clause of the same sentence. Counterexample (tight, degree
   two, d = 3): cells (1, a1, c1), (2, a2, c2), (3, a1, c2) with labels u_1 = (0, -4, -3), u_2 = (0, 1), u_3 = (0, 3);
   B, C select (a1, a2), (c1, c2); then M_1 = E_11, M_2 = E_22, M_3 = E_12, so u = e_3, X = E_12 != 0, the M_g are
   linearly independent, and A = [[1,0,0],[0,1,0]] deletes group 3 with the same B, C.
   Corrected statement. In the uniform form with X != 0 the M_g are linearly independent, so A is unique; its rows
   span u^perp, so column p of A vanishes iff u is a multiple of e_p. Hence: for X != 0, group p can be deleted
   keeping B, C iff supp u = {p}; for X = 0 some group can always be deleted keeping B, C. In both cases a deletion
   with the same B, C exists iff (u, X) can be chosen with |supp u| = 1 (for X = 0 take u = e_h with the other d - 1
   diagonals independent). The conclusion "K1 is exactly the statement that some codimension-one restriction has
   |supp u| <= 1" is unaffected (it uses R207 (a), Lemma F and the converse of round 853, not the false clause).
2. All uses of Lemma F here (R207 (a), the equivalences of rounds 852, 853) are conditional on Lemma F (R172,
   PENDING AUDIT, not yet audited by this session).
3. Groups of a degree-two support have one or two cells; "two-cell groups" in (b) and in the weak-PIM notion should
   read "groups with at most two cells" (a merged group then has 2, 3 or 4 cells). Nothing else changes.
4. (O4) uses that all four coefficients are nonzero (1 on G_g, -u_g/u_h on G_h; g, h in supp u), and "supported on
   G_g u G_h" uses linearity of Z (no two cells in the same position (b, c)).
5. Not reproduced: the data of rounds 851 and 853 (the author's scripts need pysat/numpy). An exhaustive test of K1
   at d = 3 over F_2 with three values per coordinate (audits/scripts/audit_lemma_k1.c) is vacuous: all 4014
   supports have nu_ind >= 2. K1 remains untested by the auditor beyond that.

## Auditor note (run 297, 2026-12-19, second AI audit, pass 2, checklist item 26c-5b)

Nothing above was changed. Verdict of pass 2: second AI audit: no gap found (R207, R208 (2), the weak-PIM
bookkeeping, the converse of round 853, all rederived; the correction of R208 (1) from pass 1 stands). Details:
audits/AUDIT_LEMMA_K1_CLAUDE.md (pass 2).
New in pass 2 (closes remark 5 of pass 1): an exact test of K1 at d = 4 over F_2, independent of the author's
scripts (audits/scripts/audit_lemma_k1_pass2_gen.py, audit_lemma_k1_pass2.c). 2500 distinct random tight
degree-two supports with 4 groups, second and third coordinates in {0..3}, and nu_ind = 2: for every one of them
Q(T_Z) < 3 over F_2 (complete search over all B, C in M_{3x4}(F_2) of rank 3, then A by linear algebra), as K1
predicts; 2386 of them have all three flattening ranks >= 3, so Q <= 2 is not forced by a flattening. Controls:
200 supports with nu_ind = 3 all have Q >= 3. Limits of the test: F_2 only, at most 4 values per coordinate,
d = 4 only; K1 stays an open statement of this file (no proof here), and this is evidence, not a proof.
