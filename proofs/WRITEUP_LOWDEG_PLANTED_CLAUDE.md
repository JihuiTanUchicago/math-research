# Low-degree GF(2) polynomials on the product planted clique model: a self-contained write-up (Claude line, R570)

Status: PENDING AUDIT (documentation result; every lemma below carries the status of the registry entry it restates).
Sources: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 319, 321, 324, 329, 352, 363, 364, 383, 385, 387, 390, 391; registry entries R501, R503, R506, R511, R534, R544, R545, R562, R564, R566.

This file collects, with complete proofs and explicit constants, the parts of the Claude line that bound the distinguishing advantage of GF(2) polynomials of degree 2 and 3 between the null and the planted product model. Where a result depends on an entry that is still PENDING AUDIT, the dependency is marked [PA: Rnnn]. Auditor notes that changed a statement or a constant are already applied (marked [applied audit note, run nnn]).

## 1. Setting

Vertex set [n], N = C(n, 2) edge coordinates x_e in F2.
- Null measure: x is p-biased, i.e. the x_e are iid Bernoulli(p). Throughout p = e^(-2) unless stated otherwise.
- Product planted measure: K is a uniformly random k-subset of [n], E(K) its C(k, 2) edges, and the sample is x OR 1_(E(K)) with x p-biased and independent of K. The regime of interest is k = n^delta with 0 < delta < 1/2.
- For a polynomial P over F2 in the x_e, bias_mu(P) = E_mu[(-1)^P] and the advantage is adv(P) = |P_planted(P = 1) - P_null(P = 1)| = |E_planted[(-1)^P] - E_null[(-1)^P]| / 2.

Constants (p = e^(-2)):
| symbol | definition | value |
|---|---|---|
| s | 2p(1 - p) | 0.234039 |
| p_* | p^2 / (p^2 + (1 - p)^2) | 0.0239120 |
| pi_0 | 2 p_* (1 - p_*) | 0.0466804 |
| c_3 | 1 - s + s (1 - pi_0)^(1/2) | 0.994472 |
| 1 - 2p^2 | quadratic decay base | 0.963369 (= e^(-0.0373)) |

Derivatives. For h in F2^N, D_h P(x) = P(x + h) + P(x). If P has degree d then D_h P has degree <= d - 1. For a cubic P = sum c_(ijk) x_i x_j x_k + (degree <= 2), let C_i be the slice matrix (C_i)_(jk) = c_(ijk) (symmetric, zero diagonal, set c = 0 on repeated indices). Then D_h P is a quadratic polynomial whose alternating part is M_h = sum_i h_i C_i, plus a linear part and a constant.

For a quadratic form Q(y) = sum_(i<j) a_ij y_i y_j + linear, its alternating matrix A has A_ij = A_ji = a_ij and zero diagonal. Under the uniform measure on y in F2^m, |E[(-1)^Q]| is 0 or 2^(-rank(A)/2) (Dickson normal form).

## 2. The biased van der Corput identity (R511 (ii)) [PA: R511]

Lemma 2.1. Let x, x2 be independent p-biased vectors in F2^N and h = x + x2. Then
(a) the coordinates of h are iid Bernoulli(s), s = 2p(1 - p);
(b) given h, the coordinates of x are independent, uniform on supp h and Bernoulli(p_*) off supp h, p_* = p^2/(p^2 + (1 - p)^2). Call this conditional law mu_h;
(c) for every polynomial P: bias(P)^2 = E_h E_(x ~ mu_h)[(-1)^(D_h P(x))].

Proof. All coordinates are independent, so it suffices to look at one coordinate. P(h_i = 1) = P(x_i != x2_i) = 2p(1 - p). Given h_i = 1 the pair (x_i, x2_i) is (1, 0) or (0, 1), each with probability p(1 - p), so x_i is uniform. Given h_i = 0 the pair is (1, 1) or (0, 0) with probabilities p^2 and (1 - p)^2, so P(x_i = 1 | h_i = 0) = p_*. This gives (a) and (b). For (c): bias(P)^2 = E[(-1)^(P(x))] E[(-1)^(P(x2))] = E[(-1)^(P(x) + P(x + h))] by independence, and P(x) + P(x + h) = D_h P(x). QED.

The identity is valid for any product measure: if coordinate i has bias pi_i, the same computation gives h_i ~ Bernoulli(2 pi_i (1 - pi_i)) and, given h, x_i uniform on supp h and Bernoulli(pi_i^2 / (pi_i^2 + (1 - pi_i)^2)) off it. In particular a coordinate with pi_i = 1/2 stays uniform whatever h_i is.

## 3. Degree 2

### 3.1 Lemma GOOD-EDGE (R544, using the needed part of R534 DROP-OMEGA, proved inline)
Let A be an alternating matrix over F2 (the adjacency matrix of a graph G on V) with rank(A) >= 2. Then there is an edge uv (A_uv = 1) with rank(A_(V - u - v)) >= rank(A) - 2.

Proof. Deleting one row and the same column of an alternating matrix changes the rank by 0 or 2 (the rank of an alternating matrix is even and deleting a row and a column changes it by at most 2). Let K = ker A.
Case 1: some vertex u in supp(K) has a neighbour v. Take x in K with x_u = 1. Column u of A is the sum of the columns w != u with x_w = 1, and by symmetry row u is the sum of the corresponding rows; so deleting row and column u does not change the rank: rank(A_(V - u)) = rank(A). Deleting v as well costs at most 2.
Case 2: every vertex of supp(K) is isolated. Let V' = V - supp(K). Then A_(V') is invertible: if A_(V') y = 0, extending y by zeros gives a vector of K supported in V', hence y = 0. Isolated vertices do not affect ranks, so it suffices to work in V'. Let M = A_(V')^(-1); M is alternating (symmetric with zero diagonal, as the inverse of an invertible alternating matrix over F2). Since rank >= 2, V' is nonempty; pick u in V'. Then 1 = (A_(V') M)_(uu) = sum_v A_(uv) M_(vu), so some neighbour v of u has M_(uv) = 1. By Jacobi's identity for complementary minors, det(A_(V' - u - v)) = det(A_(V')) det(M_({u, v})) = M_uv^2 = 1, so A_(V' - u - v) is invertible and rank(A_(V' - u - v)) = rank(A_(V')) - 2. QED.

(This is the invertible case of R534 DROP-OMEGA: an edge uv of an invertible alternating A is a 4-drop edge iff (A^(-1))_uv = 0. Only this case is needed.)

### 3.2 Theorem MIXED-PIVOT (R544) [PA: R544]
Let A be alternating of rank 2r on V, q in [0, 1], S a q-random subset of V (each vertex independently with probability q), X_A = rank(A_S)/2. Then X_A >=_st Bin(r, q^2), i.e. P(X_A >= j) >= beta^r_j := P(Bin(r, q^2) >= j) for all j.

Proof. Induction on |V|; r = 0 is trivial. Take a good edge uv (3.1), let D = {u in S, v in S} (probability q^2) and S' = S - {u, v}, which is a q-random subset of V - u - v independent of D.
(a) On D, the block of A_S on {u, v} is [[0, 1], [1, 0]], so rank(A_S) = 2 + rank(B_(S')) where B is the Schur complement of A at {u, v}: B_xy = A_xy + A_xu A_vy + A_xv A_uy. B depends only on x, y, u, v (so Schur complementation commutes with passing to principal submatrices containing {u, v}), B is alternating (B_xx = 2 A_xu A_xv = 0) and rank(B) = 2r - 2.
(b) Off D, A_(S') is a principal submatrix of A_S, so rank(A_S) >= rank(C_(S')) with C = A_(V - u - v), alternating of rank 2r' >= 2r - 2 by 3.1.
Hence P(X_A >= j) >= q^2 P(X_B >= j - 1) + (1 - q^2) P(X_C >= j) >= q^2 beta^(r-1)_(j-1) + (1 - q^2) beta^(r-1)_j = beta^r_j, using the induction hypothesis for B and C (both on |V| - 2 vertices), monotonicity of binomial tails in the number of trials (r' >= r - 1), and the recursion of binomial tails obtained by conditioning on the first trial. QED.

Corollary 3.3. E_S[2^(-rank(A_S)/2)] <= E[2^(-Bin(r, q^2))] = (1 - q^2/2)^r (C1377), since t -> 2^(-t) is decreasing.

### 3.4 Lemma COUPLING (R503) and the quadratic bias bound [PA: R503, R544]
For p <= 1/2 write each p-biased coordinate as x_i = y_i z_i with y uniform and z ~ Bernoulli(q), q = 2p, all independent. Fix z with support S. Then P(x) = P(y * z) is a quadratic polynomial in the uniform variables y_S whose alternating part is A_S, where A is the alternating part of P. By Dickson, |E_y[(-1)^P]| <= 2^(-rank(A_S)/2). Averaging over z and using Corollary 3.3 with q^2/2 = 2p^2:

  |E_p[(-1)^P]| <= E_S[2^(-rank(A_S)/2)] <= (1 - 2p^2)^(rank(A)/2)   for every quadratic P (any linear part).   (Q-BIAS)

At p = e^(-2) the base is 0.963369 = e^(-0.0373).

### 3.5 Theorem QUAD-THM (R545, assembled) [PA: R501, R503, R506, R544]
For every 0 < delta < 1/2, eps > 0 and every GF(2) polynomial P of degree <= 2 in the N edge variables, adv(P) <= eps once
  n >= 2^((log(4/eps)/0.0373 + 3)/(2 - 4 delta)),   k = n^delta.
Assembly (statements cited, not reproved here):
- R501 (LOW-RANK) [PA]: max over edge sets S of the character bias difference |Delta(S)| is at most 2 s_0 (k/n)^2 + n^(-C) = n^(-(2 - 4 delta) + o(1)), so any function of r linear forms has advantage <= 2^(r/2 - 1) max |Delta|. This handles quadratic forms of rank 2r with r < (2 - 4 delta - eps') log2 n (Dickson normal form).
- R506 (QUAD-CLOSE, as repaired by audit run 111) [PA]: the planted substitution lowers the rank by at most 2 |W cap E(K)|, which is negligible; for large rank both the null and the planted biases are bounded by (Q-BIAS), giving advantage <= (1 - 2p^2)^(r - o(r)).
- The two ranges overlap at r about (log(4/eps)/0.0373), which gives the threshold above (about 2^126 for delta = 0.3, eps = 0.1).

[Auditor note, run 125: 3.1 to 3.4 OK (GOOD-EDGE verified on all 33861 labelled graphs of rank >= 2 with at most 6 vertices; MIXED-PIVOT as exact stochastic dominance on all 1094 graphs with at most 5 vertices; test A2 to A4). Since 3.2 proves C1377, (Q-BIAS) is no longer conditional on it. 3.5: GAP in the statement as displayed: the correction of run 116 (note after 364.1 in the milestone file) is not applied here, although the header says auditor notes are applied. What the cited ingredients give is: with r_0 = ceil(ln(2/eps)/lambda), lambda = -ln(1 - 2p^2) = 0.03732, forms of rank 2r >= 2 r_0 have adv <= (1 - 2p^2)^(r_0) + r_0 (k/n)^2 (R506 as repaired in run 111; not '(1 - 2p^2)^(r - o(r))') and forms with r < r_0 have adv <= 2^(r_0 - 2) max |Delta|, so adv <= eps as soon as (2 - 4 delta) log2 n >= ln(2/eps)/lambda + log2(1/eps) + o(1). The displayed threshold has no term log2(1/eps): it is sufficient only for eps >= about 10^(-6) and only up to the o(1) of R501 (at eps = 10^(-9), delta = 0.3: displayed exponent 744.7, needed about 755). 'For every eps > 0' must therefore be read with the condition above. Arithmetic: the displayed formula gives 2^127.4 at delta = 0.3, eps = 0.1, not 'about 2^126' (log = ln); the corrected condition gives about 2^103. The first bullet is right as worded (a function of r linear forms; a form of rank 2r is a function of 2r + 1 linear forms, giving 2^(r - 1/2) max |Delta|).]

## 4. Degree 3

### 4.1 Lemma VDC2 (R562, proved)
Let nu be a product measure on F2^F whose coordinates have bias 1/2 on a set R and bias pi_i in [pi_0, 1 - pi_0] elsewhere, and Q a quadratic polynomial with alternating part M. Then
  |E_nu[(-1)^Q]|^2 <= P_(h')((M h')_R = 0),
with h' a product vector, h'_i ~ Bernoulli(1/2) on R and Bernoulli(2 pi_i (1 - pi_i)) (>= pi_0 when pi_i in [p_*, 1 - p_*]) off R.
Proof. Apply Lemma 2.1 (general product form) to nu: |E_nu[(-1)^Q]|^2 = E_(h') E_(nu_(h'))[(-1)^(D_(h') Q)], where D_(h') Q(x) = (M h') . x + const is affine. Under nu_(h') every coordinate in R is uniform (whatever h'_i is), so the inner expectation is 0 unless (M h')_i = 0 for every i in R; in that case its absolute value is at most 1. QED.

[Auditor note, run 125: MINOR, hypothesis of 4.1 misstated. The interval for pi_i should be [p_*, 1 - p_*], not [pi_0, 1 - pi_0]: in the application 4.3 the bias off R is p_* = 0.0239 < pi_0 = 0.0467, outside the stated interval. The inequality itself needs no hypothesis on pi_i (test A5a, arbitrary pi_i); the interval only serves to guarantee that h'_i has rate in [pi_0, 1/2] for SUBSPACE, and 2 pi (1 - pi) >= pi_0 exactly when pi is in [p_*, 1 - p_*]. Proofs of 4.1 to 4.3 OK (A5b: CUBIC-BIAS exact on 25 random cubics).]

### 4.2 Lemma SUBSPACE (R562, proved)
If X has independent coordinates with P(X_i = 1) in [pi_0, 1 - pi_0] and W is an affine subspace of codimension d, then P(X in W) <= (1 - pi_0)^d.
Proof. Write W = {x : x_I = T x_(I^c) + b} with |I| = d pivot coordinates. Conditioning on x_(I^c) fixes the required value of x_I, which has probability at most prod_(i in I) max(P(X_i = 1), P(X_i = 0)) <= (1 - pi_0)^d. QED.

### 4.3 Lemma CUBIC-BIAS (R564) [PA: R511]
For every GF(2) polynomial Q of degree <= 3 and the p-biased product measure (p <= 1/2):
  |E[(-1)^Q]|^2 <= E_h (1 - pi_0)^(sigma_h(Q)/2),
h iid Bernoulli(s), M_h = sum_i h_i C_i, sigma_h(Q) = rank of the rows of M_h indexed by supp h (that is, rank M_h[supp h, all]).
Proof. By 2.1, |E[(-1)^Q]|^2 = E_h E_(mu_h)[(-1)^(D_h Q)] <= E_h |E_(mu_h)[(-1)^(D_h Q)]|. Under mu_h the bias is 1/2 on R = supp h and p_* elsewhere, and 2 p_* (1 - p_*) = pi_0. D_h Q is quadratic with alternating part M_h. By VDC2 and SUBSPACE (W = {h' : (M_h h')_R = 0} has codimension rank M_h[R, all] = sigma_h), |E_(mu_h)[(-1)^(D_h Q)]| <= (1 - pi_0)^(sigma_h/2). QED.

### 4.4 Theorem PLANT-BIAS (R564) [PA: R511]
For every polynomial P (any degree),
  adv(P) <= (|bias P| + E_K |bias P_K|)/2,
where P_K is P with the variables of E(K) set to 1, a polynomial in the N - C(k, 2) remaining variables, and bias P_K is taken under the p-biased measure on those variables.
Proof. The planted sample is x OR 1_(E(K)), and P(x OR 1_(E(K))) = P_K(x restricted to the complement of E(K)), which is p-biased. So adv(P) = |E_K bias(P_K) - bias(P)|/2 and the triangle inequality gives the claim. QED.
For cubic P the cubic part of P_K consists of the monomials of P avoiding E(K). Applying CUBIC-BIAS to P_K directly (on the remaining variables) needs no conditioning. Expressed through sigma_h(P) instead: E_K |bias P_K| <= E_K (E_h[(1 - pi_0)^((sigma_h(P) - C(k,2))_+/2) | h_(E(K)) = 0])^(1/2), and the conditioning costs at most a factor (1 - s)^(-C(k,2)) inside the square root [applied audit note, run 118: the rank loss is C(k,2), not 2 C(k,2), since only the C(k,2) columns of E(K) are deleted; the rows in supp h are already outside E(K)].

### 4.5 Theorem DECOMP (R564, using R559 LOW-RANK-CUBIC) [PA: R559]
If P = Q_0 + sum_(i <= R) L_i Q_i + P1 (L_i linear, Q_i and Q_0 of degree <= 2, P1 cubic), then
  adv(P) <= 2^R max over (a, b) in F2^R x F2^R of adv(P1 + Q_0 + sum_i a_i Q_i + b . L),
and every polynomial in the maximum has the same cubic part as P1, hence the same sigma_h. So adv(P) <= 2^R B(P1) where B(P1) is the bound of 4.4 computed from sigma_h(P1).
Proof. (-1)^(L Q) = (1 + (-1)^L + (-1)^Q - (-1)^(L + Q))/2 for F2-valued L, Q; expanding the product over i <= R writes (-1)^P as a combination of 4^R terms (-1)^(P1 + Q_0 + sum a_i Q_i + b . L) with coefficients of absolute value 2^(-R), whose absolute values sum to 2^R. adv is linear in (-1)^P. QED.

### 4.6 Lemma MULTI-STAR (R566, proved) [PA: R511 through CUBIC-BIAS]
Definitions. For a cubic P and a coordinate v, the link graph L_v has an edge {a, b} for each monomial {v, a, b}. A clean star at v of size t is a matching {a_l b_l}_(l <= t) in L_v such that (a) the pair {a_l, b_l} lies in no monomial other than {v, a_l, b_l}, and (b) for l != l' no monomial contains both a_l and b_(l'). A multi-star (m, t) is a family of centres v_1, ..., v_m with clean stars of size >= t whose vertices avoid the centre set.
Lemma. Let i be the first index with h_(v_i) = 1. Then sigma_h(P) >= #{l : h_(a^i_l) = 1}.
Proof. The rows a^i_l with h_(a^i_l) = 1 lie in supp h. (M_h)_(a^i_l, b^i_l) = sum_j h_j c_(j a b) = h_(v_i) = 1 by (a) (the other centres v_j, j < i, have h = 0, and no other monomial contains the pair). (M_h)_(a^i_l, b^i_(l')) = 0 for l != l' by (b). So these rows restricted to the columns b^i_l form an identity matrix. QED.
Since the event {first index = i} depends only on the centre coordinates and the star vertices avoid the centres, given that event the h_(a^i_l) are iid Bernoulli(s). With CUBIC-BIAS and the binomial generating function:
  |bias P|^2 <= (1 - s)^m + (1 - s + s (1 - pi_0)^(1/2))^t = (1 - s)^m + c_3^t.

### 4.7 Corollary: triangle parity (explicit constants) [PA: R511]
Let t(x) = sum over triangles abc of x_ab x_ac x_bc. For every n, k with n - k >= 4:
  adv(t) <= ( (1 - s)^(m) + c_3^(n1 - a) )^(1/2),   n1 = n - k, a = floor(n1/2), m = floor(a/2),
so adv(t) <= (1 + o(1)) exp(-0.001386 (n - k)), adv(t) <= 0.1 once n - k >= 1661 and <= 0.01 once n - k >= 3323, for every clique size k.
Proof. By PLANT-BIAS, adv(t) <= (|bias t| + E_K |bias t_K|)/2. The cubic part of t_K is the set of triangles with no edge in E(K), which contains all triangles inside V' = V - K, |V'| = n1. Split V' into halves A (size a) and B (size n1 - a), take a perfect or near-perfect matching x_i y_i (i <= m) in A, centres v_i = x_i y_i and stars {x_i z, y_i z}, z in B. Cleanness: the only triangle containing the two edges x_i z and y_i z is x_i y_i z (condition (a)), and x_i z, y_i z' (z != z') are disjoint edges, which no triangle contains together (condition (b)); star vertices are edges meeting B, so they avoid the centres. These two facts hold in t_K as well as in t (they only use that monomials are triangles), so MULTI-STAR applies to t_K with (m, n1 - a) and to t with parameters at least as large; the bound is decreasing in the parameters. The constants are computed in Section 1; the thresholds by direct evaluation. QED.
Comparison: R562 TRI-UNCOND gives the better rate adv(t) <= (1 - pi_0)^(-1/4) c_3^((n - 2k - 1)/2) = 1.012 exp(-0.00277 (n - 2k - 1)), <= 0.1 for n - 2k >= 837 and <= 0.01 for n - 2k >= 1667 [applied audit note, run 118: thresholds corrected from 828 and 1659], but it uses R514, R526 and R558 [PA] in addition to R511. The route of 4.7 uses only R511 (ii).

### 4.8 What the cubic chain gives in general
For a cubic P: if P = (low-rank part with R terms) + P1 and P1 (and each P1_K) has a multi-star (m, t), then adv(P) <= 2^R ((1 - s)^(m - C(k,2)) + c_3^(t - C(k,2)))^(1/2) (substitution loses at most C(k,2) centres and C(k,2) star edges per centre, R566). For k = n^delta this is small as soon as m, t >> k^2 + R. Random cubics of density >= 3 have sigma_h / |supp h| >= 0.95 (R567), so CUBIC-BIAS alone gives exp(-c N) for typical cubics.

[Auditor note, run 125: 4.4 to 4.7 OK (4.7 thresholds 1661 and 3323 recomputed, rate 0.001386; MULTI-STAR checked on triangle parity with n = 6 for all 2^15 directions h, test A6). 4.8 OK with one reading: the hypothesis is a multi-star (m, t) of P1 alone; the words '(and each P1_K)' are not needed, because deleting the monomials that meet E(K) keeps conditions (a), (b), loses at most C(k,2) centres and, the pairs of a star being disjoint, at most C(k,2) pairs per star. 'Small as soon as m, t >> k^2 + R' means t - C(k,2) >= (2 R ln 2 + 2 ln(1/eps))/0.00554, about 250 R. The sentence on random cubics (R567) is an experimental statement and was not checked.]

## 5. What is not proved

| item | status |
|---|---|
| C1415 (link-graph dichotomy: no multi-star (m(t), t) implies Q_0 + sum_(i <= R(t)) L_i Q_i + P1 with P1 having a multi-star or P1 = 0) | OPEN; the cubic case of C1373 follows from C1415 with DECOMP and MULTI-STAR |
| C1373 at degree n^(c delta) (every GF(2) polynomial of degree <= n^(c delta) has advantage <= 1/10 for k = n^delta) | OPEN; only degrees 2 (QUAD-THM) and 3 conditional on C1415 are covered |
| F275: iterated biased van der Corput (R568, R569) reaches degree d only while 2^(d-2) factors are affordable, i.e. degree about log2 N | obstruction recorded; the degree-d planted bound R569 is only useful up to degree O(log n), and the principal-block version is weak at high degree (F276) |
| Audits | R501, R503, R506, R511, R534, R544, R545, R559, R562, R564, R566 are PENDING AUDIT in the registry, although several carry positive auditor notes (runs 111, 115, 118) |

[Auditor note, run 125: GAP in the first row of the table as stated ('the cubic case of C1373 follows from C1415 with DECOMP and MULTI-STAR'; same sentence in 387.3 of the milestone file). C1415 is worded with arbitrary functions m(t), R(t). The planted loss forces t and m(t) above C(k,2) = n^(2 delta)/2, and DECOMP costs 2^(R(t)). In the branch with a multi-star this needs R(t) <= (t - C(k,2))/250; in the branch P1 = 0 the only available bound is 2^(R(t)) max over quadratics of adv, and the two regimes of QUAD-THM give max adv <= n^(-(2 - 4 delta) lambda/(ln 2 + lambda)) = n^(-0.051 (2 - 4 delta)) at best, so R(t) <= 0.051 (2 - 4 delta) log2 n is needed at t of order n^(2 delta): R(t) = O(log t) with a small constant. The implication holds for C1415 with these quantitative bounds and not otherwise. Heuristic remark, not checked: for P = sum_(i < t) x_i Q_i(y) with independent dense random quadratics Q_i, a centre y_j has no clean star of size t (its pairs {x_i, y_k} use distinct x_i) and a clean star at x_i would need t(t - 1) pairs absent from all Q_j, so such P seem to need R of order t with P1 = 0; this suggests that the quantitative form with R(t) = O(log t) is false and that C1415 cannot give the cubic case through DECOMP alone. The later notes (R571, C1416, SPARSE-VDC in Section 7) replace this route.]

No statement here concerns circuit lower bounds directly; the conditional AC0[parity] corollary of R569 is limited to size 2^((log n)^(1/O(h))) and is not part of this write-up.

## 6. Dependency summary

R511 (ii) -> CUBIC-BIAS -> PLANT-BIAS, DECOMP (with R559) -> MULTI-STAR -> 4.7.
R534 (invertible case) -> GOOD-EDGE -> MIXED-PIVOT -> Corollary 3.3 -> (with R503) Q-BIAS -> (with R501, R506) QUAD-THM.
VDC2 and SUBSPACE are proved here in full and depend only on Lemma 2.1.


## 7. Sparse coupling (rounds 1530-1532; R573, R574, R575) [PA]

### 7.1 Lemma COUPLING-D (R573)
For p <= 1/2, q = 2p and every polynomial P: bias_p(P) = E_S bias_unif(P_S), where S is a q-random set of coordinates and P_S is P with the coordinates outside S set to 0 (write x = y AND z, y uniform, z ~ Bernoulli(q)). Planted: bias(P_K) = E_S bias_unif(P_(K,S)), P_(K,S) = P with E(K) set to 1 and the coordinates outside S cup E(K) set to 0; its top-degree part consists of the monomials of P inside S' = S - E(K).

### 7.2 Theorem SPARSE-VDC (R574)
For P of degree d >= 2, h_1, ..., h_(d-2) iid uniform subsets of S, M the alternating matrix of the quadratic part of D_(h_1)...D_(h_(d-2)) P:
  |bias_p P|^(2^(d-2)) <= E 2^(-rank M[S, S]/2),   E_K |bias P_K|^(2^(d-2)) <= E 2^(-rank M[S', S']/2).
Proof: Jensen, then iterated uniform van der Corput on F2^S and the Dickson bound 2^(-rank/2) for a quadratic under the uniform measure. Base 2^(-1/2) per unit of rank and no planted conditioning loss (compare 4.4). For degree d the entries are M(e, f) = sum over monomials C containing e, f of det_F2 [h_j(g)] (g in C - {e, f}) (DET-ENTRY, R576).
[Auditor note, run 160: in the planted inequality the directions h_j are uniform subsets of S' = S - E(K), not of S (source 396.1); with directions in S the matrix M[S', S'] would also receive the monomials that meet E(K) cap S, which are not in the degree-d part of P_(K,S).]

### 7.3 Corollary TRI-GROUP (R574)
Partition V - K into floor((n - k)/5) groups of 5 vertices; the principal block is block diagonal over groups (a triangle cannot contain edges inside two different groups), the blocks are independent, and the exact K_5 value is phi(5) = 0.923893 (enumeration of 3^10 states; phi(3) = 0.991324, phi(4) = 0.967395). Hence
  adv(t) <= 0.923893^(floor((n - k)/5)/2),   adv(t) <= 0.1 for n - k >= 295,   <= 0.01 for n - k >= 585.

### 7.4 Lemma RANDOM-RANK and Theorem TRI-QUAD (R575)
RANDOM-RANK: an r x c matrix with iid Bernoulli(p) entries has P(rank < t) <= 2^r (1 - p)^((c - t)(r - t)).
[Auditor note, run 160: hypotheses of the source 397.3: p <= 1/2 and t <= r.]
TRI-QUAD: split V - K into A, B1, B2 of size w = floor((n - k)/3); rows va (v in A, a in B1, va in h), columns ac (a in B1, c in B2, ac in S'); the submatrix is block diagonal over a with blocks H[R_a, L_a] of the iid Bernoulli(p) matrix H = (h_vc). Conditioning on H, a Markov step, Chernoff and RANDOM-RANK give, with r = ceil(pw/2), c = ceil(pw), t = floor(r/2), gamma > 0:
  E 2^(-rank/2) <= exp(gamma w + r ln 2 - (c - t)(r - t) ln(1/(1 - p))) + (e^(-pw/8) + e^(-pw/4) + e^(-gamma w) + 2^(-t/2))^w,
so adv(t) <= exp(-(2.77e-5 - o(1)) (n - k)^2); this is better than TRI-GROUP from n - k = 560.
[Auditor note, run 160: the note of run 120 after 397.5 was not carried into this file. With the fixed gamma = 0.01 of the source table the explicit bound is not monotone in n - k: it is first better than TRI-GROUP at n - k = 534, is worse again at 47 values up to 620, and is better for every n - k >= 621. With gamma chosen for each n - k (grid 0.0005 to 0.03) it is better for every n - k >= 534, so 'from 560' is true in that reading. Recomputed: audits/scripts/audit_writeup_lowdeg_s7_s9.py, C2.]

### 7.5 Updated status
| item | status |
|---|---|
| triangle parity | adv <= 0.1 for n - k >= 295 (TRI-GROUP); exp(-Omega((n - k)^2)) (TRI-QUAD) |
| bounded-r3 cubics | covered by LOW-R3 + QUAD-THM (R573) |
| general cubics | reduced to the sparse inverse statement C1418 (or the product-configuration witness C1419) |
| s-clique parity, fixed s >= 4 | numerically exp(-Theta(n^2)) (R576), C1420 open; block arguments fail (F281) |
| degree n^(c delta) | F275: the exponent 2^(2-d) limits these methods to d = O(log N) |



## 8. Pattern parities, witnesses and the planted loss (rounds 1535-1542; R578-R585) [PA]

### 8.1 Conditioning tools
CONDITION: |E(-1)^F| <= E_(y_Z) |E_(y_Y)(-1)^(F(y_Y, y_Z))|. PARTIAL-VDC: |E_z(-1)^F|^2 <= E_(h_C) |E_z(-1)^(D_(h_C) F)| for directions supported in C (the support may depend on the conditioned values). RANDOM-RANK-MASKED: rows independent, row a iid Bernoulli(p) on K_a: P(rank < t) <= 2^r (1 - p)^((c_1 - t)(r - t)), c_1 = min |K_a|. BIASED-SZ: a nonzero F2 polynomial of degree D in independent bits of bias in [p, 1 - p] equals 1 with probability >= p^D. ROW-ESCAPE: independent polynomial rows of degree <= D with polynomial span >= t: P(rank < t) <= P(Bin(r, p^D) < t). LEADING-VARIABLE: g_b w_b + g1_b with distinct private w_b and g_b nonzero are linearly independent.

### 8.2 Clique and pattern parities
| result | statement | constants |
|---|---|---|
| K4-STAR (R578) | adv(4-clique parity) <= exp(-Omega(n - k)) | adv <= 0.1 for n - k >= 3718 |
| K4-PLANE (R579) | adv(4-clique parity) <= exp(-c (n - k)^(3/2)) | blocks along PG(2, q); nontrivial from n - k of about 1.25e7 |
| KS-STAR (R580) | adv(K_s parity) <= exp(-c_s (n - k)), depth s - 3 | c_s = Theta((p/2)^(s-2)) |
| KS-GROW (R581) | adv(K_s parity) <= exp(-n^(eps - o(1))) for s <= (1 - eps) ln n / 2.693 | degree Theta((log n)^2); CLIQUE-PACK via Janson |
| JOIN-PATTERN (R582) | adv(P_H) <= exp(-c_H (n - k)) for H = K_2 join G_1, depth |H| - 3 | ROW-ESCAPE + LEADING-VARIABLE |

### 8.3 Witnesses and the planted loss
| result | statement |
|---|---|
| MM-WITNESS (R583) | a clean matrix-multiplication witness of size w gives |bias|^2 <= exp(-(0.000499 - o(1)) w^2), planted with w - C(k,2); random cubics have none (F287) |
| RANK-DELETION (R584) | planted functional <= E_K 2^(L_K/2) times null, L_K = sum over E(K) of (2 + 2 d_g) (too lossy, F288) |
| LOCAL (R584) | a polynomial on a coordinate set W has adv <= |W| C(k,2)/N |
| AVG-DELETION (R585) | planted functional for K <= (1 + 3q)^(C(k,2)/2) Phi(D_K)^(1/2), Phi(D) the null functional with directions in D, D_K = complement of E(K) |

[Auditor note, run 160, on the MM-WITNESS row: 'random cubics have none' means that a dense random cubic has no clean witness of size above (3 log2 N)^(1/4) (note of run 121 after 405.3 (iii)); small witnesses exist.]

### 8.4 Updated open problems
C1418/C1428 (null structure: bounded r3 or small directional sparse functional), C1420 (exponent 2 for the 4-clique parity; C4-free conditioning caps at 3/2, F283), C1425 (all fixed patterns), C1424 (general depth reduction; F285: impossible without hereditary structure), and the degree barrier for C1373 at degree n^(c delta) (F275, F285).



## 9. Split coupling and the reduction to a biased U^3 inverse statement (rounds 1543-1544; R586) [PA]

### 9.1 Theorem SPLIT-PIVOT (R586)
Put each coordinate independently in S1 (probability q_1), in S2 (probability q_2) or nowhere, q_1 + q_2 = 2p; let h be uniform in S1, T the complement of S1 and q' = q_2/(1 - q_1). For every cubic P:
  |bias_p P|^2 <= Psi(P) = E (1 - q'^2/2)^(rank M_h[T, T]/2).
Proof: COUPLING-D, PARTIAL-VDC with directions in S1, restriction to S2, and MIXED-PIVOT (Section 3.2) for the fixed matrix M_h[T, T] and the q'-random set S2. With q_1 = q_2 = p the base is 0.98775 and the directions have density p/2.

### 9.2 Lemma XOR-AMPLIFY (R586)
For independent Bernoulli(rho) direction vectors h_1, ..., h_m, M_(h_1 + ... + h_m) = sum M_(h_i), so a large Psi forces E_u 2^(-rank M_u[T,T]) >= (eta/2)^m 2^(-m r) for directions u of bias rho_m = (1 - (1 - 2 rho)^m)/2.
[Auditor note, run 160: the first clause (additivity for a fixed row set T and independent h_i with iid Bernoulli(rho) coordinates) is correct. The clause 'so a large Psi forces ...' does NOT follow: second AI audit, gap found in run 121 (note after 408.2 of the source) and not carried into this file. In Psi the pair (h, T) has the law 'T is the complement of S1, h is uniform on S1' (the direction bits are 0 on T), not 'iid Bernoulli(rho) directions with an independent T'; the XOR of copies that share S1 is again uniform on S1, and the XOR of independent copies of (S1, h) needs the row set cap T_i, which is disjoint from the supports. See the Auditor revision of run 160 at the end of this file for the repaired statement.]

### 9.3 The reduction chain for cubics
null bias -> (SPLIT-PIVOT) dense-block, sparse-direction functional Psi -> (XOR-AMPLIFY) biased-direction U^3-type quantity -> (C1429, open) bounded r3 -> (LOW-R3 + QUAD-THM) vanishing advantage; planted bias -> (AVG-DELETION, Section 8.3) null functional with directions avoiding E(K), loss 2^(O(k^2)).
C1429: a cubic with E_(u ~ Bernoulli(rho)) 2^(-rank M_u[T,T]) >= eta has r3 <= c(eta, rho). For rho = 1/2, T = all coordinates this is the F2 U^3 inverse theorem (Green-Tao 2008; Samorodnitsky 2007) plus the passage from a correlated quadratic phase to bounded r3.
[Auditor note, run 160: in the chain of 9.3 the arrow '(XOR-AMPLIFY) biased-direction U^3-type quantity -> (C1429, open)' has to be replaced by: (Markov, no amplification) partitioned quantity -> (C1430, open: directions uniform on S1, rows on the complement of S1; source 410.3). C1429 as stated here cannot be applied to the output of SPLIT-PIVOT. Verdict for 9.2 (second clause) and 9.3 as printed: second AI audit: gap repaired (by the replacement; the repaired chain is still conditional on an open conjecture).]



## 10. Comparison lemmas, pivot bounds and the inheritance core (rounds 1545-1554; R588-R596) [PA]

### 10.1 Comparison of direction functionals
Lambda_rho = E_(u ~ Bernoulli(rho)) 2^(-rank M_u[T,T]) = E_(x,y) (1 - 2 rho)^(|w(x,y)|). BIAS-COMPARE (R588, Bogolyubov): Lambda_rho >= eta implies Lambda_(1/2) >= (eta/2) 2^(-8L - 16/eta^2). INVERSE-COMPARE (R596, WEIGHT-AVERAGE + Jensen): Lambda_rho <= Lambda_(1/2)^kappa, kappa = log2(1/(1 - rho)). C1429-FULL (R588): over full coordinates a large biased-direction functional gives bounded r3 (U^3 inverse theorem + Kaufman-Lovett). U^3 norms of cubic restrictions do not depend on the fixed values (R596).
[Auditor note, run 162: 10.1 OK as a restatement of source Sections 410 and 418 (identity and both inequalities rechecked exactly, test E2). Not defined in this file: L = ceil(ln(4/eta)/ln(1/(1 - 2 rho))); w(x,y)_g = T_P(g, x, y) for g in the direction set. The two-sided comparison is Lambda_(1/2) <= Lambda_rho <= Lambda_(1/2)^kappa (the left inequality is trivial), so Lambda_rho >= eta gives Lambda_(1/2) >= eta^(1/kappa) without Bogolyubov; BIAS-COMPARE is superseded (note of run 122 after 418.3 of the source). C1429-FULL is conditional on two quoted theorems (U^3 inverse over F2, Kaufman-Lovett) that no auditor has read.]

### 10.2 Null side via Kaufman-Lovett
DIRECT-NULL (R589): |bias_p P| >= eps implies r3(P_S) <= c_KL(eps/2) for a set of q-random S of probability >= eps/2.
[Auditor note, run 162: 10.2 OK (Markov after COUPLING-D; Kaufman-Lovett quoted). It concerns the null measure only.]

### 10.3 Pivot bounds
R3-CORR: r3(F) <= c gives a quadratic q1 with |bias(F + q1)| >= 2^(-c/2). PIVOT-SUM (R590): for sum x_(a_i) Q_i with rank-independent Q_i, r3(P_S) >= min(qR/2, q^2 r/2) - 2 w.h.p. GENERAL-PIVOT (R591): multi-pivot monomials are removed by conditioning, pure-Y terms are harmless, bias(F + q1) <= max_(s,V) 2^(-s) E_(c in V) 2^(-rank M_c/2). WEIGHT-AVERAGE (R592): E_(c in V) lambda^(|c|) <= ((1 + lambda)/2)^(dim V). PIVOT-BIAS (R592): |bias_p P| <= E E_(c uniform) (1 - q^2/2)^(rank M_c[Y,Y]/2), no squaring, planted loss (1 - q^2/2)^(-C(k,2)); rank-weight cubics are settled. PIVOT-KL-TRI (R594): the tripartite part P_(A2,Y1,Y2) has uniform bias exactly E_c 2^(-rank B_c), so a biased cubic has bounded-r3 tripartite parts for every split. RAINBOW (R595): these are random rainbow sub-cubics.
[Auditor note, run 162: 10.3, four points. (1) PIVOT-SUM: 'w.h.p.' is the explicit bound 1 - e^(-qR/8) - 2^R e^(-q^2 r/16), which is close to 1 only for r >= C R/q^2. (2) PIVOT-BIAS as displayed is proved only when P has no quadratic terms x_a x_b between surviving pivots; the author's own amendment (source 420.1, R598) is not carried into this file: in general the proved bound is 2^(-s) E_(c in V) (1 - q^2/2)^(rank M_c[Y,Y]/2) with 2s the rank of the pivot quadratic part and V a subspace of dimension |A2(S)| - 2s, both depending on S cap A. The displayed (unamended) inequality is neither proved nor refuted: no violation in 4000 random exact cases at q = 1 with pivot-pivot quadratic terms and pure-Y cubic terms. The planted loss is (1 - q^2/2)^(-C(k,2)) with the pivot set avoiding E(K). (3) 'rank-weight cubics are settled' must be read with the repair of run 122 (the Corollary of source 414.2 is false as printed, hub example, test E5): if rank M_c >= 2 gamma |c| for every c supported on A and A' is a subset of A with no two pivots in a common monomial (|A'| >= |A|/(D + 1)), then |bias_p P| <= exp(-q^3 min(gamma, 1) |A'|/4), and the planted bound needs |A'| >> k^2. (4) PIVOT-KL-TRI and RAINBOW: the conclusion holds for the random pivot set A2(S), for S in a set of probability >= eps/2, with constant c_KL((eps/2)^31.9); for dense cubics A2(S) is empty with probability close to 1 and the statement is vacuous; the auditor lemma RAINBOW-BOX (|bias_unif P|^8 <= bias_unif(P_rainbow(chi)), note after 417.3 of the source) gives r3((P_rainbow(chi))_S) <= c_KL((eps/2)^8) with no discarded pivots.]

### 10.4 The inheritance core
All routes end in one statement, in equivalent forms: high r3 (or small U^3 norm) of P is inherited by (i) random restrictions P_S (null half of C1417), (ii) random rainbow sub-cubics (C1436), (iii) partial U^3 norms along random splits (C1437), the last entering through |bias_p P|^2 <= E_(S1) Lambda_(1/2)(S1, S1^c)^(0.00889) (R596). Each form, with LOW-R3, PIVOT-BIAS (planted) and LOCAL, gives the cubic case of C1373. Proved cases: pivot sums with rank-independent quadratics (R590), rank-weight cubics (R592), and the explicit families of items 94-96 (triangle parity, STS, clique and join patterns).
[Auditor note, run 162: 10.4, three points. (1) C1436 is false as stated (run 122: for a dense cubic the discarded pivot set is everything, the restricted rainbow sub-cubic is 0 and r3(P) is linear); read the corrected conjecture C1436' of the note after 417.3 of the source. (2) 'in equivalent forms' is not proved: the three statements have the same shape, no implication between them is shown. (3) GAP in the last-but-one sentence, second AI audit: OPEN GAP as stated. Each of the three forms is a statement about the null measure: it gives, for every eps, an R(eps) such that r3(P) > R implies |bias_p P| < eps (through DIRECT-NULL, RAINBOW or the chain of R596). The advantage also needs E_K |bias P_K|. Since fixing one coordinate changes r3 by at most 2 (P = (x_w + 1) dP/dx_w + P_(w=1), test E7), r3(P_K) >= r3(P) - 2 C(k,2), so the null statement applied to P_K covers r3(P) > R + 2 C(k,2); LOW-R3 covers r3(P) <= R' only with the loss 2^(R'/2) against the polynomially small eps_2(n) of QUAD-THM, that is R' = O(log n). The middle regime R < r3(P) <= R + 2 C(k,2) is covered by none of the quoted tools: the planted form of PIVOT-BIAS loses (1 - q^2/2)^(-C(k,2)) = 2^(Theta(k^2)) against a pivot functional that the inheritance statements do not bound, and LOCAL only removes cubic parts supported on o(N/k^2) coordinates. This is the 'genuinely planted content' that the author's Remark in source 395.4 isolates for C1417; the sources of 10.2 and of R596 (411.1, 418.3) claim the null side only. Correct reading: each form gives the null side of the cubic case of C1373, and the cubic case itself for cubics with r3(P) > R + 2 C(k,2) or r3(P) = O(log n); the full cubic case needs in addition the planted half of C1417 (source 395.4) on the middle regime.]



## 11. Larger cubic classes, induced matchings, the three-way split and the 4-clique parity (rounds 1555-1563; R598-R606) [PA]

All statements in this section are PENDING AUDIT; proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 420-428. Setting: product planted model, k = n^delta, p = e^-2, q = 2p; P a cubic over F2 on N = n^(1+o(1)) coordinates; nu_ind(P) the induced matching number of the monomial hypergraph.
[Auditor note, run 162: in the edge-variable setting N = C(n,2), not n^(1+o(1)) (run 123, note before 425.3 of the source); with N = C(n,2) the codegree condition of R603 reads D_2 <= n^(2 - 4 delta - eps).]

11.1 Larger classes (R598-R602). Cubics with primal degree <= n^(2 - 4 delta - eps) (R599), random dense cubics with high probability (R601, through SPARSE-VDC and RANDOM-RANK), the convolution cubic over F2^r (R602, via tricoloured sum-free sets closed under tensor powers, nu_ind >= (2^r)^0.646) and all three-edge subgraph parities (R600) satisfy the low-degree bound of C1373 in the cubic case.
[Auditor note, run 162: 11.1 OK against source 420 to 424. Precisions: R601 holds with probability 1 - exp(-Omega(N)) over the random cubic for rho >= 10/(pN); the convolution bound is for r divisible by 4 and is (1 - q^3/4)^(6^(r/4) - C(k,2)) in the planted model, on coordinates that are not edge variables (any identification with at most C(k,2) fixed coordinates).]

11.2 INDUCED-MATCHING and extensions (R600, R603, R604).
- R600: |bias_p P| <= (1 - q^3/4)^t whenever nu_ind(P) >= t, with planted loss C(k,2).
- R603 INDUCED-DELETION: for any matching of size m, nu_ind >= rho m - rho^2 X_2 - rho^3 X_3; with maximum codegree D_2, nu_ind >= (5/18) sqrt(m / D_2) - 1/3.
- R604 PRIVATE-PAIR-RANK: s private pairs inside S give E_h 2^(-rank M_h[S,S]/2) <= (3/4)^s; this contains R600 exactly and also covers cubics with dense parts inside U. RANK-SPAN: link spans of dimension w and minimum nonzero rank r give 2^(-w) + 2^(-r/4).
[Auditor note, run 162: 11.2 OK (arithmetic of the codegree bound rechecked, test E8). In R603, X_j counts the monomials outside the matching, inside its vertex set, that meet exactly j matching edges. Planted form of R604: (3/4)^(s - C(k,2)), void unless s > C(k,2).]

11.3 C1439 is false (F300, F301). Random cubics have analytic rank >= N/2 but nu_ind and the private-pair number are O(sqrt(log N)); combinatorial matchings cannot carry the high-rank case alone.
[Auditor note, run 162: 11.3: C1439 as worded in the source is not well posed (quantifier on the removed part); the refutation covers the removal of any part of r3 <= B: with high probability a random cubic has r3 >= N/6 and nu_ind(P + P1) < B + 2 + ceil(sqrt((2/3) log2 N)) for all such P1 (run 123, repair of F300).]

11.4 The three-way split (C1440, C1441). After LOW-R3 and DECOMP, every cubic should satisfy either (I) nu_ind >= k^(2+eps) (or many private pairs) or (II) a rank-metric condition on its links over a q-random set (RANK-SPAN), the random-cubic mechanism. C1441 is the intrinsic form; it implies the cubic case of C1373.
[Auditor note, run 162: 11.4: second AI audit: OPEN GAP as stated in 'it implies the cubic case of C1373' (found in runs 123 and 124 in the source, 425.4 and 426.4, and not carried into this file). C1440 (II) and C1441 are statements about a q-random S, that is about the null functional, with thresholds exp(-k^(1+eps)); the planted half needs the same alternative inside S - E(K), and the available deletion lemmas lose 2^(Theta(k^2)). The implication holds for the corrected forms (II') (both the null and the planted SPARSE-VDC functionals are at most exp(-k^(1+eps))) and C1441' (the alternative holds for S - E0 for every set E0 of at most C(k,2) coordinates). Also, branch (I) is stated in the source with nu_ind >= k^(2+eps), which is what the planted loss C(k,2) of R600 requires.]

11.5 The 4-clique parity at exponent n^2 (R605, R606, F302, F303). With all cross edges of a split L x R free, degree-4 SPARSE-VDC reduces C1420 (s = 4) to C1442, a rank statement for the flattening F of a sum of two random 4-cycle tensors. R606 proves P(rank F < c m) <= exp(-c m^2) (linear rank, correct tail); private pairs (F302) and block stacking (F303) cannot reach rank m^2. Data at p = q = 1/2 suggest rank F = (live rows) - O(m).
[Auditor note, run 162: 11.5 OK as a restatement (null model; the planted transfer is 12.6). The proof of R606 was repaired in run 124 (step (i) of source 428.1).]

11.6 Open after this section: C1440/C1441, C1442, C1438 (no exceptional cubic found), and the degree barrier F275/F285.



## 12. The 4-clique parity at exponent n^2, rank-metric cubics and planted robustness (rounds 1564-1573; R607-R616) [PA]

All statements are PENDING AUDIT; proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 429-438.

12.1 Setup. The vertices are split into four fixed parts A, B (forming L) and C, D (forming R) of size m = n/4, chosen independently of the planted clique. All cross edges L x R are free; G_L, G_R are the conditioned graphs inside L and R. Degree-4 SPARSE-VDC gives |bias_p(4-clique parity)|^4 <= E 2^(-rank F/2) with F[(a,c),(b,d)] = [ac, bd in S] G_L[a,b] G_R[c,d] (U[a,d] V[b,c] + V[a,d] U[b,c]) (CYCLE-FLAT, R605).

12.2 Two halves (R606, R607). P(rank F < c m) <= exp(-c m^2) and P(rank F < c m^2) <= exp(-c m). C1442 asks for both at once: P(rank F < c m^2) <= exp(-c m^2); it implies C1420 for s = 4, |bias_p| <= exp(-c n^2).
[Auditor note, run 162: 12.2 OK for the two displayed statements. The proof of R607 in the source had two false intermediate constants, corrected in run 124: the toggle succeeds with probability >= q/2 (not 1/2) and the blocks W_j are all large except with probability m exp(-c m) (not exp(-c m^2)); the registry row R607 still prints the uncorrected constants.]

12.3 Structure of F (R608, R611). Block (a,d) equals D1 (U[a,d] V_BC^T + V[a,d] U_BC^T) D2; given everything except the A x D bits of U, row blocks and column blocks are independent and each row block has rank >= c m except with probability 2^(-c m). A fixed matching hits dead blocks with constant probability (F305), and one fresh bit per block limits pivoting to exp(-c m) (F304).
[Auditor note, run 162: 12.3, precise form (run 125, note after 433.2 of the source). Conditionally on G_L, G_R, S, V and the B x C bits of U, the row blocks are independent of each other and the column blocks are independent of each other (a row block and a column block share one block and are not independent), and the only random bits are U[a,d] with ad in S; a block (a,d) with ad outside S is 0 (test E6). 'Each row block has rank >= c m except with probability 2^(-c m)' is true for a fixed a, unconditionally; the statement used later is: except with probability exp(-c m^2) over the conditioning, at least m/2 rows a have at least qm/4 columns d with ad in S and rank W_ad >= c m, and for such a the conditional probability of rank R_a < c m/2 is at most 2^(-qm/4). 'With constant probability' in the F305 sentence: 1 - 3q/4 for a given block.]

12.4 The reduction chain (R612-R614).
- EXP-MOMENT (R612): E_u 2^(-rank F) = E_(x,y) (-1)^(x^T F_0 y) 1[x_a^T W_ad y_d = 0 for all live (a,d)]; the fixed blocks drop out. Dual count: E 2^(-rank F) <= E_(x,y) 2^(-|S_AD|) #{Lambda : p_bc^T Lambda q_bc = 0 for all bc in S}; C1448 bounds this count.
[Auditor note, run 162: EXP-MOMENT: 'live (a,d)' must mean 'ad in S' (all bits being averaged), not the sense of R608 (ad in S and (U,V)[a,d] != (0,0)), which depends on the averaged bit; with that reading the first relation is an identity (test E4: 12 instances, m = 2, exact) and E_u is the average over the A x D bits of U given everything else. In the dual count the expectation on the left is over U and V.]
- COLUMN-FACTORIZATION (R613): P(Lambda) = E phi_Lambda(y)^m with phi a one-column quantity; C1449 asks phi <= 2^(-gamma m).
- HYPERCUBE (R614): low-rank sets of u lie in translates of low-rank difference sets; C1450 is a density statement; F311 shows the code (minimum-rank) version is false; F313 shows the density route is lossy at small p, so the natural final target is the p-biased one-column statement C1451.
[Auditor note, run 162: the chain of 12.4 is OK with the quantifiers of run 125: C1449 and C1451 for all Lambda outside a family of size 2^((1 - c)|S_AD|), all (y, G_L, S_BD) outside probability 2^(-gamma m^2) and (R, C1) outside probability 2^(-gamma m); necessarily gamma <= min(log2(1/(1 - p)), log2(1/(1 - q))). The loss of F313 is 2^(0.7902 m) at p = e^-2.]
Chain: C1451 (or C1450) -> C1449 -> C1448 -> C1442 -> C1420 (s = 4).

12.5 Deterministic cubics in the rank-metric branch (R609, R610). The overcomplete trace cubic Tr(XYZ) has bias exp(-c (qN)^(1/2)); code cubics Tr(A(x) A(y) A(z)) with A from a binary [L, r, d] code with d >= c L and r >= R L (Gilbert-Varshamov) have bias exp(-c N), null and planted (loss d -> d - C(k,2)). High analytic rank alone does not give robust rank-metric links (F307).
[Auditor note, run 162: 12.5: for the code cubic 'r >= R L' must be read as r = R L with R <= min(1 - H(c), c log2(1/(1 - q))/4) (run 124): the bound is 2^(-r) + 2^(-r/2) + 3 (2^r - 1)(1 - q)^(d - C(k,2)), void for r/L above c log2(1/(1 - q)) (test E8). The planted statement for the trace cubic needs C(k,2) <= r/(2q).]

12.6 Planted robustness (R615). Private-pair bounds lose at most C(k,2) pairs; deleting the rows and columns of F that meet the planted clique leaves an exactly null CYCLE-FLAT matrix of size m - k, so every statement of 12.2-12.4 transfers with m -> m - k (deleting only the fixed entries is not enough, F312).
[Auditor note, run 162: 12.6 OK. The parts A - K, ..., D - K have sizes >= m - k that need not be equal; take sub-parts of equal size. The transfer needs k <= m/2. The private-pair bound (3/4)^(s - C(k,2)) does not supply the planted half of 11.4 at s = k^(1+eps).]

12.7 Open: C1451/C1450 (the one-column statement at the planted parameters), C1446 (robust rank-metric links beyond field multiplication), C1440/C1441 (three-way split for general cubics), C1438, the degree barrier F275/F285.


## Auditor revision (2026-12-08, second AI audit, run 125: Sections 1 to 6)

Scope: Sections 1 to 6 (lines 1 to 139 at commit efdde45), read completely; Sections 7 to 12 not audited in this pass. Four annotations '[Auditor note, run 125: ...]' inserted; no original text was changed or deleted.

Findings.
1. 3.5 QUAD-THM: GAP in the displayed threshold (missing term log2(1/eps); valid only up to o(1)); the run 116 correction was not carried into this file. Corrected condition: (2 - 4 delta) log2 n >= ln(2/eps)/lambda + log2(1/eps) + o(1). The value 'about 2^126' is 2^127.4 for the displayed formula and about 2^103 for the corrected one. The qualitative theorem (degree 2, every fixed eps, n large) is unaffected. Second AI audit: gap repaired (by restating).
2. 4.1 VDC2: hypothesis interval misstated ([p_*, 1 - p_*] is meant); MINOR.
3. Section 5, first row: 'C1415 implies the cubic case of C1373' is second AI audit: OPEN GAP as stated (needs R(t) = O(log t) with a small constant in the branch P1 = 0 and R(t) <= t/250 otherwise; a heuristic example suggests the first is false).
4. Sections 2, 3.1 to 3.4, 4.2 to 4.8: second AI audit: no gap found.

Tests: audits/scripts/audit_writeup_lowdeg_s1_s6.py (A1 to A6, 1 s). Not checked: R501 and R506 (cited by statement in 3.5; audited in runs 111, 116), R559, R567.


## 13. Closing the 4-clique chain, the 5-clique flattening, and the cubic case via restricted analytic rank (rounds 1574-1583; R617-R625) [PA]

All statements are PENDING AUDIT; proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 439-448.

13.1 The 4-clique parity at exponent n^2 (C1420, s = 4).
- R618 (MASKED-RANDOM-RANK, G_L-Markov): the shared graph G_L is averaged out column by column; the one-column statement reduces to a 0/1-pattern statement C1452.
- R619: the dual count is an average over uniform Lambda (no exceptional count needed) and reduces to single triples (u, R, C1); an echelon count proves C1452 for p > 0.293 (F316 for smaller p).
[Auditor note, run 219: the 'echelon count' (LIGHT-SUBSPACE, 441.4) was false as written and was replaced in run 126 by a pivot-column argument with the same bound (row 26c-42-r126); the threshold 1 - 2^(-1/2) is unchanged. Since R620 covers every p, R619 is not used by the conclusion below.]
- R620 (BILINEAR-LIGHT): if all rows of XY are light for independent iid matrices X (t x j, t <= j) and Y, then many columns of Y fall into the preimage of a Hamming ball under X, probability <= 2^(H(tau) t) (1 - beta)^(rank X) each; this proves C1452 (C1453) for every p in (0, 1/2].
- Conclusion (chain R574, R605, R612-R615, R618-R620): |bias_p(4-clique parity)| <= exp(-c(p) n^2) for every fixed p in (0, 1/2], null and planted (k <= n/8), with the four parts fixed independently of the planted clique.
[Auditor note, run 219: the chain has AI audits only (rows 26c-42-r126, 26c-44 and the earlier rows for R574, R605, R612 to R615); it is not PROVEN in the sense of MASTER.md. The single steps quoted in 13.1 (MASKED-RANDOM-RANK (i), the column bound of BILINEAR-LIGHT) were retested exhaustively on small sizes by new code, no exception.]
- R621: Monte Carlo of E 2^(-rank F/2) shows the m^2 scaling (normalized exponent 0.23 at m = 24).

13.2 The 5-clique parity (s = 5).
- FIVE-FLAT (R621): the degree-6 flattening is a 4-cycle with an apex vertex on either side.
- AFFINE-EXP-MOMENT and CROSS-SUPPORT (R622): with three directions fixed the flattening is affine in the fourth, but the coefficient matrices leak into whole row and column blocks; no choice of free edge classes removes the apex sums (F319, F320). Open: C1456/C1457.

13.3 The cubic case (C1373, degree 3).
- RESTRICTED-ARANK (R623 (i)): |bias_p P|^4 <= E_S 2^(-arank_S(T)) for every cubic, S q-random (planted: S - E(K)).
[Auditor note, run 219: here q = 2p (COUPLING-D, 7.1), arank_S is taken for the symmetric trilinear form of the cubic polynomial with x, y in F2^S and third slot e_g, g in S (the first of the two conventions noted in 14.1), and in the planted case the inequality is for each fixed K with S' = S - E(K) and directions in S' (note of run 160 in 7.2). Rederived: SPARSE-VDC at d = 3 gives |bias|^2 <= E 2^(-rank/2), Cauchy-Schwarz gives the fourth power. Tested exactly on 180 + 180 (P, p) pairs, null and planted, no exception.]
- PRODUCT-CUBIC (R623 (ii)): random product cubics sum M1[a,b] M2[b,c] x_a y_b z_c have bias exp(-c N).
- DIAGONAL-EXACT (R624): for disjoint monomials E_S 2^(-arank_S) = (1 - (21/32) q^3)^m exactly.
- C1458: arank^(q)(T) >= c(q) arank(T) for every cubic (expectation form; the tail form is false, F322); with LOW-R3 it settles the cubic case of C1373, replacing the three-way split. R625: in an exact adversarial search at N <= 7 the minimum ratio is attained by disjoint monomials, suggesting the sharp form C1459.

[Auditor note, run 127 (second AI audit): 'with LOW-R3 it settles the cubic case of C1373' is an OPEN GAP as stated: C1458 with PLANT-BIAS covers arank(T) >= 3 C(k,2) + C(eps), LOW-R3 covers r3 <= c' log2 n (and needs a cited structure theorem to pass from analytic rank to r3); the range in between is not covered. See the auditor note after 447.4 in MILESTONE_B_FILTERS_CLAUDE.md. R625: the N = 7 minimum is a search artifact; C1459 was verified exhaustively at N = 6 by the auditor. R626 (Section 449): gap in the one-variable inequality repaired.]

13.4 Open: C1458/C1459, C1456/C1457 (s = 5 and beyond), the audit of the s = 4 chain, the degree barrier F275/F285.
[Auditor note, run 219: 13.4 is out of date. C1458 was proved later (R679, C1458_PROOF_CLAUDE.md; second AI audit: no gap found in Sections 1 to 6, row 26c-50); the sharp form C1459 is still open. The cubic case of C1373 is now R683, conditional on external theorems not opened by an auditor (row 26c-42-r135), which supersedes the route with the open gap of run 127. s = 5 and every s were closed later (Sections 14 to 17). The s = 4 chain has been audited by AI sessions only.]



## 14. Clique parities for s = 5 and s = 6, the s = 4 proof document, and biased analytic rank (rounds 1584-1593; R626-R635) [PA]

All statements are PENDING AUDIT; proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 449-458, and in the two proof documents below.

14.1 Cubic case.
- BLOCK-ARANK (R626): 2^(-arank(z x^T A y)) = 1/8 + (7/8) 4^(-rank A); C1459 (sharp inheritance) holds for block-disjoint cubics at q <= 0.7 (F324 near q = 1). [Auditor note, run 218: R626 was audited in run 127 (BLOCK-ARANK: no gap found; the grid argument for C1459 on this class was a gap, repaired there). Convention: z x^T A y is a cubic POLYNOMIAL in the single variable set {z} u X u Y and arank is that of its symmetric trilinear form, 2^(-arank) = E_u 2^(-rank M_u); for a trilinear form with three slots on one index set (the convention of R628, R644, R649) the monomial has restricted bias 1 - q^3/4, for the cubic monomial it is 1 - 21 q^3/32. Hypothesis of the block statement (run 127): the z_g are distinct single coordinates and all sets {z_g}, X_g, Y_g are pairwise disjoint. Rederived and retested with new code (audits/scripts/audit_writeup14_pass1.py, U1 to U3): the formula on 30 blocks, the restricted identity 1 - (7/8) q (1 - E 4^(-rank A[X_S, Y_S])) and its matching bound on 60 cases (exact rationals), factorization over two blocks, and the ratio g(rho)/(kappa(q) arank) >= 1.0132 for rho >= 2, q <= 0.7 (it drops below 1 at q = 0.72, which is F324). The matching bound uses only that the restricted matrix is nonzero when one edge of the matching survives; 'rank >= number of surviving matching edges' would be false.]
- BIASED-ARANK (R628): E_S 2^(-arank_S(T)) equals an explicit expectation over biased pairs (x1, y1); C1458 follows from the biased inequality C1460; F326 explains why the bilinear pivot argument does not extend. [Auditor note, run 218: R628 was audited in run 127b (no gap found). Retested with new code (U4): identity and upper bound on 36 cases (N = 3, 4; symmetric zero-diagonal forms and general trilinear forms; q = 0.3, 0.7; exact rationals), 0 failures. The identity does not need 'w_v does not involve x1_v, y1_v'. C1460 is a conjecture; F326 was not checked. C1458 was later proved directly (R679, 19.2).]

14.2 The 4-clique parity (s = 4). proofs/S4_CHAIN_CLAUDE.md (R627) is a self-contained proof of |bias_p| <= exp(-c(p) n^2) for every fixed p in (0, 1/2], null and planted, with every conditioning and constant explicit; its only external dependencies are R574 (SPARSE-VDC) and R575 (RANDOM-RANK). F325 lists the three loosely stated registry points that the document makes precise. [Auditor note, run 218: MINOR: the planted version of the S4 document is for |K| <= n/8 (its Step 9), not for every k; the range k <= (1 - eps) n comes only with R646 (15.3). The dependencies were audited later: checklist row 26c-44 (S4 document, run 127: no gap found, conditional on R574 in degree 4 and R575). F325 was not checked in this pass.]

14.3 The 5-clique parity (s = 5).
- APEX-ROW (R629): bits h1(ad) with a in A1, d in D2 have no block in the (A1 x C) x (B x D1) submatrix and enter only through the apex g = d in row block a; the exponential moment factorizes over rows.
- ROW-LINEAR TRIANGLE (R630) and ROW-SPAN (R631): with the row configuration fixed, each row of the one-row matrix is uniform on a span of masked random vectors; five independent variable families, used in a fixed order, give rank >= gamma m except exp(-c m^2).
- proofs/S5_CHAIN_CLAUDE.md (R632) writes the whole argument with all S-masks (F330: the mask on B x D1 makes some coefficients biased, handled by the pivot bound) and the planted version: |bias_p(5-clique parity)| <= exp(-c(p) n^2) for every fixed p, null and planted (|K| <= n/20).
- R635: an end-to-end simulation shows rank/m^2 about 0.19 at m = 10. [Auditor note, run 218: R629 to R632 and the S5 document were audited in run 128 (rows 26c-42-r128, 26c-45: no gap found, two MINOR constants repaired by annotation). This subsection was compared with those rows and the registry only; the row-span argument was not rederived in this pass. 'Five independent variable families' is a description, the proof in the S5 document has seven steps. R635 reports 4 samples at m = 10 (mean 0.193); it is an illustration, not evidence for the constant.]

14.4 The 6-clique parity (s = 6).
- DET-FORM (R633): every flattening coefficient is a sum over apex completions of a determinant over F2 of the direction bits on the remaining edges; for s = 6 there are two apices (x in L, g in R).
- F331: the s = 5 off-block bits leak through the second apex.
- APEX-PAIR (R634): bits on the apex part A2 x E enter through a single apex pair with a 6 x 6 cofactor, but the dual conditions are global (F332). Open: C1464. [Auditor note, run 218: R633, R634 were audited in run 128b (no gap found). DET-FORM at s = 6 retested with new code (U5): the z_(ac) z_(bd) coefficient of D_h1 ... D_h7 of the full 6-clique parity (all 6-sets, random edges inside L and R, |L|, |R| in {3, 4}) equals G_L[a,b] G_R[c,d] times the sum over apex pairs of the 7 x 7 determinants: 424 coefficients, 0 failures. C1464 was proved later through R636 to R642 (Section 15). F331, F332 not checked beyond the registry.]

14.5 Open: C1458/C1460 (cubic case), C1464 and general s (C1463), the audits of the s = 4 and s = 5 proof documents, the degree barrier F275/F285. [Auditor note, run 218: out of date. C1464 and C1463: Sections 15 to 18; the s = 4 and s = 5 documents were audited in runs 127 and 128. 'C1458/C1460 (cubic case)': run 127 found that 'C1458 settles the cubic case of C1373' was an OPEN GAP as stated (the planted half needs more than inheritance); see the notes of that run after milestone Section 449 and write-up 19.2 to 19.4 for the state after R679.]



## 15. The 6-clique parity, the planted reduction, and a bootstrap for the cubic case (rounds 1594-1603; R636-R646) [PA]

All statements are PENDING AUDIT; proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 459-468, and in proofs/S6_CHAIN_CLAUDE.md.

15.1 Theorem (R642, R645, R646). For every fixed p in (0.08, 1/2] there is c(p) > 0 such that the 6-clique parity of G(n,p) has |bias| <= exp(-c(p) n^2); the same holds with a planted clique of any size k <= (1 - eps) n (constant depending on eps). [Auditor note, run 218: the source documents were audited in runs 129, 130 and 130b (S6_CHAIN_CLAUDE.md, R636 to R646): second AI audit: no gap found, conditional on SPARSE-VDC in degree 9 (R574; general degree R668, run 132), RANDOM-RANK (R575), AFFINE-EXP-MOMENT (R622), DET-FORM (R633; general degree R675, row 26c-49) and R643. The restriction p > 0.08 was removed later, at AI-audit level, by the multipartite route (17.1, R657).]

15.2 Structure of the proof (proofs/S6_CHAIN_CLAUDE.md).
- Degree-9 SPARSE-VDC and DET-FORM reduce to E 2^(-rank F), F the (A1 x C) x (B x D) flattening (R633).
- Apex-pair bits on A2 x E enter through one apex pair with a 6 x 6 cofactor that contains no graph edge (R634, R637); AFFINE-EXP-MOMENT and the independence of the apex masks factorize the dual probability over x-apices into analytic ranks of 3-tensors T^x0 (R636; PIVOT bound for p < 1/2, R645).
- Four Laplace linearizations of the cofactor (rows bg, ag, bc, ad; R638, R639, R641, R642) turn the analytic-rank bound into four nested processes: columns g (R639), selection over G_R[C,g] (RANK-CODE SELECTION R640, sharp form R643), rows b (R641), selection over y with a row mask, and rows a (R642). [Auditor note, run 218: MINOR, wording: five steps are listed (three processes: columns g, rows b, rows a; two selections: over gamma = G_R[C1, g] and over y), which are 7.1 to 7.5 of the S6 document. Run 129 repaired the column process (S-mask on H_g) and run 130 restricted the selection of 7.2 to the rows (b, 0); neither changes this summary.]
- The innermost step uses the types v = h(x0 c), w = h(x0 d): on a pair of distinct nonzero types the cofactor matrix is a Kronecker product G_R[Delta_v, Delta1_w] x M_vw with M_vw != 0 (TYPE lemma), so RANDOM-RANK of G_R applies (R642). Typical types fail with probability exp(-c m) per apex, independently across apices. [Auditor note, run 218: the types are compared on the coordinates S5 = {1, ..., 5} only: M_vw != 0 needs v|S5 and w|S5 nonzero and distinct. Rechecked exhaustively with new code (audits/scripts/audit_writeup15_pass1.py, T1): for all 4096 pairs (v, w) in F2^6, det[e_i, e_k1, e_j, e_0, v, w] is the 2 x 2 minor of (v, w) on the two coordinates of S5 outside {i, j, k1}, and some choice gives 1 exactly for the 3720 pairs with v|S5, w|S5 nonzero and distinct. 'Typical types fail' should read 'an apex has atypical type counts with probability exp(-c m)'.]
- Constants: F334 (beta) and the two-types thresholds of R645; the range p > 0.08 comes from the 31 nonzero types. [Auditor note, run 218: MINOR. The constants rho = 1/8 and eps < rho/24 of the S6 document were corrected by run 130 (rho = c gamma/72). The value 0.08 is not what the 31 types force: Section 10 item 3 of the S6 document needs only 1.1/31 < beta_gamma < p (a set Delta of more than 1.1 |C1|/31 + 30 gamma m points of C1 meets two type classes in gamma m points each; T2 of the script), so the argument as written covers p > 0.036; 0.08 carries the factor 2 of F334, which belongs to the halved set of 7.4 and not to 7.2. This reading was checked only at the level of the threshold arithmetic and the two-types count, not by rerunning Sections 5 to 8 for p in (0.036, 0.08]; it has no consequence after 17.1.]

15.3 Planted reduction (R646). Conditioning on the edges incident to the planted set removes every monomial meeting it from the top degree, for every s; the planted problem becomes the null problem on n - k vertices. [Auditor note, run 218: R646 was audited in run 130b (no gap found). Precisely: the edges inside the parts are conditioned as in the null proof, the top degree D is counted in the free cross edges, a set meeting the planted set has at most floor((s-1)/2) ceil((s-1)/2) < D free cross edges, and the bound used is the SPARSE-VDC bound, which depends only on the degree-D part. Retested with new code (T4): for s = 4, 5, 6 and 32 random instances the degree-D part of the conditioned planted polynomial equals that of the null polynomial on V - K, the difference has degree at most 6 < 9 at s = 6, and the degree >= 2 part of D_h1 ... D_h(D-2) agrees for random directions (0 failures).]

15.4 Cubic case (R644). Analytic rank is monotone under coordinate restriction and loses at most 3 per deleted coordinate; a tower identity and Jensen show that the inheritance conjecture C1458 at a single sampling rate q0 implies it at every rate with a polynomial constant (C1471). [Auditor note, run 218: R644 (i) to (iv) were audited in run 130b (no gap found); the remark 466.3 of the milestone file about the range where C1471 is settled had an ERROR in its constant (corrected threshold 2 log2(1 + 7 (1 - q0)) N), which this section does not quote. Retested with new code (T3), restriction applied to all three slots: on 100 trilinear forms (N = 3, 4, exact rationals) MONOTONE, DELETION (B(S - v) <= 8 B(S)) and TOWER have 0 failures, and with c0 the minimum of arank^(q0)/arank over all restrictions of T (the only instances the proof uses) arank^(q0^2)(T) >= c0^2 arank(T) in all 99 nonzero cases. The exponent is log c0 / log q0, and one factor c0 is lost to rounding: c(q) >= c0 q^(log c0 / log q0). C1458 was later proved directly (R679, 19.2), so C1471 is no longer needed.]

15.5 Open: C1472 (a) (s = 6 for p <= 0.08), C1463 (general s), C1471 (cubic inheritance at one q0 for forms of low analytic rank), the audits of proofs/S4_CHAIN_CLAUDE.md, S5_CHAIN_CLAUDE.md and S6_CHAIN_CLAUDE.md, the degree barrier F275/F285. [Auditor note, run 218: out of date. C1472 (a) and C1463 were claimed through the multipartite route (16.4, 17.1) and that document passed the AI audit after the repair of the gap for s >= 7 (18.1); C1471 is superseded by R679 (19.2); the S4, S5, S6 documents had their second AI audit by run 130 (checklist rows 26c-44, 26c-45, 26c-46: no gap found, conditional on the dependencies listed there). None of this is an independent human review.]



## 16. The multipartite route to every clique size, and the derivative reduction of the cubic case (rounds 1604-1613; R647-R655) [PA]

All statements are PENDING AUDIT; proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 469-478, and in proofs/SGEN_MULTIPARTITE_CLAUDE.md.

16.1 Why the bipartite route stops at s = 6. For s = 7 the top degree has completion types (3,4) and (4,3), and the apex-bit coefficients couple different apices through a second L-apex (F335); decoupling on an independent set of G_L gives only exp(-c m log m) (F336).

16.2 MULTIPARTITE-FLAT (R647). With s parts and all inter-part edges free, the top degree C(s,2) is reached only by transversals, and every flattening entry is a sum over apex tuples of determinants of direction vectors, with no graph bits. [Auditor note, run 217: R647 was audited in run 131 (no gap found). Retested with new code (audits/scripts/audit_writeup16_pass1.py): the z_e z_f coefficient of D_h1 ... D_h(D-2) P by finite differences, with ALL s-cliques of the graph in P and random inner edges, equals the sum over apex tuples of the F2 determinants for s = 4 (m = 2, 3) and s = 5 (m = 2): 120 coefficients, 0 failures. The price of the route is the SPARSE-VDC exponent 2^(D-2), D = C(s,2).]

16.3 Templates (R648, R650). For s = 4 the entry is det[u, v, w, z]; linearity in z, factorization over p4, RANK-CODE SELECTION in v and a row process over p3 give rank >= c m^2 except exp(-c m^2). For s = 5 one more peeling level handles the apex rows (unit-row reduction to 4 x 4 minors, NONDEGENERACY for all 255 sets). [Auditor note, run 217: R648 was audited in run 131 (no gap found); step (v) of R650 was superseded by the COLUMN PROCESS of the SGEN document (F337). NONDEGENERACY for the 255 nonempty sets Delta in [8] was rechecked through the Laplace identity of 16.4 (each form takes the value 1 on at least 24 percent of random apex matrices).]

16.4 Every s (R651, R652, R654). NONDEGENERACY holds for every s through the Laplace identity sum over j of minor(A, C - {j}) = det[A; chi]. The general proof (proofs/SGEN_MULTIPARTITE_CLAUDE.md) peels z, p4, p3 and a column process over p2; the column small ball is proved by induction over the apex parts with independent apex-apex blocks, and the shared apex-apex rows are made typical by a Janson bound for c m disjoint transversal cliques. Writing it found and repaired two gaps (F337, F338). Claimed theorem: for every fixed s, the s-clique parity of G(n,1/2) has bias exp(-c_s n^2), null and planted with k <= (1 - eps) n. [Auditor note, run 217: at the state of this section the claim was supported only for s <= 6: audit run 131 found an OPEN GAP for s >= 7 (F345, checklist row 26c-47: the induction over the apex parts was not a proof, because the J blocks depend on further eta rows), closed at AI-audit level by R666, R667 (run 132; see 18.1). The Laplace identity over F2 was retested (3000 random cases, 0 failures). Constants of the general document were repaired in runs 131 to 133 (R1 to R3, R9 to R11).]

16.5 Cubic case (R653, R655). The inheritance conjecture C1458 follows, with c(q) of order q^(3 + eps), from the derivative inequality C1478: sum over v of (a(S) - a(S - v)) <= 3 a(S), by a deletion supermartingale. C1478 is sharp for a monomial and has no counterexample in exact searches up to N = 8. [Auditor note, run 217: C1478 is a conjecture; the implication is the conditional lemma R653 (run 131: no gap found). The supermartingale step was rederived: with D = a(S) - a(S - v) in [0, 3], 2^(lambda D) <= 1 + (D/3)(2^(3 lambda) - 1), so E_v 2^(-lambda a(S - v)) <= 2^(-lambda' a(S)) with lambda' = lambda - (2^(3 lambda) - 1)/(|S| ln 2). Iterating this recursion numerically (N = 10^4, 10^5) the largest admissible starting value is about 0.42 q^3 at q = 0.05 and 0.45 q^3 at q = 0.5, consistent with 'order q^(3 + eps)'. The searches of R655 were not rerun (run 204 sampled 2057 forms independently, 0 violations). C1458 was later proved directly with exponent alpha^3 (R679, 19.2), so this route is no longer needed.]

16.6 Open: C1477 (every p for every s), C1478 (proof), C1472 (a) (bipartite s = 6 for p <= 0.08), and the audits of the S4, S5, S6 and SGEN documents. [Auditor note, run 217: out of date. C1477 was claimed in 17.1 and its proof document audited in runs 131 to 133; C1478 is still open but no longer needed (19.4); SGEN was audited in runs 131 to 133. For the S4, S5, S6 documents and C1472 (a) see the checklist rows of those files in audits/STATUS.md; they were not looked at in this pass.]



## 17. Every p for every clique size, the referee pass, and the cubic program (rounds 1614-1623; R656-R665) [PA]

All statements are PENDING AUDIT; proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md, Sections 479-488, and proofs/SGEN_MULTIPARTITE_CLAUDE.md, Sections 12-14.

17.1 Every p (R657). In the multipartite route no graph bit enters the flattening, so for q = 2p < 1 the only new randomness is S-membership, and each S-bit used belongs to the private family of the process vertex. Claimed theorem: for every fixed s >= 4 and p in (0, 1/2], the s-clique parity of G(n,p) has bias exp(-c(s,p) n^2), null and planted (k <= (1 - eps) n). [Auditor note, run 217: at the state of this section the claim was not supported for s >= 7: audit run 131 found an OPEN GAP there (F345; checklist row 26c-47), closed at AI-audit level by R666, R667 in run 132 (see 18.1). The MASKED SMALL BALL of R657 is immediate: given S, P(X in V) = |V meet F2^(T meet S)| / 2^|T meet S| <= 2^(dim V - |T meet S|). Run 133 asked for one end-to-end pass of SGEN Section 12 at p < 1/2; I found no checklist row recording it as done.]

17.2 Referee pass (R658, R660). A hostile reading of the general-s document made the order of conditioning explicit (five layers), corrected a pigeonhole constant (F339), replaced the Janson events by marked edges (F340), and closed the last soft spot (E_Jan and E_J are both events of the unconditioned apex-apex rows). No gap is known; four were found and repaired in total (F337-F340). [Auditor note, run 217: 'no gap is known' was true only until audit run 131, which found the gap F345 for s >= 7; see 18.1.]

17.3 Cubic program. C1458 follows from the derivative inequality C1478 (R653). Proved: single slices (R659, a coloop count; equality at rank 1 and 2) and additivity over disjoint blocks (R656). Pencil formula 2^(-a) = E_z 2^(-rank M_z) (R661); for separated z-coordinates C1478 splits into an x/y part (I1) and a z part (I2) (R662). (I2) reads prod_g P(W_(-g) = 0) <= P(W = 0)^(k-1) for W = (x^T M_g y)_g (R663); it is proved for k = 2 and holds in all tests at k = 3, 4 (R664), but positive definiteness (F342), positive correlation (F343) and log-supermodularity (F344) are each insufficient; the disjoint supermultiplicativity pi(A u B) >= pi(A) pi(B) is proved (R665). [Auditor note, run 217: C1478 is a conjecture; 'C1458 follows from C1478' is the conditional lemma R653 (run 131: no gap found; exponent of order q^(3 + eps)), and C1458 was later proved directly (R679, 19.2), so this programme is no longer needed (19.4). W_(-g) is W with coordinate g removed. Rederived and tested with new code (audits/scripts/audit_writeup17_18_pass1.py): the pencil formula for every restriction S (672 cases, exact); the single-slice closed form 1/2 + 2^(-rank M[S,S] - 1) (768 cases); the coloop counts and C1478 for single slices on all 65535 nonzero 4 x 4 matrices, c outside or inside the support (maximum ratio exactly 3; the two endpoint inequalities for r <= 400, equality exactly at r = 1 and r = 2 as stated); the W-form identity of (I2), its proof for k = 2 (b_12 >= b_1 b_2, i.e. rank subadditivity) and the disjoint supermultiplicativity (0 violations). '(I2) holds in all tests at k = 3, 4' is an observation, reproduced on 700 new families (0 violations, equality attained at k = 3), not a proof.]

17.4 Open: the audit of proofs/SGEN_MULTIPARTITE_CLAUDE.md; (I1) and (I2) for C1478; C1471. [Auditor note, run 217: out of date. SGEN was audited in runs 131 to 133; (I1), (I2) for k >= 3 and C1478 are still open conjectures but no longer needed (19.4); C1471 (inheritance at one rate q0) is implied by R679 (19.2).]



## 18. Every clique size passes the AI audit; explicit constants; the cubic program after the witness routes (rounds 1625-1632; R666-R673) [PA]

Proofs: proofs/SGEN_MULTIPARTITE_CLAUDE.md Sections 15-18, proofs/SPARSE_VDC_CLAUDE.md, proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 489-497. Audit status is stated per item; everything not marked as audited is PENDING AUDIT.

18.1 The general-s theorem and its audit history. Audit run 131 found the s <= 6 part of the multipartite route correct (constants repaired, R1 to R4) and an open gap for s >= 7: the induction of Section 10 (i) / 14 was not written (F345). The answer had two steps. R666 (s = 7) peels one extra apex part by a two-level row process (Lemma B in the block private to the outer vertex, then Lemma A). R667 (the NESTED ROW PROCESS) does every depth by induction, using GENERAL NONVANISHING: det[A; chi] is a nonzero polynomial in a set of rows iff the remaining rows and chi are independent on C. Audit run 132 found no gap in either, after four MINOR repairs: R5 (the general statement with frozen ancestors), R6 (row sets of size (1 - g/2) m), R7 (S-masks of pair edges at p < 1/2), R8 (nested typicality via the finitely many subspaces of F2^C). The same run audited SPARSE-VDC in general degree (R668) with no gap found. Status: C1420 (low-degree indistinguishability of the s-clique parity, every fixed s >= 4, every p in (0, 1/2], null and planted) has passed an AI audit at every step written in these documents, conditional on R622, R640, R646 and DET-FORM R633 in general degree. [Auditor note, run 217: compared with checklist rows 26c-47 and 26c-47b. Of R1 to R4 only R1 to R3 repair constants; R4 is the statement of the gap for s >= 7. The list of unaudited dependencies was already out of date when written: R622 (run 126), R640 (run 130) and R646 (run 130b) had been audited; DET-FORM in general degree was audited in run 133 (R675, 19.1). 'Passed an AI audit' means no gap found by an AI audit of the same family as the author; nothing here is PROVEN in the sense of MASTER.md.]

18.2 Explicit constants (R671, pending audit). Writing GENERAL NRP out gives x_(d-1) = min(q a_s/6, g/8), x_j = min(q c_j/2, g/8) with H(3 c_j) <= x_(j+1)/(2 d0^(2j+3)), hence
  log2(1/c_s) <= 4 (s-5)^2 log2 d0 + 2 (s-5) log2(1/q) + 8 (s-5) log2 s + 4   (a_s = g = 1/2).
The constant is positive for each fixed s and quasi-polynomially small in s; this matters only if s must grow with the instance. [Auditor note, run 217: corrections of audit run 133 (R9 to R11 in proofs/SGEN_MULTIPARTITE_CLAUDE.md) that this subsection does not carry. (a) The quantity bounded is x_1, the rank constant of GNRP(1), not the constant c_s of the theorem of 17.1 and 18.1; c_s is smaller (remaining steps of SGEN Sections 6 and 10 and the exponent 2^(d0) of SPARSE-VDC), so the displayed inequality is not established for c_s. (b) ERROR in wording: with d0 = C(s,2) - 2 the bound is exp(-Theta(s^2 log s)), which is not 'quasi-polynomially small in s' (that would be exp(-polylog s)). New in this run: the recursion itself, iterated with the largest admissible c_j, gives log2(1/x_1) = 1.07, 1.22, 1.32 times s^2 log2 s at s = 16, 20, 24 (q = 1), so the loss is in the recursion and not only in the closed bound; log2(1/x_1) stays below 0.349 times the closed bound for s = 6..24 and q in {1, 1/2, 1/10, 1/100}. (c) The failure probability of GNRP(j) is exp(-x_j g m^2/16), not exp(-x_j m^2/4) (R9; the registry row R671 still shows the old exponent). 'Positive for each fixed s' is correct and is all that is used.]

18.3 The cubic program (pending audit). R669: C1478 holds on 1871 symmetric cubic forms up to N = 7; through the linear equivalence of analytic and slice rank for trilinear forms (Adiprasito-Kazhdan-Ziegler, Cohen-Moshkovitz, Lampert), C1458 is equivalent up to constants to the slice-rank inheritance C1480 under q-random coordinate restriction. Three witness routes were tested and closed: induced disjoint witnesses do not exist for dense forms (F347, N = 4), counts of rank-certifying minors can be 1 at slice rank 3 (F348), and disjoint witnesses always exist (nw >= srk/9, R673) but do not certify the slice rank of the restriction (F349: the all-ones tensor has 5 disjoint witnesses and slice rank 1). C1480 itself holds exactly at N = 4 and N = 5 with constant about 0.6 to 0.7 (R672, R673) and at N = 6 as recorded in R674. [Auditor note, run 217: (a) carried ERROR in data (audit run 205, G1): 0.6 to 0.7 is the minimum over the sampled forms, not over all forms. The cyclic form x0 y1 z2 + x1 y2 z0 + x2 y0 z1 has srk 3 and all proper restrictions zero, so chat(q) = -log2(1 - 7 q^3/8)/(3 q^3) = 0.4456 at q = 1/2 and 0.4278 at q = 1/3 (recomputed here with a new exact slice-rank routine). C1480 is an asymptotic statement; 'holds exactly' can only mean 'the exact values at small N are consistent with it'. (b) The equivalence was rederived: with ark <= srk <= C ark, C1480 gives E 2^(-ark(T_S)) <= E 2^(-srk(T_S)/C) <= 2^(-c srk(T)) <= 2^(-c ark(T)); conversely C1458 gives E 2^(-srk(T_S)) <= 2^(-c ark(T)) <= 2^(-c srk(T)/C), and Jensen gives E 2^(-srk(T_S)/C) <= 2^(-c srk(T)/C^2). MINOR: Lampert's bound has additive terms (srk <= 5 ark + 4 log2(ark + 1) + 29), which put a constant factor in front; the comparison theorems were not opened by the auditor. (c) Greedy witness lemma rederived (the monomials meeting a set W of at most 3 coordinates lie in at most 9 coordinate slices, hence nw >= ceil(srk/9)); F349 confirmed (the all-ones tensor is a product of three linear forms, srk 1, and has 5 disjoint monomials at N = 5); srk(T) <= srk(T_S) + 3 (N - |S|), monotonicity and ark <= srk tested on 319 random forms at N = 3, 4 (0 violations). The tables of R669 (1871 forms) and R672 to R674 were not rerun. (d) C1458 was later proved directly (R679, 19.2); by (b) C1480 then holds too, conditional on the cited comparison theorem.]

18.4 Open: DET-FORM R633 in general degree and R622, R640, R646 (unaudited dependencies of C1420); C1478 in general ((I1) open); C1480 (an algebraic route through the Lampert decomposition inside T_S is the next attempt); the growth of c_s in s. [Auditor note, run 217: out of date. The four listed dependencies have each had a second AI audit (19.1); C1478 and C1480 are no longer needed (19.4); for the growth of the constant see the note in 18.2.]


## 19. Audit closure of C1420; C1458; the cubic case of C1373 (rounds 1635-1643; R675-R684) [PA]

19.1 Audit closure of C1420. Every dependency of the multipartite theorem (C1420: every fixed s, every p in (0, 1/2], null and planted) has passed a second AI audit: R622 (run 126), R640, R643 (run 130), R646 (run 130b), SGEN Sections 0-14 (run 131), Sections 15-17 and SPARSE-VDC in general degree (run 132), DET-FORM in general degree and the flattening R647 (R675, R676; run 133), the explicit constants (R671; run 133, with the correction that the constant is exp(-Theta(s^2 log s))). Round 1636 corrected earlier reports that had listed R622, R640, R646 as unaudited. [Auditor note, run 216: "passed a second AI audit" means "no gap found by an AI audit of the same family as the author"; none of these results is PROVEN in the sense of MASTER.md. The point left open by run 131 in SGEN (R4) was closed in run 132 (checklist row 26c-47b). R678 (i) records that run 133 asked for one more end-to-end pass of SGEN Section 12 at p < 1/2; that request is not mentioned here.]

19.2 C1458 (R679; audited, run 134). For every trilinear form T over F2 and S q-random, E_S 2^(-arank_S(T)) <= 2^(-alpha^3 arank(T)), alpha = log2(1/(1 - q/6)). Proof: bias = E_x 2^(-rank M_x) and a fixed row basis give the ONE-MODE LEMMA E_W bias(T; X, Y, W) <= bias(T)^a (Jensen); three independent modes; monotonicity; a coupling of the same set S with three independent (q/3)-random sets. Document: proofs/C1458_PROOF_CLAUDE.md.

19.3 The cubic case of C1373 (pending audit except where stated). [Auditor note, run 216: the audit column of the table is out of date. R683, R684 and Section 10 of C1458_PROOF_CLAUDE.md were audited in run 135 (second AI audit: no gap found; MINOR: the additive terms of the Lampert bound must be carried, so the kernel needs srk(T_R) >= r0 with (r0 - 4 log2(r0 + 1) - 29)/5 large, not r0/C0; the exponent alpha^3/4). The whole table is conditional on the four external theorems listed below it, none of which was opened by the auditor in this run. Every link of the null and planted chains was retested with new code on the edges of K_4 and K_5 (audits/scripts/audit_writeup19_pass1.py): 0 failures.]

| part | result | audit |
|---|---|---|
| null, arank(T) >= A | abs(bias_p P) <= 2^(-alpha^3 arank/4) (R680 with R623 (i)) | run 134: no gap found |
| arank(T) < A | r3(P) <= C(A) via U3^8 = bias(T), Samorodnitsky, Kaufman-Lovett (R681); then LOW-R3 | run 134: no gap found, conditional on the two theorems |
| planted, reduction | (E_K bias(T; U_K^3))^(alpha^3) (R682) | run 134: no gap found |
| planted, kernel | bounded high-rank subtensor missed by K with probability 1 - O(k^2/n^2) (R683; Draisma-Karam, Lampert) | pending audit |
| end-to-end check at K_5 | 12 cases, 0 failures (R684) | pending audit |

External theorems: A. Samorodnitsky, Low-degree tests at large distances, STOC 2007 (arXiv math/0604353); T. Kaufman and S. Lovett, Worst case to average case reductions for polynomials, FOCS 2008; J. Draisma and T. Karam, On subtensors of high partition rank, arXiv 2303.03485; A. Lampert, Slice rank and analytic rank for trilinear forms, Discrete Analysis 2025:25 (srk <= 5 ark + 4 log_q(ark + 1) + 29 over every F_q).

19.4 Closed side routes: the witness programme for C1480 (F347 to F350) and C1478 are no longer needed for C1458.

19.5 Open: quantitative bounds in the cubic case (the external constants are enormous); degree 4 and higher of C1373, where the inverse-theorem step does not transfer to characteristic 2 in the same form; audit of R683, R684 and the planted section of C1458_PROOF_CLAUDE.md. [Auditor note, run 216: the last item is done (run 135). For degree 4 and higher see Sections 20 to 24 and the auditor notes there.]


## 20. Every degree: the large-rank side; non-classical phases; what remains for degree 4 (rounds 1644-1653; R685-R694) [PA]

Audit status from audits/STATUS.md: R685 to R690 second AI audit, no gap found (run 135); R691 to R694 pending audit. External theorems are cited from their statements. [Auditor note, run 216: out of date. R691 to R694 were audited in run 136 (second AI audit: no gap found; two MINOR). No status in this section is PROVEN.]

20.1 Inheritance in every order (R685). For every k-linear form T over F2 and S q-random, E_S 2^(-arank_S(T)) <= 2^(-a^k arank(T)), a = log2(1/(1 - q/(2k))): one-mode lemma, Jensen, k independent (q/k)-random restrictions, monotonicity, coupling.

20.2 Large-rank side of C1373 in every degree (R686, R687). abs(bias_p P)^(2^(D-1)) <= E_S 2^(-arank_S(T)) <= 2^(-a^D arank(T)) (SPARSE-VDC, Cauchy-Schwarz, the last direction, R685); planted by the per-K reduction and a bounded high-rank kernel (Draisma-Karam; partition rank <= f(analytic rank) over every finite field, Milicevic, Moshkovitz-Zhu). So the degree-D case of C1373 is equivalent to its bounded-analytic-rank part.

20.3 Degree 4: classical rank fails (F351), but symmetric obstructions are harmless (R688). The symmetric quartic S_4 has U4 norm bounded below and no correlation with cubic phases (Lovett-Meshulam-Samorodnitsky; Green-Tao), so bounded arank does not give bounded classical rank. LINEAR-MOD: every function of a linear form mod 2^j in the edge variables has advantage <= 2^j (k^2/n + exp(-c p n/4^j)) (k = n^delta, delta < 1/2), so S_4 and all symmetric polynomials of degree up to n^(1/2 - delta - eps) are harmless. [Auditor note, run 216: LINEAR-MOD rederived and tested (audits/scripts/audit_writeup20_pass1.py). Two constants, MINOR: (1) the registry row R688 has exp(-c p n/(2 4^j)) with c = 4 (valid for k^2 <= n); the display here is correct with c = 2. (2) The displayed bound is a bound for the total variation distance; for a test function with values in [-1, 1] the difference of expectations is at most twice it (accepted by the author in R691 (i), not carried here). Neither affects o(1). Requirements, as in R688: p fixed and 2^j <= n^(1/2 - delta - eps).]

20.4 Integer quadratics mod 4 (R689 to R692; F352). For f = i^Q the third derivative is (-1)^(T_Q), T_Q determined by the odd graph G; 0.2284 rank_F2(A) <= arank(T_Q) <= 3 rank_F2(A) (the matching number is the wrong parameter: complete bipartite G, F352); high rank by the cubic machinery, low rank by a decomposition into degree-2 non-classical phases, which are functions of few classical linear forms at low rank. Result: every function of an integer quadratic mod 4 in the edge variables has advantage o(1). [Auditor note, run 216: both rank inequalities rederived and tested on 81 graphs (N <= 9), 0 failures; each hyperbolic piece u v^T + v u^T contributes slice rank at most 6, not 3 (run 136), and rank(A)/2 pieces give 3 rank(A) as stated. "Few classical linear forms" is at most rank(M) + 1, M = A_B + diag(c mod 2). The final statement is uniform in Q and needs p fixed, k = n^delta, delta < 1/2, as in 20.3.]

20.5 Mixed non-classical cubic phases (R693, R694). F = e(C/2 + Q/4 + L/8) has third derivative (-1)^(T_C + T_Q + T_L), T_L diagonal; the large-rank side follows as for cubics; end-to-end exact check at K_5 (R694).

20.6 What remains for degree 4: C1490. (a) Inverse theorems for U3 and U4 over F2 for bounded functions, with non-classical phases (Tao-Ziegler, low characteristic). (b) A biased non-classical polynomial of degree 3 or 4 over F2 is a function of boundedly many non-classical polynomials of lower degree. Classical bias-implies-low-rank over F2 is Kaufman-Lovett; an equidistribution theorem for high-rank non-classical polynomials is in Bhattacharyya-Fischer-Hatami-Hatami-Lovett (arXiv 1212.3849), whose main results are stated for F_p with p > 2 in the abstract; a version covering F2 was not located. [Auditor note, run 216: superseded by the later record. (a) is a cited theorem, not an open item. For (b), audit run 140 and LITERATURE.md (round 1685) record Tao-Ziegler, arXiv 1101.1469, Theorem 1.20 (GIP(s) for every prime field: a polynomial of degree <= s + 1 whose phase has U^(s+1) norm at least delta is a function of boundedly many non-classical polynomials of degree <= s); since abs(bias) <= U^(s+1) norm, this is (b). That reading is an AI web read; confirmation by a human on the published text is still pending. The sentence about the abstract of arXiv 1212.3849 (p > 2) comes from a search snippet; the auditor could not open the page in this run (fetch refused) and recalls, unverified, that the abstract says "any fixed prime p >= 2". To be checked by a human; nothing proved here depends on it.]


## 21. Degree 4: realization, integration of pieces, and the remaining decomposition (rounds 1654-1663; R695-R704) [PA]

21.1 Large-rank side (R686, R687). In every degree, |bias_p P|^(2^(D-1)) <= E_S 2^(-arank_S T), and the planted side follows by the per-K reduction and prank <= f(arank) over every finite field (Milicevic; Moshkovitz-Zhu). Audit run 135: no gap found (external theorems not opened).

21.2 Realization (R695, R696, R699). The derivative forms T_F of degree-4 phases are exactly the realizable symmetric 4-linear forms: T(x,x,y,z) symmetric in (x,y,z) and T(x,x,x,y) = T(x,x,y,y) = T(x,y,y,y), with coordinates D_abcd, C_abc, Q_ab, L_a in bijection with top monomials x_S/2^(j+1), |S| + j = 4. Audit run 137: R699 (ii) no gap found. [Auditor note, run 215: no gap found (R699 (ii), run 137). Remark: for a symmetric 4-linear form the two displayed conditions are equivalent to each other, each alone says that the entry T[abcd] depends only on the support set {a, b, c, d}, and so the second adds nothing to the first (linear algebra over all vectors at N = 3, 4, 5: solution dimension 7, 15, 30 = number of supports).]

21.3 Degree-3 integration (R698). srk(T_F) <= r forces F = e(R) times a function of O(r^2) non-classical polynomials of degree at most 2. Audit run 137: no gap found, (iii) conditional on Lampert (not opened).

21.4 A failed bypass (R701, F353). Small U4 norm does not control the planted advantage (clique indicator). Audit run 137: no gap found.

21.5 Integration of pieces (R702, R703, R704). Pair pieces: T of e((2qt+W)(2qt2+W2)/8) is REAL(S(B,B2)) (R702; audit run 137: gap repaired by the auditor); they span exactly {L = 0} and squares vanish (R703, pending audit). Linear quartic pieces: T of e(lt/16) is l^4 (R704, pending audit). The coordinate version of the remaining statement fails (F354). [Auditor note, run 215: R703 and R704 are no longer pending: no gap found (run 138). Carried ERROR in the last sentence: F354 does not refute the coordinate version. The example l^4 vanishes on (ker l)^4 and is a legal remainder of C1493b (audit run 138, accepted by the author in round 1670 and in 22.1); C1493b, C1493c and C1493d are the same statement.]

21.6 What remains: C1493c. A realizable form of partition rank r is a sum of O_r(1) pair, linear quartic and slice pieces plus a remainder on a subspace of codimension O_r(1). With C1490 (a) (Tao-Ziegler) this gives the degree-4 case of C1373. [Auditor note, run 215: by the above read C1493d for C1493c. The implication to the degree-4 case goes through C1492 and C1490 (b); its steps were audited separately (R702: gap repaired, run 137; coset step of R699 (iii): no gap found, run 206, with the caveat recorded there that the pair pieces of a partition-rank decomposition are not symmetrized, so 'pair pieces' must not be read as forms REAL(S(B, B2)) at that step). The route was superseded by the literature route of Sections 23, 24.]

| Item | Content | Audit status |
|---|---|---|
| R686, R687 | large-rank side, every degree | no gap found (run 135) |
| R698 | degree-3 integration | no gap found (run 137), Lampert not opened |
| R699 (ii) | realization rule | no gap found (run 137) |
| R699 (iii), R700, R697 (ii) | realization details, quartic checks | pending audit |
| R701, F353 | U4 bypass fails | no gap found (run 137) |
| R702 | pair integration | gap repaired by auditor (run 137) |
| R703 | span of pair pieces | pending audit |
| R704, F354 | linear quartic pieces; coordinate C1493b fails | pending audit |
| C1493c | decomposition | open |

[Auditor note, run 215, on the table above: the audit column is out of date. R703, R704: no gap found (run 138). R699 (iii), R700: no gap found (run 206, two MINOR). R697 (ii): still not audited. F354: withdrawn as a refutation (run 138). C1493c = C1493d: open.]


## 22. Degree 4 after items 108 and 109: integrable pieces, the halving map and the diagonal lemma (rounds 1661-1673; R702-R714) [PA]

22.1 Integrable pieces. Pair pieces: T of e((2qt+W)(2qt2+W2)/8) is REAL(S(B,B2)) (R702), and they span exactly {L = 0} (R703). Linear quartic pieces: T of e(lt/16) is l^4 (R704). Slice pieces: e(lt P3) has a closed-form structure tensor (R706) that vanishes on (ker l)^4 and has partition rank at most 4, independent of supp l (R707). After audit run 138, F354 is withdrawn as a refutation and the remaining decomposition statement is the single conjecture C1493d.

22.2 The halving map (R708). Phi(T)(x,y,z) = T(x,x,y,z); its kernel is the space of alternating forms (classical quartics) and Phi(T_P) = T3(2P). Hence the degree-4 step splits into a halved cubic part, controlled by the degree-3 integration lemma (R698), and a classical alternating part (C1495). [Auditor note, run 215: the two proved statements (kernel, Phi(T_P) = T3(2P)): no gap found (run 138; the identity D_x D_x P = -D_x (2P) rechecked by hand). The sentence 'Hence the degree-4 step splits ...' is a route, not a result: the halving of the defining polynomials (R708 (iii)) is a sketch by the author's own account and has never been audited, 'controlled by R698' needs C1494, and the classical statement C1495 named here is FALSE (F362, round 1679, Section 23.2; no gap found in run 140); read C1495b in its place.]

22.3 Reduction to the diagonal lemma (R709-R711). By Jensen over y, arank(Phi T) <= C arank(T) follows from the diagonal lemma C1496: Pr[B(x,z) = 0] <= (3/4)^(rank D) for symmetric bilinear B over F2 with D(x) = B(x,x). By monotonicity it suffices to treat the normal form x o z + A(x,z), where it reads |Z| <= 3^d. [Auditor note, run 215: no gap found. Here B is a symmetric bilinear MAP F2^n x F2^n -> F2^m (not a form), the A_k are alternating, d = rank D, Z = {(x, z) : x o z = A(x, z)}, and C = 1 / log2(4/3) = 2.4094. The reduction to the normal form was rederived independently in three steps (projection of the target onto im D; restriction to a complement U of ker D, where the affine terms can only lower the count because each Fourier coefficient has absolute value at most 2^(-rank); choice of bases) and each step was tested: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 13. Since C1496 holds for rank D <= 4 (22.4) and rank D_y <= N, the inequality arank(Phi T) <= C arank(T) is unconditional (computer-assisted) for N <= 4; it was confirmed there for all 32768 realizable forms. The constant cannot be lowered below log(3/4) / log(7/8) = 2.1544 (T = l^4), which is the maximum over all realizable forms at N <= 4.]

22.4 The diagonal lemma for small rank (R712-R714). Exhaustive enumeration proves C1496 for rank D <= 4; the maximizers are exactly the GL orbit of the diagonal; the second largest values are 3^d - 4 and 3^d - 12 (d = 3, 4) and one-flip perturbations at d = 5 drop by at least 36, suggesting the stability conjecture C1499. Fixed-coordinate induction (F356), explicit coordinate rules (F357) and entry-deletion compression (F358) fail. [Auditor note, run 215: no gap found (run 139 for R712, R713 (i) to (iii), two implementations of the d = 4 enumeration; run 207 for R714, R713 (iv)). MINOR wording: one-flip perturbations at d = 5 have drop 0 (the flip stays in the orbit; 22400 of 4166400 flips) or at least 36; 'drop by at least 36' is about the nonzero drops. Not mentioned here: the good-coordinate conjecture C1497 (round 1669), on which the induction of R710 was to rest, is FALSE at d = 4 (run 207: 199 of 2^24 normal forms, e.g. A = (59, 47, 31, 1)); a basis-free replacement holds at d = 4 and is untested beyond. The F358 counts were not audited.]

22.5 What remains: C1493d (equivalently: C1494 via C1496 in general, plus C1495), with C1490 (a) from the literature. [Auditor note, run 215: 'equivalently' is not established. The record (OPEN_PROBLEMS, round 1667) is the implication 'C1494 + C1495 + R698 + R708 imply C1493d', which uses the unaudited sketch R708 (iii), and C1495 is false as stated (F362); the current form is C1494 (implied by C1496 through R709 and the cited arank / prank comparison) plus C1495b. Since Section 24 the degree-4 case is obtained instead from the literature route (Tao-Ziegler Theorem 1.20), so nothing later depends on this sentence.]

| Item | Content | Audit status |
|---|---|---|
| R702 | pair integration | gap repaired by auditor (run 137) |
| R703, R704, R705 | span of pairs; linear quartics; classical slices | no gap found (run 138) |
| F354 | coordinate counterexample | withdrawn as a refutation (gap, run 138) |
| R706, R707 | slice phases, partition rank <= 4 | pending audit |
| R708 (i), (ii) | halving map | no gap found (run 138) |
| R709 (i), (ii) | reduction to C1496 | no gap found (run 138) |
| R710-R714, F356-F358 | diagonal lemma: reductions, counting form, rank <= 4, stability data | pending audit |
| C1493d, C1495, C1496 (general), C1498, C1499 | remaining statements | open |

[Auditor note, run 215, on the table above: the audit column is out of date. R706, R707: no gap found (run 139; the pair identification R706 (ii), a sketch in the source, was completed by the auditor). R710 (i) to (iv), R711 (i) (ii), R712 (i) to (iii), R713 (i) to (iii): no gap found (run 139; one MINOR on the wording of R710 (iv)). R710 (v), R711 (iii), R713 (iv), R714: no gap found (run 207). F356, F357: failure counts reproduced (runs 139, 207); F358 counts not audited. C1495: FALSE as stated (F362), replaced by C1495b; C1497 (not in the table): FALSE at d = 4 (run 207). C1493d, C1496 for rank D >= 5, C1498, C1499: open.]


## 23. Item 110: rank dominance, the classical part, and a conditional degree-4 theorem (rounds 1675-1683; R716-R723) [PA]

23.1 Rank dominance (R716-R719). The diagonal lemma C1496 follows from rank dominance C1500 (#{x : rank M_x <= t} <= sum_{j<=t} C(d,j)) by Abel summation; C1500 is exhaustive at d = 4 and proved for t <= 1 (rank-one fibres are independent); pointwise rank bounds fail (F360). C1500 matches Sauer-Shelah: the coordinate basis fails (F361) but the greedy basis built from the lowest-rank fibres gives VC(R_t) <= t in all data (C1502). [Auditor note, run 214: C1502 is FALSE. Audit run 140 found five explicit normal forms at d = 5, t = 3 in which the greedy basis fails (one with both tie orders); 'in all data' described the author's samples only. C1501 (some basis) and C1500 survive; the correction appears in this write-up only in 24.1. The t = 1 lemma (R717 (ii)) and the Abel step (R716 (i)) were rederived by hand in this run; C1500 at t = 2 is proved later (Section 35).]

23.2 The classical part (R720). The symmetric quartic shows that the classical version of C1495 is false (F362): its alternating form J4 has partition rank at most 10, but sigma_4 needs a non-classical cubic (|x|/8). The statement is reformulated as C1495b with non-classical polynomials of degree <= 3.

23.3 A conditional degree-4 theorem (R721-R723). ||e(P)||_U4^16 = bias(T_P). Under H-TZ (measurability form of the Tao-Ziegler low-characteristic theory; the correlation form is confirmed by a search snippet), every bounded function of a degree <= 4 phase in the edge variables has o(1) planted advantage at k = n^delta (R722). H-TZ in degree 4 reduces to derivative integration C1503, half of which (many derivatives are structured) follows from R698 (R723). Small-N tests cannot probe C1503 (F363). [Auditor note, run 214: H-TZ was located as Tao-Ziegler Theorem 1.20 (run 140, AI web read only; human confirmation pending), and the outline R722 is replaced by the full argument R726 to R728 of Section 24.2, where the non-classical extension of the large-rank side had to be repaired (run 141). R723 (iii) and the F363 data at N = 5, 6 were audited in run 207 (no gap found; N = 7 not audited).]

23.4 Two routes to an unconditional degree-4 case: (a) literature: confirm H-TZ or prove C1503; (b) explicit: C1502 (hence C1500, C1496, C1494) plus C1495b and C1493d. [Auditor note, run 214: route (b) as written is closed, because C1502 is false; an explicit route would need C1501 or C1500 directly (C1500 implies C1496 by R716). Route (a) is the one taken in Section 24.]

| Item | Content | Audit status |
|---|---|---|
| R716, R717 | dominance implies C1496; d = 4 exhaustive; t = 1 | no gap found (run 139) |
| R718, R719 | VC dimension; greedy basis | pending |
| R720, F362 | symmetric quartic; classical C1495 false | pending |
| R721, R722 | U4 identity; conditional degree-4 theorem | pending |
| R723, F363 | derivative step; small-N tests fail | pending |
| H-TZ, C1495b, C1500-C1503 | remaining statements | open |

[Auditor note, run 214, on the table above: the audit column is out of date. R718, R719 (t = 1): no gap found (run 140); C1502: REFUTED (run 140), not open. R720, R721 (i), R723 (i) (ii): no gap found (run 140); R721 (ii) (iii) are literature statements, not audited. R722: no verdict (outline, superseded by R726). R723 (iii), F363 at N = 5, 6: no gap found (run 207). H-TZ: located as Theorem 1.20, unopened. All registry statuses remain PENDING AUDIT.]


## 24. Item 111: the fixed-degree theorem and the limits of its architecture (rounds 1685-1693; R725-R733) [PA]

24.1 Audit run 140 refuted the greedy-basis conjecture C1502 (d = 5) and located H-TZ as Tao-Ziegler Theorem 1.20 (AI read; human confirmation pending). Audit run 141 repaired the non-classical extension of the large-rank side used below.

24.2 The fixed-degree theorem (R726-R728). For every fixed D, every bounded function of a degree-D (classical or non-classical) polynomial phase in the edge variables has o(1) planted advantage at k = n^delta, 0 < delta < 1/2: large partition rank by R686/R687 (with the auditor extension), small rank by Tao-Ziegler Theorem 1.20 and Fourier over the factor, induction on D with the base proved directly in the planted model (R728 (i)). [Auditor note, run 214: the theorem stays CONDITIONAL on Tao-Ziegler Theorem 1.20 in every degree (not opened by any audit run; the three points a human must confirm are listed in the auditor note of run 141 after milestone Section 557) and on the cited rank theorems behind R687. The base formula of R728 (i) and its bound were confirmed this run against brute force for ALL edge sets at n = 5, 6, k = 2, 3, 4, p in {e^(-2), 1/4, 0.4, 1/2}. Reading remark: at p = e^(-2), the default of Section 1, the supremum s_1 is not at a single edge (n = 6, k = 3: 0.5519 at a perfect matching, single edge 0.3459); for a matching of s edges the leading term is about s t^(s-1) (1 + t) Pr[e in E(K)] with t = 1 - 2p, largest near s = 1/ln(1/t) = 3.2, in agreement with the factor C(k,2) + m of the bound; at n = 5, k = 2 the maximum 0.2760 is also at a 3-set).]

24.3 Limits (R729, R730, F366). The induction loses 2^((D-1) K_D) per level and is intrinsically constant-degree; removing the a^D loss of R686 (none at p = 1/2, about q^D for q < 1) does not change this. [Auditor note, run 214: R730 had NO verdict in run 141; it was audited in this run. (a) All DIAG and BLOCK entries of milestone 557.1 and both recursion tables (R729 with the corrected entry 999, and 557.2) were reproduced by new code; the DIAG and BLOCK exponents have closed forms, c_DIAG = log(1 - q 2^(-(D-1))) / log(1 - 2^(-(D-1))) and c_BLOCK = log(1 - q^D (1 - b_D)) / log b_D with b_D = 1 - 2 prod_(i=1..D) (1 - 2^(-i)) (the symmetrized block form is the determinant of the D x D matrix of the arguments), independent of the number of coordinates. (b) 'about q^D' is proved in one direction only: since b^t <= 1 - t (1 - b) for 0 <= t <= 1, c_BLOCK <= q^D for every D and q, so no inequality E_S bias(T on S^D) <= bias(T)^c valid for all D-linear forms can have c > q^D (for large D and small q^D, c_BLOCK is about 0.67 q^D). That an exponent of order q^D is also SUFFICIENT for every T is supported only by the six random forms of 557.1 and is not proved. (c) 'intrinsically constant-degree' is the reading of F366 with a structure bound K_D that grows; with the unrealistic K_D = 1 the admissible degree is about (log2 n)^(1/2) (2, 9, 31, 99, 999 for log2 n = 10, 100, 10^3, 10^4, 10^6), which is not constant but far below n^(c delta).]

24.4 Single-step routes (R731-R733, F367). k-clique existence needs nearly full GF(2) degree at n <= 6; the exact Fourier identity for the planted difference gives a degree-free bound useful only below the information-theoretic threshold; small adversarial data suggest a degree-aware single-step bound (C1508). [Auditor note, run 214: R731 reproduced by new code (degrees 6 of 6, 9 of 10, 15 of 15, 9 of 10, 13 of 15 with 11, 155, 4563, 15, 425 monomials; in addition n = 6, k = 5: 14 of 15, 21 monomials). R732: identity and the chain |difference| <= W(F) <= 2^(C(k,2)/2) (C(k,2)/C(n,2))^(1/2) rederived and tested for arbitrary 1-bounded F (random sign functions, random real functions, the clique indicator, the sign of the likelihood difference) at n = 5, 6, p = 1/2; the bound is below 1 exactly up to k about 2 (log2 n)^(1/2). The identity and the bound are for p = 1/2 only; 'difference' is twice the adv of Section 1. For C1508 see Section 25: audit run 142 refuted its strong form (square waves), and run 207 showed that the 'best advantages' of R733 at D = 2, 3 are not maxima.]

| Item | Content | Audit status |
|---|---|---|
| R725, F365 | polynomial-method criterion | pending |
| R726 | degree-4 case written out | pending (large-rank interface repaired by auditor, run 141) |
| R727, R728 | uniform degrees, every fixed degree | audited run 141 (interface gap repaired; minor points) |
| R729, R730, F366 | architecture limit, a^D loss | audited run 141 (one table entry corrected) |
| R731-R733, F367 | clique degrees, Fourier identity, adversarial data | pending |
| Tao-Ziegler Theorem 1.20 | cited | located by AI read, human confirmation pending |
| C1508 | degree-aware single-step bound | open |

[Auditor note, run 214, on the table above: the audit column is out of date in three rows. R725: audited in run 141, no gap found. R730: no verdict in run 141 (the entry 'audited run 141' is inaccurate for it); audited in run 214, no gap found, see the note in 24.3. R731, R732: audited in run 142, no gap found, and again in run 214; R733: table first audited in run 207 (MINOR: the listed values are not maxima). All registry statuses remain PENDING AUDIT.]


## 25. Item 112: the degree-aware single step after audit run 142 (rounds 1695-1703; R735-R743) [PA]

25.1 Consolidation (R735). The fixed-degree theorem is written out in proofs/FIXED_DEGREE_PLANTED_CLAUDE.md. Audit run 142: no gap found in the assembly; the missing citation E5 (arank <= prank and monotonicity of analytic rank, Lovett 2019) was added in round 1701, together with the definition of T_P and the order of restriction in L2.

25.2 Correction (audit run 142, F371). The square wave 1[(w + c) mod 2D >= D] of an edge count has GF(2) degree <= D and planted advantage about 0.6 D rho; the D^(1/2) growth of C1508b and the readings of R736 and R737 are withdrawn. C1508c: the single-step constant c_D is of order D; c_2 = 3/2 exactly at first order (auditor lemma). The use of the single step (c_D = o(n^(2 - 2 delta))) is unaffected.

[Auditor note, run 213 (2026-12-14, second AI audit): ERROR as written (dropped hypothesis; MINOR in effect): the square wave 1[(w + c) mod 2D >= D] has GF(2) degree <= D only when D is a power of 2 (the hypothesis of the auditor note of run 142; then the function is bit log2(D) of w + c). For other D it is false: for D = 3, 5, 6 the degree equals the number m of variables for m = 2D, 12, 20, 40, 64 (audits/scripts/audit_writeup25_26_pass1_misc.py, part (1)). Nothing downstream is affected: the class of degree <= D is monotone in D, so c_D >= about 0.3 D for every D through the largest power of 2 below D. 'c_2 = 3/2 exactly at first order': confirmed by brute force over ALL quadratics on N <= 7 variables (max abs(W_1) = max L_(1,1) = 3/2; by the coset form also for N = 8), and proved in one line from the Dickson form: the spectrum of (-1)^q is flat of modulus 2^(-r) on an affine space of dimension 2r, which contains at most 2r + 1 unit vectors, and (2r + 1) 2^(-r) <= 3/2. So L_(1,1) <= 3/2 for every F2-quadratic, which is sharper than the cited 1 + 2^(1/2) of 25.4.]

25.3 Structure of the planted difference (R738, R739, R743). Planted - null = E_K Delta_K with Delta_K = E[F | E(K) present] - E F; per clique the deviation can be 1, so rho comes from averaging (juntas: Adv <= 2 abs(J) rho). Level by level: the first-order part is the coin-problem term -rho sum_e hat F(e); the second-order part is at most M_2 L_(1,2) with M_2 = C(n-3,k-3)/C(n,k) for k >= 3 (adjacent pairs dominate); the full level sum with the known growth bounds diverges (F368).

[Auditor note, run 213 (2026-12-14, second AI audit): no gap found; identity, level-1 term and M_2 rederived, and the level split tested exactly at n = 6, k = 3, 4 for random functions (same script, part (2)). All of 25.3, 25.4 is at p = 1/2 (R732), not at the p = e^(-2) of Section 1; the write-up does not say so. 'Adv <= 2 abs(J) rho' is for the unnormalized difference E_planted F - E_null F of a function with values in [-1, 1]; with adv of Section 1 it is abs(J) rho. ERROR carried (corrected by the author in 26.1, not here): 'the full level sum ... diverges': the sum is finite (at most 2^(C(k,2)) terms per clique, and the planted difference is at most 2); it is the BOUND obtained from the growth estimates that exceeds 1.]

25.4 The first-order constant (R740 to R742). Degree 1: E_K abs(Delta_K) <= rho exactly. Searches and exhaustive symmetric tables: max ratio 1.5 (D = 2, 3), 2.51 (D = 4), 4.83 (D = 8), always attained by square waves with Adv = E_K abs(Delta_K). Cited: symmetric degree-d polynomials have L_(1,1) <= Pr[p = 1] O(d) (Blasiok et al.), so the first-order constant is Theta(D) for this class; degree 2: L_(1,1) <= 1 + 2^(1/2) (Becker et al.); general degree: only 2^(3D) (CHHL).

[Auditor note, run 213 (2026-12-14, second AI audit): ERROR carried (literature status; corrected in 26.1): 'general degree: only 2^(3D) (CHHL)' is false, L_(1,1) <= 4d is quoted as a theorem of CHLT 2019 in arXiv 2107.10797, Section 1.2 ('the work [CHLT19] proved that L_{1,1}(Poly_{n,d}) <= 4d'; read on the web in this run; the CHLT paper itself could again not be opened). The table below is superseded accordingly: C1508c has the upper bound 4 D, C1511 is closed. MINOR: 'always attained by square waves' includes MAJ3 = 1[w mod 4 >= 2] on three edges at D = 2, 3. R738 to R743: second AI audit run 143: no gap found in the tables and identities (not PROVEN: same model family as the author).]

| Item | Content | Audit status |
|---|---|---|
| R735 | fixed-degree theorem, consolidated | audited run 142 (no gap; E5 added) |
| R736, R737 | thresholds on matchings and overlaps | numbers reproduced run 142; reading withdrawn (F371) |
| R738 | level decomposition, first-order term | pending |
| R739 to R743 | restriction form, averaged influence, square waves, first-order constant, level split | pending |
| C1508c | c_D of order D | lower bound about 0.6 D; upper bound open |
| C1509, C1511, C1512 | high levels; level-1 and level-2 growth O(d), O(d^2) | open |


## 26. Item 113: level structure of the planted difference and the extreme cases of rank dominance (rounds 1704-1713; R744-R753) [PA]

26.1 Corrections from audit run 143 (F373). The level-1 bound L_(1,1)(p) <= 4d for every degree-d F2-polynomial is a published theorem (Chattopadhyay, Hatami, Lovett, Tal, ITCS 2019); C1511 is closed and the first-order constant of the planted single step is Theta(D) for all polynomials (about 0.6 D from square waves, at most 4 D). R738: the bound on the level sum exceeds 1 (the sum itself is finite). Auditor lemma: L_(1,2) <= 21/8 for all F2-quadratics, with equality for e_2 + e_1 on 7 variables.

[Auditor note, run 213 (2026-12-14, second AI audit): no gap found. The auditor lemma L_(1,2) <= 21/8 is now also confirmed exhaustively: brute-force Walsh transform of all 2^28 quadratics on 7 variables (max 336/128 = 21/8) and the coset count for all 2^28 alternating matrices on 8 variables (max 21/8, at rank 6; rank 8 gives at most 28/16) (audits/scripts/audit_writeup25_26_pass1_quad.c). This was the open item of run 143. Citation: 'Conjecture 6' (26 table) is the numbering of arXiv 2107.10797, which attributes it to CHLT; the hypothesis 'L_(1,l) <= (c D)^l' of 26.2 is Conjecture 7 of arXiv 2107.10797 (stated there as O(d)^k, a generalization made by Blasiok et al., not a conjecture of CHLT).]

26.2 Fourier levels (R744 to R747, F372, F374). Symmetric level-2 weight about 0.5 to 0.66 D^2 (square waves); exhaustive data for all polynomials of degree <= 3 on N <= 5 variables; read-once compositions beat symmetric functions at D = 3 but grow sublinearly (composition lemma R746). Clique probabilities M_l are exact; under the CHLT-type hypothesis L_(1,l) <= (c D)^l only edge sets spanning at most about 2 log(n/k)/log(c D) vertices are controlled, and the full level sum fails by up to 10^142 even then (F374): the high levels must be handled inside each clique block.

[Auditor note, run 213 (2026-12-14, second AI audit): no gap found; three MINOR wordings. (a) 'about 0.5 to 0.66 D^2': the data are 0.66, 0.58 and at least 0.46 D^2 at D = 2, 4, 8 (the last at the cap N = 63). (b) 'read-once compositions ... grow sublinearly' is shown only for compositions of MAJ3 (chains below 2, ternary trees D^0.585); the exhaustive data are N <= 5 for D = 3 and N <= 6 for D = 2. (c) 'the full level sum fails by up to 10^142': what fails is the bound, not the sum, and 10^142 is the smallest of the three recorded values (D = 1, n = 10^6, k = 32; 10^440.7 at D = 4; 10^17878.6 at k = 251); all three recomputed (part (4) of the script). Controlled range with c = 4, n = 10^6, k = 32, summing the worst level per vertex count: v <= 13, 8, 4, 2 for D = 1, 2, 4, 16 (the registry has 5 at D = 4 with the per-term criterion, see run 144).]

26.3 Vertex decomposition (R748 to R750). planted - null = sum over U of Psi(U) Pr[U subset K], with Psi the vertex Moebius inverse of the clique-conditioning deviation. For spread polynomials abs(Psi(U)) follows 2^(-(C(n,2) - C(u,2))/2); for functions of the edge count of a matching, a star, a clique or a complete bipartite graph Psi is an explicit finite difference, and the vertex levels beyond the first order are o(rho) (proved for matchings with m = o(n/k), numerically below 1e-2 rho for the other shapes).

[Auditor note, run 213 (2026-12-14, second AI audit): no gap found. The decomposition was rederived (sum over U subset K of Psi(U) = phi(K) by Moebius inversion; it holds for every p and every real F) and tested exactly at n = 6, k = 3, 4 on random functions; the closed forms for a matching, a star, a clique and K_(2,3) were tested exactly against brute force with code written from this text (0 mismatches); the tail bound for matchings was rederived (abs(Delta^j phi(0)) <= 2^(j+1), C(m,j) P_(2j) <= (m k^2/n^2)^j/j!, tail <= 2 x^2 e^x, o(rho) iff m = o(n/k); at m about n/k the bound exceeds rho). MINOR: 'abs(Psi(U)) follows 2^(-(C(n,2) - C(u,2))/2)' is a heuristic read off from random polynomials at n = 7 only (agreement within a factor 2), not a proved statement; 'numerically below 1e-2 rho' is for square waves at n = 10^4, k = 16.]

26.4 Rank dominance (R751 to R753). Adversarial search finds no violation of C1500 or C1496 up to d = 7. Proved: t = 1 (rank-one fibres are biorthogonal, at most d of them) and t = d - 1 (the number of invertible fibres is odd by the swap involution on the zero set).

[Auditor note, run 213 (2026-12-14, second AI audit): no gap found; both proofs rederived by hand in this run (rank one: M_x = x v_x^T with v_x . x = 1, symmetry forces v_x . y = 0, hence independence; t = d - 1: abs(Z) = I mod 2 and the swap fixes only (0,0)). Later status: C1500 at t = 2 for every normal form is R835 (Section 35); the table rows 'pending' are superseded: R746 to R750, R752, R753: second AI audit: no gap found (runs 144, 208); R751: data reproduced (run 157). None of this is the independent human review required for PROVEN.]

| Item | Content | Audit status |
|---|---|---|
| R738 to R745 | levels, restriction form, square waves, first-order constant, exhaustive data | audited run 143 (tables reproduced; F373 literature correction; minor wording) |
| R746 | read-once composition lemma | pending |
| R747, F374 | clique probabilities, limit of level-wise bounds | pending |
| R748 to R750 | vertex Moebius decomposition, matchings, stars, cliques, K_(a,b) | pending |
| R751 to R753 | rank dominance: search, t = 1, t = d - 1 | pending |
| C1512 | L_(1,2) = O(d^2) (CHLT Conjecture 6) | open |
| C1513, C1514 | high clique and vertex levels | open (supported for edge-count functions) |
| C1500, C1496 | rank dominance, diagonal lemma | open for 2 <= t <= d - 2, d >= 5 |


## 27. Item 114: polynomial-method rank dominance, vertex blocks beyond matchings, and the second order (rounds 1714-1723; R754-R763) [PA]

27.1 Rank dominance (R752 to R757; recalled from item 113: t = 1 by biorthogonality, t = d - 1 by the swap involution, no congruence beyond parity R754). Any function z -> h(M_x z) has degree <= rank M_x, so an independent choice of one such function per low-rank fibre gives C1500 at t (R755). Uniform choices fail at t >= 2 (F375), but the Rado condition for an independent transversal holds on all relevant forms at d = 3, 4 (R756) and on adversarial forms at d = 5, 6 (R757); the span form C1516b is the target.

[Auditor, run 212 (second AI audit): (a) 'on all relevant forms at d = 3, 4': per R756 the case d = 4, t = 3 was run on every 7th form only. The missing forms are covered by the later witness result R778 (an invertible modified evaluation matrix is an independent transversal), recomputed exhaustively in this run: all 2^24 forms at d = 4, t = 3. (b) Degree lemma rederived; recalled statements re-tested on 512 + 14100 forms (N_1 <= d + 1, the number of x with M_x invertible is odd, rank dominance at every t; residues of abs(Z) mod 4 at d = 3: 224 and 288 as in R754): no violation. (c) The d = 5, 6 rows of R757 are hill-climbing data, not re-run.]

27.2 Vertex blocks beyond single counts (R758 to R760). Multi-count functions on disjoint matchings and a star plus a disjoint matching have closed-form vertex blocks (mixed finite differences) and negligible tails; sparse quadratics satisfy tail <= P_3 2^r (spectral norm), with a conjectured M^2 P_3 (C1517).

[Auditor, run 212: restatement agrees with R758 to R760 (audited in run 145, no gap found; not rederived in run 212). Not carried from run 145: C1517 is no longer only conjectured in the range M <= n/(8k), where auditor lemma J (note A5 after Section 590 of the milestone file) gives tail <= 256 M^2 (k/n)^3 for every function of the same edges; lemma J is an AI auditor's lemma and has not been read by a human. C1517 for larger M is open.]

27.3 Second order (R761 to R763). The second-order planted term involves level-2 coefficients; the absolute level-2 growth is the CHLT conjecture (open beyond degree 2, tied to PRGs for F2-polynomials), but the planted terms need only signed sums, which are coin-problem derivatives bounded by D (level 1) and 2 floor(D/2)^2 (level 2) by V. Markov. Summing the n star contributions loses a factor k (F376); the remaining question is cancellation across vertices (C1518).

[Auditor, run 212: the sentence 'bounded by D (level 1) and 2 floor(D/2)^2 (level 2) by V. Markov' is FALSE and is withdrawn by the author's correction paragraph of round 1741, which stands after the table of Section 28 (F385). Two additions. (a) The sentence 'summing the n star contributions loses a factor k (F376)' rests on the same bound and is withdrawn as well (R782 (i)); the correction paragraph does not say so. (b) New exhaustive data (audits/scripts/audit_writeup27_pass1_levels.c, all functions of F2-degree <= D on m variables): the level-2 bound fails at D = 2 already (signed W_2 = 5/2 > 2 for f = e_2 on 5 variables; the author's check in R781 had m <= 4 and showed the failure at D = 1 only); the level-1 statement abs(W_1) <= D has no counterexample for m <= 6 at D <= 2 and m <= 5 at D = 3 (maxima 1, 3/2, 7/4), but it is not proved; the proved bound is the absolute one, L_(1,1) <= 4 D (CHLT 2019, a theorem; run 143).]

| Item | Content | Audit status |
|---|---|---|
| R754 | no congruence beyond parity | pending |
| R755, F375 | polynomial-method criterion, uniform choices fail | pending |
| R756, R757 | Rado tests d = 3, 4 exhaustive; d = 5, 6 adversarial | pending |
| R758, R759 | multi-count on matchings; star plus matching | pending |
| R760 | sparse quadratics, spectral-norm tail bound | pending |
| R761 | CHLT level-2 status, small-N data | pending |
| R762, F376, R763 | signed V. Markov bounds, exact constant | pending |
| C1516b, C1517, C1518 | span form of dominance; sparse tail; vertex cancellation | open |


## 28. Item 115: second order, extremal families and rank dominance at t = 2 (rounds 1724-1733; R764-R773) [PA]

28.1 Second order (R764, R765, F377). The second-order planted term equals E_K W_2(E(K)), the average over cliques of signed level-2 coin derivatives, each bounded by 2 floor(D/2)^2 without a factor rho. Adversarial polynomials at n = 6, 7 keep it below 0.2 rho D, but not through cancellation across K (F377); the open statement is C1518b (small signed level-2 mass inside one clique).

[Auditor, run 212 (second AI audit): 'keep it below 0.2 rho D' is FALSE as a statement about the maxima: a longer climb gives at least 0.3021 rho D at n = 6, k = 4, D = 2 (note B3 of run 146 in Section 593 of proofs/MILESTONE_B_FILTERS_CLAUDE.md; the author's hill-climbing maxima were not converged). That correction is not carried here. The identity and F377 stand. Not re-run in run 212.]

28.2 Extremal families (R766). For square waves of a matching or star count, the exact planted difference is Adv = 0.597 D rho (plus-minus one units) up to D = 64 at n = 10^6, equal to its first-order term to at least 4.8 digits.

[Auditor, run 212: per R766 the D = 64 value is computed for the matching family only (k = 32, 251); the star rows and k = 501 stop at D = 32. 'At least 4.8 digits' is the star family (full/first >= 1 - 1.7e-5); the matching rows agree to 10 digits (confirmed by an exact independent computation in run 208). Not re-run in run 212.]

28.3 Rank dominance at t = 2 (R767 to R773). Functions of M_x z have degree <= rank M_x. Lower bound 1 + L + Q (row spaces and wedges; R767); the dichotomy "wedges independent or row spaces fill F2^d" is false from d = 5 (F379); capacity lemma: fibres with row space in V form a subspace of dimension <= dim V (R770), but capacity alone admits all lines (F380); image-intersection lemma: trivially meeting images force B(x,y) = 0 (R771). Witness argument: with f_x(z) = [M_x z = x] the evaluation matrix on R_2 is unitriangular when the arc graph x -> y iff B(x,y) = x is acyclic (R772); cyclic forms exist (F381) and are repaired at d <= 4 by shifting at most two targets within im M_x (R773), which proves C1500 at t = 2 for d <= 4 by an explicit argument.

[Auditor, run 212: (a) the lower bound 1 + L + Q is an equality, dim span{h(M_x z) : x in R_2} = 1 + L + Q (lemma B2 of run 146; confirmed again on 1490 random forms at d = 3 to 6). (b) Degree lemma, capacity lemma, image-intersection lemma and the unitriangular argument rederived by hand; no gap found. In the arc graph the point 0 has arcs to every point and none into it, so it is first in every topological order. (c) All exhaustive numbers behind this paragraph recomputed by a new program written from this text (audits/scripts/audit_writeup28_29_pass1_wit.c): d = 3: 56 cyclic forms, N singular in exactly these; d = 4: 55440 and exactly these, no opposite arcs; all repaired with one (52080) or two (3360) modified witnesses, none needing three; max N_2 = 11 = 1 + 4 + 6 at d = 4.]

| Item | Content | Audit status |
|---|---|---|
| R764, R765, F377 | mixture identity, adversarial second-order data | pending |
| R766 | extremal families to D = 64 | pending |
| R767 to R769, F379 | 1 + L + Q bound, dichotomy refuted | pending |
| R770, R771, F380 | capacity lemma, image-intersection lemma, insufficiency of capacity | pending |
| R772, F381, R773 | arc graph, acyclic case, modified witnesses | pending |
| C1518b, C1521 | clique second-order mass; witness form of C1500 at t = 2 | open |


Correction (round 1741, F385): in Section 27.3 the signed bounds by D and 2 floor(D/2)^2 are withdrawn; the coin polynomial has eps-degree equal to the real degree of F, not the F2-degree. The second order depends on the open level-2 growth question.


Correction (round 1742, F385): in Section 28.1 the statement that each W_2(E(K)) is bounded by 2 floor(D/2)^2 is withdrawn; only the identity second order = E_K W_2(E(K)) and the data stand. The witness method of Section 28.3 is unaffected (it uses F2-degrees of Boolean functions of M_x z, confirmed in R782).


## 29. Item 116: witness repairs, per-clique second order, and the F385 correction (rounds 1734-1743; R774-R783) [PA]

29.1 Witness method (R774 to R779, R783). Cyclic arc graphs on R_2 have shortest cycles of length 3 or 4; a single repair, when it exists, retargets one rank-2 fibre on a shortest cycle to 0 (kernel indicator) or to its predecessor (R775, R776), while global kernel-indicator rules fail (F383) and two kernel indicators never repair the two-repair forms (R783). With at most two modified witnesses the evaluation matrix becomes invertible in every tested form: t = 2 at d <= 4 (all forms) and d = 5; t = 3 at d = 4 (all forms), d = 5, 6; t = 4 at d = 5 (R778, R779). This is the witness statement C1522, which implies rank dominance C1500 and the diagonal lemma C1496.

[Auditor, run 212: three sentences of 29.1 describe d <= 4 and the hill-climbed samples correctly but are FALSE as general statements; the corrections D3, D4 (run 147) and E3 (run 148), recorded after Sections 607 and 614 of the milestone file, are not carried here. (1) 'Shortest cycles of length 3 or 4': the form C_L (d = L, B(e_i, e_(i+1)) = e_i cyclically, other mixed values 0) has shortest cycle L (recomputed for L = 3 to 8); on R_3 the lengths 5, 6, 7 occur already at d = 4. (2) 'Two kernel indicators never repair the two-repair forms': true for the 3360 forms at d = 4, t = 2 (recomputed: 0), false at d = 6: C_3 + C_3 has corank 2 and exactly 9 pairs of kernel indicators repair it (recomputed); also false at d = 4, t = 3 (47040 of 87360 two-repair forms). (3) 'At most two modified witnesses': one modified witness changes one row, so corank N are needed, and C_3 + C_3 + C_3 (d = 9) has corank 3 (recomputed). C1522 as recorded in OPEN_PROBLEMS.md (round 1738) asks only for SOME choice of c_x and is not contradicted; 'This is the witness statement C1522' must be read without 'at most two'. At t = 2 the question is settled by Section 35.1 (corank-many modifications by the predecessor rule). (4) 'Retargets ... to 0 or to its predecessor' means: whenever a single repair exists, one of this kind exists (recomputed at d = 3, 4: 56 of 56 and 52080 of 52080 for each target); other single repairs exist (target x + p in 40320 forms at d = 4), none at a rank-1 fibre. (5) Exhaustive rows recomputed (audits/scripts/audit_writeup28_29_pass1_wit.c): t = 3, d = 4: N singular in 3233712 forms, 3146352 repaired with one and 87360 with two modified witnesses, none needing three. The d = 5, 6 rows are hill-climbing data and were not re-run.]

29.2 Second order (R780 to R782). Inside one clique the signed level-2 mass is not controlled by the level-1 mass (F384). The V. Markov bounds of R762 were based on identifying the F2-degree with the real degree of the coin polynomial and are withdrawn (F385); a sweep (R782) lists every dependent statement; the witness method is unaffected (the degree lemma of R755 is about F2-degrees of Boolean functions of M_x z and was confirmed on 6.1e8 checks).

[Auditor, run 212: restatement agrees with R780 to R782. Recomputed exactly on one triangle (all 256 functions of three edge variables): real degree 3 already at F2-degree 1; max abs(W_2) = 1 at F2-degree 1 and 3/2 at degree 2, 3, the latter with zero level-1 mass (F384, F385). '6.1e8 checks' = 613566976 + 32768 (R782), not re-run; the degree lemma was re-tested on 488062 new cases (all x and all targets, random forms at d = 3 to 6).]

| Item | Content | Audit status |
|---|---|---|
| R774 to R779, R783 | witness repairs, t = 2, 3, 4 data, kernel symmetry | pending |
| F382, F383 | rejected repair rules | pending |
| R780, F384 | per-clique second order | pending |
| R781, F385, R782 | correction of R762, R763, R764; consistency sweep | pending |
| C1521, C1522 | selection rule; witness form of C1500 | open |

## 30. Item 117: the left kernel of the witness matrix and the sparse second order (rounds 1744-1753; R784-R793) [PA]

30.1 Two-repair forms and the pairing lemma (R784 to R786). At d = 4 the 3360 forms needing two modified witnesses all have exactly two node-disjoint directed 3-cycles in the arc graph on R_2, and every repairing pair modifies one fibre on each cycle (R784); the same holds for all 291 two-repair forms found at d = 5 (R785). The repairing target types obey a mod-3 rule, explained by the following lemma.

Lemma (R786 (i), proved). Let N be an n x n matrix over a field with corank r and right kernel basis k_1, ..., k_r, and let N' replace rows i_1, ..., i_r by N_(i_a) + delta_a. Then N' is invertible iff the n - r unmodified rows are independent and W = (delta_a . k_b) is invertible. Proof: N' k_b vanishes on unmodified rows and equals delta_a . k_b on row i_a, so a singular W yields a kernel vector of N'; if W is invertible and a combination with coefficients c of the modified rows lies in the span of the unmodified rows, pairing with the k_b gives c W = 0, hence c = 0, and independence of the unmodified rows gives full rank. For r = 2 over F2 the condition is that the two pairing vectors are distinct nonzero elements of F2^2, a cyclic group of order 3; this is the mod-3 rule. [Auditor, run 211: MINOR wording: F2^2 is not cyclic; the condition is 'two distinct nonzero vectors of F2^2', and the cyclic group of order 3 is F4^* after identifying F2^2 with F4 (as in the status table below). The 'only if' direction also uses the trivial fact that N' is singular when the unmodified rows are dependent. The lemma was tested on 58,403 random cases over F2 (n <= 9, corank 1 to 9), no mismatch. E3 of run 148 is not carried here: the mod-3 rule as a rule on target TYPES is data at d = 4, 5 and is false at d = 6 (sum of two 3-cycle forms); the lemma is not affected.]

30.2 Cycles and the left kernel (R787 to R791). On a directed 3-cycle x -> y -> z -> x the three points are independent and each fibre has rank 2 with images span(x, z), span(x, y), span(y, z) (R787 (i), proved). The rows of a 3-cycle need not sum to zero (F387: 20160 of 53760 cycles at d = 4). The left kernel is instead described by pendant trees: from a shortest cycle C, select level by level the nodes w that have a unique parent p (on C or selected at the previous level), no arc back, and w + p outside R_2; then v_C = 1_C + 1_T(C). Data: v_C lies in the left kernel and these vectors span it at d = 4 (exhaustive), on three d = 5 hill-climbing samples and on three d = 6 lift samples (R791); depth one suffices through d = 5, depth two is needed at d = 6 (F388). This is C1525t. [Auditor, run 211: the d = 4 numbers were recomputed with a program written from Section 33 alone: 58,800 directed cycles over all 2^24 forms (53,760 of length 3, 5040 of length 4), 20,160 3-cycles with pendants (the F387 count), no exception to the tree identity. 'Depth one suffices through d = 5' is data: no tree of depth 2 among 6,534,153 planted 3-cycles at d = 5 in this run, no proof. The tree rule of this paragraph is the first version; the definition that the theorem uses is 33.2. Depth 3 and 4 occur at d = 7, 8.]

30.3 Sparse and dense second order (R792, R793). Exact Walsh transforms at n = 6, 7 give abs(Q2) <= D^2 M_adj for the averaged second-order planted term, D the F2-degree, with equality for the character of two adjacent edges (D = 1); dense low-degree polynomials, symmetric polynomials and square waves stay at ratio at most 0.625. [Auditor, run 211: remark Y2 of run 156 is not carried: 0.625 is the maximum over the tested families at n = 6, 7 only. A symmetric function of degree 2 on a star with 7 edges (n >= 8) has ratio 21/32 = 0.656 (recomputed in this run with the formula of 31.6; 5/8 at 5 edges). C1518d is not violated.] This is C1518d.

30.4 Status. Proved: the pairing lemma R786 (i) and the 3-cycle lemma R787 (i). Observed only: C1523 (one modification per disjoint shortest cycle), C1525t (pendant trees span the left kernel), C1518d. Together, a proof of C1525t plus the pairing lemma would give rank dominance C1500 at t = 2 by an explicit choice of witnesses; C1518d would give the averaged second-order bound with constant 1. Neither is proved.

| Item | Content | Audit status |
|---|---|---|
| R784, R785, F386 | two-repair forms; C1523; strong form false | pending |
| R786 | pairing lemma (proof) and the F4^* rule | pending |
| R787, F387 | 3-cycle lemma; row-sum identity false | pending |
| R788 to R791, F388 | pendant description, pendant rule, pendant trees | pending |
| R792, R793 | sparse and dense second-order data | pending |
| C1523, C1525t, C1518d | open conjectures | open |

## 31. Item 118: the left kernel of 3-cycles, inheritance, and the second order at larger n (rounds 1754-1763; R794-R803) [PA]

31.1 Setting and multiplication table. B is a symmetric bilinear map on F2^d with B(v, v) = v; M_x z = B(x, z); R_2 = {x : rank M_x <= 2}; N = ([M_x y = x])_(x, y in R_2); arc x -> y iff y != x and B(x, y) = x. On a directed 3-cycle x -> y -> z -> x the relations B(x, y) = x, B(y, z) = y, B(z, x) = z and idempotence give the table
B(x, .) : x -> x, y -> x, z -> z;  B(y, .) : x -> x, y -> y, z -> y;  B(z, .) : x -> z, y -> y, z -> z,
and x, y, z are independent with im M_x = span(x, z), im M_y = span(x, y), im M_z = span(y, z) (R787).

31.2 Row-sum lemma (R795). No w in R_2 receives arcs from all of x, y, z (the determinant a_x a_y a_z + b_x b_y b_z of B(w, x), B(w, y), B(w, z) would be 1, but they lie in im M_w of dimension <= 2); nodes with an arc from C have no arc back (an arc back forces w into span(C), whose non-cycle points receive no arc from C); hence the rows of C sum to 1_P(C), P(C) the pendants. [Auditor, run 211: the determinant argument excludes three arcs from C into w; two arcs are not excluded by it and need not be, since a node with two arcs from C contributes 0 to the row sum and is not a pendant. In the auditor samples two arcs from a cycle into a node never occur (859 3-cycles, audits/scripts/audit_writeup32_pass1_dsum.py). 'Non-cycle points' means nonzero points of span(C) off C.]

31.3 Pendants and the walk (R796, R797). For a pendant u at c: im M_u = span(u, c), B(u, pred c) = 0, B(u, succ c) in {0, c}; u + c in R_2 implies u + c is a pendant at pred(c); u + c + pred(c) has rank >= 3; a case check over u + span(C) shows each coset of pendants is a segment of length 1 or 2 with exactly one selected element (u + c(u) not in R_2).

31.4 Exact depth-1 formula (R798) and level 2 (R799). (1_C + 1_S) N = 1_Z_odd(C), where Z_odd(C) consists of the points annihilated by B(., C) hit an odd number of times by S; Z_odd(C) equals the set of level-2 candidates, each hit by exactly one s with im M_w = span(w, s). In all data (R799, R800) every level-2 candidate is selected and (1_C + 1_S + 1_Z_odd(C)) N = 0, but the rank-3 witnesses needed to prove this lie outside the tree. [Auditor, run 211: 'B(w, C) = 0 and im M_w = span(w, s)' for level-2 nodes: no exception on 57871 nodes of level >= 2 (cycles of length 3, 4, 5; parent in place of s at deeper levels). The sentence '(1_C + 1_S + 1_Z_odd(C)) N = 0 in all data' is specific to the samples of R799, R800: trees of depth 3 and 4 on 3-cycles exist (R817 at d = 7; 2420 of depth 3 and 119 of depth 4 in the planted samples of this run at d = 7, 8), and there the sum is 1_Z(3), not 0. The selection of every level-2 candidate is no longer data only: it is R815 (Section 33).]

31.5 Inheritance and direct sums (R801, R803). Singularity is not inherited from coordinate cores (F389: 20988 native singular forms at d = 4), but corank is unchanged by adding an idempotent coordinate (R803: block-triangular form and the invertible t = 1 matrix of R752). [Auditor, run 211: R803 confirmed on 2712 forms of dimension 3, 4, 5 (corank 0, 1, 2), audits/scripts/audit_writeup31_pass1.py; it is the case d2 = 1 of R810 (32.4).]

31.6 Second order (R802). For symmetric f(x) = g(abs(x)), all level-2 coefficients equal c2 = 2^-N sum_m (-1)^g(m) [C(N-2, m) - 2 C(N-2, m-1) + C(N-2, m-2)]; the ratio abs(Q2)/(D^2 M_adj) is at most 0.35 for n = 6 to 40 on the tested symmetric families, decreasing with n, while sparse adjacent-pair characters attain 1. [Auditor, run 211: the formula for c2 was rederived (split the weight-m points by the two coordinates of the pair) and agrees with brute force on 1040 cases, N <= 10. The numbers 0.35 and 1 are not rerun here (Table 630.2 was reproduced in run 156).]

31.7 Status. Proved: R795 to R799 (3-cycle left-kernel vectors through depth 1 and the structure of level 2), R803. Open: depth-2 closure C1527, the spanning statement of C1525t, 4- and 5-cycles, and C1518d in general.

| Item | Content | Audit status |
|---|---|---|
| R794 | pendant trees on 4-, 5-cycles and corank-2 forms (data) | pending |
| R795 to R799 | row-sum, pendant, walk, depth-1, level-2 lemmas (proofs) | pending |
| R800 | depth-2 closure data | pending |
| R801, F389 | inheritance refuted | pending |
| R802 | Krawtchouk formula and C1518d data | pending |
| R803 | direct-sum lemma | pending |
| C1525t, C1527, C1518d | open | open |

## 32. Item 119: cycles of the arc graph, disjointness, direct sums and symmetric second order (rounds 1764-1773; R804-R813) [PA]

32.1 Row sums for all short cycles (R805, R806, R807, R813). For a directed cycle v_1 -> ... -> v_L -> v_1 on R_2, im M_(v_i) = span(v_i, v_(i-1)) (two independent image vectors and rank <= 2), so span(C) is closed under B (R807). If the points are independent and L >= 4, non-neighbour products vanish, and for w = sum over I of v_i with abs(I) >= 2 one has B(w, v_j) = ([j in I] + [j+1 in I]) v_j + [j-1 in I] v_(j-1), which yields three independent image vectors; hence R_2 meets span(C) only in C, every node receives at most one arc from C, no node with an arc from C has an arc back, and the rows of C sum to the indicator of the pendants (R806; L = 4 by hand in R805). Independence holds for L = 3, 4 by hand (R787, R805) and for L <= 8 by solving the linear conditions over all canonical configurations (R813). [Auditor, run 211: the restriction L >= 4 in 'R_2 meets span(C) only in C' is necessary, and 'only in C' means C together with 0. For L = 3 the span of a cycle usually contains further points of R_2 (845 of 859 3-cycles in the sample of audits/scripts/audit_writeup32_pass1_dsum.py); the other three consequences (at most one arc from C into a node, no arc back, no arc from C into span(C) off C) held for all 1364 cycles of length 3, 4, 5 of that sample, for L = 3 by R795.]

32.2 Corank bounds (R808). If the arc graph is acyclic on U then N_U is unitriangular, so corank N <= tau, the feedback vertex number; kernel vectors of the proved types give corank N >= nu when cycles are disjoint. In all data nu = tau = corank.

32.3 Disjointness (R809, R812). Nonzero in-neighbours u, u2 of a node satisfy u2 = u + v; the span of two cycles is closed under B; the resulting linear conditions are inconsistent for every sharing pattern of cycle pairs of lengths (3,3), (3,4), (4,4), (3,5), so such cycles never share a node.

32.4 Direct sums (R810). corank N(B1 + B2) = corank N1 + corank N2 and the cycles of a sum are those of the summands; the sum of a 3-cycle form and a 4-cycle form shows that cycle lengths need not be uniform (F390). [Auditor, run 211: confirmed independently on 14,900 direct sums of dimensions 3 + 3 up to 5 + 5 (summand coranks 0, 1, 2): corank additive and the list of directed cycles of length <= 8 equal to the union of the lists of the summands, no exception. The corank does not depend on whether the point 0 is counted in R_2 (R810 counts it, with N[0, .] = 1).]

32.5 Symmetric second order (R811). For symmetric f of F2-degree D, Lucas periodicity (period P <= 2D) gives abs(c2) <= sqrt(P) cos(pi/P)^(N-2), and abs(Q2) <= D^2 M_adj whenever C(n,2) >= 2 + (8 D^2/pi^2) ln(n^3 (k+4)). [Auditor, run 211: MINOR, hypotheses of R811 dropped here: D >= 1, n >= 6, 3 <= k <= n, and N = C(n,2) in the exponent of the first bound. Steps (2) and (4) of R811 rederived by hand in this run; step (3) rests on R802 (i) (run 156).]

32.6 Status. Proved: the row-sum lemma for all cycles of length <= 8, corank <= tau, disjointness for short cycle pairs, the direct-sum formula, and C1518d for symmetric f in the stated range. Open: kernel vectors for deep pendant trees (C1527) and for pendants of longer cycles, disjointness of longer cycle pairs, a uniform independence proof, and C1518d in general.

| Item | Content | Audit status |
|---|---|---|
| R804 to R807, R813 | cycle structure and row sums | pending |
| R808 | corank <= tau | pending |
| R809, R812 | disjointness of short cycles | pending |
| R810, F390 | direct sums; uniformity false | pending |
| R811 | symmetric C1518d theorem | pending |

## 33. Item 120: the pendant-tree theorem for directed cycles of length 3 to 8 (rounds 1774-1783; R814-R823) [PA]

33.1 Setting. B is a symmetric bilinear map F2^d x F2^d -> F2^d in normal form (B(v, v) = v); M_x z = B(x, z); R_2 = {x : rank M_x <= 2}; N is the 0/1 matrix on R_2 with N[x, y] = [M_x y = x]; the arc graph has an arc x -> y iff y != x and B(x, y) = x. [Auditor, run 211: 'point' in 33.2 means a nonzero point of R_2 (a pendant must index a column of N). Counting 0 in R_2 or not changes neither the theorem nor the left kernel: column 0 of N is the unit vector of 0.] A directed cycle C = c_0 -> c_1 -> ... -> c_(L-1) -> c_0 lies on R_2; im M_(c_j) = span(c_j, c_(j-1)).

33.2 Definitions.
- Pendant of C: a point u outside C with exactly one arc from C (from its attachment c) and no arc to C. Its products with C are B(u, c) = c, B(u, pred(c)) = 0, B(u, c2) = 0 off c and succ(c), and B(u, succ(c)) = beta_u c with beta_u in {0, 1} (R796, R821 (a)).
- Selection: a pendant u is selected if u + c lies outside R_2; S is the set of selected pendants.
- Levels: T0 = C and T1 = S; E(k) = T0 + ... + T(k-1).
- Candidates L(k) (k >= 2): points outside E(k) with no arc to or from C, no arc to E(k), no arc from T1 to T(k-2), and exactly one arc from T(k-1), whose source is the parent.
- T(k): the candidates whose sum with their parent lies outside R_2.
- Z(k): the points outside E(k) annihilated by T0 to T(k-2) and hit an odd number of times by T(k-1).

33.3 Theorem (R818 to R822). For every directed cycle C with 3 <= L <= 8 and every k >= 1,
(1_C + 1_S + 1_T2 + ... + 1_Tk) N = 1_Z(k+1).
Moreover, Z(k) = L(k) = T(k), and the tree nodes are linearly independent, so the depth is at most d - L. [Auditor, run 211: MINOR: 'Z(k) = L(k) = T(k)' is meant for k >= 2 (L(k) is defined only there). At k = 1 it fails in general: Z(1) is the set P(C) of all pendants and T1 = S is smaller whenever a coset holds two pendants, which is the case for every pendant coset of the 2471 3-cycles with pendants found among 2 million random forms at d = 4.] When Z(k+1) is empty, the tree vector 1_C + 1_S + ... + 1_Tk lies in the left kernel of N.

33.4 Proof outline.
1. Cycle facts. The points of C are independent (R787, R805, R807, R813). Non-adjacent products vanish. No arc goes from C into span(C) off C (R795 (b); R806 for L >= 4). The rows of C sum to 1_P(C), the indicator of the pendants (R795, R805, R806).
2. Cosets of pendants (R797; R821 (b); R822 (a)). Two pendants of one coset u + span(C) differ by one walk step u -> u + c_u. [Auditor, run 211: the step starts at the UNSELECTED pendant u (attachment c_u) and ends at the selected one; the two pendants have different attachments, and the reverse step from the selected pendant leaves R_2 by the definition of selection. Example at d = 4, products (01, 02, 03, 12, 13, 23) = (2, 10, 6, 7, 7, 1) as bit masks, cycle 2 -> 14 -> 7: pendants 13 (attached to 2, unselected) and 15 = 13 + 2 (attached to 7, selected).] A coset holds one or two pendants. Exactly one of them is selected; the step that shows this is a rank-3 argument on u + c_0 + c_(L-1).
3. Depth 1 (R798; R822 (b), (c)). The row of a selected pendant s is zero on C and, on s + span(C), equals the indicator of its pendant coset. This needs a finite check on the cycle multiplication table for L <= 8. All other ones of the row lie at points annihilated by C. Summing gives F(1).
4. Independence of C + S (R820 (a) repaired in R821 (c)). Compare components of B(u, c_j) for a sum u of selected pendants lying in span(C). Single pendants are excluded directly, pairs by step 2, and minimal sets of three or more because B(s, s0) lies in span(C).
5. (N_k) from independence (R819 (i), repaired at k = 2 in R821 (d)). A point v of Z(k) inside span(E(k)) has exactly one in-neighbour p in T(k-1) (R809), so im M_v = span(v, p). A coefficient count with a parity rule at level k - 2 leaves one configuration for k >= 3, v = p + q with q a sibling of p. That v is hit twice, so it is not in Z(k). At k = 2, beta allows one more configuration, v = p + q + c_1, and it forces q + c_1 into R_2.
6. Independence within a level (R819 (ii), R820 (b)). Pairs are handled by symmetry of B together with a rank argument that forces w + p into R_2. Minimal sets of three or more members are handled linearly.
7. Induction step (R818). Given F(k-1) and independence:
   - Z(k) = T(k), via selection (R815 at k = 2);
   - the row of w in T(k) vanishes on span(E(k)) and has its only one on w + span(E(k)) at w itself;
   - every other one of that row is at a point annihilated by E(k).
   The diagonal ones cancel 1_Z(k), and what remains is 1_Z(k+1).

33.5 Correction (F392). R819 (i) and R820 (a) first treated beta_u as 0. The planted families had imposed beta = 0, so the data could not detect this. In the new data, beta = 1 occurs for about a third of the selected pendants. Both proofs were repaired in R821. Lesson: plant only the conditions that the cited lemmas give.

33.6 Data.

| Check | Scope | Result |
|---|---|---|
| F(k), (I_k), (N_k), Z = L = T | d = 7 family, all 8192 members (R818) | no exception |
| same | planted trees, beta free, L = 3, 4, 5, d = 7 and 8, depth up to 4 (R821) | no exception |
| depth-1 rows and cosets | d = 4, all 2^24 forms; d = 5 hill climbing; planted (R822) | no exception |
| dependent configurations | 48 + 4293 planted linear systems (R820) | all inconsistent |
| spanning of the left kernel by tree vectors of all cycles of length 3 to 6 | d = 4 all forms (55440 singular), d = 5 hill climbing (6000), direct sums 3+4, 4+4 (6000, corank up to 4), planted depth up to 4 (1540) (R823) | spanned in every singular form |

33.7 Open problems.
1. C1525e: the tree vectors of all cycles span the left kernel of N in every tested form (R823); a proof is open (it would follow from corank N = number of cycles, i.e. tau = nu with disjoint cycles, together with independence of the tree vectors).
2. Cycles longer than 8. Independence (R813) and the finite step of 33.4 (3) are known only for L <= 8.
3. C1532 for (5,5) and longer cycle pairs.
4. Proofs of R796, R806 and R809 in the presence of beta: R796 states beta and is consistent with this outline; R806 and R809 have not been re-read since F392.

| Item | Content | Audit status |
|---|---|---|
| R814 | disjointness (4,5) | pending |
| R815, R816 | depth 2 | pending |
| R817 | depth 3 at d = 7 | pending |
| R818 to R822 | pendant-tree theorem | pending |
| F391, F392 | span closure false; beta gap | pending |
| R823 | spanning data | pending |

## 34. Item 121: the complete t = 2 left-kernel theorem and the repair criterion (rounds 1785-1793; R824-R833) [PA]

34.1 Theorem (R831; ingredients R806, R807, R809, R818 to R830). Let B be any normal form over F2, R_2 = {x : rank M_x <= 2}, N[x, y] = [M_x y = x] on R_2, with the arc graph x -> y iff y != x and B(x, y) = x. Then:
(i) the points of every directed cycle are linearly independent;
(ii) distinct directed cycles are node-disjoint;
(iii) for every directed cycle the pendant-tree vector lies in the left kernel of N (Section 33);
(iv) corank N = nu = tau = the number of directed cycles, and the pendant-tree vectors form a basis of the left kernel.

34.2 Proof outline.
1. In-neighbour lemma (R826 (a)). On an independent cycle of length at least 4, a second nonzero in-neighbour u of a node v must be u = q + v (R809), where q is the predecessor of v. Then u lies in span(C), and R806 says R_2 meets span(C) only in C. So u is a cycle node, which is impossible. [Auditor, run 210: R806 (iii) gives R_2 meet span(C) = C together with 0 (the point 0 has rank 0 and is an in-neighbour of every node); since u is nonzero the step is unaffected. R806 (iii) is used in the form repaired in run 150 (K1).]
2. Disjointness (R826 (b)). Two distinct cycles sharing a node have a shared node whose two predecessors differ. That contradicts step 1, or R809 (e) for two 3-cycles.
3. Private cycle nodes (R825). A node of one cycle never lies in the tree of another cycle. At the lowest level where it would, R809 forces its sum with its parent into R_2, so it would not be selected. Hence the tree vectors are independent. Combined with corank <= tau (R808), this gives corank = nu = tau.
4. Chord lemma (R829). A dependent cycle whose shorter cycles are all independent has no chord.
5. Window lemma (R830, R831). Take a minimal dependent window p_0..p_m and its predecessor q.
   - If q lies outside the span of the window, the products at k = m - 1 and k = m - 2 give a contradiction. This is proved for m >= 4 and checked exhaustively for m = 2, 3.
   - If q lies inside the span, the equations E_k force the single pattern p_m = p_0 + p_(m-1), q = p_0 + p_(m-2). This is proved for m >= 5 and checked exhaustively for m <= 8.
   - Rotation: the same pattern then holds at the next window, and the two together force c_(a+m-1) = c_a. Contradiction.
   - Hence every cycle is independent.
6. Repair criterion (R832). Change one row per cycle, at a cycle node x_C, by delta_C. The new matrix N' is invertible iff the nu x nu matrix W = (delta_C . rho_j) is invertible, where rho is a basis of the right kernel of N.

34.3 Data.

| Statement | Data | Result |
|---|---|---|
| corank = nu = tau | d = 4 all 2^24 forms; d = 5; d = 6 lifts; direct sums up to corank 4 | equal in every form (R824) |
| disjoint cycles, private nodes | the same data | no exception (R825) |
| unique in-neighbour, no chords | the same data plus planted L = 4 to 6 | no exception (R826, R829) |
| no dependent windows | m = 2 to 8, every relation and predecessor | only the single pattern survives (R830) |
| E_k classification | m = 5 to 11 | unique solution (R831) |
| repair criterion | 1.46 million choices | agrees with direct invertibility (R832) |

34.4 Open problems.
1. C1540: one-per-cycle choices with W invertible always exist (they do in all data). Together with R832, this gives C1521 and C1523 at t = 2.
2. The right kernel of N (R833 gives data).
3. The analogue of the whole theorem for t >= 3.
4. Hand proofs for the small windows m = 2, 3, 4.

| Item | Content | Audit status |
|---|---|---|
| R824 to R826 | nu = tau, disjointness, in-neighbours | pending |
| R827 to R831 | independence of all cycles | pending |
| R832 | repair criterion | pending |
| R833 | right-kernel data | pending |

## 35. Item 122: C1500 at t = 2 for every normal form; the t = 3 witness problem (rounds 1795-1803; R835-R843) [PA]

35.1 Repair theorem at t = 2 (R835). For every normal form, the evaluation matrix on R_2 becomes invertible when the following is done for each directed cycle: choose any node x on the cycle and replace its row [M_x y = x] by [M_x y = pred(x)]. This is the shift c = x + pred(x), which lies in im M_x. The proof has three steps.
- No cycle node lies in the span of another cycle. For cycles of length at least 4 this follows from R806. For 3-cycles the products on the span are forced, and the only candidates x + y, x + z, y + z would form a dependent 3-cycle.
- The local right-kernel vectors z_C form a basis of the right kernel. For L >= 4, z_C = 1_C + eps 1_0. For L = 3 there are 8 finite patterns, all checked.
- The pairing matrix of the rule is the identity, so the repair criterion R832 applies.

35.2 C1500 at t = 2 (R836). By R773 and R755, an invertible evaluation matrix of the functions [M_x y = x + c_x] (each of degree <= 2) bounds |R_2| by 1 + d + C(d, 2). So rank dominance holds at t = 2 for every normal form.

35.3 The situation at t = 3. F394: the t = 2 structure fails.
- corank N_3 differs from nu in both directions.
- Cycles overlap.
- The predecessor rule fails in 379392 forms at d = 4.

Even so, the witness form holds with the minimal number of modifications (R837): every singular N_3 at d <= 4, and every one in the d = 5 sample, is repaired by exactly corank N_3 modified witnesses. [Auditor, run 210: this is the sample of R837 only. It is false for d = 5 in general: F396 (35.4) and 115 further corank-1 forms found in 6 million random d = 5 forms need corank + 1 modifications; see the auditor revision of run 210 at the end of this file.]

35.4 Reduction of the t = 3 repair problem.
- The k-row lemma (R838): modifying k rows repairs a corank-k matrix iff the left kernel restricted to those rows is invertible and the row changes pair invertibly with the right kernel.
- In corank 1, a support fibre x works iff the pushforward of the right-kernel support S under y -> M_x y has an odd value (R839).
- Such a value is certified by a linear test when M_x s != 0, where s = sum of S (R840, R841).
- It is certified by a quadratic test when M_x Q M_x^T != 0, where Q = sum over S of y y^T (R842). [Auditor, run 210, carried from run 155 (X1): at t <= 3 the quadratic test is exact, a support fibre works iff M_x Q M_x^T != 0, so C1545 and C1546 are the same statement.]
- At d = 4, and in all d = 5 samples except one form, some support fibre passes one of these tests (C1546). The exceptional d = 5 form needs two modifications although its corank is 1 (F396), so C1544 and C1545 are false as stated. The witness form C1543 still holds there. [Auditor, run 210: 'except one form' describes the author's hill-climbing samples; in random sparse d = 5 forms about 7 in 10,000 corank-1 forms are of this type, all repaired by two modifications.]
- The normal-form axiom is essential: without B(v, v) = v the statement fails (F395).

35.5 Data.

| Statement | Data | Result |
|---|---|---|
| predecessor rule at t = 2 | d = 4 all forms, d = 5, direct sums | invertible in all 307123 combinations |
| corank-many repairs at t = 3 | d = 4 all forms, d = 5 | all 3233712 + 1500 singular forms |
| k-row lemma | 234010560 single modifications at d = 4 | prediction exact |
| C1545, C1546 | d = 4 all corank-1 forms; d = 5 samples (R843) | true at d = 4; one counterexample at d = 5 (F396) |

35.6 Open problems.
1. The correct replacement for C1544 and C1545 after F396: a bound on the number of modifications, e.g. corank + 1, or the witness form C1543 itself.
2. Corank >= 2 at t = 3, where the full pairing matrix is needed.
3. C1544 for all t.
4. Audits of the chain R806 to R842.

| Item | Content | Audit status |
|---|---|---|
| R835, R836 | t = 2 repair theorem, C1500 at t = 2 | pending |
| R837 to R842 | t = 3 data and lemmas | pending |
| F394, F395 | negative results | pending |


## Auditor revision (2026-12-11, second AI audit, run 160: Sections 7 to 9)

Scope: Sections 7, 8 and 9 (lines 149 to 219 at blob 84ca8d1ea1), read completely and compared, statement by statement, with their sources in proofs/MILESTONE_B_FILTERS_CLAUDE.md (Sections 395 to 398, 400 to 408) including the auditor notes of runs 119 to 121 there. Sections 10 to 12 are not audited in this pass. Six annotations '[Auditor note, run 160: ...]' inserted; no original text was changed or deleted. Auditor: a Claude session of the same model family as the author, not an independent human review.

Findings.
1. 9.2 XOR-AMPLIFY (second clause) and the chain of 9.3: GAP as printed, already found in the source in run 121 and not applied here although the header of this file says that auditor notes are applied. Repaired statement (complete, no amplification): write psi(S1) = E_h (1 - q'^2/2)^(rank M_h[T,T]/2), so Psi = E psi(S1) and 0 <= psi <= 1. If Psi(P) >= eta then P_(S1)(psi(S1) >= eta/2) >= eta/2. For such S1 and r = ceil(2 ln(4/eta)/ln(1/(1 - q'^2/2))) (about 162.3 ln(4/eta) at q_1 = q_2 = p) one has psi(S1) <= P_h(rank M_h[T,T] <= r) + eta/4, hence P_h(rank M_h[T,T] <= r) >= eta/4 with h uniform on S1 and T the complement of S1. This is the hypothesis of C1430 (source 410.3), which replaces C1429 in the chain. Verdict: second AI audit: gap repaired; the chain remains conditional on the open conjecture C1430.
2. 7.2, planted form: the directions are uniform subsets of S', not of S. MINOR (annotated).
3. 7.4: missing hypotheses p <= 1/2, t <= r of RANDOM-RANK; the crossover sentence 'from n - k = 560' holds only if gamma is chosen for each n - k (then from 534); with gamma = 0.01 TRI-QUAD is better for every n - k >= 621 only. MINOR (annotated).
4. 8.3 MM-WITNESS: 'random cubics have none' is true only above size (3 log2 N)^(1/4). MINOR (annotated).
5. 7.5, row 's-clique parity': the corrected form of C1420 (run 120) is: null functional <= exp(-c_s n^2), planted functional <= exp(-c_s (n - k)^2); 'numerically exp(-Theta(n^2))' rests on 5 to 20 samples for n >= 50. Reading note, no annotation in the table.
6. 7.1, 7.3, 8.1, 8.2, the rest of 8.3 and 9.1: second AI audit: no gap found as restatements of audited sources (constants 0.923893, 295, 585, 0.000499, 2.77e-5, 3718, c_s = (ln 2/6)(p/2)^(s-2), 2.693, 0.98775, p/2 agree with the sources and their notes).

Tests: audits/scripts/audit_writeup_lowdeg_s7_s9.py (C1 phi(3), phi(4), phi(5) by enumeration and the two thresholds; C2 TRI-QUAD constants and crossover; C3 COUPLING-D exactly, null and planted, on 20 random polynomials; C4 BIASED-SZ exhaustively in 3 bits; C5 RANDOM-RANK-MASKED exactly on 12 masks; C6 SPLIT-PIVOT constants; 1 s). Not checked again: the proofs of R578 to R585 (audited in runs 120, 121 in the source), ROW-ESCAPE and KS-GROW beyond the comparison of statements.

## Auditor revision (2026-12-11, second AI audit, run 162: Sections 10 to 12)

Scope: Sections 10, 11 and 12 (lines 230 to 287 at blob c0dbbdf975), read completely and compared, statement by statement, with their sources in proofs/MILESTONE_B_FILTERS_CLAUDE.md (Sections 410 to 438, read completely, including the auditor notes of runs 121 to 125). The proofs of the sources were not redone, except the short checks listed under Tests. Sections 13 onward of this file are not audited in this pass. Sixteen annotations '[Auditor note, run 162: ...]' inserted; no original text was changed or deleted. Auditor: a Claude session of the same model family as the author, not an independent human review.

Findings.
1. 10.4, 'Each form, with LOW-R3, PIVOT-BIAS (planted) and LOCAL, gives the cubic case of C1373': GAP, second AI audit: OPEN GAP as stated (new in this pass). The three inheritance statements control the null bias only. With r3(P_K) >= r3(P) - 2 C(k,2) they give the planted half for r3(P) > R + 2 C(k,2), and LOW-R3 covers r3(P) = O(log n); the middle regime R < r3(P) <= R + 2 C(k,2) is not covered by the quoted tools (the planted PIVOT-BIAS loses 2^(Theta(k^2)) against a functional that the inheritance statements do not bound). The author's Remark in source 395.4 identifies exactly this regime as the planted content of C1417; Section 10.4 drops it. Correct reading: null side of the cubic case, plus the cubic case outside the middle regime.
2. 11.4, 'C1441 ... implies the cubic case of C1373': second AI audit: OPEN GAP as stated; found in the source in runs 123 and 124 and not carried into this file. Corrected conjectures: (II') and C1441' (deleted coordinate sets).
3. 10.4 quotes C1436, which is false as stated (run 122); the corrected form is C1436'. 'Equivalent forms' is not proved.
4. 10.3 PIVOT-BIAS: the author's amendment of source 420.1 (factor 2^(-s), average over a subspace V) is not carried; as displayed the bound is proved only without pivot-pivot quadratic terms. 'Rank-weight cubics are settled' holds in the repaired form of run 122 (pivot subset with no two pivots in a common monomial, rate exp(-q^3 min(gamma, 1) |A'|/4)). MINOR (annotated).
5. 12.3 and 12.4: precise conditioning, 'live' = 'ad in S' in EXP-MOMENT, quantifiers of C1449 / C1451; 12.5: rate restriction of the code cubic; 11 preamble: N = C(n,2). MINOR (annotated).
6. 10.1, 10.2, 11.1, 11.2, 11.3, 11.5, 12.1, 12.2, 12.6: second AI audit: no gap found as restatements of audited sources.

Tests: audits/scripts/audit_writeup_lowdeg_s10_s12.py (E1 constants 0.00889, 0.97854, 31.95, 0.7902; E2 comparison of direction functionals, exact, 120 cases; E3 WEIGHT-AVERAGE on all 67 subspaces of F2^4; E4 EXP-MOMENT identity for the CYCLE-FLAT matrix, m = 2, exact; E5 hub example; E6 dead blocks; E7 the identity behind r3(P_K) >= r3(P) - 2 C(k,2); E8 arithmetic of CODEGREE-INDUCED, TRACE-CUBIC, CODE-CUBIC; under 1 s). Not checked again: the proofs of R588 to R616 (audited in runs 121 to 125 in the source); the quoted theorems (U^3 inverse, Kaufman-Lovett, Bogolyubov, Gilbert-Varshamov).

## Auditor revision (2026-12-13, second AI audit, run 210: Sections 34 and 35)

Scope: Sections 34 and 35 (lines 798 to 887 at blob 2719f7484e) read completely and compared with the registry rows R806, R842 to R844, Sections 666 to 672 of proofs/MILESTONE_B_FILTERS_CLAUDE.md and the auditor revisions of runs 153, 154, 155 as recorded in audits/STATUS.md (rows 26c-42-r153, r153b, r154, r154b, r155). Sections 653 to 665 of the milestone file were NOT reread in this run. Four bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 33 are not covered.

Findings.
1. 34.1, 34.2 steps 1 to 6, 35.1, 35.2: second AI audit: no gap found as restatements of sources audited in runs 150 to 154. MINOR: 34.2 step 1 should read 'R_2 meets span(C) only in C and 0'. The window lemma (step 5) is stated here with 'checked exhaustively for m <= 8' and 'proved for m >= 5', which agrees with what run 153 reproduced; two points of that run are not carried and do not change the conclusion: the rotation step needs a globally minimal window (U2), and for m >= 5 the third case is empty, not 'the same pattern' (U3). The hand proofs for m = 2, 3, 4 (34.4 item 4) and R809 (e) remain computer-assisted.
2. The corrections of run 154 to R833 (gap in (b) repaired, false identification of the local matrix in (a)) are not needed here: Section 34 quotes R833 only as data (34.4 item 2), and 35.1 uses the vectors z_C, not the kernel of the restricted form. This answers the question left in checklist row 26c-42-r154.
3. 35.3 last sentence and 35.5 row 'corank-many repairs at t = 3': correct for the sample of R837, but as general statements at d = 5 they are contradicted by F396 (35.4) and by new data of this run (annotated). 35.4: X1 of run 155 carried (annotated). 35.6 item 1: the bound corank + 1 (C1547) is supported by the new data (corank 1, 2, 3; 194,444 singular forms searched, none needs more than corank + 1, and only corank-1 forms need corank + 1).
4. The audit status tables of 34.4 and 35.6 say 'pending'. Since then: R824 to R832, R835 to R842: second AI audit: no gap found (runs 153 to 155, with the notes T1 to T7, U2, U3, W1, X1, X3, X4); R833: second AI audit: gap repaired (run 154); F396 confirmed (run 155). None of this is the independent human review required for PROVEN.

Tests (new in this run, independent of the author programs): audits/scripts/audit_writeup34_35_pass1_t2.c. Random normal forms at d = 4, 5, 6 with several coefficient densities (8.4 million forms, 17,238 directed cycles of length 3, 4, 5) and a planted family with a directed cycle of length L = 3 to 6 (2.28 million forms). In every form: each nontrivial strongly connected component of the arc graph is a simple cycle (34.1 (ii)), its points are independent ((i)), corank N = number of cycles ((iv), first part), pred(x) lies in im M_x and the predecessor rule gives an invertible matrix for every tested choice of nodes (35.1; 9.36 million rule choices), z_C = 1_C + eps 1_0 lies in the right kernel for L >= 4 (380,051 cycles), and |R_2| <= 1 + d + C(d,2) (35.2; the bound is attained at d = 4, 5, 6). No violation. Not tested: the pendant-tree basis of the left kernel ((iii) and the second part of (iv); tested for 3-cycles in run 209), cycles of length >= 7, d >= 7.
Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 4). No status changed. Not PROVEN: AI audit of the same family as the author.

## Auditor revision (2026-12-13, second AI audit, run 211: Sections 32 and 33)

Scope: Sections 32 and 33 (lines 720 to 797 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 5) read completely and compared with the registry rows R810, R811 and the verdicts of runs 150 to 153, 156, 209 in audits/STATUS.md. The milestone Sections 632 to 652 were NOT reread in this run (read in run 209). Six bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 31 are still not audited as write-up text (row 26c-43c).

Findings.
1. 33.3 (pendant-tree theorem), tested as stated: second AI audit: no gap found. A new program written from the definitions of 33.1 and 33.2 alone (no author or earlier auditor code) checks, for every directed cycle of length 3 to 8 of each form: independence of C; 1_C N = 1_P; the products of 33.2; the coset statement of 33.4 (2); the identity (1_C + 1_S + ... + 1_Tk) N = 1_Z(k+1) for every k until the tree stops; Z(k) = L(k) = T(k) for k >= 2; independence of all tree nodes; the row statements of 33.4 (3) and (7). No failure on 1,725,126 cycles (7 million random forms at d = 4, 5, 6 and 1.7 million planted forms at d = 6, 7, 8 with L = 3 to 7; L = 8 not tested, the program stops at d = 8), including 14,820 trees of depth 2 on 4- and 5-cycles and 470 of depth 3 on 4-cycles, which no earlier run had (follow-up of rows 26c-42-r153, r209b), and 572 trees of depth 3 and 35 of depth 4 on 3-cycles (the step k = 4 was checked by hand only until now). Negative control (selection rule reversed): the identity fails on every cycle with a selected pendant.
2. MINOR (33.3): 'Z(k) = L(k) = T(k)' needs k >= 2 (annotated). MINOR (33.1, 33.2): 'point' means nonzero point of R_2 (annotated). 33.4 (2): direction of the walk step made explicit (annotated).
3. Carried corrections: 33.4 (4) states independence for sums of SELECTED pendants, which is the corrected form of R820 (a) (run 152); F392 is carried in 33.5 and 33.7 item 4. Not carried, conclusion unchanged: the circularity repaired by auditor lemma P1 in R820 (c) (run 152) is invisible at the level of 33.4 (7); K1 (R806 (iii), run 150) likewise. 33.7 item 4 is outdated in one respect: R806 and R809 were re-read after F392 in runs 150, 151, 209 (no gap beyond K1).
4. 32.1 to 32.4: second AI audit: no gap found as restatements; 32.2 and the in-neighbour statement of 32.3 rederived by hand (three lines each); 32.4 confirmed on 14,900 direct sums (annotated). 32.1: the restriction to L >= 4 is necessary (annotated). 32.5: MINOR, hypotheses dropped (annotated); steps (2), (4) of R811 rederived.
5. The audit status tables of 32.6 and 33.7 say 'pending'. Since then: R804 to R823: second AI audit: no gap found, except R806 (iii) and R820 (c): second AI audit: gap repaired (runs 150, 152); see rows 26c-42-r150b to r153, r156, r209, r209b. None of this is the independent human review required for PROVEN.

Tests: audits/scripts/audit_writeup33_pass1_tree.c, audits/scripts/audit_writeup32_pass1_dsum.py. Details and outputs: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 5). No status changed. Not PROVEN: AI audit of the same family as the author.

## Auditor revision (2026-12-13, second AI audit, run 211, second unit: Section 31)

Scope: Section 31 (lines 692 to 719 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 6) read completely and compared with the registry rows R798, R799, R801 (read completely) and the verdicts of runs 149, 150, 156 in audits/STATUS.md. Milestone Sections 622 to 631 NOT reread. Four bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 30 are still not audited as write-up text.

Findings.
1. 31.1 to 31.6: second AI audit: no gap found as restatements. Rederived by hand: the multiplication table and independence of 31.1; both steps of 31.2; the formula of 31.6. No MINOR beyond the notes.
2. 31.3 and 31.4, tested on new samples: im M_u = span(u, c), 'u + c + pred(c) has rank >= 3', 'u + c in R_2 implies u + c is a pendant at pred(c)': no exception on 787907 pendants (cycles of length 3 to 5); level statements: see the note in 31.4. The closure sentence of 31.4 is sample-specific (annotated).
3. Carried corrections: G2 (false data sentence of R795, run 149) and H1, H2 (missing lines of R798, run 150) concern text that the write-up does not repeat. The audit status table of 31.7 says 'pending'; since then R794 to R803: second AI audit: no gap found (runs 149, 150, 156, 209). None of this is the independent human review required for PROVEN.

Tests: audits/scripts/audit_writeup33_pass1_tree.c (checks X, Y added), audits/scripts/audit_writeup31_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 6). No status changed. Not PROVEN: AI audit of the same family as the author.

## Auditor revision (2026-12-13, second AI audit, run 211, third unit: Section 30)

Scope: Section 30 (lines 671 to 691 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 7) read completely and compared with the verdicts of runs 148, 149, 156 in audits/STATUS.md and with Sections 620, 630 (tables only) of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Milestone Sections 608 to 621 were NOT reread. Three bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 29 are still not audited as write-up text.

Findings.
1. Pairing lemma (R786 (i)): second AI audit: no gap found; proof rederived and tested. MINOR wording ('cyclic group'); E3 of run 148 not carried (annotated).
2. 30.2: no gap found as restatement; d = 4 numbers recomputed exhaustively by an independent program (annotated).
3. 30.3: the bound 0.625 is specific to n = 6, 7 (Y2 of run 156 not carried; annotated). No violation of C1518d.
4. The audit status table says 'pending'; since then R784 to R793: second AI audit: no gap found in the proofs R786 (i), R787 (i) (runs 148, 149), data reproduced at d = 4 (runs 148, 149, 156), with E3 and Y2 as above. None of this is the independent human review required for PROVEN.

Tests: audits/scripts/audit_writeup30_pass1.py; audits/scripts/audit_writeup33_pass1_tree.c in the new exhaustive mode 2. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 7). No status changed. Not PROVEN: AI audit of the same family as the author.

## Auditor revision (2026-12-13, second AI audit, run 212: Sections 28 and 29)

Scope: Sections 28 and 29 (lines 633 to 670 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 8), including the two correction paragraphs between them, read completely and compared with the registry rows R755, R764 to R767, R770 to R776, R778 to R783 (read completely), the entry C1522 of OPEN_PROBLEMS.md, and the auditor notes B2, B3, D1 to D4, E3 of runs 146 to 148 in proofs/MILESTONE_B_FILTERS_CLAUDE.md. The milestone Sections 592 to 611 themselves were NOT reread. Five bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 27 are still not audited as write-up text.

Findings.
1. ERROR (carried, not new; in summary sentences, no proof affected): 29.1 states three facts of d <= 4 as general: shortest cycles of length 3 or 4 (false from d = 5), two kernel indicators never repair (false at d = 6), at most two modified witnesses (false at d = 9). 28.1: 'below 0.2 rho D' is false (0.3021). All four were found in runs 146 to 148 and annotated in the milestone file; the write-up did not carry them. Annotated here.
2. Proved statements quoted in 28.3 and 29.1 (degree lemma R755 (i), span bound R767, capacity lemma R770, image-intersection lemma R771 (ii), acyclic case R772 (i), predecessor in the image R776 (i), kernel symmetry R783 (i)): second AI audit: no gap found; each rederived by hand in this run. The conclusion 'C1500 at t = 2 for d <= 4 by an explicit argument' follows from the exhaustive repair count, which was recomputed.
3. MINOR: 28.2 (which family reaches D = 64); 28.3 (the lower bound is an equality); 29.1 ('retargets' means 'a repair of this kind exists').
4. The audit status tables say 'pending'. Since then R764 to R783: second AI audit: no gap found in the proofs (runs 146 to 148, 158, 208), with the corrections B3, D3, D4, E3 above and R762 (i), part of R764 withdrawn by the author (F385). None of this is the independent human review required for PROVEN.

Tests (new, independent of author programs): audits/scripts/audit_writeup28_29_pass1_wit.c (exhaustive over all normal forms at d = 3, 4 for t = 2 and t = 3), audits/scripts/audit_writeup28_29_pass1_span.py (lemmas on 1490 random forms, the forms C_L and their direct sums, triangle check of 29.2). Details and outputs: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 8). No status changed. Not PROVEN: AI audit of the same family as the author.

## Auditor revision (2026-12-13, second AI audit, run 212, second unit: Section 27)

Scope: Section 27 (lines 613 to 632 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 9) read completely and compared with the registry rows R754 to R763 (read completely), the auditor notes A1 to A5 of run 145 and the verdicts of runs 143 to 145, 157, 208 in audits/STATUS.md. Milestone Sections 582 to 591 were NOT reread. Three bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 26 are still not audited as write-up text.

Findings.
1. 27.3: ERROR (known; withdrawn by the author in round 1741): the V. Markov bounds. The correction paragraph is not adjacent to 27.3 and omits F376; annotated. New data: the level-2 bound is false at D = 2 (5/2 > 2), the level-1 bound abs(W_1) <= D survives an exhaustive search on up to 6 variables.
2. 27.1: second AI audit: no gap found as restatement; MINOR ('all relevant forms' at d = 4, t = 3 was a 1/7 sample; completed by R778).
3. 27.2: no gap found as restatement (not rederived in this run); the partial proof of C1517 by auditor lemma J is not carried.
4. The audit status table says 'pending'. Since then R754 to R761: second AI audit: no gap found (runs 144, 145; one number of R760 (ii) and two entries of R761 corrected); R762 (i), (ii) and F376 withdrawn (F385); R763 stands as a statement about real polynomials. None of this is the independent human review required for PROVEN.

Tests: audits/scripts/audit_writeup27_pass1_levels.c, audits/scripts/audit_writeup27_pass1_dom.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 9). No status changed. Not PROVEN: AI audit of the same family as the author.

## Auditor revision (2026-12-14, second AI audit, run 213: Sections 25 and 26)

Scope: Sections 25 and 26 (lines 571 to 611 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 10) read completely and compared with the registry rows R738 to R753 (read completely) and the verdicts of runs 142 to 144, 157, 208 in audits/STATUS.md. Milestone Sections 566 to 581 and proofs/FIXED_DEGREE_PLANTED_CLAUDE.md (25.1) were NOT reread. Seven bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 24 are still not audited as write-up text.

Findings.
1. 25.2: ERROR as written (dropped hypothesis): the square wave has degree <= D only for D a power of 2 (D = 3: degree m). No consequence.
2. 25.3, 25.4: two carried ERRORs in summary sentences that the author corrected only in 26.1 ('level sum diverges'; 'general degree: only 2^(3D)'); annotated in place. p = 1/2 is not stated.
3. 26.1: no gap found; the auditor lemma L_(1,2) <= 21/8 for quadratics confirmed exhaustively at 7 and 8 variables; new one-line lemma L_(1,1) <= 3/2 for every quadratic. Citation numbering corrected (Conjectures 6, 7 are those of arXiv 2107.10797).
4. 26.2: no gap found; three MINOR wordings.
5. 26.3: no gap found; decomposition and all four closed forms tested exactly by new code.
6. 26.4: no gap found; both proofs rederived.

Tests: audits/scripts/audit_writeup25_26_pass1_quad.c, audits/scripts/audit_writeup25_26_pass1_misc.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 10). No status changed. Not PROVEN: AI audit of the same family as the author.

## Auditor revision (2026-12-14, second AI audit, run 214: Section 24)

Scope: Section 24 (lines 550 to 570 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 11) read completely and compared with the registry rows R686, R687, R725 to R733 (read completely), milestone Sections 555 and 557 (read completely) and the verdicts of runs 140 to 142, 207 in audits/STATUS.md. Milestone Sections 552 to 554, 556, 558 to 560 were NOT reread; Tao-Ziegler Theorem 1.20 was NOT opened. Four bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 23 are still not audited as write-up text.

Findings.
1. 24.1: no gap found (agrees with the verdicts of runs 140, 141).
2. 24.2: no gap found in the summary; conditional on Tao-Ziegler Theorem 1.20 and the cited rank theorems. Base R728 (i) confirmed for all edge sets at n = 5, 6.
3. 24.3: no gap found. First audit of R730: every DIAG / BLOCK entry and both recursion tables reproduced; closed forms supplied; 'about q^D' is proved as a necessary loss (c_BLOCK <= q^D), not as a sufficient exponent. MINOR wording ('intrinsically constant-degree').
4. 24.4: no gap found; R731 and R732 reproduced by new code. MINOR: p = 1/2 not stated for R732.
5. Table: MINOR, three audit-status entries out of date (R725, R730, R731 to R733), annotated.

Tests: audits/scripts/audit_writeup24_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 11). No status changed. Not PROVEN: AI audit of the same family as the author.

## Auditor revision (2026-12-14, second AI audit, run 214, second unit: Section 23)

Scope: Section 23 (lines 530 to 548 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 12) read completely and compared with the registry rows R716 to R723 (read completely) and the verdicts of runs 139, 140, 141, 207 in audits/STATUS.md. Milestone Sections 541 to 549 were NOT reread. Four bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 22 are still not audited as write-up text.

Findings.
1. 23.1: carried ERROR in a summary sentence: 'the greedy basis ... gives VC(R_t) <= t in all data (C1502)' is the conjecture refuted by audit run 140 (d = 5, t = 3); annotated. The proved parts (Abel summation, t = 1 lemma): no gap found, both rederived by hand.
2. 23.2: no gap found; the ten-term decomposition of J4 and the Lucas statement were rederived and tested.
3. 23.3: no gap found in the summary; out of date (H-TZ located; R722 replaced by R726), annotated.
4. 23.4: route (b) depends on the refuted C1502; annotated.
5. Table: MINOR, audit column out of date; C1502 listed as open.

Tests: audits/scripts/audit_writeup23_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 12). No status changed. Not PROVEN: AI audit of the same family as the author.


## Auditor revision (2026-12-14, second AI audit, run 215: Section 22)

Scope: Section 22 (lines 506 to 528 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 13) read completely and compared with milestone Sections 532 to 539 (reread completely), the registry row R708, OPEN_PROBLEMS rounds 1666 to 1688, and the auditor notes of runs 138, 139, 207. Milestone Sections 526 to 531 were NOT reread (their audits of runs 137 to 139 were taken as recorded). Five bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 21 are still not audited as write-up text.

Findings.
1. 22.1: no gap found; the withdrawal of F354 after run 138 is carried correctly.
2. 22.2: proved statements: no gap found. Carried ERROR in the route sentence and in 22.5 and the table: C1495 (classical) is false (F362, the author's own result of round 1679, recorded in 23.2); annotated. The splitting itself rests on the unaudited sketch R708 (iii).
3. 22.3: no gap found. MINOR: B is a bilinear map, A alternating, C unstated. The normal-form reduction, on which the extension of the enumeration to all maps rests, was rederived by the auditor and tested step by step. New: the chain is unconditional for N <= 4 and holds for all 32768 realizable forms there; best possible constant at least 2.1544.
4. 22.4: no gap found. MINOR: 'drop by at least 36' means the nonzero drops. C1497 false at d = 4 (run 207), not mentioned in the section.
5. 22.5: MINOR: 'equivalently' should read 'implied by' and C1495 should read C1495b.
6. Table: MINOR, audit column out of date.

Tests: audits/scripts/audit_writeup22_pass1_halving.c, audits/scripts/audit_writeup22_pass1_reduction.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 13). No status changed. Not PROVEN: AI audit of the same family as the author.


## Auditor revision (2026-12-14, second AI audit, run 215, second unit: Section 21)

Scope: Section 21 (lines 479 to 503 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 14) read completely and compared with milestone Section 523 (with its auditor notes of runs 137, 206), the registry row R698 (parts (i) to (iii)), OPEN_PROBLEMS rounds 1652 to 1663 and the verdicts of runs 135 to 138, 206 in audits/STATUS.md. Milestone Sections 520 to 522 and 524 to 528 were NOT reread; 21.1 and 21.4 were compared with the recorded verdicts only. Four bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 20 are still not audited as write-up text.

Findings.
1. 21.1, 21.3, 21.4: no gap found in the summaries (verdicts of runs 135, 137 carried correctly; m <= r + C(r,2) + 2r = O(r^2) in R698).
2. 21.2: no gap found; remark: the second realization condition is redundant (tested).
3. 21.5: carried ERROR in a summary sentence: 'the coordinate version of the remaining statement fails (F354)' is the conclusion withdrawn after audit run 138; annotated.
4. 21.6: MINOR: C1493c is C1493d; pointer to the audits of the steps of the implication.
5. Table: MINOR, audit column out of date.

Tests: audits/scripts/audit_writeup21_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 14). No status changed. Not PROVEN: AI audit of the same family as the author.


## Auditor revision (2026-12-14, second AI audit, run 216: Section 20)

Scope: Section 20 (lines 462 to 476 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 15) read completely and compared with the registry rows R685 to R694 and the verdicts of runs 135, 136, 140 in audits/STATUS.md. Milestone Sections 509 to 518 were NOT reread. The external theorems (Draisma-Karam, Milicevic, Moshkovitz-Zhu, Lovett-Meshulam-Samorodnitsky, Green-Tao, Tao-Ziegler, Kaufman-Lovett, BFHHL) were not opened. Four bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 19 are still not audited as write-up text.

Findings.
1. 20.1, 20.2: no gap found. The inheritance bound was rederived from scratch (one-mode lemma by a column basis and Jensen; k independent (q/k)-random restrictions; monotonicity; coupling) and tested exactly for k = 2, 3, 4.
2. 20.3: no gap found; two MINOR on constants (factor 2 in the exponent; total variation versus advantage).
3. 20.4: no gap found; both rank inequalities and the reduction of a low-rank degree-2 phase to rank(M) + 1 parities rederived; MINOR wording.
4. 20.5: no gap found; third-derivative identity rederived (the L/8 part gives the diagonal form) and tested.
5. 20.6 and the status line: out of date (R691 to R694 audited in run 136; C1490 (b) later taken from Tao-Ziegler Theorem 1.20, human confirmation pending). One unverified doubt on a citation detail (abstract of arXiv 1212.3849).

Tests: audits/scripts/audit_writeup20_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 15). No status changed. Not PROVEN: AI audit of the same family as the author.


## Auditor revision (2026-12-14, second AI audit, run 216, second unit: Section 19)

Scope: Section 19 (lines 439 to 460 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 16) read completely and compared with the registry rows R675 to R684 and the verdicts of runs 126 to 135 in audits/STATUS.md. Milestone Sections 499 to 508, C1458_PROOF_CLAUDE.md, SGEN and DET_FORM were NOT reread; 19.1 was compared with the checklist rows only. External theorems not opened. Three bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 18 are still not audited as write-up text.

Findings.
1. 19.1: no gap found in the summary; MINOR wording (three remarks in the note).
2. 19.2: no gap found; the proof was rederived in Pass 15 (general k) and tested there for k = 3.
3. 19.3: no gap found; every row follows from the registry rows as stated, conditional on the cited theorems; audit column out of date; MINOR (Lampert additive terms).
4. 19.4, 19.5: no gap found; one item of 19.5 out of date.

Tests: audits/scripts/audit_writeup19_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 16). No status changed. Not PROVEN: AI audit of the same family as the author.


## Auditor revision (2026-12-14, second AI audit, run 217: Sections 17 and 18)

Scope: Sections 17 and 18 (lines 410 to 436 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 17) read completely and compared with the registry rows R656 to R674, with proofs/SGEN_MULTIPARTITE_CLAUDE.md Section 18 and its run 133 revision, and with the verdicts of runs 131 to 133, 204, 205 in audits/STATUS.md. Milestone Sections 479 to 498, SGEN Sections 12 to 17 and SPARSE_VDC_CLAUDE.md were NOT reread; 17.1, 17.2 and 18.1 were compared with the checklist rows only. The external rank-comparison theorems were not opened. Eight bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 16 are still not audited as write-up text.

Findings.
1. 17.1, 17.2: no gap found in the summary as history; out of date (the gap F345 for s >= 7 was found after this section and closed in 18.1).
2. 17.3: no gap found in the proved statements (pencil formula, single slices R659, (I2) for k = 2, disjoint supermultiplicativity), all rederived and tested exactly. C1478, (I1) and (I2) for k >= 3 are conjectures.
3. 18.1: no gap found as a summary; MINOR wording (R4 is a gap, not a constant); dependency list out of date.
4. 18.2: carried ERROR (wording, run 133 R11): 'quasi-polynomially small in s' is false, the bound is exp(-Theta(s^2 log s)), and it bounds x_1, not c_s. The recursion and the closed bound were recomputed in the log domain for s = 6..24.
5. 18.3: carried ERROR in data (run 205 G1): the constant 0.6 to 0.7 is a sample minimum (0.4456 for the cyclic form on three coordinates). Equivalence of C1458 and C1480, greedy witness lemma and F349 rederived; no gap found.
6. 18.4: out of date.

Tests: audits/scripts/audit_writeup17_18_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 17). No status changed. Not PROVEN: AI audit of the same family as the author.


## Auditor revision (2026-12-14, second AI audit, run 217, second unit: Section 16)

Scope: Section 16 (lines 392 to 406 at the blob recorded in audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Pass 18) read completely and compared with the registry rows R647 to R655 and the verdicts of runs 131 and 204 in audits/STATUS.md. Milestone Sections 469 to 478 and proofs/SGEN_MULTIPARTITE_CLAUDE.md were NOT reread; 16.1, 16.3 and 16.4 were compared with the registry and checklist rows only (the peeling proofs for s = 4, 5 and general s were not rederived in this pass). Five bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 to 15 are still not audited as write-up text.

Findings.
1. 16.1: history of two failed approaches (F335, F336); not checked beyond the registry.
2. 16.2: no gap found; the flattening formula was retested from the definition for s = 4 and s = 5.
3. 16.3, 16.4: no gap found in the summary; the Laplace identity and NONDEGENERACY at s = 5 retested; 'every s' was an OPEN GAP for s >= 7 at that state, closed later (18.1).
4. 16.5: no gap found; conditional on the conjecture C1478; supermartingale step rederived and the recursion iterated.
5. 16.6: out of date.

Tests: audits/scripts/audit_writeup16_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 18). No status changed. Not PROVEN: AI audit of the same family as the author.



## Auditor revision (2026-12-14, second AI audit, run 218: Section 15)

Scope: Section 15 (15.1 to 15.5) read completely and compared with proofs/S6_CHAIN_CLAUDE.md Sections 7, 9, 10, 11 and its Auditor revision, Sections 466 and 467 of proofs/MILESTONE_B_FILTERS_CLAUDE.md, the registry rows R642 to R646 and the verdicts of runs 129, 130, 130b and 204 in audits/STATUS.md. Sections 1 to 6 and 8 of the S6 document and milestone Sections 459 to 465 were NOT reread; the chain of 15.2 was compared with the checklist rows only, not rederived. Seven bracketed auditor notes were inserted; no original text was changed or deleted. Sections 13 and 14 are still not audited as write-up text.

Findings.
1. 15.1: no gap found; statement agrees with R645, R646; dependencies and later status added.
2. 15.2: no gap found in the summary. MINOR: 'four nested processes' lists five steps; 'typical types fail' wording; the threshold 0.08 is not forced by the 31 types (1.1/31 < beta < p suffices in Section 10 item 3 of the S6 document, so p > 0.036; checked at the level of the threshold arithmetic only). TYPE lemma rechecked exhaustively.
3. 15.3: no gap found; degree count and the derivative statement retested for s = 4, 5, 6.
4. 15.4: no gap found; MONOTONE, DELETION, TOWER and the Jensen step of BOOTSTRAP retested on 100 forms.
5. 15.5: out of date.

Tests: audits/scripts/audit_writeup15_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 19). No status changed. Not PROVEN: AI audit of the same family as the author.



## Auditor revision (2026-12-14, second AI audit, run 218, second unit: Section 14)

Scope: Section 14 (14.1 to 14.5) read completely and compared with the registry rows R626 to R635, milestone Section 449 with the run 127 note, the planted statements of proofs/S4_CHAIN_CLAUDE.md and S5_CHAIN_CLAUDE.md, and the verdicts of runs 127, 127b, 128, 128b in audits/STATUS.md. Milestone Sections 450 to 458 and the S4, S5 documents were NOT reread; 14.3 was compared with the checklist rows only; F324 to F332 were not checked except F324 (numerically). Six bracketed auditor notes were inserted; no original text was changed or deleted. Section 13 is still not audited as write-up text.

Findings.
1. 14.1: no gap found; BLOCK-ARANK and BIASED-ARANK rederived and retested; the two conventions for analytic rank (cubic polynomial, trilinear form with three slots) are now stated.
2. 14.2: MINOR: planted range of the S4 document is |K| <= n/8.
3. 14.3: no gap found at the level of the earlier audits; not rederived.
4. 14.4: no gap found; DET-FORM at s = 6 retested from the definition.
5. 14.5: out of date; the item 'C1458/C1460 (cubic case)' carries the open gap of run 127 (13.3).

Tests: audits/scripts/audit_writeup14_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 20). No status changed. Not PROVEN: AI audit of the same family as the author.


## Auditor revision (2026-12-14, second AI audit, run 219: Section 13)

Scope: Section 13 (13.1 to 13.4) read completely and compared with the registry rows R617 to R625, the list F314 to F322, OPEN_PROBLEMS rounds 1579 to 1584 and 1638, and the verdicts of runs 126, 127 (rows 26c-42-r126, 26c-42-r127) in audits/STATUS.md. Milestone Sections 439 to 448 were NOT reread; FIVE-FLAT and CROSS-SUPPORT (13.2) and the Markov reduction R618 (ii) were compared with the earlier verdicts only; R617, R621 Monte Carlo and the R625 search were not rerun. Four bracketed auditor notes were inserted (the note of run 127 in 13.3 was already there); no original text was changed or deleted. With this pass every section of this write-up has had one AI audit pass as write-up text.

Findings.
1. 13.1: no gap found at the level of the earlier audits. Carried correction: the echelon step of R619 (repaired in run 126) was not mentioned; annotated. MASKED-RANDOM-RANK (i) and the column bound of BILINEAR-LIGHT retested exhaustively on small sizes.
2. 13.2: no gap found at the level of row 26c-42-r126; AFFINE-EXP-MOMENT retested.
3. 13.3: RESTRICTED-ARANK rederived and tested exactly (null and planted); DIAGONAL-EXACT and its constants (11/32, 0.94, 0.61, 0.0802) recomputed. MINOR: q = 2p and the convention of arank_S were not stated. The OPEN GAP of run 127 on 'with LOW-R3 it settles the cubic case' stands for that route; it is superseded by R683 (conditional).
4. 13.4: out of date, annotated.

Tests: audits/scripts/audit_writeup13_pass1.py. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 21). No status changed. Not PROVEN: AI audit of the same family as the author.
