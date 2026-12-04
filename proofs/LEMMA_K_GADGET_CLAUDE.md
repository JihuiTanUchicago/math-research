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
