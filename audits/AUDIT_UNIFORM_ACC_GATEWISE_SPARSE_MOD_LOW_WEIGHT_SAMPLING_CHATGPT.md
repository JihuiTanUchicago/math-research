# Audit of proofs/UNIFORM_ACC_GATEWISE_SPARSE_MOD_LOW_WEIGHT_SAMPLING_CHATGPT.md

## Pass 1 (2026-12-15, run 259, second AI audit)

Audited file: blob bf3987986b, repository HEAD 5c389d9 (last commit of the file: 64bf00d). Scope: the whole file
(149 lines, ChatGPT round 76), read line by line. Audited as proofs and rederived by hand: Section 2 (Lemma A),
Section 3 (Lemma B), Section 4 (the counts and Theorem C), Section 5 (Theorem D, steps 1 to 5, the example),
Section 6 (the two equivalences with AND lower bounds, by reasoning only). With tests: Lemma A (adversarial),
Lemma B (explicit expansions), Theorem C (adversarial over the decoder), Theorem D step 3 and the restriction
fact. NOT audited: Santhanam Theorem 21 (not opened; the 'Uniform consequence' paragraph is conditional on it);
the literature statements of Sections 1 and 6 (Grolmusz and Tardos, Kawalek et al., the constant degree
hypothesis); the author's Python tests of Section 7 (program not in the repository; replaced by independent
tests); Section 8 (record).

Verdict: second AI audit: no gap found. Lemmas A, B and Theorems C, D are self-contained; only the uniform lower
bound consequence is conditional on Santhanam Theorem 21 (unread). No GAP, no ERROR, six MINOR (remarks; no
statement changed).

Findings by statement:

- Lemma A: OK. After fixing the complement of a minimum-weight nonzero input to 0, a regular coordinate
  contributes the factor 1 and an exceptional one a constant, so each term keeps at least t - c regular
  coordinates among the t free ones; L(AND_t) = 1; a regular factor is annihilated exactly when lambda_i equals
  its value at 1, probability 1 / M, independently; R (1 - 1/M)^(t - c) >= 1 follows. Test T1: for 144 families
  over F_3, F_4, F_5, F_7 (M = 2, 3, 4, 6) the largest t such that SOME nonzero function of the span vanishes
  below weight t (computed exactly by ranks) never exceeds the bound (largest ratio 0.716). MINOR 1 (remark): the
  bound is attained for M = 2: AND_t is a combination of the 2^t sign characters over F_3 (checked for t = 6).
- Lemma B: OK. Coprime part: Fourier inversion over Z_m' in K. q-power part: (1 + T)^(b x) = 1 + x ((1 + T)^b - 1)
  for x in {0, 1}; the coefficient of T^j has degree <= j and equals binom(L_Q(x), j) mod q; (1 + T)^Q = 1 in
  F_q[T] / (T^Q); the matrix binom(r, j) mod q is unitriangular. A monomial x_S with |S| <= Q - 1 times a character
  is a rank-one term with exceptional set S. Test T2: 156 explicit expansions for 13 pairs (q, m), including
  (2, 6), (2, 12), (3, 6), (3, 12), (3, 18), (5, 10), equal to the indicator on all inputs, with 19968 binomial
  identities, over F_2, F_3, F_4, F_5, F_9.
- Section 4: OK. With the cover fixed no monomial keeps two free variables, so P_i is affine; exceptions per term
  <= c0 + a0; regular factors are closed under products because Gamma is a group, and the exceptional set of a
  product is the union. MINOR 2 (remark): the count gives R <= sum_j C(S, j) B^j <= (1 + S B)^D; the stated
  (1 + S B)^(D + 1) is valid and slightly loose.
- Theorem C: OK (Lemma A with these counts; log B = O(c0 + a0 log(v + 1))). Test T3: for fixed bottom tests the
  maximum over ALL decoders h of degree <= D of the minimum nonzero weight, exact by ranks, stays below the bound
  in 40 instances (v = 9 to 11).
- Theorem D steps 1, 2: OK. A degree-(2t - 1) polynomial gives 2t-wise independence; the threshold on l >= j bits
  gives rho = 2^(-j) exactly; some j has rho within a factor 2 of n^(-1 + delta0 / 3).
- Step 3: OK. At most C(e, t) <= e^t matchings, each with probability rho^(2t) (this is where 2t-wise independence
  is used); e rho^2 <= 4 n^(-delta0 / 3) in both cases delta <= 1 and delta > 1. Test T4 (exact probabilities on
  four small graphs).
- Step 4: OK. Restriction sends a monomial to a constant times its free part, so the interaction graph of the
  restricted polynomial is a subgraph of the induced graph (Test T4, 300 cases); Theorem C applies with
  c0 < 2t. MINOR 3 (remark): the density hypothesis is used only to get a nonempty restricted cube, and any
  nonzero F has one; so the proof gives a satisfying input for every NONZERO member of the class with the same
  point mass. This is consistent with Section 6: by Theorem C the class does not contain AND_t for t above a
  polylogarithm at polynomial size.
- Step 5 and the mass: OK. 2^(-O(log^2 n)) 2^(-(n - u)) 2^(-O(sqrt(u) log u)) = 2^(-n + Omega(n^(delta0 / 3))).
  MINOR 4 (remark): the statement is asymptotic only; with all constants 1 the conditions 'weight bound <= sqrt(u)'
  and 'union bound < 1' first hold at n = 2^100 (delta = 1, b = 2, D = log2 n), 2^152 (delta = 1, b = 3,
  D = (log2 n)^2), 2^345 (delta = 1/2, b = 3, D = (log2 n)^2). Test T5.
- Uniform consequence: conditional on Santhanam Theorem 21 (unread). MINOR 5 (remark): the row 'Uniform lower bound
  for stated subclass: follows from Santhanam Theorem 21' of Section 8 is 'conditional on the cited theorem' here.
- Section 6: OK by reasoning. The direction 'minimum satisfying weight t gives L(t) <= S' needs the class closed
  under restrictions without size increase (stated). Literature statements not checked.
- Section 7: MINOR 6 (record): the author's program is not in the repository; independent tests instead.

Tests: python3 audits/scripts/audit_uniform_acc_gatewise_sparse_low_weight_pass1.py (2 s), output:

    T1 Lemma A adversarial (max over the span, exact ranks): families 144  max (largest min weight)/(bound) = 0.716 <= 1; tight example AND_6 from 64 sign characters over F_3: min weight 6 = log2 64
    T2 Lemma B: (q, m) pairs 13, tests 156 : expansion equals the indicator on all 32 inputs; binomial identities 19968 ; every monomial of degree <= Q - 1; max number of terms 504
    T3 Theorem C, max over all decoders h of degree <= D over F_3 (bottom moduli 2): (v, S, D, c0, largest min weight, bound): [(10, 5, 2, 0, 2, 5.67), (10, 6, 1, 1, 2, 5.64), (11, 4, 2, 1, 2, 8.82), (10, 7, 1, 0, 1, 3.91), (9, 3, 3, 0, 3, 4.75)]
    T4 Theorem D step 3: (exact Pr[matching number >= t], bound (e rho^2)^t): [(0.06345, 0.390625), (0.007777, 0.047852), (0.202148, 27.0), (0.007445, 0.04)] ; restriction gives a subgraph of the induced graph: 300 cases
    T5 thresholds log2 n (constants 1): delta = 1, b = 2, D = log2 n: 100 ; delta = 1, b = 3, D = (log2 n)^2: 152 ; delta = 1/2, b = 3, D = (log2 n)^2: 345

Limits of the tests: T1 and T3 are far from tight except for the AND example (random families rarely vanish on low
weights; the test maximizes over the span, not over the families); T3 uses bottom modulus 2 and top field F_3
only; T4 uses a fully independent mask, not the polynomial mask; no end-to-end sampler was run.

A later pass should look at: Santhanam Theorem 21; an end-to-end test of Section 4 with a bottom modulus sharing
the top prime (for example q = 2, m = 6 over F_4) and a family built to vanish on low weights.
