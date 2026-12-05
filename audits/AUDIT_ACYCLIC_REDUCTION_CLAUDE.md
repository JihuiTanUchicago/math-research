# Audit of proofs/ACYCLIC_REDUCTION_CLAUDE.md (R218)

## Pass 1: 2026-12-05, run 38

Audited: blob 96f2ce8bbc (last author commit 085635a, HEAD ce07566), before the auditor revision. Scope: the whole
file (64 lines) read line by line, together with Appendix A and Proposition prop:acyclic of
papers/subrank_complexity.tex (lines 121 to 163). R218 (ii) is CONDITIONAL on Lemma K (open) and uses Lemma F
(Theorem lemmaF, Appendix B: NOT audited yet). R136 itself was audited in run 33. NOT read:
proofs/REVIEW_R218_AGENT.md and its scripts (same author family; this pass is independent of it).

### Findings

- (C2) modified colouring. Attachments sit at positions 4j or 4j + 1, so consecutive ones are at distance 3, 4 or
  5 and the segments (end edges included) partition the cycle edges; for k_x = 1 the single segment is the whole
  4-cycle. End colours a, b not containing 1: first interior edge 1 (a != 1), then greedy with at most two forbidden
  colours: exists for 1, 2, 3 interior edges. Colour 1 at an end: Lemma A1 as before. k_x = 1, prescribed colour 1:
  the cycle is coloured a, 1, a, b with {a, b} = {2, 3}: proper, also at the attachment. OK.
- (C1) cycles of the (b, c)-graph. A cycle of the bipartite graph of length 2m gives 2m cells in which consecutive
  ones share a value of colour 2 or 3; m = 1 would be two cells sharing two values (excluded by linearity, and
  G(phi) is a simple graph: cycles of length >= 4, three distinct variables per clause). So it is a cycle of the
  subgraph H of G(phi) of colours 2, 3. OK.
- (C3) components of H. Rederived without the case list: H has maximum degree 2. A cycle of H that avoids all
  clause vertices uses cycle edges only, hence is a whole C_x, which contains a colour-1 edge. A cycle of H through
  a clause vertex c passes a_2, c, a_3 and leaves a_2 along its colour-3 cycle edge into a segment; it would have to
  run through that whole segment to reach the next vertex of degree 3, but the segment contains a colour-1 edge
  (and the vertex before the far attachment is not an attachment, since a segment has >= 3 edges). So H is a
  disjoint union of paths. This agrees with the file. The argument uses only "every segment contains a colour-1
  edge", not the position of that edge. OK.
- (C5) independence of the colouring. Lemma A2: the labels are defined from incidences; the cell sums and the
  distinctness of ALL labels as linear forms do not involve colours, and injectivity per coordinate follows from
  global distinctness. Lemma A0 and the proof of Theorem r136 use the cell graph and the attachment positions
  only. OK.
- (ii). A subgraph of a forest is a forest; deleting a group keeps tight, linear, degree two. The induction is that
  of Theorem condK with the hypothesis of Lemma K needed only inside the class. Q = nu_ind on the class plus (i)
  gives NP-hardness of "Q(T) >= q" (the reduction outputs the 0/1 tensor T_Z; labels are not needed). OK,
  conditional as stated ((C4) is accurate).
- Remark on monomial determinants: the pattern of the slice pencil is the (b, c)-graph (one cell per position by
  linearity); an induced subgraph of a forest has at most one perfect matching. OK. MINOR (wording): the last
  clause of that sentence ("and which contains almost all hard cases found") has lost its subject; it refers to
  the class of acyclic supports.
- MINOR (stale count, shared file): the registry row R218 still says "without the colouring rule 215/400 cyclic";
  the proof file dropped that count (C6) in favour of the reviewer's 64 of 450. Not changed by the auditor (no
  GAP); my own count is below.

### Tests

audits/scripts/audit_acyclic_cover.py (new builder; helpers of audit_nu_ind.py for labels, tightness, nu_ind):

    $ python3 audit_acyclic_cover.py rule 381 1500
    rule: seed 381 {'instances': 1500, 'nu_ind exact, satisfiable': 844} time 11.2 s; all assertions passed
    $ python3 audit_acyclic_cover.py all 382 40
    all: seed 382 formulas 40 | with a colour-1 edge in every segment: colourings 262864 cyclic 0 | all admissible colourings: 489784 cyclic 52424 | time 64.0 s

"rule": random 3-CNF (3 to 6 variables, 1 to 9 clauses), colouring by (C2) as written with random greedy choices;
asserted for every instance: proper colouring, attachment rule, colour-1 edge in every segment, degree two, linear,
Lemma A2 labels (zero sums, injective), generic tightness, (b, c)-forest, forest after deleting a group; for the
844 instances with at most 40 cells: no induced matching of size t + 1 and one of size t (all satisfiable; the
unsatisfiable direction needs >= 8 clauses and was tested in run 33 on the cell graph, which is the same).
"all": 40 random formulas (3 or 4 variables, 1 or 2 clauses), every combination of admissible cycle colourings.

### Verdict

Second AI audit: no gap found. R218 (i) unconditional given R136; (ii) conditional on Lemma K (open) and on
Lemma F (not yet audited by this session). Status stays PENDING AUDIT.
