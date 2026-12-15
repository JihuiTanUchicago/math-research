# Audit of proofs/MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK_CHATGPT.md

## Pass 1 (2026-12-15, run 251, second AI audit)

Audited file: blob 58278d9056, repository HEAD 0cdc64f (last commit of the file: 9086f00). Scope: the whole
file (131 lines, ChatGPT round 30), read line by line. Audited step by step: Section 1 (density of Q0
against R, transfer inequality, the two profiles, the f_M example), Section 2 (sharp transition of the
two-block gate, the strip-probe width bound, the covariance bound), Section 3 (profile and certificate sizes),
Section 4 (profile bounds, proof of (1), the junta variant, identity (2) and its application), Section 5
(law of the chain, identity (3), theorem (4) and its proof). NOT audited: the existence and properties of the
round-22/23 matrices (hypotheses: every t columns independent, weights of nonzero combinations in
[3r/8, 5r/8], k = Theta(r), failure bound delta uniform in e, u, p); Bazzi's theorem (paper not opened; used
in the form "k-wise independence fools an m-term DNF/CNF with error m^2.2 2^(-sqrt(k)/10)", as in round 28,
row 31ao); the theorems of Friedgut, Bourgain, Hatami (only discussed in Section 1, never used in a proof);
the header paragraph on "B-prime"; Section 6 (commentary). The definition of a strip probe was read in
round 29 (BIDIRECTIONAL_ADAPTIVE_SPRINKLING, line 23: zero for |x_B| < a, one for |x_B| > b, |B| >= beta r);
that note is itself unaudited, only its definition is used here.

Verdict: second AI audit: no gap found. (1) is conditional on Bazzi's theorem and the matrix hypotheses;
everything else only on the matrix hypotheses (Section 5 before the O(delta) term on nothing at all: the
chain identity and the inequality hold for every matrix). No GAP, no ERROR, five MINOR.

Findings.

- Section 1, density: OK. Pr_Q0[u] = sum_e (1/r)[u M_e = 1] 2^-(k-1) = 2^-k (2|O_u|/r); under Q0 the law of
  X given u does not depend on e (e is outside H_u), so E_Q0 f(X,p) >= (3/4)(E_R f - 2^-k) for 0 <= f <= 1
  (test T1, exact). Integral of F' over the interval is F(1/2) - F(1/4) <= 1: OK.
- Section 1, f_M: OK. X inside ker(u) has rank < k for u != 0; the R average is at most Pr[u = 0] = 2^-k;
  d(f_M) = 1 on Q by definition of the success event (rank of Y equal to k while rank of X is < k).
- Section 2, sharp transition: OK. Block mean m p/2, variance m (p/2)(1-p/2) <= m/4 by pairwise
  independence; Chebyshev gives 2/K^2 + o(1) per block (the ceiling in a costs one unit against a gap of
  order K sqrt(r); MINOR 1). Under Q0 given e the masks of any two other coordinates are independent uniform
  because the three columns e, i, j are independent (t >= 3): OK.
- Section 2, strip width: OK. m_true and m_false are exact (test T2, brute force over all inputs), the
  round-29 probe needs a <= m_true and b >= m_false, and m_false - m_true = min(b1, m-a) +
  [min(b2, a-1) - (b2-(m-a))_+] >= min(b1, m-a) - 1. The hypothesis a <= m/2 quoted for the bracket is not
  needed (MINOR 2).
- Section 2, covariance bound: OK (score identity; test T3, exact, arbitrary Boolean g).
- Section 3: OK. Mean m z lies in [m/8, m/4], strictly between a = m/16 and b = m/3, so both tails are
  exp(-Omega(m)); F = Pr[upper] + z Pr[lower and not upper]; certificate sizes a and m-b+1 are exact
  (test T4, brute force); both are Theta(t) = Theta(r).
- Section 4, profile: OK. 4^-L <= m^-1/2, Tbar' <= sqrt(m)/(2 sqrt(z(1-z))), so dF/dz = 1 - z^L Tbar +
  (1-z) L z^(L-1) Tbar + (1-z) z^L Tbar' = O(1) (test T5a: at most 1.5 for m = 100 to 10^4).
- Section 4, proof of (1): OK. Step by step: (i) the conditioning event (x0 = 0, all C bits selected) has R
  probability (1-z) z^L at fixed z and, given the masks and coins of these L+1 coordinates, the masks of any
  t-L-1 other coordinates are independent uniform; (ii) T is then exactly product on B (m <= t-L-1);
  (iii) Bazzi applied after fixing the thinning coins, at most (r+1)^w terms; (iv) z H' <= w H for DNF and
  (1-z) H' <= w (1-H) for CNF (test T5b, exact), hence Lipschitz constant 8w, resp. 4w/3, on [1/8, 1/4];
  (v) the intervals lie in [5/32, 7/32]; H >= 1/4 resp. <= 3/4 on them; Hoeffding exponent
  2m/(64W)^2 -> infinity; (vi) (z/z0)^L >= (1 - 1/(6W))^L >= e^(-1/3) roughly since L <= W, and
  z0^L >= (3/16) m^-alpha (test T5a); (vii) the interval has z-probability 1/(8W); (viii) transfer to Q0 and
  to Q as in Section 1. The constant is of order (3/4)(1/8)(1/8)(13/16)(3/16) e^(-1/3) m^-alpha / W.
- Section 4, juntas: OK for juntas on J <= t-L-1 coordinates (the score formula gives |H'| <=
  sqrt(J)/(2 sqrt(z(1-z))), better than the O(J) quoted; MINOR 3).
- Section 4, identity (2): OK, and exact (test T5c on a matrix with t = 3, 280 functions; control: fails for
  the AND of 4 dependent columns in 14 of 14 cases, so the hypothesis "at most t coordinates" is needed).
  Only e in the support contributes; given such e the other support masks are independent uniform; Russo;
  density 8 in z. Application: H_g - H_x0 = (1-z) z^L Tbar in [0, m^-1/2] at both endpoints, so
  |d0(g) - d0(x0)| <= 8/(r sqrt(m)).
- Section 5, chain law and (3): OK. pi_h(j) <= 4/(h+1) by the beta integral; g_v(X) = [W >= tau_v^0],
  g_v(Y) = [W >= tau_v^1]; max at AND, min at OR on the common chain (test T6, compared with direct
  evaluation at every gate, 35 circuits with fan-out); (3) equals the directly computed d0 exactly.
- Section 5, theorem (4): OK. Induction tau_v^0 <= tilde tau_v^0 + M0 and tilde tau_v^1 <= tau_v^1 + M1 at
  every vertex (test T6, checked vertexwise), C_h nondecreasing with increments at most 4/(h+1) (C_h is
  extended by 1 beyond h+1 when tilde tau + M0 exceeds h+1; MINOR 4), 4/(h+1) < 32/(3r). The inequality
  holds chain by chain, before any averaging (stronger than stated). The passage from d0 to d costs
  2 delta/(1-delta) and does not use monotonicity (MINOR 5).

MINOR.

1. Section 2: the Chebyshev bounds are 2/K^2 (1 + o(1)) per block; because of the ceiling in a and of the
   shift of the mean by at most one under Q0, they need K sqrt(r) -> infinity (true for fixed K).
2. Section 2: "Since a <= m/2" is not needed for min(b2, a-1) - (b2-(m-a))_+ >= -1: if b2 <= m-a the left
   side is >= 0; if b2 > m-a and b2 <= a-1 it equals m-a >= 0; if b2 > m-a and b2 >= a it equals
   (a-1) - b2 + (m-a) = m-1-b2 >= -1 because b2 <= m.
3. Section 4: for a (possibly nonmonotone) junta on J coordinates the derivative bound from the score
   formula is sqrt(J)/(2 sqrt(z(1-z))) <= 1.52 sqrt(J); the argument needs J <= t-L-1, true for polylog J.
4. Section 5: in the proof, C_h(tilde tau + M) with tilde tau + M > h+1 is read as 1; the inequality
   C_h(tau) - C_h(tilde tau) <= (4/(h+1)) (tau - tilde tau)_+ is what is used.
5. Section 5: "both g and gtilde are monotone so their d values differ from their d0 values by O(delta)":
   true for any pair of functions with values in [0,1]; monotonicity only gives the sign of d.

Tests. `python3 audits/scripts/audit_sharp_threshold_crossing_rank_pass1.py` (6 s). Output:

    T1 Q0 marginal of u = (2|O_u|/r) 2^-k exactly (zero at u = 0) on two matrices; E_Q0 f >= c_min (E_R f - 2^-k): 80 cases OK
    T2 m_true, m_false formulas exact and m_false - m_true >= min(b1, m-a) - 1 by brute force over inputs: (m, a, #B, min slack) = [(5, 2, 1023, 0), (6, 2, 150, 1), (6, 3, 150, 1)]
    T3 F'(p) = Cov(g,|X|)/(p(1-p)) exactly and |F'| <= sqrt(h)/(2 sqrt(p(1-p))): 540 (function, p) cases OK, max ratio 0.750
    T4 Section 3: every positive certificate has >= a ones in B and every negative certificate >= m-b+1 zeros in B (both attained): (m, a, b, min pos, min neg) = [(8, 2, 4, 2, 5), (9, 1, 3, 1, 7), (7, 2, 3, 2, 5)]
       |F - z| <= 8.15e-07 and |dF/dz - 1| <= 2.41e-04 for m in {640, 2560}, z in [1/8, 1/4] (dF/dp = (1/2) dF/dz)
    T5a alpha = 0.6038; z^L <= m^-1/2 on z <= 1/4; z0^L / m^-alpha in [3/16, 1]; max |dF/dz| on [1/8,1/4]: (m, L, ratio, max dF/dz; 0 = not computed) = [(100, 2, 0.567, 1.491), (1000, 3, 0.427, 1.224), (10000, 4, 0.321, 1.114), (100000, 5, 0.242, 0)]
    T5b z H' <= w H (monotone DNF) and (1-z) H' <= w (1-H) (monotone CNF), exact, 900 cases OK
    T5c identity (2) d0(h) = (8/r)(H(1/4) - H(1/8)) exact for 280 monotone h on 3 coordinates (t = 3); control: AND of 4 dependent columns violates it in 14 of 14 cases
       toy g = x0 OR (x1 AND x2): |d0(g) - d0(x0)| = |E(1/4) - E(1/8)| = 17/512 with E(z) = (1-z) z^2
    T6 Section 5: pi_h sums to 1 and pi_h(j) <= 4/(h+1); rank recursion (max / min, common chain) equals direct evaluation at every uncut gate; identity (3) equals the direct d0 for g and for the cut circuit; vertexwise induction and the chainwise inequality lhs <= (4/(h+1))(M0+M1): 60 circuits (35 with fan-out > 1 at an internal gate), 45600 chains OK; lhs > 0 on 1728 chains (max lhs/rhs = 57/128); control: lhs > (4/(h+1)) M0 alone on 550 chains (M1 is needed); sum over cuts exceeds the maximum on 4979 chains (the maximum is a real saving)
    ALL TESTS PASSED

Limits of the tests: the matrices are tiny (k = 4, r = 8, t = 3 and k = 3, r = 7, t = 2) and are not
round-22 matrices; T1 is at fixed p = 1/3; in T2 the case m = 6 uses 150 random sets B; T4 and T5a use
floating point for the binomial tails; the lower bound (1) itself is asymptotic and is NOT tested, only its
ingredients (iv), (vi) and the profile; Bazzi's theorem is not tested; in T6 the replacements are random
small DNFs or perturbations of the true gate, with at most 3 cuts and 9 gates.

A later pass should look at: a numerical instance of (1) at moderate m with an explicit low-width DNF;
Bazzi's statement for CNF and for the biased product after thinning (same point as row 31ao); the use of (4)
in later rounds (whether E[M0+M1] is ever bounded for a concrete replacement family).
