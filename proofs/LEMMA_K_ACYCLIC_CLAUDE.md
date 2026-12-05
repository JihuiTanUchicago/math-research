# Item 18: Lemma K for acyclic supports (started round 918)

## Setting
Z is a support with value degree at most two in every coordinate and tight (groups need not have two cells). Its
(b, c)-graph F(Z) is the bipartite multigraph on second- and third-coordinate values with one edge per cell; Z is
*acyclic* if F(Z) is a forest (no cycles, no parallel edges; linearity already excludes parallel edges). For a first-factor
vector Phi in F^d let S(Phi) = sum_p Phi_p S_p (S_p the slice of group p): the n2 x n3 matrix with Phi_p at (v, u) for every
cell (p, v, u). F(Z)[Phi] denotes the subforest of cells whose group has Phi_p != 0.

## Target statement (Lemma K_acyc)
If Z is tight, of value degree <= 2 and acyclic, and Q(T_Z) < d, then Q(T_{Z-G}) = Q(T_Z) for some group G. Together with
Lemma F this gives Q(T_Z) = nu_ind(Z) for acyclic tight degree-two supports by the induction of Theorem condK restricted to
the class (deleting a group keeps a support acyclic, tight and of degree two, so the class is closed under the induction).

## Basic fact (classical)
A forest has at most one perfect matching, so a square submatrix of S(Phi) whose pattern has a perfect matching has
determinant +- the product of the matched entries, which is nonzero. Hence rank S(Phi) = nu(F(Z)[Phi]) (term rank = rank)
for every Phi, over every field. (Standard; e.g. matrices with a forest pattern have rank equal to term rank.)

## Consequences to exploit
(a) For a restriction (A, B, C) to <r> and Phi in the row space U of A, B S(Phi) C^T = diag(t_1(Phi), ..., t_r(Phi)), so
    #{i : t_i(Phi) != 0} <= nu(F(Z)[supp Phi]): a purely combinatorial rank bound depending only on supp Phi.
(b) In the hard codimension-one case (R151: d = r + 1, ker A = <kappa>, M_p = D_p + kappa_p L) the combinatorial bound
    applies to every Phi in U = kappa^perp-type row space; minimal supports of vectors in U are the circuits of the matroid
    dual to <kappa>, i.e. supports of size at most r+1 avoiding ... (to be worked out).
(c) Rank bound for each row a_i of A: B S(a_i) C^T = E_ii, so nu(F(Z)[supp a_i]) >= 1, and for sums of rows
    nu(F(Z)[supp(sum_{i in I} a_i)]) >= |I| for every I (Hall-type condition on the row supports).

## Plan (rounds 919-927)
1. (919) Literature: rank = term rank for forest patterns (classical; find a citable source); Strassen's free tensors
   (linear supports are free, so free-tensor results apply to the whole class, not only the acyclic case; they are
   asymptotic, hence closed, so F116 applies) recorded.
2. (919) Test a concrete conjecture on the acyclic hard cases (r917 generator): some group in supp kappa that has a cell at
   a leaf of F(Z) is deletable (Q(T_{Z-G}) = r, checked over F2). If true in the data, it suggests an induction on leaves.
3. (920-923) Prove the leaf statement: a cell at a leaf value is the only cell with that value; use (a) with Phi supported
   on the groups of a leaf path to force a zero column of A after a change of (B, C), via R150 (dependence of the M_p).
4. (924-926) Write up, test the written proof at pattern level, independent review.
5. (927) Budget end: proof in review, or record in FAILED_APPROACHES with the best partial result.

## Round 919: leaf test (plan step 2)
experiments/s22/r919_leaf.py (seed 9190, 420 s; acyclic hard codimension-one cases from the r917 generator, F2), output
r919_leaf.txt: 1220 cases; some deletable group in all 1220; a deletable group in supp kappa in 1214 (6 without);
a deletable group in supp kappa with a cell at a leaf value in 662 only (558 without). The leaf conjecture is FALSE.
The three printed failures have the deletable group's cells at internal values (both values shared).
Follow-up r919_inner.py (seed 9191, 240 s), output r919_inner.txt: 621 cases; an 'inner' group (no cell at a leaf value) in
supp kappa exists in 358, and then one is deletable in 351 (7 failures), all of them deletable in 316 (42 not). So
neither 'leaf' nor 'inner' identifies the deletable group; the deletable group is not a function of the forest position
alone. Recorded as F118.
Note on the data: most generated hard cases have groups with one cell, so 'cell at a leaf' is common; a two-cell-group
restricted rerun is needed before drawing structural conclusions for the two-cell case.
Next (920): instead of guessing the group from the forest, use consequence (a) of the setting: for Phi in U, the number
of nonzero t_i(Phi) is at most the matching number of F(Z)[supp Phi]; compute, on the failures, the minimal supports of
vectors in U and compare with the deletable groups (which groups are forced into every such support).

## Round 920: two cells per group (self-critique of 919)
experiments/s22/r920_twocell.py on the d = 5 census (orbits 0-2 reached in 228 s; acyclic, tight, connected, linear, no
PIM), output r920_twocell.txt: 792 supports, all with nu_ind = 4; the F2 restriction to <4> found by the SAT model has a
zero A-column in 757 (Lemma K directly), and is hard (no zero A-column) in 35. In all 35 hard cases some group is deletable,
and one inside supp kappa. Distribution (|supp kappa|, number of deletable groups): (2,2) 8, (2,3) 3, (2,5) 5, (3,2) 6,
(3,3) 3, (3,5) 5, (4,2) 3, (4,3) 1, (4,5) 1. So in the two-cell case the 'deletable group outside supp kappa only' failures
of the general generator did not occur in this sample, and often every group is deletable.
An earlier attempt also checked Q = d over F2 by an UNSAT call, which did not finish in 420 s; that check is redundant
(Lemma F) and was removed.
Next (921): the minimal-support analysis of U on these 35 cases plus the 6 general failures of round 919.

## Round 921: algebra on the two-cell hard cases
Data: experiments/s22/r921_dump.py stored 36 two-cell acyclic hard cases (d = 5, r = 4, F2) in
experiments/s22/r921_cases.pkl (H, dims, A, B, C, kappa, deletable groups). Features: r921_feat.py, output r921_feat.txt.
- All 36 cases have exactly one nonzero off-diagonal part shared by the M_p with kappa_p = 1 (R151's normal form, F2), and
  the forest rank bound rank(sum_{p in S} M_p) <= nu(F[S]) holds for every set S of groups (sanity check of the basic fact).
- Per-group features do not separate deletable from non-deletable groups: for kappa_p = 1, M_p is never diagonal (70
  deletable, 28 not); rank M_p = 1 gives 25 deletable vs 7 not, rank 2 gives 45 vs 21; for kappa_p = 0 (M_p diagonal) 42
  deletable vs 40 not.
Attempted argument: for p, q in supp kappa, M_p - M_q = D_p - D_q is diagonal, so B(S_p - S_q)C^T is diagonal, and its rank is
at most nu of the forest on the cells of p and q (at most 4). This gives combinatorial restrictions on the D_p but no zero
A-column: a deletion needs a change of (B, C) (R150), and the rank bound alone does not produce one. No candidate lemma yet.
Remaining budget: rounds 922-927. Next idea (922): leaf-cell freedom. If a cell x = (p, v, u) is the only cell with value v,
the column B e_v enters the restriction only through the term A e_p (x) B e_v (x) C e_u, so B e_v can be changed along a
one-parameter family without affecting other cells; combine with the R151 normal form to try to move the off-diagonal L
into a single group (making the other M_p diagonal, Lemma K' then applies). Test on r921_cases.pkl: for each hard case, is
there a leaf value whose column change (over F2: any new column) makes the restriction have a zero A-column after
re-solving A? (Cheap: fix B, C except one column, solve for A by linear algebra.)

## Round 922: leaf-cell column freedom (test)
experiments/s22/r922_leafcol.py, output r922_leafcol.txt: for each of the 36 stored two-cell acyclic hard cases and each
leaf value (6 or 8 per case), the B- or C-column of that value was replaced by every vector of F2^4 and A re-solved by linear
algebra (zero column q possible iff every E_ii lies in span{M'_p : p != q}). Only 6 of 36 cases become non-hard by a single
leaf-column change (in each, one leaf works, and the groups made deletable are truly deletable); 30 of 36 do not. So
single leaf-column moves do not explain Lemma K in the acyclic case; deletions need simultaneous changes of several columns.
The F2 SAT model (r698_pure.model) has no field parameter, so the F3 check (self-critique (2) of 921) was skipped.
Status after 5 of 10 rounds: no candidate lemma. Rounds 923-924: last attempt (two-column moves along a forest path from a
leaf: change the columns of the values on a path in the forest, which by acyclicity affect only the cells on that path);
round 925: if no lemma, F119 and a conditional statement (e.g. Lemma K for acyclic supports assuming the hard case has a
path whose column changes make the restriction non-hard).

## Round 923: multi-column moves (SAT, B and C free only on chosen columns, A free, one A-column forced zero)
On the 36 stored two-cell acyclic hard cases (F2, d = 5, r = 4):
- r923_groupmove.py (free the columns of the values of the cells of one group q): deleting q itself works in 3/36; deleting
  some group works for some q in 23/36 (r923_groupmove.txt).
- r923_v1.py: V1 (columns of all cells of the groups in supp kappa) gives a deletion in 35/36; V2 (one group q and the cells
  sharing a value with it, i.e. radius 1 in the cell graph) gives a deletion for some q in 34/36; every case is covered by V1
  or V2 (failures: case 10 for V1, cases 17 and 32 for V2) (r923_v1.txt).
- r923_v3.py: radius 2 around one group gives a deletion in 36/36 (r923_v3.txt). At d = 5 radius 2 covers a large part of
  the support, so this is weak evidence for locality.
Candidate (not proved, F2 data only): LOCAL EXCHANGE. In an acyclic hard case some deletion is reachable by changing (B, C)
only on the columns of values within bounded distance of one group in the cell graph. If a radius bound independent of d
held, a proof could proceed by induction along the forest (changes on a subtree do not affect cells outside it, by
acyclicity). Test needed at d = 6-7 where radius 1-2 is a small part of the support.

## Round 924: local exchange at d = 6
r924_gen6.py (seed 9240, 335 s): 2927 random two-cell supports tried, 202 acyclic tight without PIM with nu_ind = 5, of which
the F2 restriction to <5> has a zero A-column in 174 and is hard in 28 (stored in r924_cases6.pkl).
r924_moves6b.py (Glucose with a conflict budget of 30000 per call; 319 calls hit the budget and count as 'no'):
supp-kappa columns (V1) give a deletion in 24/28, radius 1 in 24/28, radius 2 in 25/28. Mean fraction of B/C columns
freed: V1 0.536, radius 1 0.518, radius 2 0.667. So at d = 6 the neighbourhoods are still about half of the support, and
'locality' cannot be tested at accessible sizes; the failures may be budget artefacts. The local-exchange candidate is not
supported as a bounded-radius statement. (An earlier unbudgeted run, r924_moves6.py, stalled on one case.)

## Auditor revision (2026-12-05, recurring audit session, run 37)

Second AI audit (same model family as the author, not an independent human review): no gap found in the statements
of this file (basic fact, consequences (a) and (c), the quotations of R150 and R151). Record:
audits/AUDIT_LEMMA_K_ACYCLIC_CLAUDE.md. Nothing in the original text was changed. Two remarks:

1. Round 921: "M_p - M_q = D_p - D_q is diagonal for p, q in supp kappa" holds when kappa_p = kappa_q (always over
   F_2); over a general field the diagonal combination is M_p / kappa_p - M_q / kappa_q.
2. Since every value lies in at most two cells, the (b, c)-graph has maximum degree two, so an acyclic F(Z) is a
   disjoint union of paths. For supports with two cells in every group this makes the matching bound of
   consequence (a) automatic; see the Auditor revision of proofs/LEMMA_K_GADGET_CLAUDE.md, remark 2.

The data of rounds 919 to 924 were not reproduced (the scripts need a SAT solver that the audit sandbox lacks).
