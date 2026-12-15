# Audit of proofs/MONOTONE_SHARED_MATRIX_CODE_CONTRACTION_CHATGPT.md

## Pass 1 (2026-12-15, run 242, second AI audit)

Audited file: blob ce62fb020b, repository HEAD c53786d (last commit of the file: 8ec3177). Scope: the whole file
(93 lines, ChatGPT round 18), read line by line. Audited as proofs and rederived by hand: Section 2 (random
k x r matrix with distance > r/4 and dual distance > a; hypotheses of the cited theorem), Section 3 (dual-rail
shared description, global monotonicity, restriction, AND form of R258), Section 4 up to "QED" (parameters and
deficit), Section 5 (general transfer lemma, E_up), Section 6 (contraction/deletion lemma, its application,
the truncation remark). Interfaces read: round 17 (proofs/MONOTONE_MATROID_NEGATION_TRADEOFF_CHATGPT.md: the
duality paragraph, line 65, and the form of the cited bound, line 40), registry row R258 (row 26c-27), round 3
(row 26c-34g) for Lambda_s.
Cited and NOT read: Theorem 4.3, Definition 4.2, Lemma 4.1 of Cavalar, Fabris, Mukhopadhyay, Srinivasan,
Yehudayoff (arXiv 2512.19515). It is used in the form quoted in round 17: for a full-row-rank k x r matrix
with code distance > d0 > 2k and dual distance > t0, L_mon(h_M) >= (c d0/(k sqrt(t0)))^(sqrt(t0)/(b log r)).
NOT audited: the last paragraph of Section 4 (Lambda_s >= (1 - o(1)) N "by the same minimax and telescoping
argument as round 17"): round 17 has no audit, and this bound is not a consequence of R258 when N is not a
power of two; only its two reduction sentences (restriction of a fractional representation, push-forward of a
dual measure) were checked and are correct. Section 7 (literature) not audited.

Verdict: second AI audit: no gap found (Sections 2 to 6, main theorem of Section 1), conditional on Theorem 4.3
of arXiv 2512.19515 in the quoted form and on R258. The Lambda_s paragraph of Section 4 is conditional on the
unaudited round 17. No GAP, no ERROR, six MINOR (remarks only; no statement changed).

Findings by section.

- Section 2: OK. Primal: for v != 0, v^T M is uniform; Pr[Bin(r, 1/2) <= r/4] <= exp(-r/8) (Hoeffding;
  compared with the exact tail for r <= 400, test S1); 2^k exp(-r/8) -> 0 because r/k ~ C sqrt(a)/4. A nonzero
  v with v^T M = 0 would have weight 0, so the same event gives full row rank. Dual: a fixed nonempty set of
  columns has a uniform sum; sum_{i <= a} C(r, i) <= (a+1)(e r/a)^a (test S1, all a <= r < 60); the exponent is
  -4 a log a + (a/2) log a + a log log a + O_C(a) -> -infinity. Hypotheses of the cited theorem: dist > r/4 >=
  floor(r/5) = d0, dual dist > a = t0, d0 > 2k, d0/(k sqrt(a)) -> C/20.
  MINOR 1: with C = 100 both union bounds are below 1 and all side conditions hold from a = 8 on (test S1);
  how large C must be is fixed by the unread constant c of the citation (C/20 > 2/c is enough for
  log L_mon >= sqrt(a)/(b log r)).
  The Monte Carlo part of S1 (toy sizes) confirms the two union bounds in their exact binomial form.
- Section 3: OK. Monotonicity in all bits, case by case: B = 1 is upward closed and gives F = 1; from a
  complete contradiction-free description, raising any description bit gives B = 1, raising data bits only is
  the monotonicity of h_M in x; an incomplete contradiction-free description has F = 0. Verified exhaustively
  for k = 2, r = 3, N = 2 (2^18 inputs, test S2), together with "valid description gives AND_N h_M". Rank is
  indeed not monotone in the matrix entries (I_2 against the all-ones matrix).
  MINOR 2: the sentence "B overrides incomplete descriptions even when they also contain a missing pair" is
  what the formula B OR (A AND ...) does; it is needed for monotonicity (a description with one missing pair
  and one contradictory pair lies above incomplete ones and below nothing that is rejected).
  MINOR 3: the depth bound O(log^2 r) for rank over F_2 with the matrix as input is classical (rank is in NC^2);
  Lemma 4.1 of the citation was not read and is not needed beyond this.
  AND form of R258: the dual circuit (swap AND/OR and the constants, keep NOT) computes 1 - F(1 - x) with the
  same gates (test S3, 300 random circuits); AND_N h_M becomes OR_N h_M^d and L_mon(h_M^d) = L_mon(h_M).
  MINOR 4: as in row 31aa, the registry row R258 has "- floor(log2 N)" where the file writes "- T"; immaterial.
- Section 4: OK. log a = 2(log L + log U + log H) = Theta(U) since H <= U, so k = Theta(L^2 U^3 H^2),
  r = Theta(L^3 U^4 H^3), sqrt(a)/log r = Theta(L H). N >= n/(2r) for large n, so
  log N >= log n - 3 log L - 4 log U - 3 log H - O(1) and log L = log log n + o(1), log U = log log log n + o(1).
  H = 2^min(floor(d/6), floor(log U)) gives 3 log H <= d/2. Test S4 (the O(1) is about 9.7 for C = 100).
  MINOR 5: "sufficiently large n" is large: 2kr = polylog(n) < n/2 with C = 100 needs n beyond 2^200 on the
  test grid; the statement is asymptotic and correct as such.
- Section 5: OK. Same case analysis as Section 3 with E(d, .) in place of h_M; E_up(d, .) is monotone, equals
  E(d, .) when that is monotone, and has certificates y. Test S6 (40 random evaluators, three outer functions).
- Section 6, lemma: OK. Functionals on F^k/span(S) are the phi vanishing on S; the codeword of phi != 0 is
  nonzero (full row rank), has weight >= d, vanishes on S and loses at most e < d ones on T: the surviving
  columns span the quotient (dimension k - c) and the distance is >= d - e. A quotient dependency among j >= 1
  surviving columns lifts to a nonzero dependency on them and at most c columns of S: j + c >= d*. Brute force:
  1500 random instances with k <= 5, r <= 10 (test S5), equality attained often in both bounds.
  MINOR 6: the hypothesis c < d* is used only to make S independent; for an independent S of any size the two
  bounds hold as stated (the dual one may be vacuous).
- Section 6, application: OK. dist > r/4 - floor(r/16) >= 3r/16 > floor(r/8) = d'; dual dist >= a + 1 -
  floor(a/2) > floor(a/2) = t'; k - |S| = Theta(k); d'/((k - |S|) sqrt(t')) >= about C sqrt(2)/32. Setting S to
  1 and T to 0 in h_M gives the spanning predicate of the quotient (test S5). Truncation remark: fewer than
  k - c columns cannot span, so for D < k - c the function is [weight > D] (test S5).

Tests run.

Command: python3 audits/scripts/audit_shared_matrix_code_contraction_pass1.py (12 s, standard library). Output:

```
S1 k = 4, r = 16: Pr[dist <= 4] = 0.4495 <= union bound 0.5761; Pr[dual dist <= 2] = 1.0000 <= union bound 8.5000
S1 k = 5, r = 24: Pr[dist <= 7] = 0.6302 <= union bound 0.9907; Pr[dual dist <= 3] = 1.0000 <= union bound 72.6250
S1 k = 10, r = 12: Pr[dist <= 2] = 1.0000 <= union bound 19.7307; Pr[dual dist <= 3] = 0.2480 <= union bound 0.2910
S1 k = 9, r = 14: Pr[dist <= 3] = 1.0000 <= union bound 14.6588; Pr[dual dist <= 3] = 0.6105 <= union bound 0.9160
   a = 2^2: k = 32, r = 1600, log2(primal bound) = -257, log2(dual bound) = 10.7, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   a = 2^3: k = 96, r = 6789, log2(primal bound) = -1.13e+03, log2(dual bound) = -3.46, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   a = 2^4: k = 256, r = 25600, log2(primal bound) = -4.36e+03, log2(dual bound) = -58.5, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   a = 2^6: k = 1536, r = 307200, log2(primal bound) = -5.39e+04, log2(dual bound) = -655, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   a = 2^8: k = 8192, r = 3276800, log2(primal bound) = -5.83e+05, log2(dual bound) = -4.32e+03, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   a = 2^10: k = 40960, r = 32768000, log2(primal bound) = -5.87e+06, log2(dual bound) = -2.41e+04, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   a = 2^16: k = 4194304, r = 26843545600, log2(primal bound) = -4.84e+09, log2(dual bound) = -2.88e+06, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   a = 2^24: k = 1610612736, r = 164926744166400, log2(primal bound) = -2.97e+13, log2(dual bound) = -1.2e+09, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   a = 2^40: k = 175921860444160, r = 4611686018427387904000, log2(primal bound) = -8.32e+20, log2(dual bound) = -1.39e+14, d0/(k sqrt a) = 5.00 (C/20 = 5), d0 > 2k: True
   with C = 100 all conditions hold on this grid from a = 8
S2 shared-description function, k = 2, r = 3, N = 2: monotone in each of the 18 bits on all 2^18 inputs; valid descriptions give AND_N h_M; rank not monotone in matrix entries (I_2 -> J_2)
S3 duality: 300 random circuits with NOT gates, dual circuit computes 1 - F(1 - x) (same gates, same NOTs)
S4 parameters (C = 100): log n - log N - 3 log log n - 4 log log log n - 3 log H <= 9.70 on the grid (an O(1) depending on C); sqrt(a)/log r >= 0.153 L H
S5 contraction/deletion lemma: 1500 random instances (k <= 5, r <= 10): full rank k - c, dist >= d - e (equality 1135 times), dual dist >= d* - c (equality 1241 times); quotient predicate = restriction; truncation remark
S6 general transfer: E_up monotone, equal to E when E(d, .) is monotone; shared-description function monotone for 40 random evaluators and three outer functions
ALL TESTS PASSED
```

Limits of the tests: in the Monte Carlo rows of S1 several union bounds exceed 1 (vacuous rows); the equality
counts of S5 include the trivial cases c = 0 or e = 0. No matrix with the asymptotic parameters of Section 2
was produced (the file claims existence only).

A later pass should look at: Theorem 4.3 / Definition 4.2 of arXiv 2512.19515 against the form used here
(strict inequalities, d0 > 2k, exponent sqrt(t0)/(b log r)), together with rows 26c-34b and 31u; round 17
(proofs/MONOTONE_MATROID_NEGATION_TRADEOFF_CHATGPT.md), which has no audit and carries the Lambda_s paragraph.
