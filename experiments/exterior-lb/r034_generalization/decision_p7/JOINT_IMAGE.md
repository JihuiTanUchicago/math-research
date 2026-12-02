# R034. Joint image membership in a six-dimensional cubic projection

Let U denote the 21 non-row variables, W the span of the pure parts of the
fourteen factors and T_r the cubic target of row r. Comparing the x_r terms
of the seven products shows T_r belongs to W wedge U (SHARED_CUBIC.md).
Given cubic functionals f_i define L(z)=(f_i(z))_i. Form a matrix C whose
columns are L(P wedge v) for each pure factor P and each coordinate v.
Then t_r=L(T_r) must lie in im C for both rows.

Over F2, t belongs to im C iff every u with u.C=0 has u.t=0. Indeed extend
a basis of im C by t when t is outside the image and take its dual coordinate
functional. For two targets we may therefore enumerate each combination of
the f_i nonzero on either target and require one surviving contraction, using
the existing scalar disjunction encoder. This is exact for projected image
membership; it remains a necessary condition for full strength seven. If
the projected target span has dimension two and the six f_i are independent,
exactly 64-16 combinations are visible.

A second encoding uses the actual linear mixed part of the opposite factor.
For each f and row r, assert that the parity of the terms

    f(P(A_i) wedge v) B_i[x_r,v] + f(P(B_i) wedge v) A_i[x_r,v]

over the seven products and 21 coordinates equals f(T_r). Each contraction
is a parity of pure quadratic coefficients. This uses two projected equations
per functional and implies image membership with the existing mixed variables
as witnesses. On partially specified products it can be stronger than bare
membership. The omitted quartet equations are still checked by full
multiplication before accepting any model.

## What happened on the stored inputs

The first five functionals are the previous portfolio. For the sixth archived
span, generate a separator g from its pure factors by elimination and use a
sixth coordinate f_6=f_1+g. The coordinatewise vs joint comparison deliberately
hides that separator as a linear combination. All six scalar coordinates can
be nonzero on this span; the stronger contradiction recovers g. This is a
designed strictness example. The target encodings are 46 and 49, low bit first.
The image is the hyperplane x_1=x_6. The first target violates that relation
while the second target satisfies it.

More precisely the six archived images are hyperplanes with unique nonzero
normals encoded as 1,2,4,8,16,33, respectively. Every one of these normals
is nonzero on at least one target. If a linear postprojection has row space
H and still detects each span by image membership, H must contain each
unique separating normal: a separator after postprojection pulls back to
one in H. The six normals are independent. Thus dimension six is necessary
and sufficient for this discrimination **within this given projection**.
Other cubic functionals are outside the scope of that dimension claim.

The first fresh relaxed model in joint-models.jsonl has projected dimension
six. Every functional in the existing span therefore passes joint image
membership. From the full cubic matrix an additional 78-term separator
annihilates that model's pure span but evaluates nontrivially on the target.
It lies outside the six-dimensional test span: full image rank excludes
any nonzero linear combination with zero image. The extended projection on
that model has image size 64 in a codomain of size 128.

## Record and replay

Run joint_image.py to regenerate the basis and each target's 48 visible
combinations. Run joint_audit.py with the archived assignments. It verifies
all 64 possible right sides on seven actual spans and compares the emitted
two-row expressions term-by-term to the exterior product for both lambdas.
Run joint_extend.py with the archived leaf log to recover the seventh
functional and intermediate seed. In the paths below, write fresh sample
files if recreating runs; the solver intentionally refuses to overwrite them.

    python decide.py 3 14 --gauge --full-word --cube 33333333333333 --refinement-seed shared-next14.json --refinement-batch 7 --cubic-seed joint-tests3.json --samples new-joint.jsonl --seconds 90
    python decide.py 3 10 --gauge --full-word --cube 02 --refinement-seed shared-next10.json --refinement-batch 1 --coupled-seed joint-basis.json --seconds 90
    python decide.py 3 14 --gauge --full-word --cube 33333333333333 --refinement-seed joint-seed14.json --refinement-batch 7 --coupled-seed joint-extended.json --samples new-extra.jsonl --seconds 90

Controls for both lambdas used the same template and cube 11111112222222 with
both the coupled basis and target-specific visible combinations. The harmonic
witness was independently multiplied and compared factor by factor with LB39.
The negative template result is restricted. The rank-ten and rank-fourteen
runs use different seeds/conditions and are not a solver speed benchmark.
There has been no external human audit.

All three unrestricted 90-second runs ended UNKNOWN. Each rejected one
relaxed assignment. In the extended run the new model has projected rank
seven and satisfies both projected targets; full multiplication finds 4268
errors. Rank-14 and rank-10 restart unions have 217 and 203 coordinates.
No leaf closed or split. The cover audit leaves 54 pending.
