# Private-value supports (queue item 30, from round 962)

C962: if every support cell of a 3-tensor has a private value (a coordinate value used by no other cell), is
Q = nu(supp) over every field? Q >= nu always (every matching is induced). Known Q <= nu: characteristic 2 (R226), all
private values in one coordinate ([Sub] Theorem det / R119), every value in at most two cells (R143). Open core: C572 for
graph tensors T_G of maximum degree 3 when 2 is invertible.

## Round 963: exact decomposition model
r963_gfp.py (experiments/s24). A restriction of T_G to <q> is a decomposition <q> = sum_e x_u (x) x_v (x) c_e (factors
ordered by the colours of u, v and the remaining colour), x_w in F_p^q per vertex (possibly zero; first nonzero entry
normalised to 1 by rescaling c_e), c_e in F_p^q free per edge (round 609). One-hot SAT encoding over F_p (products and
running sums mod p), S_q broken by sorting the first vertex vector.
Sanity: triangle Q = 1 (F3, F2), path P3 Q = 1, C5: Q >= 2 true and Q >= 3 false over F3 (Q = nu = 2).
Prism C3 x K2 (cubic, nu = 3, 9 edges, parts of size 5): over F2, Q >= 4 false in 1.4 s (as R226 predicts); over F3,
Q >= 4 undecided after 440 s (5172 variables). The model with this symmetry breaking is too slow at q = 4 over F3.
Next: stronger normalisation (the target torus and the S_q action on all vertex vectors, e.g. fix a maximum matching's
vertex vectors as unit vectors up to the residual group), or a proof of the pinning lemma for the prism.

## Round 964: numerical evidence over R
r964_lm.py (trust-region least squares on all vertex and edge vectors, real numbers, random starts): sanity checks
triangle q = 2 (best residual 0.707, no solution, Q = 1), C5 q = 3 (0.707, Q = 2), prism q = 3 (solution, residual
1.9e-11 after 3 starts). Prism q = 4: best residual 1.00 over 150 starts (459 s), i.e. the optimiser reaches a
restriction onto <3> and misses one diagonal entry; numerical evidence that Q_R(T_prism) = 3 = nu. (Block coordinate
descent r964_als.py is unreliable: it did not even find the q = 3 solution in 60 starts.) Over F3 still undecided.
pequalnp recheck: ede8eb3, 112143 paths, 0 name matches.

## Round 965: reduction to factor-critical components; the prism over F3
R228. Over every field, deleting the slice of a vertex v of G lowers Q(T_G) by at most one (R220 with a slice-rank-one
summand); if v lies in every maximum matching, it also lowers nu by one. Iterating, Q(T_G) <= (nu(G) - nu(F)) + Q(T_F)
where F is obtained by deleting such vertices until none is left; then every vertex of F is missed by some maximum
matching, so every component of F is factor-critical (Gallai's lemma). Hence C572 (over a field) follows from
Q(T_F) <= nu(F) for disjoint unions F of factor-critical graphs, i.e. from (a) the factor-critical case and (b)
additivity of Q over direct sums of such tensors.
Prism over F3: deleting vertex 0 leaves a 5-vertex factor-critical graph (triangle 3,4,5 plus the path 4-1-2-5) with
nu = 2; exact SAT (r963_gfp.py, 'prism-v0'): Q >= 3 false over F3 (2.2 s; sanity: Q >= 2 true, and Q >= 3 false over
F2), so Q_F3(T_prism) <= 1 + 2 = 3 = nu. Over F5 the 5-vertex question is undecided after 270 s.
Note on the m(T) bound: with one free factor the determinantal bound of [Sub] gives only m_f >= nu, and it is not tight
already for the triangle (m_3 = 2 > nu = 1), so it cannot settle the factor-critical case.

## Round 966: data limit and closing (F130)
Ear step: for an odd ear with k interior vertices the slice and R220 tools give Q(T_G) <= Q(T_{G'}) + k/2 + 1, one more
than needed. Exact data over F3 (r966_fc.py, r966_f3.txt): factor-critical graphs with 3 and 5 vertices (4 instances)
have Q = nu; all 7-vertex factor-critical graphs (6 instances) and disjoint unions with 8 and 10 vertices (2) time out
at q = nu + 1 within 60 s. Item 30 closed (F130). pequalnp recheck: 7a6d7c1, 112448 paths, 0 name matches.

Independent review of R228 (round 968, proofs/REVIEW_R228_AGENT.md): all four claims correct. Fixes: the slice step uses
the sum form of R220 (<r> = B + C with sr(C) <= 1 gives <r-1> <= B); the remaining tensor is T_{G-v} up to zero slices;
isolated vertices count as factor-critical; the reduction keeps maximum degree 3; the sorting normalisation in
r963_gfp.py is justified by S_q and the torus of <q>, not by permutations and vertex rescaling alone. The reviewer's
unnormalised restriction model confirms Q_F3(T_{prism-v0}) = 2 (Q >= 3 false in 23 s) and agrees with r963_gfp.py on 141
random small instances (experiments/s24/review_r228).

## Auditor revision (2026-12-05, second AI audit, run 50)
No statement changed. Verdict: second AI audit: no gap found for R228 (audits/AUDIT_PRIVATE_VALUE_CLAUDE.md). Data
supplement (auditor computation, not a status change): with an exact enumeration that needs no SAT solver
(audits/scripts/audit_subrank_full_third.c: for a tensor with third side q, <q> <= T iff some A_1, A_2 make all
third-direction slices A_1 T_c A_2^t diagonal with an invertible matrix of diagonals; rows of A_1 over projective points,
kernels and Rado's condition for A_2), Q(T_{prism-v0}) >= 3 is false over F_2, F_3, F_5 and F_7. So the question left
"undecided over F5" in round 965 is decided by this computation: Q(T_{prism-v0}) = 2 and hence Q(T_prism) = 3 = nu over
F_5 and F_7 as well (by R228's slice step), subject to the usual caveat that this is one AI-written program; its controls
are listed in the audit file. The same program confirms triangle Q = 1 and C5 Q = 2 over F_2, F_3, F_5, F_7.
