# R034. Two cubic equations already contradict the rank-ten reference model

The archived assignment in leaf-10-00-120-retry.jsonl admits independent
cubic completions on each row. Its three-slot refutation was not shortest.
Index vertices as in decide.py and let C_r(v) be the rho-bit column of
mixed partners at vertex v on row r. Let f_uv collect the coefficients at
pure edge uv in all active quadratic factors. Each cubic coefficient is

    E_r(uvw): C_r(w).f_uv + C_r(u).f_vw + C_r(v).f_uw = T_r(uvw).

For edge (4,12), all four endpoint columns vanish on the saved model.
Moreover C_0(19) and C_1(16) both have binary column mask 266. Thus E_0(4,12,19) and E_1(4,12,16)
have the same left hand side; their target values are zero and one.
The first value follows from y-index 2 and z-index 3 in row zero; the
second triple is y_2 z_3 w_0 at slope three in row one. This proves a
two-equation obstruction. No individual cubic equation can contradict
a model whose two rows are separately feasible, so two is minimum for
this assignment among cubic equation sums. Exhaustive enumeration at
all 42 target-incident edges finds one two-equation and 21 three-equation
supports within the common-edge class.

## Exact test for the subsystem incident to a given pure edge

Fix distinct u,v. For each of the 19 other vertices w, the two stacked
equations have common unknown f_uv and local unknowns f_uw and f_vw.
For different w these latter unknowns are disjoint. Eliminate them by
multiplying the two equations by every left null vector alpha in F2^2
of the two stacked endpoint matrices. Equivalently choose all alpha
for which C_alpha(u) and C_alpha(v) vanish, where C_alpha is the
corresponding binary row combination. A basis suffices. For each basis
element the retained equations are

    C_alpha(w).f_uv = T_alpha(uvw).

Adding the zero equations at w=u,v allows packing a block of 21 bits.
The resulting right hand side must belong to the column space of the
packed system in f_uv. Conversely, any such f_uv leaves each two-row
residual orthogonal to the complete left nullspace, so the local unknowns
can be chosen independently for each w. This proves equivalence for the
fixed edge subsystem. Different edges in the audit are tested separately.
Edges missing all target terms have a homogeneous subsystem and need
not be tested. No sparsity assumption on the original factors is used.

## Orbit benchmark and checks

The solver flag shared-orbit adds valid inequalities from the previous
three-slot sum. For the control slope scale w by lambda/3 modulo seven
in the seed triple support, then check its actual summed target parity.
For each coordinate map of incidence.py transform both the row and pure
vertices, deduplicate the support and require odd target parity again.
For every resulting support at least one coefficient of a shared pure
unknown must survive. mixed_joint.emit asserts this linear-parity
disjunction. Orbit members impose necessary conditions even when the
prefix or gauge is not individually fixed by a coordinate permutation.

The source hits one cut out of 336 at slope three. No historical model
out of 6960 hits any of these cuts. The edge elimination detects 217
historical models and the source. Direct Gaussian elimination of the
full 38 equations matches the reduced test on 168 fixed-edge cases,
including seven inconsistent cases. These measurements concern
assignments, not entire frontier leaves.

From the decision directory run:

    python shared_edge_short.py
    python shared_edge_audit.py
    python check_shared_three.py
    python resume.py --checkpoint leaf-10-00-180.log --mixed-orbit --block-planes --shared-orbit --seconds 120 --checkpoint-models 2
    python audit_frontier.py

For each L in 2,3 run:

    python decide.py L 14 --template --full-word --cube 11111112222222 --learn-image joint-staged --refinement-batch 4 --exact-duals --dual-seed triple-seed.json --block-planes --mixed-orbit --shared-orbit --seconds 60

The slope-two witness is checked by check_lb39_span.py and the restricted
slope-three contradiction by audit_template.py. The matched unrestricted
baseline is leaf-10-00-120-retry.log; only the new orbit flag differs.
The edge test is offline and was not imposed on the frontier.
