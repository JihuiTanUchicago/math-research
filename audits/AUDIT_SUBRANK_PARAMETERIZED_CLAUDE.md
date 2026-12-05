# Audit of proofs/SUBRANK_PARAMETERIZED_CLAUDE.md (R210)

## Pass 1: 2026-12-05, run 34

Audited: blob dc4d5c5353 (last author commit 346a6c1, HEAD 54dcacd), before the auditor revision. Scope: the whole file (91 lines)
read line by line; R210 checked step by step; Round 858 (c) rederived; Rounds 857, 858 (a), (b), 859 are remarks
and literature pointers, read but NOT verified (Chen-Ye arXiv:2506.16132, Yang arXiv:2405.11699, R100, R141, F113
were not opened).

### Findings

- R210, construction. Two support elements v != w agree in leg l iff a_l(v) = a_l(w). If both values are 0, both are
  endpoints of e_l, so e_l = vw (simple graph). If one is 0 and the other is a vertex label they differ (labels >= 1),
  and two nonzero values are v != w. OK.
- R210, upper bound. Uses Q(T) <= m(T) (Theorem A of ORDER4_SUBRANK_NP_HARD_CLAUDE.md, audited in run 33, stated for
  every order k + 1). m(T_G) = alpha(G) by the previous point. OK. MINOR: the citation "R119" should point to
  Theorem A, valid for all orders; written in the auditor revision.
- R210, lower bound. For an independent set S, keeping the last-leg coordinates of S leaves exactly the cells of S;
  their coordinates are pairwise distinct in every leg, so the restricted tensor is a unit tensor of size |S| after
  coordinate projections in the other legs. OK (restricting the other legs is needed only to cut the format down).
- R210, complexity. The reduction is polynomial, parameter k -> r = k, N = O(nm) = poly(n), so f(r) N^{o(r)} for
  subrank would give f(k) n^{o(k)} for Independent Set. OK. The theorem is for unbounded order and sparse input, as
  stated; Remark (1) correctly says that it gives nothing at fixed order.
- Round 858 (c). Conclusion correct; the written argument restarts midway. Clean proof with a linear bound
  (c(D) + 1) k added in the auditor revision. MINOR.
- Round 857 (i): k-dimensional matching is FPT in the solution size (standard). OK as a remark.

### Tests

    python3 audits/scripts/audit_segre_r210.py
    (3) R210 on 300 random graphs (n <= 8): m(T_G) = alpha(G) and unit restriction: True
    (4) greedy bound |forbidden| <= c(D)|P|, c(D) = 3(D-1) + 9(D-1)^2 + 1: True ; greedy steps tested: 2274

### Verdict

Second AI audit: no gap found (R210). Two MINOR clarifications appended to the proof file. Not verified: the
literature statements quoted in Rounds 857 to 859.
