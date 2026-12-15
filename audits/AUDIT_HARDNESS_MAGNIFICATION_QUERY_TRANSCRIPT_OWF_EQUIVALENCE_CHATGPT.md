# Audit of proofs/HARDNESS_MAGNIFICATION_QUERY_TRANSCRIPT_OWF_EQUIVALENCE_CHATGPT.md

## Pass 1 (2026-12-15, run 252, second AI audit)

Audited file: blob 3111f84a01, repository HEAD 54d9509 (last commit of the file: 61c525d). Scope: the whole file
(120 lines, ChatGPT round 56), read line by line. Audited step by step: Section 1 last paragraph (model and
parameters), Section 2 (robust promise, Theorem A, Corollary A1, the boundary paragraph), Section 3
(definition, the remark that negligible advantage is impossible), Section 4 (construction, exact means, PRP
hybrid, birthday coupling, KL / Pinsker), Section 5 (q0, separation of opposite labels, the map (3), the
predictor, the all-length version, the appeal to Yao), Section 6 (Corollaries B1, B2). Interface reread:
round 54 (s = n^k, epsilon = n^-(k+2), Theorem H, Corollary H1; audited in run 246, row 31al). NOT audited:
Section 1 literature (no paper opened); Section 7 (decision). Imported theorems, not read: HILL, GGM,
Luby-Rackoff (OWF gives a PRP family secure against forward queries), Yao's amplification (weak OWF gives
OWF), Boppana-Hastad-Zachos (coNP in AM collapses PH).

Verdict: second AI audit: no gap found, conditional on the imported theorems (Theorem A itself is
unconditional). No GAP, no ERROR, five MINOR.

Findings.

- Section 2, promise: OK. If the target has margin epsilon and Q separates all pairs of size-s circuits at
  distance >= epsilon/2, every consistent circuit is at distance < epsilon/2 from the target, so its mean is
  > 1/2 + epsilon/2 (resp. < 1/2 - epsilon/2).
- Theorem A: OK. Hoeffding with deviation epsilon/4: 2 exp(-2 R epsilon^2/16) = 2 exp(-R epsilon^2/8); union
  over 2^L descriptions; the event depends only on Arthur's addresses, so Merlin's adaptive choice of the
  witness is covered. YES: a consistent witness exists and every consistent witness has empirical mean
  >= 1/2 + epsilon/4 > 1/2. NO: every consistent circuit has empirical mean <= 1/2 - epsilon/4. R, |Q| and
  the witness are polynomial. Advice: one good list per n. Test T1 (toy class, with a control list for which
  the simultaneous event fails).
- Corollary A1: OK. A many-one reduction of SAT into the promise puts SAT in AM and in coAM; coNP in AM;
  BHZ (imported).
- Boundary paragraph: OK (a consistent circuit of mean in the gap defeats the test; T1 counts 465 toy
  transcripts outside the robust promise).
- Section 3: OK. One uniform query predicts b with probability (mu_1 + 1 - mu_0)/2 >= 1/2 + epsilon.
- Section 4, construction: OK. The threshold of a permutation at t_b has exactly t_b ones; padding does not
  change the mean; e = ceil(epsilon H) gives p_1 >= 1/2 + epsilon and e/H <= epsilon + 2^(-2 lambda)
  <= 2 epsilon. Size poly(lambda) <= n^k = lambda^(Dk) for D large. Test T2.
- Section 4, hybrid: OK. The distinguisher simulates the threshold oracle with forward queries and outputs
  [A guessed b]; q is polynomial since A is polynomial time. Random permutation against independent uniform
  values on distinct addresses: statistical distance <= q(q-1)/(2H) (lazy sampling). Then the transcript is
  a randomized function of at most q i.i.d. Bernoulli(p_b) bits; KL <= chi-square; Pinsker; success
  <= 1/2 + TV/2. Test T2: exact optimum over ALL adaptive strategies on small H equals
  1/2 + TV(hypergeometric)/2, and the chain of bounds holds numerically.
- Section 5, q0: OK. q0 epsilon^2 = C (L + lambda + 1) epsilon (1 + o(1)) -> 0 using lambda <= n (test T4).
  Opposite labels: means differ by >= 2 epsilon, hence distance >= 2 epsilon; agreement on Q with probability
  <= (1 - 2 epsilon)^q0 <= exp(-2 epsilon q0); union over 2^(2L) pairs.
- Section 5, predictor: OK. A verified preimage (b', r', Q') has Q' = Q and S_b'(r') agreeing with the
  oracle on Q; on a good Q, since every seed of both samplers is promised, b' = b. Success
  >= (p - Pr[bad Q]) + (1 - p)/2. The challenge has exactly the distribution of F on uniform inputs. q0
  nonadaptive queries, polynomial time. Test T3 (toy sampler pair, all lists Q enumerated, adversarial
  inverter that returns an opposite-label preimage whenever one exists; control with one unpromised seed).
- Section 5, all lengths: OK. Lengths t in [lambda^B, (lambda+1)^B) share lambda; the challenge (Q, z) is
  the same for all of them; the predictor tries all t with the same q0 answers. Weak one-wayness with
  failure >= 1/2 for all large t follows; Yao (imported).
- Corollary B1: OK. Section 4 holds for every probabilistic polynomial-time A with o(epsilon^-2) queries, in
  particular for the deterministic nonadaptive solvers of round-54 H1; success <= 1/2 + o(1) at every large
  lambda gives an erring promised circuit at n = lambda^D. The refuter outputs (C_(K,b), b) when the
  simulated solver answers 1 - b; each trial succeeds with probability >= 1/2 - o(1).
- Corollary B2: OK. No OWF implies (Yao, contrapositive) that the padded map is not weakly one-way with
  failure 1/2: some PPT inverter has success > 1/2 at infinitely many t; the predictor then has success
  >= 3/4 - 2^-lambda at the corresponding lambda.

MINOR.

1. Theorem A: explicit constant C = 40; the advice list comes from the probabilistic argument.
2. Section 4: explicit bound 1/2 + (1/2) sqrt(q chi-square/2) + q(q-1)/(2H) + PRP advantage, chi-square
   <= 64 epsilon^2 (1 + o(1)); adaptivity does not help against a random permutation.
3. Section 5: C = 1 suffices in q0; the challenge distribution is exact.
4. Section 5: reading of "p = o(1)" (below every constant for all large lambda).
5. Corollary B1: n = lambda^D determines lambda; link to "infinitely many n" of H1.

Tests. `python3 audits/scripts/audit_query_transcript_owf_equivalence_pass1.py` (under 1 s). Output:

    T1 Theorem A on a toy class (N = 8, eps = 1/4): verifier correct on 56 robust YES and 56 robust NO transcripts on the simultaneous event; 465 transcripts outside the robust promise; control: with a bad sample list 8 NO-side tables pass the YES test; constant C = 40 suffices in 15 (L, eps) cases
    T2 Section 4: threshold of a permutation has mean exactly t_b/H (160 cases, also with padding); optimal adaptive success equals 1/2 + TV(hypergeometric)/2 by exhaustive recursion over all strategies: (H, e, q, value) = [(6, 1, 3, '4/5'), (8, 1, 4, '5/7'), (8, 2, 3, '25/28')]
       chain success <= 1/2 + TV(binomial)/2 + q(q-1)/(2H) <= 1/2 + sqrt(q chi2/2)/2 + q(q-1)/(2H): 33 parameter triples OK (floating point), max ratio of the true advantage to the final bound 0.707
    T3 Section 5 on a toy sampler pair (N = 8, tables of weight >= 7 / <= 1, eps = 3/8, q0 = 4, all 4096 lists Q): Pr[bad Q] = 25/256; adversarial full inverter: predictor success 4501/4608 >= 1 - Pr[bad Q]; partial inverter with p = 401/576: success 3857/4608 >= 1/2 + p/2 - Pr[bad Q] = 1729/2304
       pairwise agreement bound exp(-2 eps q0): 81 pairs OK; union bound with C = 1: 27 (L, lambda, eps) cases OK; control with one unpromised seed: an opposite-label preimage exists for the planted challenge with probability 1 over Q
    T4 q0 eps^2 -> 0: (k, n, q0 eps^2) = [(1, 64, '1.99e-03'), (1, 1024, '1.15e-05'), (1, 65536, '4.19e-09'), (2, 64, '2.94e-03'), (2, 1024, '1.91e-05'), (2, 65536, '7.45e-09'), (3, 64, '4.39e-03'), (3, 1024, '2.86e-05'), (3, 65536, '1.12e-08')] ; floor(t^(1/B)) = lambda exactly on [lambda^B, (lambda+1)^B)
    ALL TESTS PASSED

Limits of the tests: all tests are toy models of the combinatorial and statistical cores. T1: the "circuit
class" is a set of 74 truth tables on 8 addresses, the good list is the balanced list (not a random one).
T2: permutations on at most 64 points; the exhaustive optimum over adaptive strategies only for
(H, q) = (6, 3), (8, 4), (8, 3); the large-parameter chain is floating point and uses the hypergeometric
formula. T3: sampler pair = all tables of weight >= 7 / <= 1 on 8 addresses, q0 = 4 (a first version with
weights 6 / 2 and q0 = 3 was vacuous, every list being bad, and was replaced). No cryptographic statement is
tested: the PRP step, HILL / GGM / Luby-Rackoff, Yao and BHZ are imported. The circuit-size claim (PRP plus
comparator within n^k for D large) rests on the reading only.

A later pass should look at: the exact statement of Yao's amplification used (inverter success bounded away
from 1 for all large lengths, uniform adversaries) against the ITCS 2026 reference; whether "forward-query
PRP security" is what Luby-Rackoff with a GGM PRF gives at domain size 2^(2 lambda) with security parameter
lambda; Lemma F of round 54 against the constant in q0.
