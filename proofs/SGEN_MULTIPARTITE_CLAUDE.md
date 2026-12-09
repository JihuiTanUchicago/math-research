# The s-clique parity has bias exp(-c_s n^2) at p = 1/2 for every fixed s: a self-contained account (Claude line, multipartite route)

Status: PENDING AUDIT. This document consolidates R574, R622, R640, R643, R646, R647, R648, R650, R651 into one proof for general s. Writing it exposed two gaps in R650/R651, recorded as F337 and F338; Sections 6 and 7 below replace the corresponding steps of R650 step (v) and R651 step 5 and are new (registered as R652).

## Theorem

For every fixed s >= 4 there is c_s > 0 such that the s-clique parity P (sum over s-sets of the product of their C(s,2) edge indicators, mod 2) of G(n, 1/2) satisfies |bias(P)| <= exp(-c_s n^2). The same holds for G(n,1/2) with a planted clique K of size k <= (1 - eps) n, with c depending on s and eps.

## 0. Setup

- Planted case: condition on all edges meeting K and work on V - K (R646); from now on the null model on n1 = n - k >= eps n vertices.
- Partition into parts P1, ..., Ps of size m = floor(n1/s). Free variables: all edges between distinct parts. Everything else is conditioned.
- D = C(s,2), d0 = D - 2. Directions h_1, ..., h_d0 are independent uniform subsets of the free edges (p = 1/2 gives q = 1, no S-masks); for a free edge e write h(e) in F2^d0.
- Names of direction vectors: u = h(P1 x P2), v = h(P1 x P4), w = h(P3 x P2), z = h(P3 x P4); apex rows: alpha = h(p1 v_t), beta = h(p2 v_t), gamma = h(p3 v_t), delta = h(p4 v_t) (t = 5..s), and eta = h(v_t v_t1) (5 <= t < t1 <= s).
- All ranks over F2; c, c1, ... depend only on s and change from line to line.

## 1. SPARSE-VDC (R574) and the flattening (R647)

An s-set with n_i vertices in P_i has D - sum C(n_i, 2) free edges, so the top degree D is reached only by transversals. R574 and Jensen give |bias P|^(2^d0) <= E 2^(-rank M/2), M the alternating matrix of the quadratic part of D_h1 ... D_hd0 P. Let F be its submatrix on rows e = p1 p3 (P1 x P3) and columns f = p2 p4 (P2 x P4). By DET-FORM,
  F[(p1p3),(p2p4)] = sum over tau = (v5, ..., vs) in P5 x ... x Ps of det[u(p1p2), v(p1p4), w(p3p2), z(p3p4), A_tau],
A_tau the d0 - 4 apex rows of the transversal. It suffices to prove E 2^(-rank F) <= exp(-c m^2) (Cauchy-Schwarz). (Exact check: r1605_multipartite.py, s = 5.)

## 2. Four linearizations (exact identities)

Each row of the determinant enters linearly. Writing e_i for unit vectors,
  det[u, v, w, z, A] = sum over (i, j, l, k) of u_i v_j w_l z_k det[e_i, e_j, e_l, e_k, A] = sum over distinct (i, j, l, k) of u_i v_j w_l z_k minor(A, [d0] - {i, j, l, k}).
(Exact checks: r1606_mp4.py (s = 4), r1608_mp5.py and r1610_factor5.py (s = 5, the full chain on 336 conditions), r1609_mp6.py (s = 6).)

## 3. Linearity in z and AFFINE-EXP-MOMENT (R622)

F is linear in the independent uniform bits z_k(p3p4), with no constant term. Hence E_z 2^(-rank F) <= P_(x,y)(E), x uniform on F2^(P1 x P3), y uniform on F2^(P2 x P4), E the event that for all p3, p4, k
  sum over (p1, p2) of x(p1,p3) y(p2,p4) Omega_k(p1,p2,p3,p4) = 0,  Omega_k = sum over tau of sum over (i,j,l) of u_i v_j w_l minor(A_tau, [d0] - {i,j,l,k}).

## 4. Factorization over p4

The family Phi_p4 = (y(., p4), v(., p4), delta(p4, .)) is private to p4, and the conditions with a given p4 involve only Phi_p4 and the shared family Sh = (x, u, w, alpha, beta, gamma, eta). Therefore
  P(E) = E_Sh prod over p4 of P_(Phi_p4)(N_p4 y(., p4) = 0) = E_Sh prod over p4 of E_(v, delta) 2^(-rank N_p4),
with N_p4 the matrix with rows (p3, k) and columns p2. It suffices to show: outside an event of probability exp(-c m^2) for Sh, every p4 has E_(v, delta) 2^(-rank N_p4) <= 2^(-c m).

## 5. Selection in v(., p4) (R640)

Fix delta(p4, .). N_p4 is linear in the d0 m uniform bits v(., p4). By RANK-CODE SELECTION with beta small, P_v(rank N_p4 < R) <= 2^((H(beta) - 1 + beta) d0 m) as soon as the code property holds: for every Delta in P1 x [d0] with |Delta| >= beta d0 m, the combination Sigma_Delta = sum over (p1, j) in Delta of dN_p4/dv_j(p1p4) has rank >= 2R. It remains to show that, outside exp(-c m^2) for Sh, the code property holds for every typical delta(p4, .) and every Delta (a union over 2^(O(m)) choices, paid by an exp(-c m^2) bound for each fixed choice). Atypical delta (Section 7) costs exp(-c m) per p4 inside E_delta.

## 6. Row process over p3 and column process over p2 (R652; replaces R650 step (v), see F337)

Fix Delta and delta. The row (p3, k) of Sigma_Delta at column p2 is
  sum over l of w_l(p3p2) r_l[p2],  r_l = x(., p3)^T G_l,  G_l[p1,p2] = <u(p1p2), mu_l(p1,p2)>,
  mu_l(p1,p2)_i = sum over j in Delta_p1 and tau of minor(A_tau, [d0] - {i,j,l,k}).
(a) Row process. The family (x(., p3), w(p3, .), gamma(p3, .)) is private to p3. Given it, the row entries are independent and uniform on supp r_l (w uniform), so P(row in V) <= 2^(dim V - |supp r_l|). If |supp r_l| >= 3R except with probability 2^(-c1 m) over (x(., p3), gamma(p3, .)), the rows (p3, k) (one k per p3) give P(rank Sigma_Delta < 2R) <= 2^m 2^(-c1 m (m - 2R)) = exp(-c m^2).
(b) Choice of (l, k). By NONDEGENERACY (Section 8) every p1 with Delta_p1 nonempty has some (i, l, k) for which the polynomial mu_l(p1, .)_i is nonzero; by pigeonhole one pair (l, k) serves a set A1 of at least |{p1 : Delta_p1 nonempty}|/d0^2 >= beta m/d0 rows. Fix it.
(c) Support of r_l. For x(., p3) uniform, P(|supp x^T G_l| < 3R) <= sum over Z with |Z| >= m - 3R of 2^(-rank G_l[A1, Z]) (restrict x to A1; the other rows only shift the target). So it suffices that rank G_l[A1, Z] >= c m for all such Z.
(d) Column process over p2 (new). Given (alpha, gamma, delta, eta) and Delta, the column G_l[., p2] depends only on (u(., p2), beta(p2, .)), which is private to p2; columns are independent. Given beta(p2, .), its entries on A1 are independent and uniform on {p1 : mu_l(p1,p2) != 0}. Hence P(column in V) <= E_beta 2^(dim V - #{p1 in A1 : mu_l(p1,p2) != 0}), and it suffices that #{p1 in A1 : mu_l(p1,p2) != 0} >= 2 c m except with probability 2^(-c1 m) over beta(p2, .) (COLUMN SMALL BALL). Then the column process over the columns in Z gives P(rank G_l[A1, Z] < c m) <= 2^m 2^(-c1 m (|Z| - c m)) = exp(-c m^2), and a union over Z keeps it.
(e) COLUMN SMALL BALL by iterated linearity. mu_l(p1,p2) is multilinear of degree s - 4 in the p2-rows beta_5, ..., beta_s (one vector per apex part per apex vertex). For s = 5 it is linear: mu_l(p1, .) = L_p1(beta), and P_beta(mu_l(p1, .) = 0 for all p1 in I) = 2^(-rank of the stacked maps L_p1, p1 in I). The maps L_p1 depend on alpha(p1, .), independent across p1, and each is nonzero for good p1 (Section 7), so the stack over any I of size >= |A1|/2 has rank >= c m except exp(-c m^2) (a row process on independent random linear maps), uniformly over the 2^(O(m)) choices. A union over the sets I then gives the column small ball. For s >= 6 condition on beta_6, ..., beta_s and apply the s = 5 argument in beta_5; the stacked maps L_p1(beta_6, ...) have rank >= c m for typical (beta_6, ...), and atypical values cost 2^(-c m) (induction on the degree).

## 7. Typicality (R652; see F338)

(a) Rows. Call p1 good (for given gamma, delta, eta) if mu_l(p1, .) is a nonzero polynomial in the p2-rows. The rows are independent (alpha(p1, .) private), and a row is bad with probability exp(-c m) (Section 8 and disjoint apex tuples), so at most eps m rows are bad except exp(-c m^2), for each fixed (gamma, delta, eta, Delta); a union over the 2^(O(m)) choices of (gamma(p3, .), delta(p4, .), Delta) keeps exp(-c m^2) since eta is shared.
(b) Apex-apex rows eta (F338). eta is shared by everything, so its atypicality must cost exp(-c m^2). For an apex tuple tau call eta_tau good if the probability over the other apex rows that det[A_tau; chi] is a nonzero polynomial in the p2-rows is at least 2^(-r-1) (r the number of apex rows); this holds for each pair-edge with probability bounded below, independently over the m^2 edges of each pair of apex parts. So the graph of good eta-edges on P5 u ... u Ps is a random (s-4)-partite graph with constant density, and by Janson (as required by audit run 102; Harris is not used) it contains a family of c m vertex-disjoint transversal cliques (tuples tau with all pairs good) except exp(-c m^2) (a union over subsets of the apex parts of size eps m of the Janson bound for the absence of a clique). These disjoint tuples use disjoint alpha-, beta-, gamma-, delta-rows, which gives the exp(-c m) bounds of (a) and of Section 5.

## 8. NONDEGENERACY (R651)

For nonempty Delta_p1 in [d0] choose j0 in Delta_p1 and distinct i, l, k outside {j0} (d0 >= 4). With C = [d0] - {i, l, k} and chi the indicator of Delta_p1 in C (nonzero),
  sum over j in Delta_p1 of minor(A, [d0] - {i, j, l, k}) = det[A; chi]
by Laplace along the last row. The rows of A are distinct independent vector variables and chi != 0, so det[A; chi] is a nonzero multilinear polynomial; as a polynomial in the p2-rows it is nonzero for a positive proportion of the other rows, and then nonzero with probability >= 2^(-(s-4)) over the p2-rows. (Exact checks: r1609_mp6.py, Laplace identity on 3000 cases and all 8191 sets Delta for s = 6.)

## 9. Assembly and constants

Sections 6-7 give the code property of Section 5 for all (Delta, delta) outside exp(-c m^2); Section 5 gives E_(v, delta) 2^(-rank N_p4) <= 2^(-c m) + 2^(-R) for every p4; Section 4 gives P(E) <= exp(-c m^2) + 2^(-c m^2); Sections 3 and 1 give the theorem. Constants: beta < 0.2 (so that H(beta) < 1 - beta), R = c m with c depending on beta, d0 and the Janson constant; the final c_s is at least exponentially small in s^2 through 2^(-d0) in SPARSE-VDC and 2^(-r) in Section 7.

## Appendix: exact checks (experiments/s41/)

| Step | Script | Cases | Failures |
|---|---|---|---|
| flattening (R647), s = 5 | r1605_multipartite.py | 60 coefficients | 0 |
| s = 4 linearizations and factorization | r1606_mp4.py | 65536 + 15 + 360 | 0 |
| unit-row reduction, NONDEGENERACY s = 5 | r1608_mp5.py | 20000; 255 | 0 |
| full linearization chain s = 5 | r1610_factor5.py | 336 conditions | 0 |
| unit-row reduction, Laplace, NONDEGENERACY s = 6 | r1609_mp6.py | 5000; 3000; 8191 | 0 |
| planted reduction | r1603_planted.py | 59 coefficients | 0 |
Monte Carlo of rank F / m^2: s = 4: 0.99 at m = 16; s = 5: 0.99 at m = 8; s = 6: 0.98 at m = 5.

## Dependencies not proved here

R574 (SPARSE-VDC, any degree), R622 (AFFINE-EXP-MOMENT), R640 (RANK-CODE SELECTION), Janson inequality, Chernoff bounds, the elementary small-ball bound for vectors uniform on a coordinate subspace.
