# R034. Transport and replay of a mixed row certificate

The first slope-three rank-ten prefix 00 model in leaf-10-00-120.jsonl
has an odd first-row triple of covectors with pure-coordinate masks
18, 1383 and 131406. The computation below asks how well a fixed probe
learned on one model transfers across other models on the same frontier.

## Validity and transport

If a mixed assignment extends to a decomposition then the row cubic
is T = sum_i l_i F_i. For any x,y,z annihilating all the l_i, each term
evaluates to zero by the alternating product formula. Consequently
T(x,y,z)=1 implies the disjunction of the 3 rho linear parities
l_i(x), l_i(y), l_i(z). It suffices to include the mixed partners of
active pure rows in the existing gauge. The emitter from mixed_slice.py
checks odd target evaluation before asserting the disjunction. The
serialized frontier remembers the flag on a restart.

To transfer from the first row of slope three to row r of slope lambda,
shift y_k to y_(k+s), z_k to z_(r+k+s), and w_k to
w_(r+lambda*(5k+s)), with all subscripts modulo seven. As 5*3=1
modulo seven this sends each source volume indexed by b to the target
volume indexed by b+s. Transporting the three coordinate covectors by
the same permutation preserves their evaluation on that row. This is
a row-by-row identity; no symmetry of the entire two-row instance is
needed. Both slopes have fourteen distinct probes from two rows and
seven shifts. The numeric check evaluates determinants directly.

## A stronger test with one moving kernel direction

Let C have the mixed linear forms as rows. For each coordinate i let
D_i be the image in the quotient V/span(l_i) of the bivector obtained
by contracting the row cubic with the i-th dual coordinate. (Here the
span runs over all mixed forms.) For x in ker C every true completion
requires the quotient image of the contraction by x to vanish:
contract T=sum l_j F_j and reduce modulo the l_j. All terms then
contain a zero factor or a zero scalar. Taking x to be a coordinate
or a sum of two coordinates gives

    C_i = 0 implies D_i = 0.
    C_i = C_j implies D_i = D_j.

Each D_i is one decomposable bivector. For projected vectors a,b it
is zero exactly when they are dependent. Otherwise a,b,a+b are the
three nonzero points of their plane. Their unordered set uniquely
specifies the bivector a ∧ b: all ordered bases of the plane have determinant
one over F2, and the plane can be recovered as the image of its
bivector contraction map. Thus equality costs a comparison of two
canonical triples after a single quotient elimination. Testing all
equal-column classes is exhaustive for kernel directions of weight
one or two, without any completeness claim for larger weights.

## Reproduction and scope

From this directory run:

    python audit_mixed_orbit.py
    python audit_sparse_pairs.py
    python resume.py --checkpoint leaf-10-00-180.log --block-planes --mixed-orbit --seconds 120 --checkpoint-models 2
    python audit_frontier.py

For both L=2 and L=3 run:

    python decide.py L 14 --template --full-word --cube 11111112222222 --learn-image joint-staged --refinement-batch 4 --exact-duals --dual-seed triple-seed.json --block-planes --mixed-orbit --seconds 60

Use check_lb39_span.py on the slope-two solver log and audit_template.py
for the restricted slope-three contradiction. The fixed orbit rejects
its source and 0 of 6960 prior archived assignments. The sparse-kernel
test rejects 5063 of those same 6960, including 2286 rejected by
weight-two directions alone. The source fails the pair test only.
This second test was measured offline. Its historical rejection count
does not predict time to solve a frontier leaf. The resumed unrestricted
run enforces the fixed orbit; its parent, budget and other flags match
the earlier leaf-10-00-120.log for the flag-off comparison. No leaf
was split and no per-rank exclusion is claimed.

Cross-tabulation with the deployed deficient-block filter gives 1880
models passing both, 17 rejected only by the block test, 1872 rejected
only by the sparse test, and 3191 rejected by both. The fixed-orbit
continuation produced one relaxed model, one three-index mixed cut and four quartet
refinements before timeout. The flag-off run on the same parent also
produced one model and four quartet refinements at the same budget.
Neither run closed the unrestricted leaf. These measurements do not
support enabling the fixed seed throughout the queue.

## The new model clears both individual cubic rows

Run python mixed_orbit_witness.py on the retained model. Both full
quotient cubics have zero odd coefficients. This is sufficient for each
row individually: extend a basis of L to a basis of V. A cubic has zero
image on V/L precisely when every surviving basis monomial contains a
basis vector of L, so it can be written as a sum of mixed partners times
arbitrary row-specific quadratics. This assertion concerns the cubic
equations only, with independent quadratic choices for the two rows.

With shared quadratic unknowns, add the row-zero coefficients on triples
(5,10,12), (5,12,18) and the row-one coefficient on (5,12,17).
The program directly expands each coefficient using the recorded mixed
partners. Every quadratic unknown occurs an even number of times while
the target values sum to one. Thus the three shared equations give
0=1. The actual model went beyond the individual-row bottleneck seen
in all 6960 archived trajectories, and the joint solver cut it.
