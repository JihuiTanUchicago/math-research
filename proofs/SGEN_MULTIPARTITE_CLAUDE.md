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
[Auditor note, run 131 (2026-12-09). Two points in (e). (1) 'Each is nonzero ..., so the stack has rank >= c m' does not follow from nonvanishing alone (independent nonzero maps uniform on one common line give rank 1); what is used is dim W_p1 >= 3 c m, as in Lemma A of Section 10, and for s = 5 this is the fixed-data count #{v5 : gamma(p3 v5), delta(p4 v5), chi independent on C}. (2) The probability 2^(-rank) is for the rank of the stacked linear map beta -> (L_p1(beta))_(p1 in I), while the row process bounds the dimension r of the span of the L_p1 as vectors; these differ (L_1 = E_11, L_2 = E_21: span 2, stacked rank 1), and the correct link is stacked rank >= r/d0. Both points change constants only; see the Auditor revision at the end.]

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

## 10. Section 6 (e) in detail: the column small ball for s >= 6 (R654, round 1612)

Notation. For an apex part t (5 <= t <= s) write alpha_t = (alpha(p1 v))_(v in P_t), beta_t = (beta(p2 v))_(v in P_t) (the p1- and p2-rows of part t), and eta_(t t1) = (eta(v v1))_(v in P_t, v1 in P_t1). mu_l(p1, p2) is multilinear in the blocks beta_5, ..., beta_s, in the blocks alpha_5, ..., alpha_s and in each eta(v v1) (each determinant term uses exactly one vector of each block; exact check r1612_colball.py). Throughout, gamma, delta, Delta, (l, k) are fixed (unions over them are paid by exp(-c m^2) bounds).

Lemma A (block row process). Let H = direct sum over v in [m] of H_v and let X_1, ..., X_r be independent random vectors of H, X_i uniform on a subspace W_i = direct sum over v of W_(i,v). If dim W_i >= 3 c m for at least r/2 indices, then P(rank(X_1, ..., X_r) < c m) <= 2^r 2^(-c m (r/2 - c m)). Proof: a uniform vector of W lies in a subspace V with probability |W meet V|/|W| <= 2^(dim V - dim W); run the row process over the good indices.

Lemma B (one linear block). Let L(x) = sum over v in [m] of K_v x_v with x_v independent uniform in F2^d0 and the K_v linear maps into a space H. Then L(x) is uniform on the span of the images, of dimension >= #{v : K_v != 0} when the images lie in distinct summands of H, and in general P(L(x) in V) = 2^(-(rank L - dim(V meet Im L))) <= 2^(dim V - rank L).

Induction (s - 4 apex parts). Order the parts 5, ..., s. Condition on beta_6, ..., beta_s and on alpha_6(p1, .), ..., alpha_s(p1, .) for every p1. Then
  mu_l(p1, .) = L_p1(beta_5),  L_p1 = sum over v5 in P5 of N_(p1,v5) composed with the projection to beta(p2 v5),
and the v5-component N_(p1, v5) is linear in alpha(p1 v5) (Lemma B), with coefficient map K_(p1, v5) = sum over (v6, ..., vs) of the multilinear form evaluated at alpha_t(p1 v_t), beta_t(v_t), eta(v_t v_t1) for t >= 6. Hence, given the conditioning, the maps L_p1 (viewed as vectors of H = direct sum over v5 of Hom(F2^d0, F2^d0)) are independent across p1, each uniform on W_p1 = direct sum over v5 of Im K_(p1, v5), and dim W_p1 >= #{v5 : K_(p1, v5) != 0}.
(i) K_(p1, v5) != 0 for many v5. As a function of the next block alpha_6(p1, .), the family (K_(p1, v5))_(v5) is linear (Lemma B) with block coefficients J_(v5 v6) depending on eta(v5 v6), beta_6(v6) and the later blocks. Given beta and the later blocks, the J_(v5 v6) are independent across pairs (eta(v5 v6) private to the pair) and each is uniform on a span that is nonzero for good pairs (Section 7 (b)). A row process over v5 (rows (J_(v5 v6))_(v6), private eta(v5, .)) shows that the block matrix J has rank >= 3 c m on every set of >= m - 3 c m rows, except exp(-c m^2) (a union over 2^m row sets). Then, by Lemma B in alpha_6(p1, .), #{v5 : K_(p1, v5) != 0} >= 3 c m except 2^(-c m) for each p1, and for s > 6 the same argument is repeated with alpha_7, ... in place of alpha_6 (each step uses the eta-block between consecutive parts).
[Auditor note, run 131. (a) As written the constants do not close: there are 2^(H(3c) m) row sets of size >= m - 3 c m and H(3c) > 3c, so 'rank >= 3 c m on every such set' does not give '#{v5 : K != 0} >= 3 c m except 2^(-c m)'. Use two constants: the row process gives span dimension >= c_J m on every set of >= m/2 rows with c_J = c_J(s) fixed first, the rank of the map is >= c_J m / d0^3, and then c is chosen with H(3c) + c < c_J / d0^3. (b) J depends on p1 through chi (the indicator of Delta_p1, at most 2^d0 d0^3 patterns: a finite union). (c) The last sentence ('for s > 6 the same argument is repeated') is NOT a proof: second AI audit: OPEN GAP for s >= 7, stated in the Auditor revision at the end. For s = 6 the step is complete with (a), (b).]
(ii) Rows are independent across p1 given the shared blocks, so at most eps |A1| rows have dim W_p1 < 3 c m except exp(-c m^2).
(iii) Lemma A gives rank(L_p1 : p1 in I) >= c m for every I in A1 with |I| >= |A1|/2, except exp(-c m^2) (a union over the 2^m sets I).
(iv) Column small ball: P over beta_5 of #{p1 in A1 : mu_l(p1, .) != 0} < 2 c m is at most the sum over I with |I| >= |A1| - 2 c m of 2^(-rank(L_p1 : p1 in I)) <= 2^m 2^(-c m). Atypical beta_6, ..., beta_s (the p2-rows of the later parts, private to p2) make some J_(v5 v6) spans vanish only with probability 2^(-c m) per column and are absorbed.
[Auditor note, run 131. '2^m 2^(-c m)' is larger than 1. Count instead the sets I with |A1 - I| <= 2 c_b m: at most 2^(H(2 c_b m/|A1|) |A1|), against 2^(-c_r m / d0) from (iii) (stacked rank >= span/d0); choose c_b with H(2 c_b d0^2/beta) beta/d0^2 < c_r/(2 d0). Constants only.]

## 11. Section 7 (b) in detail: Janson for disjoint transversal cliques (R654, round 1612)

Let r = s - 4 >= 2 (for r = 1 there are no eta-rows). For each pair of apex parts (t, t1) and each edge v v1 call eta(v v1) good if, for the given (gamma, delta, Delta, l, k), the probability over the other apex rows that det[A_tau; chi] is a nonzero polynomial in the p2-rows is at least 2^(-R0 - 1) for every tuple tau through v v1, R0 the number of apex rows; each edge is good with probability >= rho = rho(s) > 0, independently over the m^2 edges of each pair of parts (eta(v v1) are independent uniform vectors). Let H_good be the r-partite graph of good edges.
Claim: except with probability exp(-c m^2), H_good contains c m vertex-disjoint transversal cliques K_r.
Proof. Greedy: if a maximal family of disjoint transversal cliques has fewer than c m members, then after removing its vertices every part keeps a set U_t of size >= m/2 spanning no transversal clique. For fixed sets U_5, ..., U_s of size m/2, let X be the number of transversal cliques in them. Then mu = E X >= (m/2)^r rho^(C(r,2)), and the Janson quantity Delta_J = sum over ordered pairs of distinct cliques sharing at least one edge of P(both present) is at most C_r m^(2r - 2) rho^(2 C(r,2) - 1), so mu^2 / Delta_J >= c_r m^2. Janson gives P(X = 0) <= exp(-mu^2 / (2 (mu + Delta_J))) = exp(-c m^2). A union over the at most 2^(r m) choices of (U_t) keeps exp(-c m^2). The c m disjoint cliques are disjoint apex tuples with disjoint alpha-, beta-, gamma-, delta-rows, as used in Section 7 (a) and in the per-row bounds of Sections 5 and 6.


## Dependencies not proved here

R574 (SPARSE-VDC, any degree), R622 (AFFINE-EXP-MOMENT), R640 (RANK-CODE SELECTION), Janson inequality, Chernoff bounds, the elementary small-ball bound for vectors uniform on a coordinate subspace.


## 12. Every p in (0, 1/2] (R657, round 1615; C1477)

For p < 1/2, R574 uses a q-random set S of free edges, q = 2p, and directions h uniform on S (h(e) = 0 for e not in S). In the multipartite route no graph bit enters the flattening, so every random variable used by the proof is either a direction vector (uniform on its S-coordinates), a dual vector (uniform on the S-rows or S-columns), or an S-membership bit. The changes, step by step:
- Section 1. F is restricted to rows p1p3 in S and columns p2p4 in S; R574 gives |bias_p|^(2^d0) <= E 2^(-rank M[S,S]/2).
- Section 3. Only the bits z_k(p3p4) with p3p4 in S are free; AFFINE-EXP-MOMENT applies to them; x and y are uniform on the S-rows and S-columns.
- Section 4. The family private to p4 now also contains the S-bits of all edges at p4. They act on N_p4 as a row mask (p3 with p3p4 in S) and a column mask (p2 with p2p4 in S), both private to p4, of density q.
- Section 5. The selection variables v_j(p1p4) are uniform on the S-coordinates (p1p4 in S), a private q-random subset of P1 x [d0]; RANK-CODE SELECTION (R640) applies with n = d0 #{p1 : p1p4 in S} >= d0 q m/2 (Chernoff), so no Bernoulli(p) selection occurs (R643 is not needed in this route).
- Section 6 (a). The row (p3, k) is uniform on supp r_l meet S_p3, S_p3 = {p2 : p3p2 in S}, a q-random set private to p3 and independent of r_l; |supp r_l meet S_p3| >= q |supp r_l|/2 except exp(-c |supp r_l|) (MASKED SMALL BALL: E_S 2^(dim V - |T meet S|) bounds the probability, exact check r1615_masked.py).
- Section 6 (c)-(d). x(., p3) is uniform on the rows p1 with p1p3 in S, a private q-random subset of A1; the column process is run for every row subset of size >= q |A1|/2 (a union over 2^m subsets inside the exp(-c m^2) bound). Columns G_l[., p2] are uniform on {p1 : mu_l(p1,p2) != 0 and p1p2 in S}; the extra private q-thinning is absorbed by Chernoff.
- Section 7 and Sections 10-11. An apex tuple contributes only if all its apex edges are in S. Private apex edges (at p1, p2, p3, p4) give q-thinning inside each per-vertex exp(-c m) budget; the shared apex-apex edges must be in S and good, so the Janson density becomes q rho instead of rho, which changes only constants.
- Section 8. NONDEGENERACY is a polynomial identity and is unchanged.
- Planted case. R646 holds for every p.
Hence, pending audit: for every fixed s >= 4 and p in (0, 1/2] there is c(s,p) > 0 with |bias_p(s-clique parity)| <= exp(-c(s,p) n^2), null and planted with k <= (1 - eps) n. The constant degrades like a power of q in each of the O(s^2) thinning steps.



## 13. Referee pass and repairs (R658, round 1616)

A hostile end-to-end reading of Sections 0-12 found the following points. Items marked F are recorded in FAILED_APPROACHES.

13.1 Order of conditioning (made explicit; no change of content). The probability space is revealed in five layers, and each layer event is required uniformly over the typical values of the later layers, which are 2^(O(m)) in number:
  (L1) eta (apex-apex rows, shared): Janson event of Section 11, probability >= 1 - exp(-c m^2) for each fixed choice of the later typical data, union over choices;
  (L2) alpha (p1-rows): the stack-rank event of Section 10 (iii) and the row-goodness of Section 7 (a), probability over alpha with eta fixed, uniform over typical (gamma(p3, .), delta(p4, .), Delta, l, k, later p2-blocks);
  (L3) (u, beta) (column families of p2): the column process of Section 6 (d), probability over (u, beta) with (eta, alpha) fixed, uniform over typical (gamma(p3, .), delta(p4, .), Delta);
  (L4) (x, w, gamma) (row families of p3): the row process of Section 6 (a), with (eta, alpha, u, beta) fixed, uniform over typical delta(p4, .) and all Delta;
  (L5) (y, v, delta) (families of p4): the product of Section 4 and the selection of Section 5.
Per-vertex atypicality (of gamma(p3, .), delta(p4, .), beta(p2, .) and the S-bits at that vertex) has probability exp(-c m) and is charged to the small-ball probability of the step in which that vertex is the process variable. Section 10 (iii) is a statement about layer L2: the randomness used there is alpha, not beta.

13.2 F339 (constant). Section 6 (b) says that the chosen pair (l, k) serves at least beta m / d0 rows; pigeonhole over the d0^2 pairs gives only beta m / d0^2. Corrected: |A1| >= beta m / d0^2. This changes only constants.

13.3 F340 (Janson events). Section 11 applies Janson to "good" eta-edges defined through a probability over the other apex rows of every tuple through the edge; Janson requires the events I_tau to be intersections of independent edge events. Repair: fix, for each pair of apex parts (t, t1), a designated column c(t, t1) in C - {j0} (distinct for distinct pairs; possible because |C| - 1 >= C(s-4, 2) + 4 (s-4)) and call an edge v v1 marked if v v1 is in S and eta(v v1) = e_(c(t,t1)). Edges are marked independently with probability q 2^(-d0). For a transversal clique tau of marked edges, the eta rows of A_tau are distinct unit vectors on designated columns, and det[A_tau; chi] reduces (Laplace along those rows) to a determinant of the alpha, beta, gamma, delta rows and chi on the remaining columns, which is a nonzero polynomial with chi != 0; so tau is good with probability bounded below over the private rows. Janson now applies verbatim to the random r-partite graph of marked edges (density q 2^(-d0)), and Section 11 holds with rho = q 2^(-d0). Exact support: r1616_depend.py (2), with the eta row set to a designated unit vector, finds a nonzero polynomial in the beta rows for 124 of 150 random (Delta, alpha, gamma, delta) (s = 6).

13.4 Independence across p4 (checked). The conditions with a given p4 do not depend on the families of other p4: r1616_depend.py (1), s = 5, m = 2, 19200 perturbations of v(., p4'), delta(p4', .), y(., p4'), no change of any condition C(p3, p4, k); perturbing the own family changes the condition in 4868 cases (nontriviality).

13.5 Points checked and found adequate: Section 2 (linearity of each row), Section 3 (no constant term), Section 4 (disjointness of p4-families), Section 5 (linearity in v without constant term, uniform y), Section 6 (a) (w enters each entry linearly through its own coordinate p3p2), Section 8 (Laplace identity), Section 12 (S-bits private to the process vertex).

13.6 Remaining soft spot for the external auditor: Section 10 (i) asserts the row-process bound for the block matrix J with blocks independent across pairs (v5, v6) through eta(v5 v6); after 13.3 the eta rows used in the good tuples are fixed unit vectors, so the independence of the J-blocks must come from the non-designated eta-edges (unmarked edges are still independent uniform vectors conditioned on not being the designated vector); this should be written out.



## 14. Repair of soft spot 13.6 (R660, round 1618)

13.6 worried that marking designated eta-edges (13.3) destroys the independence of the J-blocks of Section 10 (i). It does not, because marking is not a conditioning: layer L1 (13.1) consists of two events about the unconditioned apex-apex rows eta, each required to hold with probability >= 1 - exp(-c m^2), and their intersection is used.
- E_Jan: the random graph of marked edges contains c m vertex-disjoint transversal cliques (Section 11 with 13.3). Its probability is computed with eta uniform and independent over edges.
- E_J: for every typical choice of the later data (beta-blocks of the later parts at p2, gamma(p3, .), delta(p4, .), Delta, l, k; 2^(O(m)) choices), the block matrix J has rank >= 3 c m on every set of >= m - 3 c m rows. Here J_(v5 v6) is the part of mu in which, among the alpha rows, only alpha5(p1 v5) and alpha6(p1 v6) are nonzero; it involves the apex-apex rows only through eta(v5 v6) (exact check below), so the block row (J_(v5 v6))_(v6) depends on eta(v5, .), which is private to v5. Its probability is computed by the row process over v5 with eta uniform: each block J_(v5 v6) is linear in eta(v5 v6), hence uniform on a subspace that is nonzero when the fixed rows at v5, v6 are typical, and the block row is uniform on the direct sum of these subspaces.
Then P(not (E_Jan and E_J)) <= 2 exp(-c m^2), and layers L2-L5 are run with eta fixed in E_Jan and E_J. No independence of unmarked edges is needed. For s > 6 the same holds for the J-matrices between consecutive apex parts used in the induction of Section 10 (i).
[Auditor note, run 131. For s = 6 this is correct (J_(v5 v6) is a function of eta(v5 v6) and of fixed rows only; confirmed by G1 of audits/scripts/audit_sgen_multipartite.py: the block is a nonzero function of (alpha5, alpha6, beta5, eta) iff (beta6(v6), gamma5, gamma6, delta5, delta6, chi) are independent on C). The last sentence about s > 6 is not correct as stated: for s >= 7 the block J_(v5 v6) is a sum over (v7, ..., vs) and depends on eta(v5 v_t), eta(v6 v_t), eta(v_t v_t1) and on alpha_t(p1 v_t), t >= 7; see the Auditor revision. Also, with Sections 10 and 14 no step for s <= 6 seems to use E_Jan any more (row goodness of 7 (a) is replaced by 10 (ii)); it is harmless.]
Exact check (experiments/s41/r1618_jblocks.py, s = 6): with only alpha5(p1 v5), alpha6(p1 v6) nonzero, mu is unchanged under arbitrary changes of eta at all other pairs and of beta5, beta6 at other vertices (m = 2: 300 tests, m = 3: 150 tests, 0 changes), and it does change under changes of eta(v5 v6) (88 of 300 and 21 of 150).


## Auditor revision (second AI audit, run 131, 2026-12-09)

Scope: the whole file (Sections 0 to 14) at the blob recorded in audits/AUDIT_SGEN_MULTIPARTITE_CLAUDE.md. No statement was deleted; four auditor notes were inserted (6 (e), 10 (i), 10 (iv), 14). Verdict by range of s:
- s = 4, 5, 6 (and every p in (0, 1/2], null and planted): second AI audit: no gap found, conditional on R574 (SPARSE-VDC in degree C(s,2), never audited line by line in general degree), R622, R640, R646, with the constants read as in R1 to R3 below.
- s >= 7: second AI audit: OPEN GAP (R4 below). The Theorem and Section 12 (R651, R652, R654, R657) are not established for s >= 7 by this document.

R1 (stacked rank). For linear maps L_1, ..., L_r : B -> F2^d let S be the stacked map B -> (F2^d)^r and let rho be the dimension of span{L_p} in Hom(B, F2^d). Then rank S >= rho/d. Proof: every element of the span vanishes on ker S, so the span embeds in Hom(B/ker S, F2^d), of dimension d rank S. (Tested: G3 of the script, 3000 cases; rank S < rho occurs.) The same remark applies to the block matrix J of 10 (i) (rows are elements of Hom((F2^d0)^m, X), dim X <= d0^3).

R2 (a consistent choice of constants for Sections 6 and 10, s <= 6). Fix in this order: beta = 0.15; a = beta/d0^2 (so |A1| >= a m, 13.2); c_J from the row process for J on row sets of size >= m/2 (depends on s and on the fixed-data typicality fraction); c_K with H(3 c_K) + c_K < c_J/d0^3 (then #{v5 : K != 0} >= 3 c_K m except 2^(-c_K m)); c_r = c_K from Lemma A on sets I of size >= |A1|/2; c_b <= a/4 with H(2 c_b/a) a < c_r/(2 d0) (column small ball: fewer than 2 c_b m nonzero rows with probability <= 2^(-c_r m/(2 d0))); the rank c_b m of G_l[A1, Z] in 6 (d); finally R with H(3R/m) < c_b/2 and R <= c_b m/3. Every union in the text is over 2^(O(m)) objects against exp(-c m^2), or over 2^(H(x) m) sets against 2^(-c m) with H(x) < c as arranged here.

R3 (typicality is nested). 'Typical' fixed data in 10 (i) is a joint property of (beta6(p2, .), gamma(p3, .), delta(p4, .), chi): for at least m/2 vertices v5 there are at least c m vertices v6 with (beta6(p2 v6), gamma(p3 v5), gamma(p3 v6), delta(p4 v5), delta(p4 v6), chi) independent on C. It is charged in the order of 13.1: delta(p4, .) alone (per-vertex general position for every pattern (C, chi), failure 2^(-c m) inside E_delta), then gamma(p3, .) given delta (failure 2^(-c m) in the row process of 6 (a)), then beta6(p2, .) given both (failure 2^(-c m) in the column small ball). The layer events of L1 to L3 are required for all values of the later data that are typical in this nested sense.

R4 (OPEN GAP, s >= 7). Section 10 (i) and Section 14 treat the block matrix J between parts 5 and 6 as having blocks J_(v5 v6) that (a) depend on the apex-apex rows only through eta(v5 v6), (b) are independent across pairs, (c) do not depend on p1 except through chi. For s >= 7 none of the three holds: J_(v5 v6) = sum over (v7, ..., vs) of a form in alpha_t(p1 v_t), beta_t(p2 v_t), eta(v5 v_t), eta(v6 v_t), eta(v_t v_t1) (t, t1 >= 7). Consequently
 (1) the event E_J must be uniform also over the values of alpha_7(p1, .), ..., alpha_s(p1, .) (2^(O(m)) values; not listed in Section 14), with their atypicality charged to p1 in layer L2;
 (2) the blocks of the row v5 are independent and uniform on fixed subspaces only after conditioning on eta(v5, P7 u ... u Ps), and whether the subspace of J_(v5 v6) is nonzero is then a random event: the vanishing of a form M_(v5 v6) that is multilinear of degree s - 6 in the blocks eta(v5, P7), ..., eta(v5, Ps);
 (3) so one needs: #{v6 : M_(v5 v6) != 0} >= c m except with probability 2^(-c m) over eta(v5, P7 u ... u Ps). For s = 7 this is linear in eta(v5, P7) and follows from a second row process (rows v6, private eta(v6, P7), blocks nonzero iff the fixed rows at v5, v6, v7, the rows alpha7(p1 v7), beta7(p2 v7), beta6(p2 v6) and chi are independent on C), which is one more level of the same argument and looks correct to the auditor but is not written anywhere. For s >= 8 it is a small-ball statement for m multilinear forms of degree s - 6 >= 2, of the same type as the column small ball itself, with coefficient forms that depend on eta(v6, P7 u ...) multilinearly; the recursion (on the degree, with a new conditioned row family at each level) has not been formulated, and 'the same argument is repeated' does not describe it.
What is missing, precisely: a lemma of the following type, with its proof. NESTED MULTILINEAR SMALL BALL: for every r >= 1, for the family (Q_v)_(v in [m]) of multilinear forms of degree r obtained from the determinant sum by fixing all but r blocks of one vertex family, #{v : Q_v != 0} >= c_r m except with probability 2^(-c_r m) over the r blocks, for all values of the fixed row families that are typical (2^(O(m)) values), outside an event of probability exp(-c m^2) for the apex-apex rows. The cases r = 1 (s = 5, 6) are what Sections 10 and 14 prove.


## 15. Response to audit run 131 (round 1624)

The second AI audit (audits/AUDIT_SGEN_MULTIPARTITE_CLAUDE.md) found no gap for s = 4, 5, 6 at every p (with the constants of its revision R1-R3) and an OPEN GAP for s >= 7 (its R4). The author accepts the finding. Consequences:
- The Theorem of this document is established (pending the dependencies R574, R622, R640, R646) only for s = 4, 5, 6, every p in (0, 1/2], null and planted. For s >= 7 it is a conjecture, conditional on the NESTED MULTILINEAR SMALL BALL lemma stated in the Auditor revision (R4).
- The last sentence of Section 14 and the induction sentence of Section 10 (i) are withdrawn for s >= 7. An exact check confirms the audit: for s = 7, the block J_(v5 v6) changes under perturbations of eta(v5 v7), eta(v6 v7) and alpha7(p1, .) (21, 19, 21 of 60 random instances, m = 2), so blocks of different pairs share variables (experiments/s41/r1624_s7blocks.py; F345).
- The registry entries R651, R652, R654, R657 are read accordingly: every claim for s >= 7 is conditional on R4.



## 16. The case s = 7 (C1479 with r = 2; R666, round 1625)

This section supplies, for s = 7, the step that audit run 131 (R4) found missing in Section 10 (i). Apex parts P5, P6, P7; d0 = 19; |C| = 16. Constants are handled as in the Auditor revision R1-R3 (stacked rank versus span: a factor d0^3; two constants at each union over row sets).

16.1 Structure (exact checks: experiments/s41/r1625_s7nest.py). Fix p1, p2, p3, p4, (i, l, k) and chi. Condition on alpha7(p1, .) (p1-private, layer L2). As in Section 10, K_(p1, v5) is linear in alpha6(p1, .) with blocks J_(v5 v6); for s = 7:
(a) J_(v5 v6) is linear in the block eta(v5, P7) = (eta(v5 v7))_(v7), and J_(v5 v6) = sum over v7 of N_(v5; v6 v7), where N_(v5; v6 v7) is J_(v5 v6) with eta(v5, P7) supported on v7 (check (1): 96 cases, 0 failures);
(b) LOCALITY: N_(v5; v6 v7) depends on the apex-apex rows only through eta(v5 v6), eta(v5 v7), eta(v6 v7), and on the part-7 rows only through alpha7(p1 v7), beta7(p2 v7) (check (2): 192 perturbations, 0 changes);
(c) NONVANISHING: N_(v5; v6 v7) is a nonzero polynomial in its free rows (alpha5(p1 v5), alpha6(p1 v6), beta5(p2 v5), eta(v5 v6), eta(v5 v7), eta(v6 v7)) iff the ten fixed vectors gamma, delta at v5, v6, v7, alpha7(p1 v7), beta7(p2 v7), beta6(p2 v6) and chi are linearly independent on C (Laplace in the six free rows, as in Section 8; check (3): 200 cases, criterion agrees in all).

16.2 Nested typicality. Call (v5, v6, v7) admissible if the ten vectors of 16.1 (c) are independent on C. Since every row family is private to one vertex and uniform, the probability that a given triple is admissible is bounded below (independent uniform vectors in F2^16), and, charging in the order delta(p4, .), gamma(p3, .), alpha7(p1, .), beta6(p2, .), beta7(p2, .) (each per-vertex failure 2^(-c m), as in R3), with the required failure probabilities met: for at least m/2 vertices v5 there are at least c m vertices v6 such that at least c m vertices v7 make (v5, v6, v7) admissible.

16.3 Level 1: the block matrices N^(v5). For fixed v5, the map eta(v5, P7) -> (M_(v5 v6))_(v6 in P6), M_(v5 v6) := J_(v5 v6) as a function of eta(v5, P7), is linear with block matrix N^(v5) = [N_(v5; v6 v7)] (rows v6, columns v7). Row v6 of N^(v5) depends on eta(v6, P7), private to v6 (16.1 (b)), and each block is linear in eta(v6 v7), hence uniform on a subspace that is nonzero for admissible (v5, v6, v7). A row process over v6 (Lemma A) gives: E_N = {for every v5 and every typical value of the fixed data (2^(O(m)) values), N^(v5) has span dimension >= c_N m on every set of >= m/2 rows}, with P(not E_N) <= exp(-c m^2) over eta(P6 x P7).

16.4 Level 2: the rows of J. Fix eta(P6 x P7) in E_N. For a typical v5, Lemma B in eta(v5, P7) (uniform, private to v5) and R1 give #{v6 : M_(v5 v6) != 0} >= 3 c' m except with probability 2^(-c' m), with c' chosen after c_N as in R2. Given eta(v5, P7), the block J_(v5 v6) is linear in eta(v5 v6), private to v5, so the row (J_(v5 v6))_(v6) is uniform on the direct sum of the images, of dimension >= #{v6 : M_(v5 v6) != 0}. The rows v5 depend on eta(v5, P6 u P7), private to v5, so they are independent given eta(P6 x P7); Lemma A over v5 gives E_J: J has span dimension >= c_J m on every set of >= m/2 rows, uniformly over typical data, except exp(-c m^2) over eta(P5 x P6, P5 x P7).

16.5 Conclusion. With E_N and E_J in place of the event E_J of Section 14 (now required uniformly also over alpha7(p1, .), as R4 (1) asks), Section 10 (i)-(iv) goes through for s = 7 unchanged, and the Theorem holds for s = 7 at every p in (0, 1/2] (Section 12 applies verbatim: every additional variable is private to a vertex or enters E_N). Status: PENDING AUDIT.

16.6 s >= 8 (C1479, r >= 3, open). The same nesting continues: M_(v5 v6) becomes multilinear of degree s - 6 in the blocks eta(v5, P7), ..., eta(v5, Ps); conditioning on all but one block makes it linear, with a block matrix whose rows are private to vertices of the next part. The induction requires, at depth t, the robust rank of block matrices whose entries are themselves multilinear in the blocks of depth > t, uniformly over their typical values; it has not been written.



## 17. NESTED ROW PROCESS: the general step (C1479 for every r; R667, round 1626)

17.1 Setting. Let Q_1, ..., Q_d (d >= 2) be the apex parts in a fixed order, each of size m (for the column small ball of Section 10, Q_1 = P5, Q_2 = P6, ..., Q_d = Ps, d = s - 4). For a tuple tau = (v_1, ..., v_d) the determinant det[A_tau; chi] has rows of three kinds: free rows (the variables of the form under study), pair rows eta(v_a v_b) (a < b), and fixed rows (all other apex rows, chi). Write E(tau) for this determinant as a polynomial in the free rows and the pair rows.
GENERAL NONVANISHING (exact check (4) of r1626_nested.py; proof): since [A; chi] is square and distinct rows are independent vector variables, det[A; chi] is a nonzero polynomial in any set of its rows iff the remaining rows together with chi are linearly independent on C. Call tau admissible for a given split if this holds.

17.2 Statement. For 1 <= a < d define, with the pair rows eta(v_a, Q_b) for b > a + 1 frozen (they are private to v_a),
  F_a(v_a, v_(a+1)) = sum over (v_(a+2), ..., v_d) of E(tau),
viewed as a polynomial in the free rows and in eta(v_a v_(a+1)). Claim NRP(d): there are c = c(s) > 0 and an event of probability >= 1 - exp(-c m^2) over the pair rows eta(Q_2 x Q_3), ..., eta(Q_(d-1) x Q_d) and the deeper blocks, on which, for every typical value of the fixed rows (nested typicality as in R3, now with one vertex family per part), the block matrix [F_1(v_1, v_2)] (rows v_1, columns v_2, each block linear in eta(v_1 v_2)) has span dimension >= c m on every set of >= m/2 rows, after a row process over v_1 with private rows eta(v_1, Q_2 u ... u Q_d).

17.3 Proof by induction on d.
- d = 2 (s = 6): F_1(v_1, v_2) = E(v_1, v_2) is linear in eta(v_1 v_2), private to v_1; a row v_1 is uniform on the direct sum of the images, of dimension >= #{v_2 : (v_1, v_2) admissible}; Lemma A gives the claim (Section 10 (i) with R1-R3).
- d - 1 to d. Fix v_1 and the frozen rows eta(v_1, Q_b), b >= 4. Then F_1(v_1, v_2) is linear in the block eta(v_1, Q_3) and equals the sum over v_3 of G(v_1; v_2 v_3), the part with eta(v_1, Q_3) supported on v_3 (exact checks (1), (2) at s = 8). The family G(v_1; ., .) is an instance of the depth-(d - 1) situation on the parts Q_2, ..., Q_d, with v_1 frozen: its blocks G(v_1; v_2 v_3) are linear in eta(v_2 v_3) given the deeper rows, and depend on the apex-apex rows only through rows at v_1, v_2, v_3 and deeper vertices (locality, check (2); at the next depth, check (3)). By NRP(d - 1), applied for every v_1 (a union over m vertices and over 2^(O(m)) typical values of the v_1-data), the block matrix [G(v_1; v_2 v_3)] (rows v_2, private eta(v_2, Q_3 u ... u Q_d)) has span dimension >= c' m on every set of >= m/2 rows, except exp(-c m^2) over the pair rows not involving Q_1.
- On that event, Lemma B in the v_1-private block eta(v_1, Q_3) and R1 give #{v_2 : F_1(v_1, v_2) != 0 as a polynomial in eta(v_1 v_2) and the free rows} >= 3 c'' m except 2^(-c'' m) for each typical v_1; then each row (F_1(v_1, v_2))_(v_2) is uniform, over eta(v_1, Q_2), on the direct sum of the images, and the rows are independent across v_1 (private eta(v_1, Q_2 u ... u Q_d)). Lemma A over v_1 gives NRP(d) with constants c(d) obtained from c(d - 1) as in R2.
The frozen rows eta(v_1, Q_b), b >= 4, are v_1-private; their typicality (they enter the admissibility of deeper tuples as fixed rows) is charged to v_1 with failure 2^(-c m), as in R3.

17.4 Consequence. NRP(s - 4) is the event E_J of Section 10 (i) for every s (the J matrix of Section 10 is [F_1(v5, v6)] with the alpha5, alpha6, beta5 rows free). Hence, pending audit, C1479 holds for every r and the Theorem of this document holds for every fixed s >= 4 and every p in (0, 1/2] (Section 12 applies at each depth: every S-bit is private to the vertex of its row process or belongs to a pair row of a deeper level). The constant c_s decreases at each of the s - 5 nesting levels (a fixed function per level), so it is positive for each fixed s.

17.5 Exact checks (experiments/s41/r1626_nested.py; s = 8, d0 = 26, 23 x 23 determinants, m = 2): (1) linearity of J in eta(v5, P7) and in eta(v5, P8): 24 cases; (2) decomposition J = sum over v7 of G and locality of G (eta(v6 v7') for v7' != v7, eta(v6' v7), a7, b7 at other v7); (3) depth-3 decomposition G = sum over v8 of O and locality of O (eta(v7 v8'), a8, b8 at other v8); 84 perturbations; (4) the general nonvanishing criterion on 300 random splits; 0 failures.




## Auditor revision (second AI audit, run 132, 2026-12-09)

Scope: Sections 15, 16, 17 (rounds 1624 to 1626) at blob 04086089, read against Sections 10, 12 to 14 and the run 131 revision. No statement was deleted. Verdict: second AI audit: no gap found in Section 16 (s = 7) and in the induction of Section 17 (every s), provided the statement NRP is read in the general form R5 and the constants as in R6; the p < 1/2 and typicality remarks R7, R8 are short arguments that the text only asserts. The Theorem remains conditional on R574 in degree C(s,2) (never audited line by line in general degree), R622, R640, R646. Not PROVEN: AI audit only.

R5 (the statement that the induction of 17.3 actually proves). NRP(d) as written in 17.2 has no frozen ancestors, and F_a is undefined for a > 1 (v_1, ..., v_(a-1) do not appear), while the step d - 1 to d applies the hypothesis to an instance with v_1 frozen, two more free rows (eta(v_1 v_2), located at the new row vertex, and eta(v_1 v_3), located at the new column vertex, which becomes the argument of the blocks) and new fixed row families (eta(v_1 v_b), b >= 4, located at the vertices of Q_b). The statement to induct on is: GENERAL NRP. Let the rows of [A_tau; chi] other than the pair rows among Q_1, ..., Q_d be split into free rows and fixed rows, in any way such that one free row sits at the vertex v_2 (the argument) and every fixed row is a function of one vertex of one part (and of frozen outside data). Then outside an event of probability exp(-c m^2) over the pair rows among Q_1, ..., Q_d, for every value of the fixed families that is typical in the nested sense of R8 (2^(O(m)) values), the block matrix [F_1(v_1, v_2)] has span dimension >= c m on every set of rows of size >= (1 - g/2) m. With this statement the base case and the step of 17.3 are correct as written: at depth j (ancestors v_1, ..., v_(j-1) frozen, rows v_j, columns v_(j+1)) the free rows are the three original ones, eta(v_a v_(a+1)) and eta(v_a v_(a+2)) for a < j, 2j + 1 rows in all besides the pair row eta(v_j v_(j+1)); the fixed rows contain eta(v_a v_b), b >= a + 3; GENERAL NONVANISHING (17.1) covers every such split (rederived: generalized Laplace expansion along the free rows, whose maximal minors are linearly independent polynomials; brute force T1 of the script).

R6 (row sets; constants). 'Every set of >= m/2 rows' (16.3, 16.4, 17.2, and R2 of run 131) is only usable if more than half of the rows are good; this is true at p = 1/2 (good fraction close to 1) but false for small q = 2p, where the good fraction g is of order a power of q. What Lemma B needs downstream is the span on row sets of size >= m - 3 c' m, so replace 'm/2' by '(1 - g/2) m' and choose 3 c' <= g/2 at each level; Lemma A is then run on the >= g m / 2 good rows of the set. The target spaces of the blocks have dimension d0^(number of free rows), not d0^3, at deeper levels (R1 applies with that dimension). Constants only.

R7 (S-masks of pair edges at p < 1/2; replaces 'Section 12 applies verbatim' in 16.5 and 17.4). Lemma B in the block eta(v_1, Q_3) is applied to the columns v_3 with v_1 v_3 in S only, a q-random column set private to v_1, and E_N (resp. the inner NRP event) gives the span on the full column set. Repair: treat the S-bits of the pair edges v_a v_b, b >= a + 2, as one more fixed family located at v_b (like the frozen rows eta(v_a v_b)), i.e. put 'all pair edges of tau in S' into admissibility for the edges that are arguments or frozen; the inner event is then required for every typical mask (2^m values per ancestor, inside the 2^(O(m)) union), and a mask is atypical with probability m 2^(-c m), charged to v_a. The S-bit of v_a v_(a+1) is private to v_a and thins the direct sum on which the row v_a is uniform (dimension >= q/2 times the count, Chernoff).

R8 (nested typicality, 16.2 and the last paragraph of 17.3). It closes for the following reason, which should be stated: all fixed vectors live in F2^C with |C| <= d0, which has finitely many subspaces (a number depending on s only). Call a family X on Q_b typical given earlier families Y on Q_b if for every subspace W the number of v with Y(v) in general position modulo W and X(v) outside W + span Y(v) is at least a fixed fraction of the number with Y(v) in general position modulo W; failure probability 2^(-c m) by Chernoff and a finite union. This gives the nested counts for all chains (v_1, ..., v_(b-1)) at once, for the frozen rows eta(v_a, Q_b) as well (they are independent across v_b given the chain). One point is new at s >= 7: the L2 data alpha_t(p1, .), t >= 7, and the L3 data beta_t(p2, .) enter the same admissibility condition, while the L2 event must be uniform over typical L3 data. Use Markov: P over (alpha_t(p1, .), beta(p2, .)) of 'beta not typical relative to alpha_t(p1, .)' is <= 2^(-c m), so outside a set of beta-values of probability 2^(-c m/2) (charged to the column p2) each row p1 is incompatible with probability <= 2^(-c m/2) over its private alpha_t(p1, .), independently across p1; 10 (ii) then applies.

Tests: audits/scripts/audit_sgen_s7_nested.py (T1 to T4, 1 s): general nonvanishing by brute force (200 cases, 0 disagreements); stacked rank >= span/d (2000 cases, 0 violations); K_(p1, v5) != 0 for s = 7 (m = 2, 3) and s = 8 (m = 2) in 300 of 300 random instances (no hidden characteristic-2 cancellation in the sum over deeper vertices); linearity of M_(v5 v6) in the block eta(v5, P7) on the 16 x 16 determinants (0 mismatches). These are consistency checks at m <= 3, not evidence for the asymptotic constants.


## 18. Response to audit run 132: GENERAL NRP with explicit constants (R671, round 1630)

18.1 Acceptance. The four MINOR findings of run 132 are accepted as stated: R5 (the general statement with frozen ancestors is what 17.3 proves), R6 (row sets of size >= (1 - g/2) m instead of m/2; target dimension d0 to the number of free rows), R7 (S-bits of the pair edges v_a v_b, b >= a + 2, are a fixed family at v_b; the S-bit of v_a v_(a+1) thins the direct sum by q/2), R8 (nested typicality through the finitely many subspaces of F2^C, with the Markov step for alpha_t(p1, .) against beta(p2, .)). Nothing in Sections 16, 17 is changed; this section writes the induction of R5 out with every constant, as asked in item 2 of the run 132 list.

18.2 Bookkeeping (R5, exact check (1) of r1630_gnrp.py). Chain v_1, ..., v_d (d = s - 4). At depth j (1 <= j <= d - 1; v_1, ..., v_(j-1) frozen, rows v_j, columns v_(j+1)) the pair rows split exactly into
- the linear variable eta(v_j v_(j+1));
- free rows eta(v_a v_(a+1)), eta(v_a v_(a+2)) for a < j (with the three original free rows: f_j = 2j + 1 free rows for j <= d - 2);
- fixed rows eta(v_a v_b), a < j, b >= a + 3, each a function of the single vertex v_b given the chain;
- inner rows eta(v_a v_b), j <= a < b, other than the linear variable (the variables of NRP at depth j + 1).
Target dimension of a block at depth j: D_j = d0^(f_j).

18.3 Statement GNRP(j). For every frozen chain (v_1, ..., v_(j-1)) and every value of the fixed families typical in the sense of R8 (and of the S-masks, R7), outside an event of probability exp(-x_j m^2 / 4) over the inner rows, the block matrix [F_j(v_j, v_(j+1))] has span dimension >= x_j m on every set of >= (1 - g/2) m rows. Here g in (0, 1) is the typical fraction of R8 (depends on s and q only).

18.4 Base j = d - 1. Row v_(d-1) is uniform on the direct sum of the images over the admissible v_d whose S-bit with v_(d-1) is present; by GENERAL NONVANISHING and typicality this has dimension >= (q/2) a_s m for every good row (a_s = admissible fraction of R8; Chernoff for the S-bits, failure 2^(-c m) charged to v_(d-1)). Lemma A applied to the >= g m / 2 good rows of any set of size >= (1 - g/2) m gives span >= x_(d-1) m with
  x_(d-1) = min(q a_s / 6, g / 8),
failure 2^(g m/2) 2^(-x m (g m/4 - x m)) <= 2^(-x m^2/8) for each set, and a union over 2^m sets.

18.5 Step j + 1 to j. Fix a typical row v_j and its private block eta(v_j, Q_(j+2)). By GNRP(j + 1) (applied with v_j frozen, R5) the linear map eta(v_j, Q_(j+2)) to (M(v_j, v_(j+1)))_(v_(j+1)) has, on every set Z of >= (1 - g/2) m columns v_(j+1), span >= x_(j+1) m, hence stacked rank >= x_(j+1) m / D_(j+1) (R1). If fewer than 3 c'_j m of the M(v_j, v_(j+1)) are nonzero, then the uniform image vanishes on a set Z of size >= m - 3 c'_j m >= (1 - g/2) m (as 3 c'_j <= g/2), which has probability <= 2^(-x_(j+1) m / D_(j+1)) for each Z (Lemma B); the union over Z costs binom(m, 3 c'_j m) <= 2^(H(3 c'_j) m) (exact check (2)). Choose
  H(3 c'_j) <= x_(j+1) / (2 D_(j+1)),  3 c'_j <= g/2,
so the failure is <= 2^(-x_(j+1) m / (2 D_(j+1))), charged to v_j. Given this, the row v_j is uniform, over eta(v_j v_(j+1)) and its S-bits (R7), on a direct sum of dimension >= (q/2) 3 c'_j m. Lemma A over the good rows (private data eta(v_j, Q_(j+1) u ... u Q_d), independent given the inner rows) gives GNRP(j) with
  x_j = min(q c'_j / 2, g / 8).
Every union is over 2^(O(m)) values of fixed data or row sets against exp(-x_j m^2/4).

18.6 Size of the constant. Since H(t) <= t log2(e/t), the choice 3 c'_j = t with t log2(e/t) = x_(j+1)/(2 D_(j+1)) is admissible, so log2(1/c'_j) <= log2(1/x_(j+1)) + log2 D_(j+1) + log2 log2(1/x_(j+1)) + O(1). Summing over the d - 2 steps with log2 D_(j+1) = (2j + 3) log2 d0:
  log2(1/c_s) <= 4 (s - 5)^2 log2 d0 + 2 (s - 5) log2(1/q) + 8 (s - 5) log2 s + 4,
for a_s = g = 1/2; for general a_s, g add (s - 5) log2(1/(a_s g)). Thus c_s >= q^(2(s-5)) d0^(-4 (s-5)^2) s^(-8(s-5)) / 16 (times the a_s, g factor): positive for each fixed s, quasi-polynomially small in s. Exact check (3): the recursion iterated numerically for s = 6..12 and q in {1, 1/2, 1/10} stays below this bound (maximum ratio 0.337).

18.7 Status. With run 131 (s <= 6) and run 132 (s = 7 and NRP), the Theorem of this document (C1420 for every fixed s and every p in (0, 1/2], null and planted) rests on R574 in general degree (audited in run 132 via R668, no gap found), R622, R640, R646, and DET-FORM R633 in general degree. This section adds explicit constants only and is pending audit.


## Auditor revision (second AI audit, run 133, 2026-12-09)

Scope: Section 18 (R671, round 1630) at blob 5b3d6b255a, read against Sections 16, 17 and the run 131, 132 revisions. No statement was deleted. Verdict: second AI audit: no gap found in GNRP(j) (18.2 to 18.5) and in the recursion and closed bound of 18.6 for the rank constant x_1; three MINOR points on constants and wording, repaired here. Not PROVEN: AI audit only.

R9 (failure probability in 18.3 to 18.5; replaces 'exp(-x_j m^2 / 4)' and '2^(-x m^2/8)'). The computation of 18.4 gives 2^(g m/2) 2^(-x m (g m/4 - x m)) <= 2^(g m/2) 2^(-x g m^2/8) (as x <= g/8), not 2^(-x m^2/8): the factor g (< 1, a power of q at small p) is missing, and exp(-x m^2/4) = 2^(-0.36 x m^2) is not reached for any g <= 1. Correct statement of GNRP(j): failure probability <= 2^(-x_j g m^2/8 + O(m)) <= exp(-x_j g m^2/16) for m >= m_0(s, q). Nothing downstream uses more than exp(-c m^2) against 2^(O(m)) unions, so the induction is unaffected.

R10 ('charged to v_(d-1)' in 18.4, 'charged to v_j' in 18.5). Lemma A needs the dimension bound dim W >= 3 x m for at least half of the rows it is run on, and whether a typical row v_j satisfies it is itself random (S-bits of v_j v_(j+1); in the step also the Lemma B event over eta(v_j, Q_(j+2))). The argument that closes this: these row events depend on data private to v_j (given the inner rows), so they are independent across v_j, each failing with probability <= 2 * 2^(-b m), where b = q a_s/12 in the base (Chernoff for Bin(a_s m, q) < q a_s m/2) and b = min(x_(j+1)/(2 D_(j+1)), q c'_j/2) in the step (Lemma B event; Chernoff for Bin(3 c'_j m, q) < 3 q c'_j m/2); hence P(at least g m/4 typical rows fail) <= 2^m 2^(-(b m - 1) g m/4). Outside this event every set of >= (1 - g/2) m rows contains >= g m/2 typical rows, of which >= g m/4 have dim W >= 3 x_j m, and Lemma A (its proof, run on these rows) gives the bound of R9. One checks b g/4 >= x_j g/8: in the base b >= x_(d-1)/2, and in the step x_(j+1)/(2 D_(j+1)) >= H(3 c'_j) >= 3 c'_j >= 6 x_j and q c'_j/2 >= x_j. So the exponent of R9 is the binding one.

R11 (18.6, wording and scope of the constant). (a) The quantity bounded in 18.6 is x_1, the rank constant of GNRP(1) (span >= x_1 m), not the constant c_s of the Theorem; the Theorem's constant is smaller by the remaining steps of Sections 6 and 10 (R2) and by the factor 2^(-d0) of SPARSE-VDC (|bias|^(2^d0) <= exp(-c m^2)), and m = floor(n1/s). (b) The bound x_1 >= q^(2(s-5)) d0^(-4(s-5)^2) s^(-8(s-5))/16 is exp(-Theta(s^2 log s)): it is not 'quasi-polynomially small in s' (that would be exp(-polylog s)). The conclusion 'positive for each fixed s' is what is used and is correct. (c) f_j = 2 j + 1 holds for every j <= d - 1 (not only j <= d - 2), and sum over j = 1..d-2 of (2 j + 3) = (s - 6)(s - 2) <= 4 (s - 5)^2.

Tests: audits/scripts/audit_sgen_gnrp_constants.py (1 s): the recursion of 18.4, 18.5 iterated with the largest admissible c'_j (bisection on H(3 c') <= x/(2 D)), s = 6..14, q in {1, 1/2, 1/10, 1/100}, a_s = g = 1/2: log2(1/x_1) is at most 0.348 times the bound of 18.6 (author: 0.337 on s <= 12); e.g. s = 7, q = 1: 33.9 against 116.9. This checks arithmetic only; the values of a_s and g are not computed anywhere.
