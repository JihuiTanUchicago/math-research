# Audit of proofs/HARDNESS_MAGNIFICATION_KT_TALLY_HIERARCHY_EXTRACTION_CHATGPT.md

## Pass 1 (2026-12-15, run 244, second AI audit)

Audited file: blob 80370b71aa, repository HEAD 5546b65 (last commit of the file: 4e21366). Scope: the whole file
(98 lines, ChatGPT round 49), read line by line. Audited as proofs and rederived by hand: Section 2 (tally
hierarchy language with dense refuting lengths), Section 3 (Theorem A), Section 4 (Theorem B and the refuter
formulation), Section 5 (Theorem C and the noncircularity check). Read for logic only, NOT audited: Section 6
(a sketch of a conditional upper bound "by exactly the MMW induction"; the MMW induction was not opened and
the sketch has no complete argument to check), Sections 1, 7, 8 (literature, plan, self-assessment). No cited
paper was opened in this run (McKay-Murray-Williams, Allender, Saks-Santhanam, Hu-Lu-Oliveira, Brandt).
Round 48, named in the status line (blob d642b0e92b = HARDNESS_MAGNIFICATION_SECRET_SHARING_MASK_LEAKAGE,
unaudited), is not used in any proof of this file.

Verdict: second AI audit: no gap found (Sections 2 to 5), conditional on relation (1) between KT and circuit
size (Allender; quoted, not read; the exponent d and the form with the additive n + 2 are taken as stated).
Theorem A is a statement about a hypothetical reduction, and the statement "the reduction would imply
P != NP" (Section 8 A) rests on the MMW theorem, not audited. No GAP, no ERROR, six MINOR (remarks only; no
statement changed).

Findings by section.

- Section 2: OK. L(1^M) = not (machine v_2(M) accepts 1^M within M^3 of its own steps). L is in P (clocked
  universal simulation). If B halts within M^3 steps for all large M (in particular if it runs in time
  M^2 polylog M), then B(1^M) != L(1^M) for every large M with v_2(M) = e_B. Such M are the M = 2^e (mod
  2^(e+1)); the interval [2^(m-1), 2^m) contains one exactly when m >= e + 1 (test S1, e < 12, m <= 25).
  MINOR 1: the diagonal works against every machine that halts within M^3 steps on large unary inputs, not
  only time M^2 polylog M; this is used implicitly in Theorem B.
- Section 3, Theorem A: OK. The all-YES simulation B is an ordinary machine of time O(M^2 polylog M); on a
  refuting M its output differs from that of R with the true oracle, which is correct. Take the first query
  on the all-YES path whose true answer is NO: all earlier answers given by B were the true ones, so the two
  computations coincide up to and including that query (test S2: 20000 random adaptive reductions, 7616 with
  different outputs, the property holds in each); the query is therefore correctly reached, N >= M^alpha is a
  power of two, and KT^A(T) > p(N) >= 2^sqrt(alpha log2 M). With (1): CC >= (KT/K)^(1/d) - r - 2 with
  r <= D log2 M, which is 2^(Omega(sqrt m)) (test S5a, explicit constants).
  Packing: the fields (v, j, a) have m, K0 m, K0 m bits; the number of queries and their lengths are at most
  c M^2 < 2^(K0 m) for large m since K0 >= 5 (test S3); r <= D m < K0 m; fixing v, j and the high address
  bits to constants gives exactly T (test S3, toy); G is computed in time 2^O(m) with no oracle; for general
  n the first (1 + 2 K0) floor(n/(1 + 2 K0)) bits are used. Restriction does not increase circuit size.
  MINOR 2: malformed queries must be answered as the true oracle answers them (the note says so); only then is
  the first divergence a falsely answered YES. The hypothesis "time O(M^2) on all answer paths" is what makes
  the all-YES path halt in time.
  MINOR 3: "for all sufficiently large n" can be very large with pessimistic constants: for K = 100, d = 6,
  alpha = 1/100, D = 10 the inequality of S5a starts near m = 2.6 * 10^6. Asymptotic statement, harmless.
- Section 4, Theorem B: OK. If the majority of the fake runs (ties broken in a fixed way) is wrong, at least
  half of the seeds have a wrong fake run; at most a third have a wrong real run; so some seed has different
  real and fake outputs, and Theorem A's first-wrong-YES argument applies to that seed (test S4). The seed
  field has at most kappa m bits.
  MINOR 4: the cutoff kappa < 1 is not needed for the time accounting with the clock M^3 of Section 2: the
  enumeration costs M^(1 + kappa + o(1)), below M^3 for every fixed kappa < 2 with the same L. The note's
  remark that larger coefficients need a larger clock applies from kappa >= 2 on.
- Section 4, refuter formulation: OK as stated (the thresholds and length bounds are then relative to the
  source inputs of lengths between M^alpha0 and M^D0, which changes only the constants; every M gives an
  address length O(log M), so the conclusion is almost everywhere).
- Section 5, Theorem C: OK. (ii) -> (i): H(x) = bit x of T_(2^|x|) is in E; CC >= (KT/K)^(1/d) - n - 2 (test
  S5d). (i) -> (ii): B > C + 2, m = floor(n/B); the table of H_m costs 2^((C+1)m) poly(m) = O(2^n) (test
  S5c); T_N(x) = h(x mod 2^m) (test S5e), CC(T_N) >= CC(H_m); if KT(T_N) <= 2^(gamma' n^beta) then
  CC(T_N) <= K (2^(gamma' n^beta) + n + 2)^d < 2^(gamma m^beta) for large n.
  MINOR 5: an explicit choice is gamma' = gamma/(2 d B^beta) (test S5c: with K = 100, d = 6, C = 3,
  gamma = 1/10, beta = 1/4 the inequality starts near n = 5 * 10^14).
- Section 5, noncircularity check: OK. The predicate "the prefix has an extension of length N that differs
  from every circuit of size <= N^delta at some address" is Sigma_2 with strings of length poly(N) (the
  innermost quantifier ranges over N addresses and is a deterministic loop); under P = NP it is in time
  poly(N); the number of circuits of size N^delta is 2^(O(N^delta log N)) < 2^N, so the empty prefix has a
  hard extension and the bit-by-bit choice keeps one. The resulting language is in E with CC > 2^(delta n).
- Section 6: NOT audited (see scope).
  MINOR 6: Section 6 states "This is an unconditional short PH-oracle algorithm" and "under P=NP in
  N poly(p(N)) time by exactly the MMW induction" without an argument that can be checked here; it should be
  read as a sketch conditional on the MMW induction, as its title ("scope, not a claimed hardness transfer")
  suggests.

Tests. `python3 audits/scripts/audit_kt_tally_hierarchy_extraction_pass1.py` (2 s), last line
`ALL TESTS PASSED`. Selected output:

    S1 v_2(M) = e has a solution in [2^(m-1), 2^m) exactly for m >= e + 1 (e < 12, m <= 25)
    S2 20000 random adaptive reductions, 7616 with all-YES output different from the true output: in each the first NO instance on the all-YES path is reached with all earlier answers correct
    S3 restriction of the packed function to (v, j, high address bits = 0) is the query table (toy, all tables)
    S4 if the majority of the fake runs is wrong and at most a third of the real runs are wrong, some seed has different real and fake outputs (all S < 200; 5000 simulations)
    S5a K=100 d=6 alpha=0.01 D=10: (p/K)^(1/d) - Dm - 2 > 2^(gamma0 sqrt m) with gamma0 = sqrt(alpha)/(2d) = 0.0083 for all tested m > 2562107
    S5c K=10 d=3 C=2 gamma=0.5 beta=0.5, B=5, gamma' = 0.03727: contradiction inequality holds for all tested n > 57830; table time 2^((C+1)m) m^5 <= 2^n for n > 35
    S5d K=10 d=3 gamma'=0.5 beta=0.5: (KT/K)^(1/d) - n - 2 > 2^(gamma' n^beta/(2d)) for all tested n > 4999

The tests are arithmetic and combinatorial checks of the reduction argument; nothing about KT or circuit size
of concrete strings can be tested at this scale.

What a later pass should look at: relation (1) and the MMW Theorems 1.7, 4.2 against the sources (a human with
the papers); Saks-Santhanam Theorems 7, 8 for the comparison of Section 1; Section 6 once the MMW induction
is written out; round 48 (unaudited) for the reduction this theorem is applied to.
