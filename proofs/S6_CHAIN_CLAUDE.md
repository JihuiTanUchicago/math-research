# The 6-clique parity has bias exp(-c n^2) at p = 1/2: a self-contained account (Claude line)

Status: PENDING AUDIT. This document consolidates R574, R575, R622 (AFFINE-EXP-MOMENT), R633 (DET-FORM), R634 (APEX-PAIR), R636 (APEX-FACTOR), R637 (K-INDEPENDENCE), R638-R639 (linearizations, COLUMN-PROCESS), R640 (RANK-CODE SELECTION), R641 (ROW-BLOCK PROCESS) and R642 (TYPE-KRONECKER) into one proof, in the style of proofs/S4_CHAIN_CLAUDE.md and proofs/S5_CHAIN_CLAUDE.md. Writing it exposed one constant adjustment (F334, Section 9): beta must be 0.15, not 0.07.

## Theorem

There is c > 0 such that the 6-clique parity P (sum over 6-sets of the product of the fifteen edge indicators, mod 2) of G(n, 1/2) satisfies |bias(P)| <= exp(-c n^2). (Null model only; general p and the planted model are C1470.)

## 0. Setup

- Partition [n] into six parts A1, B, A2, C, D, E of size m = floor(n/6) (leftover vertices conditioned). L = A1 u B u A2, R = C u D u E.
- Free variables: all cross edges L x R. Fixed (conditioned): edges inside L (G_L) and inside R (G_R).
- p = 1/2, so q = 2p = 1 and the random set S of R574 is the set of all free edges: there are no S-masks and every direction bit h_j(e) is uniform.
- All ranks over F2. Constants c, c1, ... are positive absolute constants that may change from line to line.

## 1. Degree-9 SPARSE-VDC (R574)

A 6-set with i vertices in L has i (6 - i) <= 9 cross edges, with equality only for i = 3. After conditioning on G_L, G_R the parity is a polynomial of degree <= 9 in the free variables, and R574 with Jensen gives
  |bias P|^(2^7) <= E 2^(-rank M_(h1..h7)/2),
h1, ..., h7 independent uniform subsets of the free edges, M the alternating matrix of the quadratic part of D_h1 ... D_h7 P. Only 6-sets of type (3,3) contribute to this quadratic part (a monomial of degree <= 8 has no quadratic part after seven derivatives).

## 2. DET-FORM and the flattening (R633)

For e = ac (a in A1, c in C) and f = bd (b in B, d in D) the 6-sets of type (3,3) containing e, f are {a, b, x, c, d, g} with x in L - {a, b}, g in R - {c, d}. Over F2 the permanent of the direction matrix is its determinant, so
  F6[(ac),(bd)] = G_L[a,b] G_R[c,d] sum over (x,g) of G_L[a,x] G_L[b,x] G_R[c,g] G_R[d,g] det[h_j(e_i)],
e ranging over (ad, ag, bc, bg, xc, xd, xg) and j over 1..7. Let F be the submatrix of M on rows A1 x C and columns B x D; rank M >= rank F and, by Cauchy-Schwarz, it suffices to prove E 2^(-rank F) <= exp(-c m^2). (Exact check: r1591_six.py, 18 coefficients.)

## 3. Apex-pair bits (R634, R637)

Fix h2..h7 and all h1-bits except those on A2 x E. An edge x0 g0 with x0 in A2, g0 in E can only be the edge x g of a completion with (x, g) = (x0, g0). Expanding the determinant along that row,
  F = F0 + sum over (x0, g0) of h1(x0 g0) W_(x0 g0),
  W_(x0 g0)[(ac),(bd)] = G_L[a,b] G_R[c,d] G_L[a,x0] G_L[b,x0] G_R[c,g0] G_R[d,g0] K,
K = det over F2 of [h_j(e)], e in (ad, a g0, bc, b g0, x0 c, x0 d), j = 2..7. K involves only direction bits on cross edges, so it is independent of all graph bits (R637). (Exact checks: r1592_apexpair.py, 15 toggles; r1595_kindep.py, 18 toggles of graph bits.)

## 4. Exponential moment and apex factorization (R622, R636)

AFFINE-EXP-MOMENT: E 2^(-rank F) <= P(x^T W_(x0 g) y = 0 for all (x0, g) in A2 x E), with x, y uniform dual vectors on the rows and columns of F. The bits nA(x0) = G_L[A1, x0], nB(x0) = G_L[B, x0] enter W only as row and column masks and are independent across x0, so conditionally on everything else
  P(all conditions) = prod over x0 of 2^(-arank T^x0),  T^x0[a,b,g] = G_L[a,b] sum over (c,d) of x[a,c] y[b,d] G_R[c,g] G_R[d,g] G_R[c,d] K_(x0 g)(a,b,c,d).
(Exact check: r1594_apexfactor.py, enumeration over all 2^12 apex bits.) It suffices to show: outside an event of probability exp(-c m^2), arank T^x0 >= c m for at least m/2 vertices x0 in A2.

## 5. Types of an apex (R642)

For an apex x0 put v_c = h(x0 c) and w_d = h(x0 d) in F2^6 (j = 2..7 relabeled 0..5), and S5 = coordinates 1..5. Let C1 = {c : v_c|S5 != 0}, D1 = {d : w_d|S5 != 0}; indices outside C1 (D1) give zero rows (columns) of every cofactor below and are dropped. Call x0 typical if each of the 31 nonzero S5-types has (1 +- 0.1) m/32 elements in C1 and in D1. Atypical x0 have probability exp(-c m) each, independently across x0, so more than m/2 atypical x0 have probability exp(-c m^2). From now on x0 is a fixed typical apex.

[Auditor note, 2026-12-09, run 130 (second AI audit), on 'zero rows (columns) of every cofactor below'. MINOR, scope: this holds only for the cofactors with k = 0 (rows (b,0)): omega_(0,k1) = det[h(ad), e_k1, h(bc), e_0, v_c, w_d] has the rows e_0 and v_c, which are dependent when v_c|S5 = 0 (same for w_d). For k != 0 it is false: det[e_3, e_4, e_5, e_1, v, w] = 1 for v = e_0, w = e_2 (test A2b). So 'L_g = sum over c in C1 of gamma_c Lam_c(delta)' in 7.2 is true for the submatrix L_g^0 of the rows (b,0) of L_g and not for L_g. Reading that makes Sections 7.1 to 7.5 consistent: in 7.2 apply the selection to L_g^0 (7.3 already uses only the rows (b,0) of Sigma_Delta), and in 7.1 use rank L_g >= rank L_g^0. No consequence for the theorem.]

## 6. Linearizations

(6.1, R638) Laplace along the row b g: K = sum over k of h_k(bg) cof_k, cof_k free of h(bg).
(6.2, R639) Laplace along the row a g: cof_k = sum over k1 of h_k1(ag) omega_(k,k1)(a,b,c,d), omega free of g.
(6.3, R641) Laplace along the row bc: omega_(k,k1) = sum over j of h_j(bc) nu_(k,k1,j)(a,c,d), nu free of b.
(6.4, R642) Laplace along the row ad: nu_(0,k1,j) = sum over i of h_i(ad) mu_(k1,j,i)(c,d), mu = det[e_i, e_k1, e_j, e_0, v_c, w_d].
(Exact checks: r1595_kindep.py, r1596_colproc.py, r1598_rowblock.py, r1599_types.py; 0 failures.)

## 7. The four processes

For u in F2^A1 let M_u = sum over a of u_a T^x0[a, ., .] (a B x E matrix); 2^(-arank T^x0) = E_u 2^(-rank M_u). Light u (|u| < delta m) contribute at most 2^((H(delta) - 1) m); fix a heavy u.

(7.1 Column process over g, R639.) Given the shared family F = (x, y, G_L[A1,B], G_R[C,D], h on A1 x D, B x C, x0 x (C u D)), the columns M_u[., g] are independent across g (they use G_R[C u D, g] and h on A1 x {g}, B x {g}). By 6.1-6.2, M_u[b,g] = <h(bg), (L_g H_g)_b>, H_g = (h(ag))_a. If every column satisfies P(M_u[., g] in V | F) <= 2^(-c1 m) for dim V <= eps m, then P(rank M_u < eps m | F) <= 2^m 2^(-c1 m (1 - eps) m). The per-column bound follows from rank L_g >= rho m (union over the zero set of L_b H_g, then the Odlyzko bound on the uniform entries h(bg)) with eps small in terms of rho.

(7.2 Selection over gamma = G_R[C1, g], R640, R643.) L_g = sum over c in C1 of gamma_c Lam_c(delta), delta = G_R[D1, g]. If every combination over Delta in C1 with |Delta| >= beta |C1| has rank >= 2 rho m, the low set has Hamming diameter < beta |C1| and P(rank L_g < rho m) <= P(Bin(|C1|, 1/2) <= beta |C1|) = exp(-c m) for beta < 1/2. Light delta (|delta| < |D1|/4) and atypical type counts inside D1 and delta have probability exp(-c m) per g and are absorbed in the per-column bound.

(7.3 Row process over b, R641.) For fixed Delta and delta, row (b,0) of Sigma_Delta = sum over c in Delta of Lam_c(delta) is Gamma_b eta_b with eta_b = h(b, Delta) uniform and private to b; given F1 = (x, u, G_R[C,D], h on A1 x D, x0 x (C u D)) the b-private families (G_L[A1,b], y[b,.], h(b,C)) are independent. If P(rank Gamma_b < 3 rho m | F1) <= 2^(-c1 m), then P(rank Sigma_Delta < 2 rho m | F1) <= 2^m 2^(-c1 m (1 - 2 rho) m), and a union over the 2^m sets Delta and 2^m vectors delta keeps exp(-c m^2).

(7.4 Selection over y[b,.] and the row mask, R642 (d), (e).) Gamma_b = R_b Y_b with Y_b = sum over d in D1 and delta of y[b,d] Xi_d and R_b the row-block mask G_L[a,b] (a in supp u). RANK-CODE SELECTION in the uniform y gives rank Y_b >= R except 2^(-c m), provided every combination over Delta1 in D1 and delta with |Delta1| >= beta |D1 and delta| has rank >= 2R; the row mask keeps R/6 independent rows from distinct a-blocks with probability 1/2 each, so rank Gamma_b >= R/24 except exp(-c R).

(7.5 Row process over a and types, R642 (a)-(c).) Row (a,k1) of sum over d in Delta1 of Xi_d equals Theta_a h(a, Delta1) with (x[a,.], h(a,D)) private to a. On rows of type v and columns of type w, Theta_a = (x-masked G_R[Delta_v, Delta1_w]) Kronecker M_vw, and M_vw != 0 for v|S5 != w|S5 (TYPE lemma, choosing k1 by (v,w)). Since x0 is typical and beta > 2 (1.1)/31 relative to the sets actually used (Section 9), Delta has a type v and Delta1 a type w != v with |Delta_v|, |Delta1_w| >= gamma m. RANDOM-RANK (R575) with a union over the 4^m pairs (I, J) gives rank G_R[I,J] >= c gamma m for all |I|, |J| >= gamma m/4 except exp(-c m^2); with |I_a| >= |Delta_v|/4 (Chernoff on x[a,.], exp(-c m) per a) the a-row process gives the required rank for all (Delta, Delta1, delta) at once except exp(-c m^2).

## 8. Assembly

7.5 gives 7.4; 7.4 gives the hypothesis of 7.3; 7.3 gives the code property of 7.2 for all delta; 7.2 gives rank L_g >= rho m except exp(-c m) per g; 7.1 gives rank M_u >= eps m for all heavy u except exp(-c m^2); hence arank T^x0 >= c m for every typical x0 outside an event of probability exp(-c m^2). By Section 5 at least m/2 apices are typical except exp(-c m^2), so Section 4 gives E 2^(-rank F) <= exp(-c m^2) + 2^(-c m^2/2), and Section 1 gives |bias P| <= exp(-c n^2).

## 9. Constants (and F334)

- eps, rho: any eps < rho/24 with rho = 1/8 works in 7.1 (zero-set union 2^(H(2 eps) m) against 2^(-(rho - 12 eps) m)).
- beta: in 7.2 the sets Delta are in C1, in 7.4 the sets Delta1 are in D1 and delta, which has about |D1|/2 elements. The type argument of 7.5 needs |Delta1| >= 2 (1.1) |D1|/31 at least, i.e. beta |D1 and delta| >= 0.071 |D1|, so beta >= 0.15 (F334: the value 0.07 in R642 is too small by this factor 2). With beta = 0.15: in 7.2, P(Bin(n, 1/2) <= 0.15 n) = exp(-c n); in 7.4, 2^(H(0.15)) 2^(-0.85) = 2^(0.61 - 0.85) < 1. Both remain exponentially small.
- gamma = (0.15 - 0.071)/31 (1/2) >= 0.001, R = c gamma m, and c in the theorem is a small absolute constant (no attempt to optimize).

[Auditor note, 2026-12-09, run 130 (second AI audit), on the constants. MINOR, three points. (1) 'any eps < rho/24 with rho = 1/8' is false near rho/24: the condition of 7.1 is H(2 eps) + 12 eps < rho, and at eps = rho/24 the left side is 0.146 > 0.125; eps <= rho/30 works for rho = 1/8 (test A5). (2) rho = 1/8 is incompatible with 7.3, 7.4: 7.4 delivers rank Gamma_b >= R/24 with R = c gamma m <= 0.001 m, while 7.3 needs rank Gamma_b >= 3 rho m = 3m/8 (and Gamma_b cannot have rank 9m in any case). Take rho = R/(72 m) = c gamma/72, a small absolute constant; 7.1, 7.2, 7.3 hold for every rho > 0, with eps chosen so that H(2 eps) + 12 eps < rho (eps = rho/60 suffices for rho >= 10^(-5); in general eps of order rho/log(1/rho)). The order of choice is gamma, R, rho, eps, c. (3) F334 is conservative, not necessary: 7.2 already discards g whose delta has atypical type counts, so each type class of 'D1 and delta' has at most about 1.1/31 of 'D1 and delta', and any beta > 0.04 relative to that set (0.07 included) leaves a second type; beta = 0.15 is also fine and is the value to keep if type counts are controlled only in D1. With these readings the chain of Section 8 has no gap found.]

## Appendix: exact checks (experiments/s41/)

| Step | Script | Cases | Failures |
|---|---|---|---|
| DET-FORM flattening | r1591_six.py | 18 coefficients | 0 |
| APEX-PAIR | r1592_apexpair.py | 15 toggles | 0 |
| APEX-FACTOR | r1594_apexfactor.py | 5 instances, 2^12 bits | 0 |
| K-INDEPENDENCE | r1595_kindep.py | 18 toggles | 0 |
| Laplace in bg | r1595_kindep.py | 200 matrices | 0 |
| Laplace in ag | r1596_colproc.py | 180 entries | 0 |
| RANK-CODE SELECTION | r1597_rankcode.py | 30 families | 0 |
| Laplace in bc | r1598_rowblock.py | 2430 entries | 0 |
| Laplace in ad, TYPE, Kronecker | r1599_types.py | 900; 4096 pairs; 3600 | 0 |
| Bernoulli ball (R643) | r1600_ball.py | 96 | 0 |

## Dependencies not proved here

R574 (SPARSE-VDC, any degree), R575 (RANDOM-RANK), R622 (AFFINE-EXP-MOMENT), the Odlyzko bound and Chernoff bounds.

## 10. General p in (0.08, 1/2] (R645, round 1602)

For q = 2p < 1 the proof above changes in four places.
1. Apex factorization (Section 4). The apex bits nA(x0), nB(x0) are Bernoulli(p). The factor for x0 is P_p(T^x0(nA, nB, .) = 0) <= E_(nA) (1-p)^(rank M_nA) (PIVOT bound: a Bernoulli(p) vector lies in a subspace of codimension r with probability at most (1-p)^r). Light nA (|nA| < delta m, delta < p) has probability exp(-c m). Only apex pairs with x0 g in S are free, so g ranges over E_x0 = {g : x0 g in S}, of size >= q m/2 except exp(-c m).
2. Masks. Direction bits are uniform only on S. In 7.1, 7.3 and 7.5 the vectors H_g, eta_b and h(a, .) are uniform on their S-coordinates; the S-bits involved (A1 x {g}, {b} x C, {a} x D) are private to the same vertex as the process variable, so they act as column-block masks of density q on L_g, Gamma_b and Theta_a. The dual vectors x, y vanish off S (rows ac, columns bd not in S), which adds row masks private to a or b. A matrix of rank R has R/6 independent columns in distinct blocks; each block survives with probability >= min(p, q), so the masked rank is >= min(p,q) R/12 except exp(-c R).
[Auditor note, 2026-12-09, run 130 (second AI audit), on item 2. MINOR, one mask is not listed: in 7.1 the Odlyzko entries are M_u[b,g] = <h(bg), z_b>, and h(bg) = 0 when bg is not in S, so the column is uniform only on {b : z_b != 0 and bg in S}. The S-bits on B x {g} are private to g and independent of z, so this set has at least q/2 of the blocks with z_b != 0 except exp(-c m); the per-column bound holds with eps replaced by q eps/2. The mask on H_g is the repair of run 129 (Auditor revision after Section 461 of MILESTONE_B_FILTERS_CLAUDE.md, item 4).]
3. Thresholds. Take beta_gamma = 0.08 in 7.2 (Delta in C1). Since every type class has at most 1.1 |C1|/31 < 0.036 |C1| elements, Delta meets at least two type classes in >= gamma m points; hence in 7.5 any Delta1 meeting one type class in gamma m points gives a pair v != w. The y-selection in 7.4 can use beta_y = 0.1 (y uniform on its S-coordinates). SHARP RANK-CODE SELECTION (R643) handles gamma = G_R[C1,g], Bernoulli(p), for beta_gamma = 0.08 < p.
4. Types. C1 = {c : x0 c in S, v_c|S5 != 0} has about q (31/32) m elements and each type about q m/32; atypical apices have probability exp(-c m), independently across x0.
With these changes every step of Sections 5-8 holds with constants depending on p, and |bias_p(6-clique parity)| <= exp(-c(p) n^2) for every fixed p in (0.08, 1/2]. Exact checks: r1602_biased.py (PIVOT bound, biased factorization, TWO-TYPES).

## 11. Planted version (R646, round 1603)

Let K be the planted clique, |K| <= (1 - eps) n. Condition on all edges incident to K and run Sections 0-10 on V - K. A 6-set meeting K has at most 5 vertices outside K and at most 6 free cross edges, so its monomials have degree <= 6 < 9 and do not contribute to the quadratic part of D_h1 ... D_h7 P. Hence |bias_planted| <= exp(-c(p) (n - |K|)^2) <= exp(-c(p, eps) n^2). Exact check: r1603_planted.py.

## Auditor revision (2026-12-09, second AI audit, run 130)

Scope: whole document (Sections 0 to 11), line by line, together with Sections 462 to 464 of proofs/MILESTONE_B_FILTERS_CLAUDE.md; every identity and every probability step rederived by hand. Not checked: R574 (SPARSE-VDC, degree 9, biased and planted forms), R575 (RANDOM-RANK), R622 (AFFINE-EXP-MOMENT, audited in run 126), R643 (SHARP RANK-CODE SELECTION, Section 465, used only in Section 10); the author's scripts were not rerun. Nothing in the original text was changed or deleted; three annotations '[Auditor note, 2026-12-09, run 130 ...]' were inserted (end of Section 5, end of Section 9, Section 10 item 2).
1. No GAP and no ERROR found in the chain of Section 8. The conditioning order (typical apex from the x0-local bits; code properties from the shared family; per-column, per-row bounds from vertex-private families) agrees with the corrected statement C1467' of audit run 129.
2. MINOR (Section 5, 7.2): dropping the indices outside C1, D1 is valid only on the rows (b,0); read L_g as its submatrix of rows (b,0).
3. MINOR (Section 9): eps < rho/24 does not suffice at rho = 1/8; rho = 1/8 is incompatible with rank Gamma_b >= R/24, take rho = c gamma/72; F334 (beta = 0.15) is sufficient but not necessary.
4. MINOR (Section 10): the S-mask on the entries h(bg) of 7.1 is missing from the list; factor q/2 on eps.
Tests: audits/scripts/audit_s6_chain.py (A1 to A5). Details: audits/AUDIT_S6_CHAIN_CLAUDE.md.
Verdict: second AI audit: no gap found (three MINOR points annotated), conditional on R574 in degree 9 and on R575, R622, R643 as registered. This is not an independent human review.
