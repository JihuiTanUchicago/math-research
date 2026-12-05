# Characteristic-p term-rank bounds for subrank (queue item 32, from round 970)

## Theorem (R229)
Let d >= 3 be odd, F a field of characteristic p > 0, T a d-tensor over F, and f a coordinate. Let nu^{(p)}_f(supp T) be
the largest number of support cells that are pairwise distinct in every coordinate other than f and in which every value
of coordinate f occurs at most p - 1 times. Then Q(T) <= BQ(T) <= min_f nu^{(p)}_f(supp T).
For p = 2 this is R226 (multiplicity 1, all coordinates distinct). In characteristic 0 there is no multiplicity bound and
the statement is the one-free-factor bound Q <= m(T) of [Sub] (Theorem det); for even d the bound nu(supp T) holds over
every field (Amanov-Yeliussizov invariance, term-rank paper). So the characteristic interpolates between the two.

Proof. Take f = 1 (reorder factors). Write Det for Cayley's first hyperdeterminant (signs in factors 2..d). Factors
2..d obey Cauchy-Binet in every characteristic (term-rank paper, Lemma 2.1, factor k >= 2). In factor 1, for
S = (A x I x ... x I)X, Det(S) = sum_phi prod_i A[i, phi(i)] N(phi) with
N(phi) = sum_{sigma_2..sigma_d} prod_k sgn(sigma_k) prod_i X[phi(i), sigma_2(i), ..., sigma_d(i)]. The group
G_phi = prod over fibres of phi of the symmetric groups acts freely on (sigma_2, ..., sigma_d) by simultaneous right
composition; it preserves the product (rows in one fibre read the same slice) and multiplies the sign by
sgn(g)^{d-1} = 1 (d odd). So N(phi) = |G_phi| * (sum over orbit representatives), and |G_phi| = prod m_j! is 0 in F
iff some fibre has size m_j >= p. Hence, if <q> = (A_1 x ... x A_d) T, then
1 = Det(<q>) = sum_{J_2..J_d} prod_{k>=2} det A_k[:, J_k] sum_{phi with fibres < p} prod_i A_1[i, phi(i)] N_J(phi),
so some N_J(phi) with all fibres of size < p is nonzero, i.e. some term prod_i T[phi(i), j^{(2)}_{sigma_2(i)}, ...] is
nonzero: q support cells, pairwise distinct in coordinates 2..d, with every coordinate-1 value used at most p - 1 times.
Border subrank: run the identity over F(eps) as in the term-rank paper (Det(eps^h Y) = eps^{hq} Det(Y)).

Checks. The first-factor identity (only phi with fibres < p survive) on random instances (r970_charp.py): p = 3, 60
samples (q = 2, 3, n <= q + 2), 0 mismatches; p = 5, 40 samples; p = 2, 40 samples; 0 mismatches.

Sharpness example. The even cube E_3 (F[Z/2]) over F_3: Q = 2; nu = 1, but nu^{(3)}_1 = 2 (two cells with distinct
(b, c) and first coordinate used twice), so the bound is attained where the characteristic-2 bound fails.

Literature. Glynn (Bull. Austral. Math. Soc. 57 (1998)) constructs p-modular invariants det_p of hypermatrices; the
multiplicity-(p-1) phenomenon is plausibly related; full text not yet read (needs a fetch approval).
