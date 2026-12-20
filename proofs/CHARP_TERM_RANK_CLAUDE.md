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
samples (q = 2, 3, n <= q + 2), 0 mismatches; p = 2, 40 samples, 0 mismatches. (The p = 5 run tests nothing, since
q <= 3 < p excludes no map.)

Sharpness example. The even cube E_3 (F[Z/2], all coefficients 1) over F_3: Q = 2 = min_f nu^{(3)}_f, while the
bound nu = 1 fails over F_3; so the characteristic-3 bound is attained.

Literature. Glynn (Bull. Austral. Math. Soc. 57 (1998)) constructs p-modular invariants det_p of hypermatrices; the
multiplicity-(p-1) phenomenon is plausibly related; full text not yet read (needs a fetch approval).

## Round 971: a sharpness family for every odd prime (R230)
Let m >= 2 be even and p a prime with m | p - 1, and let T_m be the structure tensor of the group algebra F_p[Z/m]
(cells (a, b, a + b mod m)). Then Q(T_m) = m = nu^{(p)}_3(supp T_m) while nu(supp T_m) <= m - 1.
- Q = m: F_p contains a primitive m-th root of unity, so F_p[Z/m] is isomorphic to F_p^m and its structure tensor is
  equivalent to <m>.
- nu^{(p)}_3 = m: for any permutation sigma of Z/m the cells (a, sigma(a), a + sigma(a)) are distinct in coordinates
  1, 2, and each sum value occurs at most m <= p - 1 times; m is also an upper bound (format m).
- nu <= m - 1: a full set of coordinate-distinct cells is a transversal of the Cayley table of Z/m (a complete
  mapping), which does not exist for cyclic groups of even order (parity argument; Maillet 1894, Paige 1947, Hall-Paige 1955).
So the characteristic-p bound is attained with a gap of one over the characteristic-2-type bound nu, for every odd p
(take m = 2: the even cube; m = 4 for p = 5, ...). For p = 2 no even m divides p - 1, consistent with R226.

Literature (round 971): Glynn's det_p (Bull. Austral. Math. Soc. 57 (1998) 479-492) is a multiplicative invariant of all
hypercubes over fields of characteristic p ('third hyperdeterminant', Wikipedia); its formula could not be checked
without the full text, so the relation to R229 remains open.

Independent review of R229 (round 971, proofs/REVIEW_R229_AGENT.md): correct. Order of the argument made explicit: with
Y = (I x A_2 x ... x A_d)T, expand factor 1 of (A_1 x I ...)Y; for each phi with fibres < p, Y_phi = (I x A_2 ...)T_phi
and Lemma 2.1 (factors k >= 2, any commutative ring) gives N(phi) = sum_J prod_k det A_k[:, J_k] N_J(phi) with
N_J(phi) := Det(T_phi[:, J_2, ..., J_d]); since 1 = Det(<q>), some N_J(phi) != 0. Border version: over F[eps], Det is
homogeneous of degree q, so Det((A(eps) x ...)T) = eps^{hq}(1 + O(eps)) != 0, while the N_J(phi) lie in F; hence some
N_J(phi) != 0. The bound also holds for even d (nu <= nu^{(p)} and R227). Reviewer checks (experiments/s25/review_r229):
divisibility of N(phi) by prod m_j! over Z (544 tests), the full identity for (p, d, q) in {(3,3,3), (2,3,2), (3,5,3),
(2,5,2)} (52 instances), and Q <= min_f nu^{(p)}_f on about 1850 random tensors over F_2, F_3, F_5 (0 violations; 24
side-4 cases timed out). Glynn 1998: abstract only; relation unverified.

Independent review of R230 (round 972, proofs/REVIEW_R230_AGENT.md): correct, no gaps; nu = m - 1 exactly and
nu^{(p)}_f = m for all f. Attribution: Euler is cited in the surveys only for the 36-officers problem; the even cyclic case
goes back to Maillet 1894 (Wanless survey), the abelian case to Paige 1947, finite groups to Hall-Paige 1955. Exhaustive
check (experiments/s25/review_r230/check_r230.py) for (p, m) in (3,2), (5,2), (5,4), (7,2), (7,6), (13,4), (13,6), (17,8),
(31,6); odd m = 3, 5, 7 give nu = m as a control.

## Auditor note (2026-12-20, second AI audit, run 308, pass 2)
No statement changed. Verdict: second AI audit: no gap found (R229, R230); thm:charp and prop:groupalg of
papers/term_rank_char2.tex agree with this file. Auditor remark with proof in audits/AUDIT_CHARP_TERM_RANK_CLAUDE.md
(Lemma M, d = 3, unreviewed, not a registry result): if Q(T) >= q >= 3, then for each f the support has q cells
pairwise distinct in the two other coordinates and not all equal in coordinate f, over every field. For q = 3 this
is nu^(3)_f >= 3 in every characteristic, so random supports cannot discriminate R229 at p = 3, q = 3. An integer
tensor that does (Q = 3 mod 7 and mod 13, Q < 3 mod 3 with nu^(3)_f = 2): Z[x]/(x^3 - 1) in the basis 1, x - 1, (x - 1)^2.
