# Audit of proofs/UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES_CHATGPT.md

## Pass 1 (2026-12-15, run 237, second AI audit)

Audited file: blob f9b967f8f8, repository HEAD ff45e16 (last commit of the file: f6a522a). Scope: the whole file
(80 lines, ChatGPT round 75), read line by line. Audited as proofs and rederived by hand: Section 3 (Theorem A:
certificate count, existence of a heavy accepting cylinder, character inversion, the bound 2 eps, seed and point
mass; of the generation-time paragraph only the self-contained parts: Artin-Schreier tower, trace coordinates,
reduction modulo N), Section 4 (i) to (vi), the arithmetic of Section 2 (width, error, seed exponent, recursion
depth, terminal length, per-level budget, small-bias field size). NOT audited, because the sources could not be
opened (the web-fetch agent was launched once; every request ended with an unanswered permission prompt):
Reingold, Steinke, Vadhan Theorem 7.1, Lemma 7.3, Appendix C; Lee, Lovett, Nareddy, Viola (ECCC TR26-251) Theorem
1.1 and Section 4; Santhanam Definition 18, Theorem 21. Consequently: whether RSV Theorem 7.1 covers all oblivious
read-once programs, whether the parameter choices of Section 2 match Appendix C, whether the LLNV generator has seed
O_{M,D}(log(n / eps)) for composite M on Boolean inputs with eps a statistical distance, and whether the transfer
theorem needs exactly what Theorem A delivers, are all taken from the note. Round 74 (proofs/UNIFORM_SYM_COUNT_CUT_
RANK_SAMPLING_AND_CAUCHY_BARRIER_CHATGPT.md, no audit file) was opened only for the statements of Lemma A, Lemma B,
Theorems C, D; the 'dependency audit' paragraph of Section 2 was checked for consistency with those statements, not
as a proof. Sections 1 and 6 are records.

Verdict: second AI audit: no gap found, CONDITIONAL on the three cited sources (unread) as listed above. No GAP, no
ERROR, eight MINOR (remarks; no statement changed). The part that is the note's own (Theorem A given the generator,
and Section 4) is elementary and complete.

Findings by statement:

- Section 3, count of certificates: OK. sum_{j <= t} C(S, j) M^j <= (t + 1)(MS)^t. A certificate of an actual
  input x has v = q_I(x), so its cylinder is nonempty and contains x; soundness on reachable vectors is all that
  is used, because the cylinder is a set of Boolean inputs. Test T3.
- Heavy cylinder: OK (pigeonhole over at most B cylinders covering density c). log B = O(n^alpha (log n)^a) =
  o(n / log n). MINOR 1 (remark): the threshold 'sufficiently large n' depends on a, alpha, c and is large (for
  alpha = 0.9, a = 3, M = 6 the quantity (log2 B) log2(n + 2) / n is still 2.4 at n = 2^320); the theorem says
  'for every such family and every sufficiently large n', which is what is proved. Whether the transfer theorem
  tolerates a threshold depending on the hidden exponents is part of the unread interface.
- Bound 2 eps: OK. If P(G) and P(U) are eps-close in statistical distance as distributions on Z_M, then
  |E w^{P(G)} - E w^{P(U)}| <= sum_r |Pr_G[P = r] - Pr_U[P = r]| = 2 eps. The inversion formula is character
  orthogonality on Z_M^I; the term a = 0 cancels and the remaining M^{|I|} - 1 terms are averaged with weight
  M^{-|I|}, so the bound does not depend on |I|. P_a has degree <= D. MINOR 2 (remark): what is used is only the
  character bound for every P_a; if the cited theorem is stated with a character bound eps the constant 2
  disappears. Tests T1 (3284 exact identities for M = 2, 3, 4, 6, 12), T2 (16425 cylinders, random G: the cylinder
  error never exceeds the largest character error).
- Conclusion: OK. Pr[G in A] >= beta - 2 eps > 0 for large n; one seed lands in A, which lies inside the accepted
  set; its output has probability >= 2^{-seed length} = 2^{-O_{M,D}(n / log n)}. MINOR 3 (remark): the argument
  also gives total acceptance probability >= beta - 2 eps = 2^{-o(n / log n)}, whichever form the transfer needs.
- Generation-time paragraph, self-contained parts: OK. theta^q = theta + Tr(c) for a root theta of X^p - X - c
  over F_q, so the Frobenius orbit has length p when Tr(c) != 0 and the polynomial is irreducible; the tower
  F_p, F_{p^p}, F_{p^{p^2}}, ... has degree a power of p. MINOR 4 (wording): 'the trace polynomial is nonzero of
  degree < p^j' reads correctly with q = p^j the field size (degree q / p). Bias: sum lambda_i Tr(a b^i) =
  Tr(a f(b)), f nonzero of degree <= n - 1; exact maximal bias (n - 1) / p^h for exponents 0 to n - 1 (<= n / p^h
  as stated). Reduction modulo N: statistical distance r(N - r) / (N 2^b) <= N / 2^{b + 2}. Tests T4, T5, T6. The
  description of LLNV Section 4 (bounded number of recursive calls, only prime alphabets) was NOT checked.
- Section 2 arithmetic: OK. e sqrt(w) = 1 / (6 sqrt(w)) <= 1/6; seed O(sqrt(u) log^3(u) (log u + 2 u^{1/4})) =
  O(u^{3/4} log^3 u); depth (2 / p) ln u = O(sqrt(u) log u); terminal length O(sqrt(u) log(1 / eta)); per level
  O(k log^2 u) with k = O(u^{1/4}); 2^h >= u / mu gives bias <= mu. MINOR 5 (remark): the claim that eta <= e /
  (100 w u^2) is within the budget 4 sqrt(w) R eta <= e depends on the hidden constant of R = O(log u / p); it
  holds once u^{3/2} sqrt(w) / log u exceeds that constant. MINOR 6 (remark): with all constants equal to 1 the
  seed formula is below u only between u = 2^60 and u = 2^100; the statement is asymptotic and nothing in the
  note uses small u. Test T8.
- Section 4 (i): OK (r -> (M / m) r is injective from Z_m to Z_M; a sum of conjunctions of at most D literals is
  an integer polynomial of degree <= D). (ii): OK (fix one true AND; the exact residues of its at most n^alpha
  gates determine the gate values, hence the AND). The density >= 2/3 is a hypothesis, not a consequence. (iii):
  the certificate part is OK (one residue); the lower-bound consequence rests on Santhanam Theorem 21, unread.
  (iv): OK. (v): OK (complement of the range has density >= 1 - 2^{o(n) - n}; parity has no certificate on fewer
  than n coordinates). (vi): OK. Test T7 (1714 accepted inputs of random depth-3 circuits, each with a sound
  certificate; marginals; parity on 5 bits).
- Section 5: MINOR 7 (record): the author's program is not in the repository; 2520 = 10 * 36 + 10 * 216 is
  consistent with ten systems of two and ten of three polynomials. The identity was retested independently (T1),
  not rerun. 36 has order 6 modulo 97 (36^3 = -1).
- Section 6 table: MINOR 8 (wording): the row 'R74 Lemma B width/seed/order: verified' means verified by the
  author against the source; in this audit it is 'arithmetic consistent, source unread'.

Tests: python3 audits/scripts/audit_uniform_acc_rsv_residue_certificates_pass1.py (6 s), output:

    T1 character inversion identities (M = 6, 4, 3, 2, 12): 3284 all exact
    T2 cylinders tested: 16425  max |Pr_G - Pr_U| / max_a |char. difference| = 0.8189 (<= 1)
    T3 certificate count <= B on 6 cases; (log2 B) log2(n+2) / n for alpha = 0.9, a = 3: 2^20: 4e+04; 2^40: 1.6e+05; 2^80: 1.6e+05; 2^160: 1e+04; 2^320: 2.44; 2^640: 9.09e-09
    T4 X^p - X - c has a root in F_q iff Tr(c) = 0, and a basis element has trace != 0: q = 2^1, 2^2, 2^4, 2^6, 3^1, 3^3, 3^4, 5^1, 5^2, 5^3, 7^2
    T5 exact bias of (Tr(a b^i))_{i<n} over all nonzero characters: F_2^6, n=5: 1/16; F_2^8, n=4: 3/256; F_3^3, n=4: 1/9; F_3^4, n=3: 2/81; F_5^2, n=3: 2/25 (= (n-1)/q each)
    T6 reduction modulo N: TV = r(N-r)/(N 2^b) <= N/2^(b+2); max TV / (N/2^b) = 380/1521
    T7 (i) embeddings injective; (ii) accepted inputs with a sound residue certificate: 1714; (iv), (v), (vi) confirmed
    T8 scalar error <= 1/6 for u = 2^4 ... 2^24; seed/u = 13.2 at u = 2^60, 0.0596 at u = 2^100
    ALL TESTS PASSED

A later pass should: read the three sources (LLNV Theorem 1.1 first: composite modulus, Boolean inputs, meaning of
eps, dependence of the seed on M, D), and audit round 74 Lemma B and Theorem C properly.
