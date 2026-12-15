# Audit of proofs/HARDNESS_MAGNIFICATION_WEAK_PIGEON_TWO_ROUND_CHATGPT.md

## Pass 1 (2026-12-15, run 250, second AI audit)

Audited file: blob 220d71fb1f, repository HEAD 5e57c9d (last commit of the file: b6fb0ea). Scope: the whole
file (125 lines, ChatGPT round 57), read line by line. Audited step by step: Section 2 (Theorem A, the
negative control), Section 3 (Lemmas B, C, Theorem D, Corollaries D1, D2, the remark on NP-hardness),
Section 4 (Theorem E and the sufficient condition), Section 5 (both directions, inequalities (2), (3), the
transfer from an approximate inverter, the all-length encoding). NOT audited: Section 1 (literature summary;
no paper opened; the web-fetch agent was not launched because it has never worked in a scheduled run);
the cited theorems used as black boxes: OWF implies PRP (HILL, GGM, Luby-Rackoff), Impagliazzo-Luby
(distributional OWF implies OWF), BPP in PH (Sipser-Lautemann) and "NP in P/poly implies PH in P/poly";
"round 54" and "round 56" (referred to for the approximate-counting predicate and the PRP construction, not
reread); Section 6 (table and research plan).

Verdict: second AI audit: no gap found. Theorems A, D (unconditional parts), Lemma C and the query bounds
are self-contained; the uniform polynomial-time statements are conditional on P = NP as stated; Section 5
is conditional on the two cited cryptographic theorems. No GAP, no ERROR, six MINOR.

Findings.

- Theorem A: OK. At most q(q-1)/2 < D-1 nonzero differences, so v exists. A_v(x) = (x_i + v_i x_j)_(i != j)
  has kernel {0, v} (x_j = 0 forces x = 0, x_j = 1 forces x = v), so it is two-to-one, and injective on Q.
  A genuine collision of A_v is {a, a+v}, with at least one endpoint a outside Q. Any c outside
  Q and {a, b} has A_v(c) != A_v(a) (the fibre of A_v(a) is {a, b}); it exists when q + 2 < D. After the
  swap the fibres {a, b}, {c, c+v} become {c, b}, {a, c+v}: still two points each, and g(b) = A_v(a) !=
  A_v(c) = g(a). Neither a nor c is queried. Gate count O(n). Test T1 (exhaustive over the lists of maximal
  admissible size for n = 2). The second hypothesis "q + 3 < D/2" is stronger than needed (MINOR 1).
- Negative control: OK. Centres at mutual distance >= 3 give disjoint stars; two corrupted addresses spoil at
  most two stars, three reconstructions agree with the true affine map, and no other description can reach
  three votes. One of three disjoint pairs {a, a+v} has both endpoints uncorrupted; the output is verified by
  the second-batch answers, so it is a collision of the corrupted map even if a spoiled pair collides by
  accident. Test T2 (n+1 = 15, including corruptions aimed at the stars and at the second batch).
- Lemma B: OK. Existence: (1 - delta/2)^q 2^(2L) < 1 for q > (4 ln 2) L/delta. Under P = NP: the Lautemann
  formula of the amplified gap test is a fixed PH language that accepts pairs at distance >= delta and
  rejects pairs at distance <= delta/2; every accepted pair has distance > delta/2, so the union bound applies
  to the accepted pairs, and a list separating all accepted pairs leaves only pairs at distance < delta.
  Prefix search with a PH predicate is polynomial time under P = NP. Works for inverse-polynomial delta.
- Lemma C: OK. sum floor(m_y/2) >= (D - #nonempty fibres)/2 >= D/4; fewer than delta D changed addresses
  touch fewer than delta D of at least D/4 disjoint pairs. Test T3 (the bound is attained).
- Theorem D: OK. 2^L (1/4)^t < 1 for t > L/2; condition (1) is coNP given (Q, z, W); the hidden map is in V,
  so one listed pair is a collision, recognised from the second-batch answers. Queries O(L). Test T3 (toy
  version of the whole scheme).
- D1, D2: OK as contrapositives of Theorem D (finitely many small n by hardwiring; D2 uses the cited
  collapse-to-circuits fact). The NP-hardness remark is the standard argument.
- Theorem E: OK. For consistent C with disagreement set E against C0, |E| < D/(4B), so the trace on C0
  touches E with probability < 1/4; a trace avoiding E is an accepting computation on C as well; t > L/2
  samples and the union bound; the second batch asks at most t r(n) addresses. Sufficient condition: while
  the union of the packed traces has size <= alpha D there is an accepting trace avoiding it; at the end
  N r >= |union| > alpha D, and the uniform distribution on N disjoint traces has marginals <= 1/N <
  r/(alpha D). Test T4 (packing bookkeeping only). D denotes 2^n here and 2^(n+1) elsewhere (MINOR 4).
- Section 5, forward: OK given the PRP. The truncated permutation is exactly two-to-one for every key; only
  forward queries to the permutation are needed in the reduction. The bound C(q+2, 2)/(2^(2 lambda) - 1)
  holds for adaptive algorithms because the answers to distinct queries form a uniform sequence without
  replacement whatever the strategy, and each pair of them consists of truncation partners with probability
  exactly 1/(N-1) (MINOR 5; test T5a). The all-length argument loses a factor (number of n per lambda),
  polynomial.
- Section 5, reverse, (2): OK. (R1, X1) and (R0, X) are conditionally i.i.d. given (Q, Z, Y); marginally X1
  is uniform and independent of R1, which gives the first delta. Coupling Y with Y0 = h(X) fails with
  probability <= delta; in the modified experiment X1' depends on (Q, Z, Y0) and fresh randomness only, hence
  is independent of R0 given (Q, Z), and its law is within delta of uniform; 2 delta + delta + delta.
  The text is right not to claim independence of R0 and X1. Test T5b (exact).
- Section 5, reverse, (3): OK. Given (Q, Z, Y), X and X1 are i.i.d.; sum_y max_x Pr[X = x, Y = y] <=
  #outputs / D. Test T5b.
- Section 5, transfer and padding: OK. The original input given F(U) is a common kernel, independent of the
  inverter's output given F(U), so the total variation of the triples equals that of the pairs. Success
  probability >= 7/16 - 1/16 - 2^-n (MINOR 6). The all-length solver tries polynomially many t.

MINOR.

1. Theorem A: the hypothesis "q + 3 < D/2" is not used; q + 2 < D suffices for the choice of c.
2. Negative control: the output must be (and is, implicitly) chosen among the pairs whose two second-batch
   answers are equal; "one true collision remains" should be read with this verification.
3. Lemma B: the explicit sample size is q > (4 ln 2) L/delta, and the existence argument for the
   constructive version uses that every pair accepted by the predicate has distance > delta/2.
4. Theorem E: D = 2^n in Section 4, D = 2^(n+1) in Sections 1 to 3 and 5; the WeakPigeon value B <= 4 is
   relative to its own D.
5. Section 5, forward: "by lazy sampling" should be justified as above (uniform sequence without
   replacement, then a union bound over pairs); the naive step-by-step lazy-sampling bound is
   sum_j j/(N-j), slightly larger (test T5a: 5/13 exact, 2/5 the note's bound, 601/1365 the naive bound).
6. Section 5, reverse: with delta = 1/64 the final constant is 3/8 - 2^-n.

Tests. `python3 audits/scripts/audit_weak_pigeon_two_round_pass1.py` (3 s). Output:

    T1 Theorem A: for 190 query lists (all lists of maximal admissible size for n = 2, random for n = 3, 4) a vector v outside the difference set exists, A_v is linear, exactly two-to-one with kernel {0,v} and injective on Q, and for each of its 1720 collisions the swapped map g is exactly two-to-one, agrees with A_v on Q and separates the pair
    T2 negative control (n+1 = 15): five disjoint stars, majority reconstruction, three disjoint pairs {a, a+v}: a verified collision is output in 40/40 runs (corruptions inside stars, the swap family, corruptions aimed at the second batch, random)
    T3 Lemma C: matching of size >= D/4 and destroyed fraction <= 4 * (disagreement fraction) in 300 cases (max ratio 1.000, adversarial changes); Theorem D toy version (D = 64, delta = 1/16, 246 maps): consistent maps pairwise closer than delta, each collides on >= 3/4 of M_C0, a simultaneous list W found with at most 2 sampled pairs and contains a collision of the hidden map: 20 runs
    T4 greedy packing of disjoint traces: number of packed traces >= |union|/r and every address lies in at most one of them: 200 random trace systems
    T5 (a) truncated random permutation on 16 points, 4 exposed points: partner-collision probability 5/13 is the same for every adaptive strategy tested, <= C(4,2)/15 = 2/5 (naive sequential bound 601/1365); (b) exact posterior experiment (D = 64, R = 32): Pr[f_R0(X1) != Y] <= 4 delta in 30 cases (max ratio to delta 0.983), Pr[X = X1] <= R/D (max 0.4693)
    ALL TESTS PASSED

Limits of the tests: nothing computational (PH predicates, prefix search, PRP, Impagliazzo-Luby) is tested;
T3's toy family is 6 clusters of close maps, so the simultaneous list is short; T4 tests only the counting
of the packing; T5b takes the posterior family as given (all seed functions close to a reference), i.e. it
tests (2), (3), not the choice of Q.

A later pass should look at: the exact statements of Impagliazzo-Luby (constant versus inverse-polynomial
statistical distance, uniform adversaries, "all sufficiently large lengths") and of the PRP construction of
round 56; the PH predicate of round 54; the round-58 file (already audited, row 31am) uses Theorem D and
Lemma B of this note: its interface was not rechecked here.
