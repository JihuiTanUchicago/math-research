# The 5-clique parity has bias exp(-c n^2): a self-contained account (Claude line)

Status: PENDING AUDIT. This document consolidates R574, R575, R618 (MASKED-RANDOM-RANK), R621, R622 (i), R629, R631 and the S-mask bookkeeping requested in F329 into one proof, in the style of proofs/S4_CHAIN_CLAUDE.md. No claim beyond those entries except the explicit S-mask bookkeeping of Section 6, which is new and is checked in r1590_rowspan_masked.py.

## Theorem

For every fixed p in (0, 1/2] there is c = c(p) > 0 such that the 5-clique parity P (sum over 5-sets of the product of the ten edge indicators, mod 2) of a p-random graph on [n] satisfies |bias_p(P)| <= exp(-c n^2). The same holds when a vertex set K with |K| = k <= n/20, independent of the partition below, has all its edges forced present.

## 0. Setup

- Partition [n] into five parts A1, B, C, D1, D2 of size m = floor(n/5) (leftover vertices are conditioned). L = A1 u B, R = C u D1 u D2.
- Free variables: all cross edges L x R. Fixed (conditioned): edges inside L (G_L) and inside R (G_R).
- q = 2p <= 1. All ranks over F2. "exp(-c m^2)" means at most exp(-c m^2) for some c = c(p) > 0 that may change.

## 1. Degree-6 SPARSE-VDC (R574)

A 5-set with i vertices in L has i (5 - i) <= 6 cross edges, so after conditioning on G_L, G_R the parity is a polynomial of degree <= 6 in the free variables. R574 (any degree, as registered) and Jensen give
  |bias_p P|^16 <= E 2^(-rank M_(h1..h4)[S,S]/2),
with S a q-random set of free edges, h1, ..., h4 independent uniform subsets of S (so h_i(e) = 0 for e not in S and h_i(e) is uniform for e in S), and M the alternating matrix of the quadratic part of D_h1 ... D_h4 P restricted to S.

## 2. FIVE-FLAT (R621)

For a multilinear degree-6 monomial, the quadratic coefficient of z_e z_f in D_h1 ... D_h4 is Perm = sum over bijections of the other four variables onto h1..h4. For e = ac (a in A1, c in C) and f = b d2 (b in B, d2 in D1), with both in S, the 5-sets containing e and f are {a, b, c, d2, g}, g in R - {c, d2}, and {a, b, x, c, d2}, x in L - {a, b}; hence the entry of M is
  F5[(ac),(b d2)] = G_L[a,b] G_R[c,d2] ( sum_g G_R[c,g] G_R[d2,g] Perm(a d2, a g, b c, b g) + sum_x G_L[a,x] G_L[b,x] Perm(a d2, b c, x c, x d2) ).
Let F be the submatrix of M on rows {ac in S : a in A1, c in C} and columns {b d2 in S : b in B, d2 in D1}; rank M >= rank F. By Cauchy-Schwarz it suffices to prove E 2^(-rank F) <= exp(-c m^2). (Exact check: r1578_five.py.)

## 3. Off-block bits and row locality (R629)

Fix h2, h3, h4 and all h1-bits except u_ad = h1(ad) for a in A1, d in D2, ad in S. The edge ad cannot be a d2 (d2 in D1), b c, b g, x c or x d2 (part types); it equals a g iff the row is in block a and the apex is g = d. Hence F = F0 + sum over ad of u_ad W_ad with W_ad supported in row block a,
  W_ad[(ac),(b d2)] = G_L[a,b] G_R[c,d2] G_R[c,d] G_R[d2,d] Pi3(a d2, b c, b d),
Pi3 the sum over bijections of the three edges onto h2, h3, h4 (all vanishing off S). (Exact check: r1587_apexrow.py.)

## 4. Exponential moment and row factorization (R622 (i), R629)

The bits u_ad are independent and uniform. AFFINE-EXP-MOMENT: E_u 2^(-rank F) <= P_(x,y)(x_a^T W_ad y = 0 for all a in A1, d in D2 with ad in S). The vector x splits into row blocks x_a, independent and uniform, so given y the probability is prod over a of 2^(-r_a), r_a = rank V_a, V_a[c,d] = (W_ad y)[c] for c with ac in S and d with ad in S. Outer variables O1: y, G_R, S and h2, h3, h4 on B x C, B x D1, B x D2. Row variables of a: G_L[a, .], the S-bits on a x C, a x D1, a x D2 and h2, h3, h4 on a x D1; they are iid across a given O1. Therefore E 2^(-rank F) <= E_(O1) phi1^(|A1|), phi1 = E_(row variables) 2^(-r_a).

## 5. Reduction to fixed row configurations

A row configuration rho_a is a value of the row variables; it has O(m) bits. Call it typical if G_L[a, .] has weight >= p m/2, each of C_a = {c : ac in S}, D1_a, D2_a (defined likewise) has size >= q m/2, and h4(a, .) restricted to D1_a has weight >= q m/8; atypical configurations have probability <= exp(-c m) <= 2^(-gamma m) (Chernoff), gamma small. It suffices to show: for every fixed typical rho_a, P_(O1)(r_a < gamma m) <= exp(-c m^2). Indeed, a union over the 2^(O(m)) configurations then shows that, except for O1 in a set of probability exp(-c m^2), every typical rho_a has r_a >= gamma m, so phi1 <= 2^(-gamma m) + 2^(-gamma m) and E_(O1) phi1^(|A1|) <= exp(-c m^2) + (2^(1 - gamma m))^(|A1|) = exp(-c m^2), using |A1| >= q m/2 rows with ac in S for some c (and |A1| = m).

## 6. The row-span identity with S-masks (R631, F329 resolved)

With rho_a fixed, write y1[b,d2] = [b d2 in S] y[b,d2] (iid Bernoulli(q/2)), and for b in B, j in {2,3,4}:
  nu_(b,jk)^(c)(d) = G_L[a,b] sum over d2 in D1 of G_R[c,d2] G_R[d2,d] y1[b,d2] h_l(a,d2)   ({j,k,l} = {2,3,4}),
  eta_(b,j)^(c)(d) = sum over k != j of h_k(b,d) nu_(b,jk)^(c)(d)   (h_k(b,d) = 0 unless bd in S).
Then V_a[c,d] = G_R[c,d] Q[c,d] on C_a x D2_a, and row c of Q equals sum over b with bc in S and j of h_j(bc) eta_(b,j)^(c). (Exact check: r1590_rowspan_masked.py, 171 entries with all S-masks, no failure; unmasked: r1589_rowspan.py.)

## 7. The rank of V_a (R631 with masks)

Fix a typical rho_a. Let D1' = {d2 in D1_a : h4(a, d2) = 1}, of size >= q m/8. The following hold, each outside an event of probability exp(-c m^2) over O1, the events being revealed in this order.
(1) delta = G_R[D1, D2] has rank >= c|U| on the rows U and columns D2_a, for every U in D1' with |U| >= eps m (RANDOM-RANK, union over at most 2^m sets U).
(2) For every such U, at least c m rows b in B with G_L[a,b] = 1 have z_(b,U) := sum over d2 in U of y1[b,d2] delta_(d2) of weight >= c_h m on D2_a. Proof: the coefficients y1[b, .] are iid Bernoulli(q/2) (S-masks turn uniform coefficients into biased ones), so by the pivot bound P(z_(b,U) = v) <= (1 - q/2)^(rank) for every v and P(weight < c_h m) <= 2^(H(c_h) m) (1 - q/2)^(c eps m) <= 2^(-c3 m) once H(c_h) < c eps log2(1/(1 - q/2))/2; the rows b are independent, so fewer than c m heavy rows has probability <= 2^m 2^(-c3 m (p m/2 - c m)); union over U.
(3) U_c = {d2 in D1' : G_R[c,d2] = 1} has |U_c| >= eps m for all but m/8 rows c in C_a (sizes Bin(|D1'|, p), independent over c; eps < p q/16).
(4) For such c, nu_(b,23)^(c) = z_(b,U_c) restricted to G_L[a,b] = 1 is heavy for >= c m rows b, by (2). Restrict further to b with bc in S (B_c, a q-thinning independent over c and of everything used so far): at least c q m/2 such b, except exp(-c m) per c, and fewer than m/8 exceptional c except exp(-c m^2). For these b, eta_(b,2)^(c)(d) = [bd in S](h3(b,d) nu_(b,23)^(c)(d) + h4(b,d) nu_(b,24)^(c)(d)) has independent uniform entries on the set {d : bd in S, nu_23 or nu_24 nonzero}, which has size >= q c_h m/2 except exp(-c m); the vectors eta_(b,2)^(c) are independent across b (each uses its own h3(b, .), h4(b, .)). MASKED-RANDOM-RANK (p = 1/2) gives dim span{eta_(b,2)^(c) : b in B_c} >= c1 m for all such c (union over at most m rows c).
(5) Row c of Q is uniform on span{eta_(b,j)^(c) : b in B_c, j} (coefficients h_j(bc) iid uniform, independent across c and of everything else), hence light (weight < c0 m on D2_a) with probability <= |Ball(c0 m)| 2^(-c1 m) <= 2^(-c2 m) for c0 small. Rows c are independent given the variables revealed in (1)-(4), so Q has at least c0 m heavy rows in C_a except with probability 2^m 2^(-c2 m (3 m q/8 - c0 m)) = exp(-c m^2).
(6) G_R[C, D2] is independent of Q (Q uses G_R only on C x D1 and D1 x D2). MASKED-RANDOM-RANK with r, w >= c0 m gives rank(G_R[C_a, D2_a] o Q) >= gamma m except exp(-c m^2), for gamma < c0 log2(1/(1-p))/2.

[Auditor note, run 128 (second AI audit), on steps (3) to (5). MINOR, constants: C_a is only known to have size >= q m/2, so 'all but m/8 rows c' in (3) and 'fewer than m/8 exceptional c' in (4) leave q m/2 - m/4 good rows, which is not the 3 m q/8 used in (5) and is negative for q < 1/2 (p < 1/4). Read both exceptional counts as q m/16: the probabilities stay exp(-c m^2) (more than q m/16 failures among independent events of probability 2^(-c m) each has probability <= 2^m 2^(-c q m^2/16)), and then at least q m/2 - q m/8 = 3 q m/8 rows c of C_a are good, as (5) says. MINOR, missing aggregation in (4): 'the mask {d : bd in S, nu_23 or nu_24 nonzero} has size >= q c_h m/2 except exp(-c m)' is a statement per pair (b, c), and exp(-c m) per row is not enough for the union over c. What is needed and true: for a fixed good c, the S-bits on b x D2 are independent across b and independent of the variables of (1) to (3) and of S on B x C, so among the >= c q m/2 rows b of B_c with heavy nu_23 at most half lose their weight under the thinning, except with probability 2^m exp(-c m * c q m/4) = exp(-c m^2); MASKED-RANDOM-RANK is then applied with r >= c q m/4 rows of weight w >= q c_h m/2, and the union over c is over at most m events of probability exp(-c m^2). In (1), RANDOM-RANK is used in the form P(a k x N Bernoulli(p) matrix has rank <= r) <= 2^k (1-p)^((N-r)(k-r)), here k = |U| >= eps m, N = |D2_a| >= q m/2, r = c|U| with c <= q/4 (so that r <= N/2); rederived, OK. In (2), the pivot bound P(z = v) <= (1 - q/2)^rank needs q/2 <= 1/2, true (test E5). No other finding in Sections 0 to 9; see the Auditor revision at the end.]

## 8. Constants

Order: c (rank of delta), eps < p q/16, c_h (step 2), c1 (step 4), c0 (step 5), gamma (step 6 and Section 5). Then Sections 5-7 give E 2^(-rank F) <= exp(-c m^2), Section 2 gives |bias|^16 <= exp(-c m^2/2), so |bias_p(P)| <= exp(-c n^2).

## 9. Planted version (as R615)

With K planted (|K| = k <= n/20, independent of the partition), delete the rows (a,c) and columns (b,d2) with a, b, c or d2 in K and the bits u_ad with a or d in K. Every surviving entry involves only edges among {a, b, c, d2} (none in K) and edges from these to one apex g in R or x in L; such edges have at most one endpoint in K and are therefore p-random (only edges with both endpoints in K are forced). The surviving matrix and bits have the null law on the parts minus K (the apex ranges keep their full sets), and the planted SPARSE-VDC uses S1 = S - E(K), which removes only edges inside K. Sections 3-8 apply with m replaced by m - k >= m/2.

## Appendix: exact checks (experiments/s41/)

| section | script | what it checks |
|---|---|---|
| 2 | r1578_five.py | FIVE-FLAT coefficient against finite differences of the full 5-clique parity |
| 3 | r1587_apexrow.py | support and coefficient of the off-block bits |
| 4 | r1579_affine.py (part 1) | AFFINE-EXP-MOMENT |
| 6 | r1589_rowspan.py, r1590_rowspan_masked.py | row-span identity, without and with S-masks |
| 7 | r1575_maskedrank.py | MASKED-RANDOM-RANK |
| 7 | r1576_light.py (part 1) | Hamming-ball bound used for light probabilities |

## Dependencies not proved here

R574 (SPARSE-VDC in degree 6, p-biased, planted form) and R575 (RANDOM-RANK); Chernoff bounds and the entropy bound for Hamming balls.

## Auditor revision (2026-12-09, second AI audit, run 128)

Scope: whole document, line by line, every step rederived by hand. Nothing in the original text was changed or deleted; one annotation '[Auditor note, run 128: ...]' was inserted at the end of Section 7.
1. Sections 0 to 6: no gap found. Leftover vertices: a 5-set containing one has at most 4 free cross edges, so it does not reach the quadratic part of D_h1 ... D_h4 (each derivative lowers the degree by at least one); the formula of Section 2 is therefore unchanged. Section 3: F0 collects the h1-bits outside A1 x D2 and the x-apex terms; it plays no role after AFFINE-EXP-MOMENT. Section 4: G_L[a, .] means G_L[a, B]; G_L inside A1 enters only F0. Section 5: the union is over at most 2^(7m) row configurations.
2. Section 7: no gap in the logic or in the order of the conditionings (delta; y and S on B x D1; G_R[C, D1]; S on B x C; S and h3, h4 on B x D2; h on B x C; G_R[C, D2]: seven independent families, each revealed after the events that do not involve it). Two MINOR points, both repaired in the annotation: the exceptional counts m/8 of (3), (4) must be q m/16 (as written, for p < 1/4 no good row c is left), and the thinned-mask statement of (4) needs an aggregation over b to reach exp(-c m^2).
3. Section 9: no gap found. The hypothesis 'K independent of the partition' is not needed: for every K with |K| <= n/20 <= m/4 each part keeps at least 3m/4 vertices, and unequal part sizes between m/2 and m are harmless in Sections 3 to 8 (all bounds use only lower bounds on the sizes and m as an upper bound).
4. Not checked: R574 (SPARSE-VDC, degree 6, planted form S1 = S - E(K)), used as registered. It is now the common unaudited-by-hand root of the s = 3, 4, 5 theorems.
5. Tests (audits/scripts/audit_s5_chain.py, independent code written from the statements): Section 3 (142 bits, 1683 entries, 143 nonzero), Section 4 inequality (60 instances, exact enumeration of u and y), Section 6 identity with all S-masks (423 entries, 128 nonzero), pivot bound (900 exact cases): no failure. Monte Carlo of r_a with masks: mean 2.4, 8.2, 12.5, 16.9 for m = 6, 10, 14, 18 at p = 1/2; 0.1, 0.3, 1.5, 3.3, 7.0, 12.2 for m = 6, 10, 14, 18, 26, 34 at p = 0.3: linear growth, visible at p = 0.3 only from m about 20.
Verdict: second AI audit: no gap found (two MINOR points repaired by annotation), conditional on R574 and R575 as registered. Details: audits/AUDIT_S5_CHAIN_CLAUDE.md.
