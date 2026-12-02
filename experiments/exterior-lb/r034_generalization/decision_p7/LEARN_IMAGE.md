# R034. Learning from the full common cubic image

The decision is whether seven products of unrestricted quadratic forms over
F2 in the exterior algebra of a 23-dimensional space give the two target
rows for p=7 and lambda=3. This checkpoint changes the refinement procedure.
The partition and the mathematical strength interval are unchanged.

## Derivation

Write U for the 21-dimensional pure variable space. In a putative
decomposition write P_i for the restrictions of the fourteen quadratic
factors to U, paired in order, and W for their span. For r=0,1, extract
the coefficient of x_r with the other row variable absent. A product
contributes P_a times the x_r-linear part of its partner plus the same
expression with the two partners exchanged. Thus its full row T_r lies
in the image of the map M from fourteen copies of U to the third exterior
power of U given by (u_i) -> sum_i P_i wedge u_i. Conversely membership
of both rows is sufficient for the two cubic row equations alone: choose
one preimage for each row and put its entries on the respective partners.
The pure quartic and mixed two-row-variable equations still have to hold.

For fixed pure factors the matrix has 1330 rows and 294 columns, one column
P_i wedge v for each pure coordinate v. Eliminate the matrix rows with two
right hand sides and keep each row's original coordinate combination f.
A reduced zero row with nonzero right side gives fM=0 and
(f(T_0),f(T_1)) nonzero. Conversely if either right side is inconsistent,
such a zero row occurs by Gaussian elimination. For every genuine solution
with new matrix M', fM' must be nonzero, since f(T_r)=1 for some r.
We may therefore assert the disjunction over i,v of f(P'_i wedge v).
Each disjunct is just an XOR of pure coefficients. This removes every
choice of mixed coefficients on the rejected pure span, and is valid across
ranks. The kernel witness concerns the sampled span only.

If f,g have independent target evaluation pairs, the two target vectors
project to a basis in the codomain F2^2 of (f,g). The projected image of
any solution must therefore be all of F2^2. Equivalently none of f,g,f+g
may annihilate its columns: a proper subspace has a nonzero annihilator.
This proves all three cuts in plane mode. A span that passes the full image
test proceeds to the existing exact product check and coefficient refinement.

## Experiment and limitations

At rho=10 (prefix 02) and rho=14 (all digits 3), single and plane learning
returned the same first assignment within each leaf. Image ranks were 210
and 294 respectively. Each plane yielded three target-visible cuts. Single
runs used 90 seconds and plane runs used 100. Both ranks also received
90-second packed runs activating all 2646 off-target cubic-row coordinates
before solving. Neither packed run produced a candidate. A fresh 120-second
rho=10 run reloaded its three cuts. learn-audit.log reports its candidates
separately. The alternative column elimination verifies each certificate,
including the previous cuts on replayed assignments. These implementation
cross-checks have not had an external mathematical audit.

For the positive control the template fixes the LB39 support and allows its
coefficients to be solved. Every one of eight relaxed harmonic assignments
passed image membership. The final seven products were independently multiplied
and matched to LB39 up to the recorded coordinate and factor symmetries.
At lambda=3 the same template has a checked contradiction. Only the
unrestricted jobs contribute to leaf progress. See frontier.json and
learn-cover.log for the cover.

## Replay from this directory

Use fresh filenames for sample output. For rho=10 use prefix 02 and batch
1, for rho=14 use prefix 33333333333333 and batch 7. Single and plane
runs differ only in mode and budget for a given leaf.

    python decide.py 3 10 --gauge --full-word --cube 02 --refinement-seed joint-next10.json --refinement-batch 1 --learn-image plane --samples new-plane.jsonl --seconds 100
    python decide.py 3 10 --gauge --full-word --cube 02 --refinement-seed joint-next10.json --refinement-batch 1 --learn-image plane --cubic-seed learn-cuts10.json --samples new-replay.jsonl --seconds 120
    python learn_row_seed.py
    python decide.py 3 10 --gauge --full-word --cube 02 --refinement-seed learn-row-seed10.json --refinement-batch 1 --packed --learn-image plane --seconds 90
    python decide.py 2 14 --template --full-word --cube 11111112222222 --refinement-batch 1 --learn-image single --seconds 60
    python learn_audit.py
    python check_lb39_span.py learn-control2.log
    python audit_template.py
    python audit_frontier.py

To resume rank ten use the cumulative learn-restart10.json cubic seed, and
for rank fourteen use learn-cuts14.json. The coefficient seeds are separate.

## A common separating plane on the three distinct sampled spans

Concatenate the columns of the matrices from the initial rank-ten model, the
initial rank-fourteen model, and the rank-ten replay. The resulting matrix
has rank 714, the sum 210+294+210. Applying the same elimination to this
matrix gives two cubic functionals with target evaluations (1,0) and (0,1).
Their sum evaluates to (1,1). The support sizes are 199, 200 and 187.
learn_common.py checks every listed functional by direct exterior products
against all 42 pure forms times all 21 basis variables. Each functional
alone therefore excludes all three sampled spans. The three together require
full rank on the common two-dimensional projection. This gives a replayable
alternative to the separate planes. The experiment establishes neither
runtime superiority nor rejection of other spans.
