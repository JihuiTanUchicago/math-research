# Audit of proofs/CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md

(Run 64 rederived Sections 1, 2 and the capacity bound and recorded this only in the checklist, row 26c-34; this is
the first audit file for the note.)

## Pass 1, 2026-12-14 (second AI audit, run 221; checklist row 26c-34f)

- Audited blob: c6c3356f5f (before the auditor revision), HEAD 5f47ee8. Author: ChatGPT session, round 2. No
  registry row.
- Scope: whole file, 60 lines, read line by line; every displayed formula rederived by hand. NOT checked: Andrades
  arXiv 2611.41792 Lemma 3.1, Amano-Maruoka 2005 (not opened; the previous run reported that the fetch agent does
  not answer), Fischer's theorem (classical, not rederived), the state-to-cut theorem (audited in run 219, row
  26c-34c, used as an input here).
- Findings by section:
  - Section 1: OK. B_i - A_(i+1) = [A_(i+1) = 0, A_i = 1, H_i = 1] = 1_(R_i) f; sum_i B_i = sum_(i=1..K) A_i + f =
    r + f because A_K = 0; size 3s + 2. Converse rederived: for x in R_i, B_j - A_(j+1) = 0 for j < i (both 1, since
    A_(j+1) >= A_i) and for j > i (both 0, since B_j <= A_j <= A_(i+1)), hence f = B_i on R_i.
    MINOR: 'gives H_i = B_i and the original decomposition' should read 'a decomposition with the same cuts': B_i
    need not equal the original H_i outside R_i.
  - Section 2, (1): OK (take E_P - E_N of sum B_i = r + f; each B_i is a test of size 3s + 2 = S).
    Theorem (2): OK. P_i -> N_i gains at least 1 - K eps_i by (1); N_i -> P_(i+1) loses at most
    sum_(j=1..K-1) (E_(N_i) A_j - E_(P_(i+1)) A_j) <= (K-1) eta_i, in the orientation d_S(N_i, P_(i+1)) of the
    statement; 2M - 1 transitions telescope to E_(N_M) r - E_(P_1) r <= K - 1. The theorem holds for arbitrary
    Boolean f (monotonicity of f is not used).
    MINOR: 'If all eps_i <= 1/(2K), then M <= 2(K-1)' assumes eta_i = 0 (previous sentence). Then a chain of length
    > 2(K-1) already suffices ('> 2K' is correct, slightly wasteful).
    Corollary for L_t: OK (M_K <= (t+1)(s'+1) =: s by the state-to-cut theorem, S = 3s + 2, d_S is nondecreasing in
    S so 'S >=' is the right direction).
  - Section 3, capacity bound: OK. A comparable coupling x <= y with f(x) != f(y) has |y| - |x| >= 1; the n
    coordinate tests give E|P_i| - E|N_i| <= n eps_i; telescoping from P_1 to N_M (M - 1 links, M hard steps) gives
    M - 1 <= n + n sum eps_i. Uses only links with a comparable coupling, not monotonicity of f.
    Warning paragraph: OK. With P_i = P, N_i = N, (2) reads M (1 - K eps - (K-1) eta) <= (K-1)(1 - eta), absurd for
    large M when K eps + (K-1) eta < 1. MINOR: 'inverse-polynomial' is imprecise; the exact requirement is
    K d_S(P,N) + (K-1) d_S(N,P) < 1 with K = 2^ceil(log2(n+1)) <= 2n (for example both distances below 1/(4n)),
    against S = 3(t+1)(s'+1) + 2 for every polynomial s'. The inequality K d(P,N) + (K-1) d(N,P) >= 1 is attained
    with equality in the class model (test T2b), so the constant cannot be improved by this argument.
    Equal-weight control: OK. On the slice of weight w, NOT x_j = [sum_(i != j) x_i >= w] (T3); dual-rail doubling;
    n thresholds. The same construction applied to NOT f gives d_S(N,P) = 1 as well. f need not be monotone here.
    MINOR: O(n^2 log n) for the n thresholds presupposes sorting networks of size O(n log n) (AKS); with
    Batcher networks O(n^2 log^2 n); irrelevant for the conclusion.
    OR-of-blocks illustration: OK as an illustration, under two implicit conditions: the core function vanishes at
    0, and the law of block i in N_i is the same 'fixed negative law' used for past blocks in P_(i+1) (otherwise
    the coupling does not keep the past identical). Then d_S(P_i, N_i) <= the one-sided distance of the core pair
    (fix the past blocks by averaging). No theorem is claimed there.
  - Section 4: arithmetic OK: with K <= n, K M o(1/n) = o(M), so (2) forces K >= (1 - o(1)) M, that is
    t >= log2 n - C log2 log2 log2 n - O(1). Stated as open; no claim.
- Tests: python3 audits/scripts/audit_rank_budget_fractional_dual_pass1.py (10 s; T1 to T3 are for this file).
  'Size <= S' is modelled by a finite class of monotone tests containing the A_i, B_i, the constants and the
  coordinates; the proofs use nothing else. Output:

```
T1 nested decompositions (n = 4): 1500, identities of Section 1 and converse hold
T2 chains: 4485, inequality (1) and (2) hold (1 with equality); capacity bound on 2266 comparable chains
T2b repeated pair: K d(P,N) + (K-1) d(N,P) >= 1 on 1990 pairs (violations 0, minimum 1)
T3 on every slice of n = 6: NOT x_j = [sum_{i != j} x_i >= w]
```

- Verdict: second AI audit: no gap found in Sections 1 to 3 (elementary, self-contained given the state-to-cut
  theorem); four MINOR (wording); the comparison with Andrades Lemma 3.1 was not checked. No status changed; not
  PROVEN (AI audit only).
- A later pass should look at: Andrades Lemma 3.1 and Amano-Maruoka Theorem 3.2 on the published texts (is (2) with
  eta = 0 literally their telescoping); nothing else.
