# Audit of proofs/UNIFORM_ACC_SAMPLING_SPARSE_HITTING_AND_SWAP_RESTRICTIONS_CHATGPT.md

## Pass 1 (2026-12-15, run 260, second AI audit)

Audited file: blob 6c257ffce4, repository HEAD c28d9cd. Scope: the whole file (159 lines, ChatGPT round 71), read
line by line. Audited as proofs and rederived by hand: Section 2 (Theorem A, the advice observation), Section 3
(Theorem B and the precision control), Section 5 (the class, Theorem C steps 1 to 5), Section 6 (reservoir
conditions, the two negative controls). By reasoning only, as a sketch: Section 4 (bounded modular fan-in
evaluator) and Step 1 of Theorem C (the PH predicates). With tests: Theorem A (both constructions, adversarial
estimates), Theorem B, steps 2, 3 and the localisation of step 4. NOT audited: Santhanam's paper (Definitions 13,
17, 18, Theorems 21, 42, 49); a fetch was attempted this run and refused (the permission request was not
answered), so Theorem C and Corollary D remain conditional on Theorem 42 and Theorem 21 exactly as quoted in
Section 1 of the note; Stockmeyer's approximate counting (standard, not reread); the literature list; the
author's tests of Section 7 (program not in the repository; replaced by independent tests).

Verdict: second AI audit: no gap found. Theorems A and B are self-contained given deterministic approximate
counting in PH. Theorem C is conditional on the quoted form of Santhanam Theorem 42 (see the first item under
"A later pass"), Corollary D in addition on Theorem 21. No GAP, no ERROR, seven MINOR (remarks; no statement
changed).

Findings by statement:

- Theorem A, A1 => A2: OK. mass >= a gives p_hat >= a/2; membership gives p >= a/4; |H| <= 4/a = 4 * 2^n / n^(k+3)
  <= 2^n / n^k for n >= 2. Test W1 with adversarial factor-two estimates.
- A2 => A3: OK. Child share >= (1-eps)/(1+eps) * c(child)/c(parent) >= (1 - 2 eps) c(child)/c(parent); floor
  costs at most one slot (the child receiving "the rest" loses none); the induction
  L(u) >= R (1-2eps)^j c(u)/C - j is valid also when the right side is negative, because the child fraction
  lies in [0, 1]; (1 - 1/(5n))^n >= 4/5; leaf >= R/(2C) - n >= 2(n+1) - n. Test W2: estimates pushed against
  each target leaf along its whole path, R = 4(n+1)|H| exactly: all 3484 leaves keep a slot (minimum 14), and
  the control R = |H| loses 1688 of them. MINOR 1 (constant): R/C >= n^3/2 >= 4(n+1) holds from n = 4 on.
- A3 => A1, A3 => A2 and the shift k -> k + 3 in the equivalence "for every fixed k": OK.
- Advice observation: OK (the lexicographically first E-positive point for the good advice is a fixed solution,
  probability 2^(-|a|) >= n^k / 2^n).
- Theorem B: OK. E_j has density >= 2/3 - n^(-j); the best cylinder has density >= 1/2; with estimates within
  1 +- 1/10 the selected one has density >= (0.9/1.1)/2 > 1/3; positives >= N/(6 n^k) > N/n^(k+3) >= errors for
  n >= 2. Test W3 with errors placed adversarially inside the selected cylinder. MINOR 2 (remark): the control
  F = NOT(prefix u), E = 1 has disagreement 2^(-ell), about n^(-k), not a constant; so it shows more than the
  text says: disagreement n^(-k) is already insufficient for this argument at parameter k, and j > k is needed.
- Section 4: OK as a sketch (recursion of depth d, each MOD gate enumerating at most n^a children, AND/OR by a
  query to the previous level). MINOR 3: the bound n^(O(a d + 1)) and the oracle level are asserted, not
  derived; not used in Theorem C.
- The class C(p, d, delta, beta): consistent. MINOR 4 (remark, scope): since structural support is monotone
  along wires and a global literal gate has only literals and constants below it, no exceptional gate can lie
  above a global exceptional gate (it would have support > n^(1-delta) and would have to be a literal gate).
  Hence above the global literal gates the circuit is pure AC0[p]; "at any level, including above other modular
  gates" concerns the small-support exceptional gates above MOD_p gates or above other small-support gates.
- Reservoir conditions: OK (sum floor(|S_j|/2) >= (n - q)/2; 4^g <= n^(1 - 2 eps) signatures).
- Step 1: OK by reasoning (existential path queries of length <= d; the support threshold test is an NP
  predicate with a witness of n^(1-delta) + 1 variables and paths; the comparison of two variables is a
  universal statement over gate addresses).
- Step 2: OK. Two variables with the same positive/negative membership contribute [pos](x_i + x_j) +
  [neg](2 - x_i - x_j) to a literal gate, a function of x_i + x_j. Fiber probability 2^(L - n); L is binomial on
  >= beta n pairs; density averaging 1/2 + Pr[bad]/2 < 2/3. Test W4: exhaustive for n = 8, 10, 12, moduli 3, 5,
  6, 79650 gate-fiber pairs; control (swap across classes) changes a gate in 47 of 48 cases.
- Step 3: OK. Pr[|S cap J| >= k0] <= binom(|S|, k0) rho^k0 uses exactly k0-wise independence; |S| rho <=
  (4/beta) n^(-delta/2). Test W5: exact k0-wise independence of the polynomial mask over F_16 (4096 seeds), and
  a mask of degree k0 - 2 is not k0-wise independent.
- Step 4: OK given Theorem 42. Each small-support exceptional gate is replaced, with everything below it, by a
  DNF on fewer than k0 free orientation bits (size O(k0 2^k0) = O(n log n)); global gates are constants; the
  result is AC0[p] of depth d + O(1) and size n^(b + O(1)) = u^(O((b+1)/delta)), density >= 1/2 >= 1/u. Test W6
  (localisation on toy circuits). The contradiction argument needs the generator to hit every NONUNIFORM
  polynomial-size family at ALL large lengths: the counterexample circuits depend on a fiber, a mask and a
  completion chosen non-uniformly, and "pad missing lengths by constant-1 circuits" only works for an
  almost-everywhere guarantee. The note quotes Theorem 42 in that form; this audit could not check it.
- Step 5: OK. 2^(L-n) * 2^(-a k0) * 2^(-(L-u)) * 2^(-(u - floor(sqrt u))) = 2^(-n + floor(sqrt u) - O(log^2 n)).
  The sampler does not depend on b or k.
- Corollary D: conditional on Theorem 21 (unread). The hard language must have circuits satisfying the
  syntactic promise including the reservoir; this is what "contained in uniform C" means here, so the use is
  consistent. MINOR 5 (record): row "Uniform lower bound for the precise subclass: follows from published
  Theorem 21" is "conditional on the cited Theorems 21 and 42" in this audit.
- Negative controls of Section 6: OK (bit-indexed gates give n distinct signatures, each of support n/2).
- MINOR 6 (remark): Theorem C is asymptotic only. With constants 1 the conditions floor(sqrt u) - a k0 >=
  k log2 n and (union bound) < 1 first hold at log2 n = 124 (delta = 1/2) and 60 (delta = 0.9). Test W7.
- MINOR 7 (record): the author's test program of Section 7 is not in the repository; independent tests instead.

Tests: python3 audits/scripts/audit_uniform_acc_sparse_hitting_swap_pass1.py (2 s), output:

    W1 heavy set: every point of mass >= a is in H, every member has mass >= a/4, |H| <= 4/a (300 distributions, adversarial factor 2)
    W2 slot allocation, adversarial estimates: 3484 leaves, each keeps >= 1 slot (min 14 ) and >= R(1-2eps)^n/C - n; control with R = |H|: 1688 of 3484 leaves lose their slot; R >= 4(n+1)C holds for all n >= {1: 3, 2: 4, 5: 3} (k: n)
    W3 Theorem B: 200 instances, the selected cylinder has E-density >= 1/3 and contains a true positive; control: E = 1, F = NOT(prefix u) has disagreement 2^-ell = 1/16 and the whole cylinder is rejected
    W4 swap fibers: 21681 fibers, 79650 gate-fiber pairs: every global literal MOD gate (moduli 3, 5, 6, positive and negative literals, constants) is constant on its fiber; fiber size 2^L; pairs >= (n - q)/2; control: swapping across classes changes a gate in 47 of 48 cases
    W5 polynomial mask over F_16, k0 = 3, rho = 1/4:
        ('degree k0 - 1', 'Pr[T in J] = rho^k0 for all triples: True', 'max Pr[|S cap J| >= k0] / bound = 0.550', 'variance <= mean: True')
        ('control: degree k0 - 2', 'Pr[T in J] = rho^k0 for all triples: False', 'max Pr[|S cap J| >= k0] / bound = 0.400', 'variance <= mean: True')
    W6 toy circuits: 185 small-support gates: on a fiber with the mask fixed each depends only on the free orientation bits meeting its support (at most |support| of them); global gates constant; mass product = 2^(-n + floor(sqrt u)) before the mask seed
    W7 thresholds (constants 1) for floor(sqrt u) - a k0 >= k log2 n and the union bound < 1: delta = 0.5, beta = 0.25, b = 2, k = 1: log2 n >= 124; delta = 0.9, beta = 0.5, b = 2, k = 1: log2 n >= 60; delta = 0.5, beta = 0.25, b = 5, k = 5: log2 n >= 124

Limits of the tests: no PH oracle and no hitting generator were run (W6 checks the localisation and the mass
arithmetic only); W3 uses n = 12, k = 1; W5 uses k0 = 3 over F_16; Step 1 and Section 4 are not tested.

A later pass should look at: (1) Santhanam Theorem 42: is the guarantee against nonuniform polynomial-size
AC0[p] families, at all sufficiently large lengths, with density threshold <= 1/2, seed l - floor(sqrt l) and a
generator time exponent independent of the size exponent and of the depth? If it is only infinitely often or
only against uniform families, Step 4 fails as written. (2) Theorem 21: exact hypotheses (uniformity, density,
oracle, promise classes). (3) an explicit derivation of the Section 4 time bound.
