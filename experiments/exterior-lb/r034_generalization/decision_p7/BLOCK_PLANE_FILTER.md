# R034. A mixed-column separator for deficient three-coordinate blocks

The preceding rank-one filter accepted 6741 of 6960 archived relaxation
models. Does a block with two independent columns also force a linear
constraint on the other columns? This note proves the implication used
by the new solver flag and reports its scope.

## Proof for each unrestricted row

Use the row cubic T, mixed linears l_i, subspace L and annihilator
W from BLOCK_LINE_FILTER.md. Thus T is a sum of disjoint coordinate
volumes and T restricted to W vanishes. Form a matrix C whose rows are
the coordinate vectors of l_i, so W = ker C. For a coordinate triple B
write C_B for its three columns and C_out for all complementary columns.
Every valid solution satisfies

    rank(C_B) = 3  or  rank(C_out) < rank(C).

Indeed if rank(C_B) < 3, choose a nonzero x in ker C supported on B.
For y,z in W, evaluation gives
T(x,y,z) = det(x_B,y_B,z_B) = 0, since x kills all other blocks.
If the coordinate projection of W onto B were surjective, lifts of
two vectors completing x_B to a basis would give determinant one.
Hence that projection is proper. Choose a nonzero covector on B
annihilating it. Its extension by zero lies in the row space of C
by double annihilation. Equivalently there is a t killing all outside
columns and pairing to one with some inside column. This is exactly
the strict rank drop claimed above. Conversely that rank drop supplies
such a separator by linear extension. No restriction on the span of
individual factors is used. Both rows obey the implication separately.

For an isolated sum of two block volumes over F2 the conditions even
suffice. Let P,Q denote the two coordinate projections of W. If neither
is onto, both determinants restrict to zero. If P is onto, the
implication forces W to contain no nonzero vector in the first block,
so Q is injective. Since dim W >= 3 and Q maps to a 3-space, dim W = 3
and Q is onto as well. Both pulled-back determinants are then the same
unique nonzero alternating 3-form on W and cancel. Interchange the
blocks for the remaining case. This observation describes the finite
test below; the unrestricted instance has seven blocks in each row.

## Implementation and measurements

The block-planes flag checks dependence using all seven nonempty
binary sums of the three inside columns. If any is zero, an auxiliary
dual vector must vanish on all outside columns and detect at least
one inside column. A zero block is impossible under this implication.
Restarting a checkpoint carrying this flag retains it. The stronger
implication also preserves the constraints of a block-lines checkpoint.

Run python audit_block_planes.py in this directory. It compares the rank
test to direct cubic evaluation on every two-block subspace over F2 and
separately measures both rows on the archived slope-three trajectories.
All 2825 subspaces agree exactly (1471 accepted, 1354 rejected). The
seven-block test rejects 3208 of 6960 archived models, with 890 failing
row zero alone, 1172 row one alone, and 1146 both. This includes all 219
rank-one rejections by implication. The other 3752 require further tests.
Historical model frequencies do not constitute a timing benchmark.

Reproduce the two calibration logs by running the following for L=2,3:

    python decide.py L 14 --template --full-word --cube 11111112222222 --learn-image joint-staged --refinement-batch 4 --exact-duals --dual-seed triple-seed.json --block-planes --seconds 60

Run python check_lb39_span.py block-plane-control2.log and
python audit_template.py for independent witness multiplication and
template-only unit propagation, respectively. For the unrestricted runs
invoke the following on the starting frontier, in order:

    python resume.py --checkpoint leaf-11-00-50.log --seconds 120 --checkpoint-models 2
    python resume.py --checkpoint leaf-11-00-120.log --block-planes --seconds 180 --checkpoint-models 2
    python audit_frontier.py

The first run is the flag-off comparison against the archived 120-second
rank-one run on the identical parent. The second resumes the rank-one
trajectory and retains its learned constraints. The different parent and
budget make that second run unsuitable for a speed comparison.
