# R034. Checked refutation for extra coordinates 8, 14, 21

The preceding checkpoint left 16 of 120 three-coordinate extensions of
the rank-13 reference open. One of them had a solver-reported UNSAT core
of 205 quartet equations without an independent refutation. That case
now has a replayed clause proof. The unrestricted two-row decision is open.

## Reduction and proof

Take K to be the span of the thirteen coordinates in the four missing
terms together with coordinates 8, 14 and 21 (mask 3898686). All fourteen
factor increments are arbitrary quadratics on K. The outside coefficients
of their quadratic cross-products vanish, so matching the target outside
K gives precisely the linear outside-kernel conditions of TWO_SIDED_PATCH.md.
Substitute the resulting affine parameterization into the inside quartet
equations. A full repair must satisfy every subset of these equations.

Starting with the archived 205 indices, shrink_quartets.py attempts group
deletions followed by single deletions. It replaces the current set only
when the solver reports UNSAT under the proposed assumptions. The saved
83 indices are a subset of the original 205. Minimality is not claimed.
The separate verification needs no assumption about the deletion search:
patch_trace.cnf regenerates the retained equations from the starting witness,
kernel parameters and slope-three target. Each parity or multiplication
gate has its complete Boolean truth table encoded by clauses. Thus a local
repair would satisfy the 3092-clause encoding.

PicoSAT generated an extended trace. The Python checker compares used input
clauses to the regenerated encoding. For each learned clause, it assumes
its negation and requires a unit-propagation conflict using only earlier
listed antecedents. Induction proves all derived clauses. The checker
verified 1991 used input clauses, 2610 derived clauses and the empty clause.
This refutes the full target for this coordinate repair space.

## Transfer and the unrestricted run

For each of the other 15 pending triples we retained all factor entries
visible to the reduced core, omitting a product only when one factor entry
vanishes identically at both spaces. With the common reference offset,
rank([M_old | M_new]) = rank(M_old) suffices to transfer the refutation:
every new visible assignment can then be realized by the old space. All
15 comparisons strictly increased the rank. No additional local status
is inferred. There are now 105 checked and 15 open three-coordinate
choices. The latter remain candidates for complete witness search.

The unrestricted solver resumed the long rank-11 prefix 00 checkpoint
with the exact quartet parity seed triple-seed.json. These equations
hold for all factors by coefficient comparison. The run timed out at
50.15 seconds and was rotated back to the existing queue. All seven rank
partitions were rechecked; 54 global leaves are pending. The identical
SMT control flags for slopes two and three reproduced the independently
multiplied LB39 rank-14 witness and the restricted negative control.
No ETH hypothesis or case-by-case rank exclusion is used.

From the decision_p7 directory, verify with:

    python reduced_trace.py
    python reduced_transfer.py
    python audit_frontier.py

To repeat discovery run python shrink_quartets.py and then python
reduced_trace.py --library /path/to/libpicosat.so (build instructions in
TWO_SIDED_PATCH.md). A fresh search can return a different core. Keep the
archived core and trace together for proof replay. The unrestricted command
on the parent frontier is python resume.py --checkpoint
staged47063107401/6/solve.log --exact-seed triple-seed.json --seconds 50
--checkpoint-models 2. The proof checker is independent of the SAT search;
the encoding and outside-kernel implementation are shared. Human audit is
pending.
