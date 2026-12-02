# R034 decision checkpoint: exact vector equations for an arbitrary quartet seed

Keep the scalar target equations, the parity word and every structural condition
from the existing incremental solver. Only the selected off-target equations are
re-encoded. For a quadratic factor F define V(F,v) to be an n-bit vector. Lane
m equals the coefficient of the unordered pair {v,m} in F for m different from
v, and lane v is zero. In SMT the vector is a concatenation of the factor bits
in decreasing index order. Pre-established zero bits are literal zeroes.

Assign each selected quartet q to one triple T contained in q. Let L_T be the
bit mask of all m such that T union {m} is assigned to T. For seven paired
quadratic factors (A_i,B_i), form the vector

    G_T = XOR over i and unordered {x,y} contained in T of
          A_i[x,y] * V(B_i,v) XOR B_i[x,y] * V(A_i,v),

where v is the third member of T. A Boolean multiplier selects the whole
vector or the zero vector. Assert (G_T AND L_T) = 0 for each nonempty mask.

**Proof.** For m in L_T, all four coordinates are distinct. In each of the
three partitions of T union {m} into pairs, exactly one pair lies entirely
in T, so choosing {x,y} visits every partition once. The two vector terms
give the two assignments of that pair to the factors. Thus lane m of G_T
is precisely the coefficient of the quartet in the exterior product sum.
The bit mask imposes nothing on unselected lanes. Since every selected
quartet belongs to exactly one group, their conjunction is equivalent to
the original scalar conjunction for every assignment. The argument allows
m to be smaller than members of T and works with forced-zero coefficients.
The two encodings use the same scalar equations to identify eligible masks
and the same full exterior multiplication for final validation.

The prefix arrangement uses the smallest three indices. The greedy arrangement
allows any of the four triples. At every step it takes a triple covering the
most still-unassigned quartets (lexicographic tie break) and removes each of
these quartets from all four buckets. It terminates after covering the seed
exactly once. No minimum-cover or solver speed claim is implied.

**Tests.** check_packed_quartets.py independently builds scalar coefficient
polynomials by enumerating disjoint pairs of input monomials. On seven
variables and two products, it checks every singleton and three multi-coordinate
selections. It checks the exact partition and asks Z3 whether any assignment
distinguishes each emitted masked equality from the corresponding scalar
equations. Tests cover both orders, with zero and with 28 pre-fixed bits.
A first monolithic inequivalence test for all 35 coordinates returned UNKNOWN
at 10 seconds. The archived checker compares each actual group separately;
conjunction then proves the multi-group comparison. This is a finite software
check in addition to the general lane proof, without external mathematical audit.

**Replay.** Run from this directory. Use the same existing refinement-union.json
(4071 coordinates) for all three unrestricted measurements.

    python check_packed_quartets.py
    python decide.py 2 14 --template --full-word --cube 11111112222222 --refinement-batch 32 --packed --seconds 60 > harmonic.log
    python check_lb39_span.py harmonic.log
    python decide.py 3 14 --template --full-word --cube 11111112222222 --refinement-batch 32 --packed --seconds 60
    python audit_template.py
    base="3 14 --gauge --full-word --cube 33333333333333 --refinement-batch 8855 --refinement-seed refinement-union.json --seconds 150"
    python decide.py $base
    python decide.py $base --packed --packed-order prefix
    python decide.py $base --packed
    python audit_frontier.py

The three trials overlapped on one host. The time limit covers incremental
assembly, solver calls and candidate checking after the script starts its
timer. Actual time-to-solution cannot be inferred from an interrupted check.

**Restart with a hitting set of recorded errors.** For each rejected
assignment C the solver records a nonempty subset D(C) of coefficients
that disagree with the target under full multiplication. If H meets D(C),
any solution of the target equations indexed by H differs from C.
This follows by evaluating the equation at any index in the intersection.
Choosing a representative for each still-unhit batch therefore blocks every
recorded assignment. Other spurious assignments may reappear. A genuine
solution satisfies all selected equations. A relaxed candidate is accepted only
after full multiplication. Retaining the rest of H during refinement makes
the rejected models within that run distinct. An interrupted run certifies no
leaf. The script makes no minimum-cardinality claim.

    python representative_seed.py representative-eight.json refinement-leaf14.log refinement-seeded14.log
    base="3 14 --gauge --full-word --cube 33333333333333"
    python decide.py $base --refinement-seed representative-eight.json --refinement-batch 32 --seconds 150
    python representative_seed.py representative-next.json refinement-leaf14.log refinement-seeded14.log representative-leaf14.log
    python decide.py $base --refinement-seed representative-next.json --refinement-batch 1 --seconds 40
    python representative_seed.py representative-final.json refinement-leaf14.log refinement-seeded14.log representative-leaf14.log representative-resumed14.log

Three dense runs returned UNKNOWN at 150 seconds each without a candidate.
Eight representatives suffice for the eight historical rejections. The first
lightweight trial logged six further rejections before its log stopped, with
no terminal solver line. We record an interrupted attempt with unknown verdict.
Starting with fourteen representatives and adding one violated equation per
candidate rejected 102 more in 40 seconds, ending UNKNOWN. The saved 116-mask
seed blocks every recorded candidate. These counts measure model turnover only.
All four completed unrestricted runs used the same rank-14 all-threes leaf.
Both harmonic replays multiply to LB39; the nonharmonic contradiction with
the template imposed is local to that template. The frontier audit checks
the existing rank-wise cover; zero leaves closed.
