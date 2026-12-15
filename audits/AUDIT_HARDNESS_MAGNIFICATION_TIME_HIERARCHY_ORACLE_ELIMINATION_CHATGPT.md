# Audit of proofs/HARDNESS_MAGNIFICATION_TIME_HIERARCHY_ORACLE_ELIMINATION_CHATGPT.md

## Pass 1 (2026-12-15, run 251, second AI audit)

Audited file: blob 3421c4fb35, repository HEAD 5c241db (last commit of the file: 9086f00). Scope: the whole file
(116 lines, ChatGPT round 47), read line by line. Audited step by step: Section 2 (Theorem I and the search
variant), Section 3 (Theorem II: the tally language, the stages, the arity bookkeeping, the decision
procedure for A), Section 4 (Theorem III: counting, rank argument, Fourier bound, the choice of H_m),
Section 6 (Theorem IV and its remarks). Read for logic only, as a sketch: Section 5 (membership of succinct
MCSP with adaptive queries in PH is asserted in three lines, standard, not written out). NOT audited:
Section 1 (literature; no paper opened: Hirahara-Watanabe, MMW, Murray-Williams, Ilango, Hirahara are
quoted for context, and MMW is used once, see MINOR 6); Section 7 and the table (commentary).

Verdict: second AI audit: no gap found. Theorems I, II, III are unconditional and self-contained (III uses
the standard count 2^O(s log s) of circuits of size s); Theorem IV is conditional on P = NP, as stated, and
its unconditional content is the correctness of the masked dyadic merge. No GAP, no ERROR, six MINOR.

Findings.

- Theorem I: OK. q <= M^D < 2^p tags, addresses n_i <= D log2 M <= p; the tagged words are distinct, so A_x
  is well defined and finite; one A_x gate with the tag and zero padding as constants computes T_i with cost
  ell + O(1) <= n_i^c as soon as (alpha log2 M)^c >= 2p + O(1) (c >= 2; test T1 gives the threshold, e.g.
  log2 M > 96 for alpha = 1/4, D = 3, c = 2, additive constant 10: MINOR 1). Every query on the all-YES path
  is then a true YES instance of MCSP^(A_x), so the path is the real computation and its output is L(x) by
  the universal correctness hypothesis; the output of the all-YES simulation does not depend on A_x, hence
  it decides L. The simulation needs no oracle. Search variant: OK under the stated "any valid witness"
  convention.
- Theorem II, language: OK. e = v_2(M) recurs for infinitely many M (M = 2^e times odd); a machine of time
  M^2 polylog M is beaten by the cap M^3 for large M; L is in P.
- Theorem II, stages: OK. The all-YES simulation of the clocked, wrapped R_e is an ordinary algorithm of
  time O(M^2 polylog M), so it differs from L on infinitely many 1^M; at the chosen M_e all its queries are
  encoded at the fresh arity ell_(M_e); later stages write only at larger arities, and a YES answer is
  witnessed by a circuit that uses only arity ell_(M_e), so the witnesses stay valid for the final A; no NO
  answer is ever needed. Arity bookkeeping: ell_M + O(1) <= n^c and room for the tags hold for large M
  (test T2). If the wrapper stops the simulated path at M_e, the unwrapped machine makes an invalid query in
  its real computation with A, so it is not a reduction of the kind the theorem excludes (MINOR 2).
- Theorem II, decidability of A: OK once "select a sufficiently large M" is read as "the least M satisfying
  the listed explicit conditions" (MINOR 3). ell_M <= ell forces log2 M <= (2(ell+1))^(1/c)/alpha + 1 (test
  T2), each candidate costs poly(M) (M >= e bounds the index), so the total is 2^O(ell^(1/c)).
- Theorem III: OK. At most 2^e tables of length N_i <= M^D have circuits of size n^c, e = O((log M)^c
  log log M); the image of a rank-r affine map is uniform on 2^r points, so Pr[YES] <= 2^(e-r) (test T3b);
  the answers of rank > r0 have total YES mass at most q 2^(e-r0-1) <= eta/2; the other answers depend on at
  most q r0 = M^(1-alpha+o(1)) polylog M = o(M) linear forms; all Fourier coefficients of (-1)^F have modulus
  2^-m (test T3a, exact); Parseval and Cauchy-Schwarz give 2^((R-M)/2), attained in 31 of 160 toy cases.
  With H_m(x) = [x = 1^m and 1^m in L], an M^(1+o(1)) algorithm for F would decide L on 1^m in time
  m^(1+o(1)) (MINOR 4).
- Section 5: logic OK (B has no 2^o(m) algorithm because bin(M) is computable from 1^M in near-linear time;
  under P = NP a PH algorithm for B contradicts this). The PH membership is a sketch (MINOR 5).
- Theorem IV: OK. By induction a representative of a dyadic interval I equals T on W cap I; the merge
  condition is therefore "D = T on W cap I", i.e. exactly extendibility on I; failure of a child implies
  failure of the parent, and a global solution is a solution on every interval. Only two properties of the
  circuit class are used: constants have size <= s, and the search problem is in PH for A in PH. Test T4:
  the algorithm (binary-counter stack, depth <= n+1) agrees with brute force on 8000 instances for two toy
  classes; the control "drop the mask at merges" produces false failures, as the note says. The two-pass
  variant is Theorem IV itself with W = 1 and A empty applied to the mask table (MINOR 6).

MINOR.

1. Theorem I: "for all sufficiently large M" hides a threshold depending on alpha, D, c and the O(1) of the
   gate accounting; below it the hardwired table is of size 2^(M0), a constant.
2. Theorem II: the case where the wrapper fires on the all-YES path at M_e is not spelled out; it is covered
   because the path up to the invalid query is a real computation with A.
3. Theorem II: for A to be well defined and decidable, M_e must be the least M with: M >= e, M > M_(e-1),
   ell_M larger than every earlier arity, the explicit arity inequalities, and all-YES output different from
   L(1^M). "Sufficiently large" should be read this way.
4. Theorem III: "the tally language restricted to length m" is the indicator of the single string 1^m; the
   sum over replaced answers is at most q 2^(e-r0-1) <= eta/2, so the final bound is 1/2 + eta/2 + o(1).
5. Section 5: the PH membership of the succinct problem with poly(log M) adaptive queries and of the search
   version is asserted, not proved; it is standard (P^PH = PH).
6. Theorem IV: the reference to MMW for the mask synthesis can be replaced by Theorem IV itself
   (W = 1, A empty), so the two-pass statement does not depend on the cited paper.

Tests. `python3 audits/scripts/audit_time_hierarchy_oracle_elimination_pass1.py` (under 1 s). Output:

    T1 Theorem I: tagged oracle A_x has no conflicts and one gate (tag, address, zero padding) computes every simulated table: 200 random paths OK; arity condition 2p+10 <= n_min^c holds for all log2 M > L0, (alpha, D, c, L0) = [(1.0, 2, 2, 6), (0.5, 2, 2, 18), (0.25, 3, 2, 96), (0.25, 3, 3, 20)]
    T2 Theorem II: every index e = v_2(M) recurs; ell_M nondecreasing; ell_M + 10 <= n^c and tags fit (2p + 10 <= ell_M) for log2 M >= L1; log2 M <= C (2(ell_M+1))^(1/c) with C <= 1/alpha + 1: (alpha, c, L1, max ratio, 1/alpha+1) = [(1.0, 2, 11, 1.0, 2.0), (0.5, 2, 36, 2.0, 3.0), (0.3, 3, 19, 3.333, 4.333)]
    T3a Theorem III: all 64 Fourier coefficients of (-1)^F have modulus 2^-m (m = 3, 40 random H); max over ALL decoders g of R linear forms of |E[f g]| <= 2^((R-M)/2): 160 cases OK, equality in 31
    T3b YES probability of an affine query <= |E| 2^-rank, and best-decoder agreement <= 1/2 + 2^((R-M)/2)/2 + (mass of replaced answers): 300 toy reductions OK (max agreement - bound = 0.0000)
    T4 Theorem IV (n = 4, class = formulas with <= 2 leaves, 58 functions): masked dyadic merge with a binary-counter stack (depth <= n+1) agrees with brute force on 4000 instances (3628 feasible, returned circuit valid); control: dropping the mask at merges gives a false failure on 3606 of 3628 feasible instances
    T4 Theorem IV (n = 4, class = formulas with <= 3 leaves, 314 functions): masked dyadic merge with a binary-counter stack (depth <= n+1) agrees with brute force on 4000 instances (3842 feasible, returned circuit valid); control: dropping the mask at merges gives a false failure on 3769 of 3842 feasible instances
    ALL TESTS PASSED

Limits of the tests: T1 and T2 check only the encoding and the arithmetic of the arities; no oracle machine
is simulated and no instance of MCSP^A is solved, so Theorems I and II rest on the reading of the proofs.
T3 is at M = 6 with tables of length 8 and random YES-sets (not circuit classes); in T3b most maps have full
rank, so the low-rank branch is exercised mainly by T3a. T4 uses n = 4 and formula classes with at most 3
leaves and no oracle gates; the P = NP step and the time bound are not testable.

A later pass should look at: the exact circuit-size convention of MMW for oracle gates (the note charges
fan-in plus O(1)); Hirahara-Watanabe Lemma 4.1 against Theorem I; a written proof of the Section 5 PH
membership; the next round's use of Theorem IV (Hirahara 2022 construction).
