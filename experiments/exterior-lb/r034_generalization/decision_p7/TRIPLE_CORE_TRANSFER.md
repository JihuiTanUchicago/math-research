# R034. Transfer of quartet refutations between three-variable repairs

We continue from the same ordered seven-product witness of pure rank 13.
Write C for the 13 coordinates of its four missing quartets and K for C with
three of the ten other coordinates adjoined. All 14 edits are arbitrary
quadratics on K. There are 120 such choices, of which the preceding coordinate
screen certified 69. The present checkpoint verifies 35 further choices.
The unrestricted decision and the case of exactly three external variables
both remain open. ETH is not used here.

## Transfer criterion

After enforcing all quartet equations outside K, the vector of entries
visible to a set of inside quartet equations has the form f+M_K t. Here f
is the fixed reference and t ranges over all outside-kernel parameters.
Take an already refuted core at a space H and form both entry lists in
the same order, including frozen entries. A product term may be deleted
when one of its entries is identically zero in both spaces. Keep both
entries of every remaining term. This construction makes evaluation of
all core polynomials a function of the retained list alone.

If rank([M_H | M_K]) = rank(M_H), every vector f+M_K t is realized by
some f+M_H s. Any solution in K would therefore satisfy the core at H.
The archived proof for H rules this out. This argument requires the same
reference offset and a verified core with identical right-hand sides.
No inclusion between the original variable spaces H and K is required.
The search reduces the old matrix rows while carrying the new rows as
labels. The verifier separately compares the two concatenated ranks.

## Rechecking cores that fail inclusion

For a core at the new K, recompute the outside kernel and substitute its
affine forms into the exact quartet equations. The previously archived
Boolean ANF checker eliminates monomials by row addition, applies affine
substitution, and can split on both values of a variable. A completed tree
with every terminal 1=0 is a refutation. For some instances the equations
use relatively few independent linear parts of the affine forms. Selecting
a basis of these linear parts gives independent binary parameters: the map
from the old parameters onto their basis evaluations is surjective since
the basis rows are independent. Expressing all remaining forms in that
basis and retaining their constant bits preserves satisfiability exactly.

Eleven spaces pass the inclusion test, seven are independently recomputed
contradictions using archived short equation sets, and 33 go to staged Z3.
Each Z3 assumption is an original quartet equation. An UNSAT subset
suffices for its own K; a SAT subset only advances the search to more
equations. Only a complete multiplied model can establish global SAT.
The 33 runs yielded 18 local UNSAT reports and 15 timeouts. Of the 18,
17 have completed Boolean refutations, with the cores and replay choices
archived. For K=3898686 (extra coordinates 8,14,21) the 205-equation core
has no completed independent refutation in this checkpoint. This case
remains pending with the 15 timeouts. The 120 variable choices are distinct
cases for counting; their allowed edit spaces intersect.

## Unrestricted continuation and controls

Rank 12, prefix 02, continued from staged47063107401/10/solve.log using
patch-slice.json (60.17 seconds, UNKNOWN). The next continuation activated
40 more exact quartet equations from the short cores (45.17 seconds,
UNKNOWN). These equations assert the original full target parities and are
sound even when all supports vary. Neither local incompatibility nor a
restricted conflict clause is asserted on unrestricted inputs. See both
leaf logs for replayed assertions. No leaf was split or closed. Rank
coverage 8 through 14 has been rechecked. The same template flags for both
slopes reproduce LB39 at slope 2, and the slope-3 template contradiction
is independently checked. The two ETH hypotheses play no role.

## Reproduction

Run from the decision_p7 directory. The archived JSON and solver logs
are the exact handoff, including all sixteen pending variable choices.
For deterministic verification of the recorded positive refutations run:

    python verify_triples.py
    python audit_frontier.py

To rerun discovery use transfer_triples.py, transfer_refute.py,
triple_solve.py, triple_certificate.py 1, triple_retry.py and triple_cross.py
in order. The last two read triple-checked.log and triple-retry.log produced
by redirecting the corresponding standard output. Search quotas are wall
times, so discovery counts can vary. Verification replays the recorded
successful checks with a larger cutoff. The solver and verifier share the
archived outside-kernel parameterization. This is computational verification
with no independent human audit.

For the unrestricted runs, start with the parent frontier, run resume.py
with --checkpoint staged47063107401/10/solve.log --exact-seed patch-slice.json
--seconds 60 --checkpoint-models 3. Run triple_seed.py and continue with
--checkpoint leaf-12-02-60.log --exact-seed triple-seed.json --seconds 45
--checkpoint-models 3.
