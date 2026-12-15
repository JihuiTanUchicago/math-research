# Audit of proofs/MONOTONE_HYPERPLANE_MINMAX_EXPERIMENTS_AND_SLACK_CHATGPT.md

## Pass 1 (2026-12-15, run 248, second AI audit)

Audited file: blob c42973065e, repository HEAD 24a5ce5 (last commit of the file: c33e32f). Scope: the whole
file (114 lines, ChatGPT round 31), read line by line. Audited step by step: Section 1 (lattice evaluation,
the weights pi_h, the formulas for d0 and d, the comparison with the raw influence, the local-support
identity), Section 3 (the gates v_i, estimate (A), the derivation of (B) from the quoted round-25 bound),
Section 4 (the certificate-slack inequalities, (C), E <= M, the example). NOT audited: Section 2 as data
(the numbers cannot be reproduced: the note says the scripts and JSON results are in a file
rank31_reproduction.zip "exported in the user-visible" area, and no such file is in the repository; only
internal consistency was checked, see below); the imported statements: the round-22/23 matrices and their
properties (row weights in [3r/8, 5r/8], independence of small column sets, pairwise independence, failure
probability delta), the fixed-added-coordinate theorem of round 25
(MONOTONE_SPRINKLING_APPROXIMATION_GATEWISE_OBSTRUCTIONS_CHATGPT.md, Section 2, no audit yet) and inequality
(4) of round 30 (MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK_CHATGPT.md, no audit yet); for these two
only the agreement of the quoted statement with the source file was checked. Section 5 is a research
decision.

Verdict: second AI audit: no gap found in Sections 1, 3, 4. (B) is conditional on the round-25 theorem.
No GAP, no ERROR, four MINOR. Section 2 is UNVERIFIED DATA (not reproducible from the repository).

Findings.

- Section 1, lattice circuit: OK. With rank 0 for "true from the start" and h+1 for "never true", AND -> max
  and OR -> min commute with thresholding at every prefix length; Phi(R) is the first accepting prefix and
  equals the min over positive certificates of the max rank (test S1, 3000 random DAGs with constants).
- Section 1, weights: OK. I_x(j+1, h-j+1) = P[Bin(h+1, x) >= j+1], so the formula for pi_h(j) is the
  integral of the binomial weight over [1/4, 1/2] times 4; exact agreement for h <= 12, pi_h(j) <= 4/(h+1),
  uniform W for p uniform on [0,1] (test S2).
- Section 1, d0 and d: OK. g(X) = 1 iff W >= tau^0, g(Y) = 1 iff W >= tau^1; conditioning on W >= sigma
  gives [C(max(tau^0, sigma)) - C(max(tau^1, sigma))] / (1 - C(sigma)) in expectation of numerator and
  denominator, and the numerator equals max(0, C(tau^0) - C(max(tau^1, sigma))) in both cases tau^0 >= sigma
  and tau^0 < sigma. Test S3: both formulas equal a brute-force enumeration of the law (all e, u,
  permutations, W) on 6 random pairs (matrix with k = 3 and r in {5, 6}, random circuit), exactly.
- Section 1, d0 <= (32/(3r)) A_raw: OK (4/(h+1) < 32/(3r) for h >= 3r/8).
- Section 1, local-support identity: OK in the model it needs. Test S4 confirms
  d0_all(g) = (2/r)(H_g(1/2) - H_g(0)) exactly when the memberships of the other coordinates in H_u are
  independent uniform bits given u M_e = 1 (identity matrix, r <= 5, 40 random circuits).
  MINOR 1: the hypothesis used is "the columns of the support of g, together with M_e, are linearly
  independent for every e" (then the memberships are independent given u M_e = 1); the phrase "t independent
  columns" of the first paragraph has to be read as "every set of at most t columns is independent" for
  the theorem to apply to all supports of size <= t (interface with rounds 22, 23, not checked there). The
  constant 2(r+1)/r is valid; (2/r)(5r/8 + 1) also holds.
- Section 2: NOT reproducible from the repository. Internal consistency only: 4 x 10,000 + 3 x 8,000 =
  64,000 chains; k = ceil(log2(r+1)) = 5, 5, 6, 6 and max(5, ceil(r/6)) = 5, 7, 10 as listed; r*d = r for
  the rank oracle because d = 1; the threshold test has raw gap exactly 1; the "ZERO conditioned
  discrepancy" at r = 16, 24 is consistent with the formula for d: threshold round(3r/16) = 3 at r = 16 and
  4 at r = 24 (Python rounds 4.5 to 4), while spanning ker(u) needs at least k - 1 = 4 columns, so
  sigma >= tau^0 and the numerator vanishes. MINOR 2: with round-half-up (threshold 5 at r = 24) the value
  would not be zero; the artifact depends on that rounding convention, which the note does not state.
- Section 3, the gates: OK. OR_i v_i = Thr_a; minimal positive certificates have size a, minimal negative
  certificates r - b + 1; given e = i, tau^0 = b and tau^1 = a - 1 for every u and every permutation as soon
  as h >= b (test S5, brute force at r = 7, 8).
- Section 3, estimate (A): OK asymptotically. MINOR 3: "for sufficiently large r" is a real restriction for
  the pointwise bound pi_h(j) >= c/r: at h = 3r/8 the largest ratio is (b-1)/h = 4/9 + (8/3)/sqrt(r) + o,
  which is below 1/2 only for sqrt(r) > 48, r > 2304. Measured mass of the beta law in [1/4, 1/2] at that
  corner: 0.0216 (r = 64), 0.0335 (r = 256), 0.179 (r = 1024), 0.471 (r = 2048), 0.527 (r = 2304), 0.998
  (r = 8192), 1.000 (r = 65536). The summed estimate (A) itself is not affected: sqrt(r) * d0(v_i | e = i)
  >= 4.43, 5.00, 6.32, 6.39 at r = 64, 256, 1024, 2048 for the two extreme values of h (exact rationals).
  None of the r <= 60 of Section 2 is in the range where the pointwise argument applies, but Section 3
  does not use Section 2.
- Section 3, from (A) to (B): OK given the round-25 bound. The one-sided step is
  d0(v) - d0(hhat) <= (4/(h+1)) E[(tau^0 - hat tau^0)_+ + (hat tau^1 - tau^1)_+] <= (32/(3r)) E[M0 + M1]
  (Lipschitz constant checked in S5), so E[M0 + M1 | e = i] >= (3r/32)(Omega(r^(-1/2)) - O((w + ln(C+1))/r)
  - exp(-Omega(r))). The quoted round-25 statement (K (w + ln(C+1))/r, fixed added coordinate, before
  conditioning) is in the source file, Section 2, lines 18 to 28; it has not been audited.
  A direct confirmation in one case, independent of round 25: with every v_i replaced by Thr_a, M0 = b - a
  on every chain (test S6).
- Section 4, slack inequalities: OK. A negative certificate at rank a_0 - 1 whose replacement ranks are all
  >= a_0 - E0 keeps the replacement output at zero up to prefix a_0 - E0 - 1; dually for E1. The proof uses
  only that the outer function G is monotone and that the replaced circuit is G applied to the replacement
  ranks. E0 <= M0 and E1 <= M1 follow as written; a certificate always exists (all zero inputs at rank
  a_0 - 1, all one inputs at rank a_1). Test S6: E0, E1 computed by brute force over ALL certificates of
  random monotone outer functions (4000 functions, both endpoints): the inequalities hold in 8000 cases,
  with E < M strictly in 3043.
  MINOR 4: the theorem is about replacements that are functions of the raw inputs only (a replaced cut
  vertex no longer reads other cut vertices); the text says this through "use all actual cut vertices as
  formal sources", it is worth stating as a hypothesis. (C) then follows from the one-sided Lipschitz step
  above; the O(delta) term is the cost of conditioning (two conditional probabilities on an event of
  probability 1 - delta), not checked against the constants of round 30.
- Section 4, example: OK (test S6, r = 12, a = 2, b = 5: E0 = E1 = 0, M0 = b - a, on 200 random chains).

Tests. Command: python3 audits/scripts/audit_minmax_experiments_slack_pass1.py (10 s). Output:

    S1 lattice evaluation = first accepting prefix = min-max over positive certificates: 3000 cases OK
    S2 pi_h(j) formula exact for h <= 12, sums to 1, <= 4/(h+1); uniform law for p in [0,1]: OK
    S3 d0 and conditioned d formulas equal brute force on 6 random (matrix, circuit) pairs, k=3, r in {5,6}: OK
    S4 Russo identity d0_all = (2/r)(H_g(1/2) - H_g(0)) in the fully independent model, A_raw <= 2(r+1)/r: 40 circuits OK
    S5 Section 3: OR_i v_i = Thr_a, certificate minima a and r-b+1, tau^0 = b, tau^1 = a-1 given e = i: OK
       r=64 a=10 b=18: min (h+1) pi_h(j)/4 at the window ends = 0.021642 (h=24, j=17); sqrt(r) * d0(v_i|e=i) >= 4.4278
       r=256 a=42 b=58: min (h+1) pi_h(j)/4 at the window ends = 0.033526 (h=96, j=57); sqrt(r) * d0(v_i|e=i) >= 5.0047
       r=1024 a=170 b=202: min (h+1) pi_h(j)/4 at the window ends = 0.179484 (h=384, j=201); sqrt(r) * d0(v_i|e=i) >= 6.3223
       r=2048 a=341 b=386: min (h+1) pi_h(j)/4 at the window ends = 0.471256 (h=768, j=385); sqrt(r) * d0(v_i|e=i) >= 6.3925
       r=2304 (float): beta mass in [1/4,1/2] at h=ceil(3r/8), j=b-1 (j/h=0.4988): 0.527105
       r=8192 (float): beta mass in [1/4,1/2] at h=ceil(3r/8), j=b-1 (j/h=0.4733): 0.998457
       r=65536 (float): beta mass in [1/4,1/2] at h=ceil(3r/8), j=b-1 (j/h=0.4548): 1.000000
       Lipschitz bound of C_h with constant 4/(h+1) <= 32/(3r): OK
    S6 certificate slack: (a_0 - ahat_0)_+ <= E0 <= M0 and (ahat_1 - a_1)_+ <= E1 <= M1 in 8000 cases (E < M strictly in 3043)
       example of Section 4 (r=12, a=2, b=5): E0 = E1 = 0 while M0 = b - a on every chain: OK
    ALL TESTS PASSED

Limits of the tests: S3 and S4 use tiny matrices that are not round-22 matrices (they test the formulas,
not the hypotheses); S5 checks the constant of (A) only at the extreme values of h and up to r = 2048 in
exact arithmetic (floating point beyond); nothing tests the round-25 bound.

A later pass should look at: the round-25 file (fixed-added-coordinate theorem) and the round-30 file
(inequality (4)), both without audit and both used here; whether the reproduction archive of Section 2 can
be added to the repository (experiments/), otherwise the table stays unverified.
