# R(<3,3,3>) over F_2 (queue item 42)

Opened round 1083. Known: 20 <= R(<3,3,3>) <= 23 over F_2 (lower bound: Wang 2026, arXiv 2603.07280, automated
substitution with backtracking over restriction classes of the first matrix, previous record 19 by Blaser 2003; upper
bound 23: Laderman, any field). Target: R >= 21 over F_2.

## 1. Round 1083: the plain code bound

For X in A = M_3(F_2) the A-slice of <3,3,3> is Y -> XY, of rank 3 rank(X). In a decomposition of length r, the vector
(a_l(X))_l has weight >= 3 rank(X) (slice-rank-weighted version of the code argument of item 40). The least r admitting a
multiset of r nonzero functionals with these weights (integer program, experiments/s29/r1083_mm_code.py) satisfies
16 <= r_code <= 18: LP relaxation 15.75, feasible 18 found, dual bound 16 after 500 s. Rank distribution of the 511
nonzero X: 49 of rank 1, 294 of rank 2, 168 of rank 3. So the code bound alone is below 20; any improvement must combine
it with the B and C sides (tight-support conditions: a support of size exactly 3 rank(X) forces the b_l, c_l on it to give
a rank-decomposition of the slice) and with substitution.

## 2. Plan

1. Close the code-bound gap (16 to 18) exactly (symmetry reduction under GL_3 x GL_3 acting on X).
2. Add the joint conditions of R236 in slice-rank-weighted form and the symmetric roles of A, B, C (cyclic symmetry of
   <3,3,3>) as constraints; measure the bound.
3. Combine with the substitution / backtracking scheme of Wang (one restriction class at a time) and look for the classes
   where the joint conditions cut.

## 3. Round 1084: tight support for rank-deficient slices

Lemma (slice-rank-weighted tight support). Let T in A (x) B (x) C, x in A^* with k = rank T(x), and
T = sum_{l <= r} a_l (x) b_l (x) c_l. If the support S of (x(a_l))_l has exactly k elements, then {b_l : l in S} is a basis
of the B-support of T(x) (the least U with T(x) in U (x) C) and {c_l : l in S} a basis of its C-support.
Proof: T(x) = sum_{l in S} x(a_l) b_l (x) c_l has rank k = |S|; the b_l (l in S) span a space containing the B-support,
of dimension <= k = dim(B-support); so they form a basis of it. Same for C. QED. (Classical in substance; R236 is the
case of full-rank slices.)

Consequence for <3,3,3>. For X = u v^T of rank 1, the slice is the bilinear form (Y, Z) -> tr(X Y Z) = v^T Y Z u, whose
B-support is {Y -> v^T Y w : w in F_2^3}, i.e. the rank-one functionals with left factor v (dimension 3), and whose C-support
is {Z -> w'^T Z u}. So if a(X) has weight exactly 3 for X = u v^T, the three b_l on its support are rank-one functionals
v (x) w_l with w_1, w_2, w_3 independent, and the three c_l are w'_l (x) u. Rank-one X with weight exactly 3 therefore
force rank-one factors on the other sides, which is the structure behind Blaser-type arguments.

pequalnp check (round 1084): HEAD 0ead441, 142618 paths; its ProofComplexity front defines Res(+) exactly as
Itsykson-Sokolov (LinEq, LinClause, IsLinResolvent, derivations with weakening; Defs/ProofComplexityLin.lean) and holds
72 statement files; no overlap with item 42.

## 4. Round 1085: weight-profile counting forces nothing

Question: for a decomposition of length r <= 20, must some rank-one X have A-weight exactly 3 (so that the lemma of
Section 3 forces rank-one factors)? Integer program (experiments/s29/r1085_profile.py): minimise the number of rank-one X
with weight exactly 3 subject to wt(X) >= 3 rank(X) and total multiplicity r. The integer program found no feasible
point within 150 s for r = 18, 19, 20 (no information), and its LP relaxation has optimum 0.0000 for r = 19, 20, 22. So
counting with the weight constraints alone does not force any tight rank-one support; any forcing must come from the
B- and C-sides or from substitution. Recorded as F135.

## 5. Round 1086: exact span-search engine; item 42 closed (F136)

experiments/s29/r1086_span.py decides R(S) <= r for an A-slice space S by adding rank-one matrices one at a time to a
canonical (reduced echelon) subspace until dimension r and checking that the result is spanned by its rank-one elements.
Validation: R(<2,2,2>) <= 6 is false and <= 7 is true over F_2 (0.2 s and 2.8 s), the known value 7. Scaling: <2,2,3>
needs 6 additions among 3969 rank-one 6 x 6 matrices and <3,3,3> needs 11 among 261121; without the orbit and
restriction-class reductions of Wang 2026 this is out of reach, and F135 shows that the joint support constraints do not
cut by counting. Item 42 is closed with no route to 21.
