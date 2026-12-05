# The polarized Segre tensor has subrank 2 over every field (R190, PENDING AUDIT)

Setting (R189). U = V = F^2, W = U + V. S : W x W -> U (x) V = M_2(F),
S((a, b), (d, c)) = a c^T + d b^T. Up to permuting the indices of each leg this is the 0/1 tensor of the d = 4
support {(0,1,2),(0,3,1),(1,2,0),(1,1,3),(2,0,1),(2,2,2),(3,3,3),(3,0,0)}, which has nu_ind = 2.

**Theorem.** Over every field F, Q(S) = 2. Hence C642 holds for this support over every field.

Q(S) >= 2: the support has an induced 2-matching. We prove Q(S) <= 2.

## 1. Reformulation
Suppose Q(S) >= 3: there are x_i = (a_i, b_i), z_j = (d_j, c_j) in W (i, j = 1, 2, 3) and a linear map
beta : M_2 -> F^3 with beta(S(x_i, z_j)) = delta_ij e_i. Let k span ker(beta) (beta is onto, so dim ker = 1).
For a 2 x 2 matrix Phi write <Phi, N> = sum Phi_rs N_rs and R(Phi) = [<Phi, S(x_i, z_j)>]_{ij} (3 x 3). Then
R(Phi) = A Phi C^T + B Phi^T D^T, where A, B, C, D are the 3 x 2 matrices with rows a_i^T, b_i^T, c_j^T, d_j^T.
The rows of beta are a basis of k^perp = {Phi : <Phi, k> = 0}, and for Phi in k^perp
  R(Phi) = diag(t_1(Phi), t_2(Phi), t_3(Phi))
with t_1, t_2, t_3 linearly independent linear forms on k^perp (the coordinates dual to the rows of beta).
GL_2 x GL_2 acts on everything by (a, b, c, d) -> (g a, h b, h c, g d), S(x, z) -> g S(x, z) h^T, k -> g k h^T,
so we may assume k = I (k of rank 2) or k = E_11 (k of rank 1).

## 2. The determinant of R
R(Phi) = X^T M(Phi) Z with X = [x_1 x_2 x_3], Z = [z_1 z_2 z_3] (4 x 3) and M(Phi) = [[0, Phi], [Phi^T, 0]].
By Cauchy-Binet, det R(Phi) = sum_{I, J} det X_I det M(Phi)_{I,J} det Z_J over 3-subsets I, J. Every 3 x 3 minor
of M(Phi) is divisible by det(Phi) as a polynomial in the entries of Phi, by the following block lemma.

Block lemma (hand proof, round 812). Let M = [[0, P0], [Q0, 0]] or M = [[P0, 0], [0, Q0]] with P0, Q0 of size 2 x 2.
Choose 3 rows I and 3 columns J; split I = I_1 + I_2 (first / second block row) and J = J_1 + J_2. In the anti-diagonal
case the submatrix is, after permuting rows and columns, [[0, P], [Q, 0]] with P = P0[I_1, J_2] and Q = Q0[I_2, J_1];
in the diagonal case it is [[P, 0], [0, Q]] with P = P0[I_1, J_1] and Q = Q0[I_2, J_2]. If P is not square, say it has
more rows than columns, then the rows of the submatrix through I_1 are supported on |J_2| < |I_1| columns and are
dependent, so the minor is 0; the same if Q is not square. If both are square, the minor is +-det P det Q, and their
sizes add up to 3 with each at most 2, so one of them is a 2 x 2 matrix, i.e. P0 or Q0 itself (a 2 x 2 matrix has only
one 2 x 2 minor), and the other is a single entry. With P0 = Phi, Q0 = Phi^T (or P0 = Q0 = Phi for <2,2,2>) every
3 x 3 minor is 0 or +-det(Phi) Phi_rs. Hence det R(Phi) = det(Phi) L(Phi) for a linear form L. Restricted to k^perp:
  t_1 t_2 t_3 = det(Phi)|_{k^perp} * L|_{k^perp}       (identity of polynomials on k^perp).
The left side is a product of three independent linear forms, so it is nonzero.

## 3. k cannot have rank 2
For k = I, k^perp = {Phi_11 + Phi_22 = 0} = {[[a, b], [c, -a]]} and det = -(a^2 + b c), which is irreducible over
every field (if (alpha a + beta b + gamma c)(alpha' a + beta' b + gamma' c) = a^2 + b c then beta beta' = gamma gamma' = 0,
alpha alpha' = 1 and beta gamma' + beta' gamma = 1; if beta != 0 then beta' = 0 and the a b coefficient alpha' beta = 0
forces alpha' = 0, a contradiction; if beta = 0 then beta' gamma = 1, so gamma' = 0 and the a c coefficient
alpha' gamma = 0 again forces alpha' = 0). An irreducible quadric cannot divide a product of linear forms in the
polynomial ring (unique factorization). So k = E_11.

## 4. k = E_11
Now k^perp = {Phi_11 = 0} with coordinates Phi_12, Phi_21, Phi_22 and det = -Phi_12 Phi_21. By unique factorization
Phi_12 and Phi_21 are (up to scalars) two of t_1, t_2, t_3, and L is a multiple of the third. Renumbering the indices
i, t_1 = lambda Phi_12, t_2 = mu Phi_21 and t_3 = p Phi_12 + q Phi_21 + nu Phi_22 with lambda, mu, nu nonzero (the t's are
independent). Write alpha_s, beta_s, gamma_s, delta_s for the s-th columns of A, B, C, D. Evaluating R at E_12, E_21,
E_22:
  (1) R(E_12) = alpha_1 gamma_2^T + beta_2 delta_1^T = diag(lambda, 0, p),
  (2) R(E_21) = alpha_2 gamma_1^T + beta_1 delta_2^T = diag(0, mu, q),
  (3) R(E_22) = alpha_2 gamma_2^T + beta_2 delta_2^T = diag(0, 0, nu).
If u v^T + w y^T has rank 1 then u, w are dependent or v, y are dependent. Apply this to (3).
Case I: alpha_2, beta_2 dependent. The image of (3) is span(e_3), so alpha_2 = s e_3, beta_2 = t e_3 and
s gamma_2 + t delta_2 = nu e_3. In (1) the term beta_2 delta_1^T has zero rows 1, 2, so alpha_1[1] gamma_2 = lambda e_1
and alpha_1[2] gamma_2 = 0: gamma_2 is a nonzero multiple of e_1. In (2) the term alpha_2 gamma_1^T has zero rows 1, 2,
so beta_1[2] delta_2 = mu e_2: delta_2 is a nonzero multiple of e_2. Then s gamma_2 + t delta_2 lies in span(e_1, e_2)
and equals nu e_3, so nu = 0: contradiction.
Case II: gamma_2, delta_2 dependent. The row space of (3) is span(e_3^T), so gamma_2 = s e_3, delta_2 = t e_3 and
s alpha_2 + t beta_2 = nu e_3. In (1) the term alpha_1 gamma_2^T has zero columns 1, 2, so beta_2 delta_1[1] = lambda e_1:
beta_2 is a nonzero multiple of e_1. In (2) the term beta_1 delta_2^T has zero columns 1, 2, so alpha_2 gamma_1[2] = mu e_2:
alpha_2 is a nonzero multiple of e_2. Then s alpha_2 + t beta_2 lies in span(e_1, e_2), so nu = 0: contradiction.
Hence Q(S) <= 2. QED

## Checks
Consistent with the exact finite-field computations (R188): Q < 3 over F_2, F_3 and F_5 for this support. The
divisibility of the 16 minors was first checked with sympy (round 804); since round 812 it is proved by the block lemma
of Section 2, and the factorizations det [[a, b], [c, -a]] = -(a^2 + b c), det [[0, b], [c, e]] = -b c are direct, so the
proof no longer relies on a computer check.

## Method
The argument uses only: (i) on k^perp the restricted pencil R is diagonal, so det R splits into independent linear
forms; (ii) Cauchy-Binet expresses det R through the 3 x 3 minors of the slice pencil of the tensor; (iii) unique
factorization. This "split determinant" constraint applies to every codimension-one restriction (R186), and is a
candidate general tool for Lemma K.

# The 2 x 2 matrix multiplication tensor has subrank 2 over every field (R191, PENDING AUDIT)

Setting. M(x, y) = x_0 y_0^T + x_1 y_1^T in M_2(F), with x = (x_0, x_1), y = (y_0, y_1), x_G, y_G in F^2. This is
X^T Y for the 2 x 2 matrices X, Y with rows x_G^T, y_G^T, i.e. the matrix multiplication tensor <2,2,2> up to a linear
change of variables on one leg (also checked as an explicit index permutation of the 0/1 tensors). It is the second
isomorphism type of d = 4 supports below.

**Theorem.** Q(<2,2,2>) = 2 over every field.

Proof. Same scheme as R190. A restriction to <3> gives x_i = (a_i, b_i), z_j = (c_j, d_j) and k; for Phi in k^perp,
R(Phi) = A Phi C^T + B Phi D^T = diag(t_1, t_2, t_3). Here R(Phi) = X^T M(Phi) Z with M(Phi) = diag(Phi, Phi), whose
3 x 3 minors are all 0 or +-det(Phi) Phi_rs by the block lemma of R190 (diagonal case), so t_1 t_2 t_3 = det(Phi) L(Phi) on k^perp. GL_2 x GL_2
acts by (x_G -> g x_G, y_G -> h y_G), output -> g N h^T, so k in {I, E_11}; k = I is impossible because det restricted to
the traceless matrices is irreducible. For k = E_11, as in R190, after renumbering
  (1) R(E_12) = alpha_1 gamma_2^T + beta_1 delta_2^T = diag(lambda, 0, p),
  (2) R(E_21) = alpha_2 gamma_1^T + beta_2 delta_1^T = diag(0, mu, q),
  (3) R(E_22) = alpha_2 gamma_2^T + beta_2 delta_2^T = diag(0, 0, nu),
with lambda, mu, nu nonzero (alpha_s, beta_s, gamma_s, delta_s the columns of A, B, C, D). By (3), alpha_2, beta_2 are
dependent or gamma_2, delta_2 are dependent. In the first case both are multiples of e_3, so rows 1 and 2 of the left
side of (2) vanish, contradicting mu != 0. In the second case gamma_2, delta_2 are multiples of e_3, so columns 1 and 2 of
the left side of (1) vanish, contradicting lambda != 0. QED

Normalisation, written out (round 813). Let (x_i, z_j, beta) be a restriction of M to <3>: x_i = (x_{i,0}, x_{i,1}),
z_j = (z_{j,0}, z_{j,1}) with x_{i,G}, z_{j,G} in F^2, and beta : M_2(F) -> F^3 linear with
beta(M(x_i, z_j)) = delta_ij e_i. beta is onto (its image contains e_1, e_2, e_3), so ker beta is spanned by one nonzero
k in M_2(F). For g, h in GL_2(F) put g.x = (g x_0, g x_1), h.z = (h z_0, h z_1). Then
M(g.x, h.z) = sum_G g x_G (h z_G)^T = g M(x, z) h^T. Define beta'(N) = beta(g^{-1} N h^{-T}). Then
beta'(M(g.x_i, h.z_j)) = beta(M(x_i, z_j)) = delta_ij e_i, so (g.x_i, h.z_j, beta') is again a restriction to <3>, and
ker beta' = g (ker beta) h^T = span(g k h^T). Every nonzero 2 x 2 matrix is g' D h' with g', h' invertible and
D = I (rank 2) or D = E_11 (rank 1); taking g = g'^{-1}, h^T = h'^{-1} gives ker beta' = span(D). So we may assume
k in {I, E_11}. In the proof, Phi ranges over the annihilator k^perp = {Phi : <Phi, k> = 0} with <Phi, N> = sum Phi_rs N_rs;
for k = I this is the traceless matrices, for k = E_11 it is {Phi_11 = 0}, as used above.

Remark. The border subrank of <2,2,2> is 3 (Strassen 1987; matching upper bound by Kopparty-Moshkovitz-Zuiddam), so
<2,2,2> is an explicit tensor with Q = 2 < border Q = 3.

Literature check (round 812). Kopparty-Moshkovitz-Zuiddam (CCC 2020 / arXiv 2002.09472) determine the border subrank
of <m,m,m> and state that the subrank of the matrix multiplication tensors remains open. Christandl-Gesmundo-Zuiddam,
"A gap in the subrank of tensors" (SIAGA 2023, arXiv 2212.01668), Gesmundo-Zuiddam, "The next gap in the subrank of
3-tensors" (LAA 2025, arXiv 2307.06115), Derksen-Makam-Zuiddam, "Subrank and optimal reduction of scalar
multiplications to generic tensors" (JLMS 2024, arXiv 2205.15168) and "The moment polytope of matrix multiplication is
not maximal" (arXiv 2503.22633) treat asymptotic, generic or border subrank: none computes Q(<2,2,2>) or gives an
explicit tensor with subrank strictly below its border subrank. We found no statement of Q(<2,2,2>) = 2. Caveat: the
claim of novelty rests on these sources and web searches, not on an exhaustive survey (e.g. Strassen 1987/1991 and
Buergisser-Clausen-Shokrollahi were not re-read).

# C642 at d = 4 (R192, PENDING AUDIT)

Exhaustive enumeration (experiments/s22/r805_enum.py): all supports with four a-values of two cells each, every b- and
c-value in at most two cells, no two cells agreeing in two coordinates, connected, tight (LP test) and nu_ind = 2: 60
labeled supports, exactly 2 isomorphism types (permutations within and of the legs): the polarized Segre tensor
(R189, R190) and <2,2,2> (R191). 25 of the 30 randomly sampled supports of round 799 are of the first type and 5 of the
second. Hence on this class Q = 2 = nu_ind over every field; with R135 (nu_ind <= 1) and Lemma F (R172, Q = 4 iff a perfect
induced matching) this gives C642 (Q = nu_ind) for d = 4 on this class over every field.

## Auditor revision (2026-12-05, run 34): R190, R191, R192

Second AI audit (same model family as the author, not an independent human review): no gap found in R190 and R191;
the classification of R192 is reproduced by an independent exact enumeration. Details: audits/AUDIT_SEGRE_SUBRANK_CLAUDE.md.
No statement above is changed; three clarifications.

1. Setting of R190, "up to permuting the indices of each leg": a permutation OF the legs is also needed. With the
   natural coordinates (x-leg a_1, a_2, b_1, b_2; z-leg d_1, d_2, c_1, c_2; output E_11, E_12, E_21, E_22) the support
   of S is {(a_r, c_s, E_rs), (b_s, d_r, E_rs)}, and it is isomorphic to the listed support only after exchanging the
   second and third legs (the output leg of S is the middle leg of the list); with index permutations alone the two
   are not isomorphic (audits/scripts/audit_segre_r210.py and a 3 * 24^3 search). Subrank does not depend on the order
   of the legs, so nothing in the proof is affected.
2. Section 4, "renumbering the indices i": the same permutation is applied to the x_i, to the z_j and to the
   coordinates of F^3 (so that the restriction stays diagonal). The identity t_1 t_2 t_3 = det * L is an identity of
   polynomials (not only of functions, which would be weaker over a finite field) because R(Phi) = diag(t_i(Phi)) is an
   equality of matrices of linear forms on k^perp, and a linear form is determined by its values.
3. R192, "60 labeled supports": the independent enumeration (audits/scripts/audit_r192_enum.py: all 513^2 ordered pairs
   of b- and c-partitions of the 8 cells into blocks of size at most 2, exact rational tightness test) finds 192
   supports in the class with nu_ind = 2, namely 144 of the polarized Segre type and 48 of the <2,2,2> type, all with
   exactly four b-values and four c-values. The number 60 belongs to the deduplication convention of r805_enum.py,
   which is not stated in the text; the conclusion (exactly 2 isomorphism types) is the same. The last sentence of
   R192 also depends on R135 and R172, which were not audited in this pass.
