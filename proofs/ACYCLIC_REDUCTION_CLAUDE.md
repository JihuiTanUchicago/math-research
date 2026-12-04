# R218: NP-hardness of order-3 subrank needs Lemma K only for acyclic supports (round 925)

## Statement
Let F be a field. Call a support Z (cells in V1 x V2 x V3, every value in at most two cells, linear) *acyclic* if its
(b, c)-graph (vertices: the values of coordinates 2 and 3; one edge per cell joining its second and third value) is a forest.
(i) Computing nu_ind is NP-hard on tight acyclic supports of degree two.
(ii) If Lemma K holds over F on tight acyclic supports of degree two (Q(T_Z) < d implies Q(T_{Z-G}) = Q(T_Z) for some
first-coordinate group G), then Q_F(T_Z) = nu_ind(Z) on all such supports, and computing the subrank of order-3 tensors over
F is NP-hard.

## Proof
(i) Take the construction of Appendix A of papers/subrank_complexity.tex (Theorem r136): cycles C_x for the variables,
clause vertices, cell graph G(phi), and a proper 3-edge-colouring in which the clause edge to the attachment of the i-th
literal has colour i and both cycle edges at that attachment avoid i; coordinate f of a cell is its edge of colour f (or a
private value). Choose the colouring of each variable cycle so that every segment of the cycle between consecutive
attachments (the edges from one attachment to the next, both end edges included) contains an edge of colour 1. This is
possible: the end edges of a segment have prescribed colours a, b, and the segment has d >= 3 edges (d = 4 when k_x = 1); if
1 is in {a, b} nothing is needed; otherwise colour one interior edge 1 (allowed since a, b != 1) and complete greedily
(three colours, consecutive edges distinct, at most two forbidden colours for each edge, the last interior edge avoiding
its predecessor and b). The proof of Lemma A1 is otherwise unchanged.
The (b, c)-graph of Z(phi) is the subgraph of colours 2 and 3 of the cell graph, read as a graph on the edges: two cells are
joined in it through a shared second or third value, i.e. through an edge of colour 2 or 3 of G(phi). So a cycle in the
(b, c)-graph is a cycle of G(phi) all of whose edges have colours 2 or 3. Such a cycle cannot use a clause vertex: at a
clause vertex c its colour-2 and colour-3 edges go to the attachments a_2, a_3 of its second and third literals; at a_2
the two cycle edges have colours 1 and 3 (they avoid 2), so the cycle continues along the colour-3 cycle edge into a segment
of C_x adjacent to a_2, and it must stay in colours {2, 3} along that segment; the segment contains a colour-1 edge, and
the walk cannot leave the cycle C_x before reaching the next attachment (non-attachment cycle vertices have degree 2 in
G(phi) plus a private value), so it reaches the colour-1 edge and stops: the colour-{2,3} component of a_2 is a path.
Likewise no cycle lies inside one C_x, since C_x contains colour-1 edges. Hence the (b, c)-graph is a forest. Tightness
(Lemma A2) and the value of nu_ind (Lemmas A3 onward) depend only on the cell graph and the edge labels, not on which colour
an edge has, so Theorem r136 holds for the acyclic supports Z(phi).
(ii) Deleting a first-coordinate group deletes cells, i.e. edges of the forest, so Z - G is again acyclic, tight, linear and
of degree two. Induct on d as in Theorem condK: if Q(T_Z) = d, Lemma F gives nu_ind(Z) = d; otherwise delete G as in
Lemma K and use nu_ind(Z) >= nu_ind(Z - G) and Q(T_Z) = Q(T_{Z-G}) = nu_ind(Z - G) <= nu_ind(Z) <= Q(T_Z). With (i) and
R136's polynomial reduction, deciding Q(T) >= q is NP-hard over F.

## Checks
experiments/s22/r925_acycgadget.py builds Z(phi) for random 3-CNF formulas (3-6 variables, 1-4 clauses) with the modified
colouring: 400 instances (seed 9250) and 3000 instances (seed 9252): all of degree two and linear, all with an acyclic
(b, c)-graph; the first 60 of each run tight (exact rational test). With the colouring that avoids colour 1 in segments
whenever possible (/tmp variant, seed 9251): 215 of 400 instances have a cycle in the (b, c)-graph, so the choice matters.

## Status and significance
PENDING AUDIT; independent review requested before use. It reduces the open part of the order-3 NP-hardness route (C642 =
Lemma F + Lemma K) to Lemma K on acyclic supports, the class where all minors of the slice pencil are monomials (forest
rank = term rank) and which contains almost all hard cases found (item 18 data). Literature: no result on this reduction
(internal to the archive's route; searches of rounds 911-913, 918).
