# Audit of proofs/R034_GENERALIZATION_04.md (LB38, LB39)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 45

- Audited blob: 7e915fb20f (last commit touching the file: ce349e2; HEAD f14e734).
- Scope: the whole file, read line by line. Conventions used for the tests: T_a = sum_b y_b z_{a+b} w_{a+lambda b},
  Q_p^(lambda) = sum_a x_a T_a, tau_b shifts the labels of y, z, w by (b, b, lambda b) and fixes x; the criterion of R035
  (row a is available iff T_a lies in Tr(W F + W G), W the 3p-dimensional space of y, z, w variables) is taken from
  R034_GENERALIZATION_CLAUDE_01.md sections 1 to 4 (item 25b-1), not re-audited here.
- Script: audits/scripts/audit_r034_gen_02_03_04.py (standard library; 22 s). Output is quoted in
  audits/AUDIT_R034_GENERALIZATION_03.md.

### Findings

1. LB39 (exact strength p of any two rows of the harmonic code). OK. Expansion redone by hand: of the nine products
   of A_b B_b five vanish by a shared variable, the others are x_0 y_b z_b w_{2b}, x_1 y_{b-h} z_{b+h} w_{2b} (row 1 with
   b' = b - h, using 1 - h = h), x_0 x_1 y_b z_{b+h} and x_0 x_1 y_{b-h} z_b; the last two sums cancel after b -> b + h.
   Verified by multiplication for p = 3, 5, 7, 11, 13, 17 and, through the affine change of labels of the file, for
   every ordered pair of distinct rows (r, r + s). Lower bound p: Theorem M on one row (item 24b). The extension to the
   other harmonic parameters rests on the equivalence of codes confirmed by brute force in the audit of file 03.
2. LB38, classification of trace-zero G. OK. A cross monomial meeting F kills F; for the others, G_i F and G_j F lie
   in one orbit iff G_j F contains a second translate g^s F, s != 0, which is disjoint from F, so G_j = g^s F and
   G_i = g^{-s} F; over F2 the trace vanishes iff orbit vectors pair up. Number of incident monomials 4p - 2, number of
   pairs (p-1)/2. Counts recomputed from these two numbers: sizes 1 to 4 give 42, 866, 11690, 116245 (p = 11) and
   50, 1231, 19900, 237665 (p = 13); totals 128843, 258846; three orientations: 1163067. All as in the file.
   Normalized slopes lambda, 1/lambda, 1 - 1/lambda: 3, 4, 8 at p = 11 and 3, 9, 5 at p = 13. OK.
3. LB38, the exhaustive result itself ("none of the 1163067 records covers three rows"). NOT reproduced in this run
   (trace_exhaust.py was not executed; no independent enumeration written). It is a statement about a restricted model
   and the file says so. A later pass can do it with the Elim class of the audit script, using the label pruning.
4. Not checked: the 120000 randomized trials, the p = 5 discovery data (4392 seeds, 136, 200, 5120), the 32 three-row
   seed records, the solver UNKNOWN (not used in any proof).
5. Consequences (last paragraphs). OK: k = 4 gives 2p by two disjoint pairs; floor(k/2) p + (k mod 2) p in general;
   "no uniformly positive increment per row from k = 1" follows from sigma = p at k = 1 and k = 2; the caveat about
   c k p with c <= 1/2 is right.
6. Note, no change made: files 02, 03, 04 all carry "step 3" in the title.

### Verdict

Second AI audit: no gap found (LB39 fully verified; LB38: derivation and counts verified, the enumeration not
reproduced). No change to the proof file.
