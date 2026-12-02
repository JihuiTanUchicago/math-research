# R034: projected functionals in the unrestricted solver

Write E for the space of quadratic forms in 23 exterior generators over F2.
For a functional f on quartics define M[u,v]=f(u wedge v) on the 253 pairs
of generators. If f(Q)=1 then every seven-product representation satisfies

    XOR_i A_i^t M B_i = 1.

In particular some row A_i^t M is nonzero, and some column M B_i is
nonzero. These necessary conditions apply before any gauge choice, for any
pure rank and unrestricted supports. Each is one disjunction of linear
parities. For a fixed candidate left list, project to twelve coordinates,
form the linear equations for unknown right factors, and perform row
elimination with provenance. A zero row with odd target evaluation supplies
a functional annihilating this left list. Extending it by zero is valid on
the full space: each quartet coefficient only uses pairs contained in it.
Before adding a weak cut the program evaluates all its parities on the
rejected list. Logs record the separators, not the full rejected lists.
Replaying requires checking f(Q)=1 for the actual target.

For the stronger equality, eliminate each row of M using a row-echelon
basis. Record which basis rows it uses in L, and stack the basis in R.
Thus M=LR and rank(M) scalar products of linear parities suffice per
factor pair. Expanding each parity restores the original bilinear form.
This implies the two weak disjunctions. A timeout, even with exact
functional equations, is inconclusive. The weak single-side cut alone
excludes fraction 2^(-7 rank(M)) of uniformly random seven-tuples in
E^7 because every left factor must lie in the same kernel. This ambient
fraction gives no estimate under the leaf constraints.

## Reproduction

Run in this directory. Start from representative-final.json (116 masks).
Use decide.py with positional arguments lambda and rho. The producing run
uses 3 14 --gauge --full-word --cube 33333333333333 --refinement-batch 1
--refinement-seed representative-final.json --projected-cuts 3 --seconds 75.
Save stdout in projected-leaf14.log. Replay with python audit_projected.py
and python check_projected_encoding.py. The latter parses actual emitted SMT
and compares every monomial of all seven products against direct disjoint-pair
multiplication. The first two separators, or the first alone, form the transfer
and common JSON seeds respectively. Their target evaluations are in projected-audit.log.

For the weak transfer use 3 10 --gauge --cyclic --full-word --cube 02
--dual-seed projected-transfer.json --refinement-batch 1 --seconds 90.
For the diagnostic parent use 3 9 --gauge --full-word --cube 33333333333333
--dual-seed projected-all.json --refinement-batch 1 --seconds 65.
For exact replay use the producing run flags without --projected-cuts,
adding --dual-seed projected-all.json --exact-duals and setting --seconds 80.
The five further exact runs are in projected_sweep.py. For the controls use
lambda 2 and 3 at rank 14 with --template --full-word --cube 11111112222222
--dual-seed projected-common.json --refinement-batch 1 --seconds 60, with and
without --exact-duals. Run check_lb39_span.py on the positive log and
audit_template.py for the restricted contradiction. All nine unrestricted
attempts returned UNKNOWN. The overlapping parent does not remove a leaf.
No split. No external proof audit.

## Continuation

Keep all 54 leaves pending. Compare a smaller projected separator basis under the same coefficient seed on a fixed leaf before allocating a long run. Record certified closure or a verified witness as the decision metric.
