# Audit of proofs/HARDNESS_MAGNIFICATION_TOTAL_SEARCH_HALVING_AND_ROUND_BARRIER_CHATGPT.md

## Pass 1 (2026-12-15, run 248, second AI audit)

Audited file: blob 471a0176e7, repository HEAD 328ff50 (last commit of the file: c33e32f). Scope: the whole file
(113 lines, ChatGPT round 58), read line by line. Audited step by step: Section 2 (Theorem A), Section 3
(Lemma B), Section 4 (Theorem C, Corollaries C1, C2, the singleton control), Section 5 (Theorem D), Section 6
(Theorems E, F and the remarks), Section 7 (Theorem G, the uniform variant, "Consequences"). NOT audited:
Section 1 (no paper opened; Stockmeyer's approximate counting, the relativized Sipser-Gacs-Lautemann argument
and "NP in P/poly implies PH in P/poly" are taken as the standard theorems they are), the extension of
Theorem E to the bounded-marginal trace model (it needs round 57, Section 4, which has no audit), the two
sentences that quote round 57's deterministic one-batch lower bound (round 57 Theorem A, no audit), Section 8
beyond a comparison of the table with the theorems, the research decision.

Verdict: second AI audit: no gap found. No GAP, no ERROR, four MINOR. Everything about complexity classes is
conditional (P = NP, NP in P/poly, existence of hitting sets) and the note says so; Theorems A, D, F, G and
the information-theoretic half of E are unconditional combinatorial statements and were executed on toys.

Findings.

- Theorem A: OK. The majority map h is a total function, so oracle-totality gives a witness; the trace of
  V^h on that witness is a fixed list (one batch, <= r words); if f agrees with h on the list the
  deterministic verifier repeats the same computation on f; otherwise the bit of h that is wrong is held by
  at least half of the version space (ties included), which is deleted. The number of failed batches is at
  most floor(log2 |H_n|), so the stated ceil(L) + 1 is correct (slightly generous). Multisets are fine.
  Test T1: executed with every member of random classes (sizes 1 to 200, with duplicates) as the hidden
  map, on three oracle-total relations.
- Lemma B: OK given the imports. Factor 1.1 suffices because 2/1.1 > 1.1; outside the two extreme ratios
  both bits have count >= total/3. The selector is one fixed language, so h_tau is one function during a
  whole witness search, which the proof of Theorem C needs. At an address already in the transcript the
  wrong bit has count 0 and the selector is forced to the true answer.
- Theorem C: OK. A failed batch deletes all descriptions carrying the predicted bit, at least one third;
  the true description survives, so t failed batches force 2^L (2/3)^t >= 1. Test T1 runs the algorithm with
  an ADVERSARIAL selector (the minority bit whenever its count is >= total/3): never more than
  floor(log2|H| / log2(3/2)) + 1 batches, shrink factor <= 2/3 asserted at every failed batch.
- Corollary C1: OK (contrapositives of Theorem C with PH in P/poly).
- Corollary C2: OK. MINOR 1: "totality on all polynomial-size maps" has to be read as: for every polynomial
  p, total on every map with a circuit of size <= p(n). The size of the circuit of h_tau is a fixed
  polynomial determined by the (unknown) exponent of the P = NP algorithm, the verifier and the cap, which is
  why all exponents are needed.
- Singleton control: OK. Exact optimal success (q+1)/2^n; certainty needs 2^n - 1 queries (test T2).
- Theorem D: OK. Rederived: with first-batch layer-1 and layer-2 query sets S1, S2 and E1 = {A in S1 or B
  in S2}, Pr[E1] <= q/N (N = 2^n - 1); outside E1 the first answers are a function of A, B is uniform on the
  N - |S2| remaining values and independent of the second list, C is uniform and independent of
  everything observed unless (2,B) is queried. Total q/N + q/(N - q) + 1/N <= (3q + 1)/N for q <= N/2.
  Test T3: the EXACT optimum over all deterministic two-batch algorithms with total budget q (exhaustive
  over first lists, and over second lists separately for every first transcript, best final guess) is
    n = 2: 1/3, 5/9, 7/9, 1, 1 for q = 0..4;
    n = 3: 1/7, 13/49, 19/49, 25/49 for q = 0..3;
    n = 4: 1/15, 29/225, 43/225 for q = 0..2;
  always below the bound of the proof (0.4524, 0.8286 at n = 3; 0.2048, 0.3538 at n = 4). The data fit
  (1 + q (N - 1)/N) / N for q <= 3 at n = 3, 4, that is, about q/N: the theorem's constant 3 is not sharp,
  which it does not claim. The layer tag 3 is never used (harmless).
- Theorem E: OK, conditional on round 57 Lemmas B and C, which this audit rederived (not a full audit of
  round 57): a matching of >= D/4 disjoint collision pairs exists (sum of floor(m_y/2) >= (D - R)/2);
  fewer than D/16 changed addresses touch fewer than D/16 pairs, at most a quarter; Hoeffding with gap
  3/4 - 2/3 = 1/12 gives exp(-t/72); t > 72 L ln 2 makes the union bound work; the list property is coNP,
  the extension predicate Sigma_2. Test T4 (matching, 3/4, exact binomial tails against exp(-t/72), a
  list good for a class of 301 maps).
  MINOR 2: the property required of the list must include "the two endpoints of every pair are distinct"
  (the text says "distinct-endpoint pairs" in the existence sentence; the searched predicate should say it
  too), and the success bound 2/3 is for hidden maps inside the promise only (f must be one of the
  consistent descriptions).
- Remark after Theorem E (no zero-error version): OK as an implication from round 57's lower bound, which
  is quoted, not audited.
- Theorem F: OK both directions (test T5 executes (i) -> (ii) on a toy class).
  MINOR 3: (ii) -> (i) uses only that the success probability is positive; (i) -> (ii) gives success
  >= 1/(2 P) with P the number of pairs of the union (the factor 2 from padding to a power of two). So (i)
  is also equivalent to (ii) with "positive" in place of "inverse-polynomial".
- Theorem G: OK. (1 - p)^t <= exp(-pt) <= exp(-C(L+1)) < 2^(-L) for every C >= 1 (MINOR 4: "large
  constant C" can be C = 1). Test T5: the list of sampled seeds, the two batches and the verification.
- Uniform variant: OK as stated (conditional on hitting sets for circuits of the stated size and density;
  the success predicate of a fixed hidden map is such a circuit on the random tape).
- Section 8 table: agrees with the theorems; "exact equivalence" rows are Theorems F and G.

Tests. Command: python3 audits/scripts/audit_total_search_halving_round_barrier_pass1.py (15 s). Output
(abridged):

    T1 version-space solver: all hidden maps solved within floor(log2|H|)+1 batches (majority) and
       floor(log2|H| / log2(3/2))+1 batches (adversarial weak majority); worst (maj, weak) batches:
        ('chain nvals=8', 200) (3, 4)   ('pigeon 16->8', 200) (4, 4)
        ('pigeon 8->4', 200) (5, 5)     ('tree', 200) (4, 3)
    T2 singleton control: optimal success (q+1)/2^n; certainty needs q >= 2^n - 1.  OK
    T3 pointer chain n=3 (N=7 nonzero strings): exact optimum of two-batch algorithms
       q=1 optimum=13/49=0.2653  proof bound q/N+q/(N-q)+1/N=0.4524  stated 3q/N+1/N=0.5714
       q=2 optimum=19/49=0.3878  proof bound q/N+q/(N-q)+1/N=0.8286  stated 3q/N+1/N=1.0000
    T3 pointer chain n=4 (N=15 nonzero strings): exact optimum of two-batch algorithms
       q=1 optimum=29/225=0.1289  proof bound q/N+q/(N-q)+1/N=0.2048  stated 3q/N+1/N=0.2667
       q=2 optimum=43/225=0.1911  proof bound q/N+q/(N-q)+1/N=0.3538  stated 3q/N+1/N=0.4667
    T4 Theorem E ingredients: matching >= D/4, >= 3/4 survive < D/16 changes, Hoeffding exp(-t/72),
       a list of t=64 pairs with >= 2t/3 valid entries for all 301 class members found at attempt 1
    T5 Theorems F, G on a toy class (D=16, R=8, 40 maps): min success of the randomized solver 834/1001,
       t=8 sampled seeds are simultaneously good in 200/200 trials; derived verified two-batch solver
       correct on all maps (batch 1 has 16 addresses)
    ALL TESTS PASSED

Limits of the tests: T3 covers deterministic algorithms (a randomized one is a mixture, so the optimum is
the same) at n <= 4 with q <= 2 or 3 only; T5 is a weak toy (the first batch ends up being the whole
domain), it checks the logic of the conversions, not a query saving. Lemma B and the PH implementation were
checked by reading only.

A later pass should look at: round 57 (HARDNESS_MAGNIFICATION_WEAK_PIGEON_TWO_ROUND_CHATGPT.md, no audit
yet), on which Theorem E, its trace-model extension and the two remarks of Section 6 depend.
