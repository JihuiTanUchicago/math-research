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

## Round 896: test and partial proof
Test (experiments/s22/r896_toggle.py; tight connected supports with a perfect induced matching, up to 5 patterns per
support): the toggling claim AS USED IN THE PAPER ('a cycle through an edge of p contains only p and possibly o') is
FALSE when the cycle contains forced typed groups: d = 3 exhaustive, 229 of 6200 patterns violate it (example: support
[(0,0,0),(0,1,1),(1,2,0),(1,3,3),(2,4,3),(2,5,1)], groups 0, 1 of type b, group 2 rank 2 with owner 0 forced by a
vanishing cell; the H_b' cycle is {0, 1, 2}). Restricted to cycles whose typed groups are all free: 0 violations
(d = 3 exhaustive: 6200 patterns; d = 4 sample: 859 supports, 2577 patterns).
Consequences for the paper: Lemma B-nocross uses toggling only for a FREE cycle ('if the cycle is free ...') and in the
'both cycles' case; Lemma B-killsib(c) uses it for a component through q's edge; each use must be checked for whether
forced groups can lie on the cycle. In the 'forced group on the cycle' case B-nocross argues separately (the forced group
propagates to a value of p, so it is o).
Partial proof (free cycles): (G) strict growth: starting at b_x and crossing free typed groups h_1, ..., h_t (none equal to
o_p), supp b(v_t) = supp b_x + {i_{h_1}, ..., i_{h_t}}: each crossing keeps the support outside i_h (O), the index i_h
is not present before (distinct indices), and (D) at i_h puts it into the new value. Hence a cycle of free typed groups
through p closes only if every crossed index lies in {i_p, j_p}, i.e. the cycle is {p} or {p, o_p} with o_p of type c.
Remaining: cycles containing further rank-2 groups r: at the first such r, supp b_x + {i_h} lies in Pi_r, which forces
r to be a child of p, a sibling of p, or h = o_r; these cases need a short case analysis (next round).

## Round 903: dependency check B-cross <-> B-killsib
References inside the blocks (statement + proof): B-cross uses B-toggle and points to B-killsib(c) only in the
parenthesis 'unless c_x is the value of a killer's picked j-cell of a sibling'; B-killsib uses B-cons(b) (cross contact
of o with p excluded under a killer), B-cross (for a second sibling q2 whose j-cell is NOT at the value of w-bar, i.e. the
case of B-cross that does not invoke the parenthesis), B-killer, B-onepath, B-share, B-toggle. Hence the mutual
reference is well-founded: B-cross minus its parenthetical case is proved without B-killsib; B-killsib(c) uses only that
part; the parenthetical case of B-cross is B-killsib(c). B-cons does not cite B-killsib or B-cross in its proof
(checked by reference listing).
