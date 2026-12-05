# Item 19: Lemma K on the gadget class of R218 (started round 926)

## The class
Z(phi) for a 3-CNF formula phi with three distinct variables per clause, recoloured as in R218 (Proposition prop:acyclic):
- cells = vertices of the cell graph G(phi): 4k_x cycle vertices per variable x and one vertex per clause;
- coordinate f of a cell = its colour-f edge, or a private value if it has none;
- first-coordinate groups = colour-1 edges (two cells: a cycle edge of colour 1 joins two cycle vertices; a clause edge of
  colour 1 joins a clause vertex to the attachment of its first literal) and private first values (one-cell groups: cycle
  vertices without a colour-1 edge);
- every cell has degree 2 (non-attachment cycle vertices) or 3 (attachments, clause vertices) in G(phi).
For Lemma K we need: if Q(T_Z) < d for some Z obtained from Z(phi) by deleting groups (the induction deletes groups), some
further group deletion keeps Q. So the class to handle is 'Z(phi) minus some first-coordinate groups', still acyclic.

## Plan
1. (927) Small instances: F2 restrictions of size nu_ind and nu_ind + 1 with conflict budgets; how many groups, how many
   one-cell groups, whether Q = nu_ind at all (C642 on the class), and which groups are deletable.
2. (928-930) Look for a local statement: one-cell groups (private first value) are the natural candidates for deletion; if a
   one-cell group's cell x has its other two values shared, x is a single cell e_g (x) b (x) c; test whether deleting a
   one-cell group never lowers Q when Q < d.
3. (931-935) Prove what the data suggest, or record failure.

## Round 927: first data and a structural observation
experiments/s22/r927_gadgetK.py (seed 9270, 400 s, Glucose conflict budget 200000), output r927_gadgetK.txt: 6 gadgets with
3 variables (13 cells: 7 groups, 1 one-cell group, nu = 6; 26 cells: 14-16 groups, 2-6 one-cell groups, nu = 12). The check
Q >= nu + 1 over F2 hit the budget on all 6: exact F2 subrank is out of reach of plain SAT even on the smallest gadgets.
Observations:
- Lemma K is nontrivial only where Q > nu_ind: if Q(T_Z) = nu_ind(Z) < d, deleting a group not used by a maximum induced
  matching keeps both values. So on the gadget class Lemma K (with Lemma F) is equivalent to C642 itself on the class.
- For the 13-cell gadgets d - nu = 1, so Q = nu already follows from Lemma F (no PIM implies Q < d, and Q >= nu). In general a
  group has at most two cells, so d >= cells/2 = t(phi) + m/2 for m clauses, while nu <= t(phi): d - nu >= m/2, and Lemma F
  alone cannot certify Q = nu on gadgets with two or more clauses. (A gadget with d = t(phi) would make Lemma F alone give
  NP-hardness, but such gadgets cannot exist unless P = NP, since PIM is 2-SAT, R146 and F-entry of rounds 675-682.)
- Next (928): the deficiency form R147 (nu >= d - k iff removing some k groups leaves a PIM) suggests the right local target:
  show Q >= d - k implies that some k groups can be removed leaving a full tensor (a 'Lemma K for k deletions at once'),
  on the gadget class; test whether the k removable groups can be taken among the one-cell groups and the clause-edge groups.
