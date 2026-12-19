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

## Pass 2: 2026-12-19, run 295

Audited: blob fd73113d08 (last commit touching the file 333c5ac; HEAD 347319d). Scope: the whole file (111 lines, including
the run 34 auditor revision) read line by line. Angle of this pass: rederive R210 without the earlier audit, read the
proof of the cited Theorem A again (proofs/ORDER4_SUBRANK_NP_HARD_CLAUDE.md section 1), and compute Q(T_G) exactly by
a complete search that does not use Theorem A. NOT verified: the literature statements of Rounds 857 to 859 (Chen-Ye
arXiv:2506.16132, Yang arXiv:2405.11699): the web reader was refused for arxiv.org in this run (permission request
not answered), so they stay unverified; R100, R141, R143, R142, R139, C642 are cited as remarks and were not opened.

### Findings

- R210, agreement of two cells in leg l: a_l(v) = a_l(w) with v != w forces both values to be 0 (two vertex labels
  differ, and 0 is not a label), so vw = e_l. Pairwise distinct in the first m legs = independent set. OK.
- R210, upper bound. Theorem A reread: Det(<q>) = 1; Det of a restriction is a sum over q-tuples of support elements
  of prod_f det(columns of A_f) times scalars, and a repeated value in a leg f gives a repeated column. The proof uses
  no bound on the order and nothing about the last leg, so it applies to the order m + 1 tensor T_G. Signs are
  irrelevant in characteristic 2 and the argument is unchanged. OK.
- R210, lower bound. For S independent, the matrix of the last leg kills e_v for v outside S, and the matrix of leg l
  sends the value a_l(v), v in S (pairwise distinct for v in S) to e_{index of v} and every other value to 0. The
  result is <|S|>. OK.
- R210, parameter and ETH. r = k, N = O(nm) <= n^3, so f(r) N^{o(r)} would give f(k) n^{o(k)} for Independent Set.
  OK. Edge case as in pass 1: m >= 1 is assumed (noted in the run 34 revision).
- Round 858 (c), run 34 clean version, checked again as a referee of the auditor's own text: the two reasons why x
  cannot be added (shared value; a surrounded third cell y) are exhaustive for the definition of an induced
  matching, "y uses a value of x" follows from P induced, "y uses a value of some p" from y != x (a cell is determined
  by its three values). Count c(D)|P| + |P| forbidden or used cells, so more than (c(D) + 1) k cells suffice. OK.
- Round 859, "Q = rank of the biadjacency matrix" for the copy construction sum_{uv in E} e_u (x) e_v (x) e_u:
  rederived (T = sum_u e_u (x) r_u (x) e_u with r_u the row of u; Q <= flattening rank of leg 2 = rank; a set of
  independent rows gives the unit tensor). OK as a remark.

No GAP, no ERROR, no MINOR finding.

### Tests

    gcc -O2 -o r210 audits/scripts/audit_r210_pass2.c && ./r210          (5 min 40 s)
    ...
    graphs decided: 44 ; Q != alpha: 0 ; skipped (search too large): 26

Complete search over F_2 for a restriction to <alpha> (found for all 44 graphs) and to <alpha + 1> (none): all
choices of the columns of the m leg matrices, last leg free. The 44 graphs are all 7 graphs with an edge on 3
labeled vertices and the 37 labeled graphs on 4 vertices with at most 3 edges, except the 4 stars K_{1,3}. Skipped
(more than 2^30 column choices): 4 stars and the 22 graphs with 4 to 6 edges on 4 vertices (C_4, paw, K_4 minus an
edge, K_4). This is an exact value of Q over F_2 independent of Theorem A, on very small cases only.

### Verdict

Second AI audit: no gap found (pass 2). Proof file not changed. A later pass could: verify the Chen-Ye and Yang
statements when arxiv.org is readable; extend the exact search to C_4 and C_5 (needs a smarter search than plain
enumeration: 2^36 and 2^60 column choices).
