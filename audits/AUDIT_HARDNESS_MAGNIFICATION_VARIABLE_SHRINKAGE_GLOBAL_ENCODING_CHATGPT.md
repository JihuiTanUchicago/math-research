# Audit of proofs/HARDNESS_MAGNIFICATION_VARIABLE_SHRINKAGE_GLOBAL_ENCODING_CHATGPT.md

## Pass 1 (2026-12-15, run 245, second AI audit)

Audited file: blob e5b4c4e478, repository HEAD 98eb4de (last commit of the file: 83115f9). Scope: the whole file
(102 lines, ChatGPT round 42), read line by line. Audited step by step: Section 2 (variable-shrinkage hash),
Section 3 (sparse-language magnification, both conclusions), Section 4 (explicit obstructions), Section 5
(predictor / feature upper bound, cost lemma (6), affine and low-degree special cases). NOT audited: Section 1
and every property of the CLY paper (Chen-Li-Yang, CCC 2022): the paper was not opened. Lemmas 3.1, 3.2, 3.3,
3.5 and Proposition 3.7 are used exactly as the file quotes them (ranges k = n^o(1), log n <= r <= n/2; seed
lengths; "at most 2M gates"; collision exponents; explicitness). The comparison with CLY Theorems 1.2, 1.7
("exponent 1/5 to 1/3", "O(n/U) to n/U^a") was not checked. Section 6 is commentary.

Verdict: second AI audit: no gap found, conditional on the quoted CLY lemmas. No GAP, no ERROR, five MINOR.

Findings by section.

- Section 2, one stage: OK as arithmetic on the quoted lemmas. r_M a_M / M >= (log M)^2, so the sampler term
  is 2 exp(-(log M)^2 / 2); seeds O(r_M log M) = O(k_M (log M)^3); each input feeds two parities, so at most
  2M XOR gates; sampled bits are wires. A nonzero difference has weight <= r_M or > r_M, both covered.
- Section 2, composition: OK. Before the stop M_i > n/L^4, hence log M_i = L - O(log L) and k_(M_i) =
  (1 + o(1)) k; M_T >= M_(T-1)/(C k). T <= 4U / log(k/C) + 1 = O_A(U/V). Sum of the middle stages is a
  geometric series with ratio C/k. First-collision union bound: conditioning on the earlier seeds, the pair
  is a fixed distinct pair for the next independent stage (test S2, exact). T exp(-Omega(L^2/V)) is absorbed
  since log T = O(V). Final stage: M_T b <= n b / L^4 = O(n / L^2). Seed O(T k L^3 + L + b) = O(L^3 U^(A+1)).
  Size 2n + 2 sum_(1 <= i < T) M_i + O(n/L^2) = 2n + O(n/k). Test S1 runs the schedule with explicit
  constants at log2 n = 2^10, 2^14, 2^17.
- Section 2, (3): OK; U/V tends to infinity (slowly: MINOR 5).
- Section 3, first conclusion: OK. m(n) = O(L^3 U^(A+1)) >= L^3; poly(n) = 2^(O(m^(1/3))); the early length
  check keeps K in NTIME[2^m] on all inputs; 2^(m^(1/3 - eta)) = 2^(o(L)) = n^(o(1)) (test S1c); total size
  2n + O(n/U^A) + n^(o(1)) <= 2n + c n / U^a for large n as soon as A > a (MINOR 2: A > a + 1 is not
  needed); a negative is accepted only if it collides with one of at most 2^s0 positives, error
  2^(-(D+1) s0). K depends on a, D only, so one language serves every eta, as stated.
- Section 3, fixed-polynomial conclusion: OK (padding n^eps with eps < 1/(2j), circuits O(n^(1/2))).
- Section 4: OK. Fewer than 2^(2 s0 - 1) pairs, each colliding with probability <= 2^(-3 s0) (test S6); with
  an injective seed, a negatively labelled input collides with no positively labelled one; time
  2^(O(s0 + L)) = 2^(O(m^(2/3))). The restriction on the fixed-polynomial consequence is stated correctly.
- Section 5, scheme: OK. For a negative x with J(R(x)) = 1 the second requirement at y = R(x) gives a
  positive E(R(x)) != x, fixed before the seed; error = collision probability of this one pair (tests S4a,
  S4b). h(E(y)) = h a + (h M) phi(y) by linearity.
  MINOR 1: the sentence "The two requirements are equivalent to f(x) = J(R(x)) AND [x = E(R(x))]" holds in
  one direction only; counterexample to the converse in test S4c (n = r = 1, f = 0, R = 0, J(1) = 1: the
  identity holds and J(1) = 1 with f(E(1)) = 0). Not used.
- Section 5, cost lemma (6): OK. p = floor(log d - 2 log log d), p 2^p <= d / log d, ceil(b/p) blocks of
  cost <= d + p 2^p. Implemented and verified on random matrices (test S3; constant <= 2.8). MINOR 4: the
  term + b is not needed.
- Section 5, affine case: OK. Projection on d coordinates on which V projects bijectively, E the affine
  inverse, J(y) = f(E(y)); for d <= sqrt n the extra term is O(sqrt n b); otherwise d b / log d = O(d L / U)
  = o(n/U) when d = o(n/L) (test S5).
- Section 5, low-degree systematic encoders: OK. MINOR 3: implicit hypotheses (positives are codewords,
  J(y) = f(E(y))).

Tests. `python3 audits/scripts/audit_variable_shrinkage_global_encoding_pass1.py` (6 s), last line
`ALL TESTS PASSED`. Selected output:

    S1c m^(1/3 - eta) < L for all log2 L >= threshold (m = 100 L^3 U^(A+1)); thresholds (eta, A): {(0.01, 1): 243, (0.01, 3): 452, (0.1, 1): 11, (0.1, 3): 19, (0.3, 1): 2, (0.3, 3): 2}
    S2 composition of 3 linear stages (6 matrices each): exact collision probability <= sum of the stage worst cases, all 255 differences
    S3 b=400 d=4096: block circuit 385460 gates, naive 818839, d(1 + b/log(d+2)) + b = 141021
    S3 block circuit correct on 11 random matrices; gates / (d(1 + b/log2(d+2)) + b) <= 2.76
    S4a affine support (n = 12, d = 5, random labels, 14 positives): positives always accepted, max negative acceptance 0.0350 (2^-6 = 0.0156, 400 random linear seeds)
    S4c counterexample to the converse (n = r = 1, f = 0, R = 0, J(1) = 1): identity holds, condition 'J(y) = 1 implies f(E(y)) = 1' fails

In S4a, S4b the acceptance figures are sampling estimates over 400 uniformly random matrices (maximum over
many negatives), not a test of the CLY hash.

What a later pass should look at: the CLY lemmas against the paper (a human with the PDF), above all Lemma
3.3 at k = (log log M)^A with r = k (log M)^2 and the exponent (log M)^2 / log k, and that the detector has
at most 2M gates in that range; row 31b (round 43) uses this hash and should be compared with (1) to (3).
