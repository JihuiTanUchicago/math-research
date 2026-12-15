# Audit of proofs/MONOTONE_HYPERPLANE_BIDIRECTIONAL_ADAPTIVE_SPRINKLING_CHATGPT.md

## Pass 1 (2026-12-15, run 252, second AI audit)

Audited file: blob 9122301655, repository HEAD 814bb23 (last commit of the file: 61c525d). Scope: the whole
file (124 lines, ChatGPT round 29), read line by line. Audited step by step: Section 1 (the two density
shifts (1) and their variants from the other endpoint), Section 2 (statement, availability (a), upward
saturation (b), downward saturation (c), assembly (d), the corollary for pure-probe compositions),
Section 3 (crossed evaluations), Section 4 (guards, theorem (3), both signed inequalities), Section 5
(combination (4) with round 28), Section 6 (the pointwise example: construction, both obstructions,
certificate sizes, the O(1/r) average bound). Interfaces reread: round 24 Section 1 (definition of a strip
probe: globally monotone function of all bits with two guards on B), round 28 Section 3 (adaptive
certified-pivot theorem, audited in run 249, row 31ao), round 20 Section 4 (group-weight theorem, audited in
run 239, row 31u), round 22/23 parameters (k = floor(r/1000), resp. K <= R/2048; row weights in
[3r/8, 5r/8]). NOT audited: the existence and properties of the round-22/23 matrices (hypotheses: every t
columns independent, t >= rho r, row weights, failure bound delta); Bazzi's theorem (paper not opened; used
only through round 28); Section 7 (status and literature).

Verdict: second AI audit: no gap found. Sections 1 to 4 and 6 are conditional only on the matrix hypotheses
(Section 6 also on the round-20 proof, reread); Section 5 also on Bazzi's theorem through round 28. No GAP,
no ERROR, five MINOR.

Findings.

- Section 1, (1): OK. For fixed u, e the set Zplus is a (p + (1-p) eta)-thinning of H_u and
  p + (1-p) eta <= p + eta; F nondecreasing; 4 int_{1/4}^{1/2} [F(p+eta) - F(p)] dp =
  4 [int_{1/2}^{1/2+eta} F - int_{1/4}^{1/4+eta} F] <= 4 eta (valid for every eta, the two windows may
  overlap). Zminus is a p(1-eta)-thinning with e present and p(1-eta) >= p - eta. The variants from the
  other endpoint are the same computation with e present, resp. absent. Test T1 (exact, all four shifts).
- Section 2 (a): OK. Under Q0 given e = i, the values (u M_j) for j in a set S not containing i with
  |S| + 1 <= t are independent fair bits (the columns of S and i are independent, u is uniform on an affine
  hyperplane). After fixing the masks and coins of the at most q queried coordinates, any L <= t-q-1
  residual coordinates have independent fair masks and independent coins: selected with probability
  p/2 >= 1/8, available inside with probability (1-p)/2 >= 1/4. L = min(|B \ {i}|, t-q-1) >=
  min(beta r - 1, rho r/2 - 1). Hoeffding for each of the two counts, union over the J probes of the realized
  transcript. The bound is uniform in (i, p, seed, transcript), hence holds after averaging; no union over
  transcripts. Reading note: the probes may depend on the transcript, which is fixed by the conditioning.
- Section 2 (b): OK. Probe true at Y gives |Y_B| >= a (lower guard), |X_B| >= a - 1; w+1 additions give
  >= a + w >= b + 1 because b - a + 1 <= w. Raw one-bits of the certificate are in X (e excluded). The
  frozen input (queried bits at their values, additions on residual bits only) has the same residual part as
  Zplus, is accepted by h_minus, hence by g_tau, hence g(frozen) = 1 and g(Zplus) = 1 by monotonicity.
  Test T2 (the +1 is needed: control).
- Section 2 (c): OK, dual. Probe false at X gives |X_B| <= b, |Y_B| <= b + 1, w+1 deletions give
  <= b - w <= a - 1. Test T2.
- Section 2 (d): OK. Conditionally on a Good covered critical pair the fresh coins saturate with probability
  >= 1/2, so Pr_Q0[Good, critical, UP] <= 2 E_Q0[g(Zplus) - g(X)] <= 8 eta, same for DOWN; total
  16 eta + J exp(-c r), then the factor 1/(1-delta). The law of Zplus, Zminus does not depend on the
  transcript, so (1) applies as stated. Chernoff with K = 16: test T6 (MINOR 1).
- Section 2, pure-probe corollary: OK (envelope = g itself, no raw bits, every critical pair UP-covered with
  C1 probes or DOWN-covered with C0 probes).
- Section 3: OK. A positive certificate at (X, v_Y) has its raw part inside X, so it avoids e, and it is a
  certificate at (Y, v_Y) with the probes true at Y; dually for Rstar = 0. Uncovered edges have
  G(X, v_Y) = 0, G(Y, v_X) = 1, hence the robust raw pivot by monotonicity in v. Test T3 (exhaustive, r = 7).
- Section 4: OK. U_j <= g_j <= L_j, g_low <= g <= g_high; both signed inequalities hold pointwise on every
  edge; at a gap state w additions (resp. deletions) per certificate probe saturate because the state V
  itself satisfies the guard (no +1 needed). The shift used is the variant of (1) from the same endpoint:
  for h = g_high the gap at X, for h = g_low the gap at Y; either certificate bound serves either gap.
  Test T4.
- Section 5: OK as a combination. Round 28 Section 3 proves, for the same query model with q <= t-1,
  Pr[C_i = 1 | U_i = 1, X_i = 0] <= Pr[C_i = 1 | U_i = 0, X_i = 0] + 2 epsilon and then the term 16/r;
  this is what is quoted. epsilon <= r^-3: m^2.2 2^(-sqrt(T)/10) with m = (2r+1)^(L+1) and
  L = floor(sqrt(T)/(100 log_2(2r+2))) is at most (2r+1)^2.2 2^(-0.078 sqrt(T)), T = Theta(r). (4) is the
  union bound over the three kinds of covered critical pairs plus the residual.
- Section 6, construction: OK. q a <= r/8 and q a >= r/8 - q >= k - 1; H_u spans ker(u) (a column in
  H_u and O_v for every other nonzero v), so X can contain a basis; |H_u \ X| >= r/4; every B_A has weight
  exactly b = (q/2) a on X; J = binom(q, q/2) <= 2^q <= r; at most 2^q terms of at most 2^q conjuncts;
  every term nonempty. h_A is a width-one strip probe on B_A in the round-24 sense (MINOR 2).
- Section 6, obstructions: OK. Forward: a probe is true after the additions iff its A meets the hit set D;
  for every E with |E| <= l the complement of D union E has >= q/2 groups, so the term E contains a false
  probe. Backward: every A disjoint from D keeps weight b and e0, so the term E = D is true. Exact
  thresholds: test T5 (MINOR 5).
- Section 6, certificates: OK. A positive certificate has >= b ones (some probe must be true on its minimal
  completion); a negative certificate S must leave some probe at weight <= b on the maximal completion, so
  |S| >= min |B_A| - b. Test T5 (exact minimum certificates for q = 4).
- Section 6, average bound: OK with MINOR 3. For e != e0: g(Y) - g(X) = g_c(Y) - g_c(X) with c = X_e0,
  at most the sum of the two nonnegative increments. Each g_c is monotone in the q group counts and ignores
  e0. The round-20 proof (reread line by line) applies with one ignored coordinate: for a good u, e is
  uniform on O_u; an outside e in group j gives A_j(p) <= 4 B_j'(p) + exp(-h_j/8); e = e0 gives zero for
  g_c; sum_j h_j B_j'(p) = dF/dp for F the acceptance curve of g_c on H_u (e0, if inside, has zero
  influence). Groups have size r/q + O(1) >= C log r. Total: 2 (144 + o(1))/r + 1/r before conditioning.

MINOR.

1. Section 2: explicit constants K = 16 and 16 eta + J exp(-c r); Good and (1) are statements about Q0.
2. Section 2 / 6: "strip probe" must be read as in round 24 (function of all bits, guarded on B). With the
   narrower reading "function of x_B only", h_A of Section 6 would be a probe of width two on B_A + e0.
3. Section 6: round 20 is stated for a partition of [r]; the proof covers disjoint large groups plus ignored
   coordinates (written out above).
4. Section 6: only k - 1 <= q a is needed; "k <= r/1000" is the round-22 choice.
5. Section 6: the forward obstruction holds for additions inside or outside H_u (not e0); exact thresholds
   q/2 - l + 1 groups (forward) and l + 1 groups (backward).

Tests. `python3 audits/scripts/audit_bidirectional_adaptive_sprinkling_pass1.py` (6 s). Output:

    T1 the four shifts of (1) (from X up, from Y down, from Y up, from X down) are in [0, 4 eta], exact: 384 cases OK, max ratio to 4 eta = 0.134
    T2 Section 2 (b): w+1 additions in each certificate probe force the envelope to accept without e: 3246 certificates OK; (c): w+1 deletions force it to reject with e present: 2604 certificates OK
       controls with only w modifications per probe: saturation above b_j fails in 138 cases, below a_j in 361 cases (the +1 pays for e in B_j)
    T3 Section 3 exhaustive on 40 mixed functions (r = 7): 4190 critical edges; Qstar = 1 on 3478 (certificate without e), Rstar = 0 on 3693 (certificate without e), robust raw pivots 336 (G(X,v) = 0, G(Y,v) = 1 for every v between)
    T4 Section 4: g_low <= g <= g_high and both signed pointwise inequalities on 138240 edges of 60 mixed circuits; gap states: w additions force g_low = 1 (5631 certificates), w deletions force g_high = 0 (3003 certificates); control with w-1 additions fails to saturate in 3727 cases
    T5 Section 6, group level: (q, l, J, terms, least number of groups to add to for g = 1, least number of groups to delete from for g = 0) = [(4, 1, 6, 5, 2, 2), (8, 2, 70, 37, 3, 3), (12, 3, 924, 299, 4, 4)]
       coordinate level (q = 4, l = 1, a = 2, r = 21): g(X) = 0, g(Y) = 1; least number of added coordinates other than e0 (inside or outside) making g(X+) = 1: 2; least number of deleted selected coordinates making g(Y-) = 0: 2; c1(Y) = 7 >= b = 4; c0(X) = 10 >= min|B_A| - b = 6
    T6 Chernoff step with K = 16: P[Bin(alpha r, eta) <= w] <= 1/(2C) in 130 parameter triples (alpha r from 200 to 20000, w <= 30, C <= 10^6); max of 2C * tail = 3.04e-05
    ALL TESTS PASSED

Limits of the tests: T1 uses two tiny matrices (k = 4, r = 8, t = 3 and k = 3, r = 7, t = 2) and 24 random
monotone functions; T2 to T4 test only the deterministic saturation steps and pointwise inequalities (random
probes with random monotone interiors depending on all bits, random monotone outer DNF in probe and raw bits),
not the probabilistic statement (2) or (3); the event Good is not tested; T5 is the Section 6 function at
group level for q = 4, 8, 12 and at coordinate level only for q = 4 (r = 21, not a round-22 matrix: the
obstruction is purely combinatorial); the O(1/r) average bound of Section 6 is checked by hand only; T6 is
floating point. Bazzi's theorem and Section 5 are not tested.

A later pass should look at: an exact computation of Pr_Q0[covered critical pairs] against 16 eta on a small
matrix with an AND of overlapping thresholds; a simulation of d0 for the Section 6 function on a random
Toeplitz matrix of moderate size; whether later rounds use (3) with a certificate bound that holds only at
gap states.
