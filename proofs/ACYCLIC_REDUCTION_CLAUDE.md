# R218: NP-hardness of order-3 subrank needs Lemma K only for acyclic supports (round 925)

## Statement
Let F be a field. Call a support Z (cells in V1 x V2 x V3, every value in at most two cells, linear) *acyclic* if its
(b, c)-graph (vertices: the values of coordinates 2 and 3; one edge per cell joining its second and third value) is a forest.
(i) Computing nu_ind is NP-hard on tight acyclic supports of degree two.
(ii) If Lemma K holds over F on tight acyclic supports of degree two (Q(T_Z) < d implies Q(T_{Z-G}) = Q(T_Z) for some
first-coordinate group G), then Q_F(T_Z) = nu_ind(Z) on all such supports, and computing the subrank of order-3 tensors over
F is NP-hard.

## Proof (revised round 926 after proofs/REVIEW_R218_AGENT.md)
(i) Take the construction of Appendix A of papers/subrank_complexity.tex (Theorem r136): cycles C_x of length 4k_x for the
variables, clause vertices, cell graph G(phi), and a proper 3-edge-colouring in which the clause edge to the attachment of
the i-th literal has colour i and both cycle edges at that attachment avoid i; coordinate f of a cell is its edge of colour
f (or a private value).
*Modified colouring (C2).* A segment of C_x is the set of edges from one attachment to the next (end edges included); it
has 3, 4 or 5 edges (k_x = 1: the whole 4-cycle, both end edges at the same attachment). The end edges have the colours
fixed at the attachments. If colour 1 is not an end colour, colour the *first* interior edge 1 (allowed: the first end edge
is 2 or 3) and colour the remaining interior edges greedily (each has at most two forbidden colours: its predecessor, and b
for the last one). For a segment with exactly 3 edges this colours the middle edge 1 (end colours in {2, 3}, equal or not).
For k_x = 1 with prescribed colour 1 at the attachment, the end edges are 2 and 3; colour the second edge 1 and the third
the colour not in {1, b}; with prescribed colour 2 or 3, colour 1 is already an end colour. The rest of Lemma A1 is unchanged.
*Cycles of the (b,c)-graph (C1).* Its vertices are the second- and third-coordinate values, its edges the cells. Private
values have degree one (leaves). A value of colour f in {2, 3} is an edge of G(phi), shared by its two end cells. So a cycle
of the (b,c)-graph is a closed sequence of cells in which consecutive cells share a value of colour 2 or 3, i.e. a cycle of
G(phi) whose edges all have colours 2 or 3 (linearity excludes 2-cycles). In the colour-{2,3} subgraph H of G(phi) every
vertex has degree at most 2, so it suffices to show that every component of H is a path.
*Components of H (C3).* A segment contains a colour-1 edge, so a walk in H along a segment stops before crossing it.
Non-attachment cycle vertices have no edge outside C_x, so a walk in H that enters a segment stays in it until it stops.
At the attachment a_1 of a first literal the two cycle edges have colours 2 and 3 and the clause edge colour 1: the walks
in both directions along C_x stop inside the adjacent segments (for k_x = 1 both run into the same segment and stop at its
colour-1 edge, so they do not meet). At the attachment a_2 of a second literal the cycle edges have colours 1 and 3: the H-walk
uses the colour-3 cycle edge (and stops in that segment) and the colour-2 clause edge to the clause vertex c; at c the H-edges
are the colour-2 edge to a_2 and the colour-3 edge to a_3; at a_3 the cycle edges have colours 1 and 2, and the H-walk
continues along the colour-2 cycle edge and stops in that segment. A walk entering an attachment from a segment is one of
these walks read backwards. Hence every component of H through a clause vertex is a path a_2-side segment piece, a_2, c,
a_3, a_3-side segment piece; components inside one C_x are paths because C_x contains colour-1 edges. So the (b,c)-graph is
a forest.
*Independence of the colouring (C5).* Lemma A2 labels each cycle edge by a variable x_e and each clause edge and private
value by a linear form in these; the labels and the vanishing of every cell sum use only which edges meet which vertex,
not their colours, so Z(phi) is tight for every admissible colouring. The proof that nu_ind(Z(phi)) = t(phi) iff phi is
satisfiable uses the characterisation of induced matchings of linear degree-two supports in terms of the cell graph
(independent sets in which no outside cell has all its three values shared) and the attachment positions, again not the
colours. So Theorem r136 holds for the acyclic supports Z(phi).
(ii) Deleting a first-coordinate group deletes cells, i.e. edges of the forest, so Z - G is acyclic, tight, linear and of
degree two (also for one-cell groups). Induct on d as in Theorem condK: if Q(T_Z) = d, Lemma F gives nu_ind(Z) = d;
otherwise delete G as in Lemma K and use nu_ind(Z) >= nu_ind(Z - G), Q(T_Z) = Q(T_{Z-G}) = nu_ind(Z - G) <= nu_ind(Z) <=
Q(T_Z). With (i) and R136's polynomial reduction, deciding Q(T) >= q is NP-hard over F.
*Dependence (C4).* (ii) uses Lemma F for all tight degree-two supports (Theorem lemmaF, Appendix B; reviewed, PENDING
AUDIT), so R218 inherits its status.

## Checks
experiments/s22/r925_acycgadget.py builds Z(phi) for random 3-CNF formulas (3-6 variables, 1-4 clauses) with the modified
colouring: 400 instances (seed 9250) and 3000 instances (seed 9252): all of degree two and linear, all with an acyclic
(b, c)-graph; the first 60 of each run tight (exact rational test). The independent reviewer (proofs/REVIEW_R218_AGENT.md, scripts in experiments/s22/review925_r218/) enumerated all
admissible modified colourings: 27,312 instances, none cyclic; without the colour-1 requirement 64 of 450 instances had a
cycle, so the requirement is needed (C6: the earlier unarchived variant count is dropped).

## Status and significance
PENDING AUDIT; independent review requested before use. It reduces the open part of the order-3 NP-hardness route (C642 =
Lemma F + Lemma K) to Lemma K on acyclic supports. Remark (not used by R218): on this class every square submatrix of the
slice pencil whose pattern has a perfect matching has exactly one (forests have at most one perfect matching), so its
determinant is a monomial (C7) and which contains almost all hard cases found (item 18 data). Literature: no result on this reduction
(internal to the archive's route; searches of rounds 911-913, 918).

## Auditor revision (2026-12-05, audit run 38)

Second AI audit (audits/AUDIT_ACYCLIC_REDUCTION_CLAUDE.md): no gap found; (ii) remains conditional on Lemma K and on
Lemma F (not yet audited by the audit session). Nothing above was changed. Remarks:
1. (C3) uses only that every segment contains a colour-1 edge, not where it is; so every admissible colouring with
   this property gives a forest. Independent enumeration (audits/scripts/audit_acyclic_cover.py, mode all): 262,864
   such colourings of 40 small formulas, none cyclic; among all 489,784 admissible colourings 52,424 are cyclic.
2. In the last sentence of "Status and significance", "and which contains almost all hard cases found" refers to
   the class of acyclic supports.
3. The registry row R218 still quotes "215/400 cyclic", a count this file dropped in (C6).

## Auditor note (2026-12-19, audit run 299, pass 2)

Second AI audit, pass 2 (audits/AUDIT_ACYCLIC_REDUCTION_CLAUDE.md): no gap found, no new finding; (ii) remains
conditional on Lemma K (open) and on Lemma F. Nothing above was changed. The item left by pass 1 is closed: the
unsatisfiable direction of (i) was tested on the acyclic supports themselves ((C2) colouring), with nu_ind decided
from the definition of an induced matching (no use of Lemma A0): for the unsatisfiable 8-clause formula on three
variables (104 cells, t = 48) nu_ind = 47; for its subformulas with one clause removed (91 cells, t = 42)
nu_ind = 42 (audits/scripts/audit_acyclic_pass2_unsat.py; scope and outputs in the audit file).

