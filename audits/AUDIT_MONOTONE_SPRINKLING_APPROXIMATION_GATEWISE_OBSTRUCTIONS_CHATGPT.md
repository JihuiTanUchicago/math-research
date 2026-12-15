# Audit of proofs/MONOTONE_SPRINKLING_APPROXIMATION_GATEWISE_OBSTRUCTIONS_CHATGPT.md

## Pass 1 (2026-12-15, run 250, second AI audit)

Audited file: blob 1504c9db53, repository HEAD 5e57c9d (last commit of the file: b6fb0ea). Scope: the whole
file (128 lines, ChatGPT round 25), read line by line. Audited step by step: Section 1 (the equivalence
remark), Section 2 (fixed-added-coordinate theorem (1)), Section 3 ((2), (3), the exact-representation
obstruction), Section 4 (the four examples), Section 5 ((4), (5), (6), product rules, telescoping), Section 6
(homomorphism, strip sum identity). NOT audited: the properties of the round-22/23 matrices (hypotheses:
every t columns independent, success probability >= 1-delta uniformly in e, u, p); the round-24 theorem
itself (audited in run 78, audits/AUDIT_MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md; its Sections
1 and 2 were reread here for the interface: the class of primitives, guards a_j <= b_j, w = max (b_j-a_j+1),
the certificate bound C, the sprinkling step and the density integration); "milestone B" (definition outside
the file); Section 7 and the literature (not opened).

Verdict: second AI audit: no gap found. Theorem (1) is conditional on the matrix hypotheses exactly as the
round-24 theorem. No GAP, no ERROR, four MINOR.

Findings.

- Section 1, equivalence remark: OK. Forward: d(g) <= d(gtilde) + polyloglog/n and round 24 for gtilde.
  Reverse: the constant-zero outer function has d = 0 (its certificate condition is vacuous).
- Section 2, theorem (1): OK. Given e = i, u is uniform on the affine hyperplane u M_i = 1; for a set T' of at
  most t-1 other columns, M_i together with T' is independent, so (u M_j)_(j in T') is uniform given
  u M_i = 1, and the availability indicators are independent Bernoulli((1-p)/2) (test T1, exact, with the
  control that t other columns are too many). The sprinkled set lies in H_u - X and never contains i. The
  saturation step is the deterministic step of round 24 (|X cap B_j| >= a_j - 1 holds whether or not
  i is in B_j). The density integration is done for each fixed u with u M_i = 1 and p uniform, so it is valid
  given e = i (test T1). Explicit form: E[h(Y)-h(X) | e = i] <= [8q + J exp(-c r)]/(1-delta) with
  q = K (w + ln(C+1))/(alpha r). The last step needs Pr[success | e = i] >= 1-delta for every i, which is
  the "uniformly in e, u, p" form of the hypothesis (stronger than the averaged form used in round 24; it is
  stated in the theorem, MINOR 1).
- Section 3, (2), (3): OK. Delta a_i = 1[e = i] because X_e = 0; Pr[e = i | success] =
  (1/r) Pr[success | e = i]/Pr[success]; ell_i = Pr[e = i](1 - Pr[Delta h_i = 1 | e = i]); the events are
  disjoint in i (test T2, exact). The J-dependence of epsilon_r is J exp(-Omega(r)) (MINOR 2).
- Section 3, exact-representation obstruction: OK. A certificate index j at the input {i} has
  g_j({i}) = 1, hence a_j <= 1 and b_j <= a_j + w - 1 <= w; the input [r] - {i} has |B_j| - 1 > w points in
  B_j as soon as beta r > w + 1, so g_j = 1 there. The case of an empty certificate (constant-one outer
  function) gives the same contradiction. Test T2: 3000 random compositions.
- Section 4: OK. d0(x_i AND x_j) = (2/r) E[p/2] = 3/(8r), d0(x_i OR x_j) = (2/r)(1 - 3/16) = 13/(8r) (needs
  the columns i, j independent, i.e. t >= 2); both losses are 5/(8r). Test T3: exact at fixed p. The constant
  examples and the singleton-law example are immediate.
- Section 5: OK. Q(x, z) = Q_0(x) + I(x) z for z in {0,1}; (4) by substitution; (5) by cases. On
  I_X = 0, I_Y = 1: Q_0(X) <= Q_0(Y) = 0, so Q_1(X) = Q_0(X) = 0 and Q_1(Y) = 1. On I_X = 1, I_Y = 0:
  Q_1(Y) >= Q_1(X) = 1, so Q_0(Y) = 1 while Q_0(X) = 0. Hence Pr[I_X != I_Y] <= d(Q_0) + d(Q_1) and (6).
  Product rules: algebra. Telescoping: each hybrid replaces all uses of one gate; the context is the
  current hybrid. Test T4: all of this on random DAGs with fan-out, exactly.
- Section 6: OK. Off the interval both arguments are the same constant c and c op c = c. At weight j exactly
  j starts a in [1-w, j-w] put the strip strictly below j and exactly w starts in [j-w+1, j] contain j; all
  of them lie in [1-w, r] for 0 <= j <= r. Clipping an interval to [0, r] does not change the function, so
  there are no edge cases (MINOR 3). Test T5: exact.

MINOR.

1. Section 2: the theorem needs the success probability bound conditional on each e = i (it is stated:
   "uniformly in e, u, p"); round 24 used only the averaged bound. Whoever checks the round-22/23 notes
   should check the uniform form. Explicit constant: [8q + J exp(-c r)]/(1-delta).
2. Section 3: epsilon_r = O((w + ln(C+1))/r) + J exp(-Omega(r)); the factor J is omitted in the display
   (harmless for polynomial J, which is assumed there).
3. Section 6: "can be clipped, with constant or threshold edge cases": clipping the interval to [0, r]
   gives the same function S_{a,b}(h) on the cube; the identity is exact for all r+w starts without any
   edge case.
4. Section 3, obstruction: the word "nonconstant" is not needed, and the quantitative hypothesis is
   beta r > w + 1 (not only "large r").

Tests. `python3 audits/scripts/audit_sprinkling_gatewise_obstructions_pass1.py` (2 s). Output:

    T1 given e = i the availability indicators on any t-1 = 2 other columns are independent Bernoulli((1-p)/2): 168 (i, set) cases exact; on t = 3 other columns this fails in 56 cases (control); E[h(Z)-h(X) | e=i] <= 4q: 12 cases, max ratio 0.128
    T2 Delta a_i = 1[e=i]; conditioned marginal of e in [(1-delta)/r, 1/(r(1-delta))]; ell_i = Pr[e=i](1 - Pr[Delta h_i = 1 | e=i]) and sum ell_i >= 1 - eps exactly: 6 laws OK; exact-representation obstruction: 3000 random compositions (r = 6, |B_j| >= w+2), h({i}) = 1 implies h([r]-{i}) = 1 in all 3075 accepting cases
    T3 d0(x_i) = 1/r, d0(x_i AND x_j) = p/r, d0(x_i OR x_j) = (2-p)/r at fixed p (so 3/(8r), 13/(8r) after averaging p; losses 5/(8r)): 336 (matrix, p, pair) cases exact
    T4 context identity Q = Q0 + I z with fan-out, (4) = (5) = exact loss, switching states force an increase of Q1 resp. Q0, Pr[I_X != I_Y] <= d(Q0)+d(Q1), (6), product rules: 450 replacements on random DAGs under the success-conditioned law (context switches with positive probability in 91); telescoping over 150 replacement sequences exact
    T5 S_{a,b}(h1 op h2) = S_{a,b}(h1) op S_{a,b}(h2); sum over the r+w starts = |x| + w h(x) on the whole cube; clipped strips are the same functions; averaged discrepancy = (1 + w d(h))/(r+w) exactly under the success-conditioned law: 40 cases OK
    ALL TESTS PASSED

Limits of the tests: tiny matrices (k = 3, 4; r = 6 to 8), not round-22 matrices; inequality (1) itself is
asymptotic and is not tested (only its two ingredients that differ from round 24: independence given e = i
and the integration given e = i); in T2 the functions h_i are arbitrary monotone functions, so T2 tests the
bookkeeping of (2), (3), not the bound epsilon_r.

A later pass should look at: the uniform-in-e success bound in the round-22/23 notes; a numerical instance of
(1) at moderate r (Monte Carlo) for a composed test.
