# Audit of proofs/CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md

## Pass 1, 2026-12-14 (second AI audit, run 221, second unit; checklist row 26c-34g)

- Audited blob: 6811c569bb (before the auditor revision), HEAD 5f47ee8. Author: ChatGPT session, round 3. No
  registry row.
- Scope: whole file, 84 lines, read line by line; Sections 1 to 5 rederived by hand. NOT checked: Kardes Lemma 5.1
  and Theorem 5.2 (arXiv 2612.00464 according to this note; not opened), Andrades, Beimel-Weinreb, Fischer's
  inverter (classical, not rederived), existence of polynomial monotone sorting networks (classical). The
  state-to-cut theorem is an input (run 219).
- Findings by section:
  - Section 1, LP: OK. Feasible for s >= n (monomials are a basis), bounded below by 0, so the minimum exists;
    evaluating at 1^n gives sum a_g = sum b_g + f(1^n).
  - Theorem (i): OK. f = sum_(i<K) B_i - sum_(i=1..K-1) A_i from the rank-budget note (row 26c-34f); repeated
    functions only add their coefficients; negative mass <= K - 1.
  - Theorem (ii): OK. Checked: (a) Hoeffding: the scaled average deviates by more than eps/2 with probability at most
    2 exp(-J eps^2/(2 K^2)) = 2 exp(-C (n+1)/2) (mass <= K); the union bound over 2^(n+1) events is below 1 for
    C >= 4. (b) 0 <= Vhat <= a holds exactly, so ell = floor(a/h) <= K - 1 because (K-1)/(1 - 1/(25K)) < K is
    equivalent to 1/25 < 1. (c) thresholds of Uhat, Vhat are cardinality thresholds on J Boolean outputs with integer
    cutoffs. (d) region i: f = 0 gives Uhat < ih + 1 - 3 eps, f = 1 gives Uhat >= ih + 1 - eps; the cutoff
    ih + 1 - 2 eps separates. (e) ell boundary predicates need ceil(log2(ell + 1)) <= t NOT gates. (f) a = 0 and
    K = 1 are covered (f = U is monotone, one region). The argument does not need K to be a power of 2.
    Consistency check added by the auditor: with the class of ALL nonzero monotone functions, (i) and (ii) (with
    exact U, V) force Lambda(f) = maximal number of 1 -> 0 changes of f along a chain (Markov's parameter);
    confirmed by exact linear programming for all 256 functions of 3 variables (T4, T5).
  - Section 2, dual: OK (standard form; tested: the dual solution extracted from the optimal basis is feasible and
    has the same value, T4, T6). Zero-mass normalisation: OK (only the constant 1 does not vanish at 0^n; f(0^n) = 0).
    Ratio formula: OK for nonconstant monotone f (tested on 35 instances with Lambda > 0: the normalised parts of the
    optimal witness have d(P,N) = 0, d(N,P) > 0 and ratio = Lambda).
    Robust corollary: OK; needs f nonconstant monotone (f(1^n) - f(0^n) = 1), as the text says in its last
    sentence. Tested on 2395 random pairs; controls: without the correction alpha (delta_1 - delta_0) the bound
    exceeds Lambda on 47 of 1195 pairs, so the test has power.
    Milestone paragraph: arithmetic OK (alpha -> 0, so Delta - alpha >= Delta/2 eventually).
  - Section 3: OK. MINOR: this recovers the round 2 inequality (2) only for nonconstant monotone f (the direct
    proof of round 2 holds for every Boolean f), and with Lambda taken at component size 3s + 2 where s bounds
    M_K(f). Symmetry reduction: OK (the feasible set is convex and invariant; the objective is invariant).
  - Section 4, strip identity: OK. At weight W, the indices w <= W - D (W of them, all >= 1 - D) give 1, the D
    indices W - D + 1 <= w <= W (all in [1 - D, n]) give f(x), the others 0. F_(a,b) is monotone when f is. Hence
    Lambda <= n/D at the component size of the strips. The two inequalities for opposite supports: OK (n + D
    tests, each difference <= alpha; n coordinate tests, each <= beta). Chain consequence: M (D + 1) - 1 <=
    n + (n + D) sum alpha_i, so 'roughly n/(D+1)' is right.
    MINOR: the size bound n^(D + O(1)) (u + 1) is quoted from Kardes Lemma 5.1, not opened by the auditor. It can
    be replaced by a result of this repository: R262 (Theorem BAND, MILESTONE_B_FILTERS_CLAUDE.md Section 12,
    audited in rows 26c-37 and 26c-5zc, no gap found) gives a monotone circuit G of size
    (n+1)^(D-1) (2u + O(n^2 log n)) agreeing with f on D consecutive slices, and
    F_(a,b) = (G AND Th_a) OR Th_(b+1). So Section 4 does not depend on the external lemma.
    MINOR: arXiv identifiers. This note gives 2612.00464 to Kardes and 2611.41792 to Andrades; LITERATURE.md
    (line 472) and the registry note of round 1139 give 2612.00464 to Andrades. Not resolved by the auditor (no
    page opened); see also the remark of run 220.
  - Section 5: OK. With at most k marked vertices, p = binom(k,2) edges among them force a k-clique; otherwise
    k + 1 vertices of degree >= k - 1 give |E| >= (k+1)(k-1)/2 = p + (k-1)/2. Exhaustive for m = 5, 6 (T8); the
    bound is attained for (m,k) = (5,3), (6,3), (6,5).
- Tests: python3 audits/scripts/audit_rank_budget_fractional_dual_pass1.py (10 s; T4 to T8 are for this file; exact
  rational simplex with Bland's rule, written for this audit). Output:

```
T4 n = 3, class = all 19 nonzero monotone functions: Lambda(f) = max number of decreases on a chain for all 256 f; histogram [(0, 20), (1, 190), (2, 46)] ; dual solution feasible with equal value
T5 threshold partition of Section 1 (ii) reproduces f for all 256 f (exact U, V and 5 perturbations of size <= eps/2 each); number of regions = Lambda + 1
T6 n = 4, 60 classes (16 monomials + 4 random monotone, half of them with the strip functions): LP solved exactly, dual feasible, 35 with Lambda > 0; zero-mass witness and ratio formula on 35; robust corollary on 2395 pairs (equality 0 times, best bound/Lambda = 3/5); chain bound on 2400 chains
T7 strip identity sum_w g_w = |x| + D f for D = 1, 2; Lambda <= n/D on 30 classes containing the strips; both inequalities of Section 4
T8 m = 5, k = 3: G accepts all graphs with a k-clique; 97 clique-free graphs accepted, minimum number of edges 4 (bound p + (k-1)/2 = 4.0)
T8 m = 5, k = 4: G accepts all graphs with a k-clique; 15 clique-free graphs accepted, minimum number of edges 8 (bound p + (k-1)/2 = 7.5)
T8 m = 6, k = 3: G accepts all graphs with a k-clique; 3217 clique-free graphs accepted, minimum number of edges 4 (bound p + (k-1)/2 = 4.0)
T8 m = 6, k = 4: G accepts all graphs with a k-clique; 3562 clique-free graphs accepted, minimum number of edges 8 (bound p + (k-1)/2 = 7.5)
T8 m = 6, k = 5: G accepts all graphs with a k-clique; 60 clique-free graphs accepted, minimum number of edges 12 (bound p + (k-1)/2 = 12.0)
ALL TESTS PASSED
```

  Not tested: the sampling step itself (Hoeffding), the symmetry reduction, sizes of circuits.
- Verdict: second AI audit: no gap found in Sections 1 to 5; three MINOR; Theorem (ii) conditional on Fischer's
  inverter; Section 4 conditional on a strip simulation (external lemma not opened; internal substitute R262).
  No status changed; not PROVEN (AI audit only).
- A later pass should look at: Kardes Lemma 5.1 on the source and which arXiv number is whose; a direct numerical
  run of the sampling step for n = 4 (J is large: reduce C); whether the LP value at small explicit size bounds
  (n = 4, s = 3, 4) matches a brute-force L_t.
