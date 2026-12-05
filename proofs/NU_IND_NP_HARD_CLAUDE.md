# The induced matching number of degree-2 tight supports is NP-hard (R136): self-contained proof for audit

Status: PENDING AUDIT. Round 830 (queue item 6 of RESEARCH_PROTOCOL.md). Standalone version of the round-644 argument
(proofs/SLICE_STRENGTH_FQ_CLAUDE.md, "Round 644"), with the edge colouring and the tightness proved instead of found by

> **Audit status (round 839).** Re-derived in full (rounds 830-831): Lemma 0, the colouring existence (Lemma 1, greedy),
> tightness (Lemma 2, explicit labels), both directions of the theorem; Lemmas 1-2 machine-checked on 500 random
> formulas. No gap found. Ready for independent audit.
computer. Nothing below depends on other results of this repository.

## 0. Definitions

A support is a finite set Z of cells (a_1, a_2, a_3) in V_1 x V_2 x V_3. Z has degree 2 if every value of every
coordinate occurs in at most two cells, and is linear if two cells agree in at most one coordinate. Z is tight
(Strassen) if there are injective maps u_f : V_f -> Z with u_1(a_1) + u_2(a_2) + u_3(a_3) = 0 for every cell.
An induced matching is a set S of cells, pairwise distinct in every coordinate, such that no cell outside S lies in
S_1 x S_2 x S_3 (S_f the set of f-th coordinates of S). nu_ind(Z) is the largest size of an induced matching.

The cell graph Gamma(Z) joins two cells sharing a value; for a linear degree-2 support its edges are coloured by the
coordinate of the shared value, the colouring is proper (a cell meets at most one edge of each colour) and Gamma has
maximum degree 3. A value lying in one cell only is private.

**Lemma 0.** For a linear degree-2 support, S is an induced matching iff S is an independent set of Gamma(Z) and no
cell y outside S has three neighbours, all in S.
*Proof.* Pairwise distinct coordinates means no two cells of S share a value: independence. A cell y outside S lies
in S_1 x S_2 x S_3 iff each of its three values is a value of some cell of S, i.e. is shared with a cell of S; a private
value is never shared, so y needs three shared values (degree 3 in Gamma) and, as each value lies in at most two cells,
the three cells sharing them with y are its three neighbours, all in S. QED

## 1. The construction

Input: a 3-CNF formula phi whose clauses each have three distinct variables (3-SAT in this form is NP-complete).
Delete variables that do not occur. For a variable x with k_x >= 1 occurrences number them j = 0, ..., k_x - 1.

Graph G(phi). For each x a cycle C_x with vertices v_0, ..., v_{L-1}, L = 4 k_x, edges e_i = v_i v_{i+1} (indices mod
L). Occurrence j of x is attached at position p_j = 4j + 1 if the literal is positive and 4j if negative. For each
clause c a vertex c joined to the attachment vertices of its three literals. Each attachment vertex serves exactly one
clause; the three attachments of a clause lie on three different cycles (distinct variables). So G(phi) is simple,
cycle vertices have degree 2 except attachments (degree 3), clause vertices have degree 3.

Distances. Consecutive attachment positions on C_x differ by 4 + epsilon' - epsilon with epsilon, epsilon' in {0, 1},
also across the wrap-around (4 k_x - p_{k-1} + p_0); so any two attachments on one cycle are at cycle distance >= 3
(for k_x = 1 there is one attachment).

Colouring. Give the edge from clause c to the attachment of its i-th literal colour i (i = 1, 2, 3). Colour the cycle
edges with {1, 2, 3} so that the colouring is proper and at the attachment of an i-th literal both cycle edges avoid
colour i.

**Lemma 1.** Such a colouring of each cycle exists (and is found greedily in linear time).
*Proof.* At each attachment p with prescribed colour r choose the ordered pair (colour of e_{p-1}, colour of e_p) as the
two colours different from r, in either order. Between consecutive attachments p < p' the edges e_p, ..., e_{p'-1}
form a path of d = p' - p >= 3 edges whose first and last colours are now fixed (if k_x = 1, the path e_p, ..., e_{p-1}
around the cycle has d = 4 edges). A path of d >= 3 edges with prescribed first colour a and last colour b has a proper
3-colouring: for d = 3 take a middle colour outside {a, b}; for d >= 4 colour greedily, choosing the (d-1)-th colour
outside {colour d-2, b}. Gluing the paths gives a proper colouring with the required pairs at the attachments. QED

The whole edge colouring of G(phi) is proper: at an attachment of an i-th literal the cycle edges have the two colours
other than i and the clause edge has colour i; a clause vertex has colours 1, 2, 3; other cycle vertices have two
different colours.

Support Z(phi). One cell per vertex of G(phi). Coordinate f of a cell is the edge of colour f at that vertex if there
is one, otherwise a private value of the cell. Then two cells share a value exactly when they are joined by an edge,
in the coordinate of its colour. Z(phi) is linear (G(phi) is simple) and of degree 2 (an edge has two ends); its cell
graph is G(phi) with this colouring. Put t(phi) = sum_x 2 k_x. Size: 4 * (number of literal occurrences) + (number of
clauses) cells, polynomial.

## 2. Tightness

**Lemma 2.** Z(phi) is tight.
*Proof.* We need labels (one integer per value, injective in each coordinate) with zero sum on every cell. Use one
variable x_e per cycle edge e and fix, for each clause c with attachments a_1, a_2, a_3 (cycle edges g_i, h_i at a_i),
the edge g_1 as dependent: x_{g_1} := -(x_{h_1} + x_{g_2} + x_{h_2} + x_{g_3} + x_{h_3}). The edges g_i, h_i (i = 1, 2, 3)
are six distinct edges, and edges at different attachments are distinct (attachments are at distance >= 3), so the
dependent variables are well defined and all other cycle-edge variables are free. Labels:
- cycle edge e: x_e;
- clause edge c a_i: y_{c,i} = -(x_{g_i} + x_{h_i}); then y_{c,1} = x_{g_2} + x_{h_2} + x_{g_3} + x_{h_3};
- private value of a cell v with cycle edges g, h: -(x_g + x_h) (cells with a private value are exactly the
  non-attachment cycle cells; clause and attachment cells have none).
Cell equations: a non-attachment cycle cell: x_g + x_h + (-(x_g + x_h)) = 0; an attachment: x_{g_i} + x_{h_i} + y_{c,i}
= 0; a clause cell: y_{c,1} + y_{c,2} + y_{c,3} = 0 by the choice of x_{g_1}. As linear forms in the free variables the
labels are: (i) a single free variable, coefficient +1; (ii) x_{g_1}: five free variables, all -1; (iii) y_{c,2},
y_{c,3}: two free variables, -1 (their edges are not dependent edges, since those lie at first attachments);
(iv) y_{c,1}: four free variables, +1; (v) a private label -(x_g + x_h) with g, h free: two free variables, -1;
(vi) a private label of the cycle neighbour v of a_1 along g_1 (v is not an attachment): -(x_{g_1} + x_h) =
x_{h_1} + x_{g_2} + x_{h_2} + x_{g_3} + x_{h_3} - x_h with h different from these five edges: six variables, mixed signs.
Two labels of different types are different forms (number of terms or signs differ). Within a type: (i) distinct
edges; (ii), (iv), (vi) different clauses or vertices involve different edge sets; (iii) and (v) are -(x_g + x_h) for
the two cycle edges at an attachment or at a non-attachment vertex, and two distinct edges of a cycle of length >= 4
meet in at most one vertex, so the pair determines the vertex. Hence all labels of all values are pairwise distinct
linear forms; a generic rational point of the free variables makes all of them pairwise distinct numbers, and scaling
gives integers. In particular the labels are injective in each coordinate. QED

## 3. The value of nu_ind

**Theorem (R136).** nu_ind(Z(phi)) <= t(phi), with equality iff phi is satisfiable. Hence deciding nu_ind(Z) >= t for
linear tight degree-2 supports is NP-complete (membership: an induced matching is a certificate, checked by Lemma 0).

*Satisfiable => nu_ind >= t.* Let alpha satisfy phi. On C_x take the even positions if alpha(x) is true and the odd
positions otherwise; S is the union over x (no clause cells). |S| = sum_x 2 k_x = t. S is independent (alternate
vertices of even cycles; different cycles are not adjacent). An attachment of a positive literal sits at an odd
position, of a negative literal at an even position, so an attachment is in S iff its literal is false. Degree-3
cells outside S: a clause cell c has a true literal, whose attachment is outside S, so not all neighbours of c are in
S; an attachment outside S has its clause cell (outside S) as a neighbour. By Lemma 0, S is an induced matching.

*Upper bound.* Let S be an induced matching (Lemma 0 form). For a cycle C_x put s_x = |S cap C_x| and
d_x = 2 k_x - s_x; independence on a cycle of length 4 k_x gives s_x <= 2 k_x, so d_x >= 0. Let m_S be the number of clause
cells in S.
Claim: the number of attachments of C_x that are outside S and have a cycle neighbour outside S is at most 2 d_x.
If s_x = 0, all of C_x is outside and the number is at most k_x <= 2 d_x = 4 k_x. If s_x >= 1, the vertices of C_x outside
S form s_x runs (maximal arcs between consecutive vertices of S), of lengths g_1, ..., g_{s_x} >= 1 (independence), with
sum g_i = 4 k_x - s_x, so sum (g_i - 1) = 4 k_x - 2 s_x = 2 d_x. A vertex outside S has a cycle neighbour outside S iff
its run has length >= 2. A run of length g contains at most ceil(g/3) attachments (pairwise cycle distance >= 3), and
ceil(g/3) <= g - 1 for g >= 2. Summing over runs of length >= 2 gives the claim.
If a clause cell c is in S, its three attachments are outside S (independence), each has c in S as a neighbour and is
not surrounded (Lemma 0), so each has a cycle neighbour outside S. Different clause cells have different attachments.
So 3 m_S <= sum_x 2 d_x, and

    |S| = sum_x s_x + m_S <= sum_x (2 k_x - d_x) + (2/3) sum_x d_x = t - (1/3) sum_x d_x <= t.

*nu_ind = t => satisfiable.* If |S| = t, then sum d_x = 0 and m_S = 0: every cycle has s_x = 2 k_x, so S cap C_x is one
of the two alternating classes (an independent set of size L/2 in an even cycle of length L), and no clause cell is in
S. Define alpha(x) = true iff S cap C_x is the even class. As above, an attachment is in S iff its literal is false under
alpha. A clause cell c is outside S and not surrounded (Lemma 0), so some attachment of c is outside S: that literal is
true. So alpha satisfies phi. QED

## 4. What could go wrong (for the auditor)

- Lemma 0 uses linearity and degree <= 2 per value; both hold by construction.
- Lemma 1: the case analysis on path lengths (d >= 3) is what makes the attachment spacing 4j / 4j + 1 necessary.
- Lemma 2: the distinctness of label forms; types (iii) and (v) both are "minus the sum of the two cycle edges at a
  vertex" and are separated only because the vertex is an attachment in (iii) and not in (v), and because the pair of
  edges determines the vertex (cycle length 4 k_x >= 4).
- Upper bound: the inequality ceil(g/3) <= g - 1 needs g >= 2, which is exactly the "has a cycle neighbour outside S"
  condition; the s_x = 0 case is separate.
- The theorem is about nu_ind of the support; the link to subrank is R201 (conditional on (H_F)) and the unconditional
  lower bound Q(T_Z) >= nu_ind(Z) over every field.
- Machine check of Lemmas 1 and 2 (round 831, experiments/s22/r831_labels.py): 500 random formulas; the greedy colouring
  of Lemma 1 is proper and meets the prescribed free colours in all 500; the Lemma 2 labels (random integers up to 10^12
  for the free variables) give zero cell sums and injective labels in each coordinate in all 500, and every value lies
  in at most two cells.
- Context: for graphs, the maximum induced matching problem is NP-complete (Stockmeyer-Vazirani 1982; Cameron 1989,
  bipartite graphs; Lozin, bipartite graphs of maximum degree 3). The notion here is the induced matching of a 3-partite
  3-uniform hypergraph (the support), which is the combinatorial lower bound for subrank; the reduction above is
  self-contained and does not use the graph results.
- Checks (not used): experiments/s22/r644_sat.py: 80 random formulas, nu_ind (ILP) = t iff satisfiable, nu_ind <= t,
  all supports tight by an LP test.

## Auditor revision (2026-12-05, second AI audit, run 33)

No statement was changed. Second AI audit: no gap found; record and tests in
audits/AUDIT_NU_IND_NP_HARD_CLAUDE.md (script audits/scripts/audit_nu_ind.py).

Auditor remark on Lemma 2. The proof uses three facts that are not written out; each follows from "two attachments of
one cycle are at cycle distance >= 3":
1. the dependent edge g_1(c) of a clause does not occur in the defining formula of the dependent edge of another
   clause (edges at different attachments are different), so every dependent variable is a form in free variables;
2. in type (vi) the edge h is free: its two ends are at cycle distance 1 and 2 from a_1, so neither is an attachment;
3. a non-attachment cell never has two dependent edges (it would be adjacent to two attachments, which would be at
   distance 2), so types (v) and (vi) are all the private labels.

Auditor remark on Lemma 0. The three cells sharing the three values of y are pairwise different because Z is linear.

Cosmetic: in the header, the "Audit status" block quote splits the sentence "... proved instead of found by computer."
