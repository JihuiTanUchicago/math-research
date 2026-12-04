# Q(<4,4,4>): setup for queue item 14 (round 881)

Known: 9 <= Q(<4,4,4>) <= 12 (R213 induced matching; R211 = n^2 - n = 12 = ceil(3n^2/4), KMZ). Border subrank 12.

## What the split-determinant method of R211 gives at n = 4, r = 12
Setup as in R211: a restriction to <r> gives V = row space of beta, dim V = r, and on V the r x r matrix
R(Phi) = X^T diag(Phi,...,Phi) Z equals diag(t_1,...,t_r) with independent linear forms t_k on V.
Step 1 (Cauchy-Binet, minors of diag(Phi,..,Phi) of size r): for r > n^2 - n... the divisibility det(Phi) | det R(Phi)
used r >= n^2 - n + 1. At r = n^2 - n = 12 one must recheck which r x r minors of the block matrix are divisible by
det Phi (a minor using k_s rows and l_s columns in block s vanishes unless k_s = l_s; divisibility by det Phi needs
some block with k_s = n, i.e. at most n - 1 rows missing from... ): with 16 - 12 = 4 rows and 4 columns deleted out of
4 blocks of size 4, a minor can avoid every full block (delete one row and one column in each block), so det Phi
need not divide det R. Step 1 fails at r = 12.
Step 2 also fails: dim V = 12 = n^2 - n allows singular spaces (Dieudonne equality case: common kernel vector or
common image hyperplane), so det|_V may vanish identically.

So an upper bound 11 needs a new idea. Candidate routes:
(A) Minor structure: det R = sum over choices (Cauchy-Binet) of products of 3x3-type minors of Phi (one row and one
    column deleted per block): det R(Phi) = sum_{I,J} c_{I,J} prod_s M_{I_s,J_s}(Phi) with M the (n-1)-minors, i.e.
    entries of adj(Phi). On V, t_1...t_12 = F(adj Phi) restricted; adj Phi restricted to V is a degree-3 map.
    Factorisation constraints of t_1...t_12 against cofactor polynomials may exclude r = 12.
(B) Computation over F_2: exclude a restriction <4,4,4> -> <12> (and find <10> or <11>) by search. The space is large:
    K = V^perp has dimension 4 in M_4(F_2) (orbits of 4-dimensional subspaces under GL_4 x GL_4); for each, solve for
    x_i, z_j in (F_2^4)^4 with <Phi_k, M(x_i,z_j)> = delta_ij delta_ik pattern. The reviewer's search7.c
    (experiments/s22/review873_mmn/) handles n = 3, r = 7 (17 orbits); n = 4 needs orbit enumeration first.
(C) Lower bound: search for a restriction to <10> over F_2 or Q with structured x_i, z_j (e.g. invariant under a
    cyclic group), starting from the induced matching of size 9.
Plan: (B) orbit count first (Burnside estimate), then decide between (A) and (C).

## Round 882 checks
- Step 1 at n = 4, r = 12 (experiments/s22/r882_div.py, F_10007, random X, Z, random Phi of rank <= 3): det R(Phi)
  nonzero at singular Phi in 20/20 trials, so det Phi does not divide det R(Phi) at r = 12 (confirmed). Controls:
  n = 4, r = 13: 0/20; n = 3, r = 7: 0/20 (divisibility holds, as in R211); n = 3, r = 6: 20/20.
- Route B size: the number of 4-dimensional subspaces of M_4(F_2) is 914807651274739 and |GL_4(F_2)|^2 = 406425600,
  so there are at least 2,250,862 orbits (orbit-stabilizer); exhaustive orbit search as for n = 3 (17 orbits) is not
  feasible naively. Route B must use extra structure (e.g. the singular-space dichotomy of Dieudonne at dim 12, which
  forces V or its complement into a small number of shapes in the singular case).
