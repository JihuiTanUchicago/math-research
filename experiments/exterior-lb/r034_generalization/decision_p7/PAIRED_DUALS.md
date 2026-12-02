# R034. Matched leaf measurement and shorter exact dual equations

Use the rank-14 all-threes leaf, seven arbitrary factor pairs, the 116
off-target coordinates in representative-final.json, and refinement batch 1.
All arms use Z3, a 120-second wall-clock budget, and the same gauge and word
conditions. No support restrictions or leaf splits are added.

## Equivalence of the shorter expression

Write one previously verified dual equation as a parity of products of
linear forms. For two distinct indices i and j, replace L_j by L_j+L_i
and R_i by R_i+R_j. The other forms remain as given. In characteristic two,

    L_i (R_i+R_j) + (L_j+L_i) R_j = L_i R_i + L_j R_j.

Thus every assignment gives exactly the same value. Each step chooses a
change that strictly decreases the total Hamming weight of the lists of
linear forms. That weight is a nonnegative integer, so the process
terminates. There is no global minimality claim. The seven pairs share
the same matrix factorization. The number of AND terms is preserved, and
each removed occurrence saves an input to a linear parity before solver
rewriting. The independent checker parses the actual emitted assertions
and expands the full bilinear polynomials. It compares all terms with
disjoint-pair multiplication, including cancellations.

A second experiment replaced a functional by its sum with singleton
coefficient functionals already enforced to vanish by the restart seed.
On the relaxation this preserves its target equation, since each added
summand evaluates to zero on both sides. The implementation validated that
the 116 indices are disjoint from the target. It tried deleting all seed
terms in the functional, as well as greedy single toggles on its twelve
vertices, minimizing (matrix rank, number of quartets) lexicographically.
All three searches retained the original support. The reduced arm uses
those same functionals; it is an additional execution and cannot count as
an independent encoding. Its JSON uses sorted coordinates. Baseline,
original, reduced and shear were pinned to logical CPUs 0, 1, 2 and 3,
respectively. Jobs overlap and host scheduling is uncontrolled.

## Replay

    python quotient_duals.py
    python check_projected_encoding.py
    python check_projected_encoding.py --factor-shear
    python paired_leaf.py base
    python paired_leaf.py original
    python paired_leaf.py reduced
    python paired_leaf.py shear

Controls used the same solver on lambda 2 and 3 at rank 14 with
--template --full-word --cube 11111112222222 --dual-seed projected-common.json
--exact-duals --factor-shear --refinement-batch 1 --seconds 60.
Run check_lb39_span.py on the positive log and audit_template.py for the
restricted contradiction. All three exact functionals were used on the
unrestricted lambda-3 arms with duals. The common control functional has
odd target evaluation for both lambda values. The two other functionals are
not required for this control. The three production equations were each
checked independently by full polynomial expansion. No independent
human audit is claimed.

Measure closed leaves and verified witnesses. A count of rejected models
only measures the trajectory of a relaxation. Timeouts are censored, so
they do not estimate a speedup in time to verdict. The next seed is the
union of the original 116 coefficients and all off-target errors actually
activated in these four trials. It can be replayed with the existing scalar
solver. This retains necessary equations, without implying any rank exclusion.

## Actual terminal results

    python paired_summary.py

    base unknown rejections 17
    original unknown rejections 11
    reduced unknown rejections 15
    shear unknown rejections 15
    seed 116 -> 133

The three raw expressions use 28,847 input occurrences in total. The shear expressions use 22,876. All 952 factored products remain. No leaf closed. Keep the 54 pending leaves.
