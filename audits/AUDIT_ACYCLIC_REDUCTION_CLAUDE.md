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

## Pass 2: 2026-12-19, run 299

Audited: blob 9923ef4686 at HEAD 690f1f2 (the file as left by run 38: the author's text of pass 1 plus the auditor
revision; shallow clone, the last commit on the file is not visible; the text before the revision is the one of pass 1). Scope: the whole file (75 lines) read again line
by line, together with Proposition prop:acyclic, Theorem condK and Appendix A (Lemmas A0, A1, A2 and the proof of
Theorem r136) of papers/subrank_complexity.tex as they are now (lines 139 to 219). Angle of this pass: every step
restated from the definitions without the pass 1 notes, and the item left by pass 1 (unsatisfiable direction on
the acyclic supports themselves). NOT audited here: Lemma F (Appendix B of the paper), Lemma K (open),
proofs/REVIEW_R218_AGENT.md and the author's scripts.

### Findings

- (C2). Attachments at positions 4j (negative) or 4j + 1 (positive); the two cycle edges at an attachment with
  prescribed colour r get the two other colours, so the end colours a, b of every segment are fixed first. Segment
  lengths 3, 4, 5. If 1 is not in {a, b}: first interior edge 1 (differs from a; for length 3 also from b); length
  4: second interior edge outside {1, b}; length 5: second outside {1}, third outside {second, b}: always
  possible. k_x = 1, r = 1: a, 1, a, b with {a, b} = {2, 3}, proper around the cycle. Agrees with the paper
  ("2, 1, c, 3 with c not in {1, 3}"). OK.
- (C1). An edge of the (b, c)-graph is a cell; two consecutive edges of a cycle share a vertex, i.e. two cells
  share a value of coordinate 2 or 3, i.e. are joined in G(phi) by an edge of colour 2 or 3; a 2-cycle would be two
  cells sharing two values (excluded). A cycle of length 2m in the (b, c)-graph visits m values of each coordinate
  and gives a closed walk of 2m distinct cells in H with distinct edges: a cycle of H. OK.
- (C3). H has maximum degree 2 (proper colouring). Degree-3 vertices of G(phi) are clause vertices and
  attachments. From an attachment, a walk in H along the cycle moves inside one segment from one of its ends and
  must stop before the first colour-1 edge, hence before the other end (interior vertices of a segment are not
  attachments). Through a clause vertex c the H-edges are c a_2 and c a_3 only; at a_2 the cycle edges are {1, 3},
  at a_3 they are {1, 2}; at a_1 they are {2, 3} and the clause edge is not in H. So a component of H is a path
  (two components through different clause vertices cannot join: they would have to cross a whole segment). OK.
- (C5). Tightness: the labels of Lemma A2 are attached to edges and private values, and a cell's three values are
  its incident edges and private values whatever the colours; global distinctness of the labels gives injectivity
  in each coordinate for every colouring. nu_ind: by definition a cell y outside S lies in S_1 x S_2 x S_3 iff its
  value of each coordinate f is the coordinate-f value of a cell of S; a shared value is an edge, of one colour f
  for both of its cells, so this is "every value of y is shared with a cell of S", which does not mention colours.
  OK. Tested from the definition below.
- (ii). Class closed under deletion of a first-coordinate group (fewer edges; tightness, degree two and linearity
  are hereditary). Induction on d: Q <= d always; Q = d: Lemma F; Q < d: Lemma K inside the class, and
  nu_ind(Z - G) <= nu_ind(Z) because no cell of Z - G has the first value of G, so the cells of G are outside the
  box of any S in Z - G. Base d = 0. The reduction outputs the 0/1 tensor and the threshold t(phi). OK, conditional
  as stated in (C4).
- Interface with the paper: the statement and proof of prop:acyclic agree with this file; the paper's version does
  not mention Lemma F in the statement but its proof goes through the induction of Theorem condK, which cites
  Theorem lemmaF: consistent with (C4).

No GAP, no ERROR, no new MINOR. The two MINOR remarks of pass 1 stand (wording of the last sentence; stale count
in the registry row R218, checked again: still present).

### Tests

audits/scripts/audit_acyclic_pass2_unsat.py (new). Supports built with the (C2) colouring (builder of pass 1);
nu_ind decided by a new exact branch and bound working from the definition of an induced matching (pairwise
distinct values in every coordinate; a cell decided out is rejected when its three values are used); the full
definition is re-checked at every leaf; Lemma A0 is not used. For each formula: no induced matching of size t + 1,
one of size t iff satisfiable, and for unsatisfiable formulas one of size t - 1.

    $ python3 audit_acyclic_pass2_unsat.py 2991 40
    8 clauses, unsatisfiable (cells, t, sat, nodes, nu_ind = t-1): (104, 48, False, 2580577, True) 161.0s
     minus clause 0: (91, 42, True, 430632, None) 170.7s
     minus clause 1: (91, 42, True, 800171, None) 188.2s
     minus clause 2: (91, 42, True, 763516, None) 205.9s
     minus clause 3: (91, 42, True, 857304, None) 224.8s
     minus clause 4: (91, 42, True, 817083, None) 242.8s
     minus clause 5: (91, 42, True, 823706, None) 260.9s
     minus clause 6: (91, 42, True, 791965, None) 278.2s
     minus clause 7: (91, 42, True, 326385, None) 285.6s
    (the random part of the script, 40 formulas with 4 variables and 8 to 14 clauses, was stopped by the auditor
    before it finished, for lack of time: NOT claimed.)

So on the acyclic support of the smallest unsatisfiable formula nu_ind = 47 = t - 1, and nu_ind = t = 42 on its
eight satisfiable subformulas, all with a (b, c)-forest (asserted).

### Verdict

Second AI audit, pass 2: no gap found. R218 (i) unconditional given R136; (ii) conditional on Lemma K (open) and on
Lemma F. Status stays PENDING AUDIT. A later pass should look at: nothing specific in this file; the weight is on
Lemma F (Appendix B, audited under its own rows) and on Lemma K.
