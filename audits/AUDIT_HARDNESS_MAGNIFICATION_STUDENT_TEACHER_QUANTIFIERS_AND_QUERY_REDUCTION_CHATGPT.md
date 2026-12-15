# Audit of proofs/HARDNESS_MAGNIFICATION_STUDENT_TEACHER_QUANTIFIERS_AND_QUERY_REDUCTION_CHATGPT.md

## Pass 1 (2026-12-15, run 247, second AI audit)

Audited file: blob f7bc571698, repository HEAD 6acfbd0 (last commit of the file: 93c4119). Scope: the whole file
(111 lines, ChatGPT round 54), read line by line. Audited step by step: Section 2 (Theorem A), Section 3
(model, Lemma B, Theorems C, D and the boundary remarks), Section 4 (Theorem E), Section 5 (Lemmas F, G,
Theorem H, Corollary H1, the "locality control" paragraph). NOT audited: Section 1 (no paper opened: the
descriptions of Carmosino-Grosser and CJSW, in particular that the note's game model matches the published
definitions, are taken as stated), the last paragraph of Section 5 (informal), the research decision.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR. All main statements are implications
from P = NP or NP in P/poly (or equivalences with NP not in P/poly); nothing unconditional about complexity
classes is claimed, and the audit found none hidden.

Findings.

- Theorem A: OK. Bad_M is a Boolean combination of an NP and a coNP predicate; "the prefix u has an extension
  in Bad_M" is Sigma_2 on (1^N, u); under P = NP the prefix search is polynomial in N and ends in an element
  of Bad_M when the empty prefix passes (test S1). The sentence that a subquadratic machine errs at
  infinitely many lengths is the imported lower bound, not audited.
- Lemma B: OK as the standard correspondence between direct-connection uniform constant-depth circuits of
  size 2^poly(n) and PH: Val(gate) is defined by a fixed number of quantifier blocks over gate names of
  poly(n) bits, gate types and wires being polynomial-time predicates. It needs, as the text says, that bit
  i of a padded reply is computable in polynomial time from the compact description.
- Theorem C: OK. NP in P/poly implies PH in P/poly (the inner coNP predicate has circuits; with them as
  advice the outer level is NP with advice, and Circuit-SAT has circuits; induction). Stage j: the bit
  language is one fixed PH language on inputs (n, b in binary, address, compact history of length
  <= n^(a_j)), of length poly(n) with an exponent not depending on b when n >= b; its circuits with the
  history hardwired give CC(T_j) <= n^(d_j), and this circuit is a legal reply as soon as b > d_j; its
  description gives a_(j+1). Finitely many stages, so B = max d_j works.
  MINOR 1: the induction needs the order of choices "student, hence all d_j and a_j, then b > B, then n
  large"; the constants a_j depend on the reply format, so "standard encodings" is a hypothesis of the
  theorem (the text says it in the model paragraph and in the table of Section 6, not in the statement).
- Theorem D: OK. If NP is not in P/poly then SAT has no polynomial-size circuits; if CC(SAT_n) <= n^b for all
  large n it would have them, so for each b there are infinitely many n with CC > n^b; the one-proposal
  student is a depth-2 circuit of size 2^poly(n) with constants computed by the uniformity machine. The
  equivalence is for the IO-ST model only, as the text insists.
  MINOR 2: the truth table of SAT at input length n is the N = 2^n bit proposal; the padding of formulas to
  every length n should be fixed (any standard one works).
- Boundary remark (exponent depending on b): OK; the first prefix of length O(n^b log n) not realized by
  any circuit of size n^b exists by counting and its zero-fill has complexity > n^b (test S5).
- Theorem E: OK (one fixed PH language with z hardwired).
- Lemma F: OK. Miss probability (1 - eta)^q <= e^(-eta q); union bound over at most 2^(2L) pairs; any
  q > 2 L ln 2 / eta works (test S2).
- Lemma G: OK as the Sipser-Gacs-Lautemann argument on a promise problem; with error < 1/(10R) and R + 1
  shifts both counting conditions hold (2^R (1/(10R))^(R+1) < 1; (R+1)/(10R) < 1; test S4). The resulting
  Sigma_2 predicate is total; under P = NP it is a total P predicate that is correct outside the gap.
- Theorem H: OK. B accepts at distance >= 2 eta and rejects at distance <= eta, so every accepted pair is at
  distance > eta and Lemma F gives a list that is not Bad; Bad is NP once B is in P; the extension predicate
  is Sigma_2, so the list is found by prefix search before any query (nonadaptive). For a promised target C
  and any consistent D: B(C, D) = 0, hence distance < 2 eta = eps/2, hence |mean(D) - mean(C)| < eps/2 and
  mean(D) is on the correct side of 1/2 with margin > eps/2, inside the promise of Lemma G. q eps^2 =
  O(n^-2 log n).
  MINOR 3: B need not be symmetric and Bad must quantify over ordered pairs (or B must be symmetrized);
  the proof uses the pair (C, D) in one order only. Test S3 uses asymmetric random B.
  MINOR 4: q has to be a concrete function of n (explicit constant of Lemma F for the chosen gate-list
  encoding), since the uniform algorithm must know it; any q > 2 L ln 2 / eta with L the encoding length.
- Corollary H1: OK. MINOR 5: since Theorem H gives an algorithm correct at every n, the contrapositive needs
  only that every such algorithm errs at some n; the stated "infinitely many n" is a stronger hypothesis
  and the implication holds a fortiori.
- "Locality control": OK; opposite-label promised tables are at distance >= 2 eps, so a list of Lemma F
  with eta <= 2 eps determines the label of every promised sample pattern.

Tests. `python3 audits/scripts/audit_student_teacher_quantifiers_query_reduction_pass1.py` (5 s), last line
`ALL TESTS PASSED`. The circuit classes are exact (all nodes of all AND/OR/NOT gate lists with at most s
gates). Output:

    S1 Theorem A: prefix search on 320 toy machines (lengths 1..8): returns a genuine error iff one exists
    S2 Lemma F (n=8, size<=2, 690 functions, L=9.4): eta=1/8: q=106, 237705 far pairs, 40/40 random lists separate all; eta=1/4: q=54, 229809 far pairs, 39/40 random lists separate all
    S2 Lemma F (n=5, size<=3 (q > 2^n: nearly vacuous), 872 functions, L=9.8): eta=1/8: q=110, 378746 far pairs, 40/40 random lists separate all; eta=1/4: q=56, 360796 far pairs, 40/40 random lists separate all
    S3 Theorem H (size<=2, n=8, eps=1/4, eta=1/16): 4 gap tests (two extreme, two random and asymmetric), good lists of [28, 28, 28, 30] addresses; 1352 (promised target, consistent hypothesis) pairs: label always correct, |mean(D)-1/2| >= 1/4 >= eps/2
    S3 Theorem H (size<=2, n=8, eps=1/8, eta=1/32): 4 gap tests (two extreme, two random and asymmetric), good lists of [28, 29, 30, 29] addresses; 2696 (promised target, consistent hypothesis) pairs: label always correct, |mean(D)-1/2| >= 1/8 >= eps/2
    S3 Theorem H (size<=2, n=7, eps=1/4, eta=1/16): 4 gap tests (two extreme, two random and asymmetric), good lists of [26, 23, 26, 26] addresses; 960 (promised target, consistent hypothesis) pairs: label always correct, |mean(D)-1/2| >= 1/4 >= eps/2
    S3 Theorem H (size<=3, n=5, eps=1/4, eta=1/16): 4 gap tests (two extreme, two random and asymmetric), good lists of [21, 20, 22, 20] addresses; 1477 (promised target, consistent hypothesis) pairs: label always correct, |mean(D)-1/2| >= 3/16 >= eps/2
    S3 Theorem H (size<=4, n=4, eps=1/4, eta=1/16): 4 gap tests (two extreme, two random and asymmetric), good lists of [15, 15, 15, 15] addresses; 1383 (promised target, consistent hypothesis) pairs: label always correct, |mean(D)-1/2| >= 3/16 >= eps/2
    S4 Lemma G: with error < 1/(10R), R+1 shifts: 2^R (1/10R)^(R+1) < 1 and (R+1)/(10R) < 1 for R = 1..399
    S5 Section 3 boundary: n=4, size <= 3 (318 functions): first unrealized prefix has length 4 <= ceil(log2 #functions)+1 = 10; its zero-fill 0110000000000000 is outside the class
    S5 Section 3 boundary: n=4, size <= 4 (886 functions): first unrealized prefix has length 5 <= ceil(log2 #functions)+1 = 11; its zero-fill 0110100000000000 is outside the class

Limits of the tests: the toy classes are tiny (at most 886 functions) and S2 on n = 5 is nearly vacuous
(q exceeds the table length); S3 is the meaningful one (inclusion-minimal good lists, every consistent
hypothesis, adversarial gap tests). Lemma B, Theorems C, D, E are complexity-theoretic and were audited by
reading only.
