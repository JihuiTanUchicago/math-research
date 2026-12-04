# R034. Eleven odd cubic identities cover 1320 three-coordinate projections

Start at the archived rank-ten, separately cubic-feasible mixed assignment
leaf-10-00-120-retry.jsonl. A repair on a coordinate set S may change all
twenty mixed bits at each selected pure vertex and every pure quadratic.
Projection away from S kills all these mixed changes. Any full repair
therefore supplies a simultaneous cubic completion for the projected
reference. A positive projection test only checks the retained equations.

For each odd sum of target cubic slots whose pure coefficients cancel
at the reference, let P be the union of its pure-coordinate triples. If
S misses P, the same contradiction survives arbitrary edits on S. We
generated such identities using shared-edge elimination followed where
necessary by Gaussian elimination on the projected joint cubic equations.
A greedy cover retained eleven. The checker independently expands each
sum coefficient by coefficient, verifies zero unknowns and odd RHS, and
enumerates sets S by disjointness. Every size-zero, size-one and size-two
set and 1320 of the 1330 triples miss at least one certificate support.
For each of the ten other triples, the checker solves the projected
system and multiplies its solution back against *both* projected targets.
This establishes an exact classification for the projection test. It
places a necessary condition on repairs of the fixed reference in the
fixed gauge, including repairs of arbitrarily many bits on those sites.

As a separate check, projecting the simultaneous contraction map yields
positive obstruction rank on all 21 singleton and all 210 pair projections
and on the same 1320 triple projections. The ten exceptions are listed
in projected-cubic.log and coordinate-cover-verified.log.

To restore a single deleted coordinate s after fixing a projected solution,
consider a retained pair a,b. In row r the equation is

    C_r(s).f_ab + C_r(a).f_bs + C_r(b).f_as = T_r(abs).

The unknowns C_r(s), f_as, f_bs enter linearly, because their partners
are already fixed. Solve for the new columns shared across all such
equations, keeping f_as common to the two rows. For each triple we
choose the Gaussian solution with free bits zero. Among 30 possible
first restorations for these ten representatives, only restoring 15
from (15,18,19) succeeds. We multiply the resulting nineteen-coordinate
cubic solution back. Neither second restoration extends that particular
solution. This does not decide other representatives or the full quartic.

## Unrestricted continuation

Each learned identity is used as a disjunction requiring some pure
coefficient of its odd sum to be nonzero. This necessary condition
extends to arbitrary mixed assignments, since otherwise a true solution
would give 0=1. mixed_joint.emit rebuilds the coefficient disjunction for
the actual rank. The coordinate-cover option checks odd target parity
for the actual slope; eleven cuts apply at slope three and two at slope
two. It is optional and persists on restart. No support restrictions
or new partition branches are imposed. Calibration uses the same flags.

Reproduction from decision_p7:

    python projected_repairs.py
    python projected_cubic.py
    python coordinate_cover.py
    python check_coordinate_cover.py
    python lift_coordinate.py
    python resume.py --checkpoint leaf-10-00-240.log --coordinate-cover --seconds 90 --checkpoint-models 2
    python audit_frontier.py

For L=2,3 run the calibration in ADAPTIVE_EDGE_CONTRACTION.md with
--coordinate-cover added. Use check_lb39_span.py for positive witness
multiplication and audit_template.py for the negative template check.
The enumeration and the projection multiplier are separate code paths;
human mathematical audit is pending.

The continuation produced one relaxed candidate. Edge separation passed; the F4 pencil supplied a 94-slot obstruction and four quartet refinements before timeout at 90.01 s. All 54 unrestricted leaves remain pending.
