# Audit of proofs/CLIQUE_GREEDY_BLOCK_HOSTS_CHATGPT.md

## Pass 1, 2026-12-14 (second AI audit, run 220, second unit; checklist row 26c-34e)

- Audited blob: a46b71178b (before the auditor revision), HEAD a01b5bc. Author: ChatGPT session. No registry number.
- Scope: whole file, 66 lines, read line by line. Sections 2, 3 and the arithmetic of Section 4 REDERIVED by hand.
  NOT checked: Blasiok-Meierhofer Corollary 5, Theorem 14, Corollary 13 and the proof of their Theorem 3 (source
  could not be opened in this run), hence the 'optional refinement' with varying delta is checked only for its
  arithmetic, not for the validity of a varying delta inside the cited proof.
- Findings:
  - Section 2, process: OK. Degree sum <= N R(R-1) <= m^2/(4096 R); at most m/512 saturated; degree never above
    m/(8R) + R - 1 <= m/(4R) when 8 R^2 <= m; excluded <= m/512 + R + m/4 < m/2. Linearity by construction.
    Simulation G1.
  - Section 2, containment: OK. At most R^s injections, each of conditional probability <= (2/m)^s given any
    history (the bound per step holds inside the block as well); joint bound by conditioning on the history before
    the latest block. Exact test G2 on a tiny instance.
  - Section 3, type 1: OK. N^(a+1) m^(a+1) (2R/m)^(3a) = N m (8 N R^3/m^2)^a <= m^3 2^(-9a) <= m^(-3/2).
  - Section 3, partitions: OK. w_s <= (4/(4096 R)) (2R/m)^(s-2); summand <= (8/(4096 R)) [(2kR/m) 2^((s+1)/2)]^(s-2);
    bracket <= 2 sqrt(2) k R/m^(3/4); sum <= 16/(4096 R); m^k 2^(-C(k,2)) <= m^(-k) is exactly k >= 4 log m + 1. The
    recurrence is the one tested in audits/scripts/audit_negation_limited_chatgpt_pass1.py (T3). Test G3.
    MINOR M1: 'sufficiently large m' means exactly 8 R^2 <= m and 3 k R <= m^(3/4)/2. The hypothesis k <= R is not
    used in the lemma.
  - Section 4, fixed eps: OK given the cited bound. floor(log N) >= 2 log m - 3 log R - 13; 3 log R =
    (6 + 3 eta) log log n - O(1). Same remark as for the 8 + eps note: the range condition as quoted is met only from
    about log2 log2 m = 68 (eta = 0.9) upward; in addition k >= 4 log m + 1 needs (log m)^(eta/8) >= 4, that is
    log2 log2 m >= 16/eta. The statement is asymptotic and correct as written.
  - Section 4, refinement: arithmetic OK. delta log R = V + 6 V^2/U, so R^(1/2 - delta) = L U^5 2^(-6V^2/U)(1 + o(1)),
    (log R)^2 = (2U + 12V)^2, ratio to L U^3 tends to 1/4 (G4: slowly; k = L U^2 is below the bound only from about
    U = 100, that is log2 m = 2^100). delta^2 k log R /16 = L U V^2/32 (1 + o(1)). Budget 2L - 6U - 36V - O(1) =
    log n - 6 log log n - 36 log log log n - O(1): OK. The use of a varying delta in the cited proof: NOT checked.
  - Section 5: OK (perfect packing would give 4 log log n with R about (log m)^2).
    MINOR M2: line 66 attributes arXiv 2611.41792 to Andrades; CLIQUE_NEGATION_LIMITED_CHATGPT.md and the registry
    note after R258 give Andrades as arXiv 2612.00464 (2611.41792 being the other paper read there). Not resolved:
    the sources could not be opened.
- Tests: python3 audits/scripts/audit_greedy_block_hosts_pass1.py (about 1 minute). Output:

```
G1: m = 4096, R = 4, N = 64: linear, min legal choices 4090 >= m/2, max degree 6 <= m/(4R) = 256
G1: m = 8192, R = 4, N = 256: linear, min legal choices 8180 >= m/2, max degree 9 <= m/(4R) = 512
G1: m = 6000, R = 5, N = 70: linear, min legal choices 5988 >= m/2, max degree 8 <= m/(4R) = 300
G1: m = 16384, R = 6, N = 303: linear, min legal choices 16359 >= m/2, max degree 20 <= m/(4R) = 683
G1 control: m = 600, R = 4, 1500 blocks requested (prescribed N = 1): ran out of legal choices (expected beyond the prescribed N)
G2: m = 7, R = 2, Lmin = 5: conditional bound for 28 sets, joint bound for 56 pairs of sets
G3: type-1 count, weight, summand and bracket inequalities in 15150 cases
G3: eta = 0.8, log2 m = 20: k = 27, R = 4395, 3kR/m^(3/4) = 10.9 (needs <= 1/2), k >= 4 log m + 1: False
G3: eta = 0.8, log2 m = 30: k = 43, R = 13676, 3kR/m^(3/4) = 0.297 (needs <= 1/2), k >= 4 log m + 1: False
G3: eta = 0.8, log2 m = 40: k = 58, R = 30604, 3kR/m^(3/4) = 0.00496 (needs <= 1/2), k >= 4 log m + 1: False
G3: eta = 0.8, log2 m = 60: k = 91, R = 95241, 3kR/m^(3/4) = 7.39e-07 (needs <= 1/2), k >= 4 log m + 1: False
G3: eta = 0.8, log2 m = 80: k = 124, R = 213134, 3kR/m^(3/4) = 6.88e-11 (needs <= 1/2), k >= 4 log m + 1: False
G4: U = 10: log2 ratio to L U^3 = -11.784 (limit -2), log2 ratio to k = L U^2: -8.46 (must be >= 0)
G4: U = 20: log2 ratio to L U^3 = -10.003 (limit -2), log2 ratio to k = L U^2: -5.68 (must be >= 0)
G4: U = 50: log2 ratio to L U^3 = -7.315 (limit -2), log2 ratio to k = L U^2: -1.67 (must be >= 0)
G4: U = 100: log2 ratio to L U^3 = -5.616 (limit -2), log2 ratio to k = L U^2: 1.03 (must be >= 0)
G4: U = 400: log2 ratio to L U^3 = -3.473 (limit -2), log2 ratio to k = L U^2: 5.17 (must be >= 0)
G4: U = 2000: log2 ratio to L U^3 = -2.454 (limit -2), log2 ratio to k = L U^2: 8.51 (must be >= 0)
```

  The lines 'k >= 4 log m + 1: False' for log2 m <= 80 illustrate the remark on the size of 'eventually'.
- Verdict: second AI audit: no gap found in Sections 2, 3 and in the arithmetic of Section 4; two MINOR; corollary
  and refinement conditional on the cited results as quoted (not opened). No status changed.
- A later pass should look at: Blasiok-Meierhofer Theorem 14 and the proof of Theorem 3 with delta = V/(2U); which
  arXiv number is Andrades.
