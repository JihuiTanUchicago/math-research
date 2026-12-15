# Audit of proofs/HARDNESS_MAGNIFICATION_QUERY_LINEAR_DECODER_AND_PROJECTED_ADVERSARY_CHATGPT.md

## Pass 1 (2026-12-15, run 247, second AI audit)

Audited file: blob 3bed70a640, repository HEAD 6acfbd0 (last commit of the file: 93c4119). Scope: the whole file
(108 lines, ChatGPT round 55), read line by line. Audited step by step: Section 2 (Theorem A), Section 3
(Theorem B), Section 4 (Theorem C), Section 5 (Theorem D). NOT audited: Section 1 (sources; no paper opened:
the Naor-Schulman-Srinivasan universal-set theorem is used as quoted, size 2^l l^O(log l) log n), the
comparison with "round 54" beyond the statements reread in the same run (see
audits/AUDIT_HARDNESS_MAGNIFICATION_STUDENT_TEACHER_QUANTIFIERS_AND_QUERY_REDUCTION_CHATGPT.md), the
literature and priority remarks, the research decision of Section 6.

Verdict: second AI audit: no gap found (Theorem B conditional on the quoted universal-set theorem). No GAP,
no ERROR, five MINOR.

Findings.

- Theorem A: OK. After projection to the first d bits and aggregation, score(h) = sum_a W(a) h(a) for every
  h depending on these bits. Parseval sum_u H(u)^2 = 2^d ||W||_2^2; H(0)^2 <= ||W||_1^2 <= q ||W||_2^2;
  hence a nonzero u with H(u)^2 >= (2^d - q)/(2^d - 1) ||W||_2^2 >= ||W||_2^2 / 2 >= ||W||_1^2 / (2q) as
  soon as q <= 2^(d-1). delta = 2^-l lies in [2 eps, 4 eps). The 2^l cells partition the support of W, so
  one has mass <= delta ||W||_1; j is free on it and u_j = 1, so h0 is balanced on the cell and the mean of
  h_plus is exactly delta (asserted exactly in test T1). Score change <= 2 delta ||W||_1 < 8 eps ||W||_1 <
  ||W||_1 / sqrt(2q). score(h_minus) = - score(h_plus) > 0 > score(h_plus): a rule "YES iff score >= theta"
  (or > theta) needs score(h_plus) >= theta > score(h_minus), impossible. W = 0: every function of the first
  d bits has score 0, the two constants are not separated.
  MINOR 1: the l cell coordinates must be taken among the first d coordinates (the text only says l < d);
  the witness then depends on the first d bits only, which the aggregation step needs.
  MINOR 2: the proof needs only q < eps^-2 / 128 (1/sqrt(2q) > 8 eps); the stated 1/256 is safe. "DeMorgan
  size" is a gate count of a circuit over AND, OR, NOT with NOT charged, not a formula size: at most
  4(|u| - 1) + 1 gates for the affine parity, at most 2l - 1 for the cell test, 1 for the overwrite, 1 more
  for the complement, total <= 4(d - 1) + 2l + 3 <= 0.4 n + O(log n) (built as gate lists in test T2).
- Theorem B: OK. Distinct nonzero v_i, v_j are linearly independent over F_2, so the centre bits are pairwise
  independent and uniform; 2^r <= 2(n + 1) centres. A centre with at least two mismatches against the
  pattern of U has its whole star outside U, and the star determines the affine form. Chebyshev:
  Pr[X <= 1] <= (l/4) / (l/2 - 1)^2 = l / (l - 2)^2 <= 3/8 for l >= 6 (test T3a checks the claim exhaustively
  for five pairs (n, l): the worst fraction of bad centres is 0.188). Second stage: a centre a in U exists by
  universality; either a or its flip in the free essential coordinate is a mismatch, and every mismatch has
  value c; mean(f) = 1/2 + (2c - 1) delta / 2 and delta >= 2 eps. The hypothesis "one essential coordinate
  outside the fixed coordinates" is used twice (the flip stays in U; p is balanced on U); both uses are
  legitimate. The witnesses of Theorem A satisfy it (coordinate j), with the same l.
  MINOR 3: the query count of the second stage is (n + 1) 2^l l^O(log l) log n and the final bound uses
  l^O(log l) log n = n^o(1) for l = O(log n), as stated; this is the only place where the imported theorem
  enters, and with any (n, l)-universal set of size S the count is O(n^2 + n S).
- Theorem C: OK. mean(g) = 1/2 - delta0/2; the two least queried cells other than V carry at most
  2q/(K - 1) <= 4 q delta0 queries; every query falling in U has its d-bit prefix in E, so g_plus = g on the
  transcript, including adaptive runs; overwriting U gains exactly delta0 (g is balanced on U since
  coordinate l0 + 1 is free), the exceptions lose at most |E| 2^-d <= 4 q delta0 / (16 (q + 1)) < delta0 / 4
  (in fact at most half of that); mean(g_plus) >= 1/2 + delta0/4 >= 1/2 + 2 eps. Size
  O((|E| + 1) d + l0) with |E| < 64 q eps.
  MINOR 4: (a) K is a power of two and two cells other than V are needed, so K >= 4 (true for large n; the
  text says K >= 3). (b) The constant C_k must not depend on c_k: it does not, since d <= log2(16(q+1)) + 1
  and q <= s / eps = n^(2k+2) as soon as c_k <= 1; worth one sentence because d is defined from q. (c) What
  is bounded is the number of queries made on the single input g.
- Theorem D: OK. The solver runs in time poly(n, 1/eps) with n the address length (the convention of round
  54, Theorem H), so answering each query by evaluating C costs poly(m). Constant gap 1/6 >= eps for large
  n. Hitting set: the all-zero table is a promised NO of constant size; a circuit of density >= 2/3 within
  the cap that rejects all recorded prefixes would give the same transcript and the answer NO.
  MINOR 5: for density rho the OR of t = ceil(2/rho) independent copies is needed (1 - (1 - rho)^t >= 2/3),
  so the padding must satisfy t r <= n and t |C| + t <= n^k; this is the content of "all padding is
  polynomial for inverse-polynomial density".

Tests. `python3 audits/scripts/audit_query_linear_decoder_projected_adversary_pass1.py` (5 s), last line
`ALL TESTS PASSED`. eps, d, l are free toy parameters; every inequality of the proofs is asserted on the
constructed objects with exact rational arithmetic. Output:

    T1 Theorem A: 240 decoders (sample mean, signed, repeated, clustered, huge weights, rationals; q up to eps^-2/128): YES witness has negative score, its complement positive score
    T2 Theorem A: 40 witnesses as AND/OR/NOT gate lists (NOT charged), exact on all 2^10 inputs, at most 36 gates <= 4(d-1)+2l+3 = 49
    T3 Theorem B: Chebyshev claim exhaustive for (n,l) in (8,6),(10,6),(10,7),(12,6),(13,8) (worst fraction of bad centers 0.188 < 1/2); two-stage algorithm exact on 1500 random parity-overwrite tables (n=10, l=6, 16 + 700 stars, universal set verified) and on the constants
    T4 Theorem C: {'errs on g': 18, 'fooled': 36}; e.g. l0=3 q=1500: |E|=353, d=15, mean(g_plus)=0.5572, about 10614 gates
    T5 Theorem D: transcript extraction on a toy class; OR-amplification arithmetic (2 copies: 1/2 -> 3/4; ceil(2/rho) copies: rho -> 2/3)

Limits of the tests: T4 runs three families of toy algorithms (random nonadaptive, hash-adaptive, an
adaptive one that concentrates on cells); the 18 runs "errs on g" are algorithms that answer YES on the
promised NO baseline. The gate count in T4 is a formula in |E|, d, l0, not a built circuit. T5 checks the
mechanics only; Theorem D was audited by reading. The NSS construction was not implemented (T3 uses a random
universal set that is verified exhaustively).
