# R034: incremental enforcement of the full coefficient equations

A decision leaf fixes pure rank, a target parity prefix and optionally column
owner indices. Let B denote all its existing structural and word constraints
together with the target coefficient equations. Let E be the set of emitted
off-target coefficient equations. In the eager solver the formula is
B and the conjunction of E. The new Z3 mode starts with B and a subset
S of E, empty by default. No bound on the support of a factor is added.

For each satisfying assignment of the relaxation, read every coefficient
of the fourteen factors. Multiply the seven pairs in the exterior algebra,
dropping products of overlapping monomials and taking symmetric difference
on the resulting masks. Compare the result with the whole target. If the
difference is empty, the assignment satisfies the original leaf; the
external verifier must still multiply it independently and check the rank.
Otherwise a mask in the difference cannot be a target mask (all target
equations are active) and cannot be an already asserted off-target mask.
Identically zero equations omitted by preprocessing, including the LB47
pure-pair identity in its chart, cannot be violated. The program checks
that every offending mask is in the deferred equation map before adding
any of them.

Add up to the requested positive batch size of these equations and keep
the same solver context. Every new equation belongs to E and preserves
all full solutions. It removes at least the current relaxed assignment.
Consequently UNSAT of any relaxation implies UNSAT of the full leaf.
Without a budget, assuming complete solver calls, at most |E|-|S| failed
candidate rounds occur before a terminal verdict. This finite bound says
nothing about the running time of any one solver call. A timeout is
UNKNOWN. An UNSAT leaf needs independently reviewable evidence before
certification. No leaf is certified by this experiment.

A seed contains original coordinate masks, never a solver model or a
solver's internal clauses. At runtime each mask must select an actual
deferred equation of the current instance. Replaying a seed therefore
preserves the proof above. This reuses the selected equations, but it
does not carry across learned clauses or guarantee faster solving.
Small batches choose masks in numeric order; the log records exactly
which equations have been added. A batch of 8855 includes every current
violation. The incremental implementation is opt-in.

## Replay

    python decide.py 2 14 --template --full-word --cube 11111112222222 --refinement-batch 32 --seconds 60 > harmonic.log
    python check_lb39_span.py harmonic.log
    python decide.py 3 14 --template --full-word --cube 11111112222222 --refinement-batch 32 --seconds 60
    python audit_template.py
    python decide.py 3 14 --gauge --full-word --cube 33333333333333 --refinement-batch 32 --seconds 130 > cold.log
    python refinement_seed.py seed.json cold.log
    python decide.py 3 14 --gauge --full-word --cube 33333333333333 --refinement-batch 8855 --refinement-seed seed.json --seconds 90 > seeded.log
    python refinement_seed.py union.json cold.log seeded.log
    python audit_frontier.py

Seeds for continued work are the union of the input seed and the newly
logged rounds. The unrestricted rank-fourteen all-threes leaf retains
all 42 mandatory pure columns and its symplectic gauge. The harmonic and
nonharmonic template controls have different scope from this leaf.

## Measurement

On the unrestricted leaf, the 130-second run rejected seven relaxed
assignments. All 224 chosen quartets used only variables numbered 0
through 10. Starting with those 224 equations, the second run rejected
one candidate with 3847 incorrect coefficients. It added all of them.
Both Z3 logs end in unknown, with reason canceled at the shared time limit.
The saved union contains 4071 distinct original off-target equations.
Every witness must satisfy all 8841 off-target equations independently of
this computation. This checkpoint measures which ones were activated,
not a fraction of the solution space eliminated. The next comparable
run may use refinement-union.json directly; no runtime gain is established.
