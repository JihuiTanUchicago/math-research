# Audit of proofs/UNIFORM_SYM_SAMPLING_LOCAL_DIFFERENCES_AND_COUNTING_BARRIER_CHATGPT.md

## Pass 1 (2026-12-15, run 260, second AI audit)

Audited file: blob ce3265c699, repository HEAD c28d9cd. Scope: the whole file (150 lines, ChatGPT round 73), read line by
line. Audited as proofs and rederived by hand: Section 2 (Theorem A, by reasoning only), Section 3 (Proposition B
and the #3SAT padding arithmetic), Section 4 (identity (1), Theorem C), Section 5 (Theorem D steps 1 to 4, the two
examples). With tests: (1), Theorem C end to end, Theorem D step 3 with the actual polynomial mask, Proposition B.
NOT audited: the cited results (Santhanam Definition 18 / Theorem 21 / Section 6, Williams Lemmas 4.1 and 4.2,
Allender and Gore Theorem 3.1; a fetch of Santhanam's paper was attempted this run and refused: the permission
request was not answered); the compilation paragraph of Section 2, which only restates those results; the
author's JavaScript tests of Section 6 (program not in the repository; replaced by independent tests); the
Decision paragraph.

Verdict: second AI audit: no gap found. Proposition B, Theorem C and Theorem D are self-contained (Theorem D uses
only deterministic approximate counting in PH, a standard fact, not reread). Theorem A is conditional on (i) the
short-seed equivalence of round 71 (Theorem A there, audited in the same run: no gap found) and (ii) the uniform
SYM+ compilation of Allender and Gore with Williams's parameters (not opened). No GAP, no ERROR, seven MINOR
(remarks; no statement changed).

Findings by statement:

- Theorem A: OK by reasoning, conditional as above. Order of choices checked: q (sampler and the collapse PH = P
  under the hypothesis) is fixed first; t > q * (overhead exponent of U) second; then H_t, its uniform family, the
  exponent a and the machine B. The multiplicative constant of B depends on t but is absorbed for large n because
  the inequality between exponents is strict. Density of H_t: there are 2^(n-2) - 1 programs of length <= n - 3,
  so the density exceeds 3/4 for every n >= 3 (MINOR 1: not only for large n). Program length n - ceil(log2 n) +
  O(1) <= n - 3 eventually. The model's "eventually" threshold depends on (a, k) only, since descriptors are
  inputs. MINOR 2 (remark): the sampler is applied to the descriptor D_n of size polylog(n) padded to the model's
  size bound n; the density promise 2/3 holds with 3/4.
- Proposition B: OK. Upper direction: with x hardwired the address predicate counts exactly C(x). Lower
  direction: supports distinct, width L + 2, C(1^N) = #B, C = 0 whenever s_1 s_2 = 0, so density >= 3/4 for every
  q >= 0; the range [0, 2^L] has 2^L + 1 values, so L + 1 threshold queries are exactly enough. Padding for #3SAT:
  N = 2^(ceil(ell^(1/a)) + O(1)) gives ell <= (log2 N)^a and poly(ell) <= N eventually. Test V3.
- Negative control (zero switch): OK.
- Identity (1): OK; a restricted term is constant one, identically zero or nonconstant, and repeated indices
  stay repeated. Test V1 (32000 comparisons, negative literals, repeated, disabled and contradictory terms).
- Theorem C: OK. For the good (seed, b) and the correct guess c the search predicate is exactly F on the fiber and
  the output is the lexicographically first satisfying point, a fixed y; the three events are independent with
  probabilities 2^(-s), 2^(-(n-u)), 2^(-(L+1)). Test V1 runs the literal sampler for a fixed mask on 150
  instances over all (b, guess): the best satisfying point has mass >= 2^(-(n-u)-(L+1)) (observed minimum: twice
  the bound), and the control (wrong baseline) returns non-satisfying points, as the note says it may. MINOR 3
  (remark): hypothesis 1 is only nonemptiness of the fiber; the density promise is not used in Theorem C.
- Theorem D step 1: OK (R contains every i with w_i <= n^A and every member has w_i <= 4 n^A); the identity
  2^W w_i = number of pairs (j, r) is tested in V4.
- Step 2: OK. rho <= n^(-kappa/2), rho >= 1/n >> 1/q, labels fit because |R| <= n <= q; pairwise independence
  gives |J| >= mean / 2 with probability 1 - O(n^(-kappa/2)).
- Step 3: OK. Survival probability over b is 1_{v>0} 2^(-(w-v)); E[2^v] - Pr[v = 0] = (1+rho)^t - (1-rho)^t needs
  t-wise independence with t <= W, which the degree max(2, W) - 1 polynomial gives. Test V2: exact (rational)
  agreement for the actual polynomial mask over F_8, all 512 seeds, and the control with degree W - 2 differs.
  MINOR 4 (remark): the bound (1+rho)^t - (1-rho)^t <= 4 rho t holds as soon as rho t <= ln 2 (V4; ratio at most
  0.54 on the grid), so "for large n" means rho W <= ln 2. The summation sum_j t_j 2^(-w_j) = sum_{i in R} w_i
  is tested in V4.
- Step 4: OK. The average of the fiber densities over (seed, b) is the density of F, the good event has
  probability 1 - o(1), so a good restriction of density >= 1/2 exists; Theorem C applies with cap n^(ceil(A)+3).
- Examples: OK. MINOR 5 (wording): in the large-baseline example the n/2 low-incidence variables satisfy the
  hypothesis for every kappa < 1 (n/2 >= n^kappa eventually), not literally for kappa = 1. All-subsets control:
  C(x) = binom(|x|, w) and w_i = binom(n-1, w-1) 2^(-w), tested for n = 9, w = 3.
- MINOR 6 (remark): Theorem D is asymptotic only. With all constants 1 the conditions u - s - (L + 1) >= k log2 n
  and rho W <= ln 2 first hold at log2 n = 35 (kappa = 1, a = 2), 49 (kappa = 1, a = 3), 85 (kappa = 1/2, a = 2),
  119 (kappa = 1/2, a = 3, k = 5). Test V5.
- MINOR 7 (record): Section 6's JavaScript program is not in the repository; independent tests instead. The
  table row "Sufficient short-seed transfer ... proved using R71" is "conditional on round 71 Theorem A and on
  the cited uniform compilation" in this audit.

Tests: python3 audits/scripts/audit_uniform_sym_local_differences_pass1.py (5 s), output:

    V1 identity (1): 32000 comparisons; correct-baseline runs returning a satisfying point: 3308 ; best satisfying mass / 2^-(n-u+L+1): min over 150 instances = 2 ; control: wrong baseline returned a non-satisfying point 46728 times
    V2 E_{J,b}[term survives nonconstant] = 2^-w[(1+rho)^t-(1-rho)^t] with the polynomial mask over F_8:
        ('degree W - 1', '1/8', 12, 'exact')
        ('degree W - 1', '1/4', 12, 'exact')
        ('degree W - 1', '3/8', 12, 'exact')
        ('control: degree W - 2', '1/8', 12, 'DIFFERS, max deviation 7/2048')
        ('control: degree W - 2', '1/4', 12, 'DIFFERS, max deviation 1/256')
        ('control: degree W - 2', '3/8', 12, 'DIFFERS, max deviation 5/2048')
    V3 Proposition B: 150 predicates, L = 1..5: distinct supports of width L + 2, C(1^N) = #B, density >= 3/4, binary search recovers #B with at most L + 1 queries (max queries - L = 1 )
    V4 w_i = expected live incidence and sum_j t_j 2^-w_j = sum_{i in R} w_i on 60 instances; (1+rho)^t-(1-rho)^t <= 4 rho t whenever rho t <= ln 2 (max ratio 0.540), first failure found beyond that at None ; all-subsets control C(x) = binom(|x|, w) for n = 9, w = 3; density of H_t > 3/4 for every n >= 3
    V5 thresholds (all constants 1) for u - s - (L + 1) >= k log2 n and rho W <= ln 2: kappa = 1.0, a = 2, k = 1: log2 n >= 35; kappa = 1.0, a = 3, k = 1: log2 n >= 49; kappa = 0.5, a = 2, k = 1: log2 n >= 85; kappa = 0.5, a = 3, k = 5: log2 n >= 119

Limits of the tests: V1 fixes the mask (the mask seed is a further independent factor 2^(-s)) and replaces the
NP prefix searches by brute force; V2 uses W = 3 over F_8 only; no PH oracle, no approximate counting and no
Theorem D end-to-end run; Theorem A is not testable at small size and was checked by reasoning only.

A later pass should look at: the cited compilation (Allender and Gore Theorem 3.1 with Williams's parameters:
does it give compact descriptors in exactly the model of Section 1, with the symmetric decoder computable by a
polylog-size circuit?); Santhanam Theorem 21 and Section 6; a toy version of Theorem A's diagonal argument.
