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
