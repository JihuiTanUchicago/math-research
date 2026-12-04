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
of M(Phi) is divisible by det(Phi) as a polynomial in the entries of Phi (all 16 minors checked by sympy; it also
follows from rank M(Phi) = 2 rank Phi). Hence det R(Phi) = det(Phi) L(Phi) for a linear form L. Restricted to k^perp:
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
divisibility of the 16 minors and the factorizations det|_{I^perp} = -(a^2 + b c), det|_{E_11^perp} = -b c were checked
with sympy (round 804).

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
3 x 3 minors are all divisible by det Phi (checked by sympy), so t_1 t_2 t_3 = det(Phi) L(Phi) on k^perp. GL_2 x GL_2
acts by (x_G -> g x_G, y_G -> h y_G), output -> g N h^T, so k in {I, E_11}; k = I is impossible because det restricted to
the traceless matrices is irreducible. For k = E_11, as in R190, after renumbering
  (1) R(E_12) = alpha_1 gamma_2^T + beta_1 delta_2^T = diag(lambda, 0, p),
  (2) R(E_21) = alpha_2 gamma_1^T + beta_2 delta_1^T = diag(0, mu, q),
  (3) R(E_22) = alpha_2 gamma_2^T + beta_2 delta_2^T = diag(0, 0, nu),
with lambda, mu, nu nonzero (alpha_s, beta_s, gamma_s, delta_s the columns of A, B, C, D). By (3), alpha_2, beta_2 are
dependent or gamma_2, delta_2 are dependent. In the first case both are multiples of e_3, so rows 1 and 2 of the left
side of (2) vanish, contradicting mu != 0. In the second case gamma_2, delta_2 are multiples of e_3, so columns 1 and 2 of
the left side of (1) vanish, contradicting lambda != 0. QED

Remark. The border subrank of <2,2,2> is 3 (Strassen 1987; matching upper bound by Kopparty-Moshkovitz-Zuiddam), so
<2,2,2> is an explicit tensor with Q = 2 < border Q = 3; we did not find the value Q(<2,2,2>) = 2 stated in the
literature we checked.

# C642 at d = 4 (R192, PENDING AUDIT)

Exhaustive enumeration (experiments/s22/r805_enum.py): all supports with four a-values of two cells each, every b- and
c-value in at most two cells, no two cells agreeing in two coordinates, connected, tight (LP test) and nu_ind = 2: 60
labeled supports, exactly 2 isomorphism types (permutations within and of the legs): the polarized Segre tensor
(R189, R190) and <2,2,2> (R191). 25 of the 30 randomly sampled supports of round 799 are of the first type and 5 of the
second. Hence on this class Q = 2 = nu_ind over every field; with R135 (nu_ind <= 1) and Lemma F (R172, Q = 4 iff a perfect
induced matching) this gives C642 (Q = nu_ind) for d = 4 on this class over every field.
