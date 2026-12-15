# Audit of proofs/MONOTONE_NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION_CHATGPT.md

## Pass 1 (2026-12-15, run 242, second AI audit)

Audited file: blob aabe6c8e7a, repository HEAD c53786d (last commit of the file: 8ec3177). Scope: the whole file
(93 lines, ChatGPT round 13), read line by line. Audited as proofs and rederived by hand: Section 1 (family
F_n, membership in NP, NP-hardness by padding, parameters, deficit), Section 2 (boundary-cover LP, its dual,
the min-max form, B_s <= 1 + Lambda_s by both routes, reduction of comparable pairs to critical edges),
Section 3 (random single-slice functions: B_s <= 2 and Lambda_s >= 2^(n/2 - o(n))), Section 4 (random maximal
chain for HALF-CLIQUE). Interfaces read: round 3 (proofs/CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md, Sections 1
and 2: M_s, Lambda_s, its dual, d_s; row 26c-34g) and the registry row R258 (audited in row 26c-27).
Cited and NOT read: Cavalar-Kumar-Rossman Theorem 2.19 (monotone bound for the Harnik-Raz function), Kardes
Theorem 3.2, Andrades, Amano-Maruoka. A fetch of arXiv 2012.03883, 2612.00464 and 2611.41792 was attempted in
this run and refused (unattended run, permission not granted); nothing about them is asserted here.
NOT audited: Section 5 (status) and the literature paragraph, the comparison paragraph of Section 1.

Verdict: second AI audit: no gap found (Sections 1 to 4). Section 1 is conditional on the cited CKR bound
log L_mon(H_r) >= c sqrt(r)/log r for prime r and on R258 (row 26c-27: no gap found, itself conditional on
CKR). Sections 2, 3, 4 rest on nothing outside the repository. No GAP, no ERROR, seven MINOR (remarks only; no
statement changed).

Findings by section.

- Section 1, parameters: OK. r <= 2 L^2 U^2 h + 2 and log r = 2 U + O(log U), so
  sqrt(r)/log r >= L U sqrt(h)/(2U + o(U)); the constant c_1 can be any number below c_*/2 (test T1: ratio
  >= 0.299 on the grid, limit 1/2). N r <= n/2, C(w,2) <= n/8, so the blocks fit. N = floor(n/(2r)) gives
  log N >= log n - 2 log L - 2 log U - log h - 2 - o(1); with the floor the constant C = 4 suffices (test T1).
  MINOR 1: L and U are real logarithms; "ceil(L^2 U^2 h)" is computable exactly only through rational
  approximations. Replacing L by ceil(log2 n) and U by ceil(log2 L) changes nothing in the proof and removes the
  issue.
  MINOR 2: h(n) <= U is used only for log r = Theta(U).
- Section 1, NP and NP-hardness: OK. The description of H_r (guess the polynomial, check >= k/2 distinct values
  and that their coordinates are 1) is the one of the citation as reported by the author; not compared with the
  source. Padding: v + floor(w/2) - k <= w because v <= floor(w/2); a clique of size floor(w/2) >= 2 contains no
  isolate and at most floor(w/2) - k universal vertices, hence >= k vertices of G; conversely a k-clique of G
  plus the universal vertices. n >= 16 v^2 gives floor(w/2) >= v. Test T1 (400 random instances).
- Section 1, lower bound: OK. Setting the graph block to 0 does not add gates or NOT gates and leaves
  OR_N H_r; R258 applies with t <= floor(log N).
  MINOR 3: the registry row R258 states "size >= L_mon(g) - floor(log2 N)"; the file writes "- t". Both are
  O(log n) and nothing depends on the difference.
  Deficit: with h = max(1, min(floor U, floor 2^(d/2))) one has log h + C <= d as soon as d >= 2C (test T1).
- Section 2: OK. a_g(e) is 0 or 1 for monotone g; projections make the primal feasible; LP duality (verified
  exactly, test T2: primal = dual for 64 pairs (f, test class)). Min-max form: a dual optimum v divided by its
  mass B is a distribution with maximal coverage exactly 1/B (test T2). d_s(N, P) = 0 uses that the constant 1
  belongs to M_s. B <= 1 + Lambda, primal route: on a critical edge 1 = sum a_g a_g(e) - sum b_g a_g(e) <=
  sum a_g a_g(e) and sum a_g = 1 + sum b_g since f(1^n) = 1 and every g in M_s has g(1^n) = 1. Dual route:
  mu = nu - (delta_1 - delta_0) has <mu, g> = <nu, g> - 1 in [-1, 0] for nonconstant g, 0 for g = 1, and
  <mu, f> = B - 1. Both routes verified exactly on every f of 3 variables and 14 functions of 4 variables, for
  two test classes (test T2). Path reduction: along a monotone path from x to y, f = 0 then 1, one critical
  edge, and g(y') - g(x') <= g(y) - g(x) (test T2).
  MINOR 4: the letters a_g denote both the edge increments a_g(e) and (in "f = sum a_g^+ g - sum a_g^- g") the
  coefficients of round 3; read the second as a_g, b_g of round 3.
  MINOR 5 (remark): B_s(f) <= n always (all projections; or the thresholds of the levels met by the boundary),
  so the demand "B_{n^c}(f) >= n/(log log n)^C" asks for the trivial maximum up to a polyloglog factor. In test
  T2 the inequality B <= 1 + Lambda is an equality in all cases when M is the set of all monotone functions
  (trivially: B = 1, Lambda = 0) and is strict (gap up to 2) for 6 of 14 functions with the small class.
- Section 3: OK. f is monotone for every sign pattern. A critical edge has its upper end on level w (then
  T_w separates it) or its lower end on level w (then T_{w+1} does): B <= 2 as soon as T_w, T_{w+1} are in M_s.
  Hoeffding with M' <= M terms: 2 exp(-(eta M)^2/(2 M')) <= 2 exp(-M eta^2/2). Number of circuits: at most
  (2 (n+s+2)^2)^s (s+1)(n+s+2) <= (n+s+2)^(4(s+1)), so C = 4. Union bound: 2 (Q+1) (2Q+2)^-2 < 1.
  <nu, f> = (1 + <nu, 1>)/2 because sigma (1 + sigma)/2 = (sigma + 1)/2. nu0 has total mass 0 and the same
  integrals against nonconstant monotone g and against f (f(0) = 0 needs w >= 1). mu has integrals in [-1, 0],
  value (1 + <nu,1> - 2 eta)/(4 eta) >= (1 - 3 eta)/(4 eta). Lambda_s is nonincreasing in s, hence the claim for
  polynomial s. Tested exactly with eta = max over ALL monotone tests: all 64 sign patterns for n = 4 and 40
  for n = 5 (test T3; at these sizes eta is large and the witness value is not informative, only feasibility
  and the value formula are tested). Arithmetic of eta at s = n^(log n): log2(1/eta) = n/2 - O(log^2 n)
  (test T3: ratio to n/2 is 0.88 at n = 2^10 and 0.9996 at n = 2^20).
  MINOR 6: "at any test size s covering the two thresholds" means s >= the monotone circuit size of T_w and
  T_{w+1} (O(n^2) by the elementary construction). The same hypothesis is needed in Section 4 for g_t.
- Section 4: OK. The pair (G_{T-1}, G_T) is a critical edge. The law of the ordering is invariant under vertex
  permutations, T is invariant, the group is transitive on edges: the added edge is uniform. Exact enumeration
  for m = 4, 5, 6 (test T4): each coordinate discrepancy is exactly 1/n; for m = 6 (triangle, n = 15) the best
  threshold already has advantage 279/1001 = 4.18/n. C(n-K, a)/C(n, a) <= (1 - K/n)^a <= exp(-aK/n) (test T4).
  MINOR 7: "for all sufficiently large m, K/n >= 1/5" holds exactly for every m >= 15 and every even m >= 6
  (it fails for m = 4, 5, 7, 9, 11, 13); a = 16 m < n needs m >= 34; from there
  Pr[F(G_{j0}) = 1] <= exp(-2.5 m) (test T4).

Tests run.

Command: python3 audits/scripts/audit_np_sharp_bound_boundary_dual_pass1.py (33 s, standard library). Output:

```
T1 parameters: block budget holds; deficit log n - log N - 2 log L - 2 log U - log h <= 2.000 (so C = 4 works with the floor);
   sqrt(r)/log r >= 0.299 * L sqrt(h) on the grid (limit 1/2 as log r ~ 2U)
T1 padding reduction CLIQUE(G, k) <-> HALF-CLIQUE_w: 400 random instances agree
T2 n = 3, tests = all monotone: 18 functions f, B = 1 + Lambda for 18 of them, max gap 1 + Lambda - B = 0
T2 n = 3, tests = projections+thresholds+conjunctions: 18 functions f, B = 1 + Lambda for 18 of them, max gap 1 + Lambda - B = 0
T2 n = 4, tests = all monotone: 14 functions f, B = 1 + Lambda for 14 of them, max gap 1 + Lambda - B = 0
T2 n = 4, tests = projections+thresholds+conjunctions: 14 functions f, B = 1 + Lambda for 8 of them, max gap 1 + Lambda - B = 2
T2 path reduction: unique critical edge on every monotone path, coverage does not increase
T3 n = 4: 64 slice functions: boundary inside levels w, w+1 (B <= 2), witness mu feasible, value formula exact; LP Lambda >= witness in 9 cases (largest Lambda seen 0, witness -1/4, eta 2/3)
T3 n = 5: 40 slice functions: boundary inside levels w, w+1 (B <= 2), witness mu feasible, value formula exact; LP Lambda >= witness in 0 cases (largest Lambda seen -, witness -, eta -)
   n = 1024: log2 eta <= -451.4 = -n/2 + 60.6; log2(1/eta)/(n/2) = 0.8817
   n = 4096: log2 eta <= -1964.2 = -n/2 + 83.8; log2(1/eta)/(n/2) = 0.9591
   n = 16384: log2 eta <= -8081.0 = -n/2 + 111.0; log2(1/eta)/(n/2) = 0.9864
   n = 65536: log2 eta <= -32625.8 = -n/2 + 142.2; log2(1/eta)/(n/2) = 0.9957
   n = 1048576: log2 eta <= -524071.4 = -n/2 + 216.6; log2(1/eta)/(n/2) = 0.9996
T4 m = 4 (n = 6, k = 2): added edge uniform (each coordinate discrepancy exactly 1/n = 1/6); max_t Pr[T = t] = 1 at t = 1, ratio to 1/n: 6.00
T4 m = 5 (n = 10, k = 2): added edge uniform (each coordinate discrepancy exactly 1/n = 1/10); max_t Pr[T = t] = 1 at t = 1, ratio to 1/n: 10.00
T4 m = 6 (n = 15, k = 3): added edge uniform (each coordinate discrepancy exactly 1/n = 1/15); max_t Pr[T = t] = 279/1001 at t = 6, ratio to 1/n: 4.18
T4 K/n < 1/5 exactly for m in [4, 5, 7, 9, 11, 13]; a = 16 m < n and K/n >= 1/5 from m = 34; then Pr[F(G_j0) = 1] <= exp(-2.5 m)
ALL TESTS PASSED
```

Limits of the tests: the separation of Section 3 is asymptotic; no sign pattern with a large Lambda was
exhibited (at n = 4, 5 the bound is vacuous). m = 4, 5 in T4 are degenerate (k = 2: the first edge is a clique).
Section 1 was tested only at the level of parameters and of the padding; no circuit was built.

A later pass should look at: Theorem 2.19 of arXiv 2012.03883 against the description of H_r used here (prime
field, parameters k and c, the ">= k/2 distinct values" condition) in a run where the page can be read; an
exact small case of Section 3 with a restricted test class where Lambda is large while B = 2.
