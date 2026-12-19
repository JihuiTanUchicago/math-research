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

## Round 883: the singular case at r = n^2 - n is impossible (R215)

Claim (any field, n >= 3). In a restriction of <n,n,n> to <n^2 - n>, the space V (row space of beta, dim n^2 - n) is
not a space of singular matrices. Equivalently (Dieudonne's equality case) V has no common kernel vector and no common
left kernel vector.

Proof. A restriction over F stays a restriction over the algebraic closure, so let F be algebraically closed.
Suppose Phi u = 0 for all Phi in V; dim{Phi : Phi u = 0} = n^2 - n = dim V, so V equals this space; after a change
of basis (normalisation as in R211) u = e_n and V = {[Phi' 0] : Phi' in M_{n x (n-1)}}. Then for Phi in V,
<Phi, M(x, z)> = sum_G x_G^T Phi' z'_G with z' the first n - 1 coordinates, so
R(Phi) = X^T diag(Phi', ..., Phi') Z' with Z' square of size r = n(n-1), and R(Phi) = diag(t_1, ..., t_r) with t_k a
basis of V*. By Cauchy-Binet, det R = det Z' * sum_S det(X^T[:, S]) det(D[S, :]), D = diag(Phi', ..., Phi')
(n^2 x n(n-1)); D[S, :] is nonzero only if S takes n - 1 rows from each block, and then det D[S, :] is a product of
maximal minors m_i(Phi') (delete row i). Hence t_1 ... t_r = P(m_1, ..., m_n) for a polynomial P, a nonzero
polynomial invariant under Phi' -> Phi' g, g in SL_{n-1}. By unique factorisation SL_{n-1} permutes the lines
<t_k>; a connected group acting on a finite set acts trivially, so t_k(Phi' g) = chi_k(g) t_k(Phi') with a character
chi_k of SL_{n-1}, which is trivial. An SL_{n-1}-invariant linear form on M_{n x (n-1)} vanishes (for n - 1 >= 2,
SL_{n-1} is transitive on nonzero vectors f, so Phi' = e_a f^T gives a linear form in f constant on nonzero vectors).
So t_k = 0: contradiction. The left kernel case is the transpose. QED.

Corollary. Q(<n, n, n-1>) <= n(n-1) - 1 for n >= 3 over every field (the same computation with V the whole space
M_{n x (n-1)}; the matrix multiplication tensor <n, n, n-1> is the quotient). Literature not yet checked.

Remaining for Q(<4,4,4>) <= 11: the non-singular case, det|_V nonzero of degree 4 on a 12-dimensional V; there t_1...t_12
is a polynomial in all minors of Phi (sizes summing to 12 over 4 blocks), with no group invariance available.
Note: the corollary Q(<n,n,n-1>) <= n(n-1) - 1 is probably implied by geometric-rank bounds for rectangular matrix
multiplication (KMZ treat square matrix multiplication; a rectangular formula was not found in a short search,
round 883); the value of R215 is the singular case of r = n^2 - n for square matrix multiplication.

## Round 884: structure of det R on V at r = n^2 - n (non-singular case)

Let r = n^2 - n, D(Phi) = diag(Phi, ..., Phi) (n blocks), R(Phi) = X^T D(Phi) Z on V, R = diag(t_1..t_r).
(1) Rank drop. If rank Phi <= n - 2 then rank D(Phi) <= n(n-2) < r, so t_1 ... t_r vanishes on V cap {rank <= n-2}.
    Each irreducible component of V cap {rank <= n-2} (dimension >= r + n(n+4)/... >= 2 dim V - n^2 ... e.g. >= 8 for
    n = 4) lies in some hyperplane {t_k = 0}.
(2) Rank n - 1. If rank Phi = n - 1 with ker Phi = <u> and image v^perp, then D(Phi) has rank exactly r, kernel
    F^n (x) u and image F^n (x) v^perp, and det R(Phi) = 0 iff
        col(Z) meets F^n (x) u   or   col(X) meets F^n (x) v.
    (D = P Q with P: n^2 x r spanning F^n (x) v^perp, Q: r x n^2 with kernel F^n (x) u; det R = det(X^T P) det(Q Z).)
    The bad kernels Y_Z = {u : col(Z) cap (F^n (x) u) != 0} form the zero set of det[Z | I (x) u], a form of degree n
    in u (or all of P^{n-1}); dually Y_X for v.
    Consequence: on the rank-(n-1) part of {det = 0} in V, the union of the hyperplanes t_k = 0 is exactly the set of
    Phi whose kernel lies in Y_Z or whose cokernel lies in Y_X.
(3) This is a characterisation, not yet an obstruction; it must hold for the n = 3, r = 6 restriction (Q = 6). Next:
    compute Y_Z, Y_X for the explicit n = 3 restriction (induced matching), see which hyperplanes t_k = 0 meet
    {det = 0} in which kernel/cokernel loci, and look for a count (degrees: det|_V has degree n, Y_Z degree n) that
    works at n = 3 but fails at n = 4.

## Round 885
(a) n = 3 explicit restriction (induced matching): V = matrices supported on the 6 used output entries,
    Phi = [[a,0,f],[b,d,0],[0,c,e]], det|_V = ade + bcf (not a product of linear forms), t-product = abcdef.
    So the non-singular case genuinely occurs at n = 3 with det|_V irreducible; no constraint of the form
    "det|_V splits" is available. The rank-(n-1) characterisation of round 884 gives no count that distinguishes
    n = 3 from n = 4 that I could find; route A is stalled (not yet recorded as failed; budget runs to round 892).
(c) Route C started: experiments/s22/r885_search.py (local search over F_2; X_i, Z_i sums of s rank-one terms;
    success iff the diagonal products X_i^T Z_i are independent modulo K = span of off-diagonal products).
    Sanity: n = 3, q = 6, s = 1 found in 7 s (seed 1); s = 2, 60 s: best 5. n = 4, q = 10: s = 1, 180 s: best 5;
    s = 2, 230 s: best 2. The search is too weak (it should at least reach 9 = the induced matching); next: test
    q = 9, switch to simulated annealing or a SAT encoding of the rank-one ansatz N_ij = (a_i.c_j) b_i d_j^T.

## Round 886 (route C)
experiments/s22/r886_anneal.py: simulated annealing over F_2, rank-one ansatz (s = 1), started from the size-9 induced
matching plus a random 10th pair. Sanity q = 9: found at once (the matching itself). q = 10, 240 s, seed 2: best
score 793 = rank gap 8 with off-diagonal span of rank 7 (r886_anneal_q10.txt); no restriction to <10> found. The
annealing leaves the matching (gap 9) for worse states, so the temperature schedule is too hot; next: freeze the 9
matching pairs and search only the 10th pair plus single-pair moves, then s = 2.

## Round 887 (route C)
Observation: keeping the 9 induced-matching pairs fixed, the off-diagonal span already has rank 7 = 16 - 9 (all unused
entries), so adding a 10th pair can never work; a restriction to <10> must change the matching pairs themselves.
Exact SAT encoding of the rank-one ansatz (experiments/s22/r887_sat.py: variables a_i, b_i, c_i, d_i in F_2^n and beta;
beta(N_ij) = delta_ij e_i with N_ij = (a_i.c_j) b_i d_j^T, Tseitin XOR chains). Sanity: n = 3, q = 6 SAT in 0.2 s;
n = 4, q = 9 SAT in 0.8 s. n = 3, q = 7 (must be UNSAT by R212) and n = 4, q = 10 did not finish within the outer
time limit (no result line; pysat's CaDiCaL ignores interrupt, so the 180 s/300 s budget was not enforced). Next: use
a conflict budget or a solver with interrupt, add symmetry breaking (GL_n x GL_n normalisation of a_1, b_1, ...).

## Round 888 (route C)
Symmetry breaking added to r887_sat.py (a_0 = b_0 = d_0 = e_0; solver selectable). n = 3, q = 7 (UNSAT by R212):
no answer within 240 s; n = 4, q = 10: no answer within 490 s (r888_sat_n4q10.txt). The direct encoding with beta as
unknowns is too hard even for the known-UNSAT n = 3 case, so a negative answer at n = 4 is out of reach this way.
Possible reformulation for next round: eliminate beta (the condition is that the q diagonal products are independent
modulo the span K of the off-diagonal products, i.e. dim(K + D) - dim K = q), and enumerate the inner-product pattern
P = A C^T (rank <= 4 over F_2, P_ii = 1) up to symmetry, then solve for b, d per pattern.

## Round 892: review of R215 (proofs/REVIEW_R215_AGENT.md)
Correct, with one fixable gap (the stabiliser of a factor line is Zariski closed of finite index, hence contains the
identity component). But R215 is equivalent to Q(<n,n,n-1>) < n(n-1), which has a direct proof (bijective maps on the
two n(n-1)-dimensional factors force a rank-one slice combination, while slices are Y^T (x) I_{n-1}) and is superseded
by KMZ Theorem 6.1: Q(<n-1,n,n>) <= n(n-1) - floor((n-1)^2/4) (5, 10, 16 for n = 3, 4, 5). The round-883 statement
"a rectangular formula was not found" was wrong. Reviewer's extra data: 4 <= Q(<3,3,2>) <= 5 over every field; F_2
SAT for r = 5 undecided in 500 s.
Lesson: a literature check on the corollary before registering would have caught this (KMZ Section 6).

## Auditor revision (2026-12-05, second AI audit, recurring audit session, checklist item 26c-5a)

Nothing above was changed. Verdict for R215 (round 883) and for the statements of rounds 881, 882, 884, 885 (a):
second AI audit: no gap found. Remarks (details and tests: audits/AUDIT_MMN_N4_CLAUDE.md, audits/scripts/audit_mmn_n4.py).
1. Order of the reductions in the proof of R215. Dieudonne's equality case must be applied over F itself (to get u in
   F^n with V = {Phi : Phi u = 0}); only then extend scalars. A space of singular matrices over a finite field need
   not stay singular over the closure, so the two sentences of the proof cannot be exchanged. For linear subspaces the
   equality case holds over every field; for n = 3 over F_2 the auditor confirmed it exhaustively (788035 subspaces of
   dimension 6 in M_3(F_2); exactly 14 consist of singular matrices: 7 common kernels, 7 common cokernels).
2. "A connected group acting on a finite set acts trivially" (the point of the round 892 review): alternatively no
   topology is needed. SL_{n-1}(F) is a perfect group for an algebraically closed F and n - 1 >= 2, the image of the
   permutation action on the r lines is a finite group, and the kernel N is a normal subgroup of finite index; since
   PSL_{n-1}(F) is an infinite simple group, N is everything. The direct proof of round 892 (slice ranks) needs none
   of this.
3. Round 884 (1): the dimension bound is garbled in the text. Correct statement: over an algebraically closed field
   every irreducible component of V cap {rank <= n - 2} has dimension >= dim V - 4 = n^2 - n - 4 (the locus
   {rank <= n - 2} has codimension 4 in M_n and both are cones through 0), i.e. >= 8 for n = 4.
4. Round 884 (2) uses that Z and X have rank r; this holds in a restriction (sum_j c_j z_j = 0 implies
   c_i e_i = sum_j c_j beta(M(x_i, z_j)) = 0).
5. Not checked by the auditor: the search data of rounds 885 (c) to 888 (author's scripts need pysat) and the rank 7
   observation of round 887 for the specific matching of the script.

## Auditor note (run 297, 2026-12-19, second AI audit, pass 2, checklist item 26c-5a)

Nothing above was changed. Verdict of pass 2: second AI audit: no gap found. Details and tests:
audits/AUDIT_MMN_N4_CLAUDE.md (pass 2), audits/scripts/audit_mmn_n4_pass2.py.
1. A third proof of R215 (round 883), shorter than the two above, with no group theory and no Cauchy-Binet.
   After Dieudonne (applied over F, remark 1 of pass 1) V = {[Phi' 0]}, and R(Phi) = X^T diag(Phi', ..., Phi') Z'
   = diag(t_1, ..., t_r) on V with r = n(n-1). For every Phi, rank R(Phi) <= rank diag(Phi', ..., Phi')
   = n rank(Phi'). Take Phi' = a b^T (a in F^n, b in F^(n-1)): at most n of the values t_k(a b^T) are nonzero,
   and r = n(n-1) > n for n >= 3, so the product t_1(a b^T) ... t_r(a b^T) vanishes for all (a, b). Over an
   infinite field (extend scalars after Dieudonne; a restriction stays a restriction) the product is then the
   zero polynomial in (a, b), so one bilinear form t_k(a b^T) is identically zero; rank-one matrices span
   M_{n x (n-1)}, so t_k = 0, a contradiction. This is the "rank drop" of round 884 (1) used at rank one.
2. Round 887, first sentence (not reproduced in pass 1): confirmed for the matching IM4 of r886_anneal.py. The 9
   diagonal products are 9 distinct unit matrices and the off-diagonal products are exactly the 7 other unit
   matrices, so the off-diagonal span has rank 7 = 16 - 9 and a 10th pair cannot be added.
3. Round 892, quoted values: n(n-1) - floor((n-1)^2/4) = 5, 10, 16 equals the codimension of {(X, Y) : XY = 0}
   for the format <n-1, n, n> (dimension max_r r(e+h-r) + (h-r) l, computed by the auditor; over F_2 the point
   count for <2,3,3> is 2192 = 1 + 21 * 64 + 42 * 8). That this codimension (geometric rank) bounds Q is the
   cited theorem of Kopparty-Moshkovitz-Zuiddam, still not read by the auditor. "4 <= Q(<3,3,2>)": the support
   of <3,3,2> has induced matching number exactly 4 (complete search).
4. Still not checked: search logs of rounds 885 (c), 886, 887 (SAT part), 888 (pysat not available).
