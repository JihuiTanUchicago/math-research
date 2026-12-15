# Audit of proofs/MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS_CHATGPT.md

## Pass 1 (2026-12-15, run 239, second AI audit)

Audited file: blob 5cb8a34dfa, repository HEAD f14ea3c (last commit of the file: acb5973). Scope: the whole file
(86 lines, ChatGPT round 20), read line by line. Audited as proofs and rederived by hand: Section 1 (matrix,
independence, bias), Section 2 (pair distribution, success probability, conditioning), Section 3 (bound (1)),
Section 4 (bound (2)), Section 5 (restricted LP witness, cover by 2^(T+1)-1 tests), Section 6 (strip
obstruction). Interface read: proofs/MONOTONE_NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION_CHATGPT.md Section 2
(round 13: boundary-cover LP B_s and the passage nu -> mu = nu - (delta_1 - delta_0)). Not audited: Section 7 and
the reference list. Cited and NOT read (no network in the audit sandbox): Harsha and Srinivasan, Corollary 13
(used in Section 3: this is the whole content of (1) beyond the smoothing identity); the additive Weil bound
(classical; its consequence was checked exhaustively at five small parameter pairs, where it is attained twice);
Kardes Lemma 5.1 (used only for the size r^{O(w+1)} of the strips in Section 6).

Verdict: second AI audit: no gap found, conditional on Harsha-Srinivasan Corollary 13 for (1) and on Kardes
Lemma 5.1 for the sizes in Section 6. No GAP, no ERROR, seven MINOR (remarks only; no statement changed).

Findings by section.

- Section 1: OK. Dependence over F2 of j <= t columns = a nonempty subset with zero sum, i.e. sum_i alpha_i^m = 0
  for m = 1..t; the first j equations form Vandermonde times diag(alpha_i), invertible. k >= t and k <= t*ell
  follow. Bias: every F2-functional of alpha^m is Tr(c alpha^m); even exponents fold by Tr(c a^2j) =
  Tr(sqrt(c) a^j); the folded polynomial is nonzero (else u^T M = 0 against full row rank), has odd degree <= t
  and no constant term; Weil gives |sum over F_Q| <= (t-1) sqrt(Q), minus the term at 0. Joint patterns: each
  indicator is (1 +- chi_u)(1 +- chi_v)/4, error at most 3 beta/4 (u + v is nonzero).
  MINOR 1: the rows of even exponents are redundant (same folding), so k <= ell*ceil(t/2) and in fact any
  2*ceil(t/2) columns are independent (BCH bound); only "<= t" is used. Test H1: for (ell, t) = (4,3) the
  smallest dependent set has 5 columns.
- Section 2: OK. If X does not span the hyperplane u^perp ("ker(u)" in the note), its annihilator has dimension
  >= 2 and contains a v outside {0, u}; the columns with u = 0, v = 1 number >= r(1/4 - 3 beta/4) >= r/8 once
  beta <= 1/6; (1-p)^(r/8) <= exp(-r/32) for p >= 1/4; union over fewer than 2^k vectors v. Conditioning: for a
  nonnegative increment, E[inc | success] <= E[inc]/(1 - delta).
  MINOR 2: "for large r" means beta <= 1/6 and 2^k < exp(r/32) (both hold from ell = 10 on with the note's t;
  at the sizes of the tests the union bound is far from tight: ratio 0.054).
- Section 3: OK given the cited fooling theorem. Given e, u is uniform on the affine hyperplane u^T M_e = 1 and
  any <= t-1 other columns are independent together with M_e, so the mask is (t-1)-wise independent uniform
  (test H2, all 1365 cases at r = 15). After replacing the mask by fair bits, X is Ber(p/2) off e and
  E_e E[g(W,e=1) - g(W,e=0)] = G'(p/2)/r; with density 4 on [1/4,1/2], 4 * 2 * (G(1/4) - G(1/8)) = 8 (...).
  Test H3: the identity is exact for an ideal mask (25 random monotone g) and for the real matrix on every test
  depending on at most t-1 coordinates.
  MINOR 3: the parameter count is (c log n)^{C d} * 2 log r = exp(C d log log n + O(log log n)) = n^{o(1)} for
  d = o(log n/log log n); the circuits to be fooled are the restrictions of g (thinning mask and the bit of e
  substituted), of size <= s and depth <= d; g monotone is used only for the sign of the increment and for the
  division by 1 - delta.
- Section 4: OK. Hypergeometric step: variance of the sample fraction <= 1/(4 m0), deviation needed >= 1/12,
  Chebyshev gives 36/m0 <= 1/2 for m0 >= 72; Hoeffding 2 exp(-2 m0/36); Pr(u) under the pair law is
  o_u/(r 2^(k-1)) <= 2 * 2^-k. Good u: h_j >= |B_j|/4, o_j <= 3 h_j, o >= r(1 - beta)/2 >= r/3. A_j and B_j' are
  expectations of the same first difference under Bin(h_j, p) and Bin(h_j - 1, p); ratio h(1-p)/(h-m) (test H4:
  it is <= 3 on m <= 3h/4, the note says <= 4); tail by Hoeffding; Russo on the columns of H_u gives
  d/dp E[g(X)|u,p] = sum_j h_j B_j' (test H4, exact).
  MINOR 4: constants. One needs |B_j| >= m0, i.e. C log r >= C0 ln r + 1, and exp(-C log r/32) = O(r^-2).
  m0 <= t = floor(r^(1/4)) with C0 = 200 needs r above about 5 * 10^15; since only O(r^-2) is needed for the bad
  event, m0 = 54 ln r would do. The value m = h_j (where Bin(h_j - 1, p) has no mass) falls in the tail case.
  MINOR 5: Section 4 and Section 6 do not conflict: a strip is not a function of group weights. At r = 31 the
  exact unconditioned increment of the weight thresholds is at most 5.12/r (test H4).
- Section 5: OK. With nu = (r/C1)(P - N): 0 <= <nu, g> <= 1 on T, <nu, f> = r/C1, and mu = nu - (delta_1 -
  delta_0) has -1 <= <mu, g> <= 0 and <mu, f> = r/C1 - 1; this is the passage of round 13, Section 2. Cover: the
  first NOT gate whose output differs has equal earlier outputs, so its input is the hardwired monotone test and
  takes different values, hence 0 -> 1; count 2^T - 1 + 2^T (test H5, on all comparable pairs, not only edges).
  MINOR 6: the inequality behind "T >= log_2 n - O(1)" is 1 <= sum over the cover of E[increment] <=
  (2^(T+1) - 1) C1/r, i.e. T >= log_2(r/C1 + 1) - 1; by Markov's theorem ceil(log_2(n+1)) negations always
  suffice, so the statement is tight up to an additive constant and (as the note says) says nothing about size.
- Section 6: OK given the cited strip sizes. Monotonicity of the strips and the count were tested (H6).
  MINOR 7: besides the w intervals containing both endpoints, the two intervals containing exactly one endpoint
  (a = j - w and a = j + 1) also raise the edge, so every critical edge is raised by exactly w + 2 strips and
  the bound improves to (w+2)/(r+w+1); for w = 0 this is the two-threshold cover of round 13, Section 3.

Tests: python3 audits/scripts/audit_matroid_global_hyperplane_witness_pass1.py (10 s). Output:

```
H1 Section 1: (ell=4,t=3): r=15 k=8 max|sum|=9 <= 9.00; (ell=5,t=3): r=31 k=10 max|sum|=9 <= 12.31; (ell=5,t=5): r=31 k=15 max|sum|=17 <= 23.63; (ell=6,t=4): r=63 k=12 max|sum|=17 <= 25.00; (ell=6,t=5): r=63 k=18 max|sum|=33 <= 33.00
H1 joint patterns (ell=5,t=3): 522753 pairs u<v, counts in [1,14] within r(1/4 -+ 3beta/4) = [-1.49,16.99]
H2 Sections 2-3 (ell=4,t=3,r=15,k=8): mask given e uniform on all 1365 (e, 2-subsets); smallest dependent column set has size 5 (> t); 2128 (u, X): fails to span <=> annihilated by a v outside {0,u}; spanning X plus any outside column spans; exact failure <= union bound (max ratio 0.054)
H3 Section 3: ideal mask, r=5, 25 random monotone g: E[g(Y)-g(X)] = (8/r)(G(1/4)-G(1/8)) exactly; real matrix (r=15, t=3): exact equality for all 315 tests on 2 coordinates; on 3 coordinates (910 tests) max deviation 0.00000 (= 0; 8/r = 0.5333)
H4 Section 4: h <= 300, five p: pmf ratio = h(1-p)/(h-m) <= 3.000 on m <= 3h/4; tail and the worst case of A - 4B' are <= exp(-h/8) (max quotient 0.567); Russo by groups exact on 40 random (h, o, g); hypergeometric step, max Pr[sample density in [1/3,2/3] | group density outside [1/4,3/4]]: N=72,m0=72: 0.000; N=100,m0=72: 0.000; N=400,m0=72: 0.046; N=400,m0=30: 0.179; N=400,m0=12: 0.342; N=60,m0=6: 0.428; one-group thresholds on the real matrix (r=31, k=10): max_a r*E[g(Y)-g(X)] = 5.123 (<= 144; weights of H_u: [11, 15, 19])
H5 Section 5: 400 random circuits on 5 inputs with T = 1..3 NOT gates: the 2^(T+1)-1 hardwired tests are monotone and every comparable pair with f(x)=0, f(y)=1 (23659 pairs) has a test going 0 -> 1
H6 Section 6: random monotone f on 6 bits, w = 1, 2, 3: the r+w+1 strips are monotone and every critical edge has both endpoints in exactly w intervals and is raised by exactly w + 2 strips (6306 (edge, w) pairs)
ALL TESTS PASSED
```

Not tested: anything asymptotic (the bounds (1), (2) with their constants at sizes where delta < 1 and
m0 <= t), the fooling theorem, the strip sizes.

A later pass should look at: Harsha-Srinivasan Corollary 13 on the source (exact form of the independence
bound, and that it is stated for AND/OR/NOT circuits of unbounded fan-in with the size counting gates);
Kardes Lemma 5.1 or the project's strip note (MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER, not yet audited);
later rounds that quote (1) or (2) for composed classes (the note excludes them).
