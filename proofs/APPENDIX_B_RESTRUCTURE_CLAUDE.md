# Appendix B restructure (item 15, from round 895)

Round 895: Section B.0 'Definitions and the rule' added to both papers (owner, child, sibling, leaf, owner graph and
owner cycles, i-cell/j-cell/non-j-cell, typed and exceptional walks, orientation and covering, structural killer,
safe cell, the rule (R1)-(R3)); the two duplicate rule statements in the assembly replaced by references to (R1)-(R3).

## Toggling lemma: draft and difficulty (for round 896)
Statement to prove: if p in P is off the owner cycles and C is a cycle of H_c' through p's edge (b_x, b_y), then C
consists of p and at most one further group, which is o_p, and then o_p is of type c (dually in H_b').
Caution found while drafting: for a free type-c group g the two b-vectors agree outside i_g and AT LEAST one contains
i_g ((D) at i_g); both may contain it. So supports do not 'toggle'; the argument must use instead:
(1) a typed group g != o_p on C contributes i_g to the support of at least one of its two values;
(2) along a stretch of free type-c groups, a value's support is contained in the start support plus the indices of
    the groups passed (propagation), and an index i_g, once present at a value, persists along the stretch except
    across g itself;
(3) at a value of a rank-2 group r on C the support lies in Pi_r = {i_r, j_r}; so an index i_g can be present there
    only if i_g in {i_r, j_r}, i.e. g = o_r (j_r = i_g) since i_r != i_g;
(4) forced groups on C: a vanishing cell kills a value (zero vector), impossible at values of rank-2 cells and making
    both neighbours forced away from it; a bad cell gives support {i_g, r'} with r' a type-b index, which can never
    lie in any Pi_r of a rank-2 group or in {i_p, j_p}.
Case to handle (the referee's example): C = p, o_p, r with r a child of p (j_r = i_p): check with (1)-(4) whether it is
excluded. Plan: write the general proof by following the first group after b_y whose index is not in {i_p, j_p} and
showing its index survives to b_x or to a rank-2 value where (3) forces an owner relation, then iterate along the
owner relations, which are acyclic off the owner cycles.
