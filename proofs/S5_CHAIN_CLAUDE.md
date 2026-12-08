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
