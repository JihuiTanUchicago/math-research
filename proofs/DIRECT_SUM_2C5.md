# s(2 C5) >= 5: a self-contained account

Status: complete (sections 1 to 9). Sections 2 to 5 are hand lemmas with proofs; section 6 is the case table of the
computations; section 9 says what is trusted and what is not proved. Everything is over F2. Formulas are in ASCII.

## 1. Setting and statement

E = F2[a, z_1, ..., z_n] / (a^2, z_1^2, ..., z_n^2): the squarefree polynomial ring. V = span(z_1..z_n) (the "forms").
E_d = homogeneous part of degree d in the z's only (a-free). Two facts used all the time:
 (F1) monomials (squarefree) are a basis of E; if f_1..f_r are independent forms, a linear change of variables makes them
      variables, and E is again squarefree in the new variables (a product of forms with a repeated factor is 0).
 (F2) the square of any element of positive degree is 0 (char 2: (sum m_i)^2 = sum m_i^2 = 0).

For a graph G with edges e = (v, w): T_G = sum_e x_e u_v u_w (a squarefree cubic in the variables x_e, u_v).
C5 is the 5-cycle (5 edge variables, 5 vertex variables); 2 C5 = two disjoint copies, T = T1 + T2 on V = V1 + V2, n = 20.

DEFINITION. s(T) (a-strength) is the least t such that
   a T = sum_{i=1..t} (a l_i + A_i)(a m_i + B_i),   l_i, m_i in V (possibly 0), A_i, B_i in E_2.
Expanding with a^2 = 0, this identity is equivalent to
   (L)  T = sum_i (l_i B_i + m_i A_i),      (S)  sum_i A_i B_i = 0.

THEOREM. s(2 C5) >= 5. (Trivially s(2 C5) <= 2 s(C5) = 6, so s(2 C5) is 5 or 6.)

The proof shows that (L), (S) have no solution with t = 4. It is computer-assisted: hand lemmas reduce the question to a finite
list of linear-algebra computations and 1,196 small Boolean instances.

## 2. Killers and the symplectic picture

Fix t. H = F2^{2t} with basis e_1, e'_1, ..., e_t, e'_t and the alternating form b with b(e_i, e'_i) = 1, all else 0.
Encode a candidate decomposition as
   phi = sum_i (e_i (x) l_i + e'_i (x) m_i)  in H (x) V,      Psi = sum_i (e_i (x) A_i + e'_i (x) B_i)  in H (x) E_2.
Then (L) reads T = b(phi, Psi) (contract the H-factors with b, multiply the other factors), and

LEMMA 2.1. Write Psi = sum_p w_p (x) q_p with w_p in H and q_p in E_2. Then sum_i A_i B_i = sum_{p<p'} b(w_p, w_p') q_p q_p'.
Proof. sum_i A_i B_i is the value on Psi of the quadratic form Q(sum x_i e_i + y_i e'_i) = sum x_i y_i extended to coefficients in
E_2; its polar form is b. So Q(Psi) = sum_p Q(w_p) q_p^2 + sum_{p<p'} b(w_p, w_p') q_p q_p', and q_p^2 = 0 by (F2). QED

COROLLARY 2.2 (gauge). For g in Sp(H, b), (g phi, g Psi) satisfies (L), (S) iff (phi, Psi) does. (Both depend only on b.)

LEMMA 2.3 (killer). K := span of all l_i, m_i. Then T lies in the ideal (K) ("K is a killer"), by (L). Let r = dim K and
f_1..f_r a basis. Then phi = sum_j h_j (x) f_j with h_1..h_r LINEARLY INDEPENDENT in H (the rank of phi as a tensor is r on
both sides). Put W = span(h_j), Q_j := b(h_j, Psi) in E_2. Then (L) is T = sum_j f_j Q_j.

LEMMA 2.4 (arrangements, t = 4, dim H = 8). rad(W) = W cap W^perp has dimension rad <= 8 - r with r - rad even. Up to gauge:
 (r = 8) W = H. With B_jk := b(h*_j, h*_k) (h* the b-dual basis of h), B is a nondegenerate alternating 8 x 8 matrix and
         (S) is  sum_{j<k} B_jk Q_j Q_k = 0.  No other unknowns.
 (r = 7) rad = 1. Choose the basis of K so that h_7 spans rad(W) and h_1..h_6 a complement in W (nondegenerate), and h' in H
         with b(h_7, h') = 1, h' orthogonal to h_1..h_6. Then Psi = sum_{j<=6} h*_j (x) Q_j + h' (x) Q_7 + h_7 (x) R with R in E_2
         FREE, and (S) is  sum_{j<k<=6} B_jk Q_j Q_k + Q_7 R = 0,  B nondegenerate alternating 6 x 6.
 (r = 6, rad = 0) W nondegenerate, W^perp a hyperbolic plane <p, p'>: Psi = sum h*_j (x) Q_j + p (x) R_1 + p' (x) R_2 and
         (S) is  sum_{j<k} B_jk Q_j Q_k + R_1 R_2 = 0,  B nondegenerate 6 x 6, R_1, R_2 free ("one formless pair").
 (r = 6, rad = 2) h_5, h_6 span rad(W): (S) is  sum_{j<k<=4} B_jk Q_j Q_k + Q_5 R_1 + Q_6 R_2 = 0, B nondegenerate 4 x 4.
Proof. dim W^perp = 8 - r and rad(W) is inside it; W/rad(W) carries a nondegenerate alternating form, so r - rad is even. The
normal forms follow by completing a basis of W adapted to rad(W) to a basis of H and applying Lemma 2.1 (the coefficient of a
basis vector of H in Psi is determined by the pairings b(., Psi) with the dual vectors; pairings with vectors outside W are not
constrained by (L): these are the free quadrics). QED
Remark: r <= 5 is impossible for 2 C5 because there is no killer of dimension <= 5 (section 4).

In all cases a change of basis of K changes B by congruence; so "there is a decomposition with killer K" is a statement about
the existence of SOME nondegenerate B (and, for r = 7, some radical direction) with the properties below.

## 3. Graded tests

Fix a killer K with basis f_1..f_r, made variables by (F1); the other n - r variables are "free variables". The K-degree of a
monomial is the number of f's in it. For P in E write P = P^(0) + P^(1) + ... by K-degree. T has no K-degree-0 part.

DEFINITION (forced quadrics). T^(1) = sum_j f_j C_j with C_j in E_2 free of K-variables. For a vector u = (u_j) put
C(u) = sum u_j C_j. (C_j is the image of the j-th dual basis vector under a linear map C: K* -> E_2 / (K).)

LEMMA 3.1. In any decomposition with killer K (notation of 2.3): Q_j^(0) = C_j for all j.
Proof. Take the K-degree-1 part of T = sum f_j Q_j: T^(1) = sum f_j Q_j^(0). The products f_j m (m a K-free monomial) are
distinct monomials, so the coefficients agree. QED

LEMMA 3.2 (first order). Reducing (S) modulo the ideal (K) (i.e. taking K-degree 0) gives, in E/(K):
 (r = 8)          P(B) := sum_{j<k} B_jk C_j C_k = 0, B nondegenerate.
 (r = 7)          P(B) + R^(0) C_7 = 0, B nondegenerate on the six non-radical directions. Basis-free: there is u != 0 and a
                  bivector B on K*/<u> of rank 6 with P(B) in C(u) * E_2 modulo (K). (P(B) is well defined modulo C(u) E_2.)
 (r = 6, rad 0)   P(B) = R_1^(0) R_2^(0), B of rank 6.
 (r = 6, rad 2)   P(B) in C_5 E_2 + C_6 E_2, B of rank 4 on the four non-radical directions.
Proof. Lemma 3.1 and Lemma 2.4. QED

LEMMA 3.3 (ANN). If P = R R' with R, R' in E_2 (in E/(K)), then R P = 0 and R' P = 0.   Proof. (F2). QED
Use: for (r = 6, rad 0) and a given B with P(B) != 0, R_1^(0) and R_2^(0) are nonzero elements of the linear space
Ann_2(P(B)) = {R in E_2/(K) : R P(B) = 0}; one computes this space and tests all pairs in it.

LEMMA 3.4 (second order, r = 8). Write T^(2) = sum_{k<l} f_k f_l tau_kl with linear forms tau_kl in the free variables, and
D_k := sum_j B_jk C_j. A decomposition with killer K and matrix B exists only if there is a SYMMETRIC r x r matrix (s_kl) of
linear forms in the free variables (diagonal arbitrary) with
        sum_k s_lk D_k = sum_{k<l} tau_kl D_k      in E/(K), for every l.                                    (SO)
Proof. Write Q_k^(1) = sum_l f_l q_kl (q_kl linear forms in the free variables; this is the general K-degree-1 quadric).
(L) in K-degree 2: sum_k f_k Q_k^(1) = T^(2), i.e. sum_{k<l} f_k f_l (q_kl + q_lk) = sum_{k<l} f_k f_l tau_kl (using f_k^2 = 0),
i.e. q_kl + q_lk = tau_kl for k < l. All solutions: q_kl = tau_kl [k<l] + s_kl with s symmetric.
(S) in K-degree 1, using 3.1: sum_{j<k} B_jk (C_j Q_k^(1) + Q_j^(1) C_k) = sum_k D_k Q_k^(1) = sum_l f_l (sum_k q_kl D_k) = 0.
The coefficient of each f_l must vanish: sum_k q_kl D_k = 0, which is (SO). QED
Note: (SO) involves B only through the vector D = (D_k) = B C. Matrices B with the same D are equivalent for this test.

LEMMA 3.5 (second order, r = 7). With u the radical direction, B a lift of the bivector to K*, R^(0) = R_p + N where R_p is one
solution of P(B) + R C(u) = 0 and N ranges over Ann(C(u)) := {N in E_2/(K) : N C(u) = 0}: a decomposition exists only if
        sum_k s_lk D'_k = sum_{k<l} tau_kl D'_k   modulo  (C(u), Ann(C(u))) * (linear forms),  for every l,
where D'_k := sum_j B_jk C_j + u_k R_p.
Proof. As 3.4; (S) in K-degree 1 has the extra terms R^(0) Q_u^(1) + R^(1) C(u), where Q_u = sum u_k Q_k is the quadric of the
radical form and R^(1) is a free K-degree-1 quadric. R^(1) C(u) contributes (arbitrary linear form) * C(u) to each coefficient;
N Q_u^(1) contributes (linear form) * N; R_p Q_u^(1) is absorbed into D'. Allowing arbitrary multiples of a basis of Ann(C(u))
is a relaxation, so the condition is necessary. Independence of the lift: replacing B by B + (u wedge w) changes D_k by
u_k C(w) + w_k C(u) and P(B) by C(u) C(w), hence R_p by C(w) (modulo Ann(C(u))) and u_k R_p by u_k C(w): the terms u_k C(w)
cancel and D' changes only by multiples of C(u) and of Ann(C(u)). QED

All these conditions are NECESSARY conditions. A killer/arrangement that fails one of them carries no decomposition.

## 4. Killers of a direct sum

Let T = T1 + T2 with T_i a squarefree cubic in the variables of V_i, V = V1 + V2 (direct).
For a subspace L of V_i: c = T_i mod L is a squarefree cubic on V_i/L; ess(c) := dimension of the smallest subspace X of V_i/L
such that c lies in the subalgebra generated by X (number of essential variables). ess(c) = 0 iff c = 0; a nonzero squarefree
cubic has ess >= 3; if ess = 3 then c = b_1 b_2 b_3 for ANY basis b of that subspace (a product of three linear forms in three
variables equals det * (product of the variables) in the squarefree ring), so every linear automorphism of X preserves c.

LEMMA 4.1 (shape of a killer). Let K be a killer of T, K_i := K cap V_i, c_i := T_i mod K_i. Then K/(K_1 + K_2) is the graph of
an isomorphism phi: X -> Y between subspaces X of V1/K_1, Y of V2/K_2 (dim e), and
   c_1 lies in the subalgebra generated by X,  c_2 in that of Y,  and  c_1 = phi^*(c_2).
In particular ess(c_1) = ess(c_2) <= e, and c_1 = 0 iff c_2 = 0 (iff K_1, K_2 are killers of T1, T2).
Proof. A subspace of a direct sum A + B meeting A and B trivially is the graph of an isomorphism between its projections; apply
this to K/(K_1 + K_2) in V1/K_1 + V2/K_2. Choose bases x_1..x_e of X, x'_j of a complement in V1/K_1, y_i = phi(x_i), y'_j of a
complement in V2/K_2. E/(K) is squarefree in the independent variables x_i (= y_i), x'_j, y'_j, and T becomes
c_1(x, x') + c_2(x, y') = 0. A monomial of c_1 containing some x'_j cannot occur in c_2 and conversely; so both are polynomials
in x alone, and they are equal. QED
Shape of K: (k_1, k_2, e) = (dim K_1, dim K_2, e), dim K = k_1 + k_2 + e.

DATA for T_i = T_C5 (n = 10), exhaustive over all subspaces L of F2^10 (two independent programs for the killer counts):
 killers (c = 0): dim 3: 30;  dim 4: 7,291;  dim 5: 384,851;  none of dim <= 2.
 ess(T mod L):  dim L = 0: 10.   dim 1 (1,023 forms): 7, 8 or 9.   dim 2 (174,251): 3 (exactly 5 subspaces: <u_i, u_{i+2}>,
 two non-adjacent vertices; c = the monomial of the opposite edge), 5, 6, 7 or 8.   dim 3 (6,347,715): 0 (30), 3 (4,285), 5, 6, 7.

PROPOSITION 4.2 (all shapes with dim K in {6, 7, 8}; there is no killer of 2 C5 of dim <= 5).
 Both parts killers (k_i >= 3; X, Y, phi arbitrary):
   dim 6: (3,3,0).   dim 7: (3,4,0), (4,3,0), (3,3,1).   dim 8: (4,4,0), (3,5,0), (5,3,0), (3,4,1), (4,3,1), (3,3,2).
 Both parts non-killers with common m = ess >= 3, m <= e, X containing the essential space E_1, phi(E_1) = E_2:
   e = 3: (2,2,3) [dim 7], (2,3,3), (3,2,3) [dim 8].      e = 4: (2,2,4) [dim 8], with m = 3 (no 2-dim L has m = 4).
 Nothing else.
Proof. By 4.1 either both c_i vanish or neither. Suppose neither, m = ess(c_1) = ess(c_2), so 3 <= m <= e. By the data:
k_i = 0 gives m = 10; k_i = 1 gives m >= 7; k_i = 2 gives m in {3,5,6,7,8}; k_i = 3 gives m in {3,5,6,7}.
 e <= 2: impossible (m >= 3).
 e = 3: m = 3, so k_i in {2, 3}; dim <= 8 leaves (2,2,3), (2,3,3), (3,2,3).
 e = 4: m <= 4 forces m = 3 and k_i >= 2; k_1 + k_2 <= 4 leaves (2,2,4).
 e >= 5: k_1 + k_2 <= 3, so some k_i <= 1 and m >= 7; then e >= 7, k_1 + k_2 <= 1, some k_i = 0, m = 10 > 8 >= e. Impossible.
For dim K <= 5: both killers needs k_1 + k_2 >= 6; neither needs e >= 3 and k_i >= 2, dim >= 7. QED
In the non-killer shapes X must contain the essential space E_1 (Lemma 4.1), phi(E_1) = E_2, and phi restricted to E_1 can be
any of the 168 linear isomorphisms E_1 -> E_2 (each preserves the monomial, see the remark on ess = 3 above).

## 5. Rank criteria when glued forms have zero forced quadric

In the shapes (3,3,1), (3,4,1), (3,3,2) the parts K_1, K_2 are killers and K = K_1 + K_2 + <x_i + y_i>.
LEMMA 5.1. The forced quadric of each glued form g_i = x_i + y_i (in a basis of K consisting of bases of K_1, K_2 and the g_i)
is 0, and the forced quadrics of the forms of K_1 (K_2) are those of T1 on K_1 (T2 on K_2) written in coordinates where the x_i
(y_i) are free variables, with x_i and y_i identified.
Proof. In T2 substitute y_i = w_i + g_i (w_i the shared free variable). A monomial y_i A becomes w_i A + g_i A, and A lies in
(K_2) because T2 does; so g_i only occurs in K-degree >= 2. The rest is the definition. QED

LEMMA 5.2 (bordered alternating matrices). Let B' be an alternating m x m matrix of corank c. There are a d x d alternating A
and a d x m matrix beta such that M = [[A, beta], [beta^T, B']] is nondegenerate iff c <= d and d - c is even.
Proof. Necessity: for v in ker B', M (0, v) = (beta v, 0), so beta is injective on ker B': c <= d. An alternating matrix has
even rank, so m + d and m - c are even, hence d - c is even. Sufficiency: split the m coordinates as N + W' (N = ker B', B'
nondegenerate on W') and the d border coordinates as P + P' with dim P = c. Let beta pair P perfectly with N and vanish
elsewhere, A nondegenerate alternating on P' (possible since d - c is even) and zero on P. Then M is the orthogonal sum of the
hyperbolic space P + N, of (P', A) and of (W', B'): nondegenerate. QED

COROLLARY 5.3. Let r = 8 and suppose the forced quadrics of d basis directions vanish. The kernel of B -> P(B) is
(zero directions) wedge K* + K', where K' is the kernel of P on the other 8 - d quadrics (products with a zero quadric vanish,
so P only sees the lower block B'). Hence a nondegenerate B with P(B) = 0 exists
   for d = 1 (shapes (3,4,1), (4,3,1)): iff K' contains an element of rank 6 (c = 1);
   for d = 2 (shape (3,3,2)): iff K' contains an element of rank >= 4 (c in {0, 2}).
These are exactly the tests in sat/fo341.c (rank == 6) and sat/fo332.c (rank >= 4). Survivors are then passed, with ALL their
nondegenerate first-order solutions, to the second-order test 3.4.
The same reasoning in dimension 7 ((3,3,1): radical direction u) is covered by the general first-order test 3.2 (r = 7), which
was run for all 127 directions u.


## 6. The case table (t = 4)

By 2.3 and 4.2 a 4-pair decomposition has a killer of one of the shapes below. "First order" = Lemma 3.2, "second order" =
Lemma 3.4 / 3.5, run over ALL first-order solutions (grouped into classes with the same D, see the note after 3.4).
Counts are killers or pairs "up to symmetry" (section 8). C5 has 30 killers of dim 3 (5 dihedral representatives; the
"vertex covers" <u_i, u_{i+1}, u_{i+3}> are one orbit of 5), 7,291 of dim 4 (829 representatives), 384,851 of dim 5 (39,827).

 shape            | objects                               | first order                         | second order / final
 (3,3,0) dim 6    | 900 pairs (15 unordered rep pairs)    | see 6.1                             | see 6.1: none
 (3,4,0),(4,3,0)  | 36,455 pairs (5 reps x 7,291)         | computed for all; survivors give    | all 266,804 fail (3.5)
                  |                                       | 266,804 admissible (u, B)           |
 (3,3,1)          | 241,935 killers (15 x 127 x 127)      | 0 admissible (all 127 u each)       | not needed
 (2,2,3)          | 168 killers (4,200 before symmetry)   | 0 admissible                        | not needed
 (4,4,0)          | 344,035 unordered rep pairs           | rank-8 solutions only among       | 45,237,184 classes; 409 pass =
                  |                                       | 17,731 + 5,253 pairs                | 1,196 matrices B: section 7
 (3,5,0),(5,3,0)  | 199,135 pairs (5 x 39,827)            | rank-8 solutions for 635 pairs      | 7,233,240 classes, all fail
 (3,4,1),(4,3,1)  | 33,164,145 killers                    | 42,867 survive (Cor. 5.3);          | 41,871,360 classes, all fail
                  |                                       | 4,210 up to stabilizers             |
 (3,3,2)          | 105,773,220 killers                   | 750 survive (Cor. 5.3)              | 1,152,000 classes, all fail
 (2,3,3),(3,2,3)  | 80,304 killers                        | no nondegenerate solution           | not needed
 (2,2,4)          | 1,291,584 killers                     | no nondegenerate solution           | not needed

Programs: sat/kind3 (killers), sat/ess3 (essential variables), sat/fo7 (first order, r = 7), sat/so8 (first + second order,
r = 8), sat/fo341, sat/fo332 (Cor. 5.3), python drivers r254 to r290. Forced quadrics of glued killers are built by the
substitution of Lemma 5.1 and were compared with a slow generic 20-variable change of basis on samples in every class.

6.1 Dimension 6 (shape (3,3,0), K = K_1 + K_2, six forced quadrics c_1..c_3, e_1..e_3). Two arrangements (Lemma 2.4).
 Radical 0: P(B) = R_1 R_2 with B nondegenerate 6 x 6 (13,888 such B). The 15 products of the forced quadrics are linearly
   independent for every pair, so P(B) != 0. For all 15 x 13,888 = 208,320 cases Ann_2(P(B)) was computed (dimension 0 in most
   cases, at most 7) and every pair R_1, R_2 in it tested: no factorization. Excluded by Lemma 3.3.
 Radical 2: first order (3.2) asks for a 2-dim subspace U of the span of the forced quadrics (651 choices) and a rank-4 B on
   the quotient with P(B) in the ideal of U. Computed for all pairs and all U: solutions exist only if K_1 and K_2 are both
   vertex covers (25 pairs), with U unique (one quadric c_r, e_r from each side) and B block diagonal (c_a c_b + e_a e_b).
   For these the remaining question is exact and finite, as in section 7. By Witt's theorem the tuple (h_1..h_6) is determined
   up to gauge by its Gram matrix, i.e. by (U, B); so there is ONE arrangement per cover pair: forms
   f_1 = u_0 + u_1, f_2 = u_3 (first pair), the same in copy 2 (second pair), and the radical forms u_1, u'_1 each paired
   with no form (for K_i = <u_0, u_1, u_3>; first order was re-verified for exactly this arrangement and fails for a wrong U).
   Exact satisfiability (round 297): unsatisfiable for all 25 cover pairs, and also for all 256 other choices of the
   complement of the radical (redundant by Witt, run as a safeguard). All 281 instances were re-verified with the independent
   encoder and RUP checker (217 by unit propagation alone, the others with proofs of at most 4 clauses).
   An earlier hand argument (a decoupling to a one-copy second-order system, NOTES 6ix) gives the same conclusion and is no
   longer needed.

6.2 Dimension 7 split. First order was computed directly for all 36,455 pairs (three-form rep, four-form killer) and all 127
radical directions u. Admissible (u, B) exist only for (cover, one of 1,791 four-form killers) and (any, four-vertex killer
<u_i,u_j,u_k,u_l>); together 86,016 + 178,400 + 2,388 = 266,804 arrangements, each failing 3.5.

## 7. The 1,196 residual instances (shape (4,4,0))

For 45 rep pairs (involving 9 four-form killers: eight of the form <x_0 + {0, x_3} + {0, u_1} + {0, u_4}, u_0, u_2, u_3> and
the four-vertex killer <u_0,u_1,u_2,u_3>) some nondegenerate B pass first and second order: 409 classes, 1,196 matrices B.
For each, the question "is there a 4-pair decomposition with these forms" is exact and finite: take a Darboux basis of B, which
fixes the eight forms l_i, m_i; the unknowns are the coefficients of the eight quadrics A_i, B_i; (L) is linear and (S) is
quadratic over F2. Each instance is a Boolean satisfiability problem.
 Run 1: own CDCL solver (sat/cdcl8): 1,196 of 1,196 unsatisfiable.
 Run 2 (independent): a separately written python encoder, a proof-logging solver and a separate RUP proof checker (sat/rup):
   1,188 instances are refuted by unit propagation alone on that encoding (no solver trust needed), 8 have checked proofs of
   43 or 70 clauses. Positive controls (known decompositions) come out satisfiable in the same encoder.

## 8. Symmetries

 (a) The dihedral group (order 10) of each copy, acting independently, and the swap of the two copies, preserve T.
 (b) Edge shears x_e -> x_e + u_v for v an endpoint of e preserve T_C5 (the extra term u_v u_v u_w vanishes). With (a) they
     generate a group of order 10,240 per copy. Used only for (3,4,1) and (3,3,2): the stabilizer of K_i in this group acts on
     the classes of the glued vectors.
 (c) For ess = 3 all 168 linear maps of the essential 3-space preserve the cubic (section 4); used to enumerate gluings.
All tests of section 3 are invariant under linear automorphisms of T. This was also tested numerically: random group elements
applied to 20 random objects in each of (4,4,0), (3,5,0), (3,4,1), (3,3,2), and the swap: identical outputs in every case.

## 9. Trust, and what is not proved

Hand: Lemmas 2.1 to 5.3 (proved above) and Witt's theorem in 6.1. No other hand argument is used. Enumerations: the killer counts 30 / 7,291 / 384,851 were obtained by two different algorithms (substitution, and
counting isotropic subspaces of the trilinear form in the dual). Validations: planted true decompositions (for r = 7 and r = 8) pass
every test used; C programs agree with python references on samples.
Not independently reproduced: the code itself. All programs were written in one project by one author (an AI assistant) with
no external review, and only own solvers were available. An independent reimplementation of sections 6 and 7 is the right
check. Round 298: Lemma 3.4 was re-implemented from the statement above in plain python (r298.py, no shared code with sat/so8,
own change of coordinates). Results: all 1,196 matrices of section 7 pass first and second order there too; for 36 of the 45
pairs of section 7 ALL rank-8 first-order solutions were enumerated (110,592 matrices) and the set of second-order passes is
identical to the one from sat/so8; 1,421 random rank-8 solutions on 73 further pairs: identical verdicts. The glued shapes
were not re-tested this way.
The weakest links, in order: (1) correctness of sat/so8 (carries four rows of the table); (2) the symmetry reductions (b);
(3) the glued-shape line builders (compared with a generic conversion on samples only).

NOT PROVED: whether s(2 C5) is 5 or 6; anything about 5-pair decompositions (killers of dimension 9 and 10 occur there);
additivity of s in general; any consequence for complexity lower bounds.

## Auditor revision (2026-11-30, second AI audit, sections 1 to 3 only)

No statement was changed. Record: audits/AUDIT_DIRECT_SUM_2C5.md. Second AI audit of sections 1 to 3: no gap found.
Sections 4 to 9 are not covered by this note. Two clarifications:
 (a) Section 1. Every quadratic element of the squarefree ring in a, z_1..z_n is a l + A with l in V and A in E_2, so s(T) is
     the strength sigma(aT) of MASTER.md. A solution of (L), (S) with t < 4 gives one with t = 4 by adding zero products, so
     excluding t = 4 excludes all t <= 4.
 (b) Lemma 2.4, case (r = 6, rad = 2). The normal form uses vectors h'_5, h'_6 orthogonal to h_1..h_4 with b(h_5, h'_5) =
     b(h_6, h'_6) = 1, b(h_5, h'_6) = b(h_6, h'_5) = 0 AND b(h'_5, h'_6) = 0; then Psi = sum_{j<=4} h*_j (x) Q_j + h'_5 (x) Q_5 +
     h'_6 (x) Q_6 + h_5 (x) R_1 + h_6 (x) R_2. The last condition can always be met (replace h'_6 by h'_6 + h_5 if needed);
     without it (S) would contain an extra term Q_5 Q_6. In Lemma 2.4 "up to gauge" only means a choice of bases.

## Auditor revision (2026-11-30, second AI audit, sections 4 to 9)

No statement was changed. Record: audits/AUDIT_DIRECT_SUM_2C5.md (pass 2). Second AI audit of the hand lemmas of sections
4 and 5 and of the logic of sections 6 to 8: no gap found. The DATA block of section 4, the orbit counts (5, 829, 39,827),
the group of order 10,240 and the first-order claims of 6.1 were recomputed with independent programs and agree. The first and
second order computations in dimensions 7 and 8 and the exact instances were NOT rerun. Two clarifications:
 (a) Section 6, column "objects": the rows use different conventions. (3,4,1): 33,164,145 = 5 x 829 x 127 x 63
     (dihedral representatives on both sides, all gluings). (3,3,2): 105,773,220 = 1,322 x 80,010, where 1,322 = number of
     (representative K_1, plane X of V1/K_1 up to the stabilizer of K_1 in the group of 8(b)) and 80,010 = 5 x 2,667 x 6
     (representative K_2, plane Y, ordered basis of Y). (2,3,3): 80,304 = 478 x 168 with K_1 = <u_0, u_2> and the 478
     dihedral classes of the 4,285 three-dimensional L with ess = 3. (2,2,4): 1,291,584 = 31 x 31 x 168 x 8 for the one
     representative pair K_1 = K_2 = <u_0, u_2>.
 (b) Section 7, "Darboux basis of B": B is the inverse of the Gram matrix (b(h_j, h_k)); if a is the 8 x 8 matrix of the
     coordinates of l_1, m_1, ..., l_4, m_4 in the basis f, then a B a^T = J. So the forms are a Darboux basis of B read as an
     alternating form on K in the basis f (not of the Gram matrix). The instance builder uses this convention.

## Auditor revision (2026-12-18, second AI audit, pass 3: sections 2, 3 as algorithms; rows (2,2,3), (3,4,0); section 7)

No statement was changed. Record: audits/AUDIT_DIRECT_SUM_2C5.md (pass 3). Second AI audit: no gap found. Lemmas 3.2, 3.4
and 3.5 were implemented from the statements by independent programs (audits/scripts/audit_2c5_p3_*.py) and give: row
(2,2,3): 0 admissible on 21,336 pairs (K, u); row (3,4,0): first order as in 6.2, and every admissible (u, B) fails 3.5;
section 7: on each of the 45 pairs the number of nondegenerate first-order solutions passing 3.4 equals the number of
matrices of the list (total 1,196). The other rows of the table and the exact instances were NOT rerun. Two clarifications:
 (a) Lemma 3.5. If C(u) = 0 the module (C(u), Ann(C(u))) * (linear forms) is everything and the condition of the lemma
     holds for every (u, B): the lemma then excludes nothing. This does not occur in its only use: for the shape (3,4,0)
     no first-order admissible (u, B) has C(u) = 0 (all 36,455 pairs checked; dim Ann_2(C(u)) is 1, 5 or 23).
     The lemma holds verbatim in any basis of K and for any lift B (not only in a basis adapted to u).
 (b) Section 6, row (3,4,0), and 6.2. Over the 36,455 pairs (5 representatives x 7,291) the number of first-order
     admissible (u, B) is 610,868 = 180,788 (cover: 178,400 + 2,388) + 4 x 5 x 21,504. The number 266,804 = 180,788 +
     4 x 21,504 counts, for each non-cover representative, only one of the five four-vertex killers of the other copy
     (equivalent under the dihedral group of that copy). Both conventions cover every orbit; all 610,868 fail 3.5.
