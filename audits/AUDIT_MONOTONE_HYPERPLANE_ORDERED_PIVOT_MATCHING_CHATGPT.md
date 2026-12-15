# Audit of proofs/MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING_CHATGPT.md

## Pass 1 (2026-12-15, run 241, second AI audit)

Audited file: blob e994b8031f, repository HEAD 4445e7e (last commit of the file: 3145989). Scope: the whole file
(108 lines, ChatGPT round 21), read line by line. Audited as proofs and rederived by hand: Section 1 (reuse of
the round-20 law, marginal of u, conditioning), Section 2 (theorem (2): 2a concentration, 2b matching, 2c
integration), Section 3 (theorem (5), the negative control), Section 4 (LP consequence, union bound for
compositions), Section 5 (width barrier). Interfaces read: round 20
(proofs/MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS_CHATGPT.md, Sections 2, 3, 5, audited in run 239, row 31u)
for the pair law, |O_u| >= r/3, the comparison law Ber(p/2) and the restricted LP; round 22
(proofs/MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ_CHATGPT.md, Section 4, third transfer item; row 31x).
NOT audited: Section 6 (status, literature); the sentence of Section 3 on "linear scoring vectors" (no proof
and no precise statement); the claim that total desirability orders form a class strictly wider than weighted
thresholds (quoted from the simple-games literature, not read).

Verdict: second AI audit: no gap found (Sections 1 to 5). No GAP, no ERROR, eight MINOR (remarks only; no
statement changed). The theorems are asymptotic: see MINOR 2 for the size of "sufficiently large r".

Findings by section.

- Section 1: OK. Pr[u] = o(u)/(r 2^(k-1)) <= 2 * 2^-k; given u the column e is uniform on O_u and independent
  of (X, p); u is never zero under the pair law. For monotone g the increment g(Y) - g(X) is >= 0, so
  conditioning on an event of probability 1 - delta multiplies an upper bound by at most 1/(1 - delta).
- Section 2, definition (1) and the examples: OK. Weighted thresholds with nonnegative real weights (sorted by
  decreasing weight); a monotone outer function of functions with a common chain keeps (1); the same for a
  monotone function of nonnegative linear forms that are nonincreasing in one order. Test T2 (assert on every
  chain used).
- Section 2a: OK. For uniform u in F_2^k (zero included) the evaluations u^T M_i on <= t columns are independent
  fair bits (the columns are independent, so the map is onto). Z_i is a function of (mask bit, thinning bit) of
  column i, so the Z_i are t-wise independent, with values in [-4, 1] and mean 1/2 - 2(1 - p) = 2p - 3/2 in
  [-1, -1/2]. Hoeffding for j <= t: exp(-2 (j/2)^2 / (25 j)) = exp(-j/50). For j > t: sample mean of t positions
  without replacement has variance <= (25/4)/t; Chebyshev at distance 1/4 gives 100/t; for a fixed t-set
  Hoeffding gives exp(-2 (t/4)^2 / (25 t)) = exp(-t/200); so Pr[D_j > 0] (1 - 100/t) <= exp(-t/200). B >= m
  forces D_j > 0 for some j >= m because every step is <= 1. Sum of tails: E[B] <= 51 + 2 r^2 exp(-t/200) for
  uniform u, twice that under the pair law (B >= 0 and the density ratio is <= 2). Test T4 (exact law of D_j
  for independent Z_i up to j = 300: largest ratio to exp(-j/50) is 0.52; E[B] = 1.54, 1.99, 2.87 for
  p = 1/4, 3/8, 1/2).
  MINOR 1: the mean is exactly 2p - 3/2, equal to -1/2 at p = 1/2 (no slack at that end; the proof needs none).
  MINOR 2: "sufficiently large r" is very large for the round-20 matrix (t = floor(r^(1/4))): the Chebyshev
  step needs t >= 200 (r >= 1.6 * 10^9) and the error r^2 * 2 exp(-t/200) is 3.9 * 10^10 at r = 10^16; it is
  below 1 only from about r = 10^18. The statement is asymptotic and correct as such. For the round-22
  replacement (t = r/2^20) the same holds with other thresholds.
- Section 2b: OK. Invariant of the scan: (unmatched) - (pool size) = D_j and unmatched = max(0, max_{i<=j} D_i);
  proved by the three cases (available: pool + 4, D - 4; outside with pool: pool - 1, D + 1 <= unmatched;
  outside without pool: unmatched + 1 = D, a new maximum). A matched pair (e, i) has i before e in the chain,
  both absent from X (e is outside H_u and X lies in H_u), so (1) with Z = X gives D_e g(X) <= D_i g(X).
  The chains partition the r active coordinates, so every outside column is scanned once: (4). Tests T1
  (20000 scans), T2 ((4) on 16800 triples (g, u, X) for r = 7 with b = 1, 2, 3, every match checked).
- Section 2c: OK. E[sum over available i of D_i g | u, p] = sum_i (1 - p) E[g(X_-i + i) - g(X_-i)] =
  (1 - p) F_u'(p). (12/r) * 4 * integral of F_u' <= 48/r. The unmatched term: (3/r) * 2 * b * E_unif[B].
  Test T3 (identity exact against the derivative of the polynomial F_u; the integrated form of (4) for r = 15).
- Section 3, theorem (5): OK. For the order selected at (u, X), a matched pair (e, i) has both absent and i
  first, so e pivotal implies i pivotal; the deficit of the selected order is <= B_* = max over the K orders;
  Pr[B_* >= m] <= K (C0 exp(-c0 m) + C0 r exp(-c0 t)); E[B_*] = O(1 + log(K + 1)) + O(K r^2 exp(-c0 t)). If
  log K = o(t), K r^2 exp(-c0 t) -> 0. The selection may depend on u because B_* is a maximum.
  MINOR 3: for K = 1 the pointwise condition for all X is equivalent to (1) along that order (take Z = X; if
  g(Z) = 1 there is nothing to prove). It is weaker than a chain partition only when K > 1 (test T5a).
  MINOR 4: the "linear scoring vectors" sufficient condition has no precise statement; not audited.
- Section 3, negative control: OK. At X_S the absent coordinates are all a_j and the b_j with j not in S; the
  pivotal ones are exactly the a_j with j in S. So {a_j : j in S} is a prefix of the a-subsequence of the
  order: at most m + 1 sets per order. Test T5b (all 720 and 40320 total orders for m = 3, 4: the maximum is
  exactly m + 1).
  MINOR 5: "already covered by round 20's shallow-circuit theorem" inherits the condition of row 31u
  (Harsha-Srinivasan Corollary 13, not read).
- Section 4: OK. LP: with discrepancy <= C(1 + b + B)/r on the class, the scaling of round 20, Section 5 gives
  mass r/(C(1 + b + B)). Composition: a monotone outer function changes on a comparable pair only if a
  primitive changes, and all primitive increments are >= 0 (test T6).
  MINOR 6: the letter B denotes the prefix imbalance in Section 2 and the bound on log K in Section 4.
- Section 5: OK. p H'(p) = E[number of selected pivotal coordinates]; a selected pivotal coordinate lies in
  every minterm contained in x, so the number is <= w h(x). Lipschitz 8w on [1/8, 1/4]. The four intervals lie
  in [5/32, 7/32]. Test T7a (exact, 60 random DNFs).
  MINOR 7: the conclusion can be stated without "o" and without rounding: threshold ceil(3r/16) >= 3r/16 and
  "|x| < ceil(3r/16)" is "|x| < 3r/16", so Hoeffding gives exp(-2r/(64w)^2) on both sides; this is <= 1/8
  when w <= sqrt(r)/66, and then E|h - T| >= 8 * (1/(64w)) * (1/8) = 1/(64w). The "product-distribution
  comparison law" is Ber(p/2), p uniform in [1/4, 1/2] (round 20, Section 3). Test T7b.
- Status paragraph and Section 6:
  MINOR 8: stale after round 22. "Full polynomial monotone circuit discrepancy remains OPEN" and "No
  polynomial-size monotone test violating the conjectured polyloglog(r)/r bound was found": round 22
  (row 31x) gives such a test on this pair (increment Omega(1/k), k = o(r)). The "next concrete target" of
  Section 6 (expected outside pivots minus a constant times inside pivots is polyloglog) is false for that
  test (round 22, Section 2). Theorems (2), (5) and Sections 4, 5 are not affected.

Interface with row 31x (third transfer item of round 22, Section 4): the proofs of (2) and (5) use only
(a) t-wise independence of the mask for uniform u, (b) Pr[u] <= 2 * 2^-k, (c) |O_u| >= r/3, (d) the factor
1/(1 - delta), (e) r^2 exp(-c0 t) -> 0 (times K). The Toeplitz replacement gives (a) with t = r/2^20,
(b) always, (c) with 3r/8, (d) by its success estimate, (e) trivially. So the third transfer item holds and
the condition recorded in row 31x is lifted (as a second AI audit, not as PROVEN).

Tests: `python3 audits/scripts/audit_hyperplane_ordered_pivot_matching_pass1.py` (27 s), output:

```
T1 ok: unmatched = max(0, max prefix deficit) on 20000 random scans
T2 ok: (4) holds pointwise on 16800 (g, u, X) triples; chain counts used: [1, 2, 3]
T3 ok: (1-p) F_u' identity exact and increment <= (4 (1-p) F_u' + E B)/o(u) on 270 (g, p, u)
   p = 0.250: independent model, list length 300: E[B] = 1.5422, Pr[B >= 1] = 0.6066
   p = 0.375: independent model, list length 300: E[B] = 1.9909, Pr[B >= 1] = 0.6656
   p = 0.500: independent model, list length 300: E[B] = 2.8650, Pr[B >= 1] = 0.7413
T4a ok: Pr[D_j > 0] <= exp(-j/50) for j <= 300 (largest ratio 0.520); tails of B below the union bound
T4b ok: variance of the sample mean <= 25/(4t) (200 populations, exhaustive subsets)
   Chebyshev: 16 * 25/(4t) = 100/t; needs t >= 200, that is r >= 200^4 = 1600000000
   r = 1e12: t = 1000, r^2 * 2 exp(-t/200) = 1.35e+22
   r = 1e16: t = 10000, r^2 * 2 exp(-t/200) = 3.86e+10
   r = 1e20: t = 100000, r^2 * 2 exp(-t/200) = 1.42e-177
T5a ok: for K = 1 the pointwise condition for all X is equivalent to (1) (400 cases, 123 positive)
T5b ok: m = 3: a total order serves at most 4 of the 8 sets X_S (bound m + 1 = 4); K >= 2.00
T5b ok: m = 4: a total order serves at most 5 of the 16 sets X_S (bound m + 1 = 5); K >= 3.20
T6 ok: increment of a monotone composition <= sum of primitive increments (300 compositions)
T7a ok: p H'(p) = E[selected pivotal] <= w H(p), H' <= 8w on [1/8, 1/4] (60 random DNFs, r = 10)
   w = 1, r = 4356: E_p T = 3.50e-03 at p0 - 1/(64w), 1 - E_p T = 4.74e-03 at p0 + 1/(64w); Hoeffding 0.1192 <= 1/8
T7b ok: for w <= sqrt(r)/66 the gap is >= 1/4 - 1/8 on an interval of length 1/(64w); density 8: c = 1/64
ALL TESTS PASSED
```

Limits of the tests: the concentration (3) is tested only in the fully independent model (the t-wise
independent case rests on the hand derivation); (4) is tested on r = 7 and r = 15 only.

A later pass should look at: a Monte Carlo check of E[B] on a real BCH-type matrix (build(ell, t) of the
row 31u script) with a list longer than t; whether (5) is of any use after round 22 (the refuting test has
no small order family, consistent with (5)).
