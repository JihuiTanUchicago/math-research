# Audit of proofs/S5_CHAIN_CLAUDE.md (R632: the 5-clique parity has bias exp(-c n^2))

## Audit pass 2026-12-09 (run 128)

Audited file: proofs/S5_CHAIN_CLAUDE.md at commit 1e2bac6 (79 lines; repository HEAD bc18657). Scope: whole file, line by
line; every step rederived by hand from the formula of R621; the source sections 452 to 455 of
MILESTONE_B_FILTERS_CLAUDE.md read in parallel. Not checked: R574 (SPARSE-VDC, degree 6, planted form) used as
registered; R575 (RANDOM-RANK) used only in the elementary form rederived below; the author's scripts were not rerun.
Findings by section.
- 0, 1: OK given R574. Leftover vertices: a 5-set containing one has at most 4 free cross edges and does not reach
  the quadratic part of D_h1..D_h4. Rank of the alternating matrix >= rank of the off-diagonal block F; Cauchy-Schwarz.
- 2 (FIVE-FLAT with S): OK (formula audited in run 126; h_i vanish off S, so monomials with an edge outside S drop).
- 3 (APEX-ROW): OK. Part-type argument checked for all six edge slots of both apex types. Test E1.
- 4: OK. x_a^T W_ad y involves only row block a; P_x = prod_a 2^(-r_a); the row variables (G_L[a, B], S on
  a x (C, D1, D2), h2..h4 on a x D1) are iid across a given O1. Test E2 (exact).
- 5: OK. At most 2^(7m) row configurations; phi1 <= P(atypical) + 2^(-gamma m).
- 6 (row-span identity with masks): OK. Rederived by collecting, in Pi3(a d2, bc, bd), the index j on bc, k on bd,
  l on a d2. Test E3.
- 7: logic and order of conditionings OK. MINOR (1): exceptional counts 'm/8' in (3), (4) are measured against
  |C_a| >= q m/2 and leave q m/2 - m/4 rows, negative for p < 1/4, while (5) uses 3 q m/8; with q m/16 in both places
  everything holds. MINOR (2): in (4) the size of the thinned mask is stated 'except exp(-c m)' per (b, c); an
  aggregation over b (independent S-bits on b x D2) gives the exp(-c m^2) per c that the union needs. Both repaired
  by an annotation at the end of Section 7. Step (1): P(rank <= r) <= 2^k (1-p)^((N-r)(k-r)) rederived (each further
  row lies in a fixed r-dimensional space with probability <= (1-p)^(N-r)); needs c <= q/4. Step (2): pivot bound,
  test E5. Step (4): entries h3 nu_23 + h4 nu_24 are uniform and independent on the mask given the masks. Step (5):
  the coefficients h_j(bc), bc in S, are not used in (1) to (4). Step (6): Q does not involve G_R[C, D2].
- 8: OK (order c, eps, c_h, c1, c0, gamma consistent with the constraints found above).
- 9 (planted): OK. All variables used in Sections 3 to 8 are edges between vertices outside K; the six cross
  edges of a monomial through ac, b d2 with a, b, c, d2 outside K are never inside K. 'K independent of the
  partition' is not needed (|K| <= m/4 leaves parts of size >= 3m/4).
Tests.
$ python3 audits/scripts/audit_s5_chain.py
E1 APEX-ROW: 142 bits u_ad, 1683 entries, coefficient = displayed W_ad (zero outside row block a), F = F0 + sum u W: no mismatch; 143 nonzero coefficients
E2 Section 4: 60 instances, E_u 2^(-rank F) <= E_y prod_a 2^(-r_a) exactly, no violation; 46 instances with rhs < 1, max lhs/rhs among them = 1.000
E3 row-span identity with S-masks (Section 6) and V_a = (W_ad y) (Section 4): 423 entries, no mismatch; 128 nonzero
E4 ROW-LINEAR (453.1): coefficient of w_d2 = E_d2, 361 entries, no mismatch; 61 nonzero
E5 pivot bound: 900 cases, max_v P(z = v) <= (1 - beta)^rank for beta <= 1/2, no violation; max ratio 1.000
E6 Monte Carlo of r_a = rank V_a with S-masks (row a = first row of A1; y1, masks, h random):
   p    q    m  samples  mean r_a  min  max  mean |C_a|
  0.5  1.0   6   24       2.38     0    5     6.0
  0.5  1.0  10   24       8.21     5   10    10.0
  0.5  1.0  14   24      12.46    11   14    14.0
  0.5  1.0  18   12      16.92    16   18    18.0
  0.3  0.6   6   24       0.08     0    1     3.5
  0.3  0.6  10   24       0.29     0    2     5.8
  0.3  0.6  14   24       1.50     0    5     8.7
  0.3  0.6  18   12       3.25     2    6    11.7
  0.3  0.6  26    6       7.00     4   11    15.5
  0.3  0.6  34    6      12.17     8   16    21.3
(The instances are tiny, m = 2, 3, for E1 to E4: they test the algebra, not the probability statements. E6 tests a
typical row only; the theorem needs every typical row configuration, which no simulation covers.)

Verdict: second AI audit: no gap found (two MINOR points repaired by annotation), conditional on R574 and R575.
A later pass should: audit R574 in degree 6 from scratch (it is the common root of R575, R627, R632 and has had no
line-by-line audit of the general-degree statement with q = 2p and S1 = S - E(K)); compute an explicit c(p) for
p = 1/2; test step (2) to (5) numerically on the lower tail (rows c with light Q) at m of order 30.
