# Audit of proofs/MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ_CHATGPT.md

## Pass 1 (2026-12-15, run 240, second AI audit)

Audited file: blob a203b1337c, repository HEAD 2253cc9 (last commit of the file: e200c08). Scope: the whole file
(92 lines, ChatGPT round 22), read line by line. Audited as proofs and rederived by hand: Section 1 (theorem,
Steps A and B), Section 2 (the three consequences), Section 3 (Toeplitz lemma, properties (i), (ii), the count
of H_u cap O_v), Section 4 (the function F_n, the success probability, the first two transfer items).
Interfaces read: round 20 (proofs/MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS_CHATGPT.md, Sections 2 to 5 and 7,
audited in run 239, row 31u) for the pair law, the notation H_u, the constant r/8, the ingredients of its
Sections 3 and 4 and the form of the restricted LP witness; round 21
(proofs/MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING_CHATGPT.md) only for the sentences that state its target.
NOT audited: the third transfer item of Section 4 (dominance chains, K pivotal orders, halfspaces): it rests on
round 21, which has no audit; Section 5 and the references; the round-18 dual-rail construction as a file (the
monotonicity of F_n was checked directly). Cited and not read: Harsha-Srinivasan Corollary 13 (behind the first
transfer item, as in row 31u).

Verdict: second AI audit: no gap found for Sections 1 to 3 and for Section 4 except its third transfer item,
which is conditional on the unaudited round 21. No GAP, no ERROR, seven MINOR (remarks only; no statement
changed).

Findings by section.

- Section 1, Step A: OK. K_uv = H_u cap O_v has >= gamma r columns; |X cap K_uv| is binomial with mean mu >=
  gamma r/4 and Pr[< gamma r/8] <= Pr[< mu/2] <= exp(-mu/8) <= exp(-gamma r/32); a uniform m-subset misses a set
  of size s with probability C(r-s, m)/C(r, m) <= (1 - s/r)^m; if the columns of X cap B do not span the
  hyperplane u^perp, some v outside {0, u} vanishes on them, so B cap X cap K_uv is empty. The sum is
  2^k exp(-gamma r/32) + exp(k(ln 2 - gamma C/8)), which tends to 0 when k = o(r), k -> infinity and
  C > 8 ln 2/gamma (44.4 for gamma = 1/8; the note takes 256). The probe event implies the success event of X,
  so conditioning does not lower its probability; a B at least as good as the average exists; pigeonhole over
  m + 1 values. Test P2.
  MINOR 1: "ker(u)" is the hyperplane u^perp of the column space, as in round 20; "X spanning ker(u)" means
  that the selected columns span it (rank k - 1).
- Section 1, Step B: OK. On the slice |z| = w the bit NOT z_i equals [the other B bits sum to >= w] (also for
  w = 0 and w = m). The simulated circuits are monotone and agree with the rank predicates on the slice. On the
  event (2): the probe has weight w and rank k - 1, every selected column lies in u^perp, so g(X) = 0; e is
  outside B and outside u^perp, so its term accepts Y. Monotone g gives nonnegative increments elsewhere. Test
  P1 (r = 15, k = 4, four probe sets, every w): monotone on the whole cube, exact on the slice, conditioned
  increment >= Pr[(2)], and the best slice reaches 0.23 to 0.44 against 1/15 for a coordinate test.
  MINOR 2: two parts of g are not needed for the proof: the clause Rhat_0 (on the event (2) the probe has rank
  k - 1, so it is false there) and the two weight guards (the Rhat_j are monotone circuits by construction, so
  g is monotone without them). Both are harmless.
  MINOR 3: the name "Integrated Hyperplane Sensitivity Conjecture" does not occur in rounds 20 and 21. What is
  refuted is the possibility left open in round 20, Section 7 ("the B-target O(polyloglog(n)/n) bound can still
  hold" for all polynomial-size monotone tests on this pair) and the target of round 21, Section 5. Round 20
  itself says "it is possible a different polynomial-size monotone test refutes the candidate"; this is that
  test. The restricted bounds of rounds 20 (1), (2) are not affected: g is neither shallow nor a function of
  large-group weights.
- Section 2, first paragraph: OK (k <= t * ell <= r^(1/4) log_2(r + 1), gamma = 1/8 from round 20, Section 2).
- Section 2, LP paragraph: OK with the constraints -1 <= <mu, g> <= 0 of round 20, Section 5. For mu =
  alpha(nu - beta(delta_1 - delta_0)) and a nonconstant monotone g: <mu, g> = alpha(inc(g) - beta); the upper
  constraint gives beta >= d_s(P, N), the lower one on a coordinate gives alpha(beta - 1/(r(1 - delta))) <= 1;
  with beta >= c/k and k = o(r), alpha <= 2k/c, and the objective alpha(1 - beta) <= alpha = O(k).
- Section 2, pivotal excess: OK. Under the pair law, given (u, X) the added column is uniform on O_u, so
  E[sum over O_u of D_e g(X)] = E[|O_u| * increment] >= (r/3) * (unconditioned increment) (equality with
  |O_u| = 8 in test P1). Inside: E[sum over absent i in H_u of D_i g(X) | u, p] = (1 - p) d/dp E[g(X) | u, p];
  with density 4 on [1/4, 1/2] this is at most 4 * (3/4) = 3. Test P6.
  MINOR 4: the constant 4 can be 3. "The proposed polyloglog bound" of round 21 is its last paragraph (a target,
  not a stated theorem).
- Section 3, lemma: OK. Row i of M v has leading seed index i - j0 (j0 the first nonzero position of v), strictly
  increasing in i; coordinate j of u^T M has leading index i0 - j, distinct for distinct j; a triangular linear
  map of the seed is onto, hence uniform. Test P3 (exhaustive over all seeds for four shapes).
  (i): Hoeffding 2 exp(-2 (r/8)^2 / r) = 2 exp(-r/32) and 2^k with k <= r/1000. (ii): at most 2^(r H_2(t/r))
  vectors of weight <= t <= r/2^20, each killed with probability 2^-k; H_2(2^-20) = 2.05e-5 < 1/1000. The count
  2 |H_u cap O_v| = wt(v) + wt(u + v) - wt(u) >= 3r/8 + 3r/8 - 5r/8. Test P4.
  MINOR 5: "sufficiently large r" includes r >= 2^21 (so that t >= 2 and (t - 1)-wise independence is not
  empty) and k >= 1; no zero column follows from (ii) with one column, which the pair law needs (u^T M_e = 1
  must be solvable).
- Section 4, F_n: OK. Raising a seed-rail bit of a valid description makes it contradictory (accept); an
  incomplete noncontradictory description is rejected; for a valid description F_n is the rank predicate.
  2(r + k - 1) + r <= n. Test P5 (exhaustive, two sizes). Success probability: (3/4)^(r/16) <= exp(-r/64),
  times 2^k. Restriction of a test to the data bits does not increase its size.
- Section 4, transfer items 1 and 2: OK as transfers. Round 20, Section 3 uses: any <= t columns independent
  (here (ii)), the smoothing identity, 1 - delta; the independence needed is n^(o(1)) < t - 1 = Theta(r).
  Round 20, Section 4 uses: t-wise independence of the mask for uniform u with m0 <= t, Pr(u) <= 2 * 2^-k,
  o >= r/3 (here 3r/8), and the same binomial comparison. Item 1 stays conditional on Harsha-Srinivasan.
  Item 3: not audited (round 21).
- Section 4, last paragraph: OK as a remark, and it can be made quantitative.
  MINOR 6: Step A applies verbatim to the replacement with gamma = 1/16, k = r/1000 and m = 100 k = r/10 (the
  two exponents are -0.00126 r and -0.088 k); only Pr[e in B] = 1/10 is no longer o(1). So some polynomial-size
  monotone test has increment >= (0.9 - o(1))/(r/10 + 1), about 9/r, above the (8 + o(1))/r of the shallow
  class. This agrees with round 20, Section 6 (no single constant C for all polynomial sizes) and does not
  contradict any statement; it shows that "of order 1/r" is attained with a constant larger than the shallow
  one. Test P7. (A window argument, |X cap B| <= (1/2 + o(1)) m with high probability, would double the constant;
  not written out.)
  MINOR 7: the status line says the restricted-class estimates "transfer"; for the ordered and K-order classes
  this is as reliable as round 21, which no second audit has read.

Tests: `python3 audits/scripts/audit_hyperplane_probe_refutation_toeplitz_pass1.py` (12 s). Output:

```
P1 B = [0, 1, 3, 7, 2, 5, 10] (m = 7): Pr[E_B | success] = 0.1214, pigeonhole bound 0.0152, conditioned increments by w: 0.0409 0.1694 0.1784 0.3353 0.1040 0.0155 0.0009 0.0000
P1 B = [1, 4, 5, 7, 10, 11, 12] (m = 7): Pr[E_B | success] = 0.1296, pigeonhole bound 0.0162, conditioned increments by w: 0.0479 0.1637 0.1682 0.3470 0.1102 0.0139 0.0005 0.0000
P1 B = [1, 4, 5, 7, 9, 10, 13, 14] (m = 8): Pr[E_B | success] = 0.1555, pigeonhole bound 0.0173, conditioned increments by w: 0.0290 0.1522 0.2097 0.4351 0.1778 0.0345 0.0028 0.0000 0.0000
P1 B = [0, 1, 3, 8, 12, 14] (m = 6): Pr[E_B | success] = 0.0839, pigeonhole bound 0.0120, conditioned increments by w: 0.0579 0.1723 0.1330 0.2325 0.0525 0.0053 0.0002
P1 success probability 0.4654; all tests monotone on 2^15 points, exact on their slice, increment >= slice probability; coordinate tests have increment 1/15 = 0.0667
P2 hypergeometric miss <= (1 - s/r)^m <= exp(-sm/r) on 20000 cases; exponent of 2^k exp(-gamma m/8) with m = 256k, gamma = 1/8: k * (ln 2 - 4) = -3.307 k; threshold C_gamma > 8 ln 2/gamma = 44.4
P2 Chernoff lower tail Pr[Bin < mean/2] <= exp(-mean/8) on 12 exact cases
P3 Toeplitz k = 3, r = 5 (7 seed bits): u^T M uniform for all 7 u, M v uniform for all 31 v
P3 Toeplitz k = 2, r = 6 (7 seed bits): u^T M uniform for all 3 u, M v uniform for all 63 v
P3 Toeplitz k = 4, r = 4 (7 seed bits): u^T M uniform for all 15 u, M v uniform for all 15 v
P3 Toeplitz k = 3, r = 7 (9 seed bits): u^T M uniform for all 7 u, M v uniform for all 127 v
P4 |H_u cap O_v| formula on 2000 random cases; H_2(2^-20) = 2.045e-05 <= x log2(e/x) = 2.045e-05 < 1/1000; (i): (ln 2)/1000 - 1/32 = -0.03056 < 0; success: (ln 2)/1000 - 1/64 = -0.01493 < 0; (3/4)^(1/16) = 0.98218 <= exp(-1/64) = 0.98450
P4 bit budget 2(r + k - 1) + r <= n for all n < 200000 with k >= 1
P5 F_n with k = 2, r = 3: monotone on all 2048 inputs (ones: 1434)
P5 F_n with k = 2, r = 4: monotone on all 16384 inputs (ones: 12700)
P6 E[sum_{i absent} D_i g] = (1 - p) G'(p) on 300 monotone g; 4 * integral over [1/4, 1/2] <= 3 (largest seen 0.965); the note's bound is 4
P7 linear rank (k = r/1000, gamma = 1/16), m = 89 k = 0.089 r: exponents -0.00126 r (thinning), -0.0022 k (probe); Pr[e outside B] = 0.911; slice bound (0.911 - o(1)) / (0.089 r) = 10.24 / r
P7 linear rank (k = r/1000, gamma = 1/16), m = 100 k = 0.100 r: exponents -0.00126 r (thinning), -0.0881 k (probe); Pr[e outside B] = 0.900; slice bound (0.900 - o(1)) / (0.100 r) = 9.00 / r
P7 linear rank (k = r/1000, gamma = 1/16), m = 128 k = 0.128 r: exponents -0.00126 r (thinning), -0.3069 k (probe); Pr[e outside B] = 0.872; slice bound (0.872 - o(1)) / (0.128 r) = 6.81 / r
ALL TESTS PASSED
```

Limits of test P1: the rank predicates were simulated through one particular De Morgan circuit (the full DNF
over the probe bits); the note's claim is for any circuit, by the same substitution. The instance has
gamma = 4/15 and is far from the asymptotic regime (success probability 0.47); it tests the mechanism, not the
rate Omega(1/k).

A later pass should look at: round 21 (ordered pivot matching), which carries the third transfer item and has
no audit; a probe test at a size where k is visibly smaller than r (r = 63 with a BCH-type matrix) to see the
1/(m + 1) rate; whether several slices can be combined for the linear-rank replacement (the note leaves the
full-class question open).
