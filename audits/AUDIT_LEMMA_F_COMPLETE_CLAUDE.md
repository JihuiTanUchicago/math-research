# Audit of proofs/LEMMA_F_COMPLETE_CLAUDE.md

## Pass 1, 2026-12-12 (run 181): the whole file (458 lines), read against Appendix B of papers/subrank_complexity.tex (differences only)

Audited blob: 403dd390e0 (the checkout is a shallow clone, so 'git log' shows only its boundary commit for this
file; the last text added by the author is the round 881 paragraph). Appendix B was read in blob 5aa5dd0c88 of the tex.
The file says of itself (header, round 873) that Appendix B of
papers/subrank_complexity.tex supersedes it where they differ. Appendix B (lines 221 to 623 of the tex) is the
current proof of Lemma F; it was audited in runs 41 to 44 (audits/AUDIT_subrank_complexity_appendixB.md: no gap
found) and is unchanged since. This pass therefore does NOT re-audit Lemma F. It answers: which statements of
this history file are false or unproved as written here, and is each of them corrected in Appendix B.

Method: the file was read completely, line by line; every statement was matched with its Appendix B counterpart;
where the two differ the difference was decided by hand and, where possible, by an explicit example or a small
exhaustive test (audits/scripts/audit_lemma_f_complete.py, standard library).

### Findings by section

- 0.1 to 0.3 (= lem:B-diag and the rules (Z)(D)(O)(S)). OK. 'A = D^{-T}-type choices': the exact choice is
  A = D^{-1} (from sum_p (A e_p) D[p,i] = e_i), as in the tex.
- 0.4 (R149). OK for what is written (the two steps of Step 2 and the component argument were rederived). NOT
  self-contained: the induction S(Z, X) and the removal of vanishing cells are only quoted from the history file;
  the complete text is lem:B-red of the tex (audited in run 41).
- 1.1, 1.2, 2.1 (= typed vectors, lem:B-struct, lem:B-share). OK. 1.2 proves 'both cells are non-vanishing' by
  the rank of M_p (valid for a restriction); the tex proves it from (D), (O) alone, which is what the pattern
  statement needs. Test `s`: the 7 patterns of one rank-2 group obeying (D), (O) are non-vanishing and satisfy
  (S1) in its four forms, (S2), (S3).
- 3, Definitions. MINOR: the paragraph is printed twice (lines 104 to 116).
- 3.1, 3.2, 3.3 (= lem:B-prop, lem:B-seg). OK.
- 3.4 (walk lemma). MINOR: the clause 'sigma is not closed through typed groups unless gamma's other edge is
  typed' is stated but not proved in the proof that follows. It is true, for a stronger reason: H_b has maximum
  degree 2, so a walk without repeated groups can only close up at gamma, through a second type-b cell at gamma;
  then every I_t lies in the support at gamma (each index is changed only when its own group is crossed, and the
  walk returns to gamma), against the hypothesis on S; and k = 1 is excluded by linearity. The tex drops the
  clause and proves 'the g_t are distinct, the walk does not return' in lem:B-many(a), 'Path'.
- 3.5 (reversal). Content OK and equal to the second half of the proof of lem:B-walk. NOT self-contained: h, z,
  A1'(a), (b), (c), R158, R164, R165 and 'round 758 G2 (a)' are not defined in this file. The step 'R165 leaves
  that cell of p'' unpicked' needs that the killer rule (which makes p'' pick its j-cell) never applies together
  with cross contact; this is lem:B-cons(b) in the tex; here it follows from 4.4 (c) (b_wbar has support {i, j})
  and (S2) (b_w on e_j and a vector of w on e_i are incompatible), but the file does not say so.
- 4.1 (one-path lemma), last clause. ERROR (statement false as written; not used later). 'if p is one-sided,
  say only z = x, then b_y can still be left uncovered': by the first sentence of 4.1, 'only z = x' means that an
  edge of the right part is forced toward p, and then the free groups between it and p must cover their values
  toward p, so b_y IS covered. Example `e2` below (a full restriction of a tight support, d = 3): p must take y,
  and the value A of the unpicked cell x is covered by the forced owner in the only admissible matching. The tex
  has the correct statement: 'if it is one-sided with choice z, then b_{z-bar} is covered, and z-bar must be kept
  safe through its value in the other graph' (lem:B-onepath). The proof of 4.2 uses only the correct form (the
  value of z-bar in the graph that is not one-sided), so nothing downstream depends on the false clause.
- 4.2 (cycle cases) and 4.3 (cycle case). ERROR in two sentences of the proofs (the statements of 4.2, 4.3
  survive): 'a forced group on the cycle propagates by 3.1 to a vertex of p, so it is q' and 'the toggling
  argument ... shows that a cycle through e_c contains only p and possibly q'. Propagation (3.1) runs through
  FREE groups only; a forced group whose admissible cell faces another forced group propagates nothing to p.
  Example `e1` below: a tight support with d = 3 and a full restriction (entries 0, 1) in which the cycle of
  H_c' through the edge of p consists of p, its owner o and a second forced type-c group f != o. What is true,
  and sufficient for 4.2 and 4.3, is lem:B-toggle of the tex: o lies on the cycle and has the cycle's type; a
  FREE cycle is {p, o}; forced groups all point the same way round the cycle and the one nearest to p in that
  direction is o, adjacent to p at the value of the j-cell. With this the three uses in the file go through:
  'both on cycles is impossible' (the cycle lies in the graph of o's type), 'choose z by the cycle' (p covers
  the value away from o), and the cycle case of 4.3 (there o cannot be forced: w is non-vanishing by hypothesis,
  no cell of the cycle is bad, and a vanishing w' would make w the admissible cell and put w, x on two common
  values; so by lem:B-toggle the cycle has no forced group and is {p, o}; the conclusion of 4.3 is right, the
  reason given for it is incomplete). The sentence 'Vanishing cells on a cycle: ... the same argument applies'
  of 4.3 is the place where the file passes over this case.
- 4.3 path case, 4.4, 4.4', 4.5, round 879 to 881 additions (= lem:B-cross, lem:B-killer). OK, same arguments
  as the tex. The tex adds two cases that this file does not have: cross contact through a vanishing cell of o
  (harmless), and a part of p that ends at the picked j-cell of a killer sibling (lem:B-killsib(c)).
- 4.5 and 6.3, siblings of a group with a killer. GAP in this file, closed in the tex. If p has a killer it picks
  its j-cell w-bar, whose vector exactly on e_j can be shared with the j-cell of a sibling q (2.1 (b)). The file
  never shows (1) that q does not also pick its j-cell (two picks with a common value), nor (2) that the unpicked
  j-cell of q, which now has one value covered by w-bar, is safe. 6.3 says only 'picked non-j-cells are never on
  the child side'. Both are lem:B-killsib (a), (c), (d) of the tex (audited in run 43: no gap found).
- 4.6 (= lem:B-G4). OK.
- 5.1 to 5.5 (= lem:B-jcell, lem:B-cycles). OK. MINOR: '5.1'' and '5.2'' are labels that do not exist in the
  file (they mean 5.1 and 5.2); 'w_r is a killer (Lemma 4.2)' should read 4.4.
- 5.6 (Lemma G1). GAP in the proof as written, closed in the tex. From 'all four choices fail' the proof passes
  directly to 'p and p' both have children'. Missing: the cases in which (x, y) fails because x and y share a
  value while (xb, yb) fails through a child of p' (and the mirror case), and the case of four sharings (the
  parity pattern of 5.5). The tex treats the mixed case (the three sharings leave only the two b-values of xb, yb
  free, so no child meets both) and the audit confirms it by hand and by the census `g1`: over all sharing
  patterns of the four pair cells and all positions of one child per group, exactly four configurations make all
  four choices fail: the 4-cell parity support (two mirror forms) and the 6-cell support of the file (two mirror
  forms); none with exactly one child; all four are not tight (exact test over Q).
- 6.1, 6.2. GAP in this file (this is G873, admitted in the header), closed in the tex by lem:B-cons and
  lem:B-many. Beyond what the header says, 6.2 (a) calls every walk from a child's j-cell through the owner of p
  'a killer route'; walks of type (W3) that are not killer routes exist (tex, lem:B-many(a)); (b) does not treat
  forced groups inside a part beyond the first one (lem:B-many(b2)); (c) does not have the case (b0).
- 6.3 to 6.6. OK apart from the sibling case above. The status line 'all gaps G1-G3 are closed; the proof ... is
  complete as written here' (line 416) is stale: by the header and by the findings above the file is not a
  complete proof; Appendix B is.
- Side result for row 26c-5h ('identify the 6-cell obstruction of the outline of thm:lemmaF'): it is the support
  of Lemma G1, {(0,2,2), (0,3,3), (1,3,4), (1,4,2), (2,2,4), (3,4,3)}: six cells in FOUR groups (the two groups
  of a 2-cycle and one j-cell of a child of each). It is a sub-support, not a connected support with two cells
  per group, which is why the census of Appendix C shows no pattern at d = 3.

### Tests

    $ python3 audits/scripts/audit_lemma_f_complete.py all
    e1 cells [(0,'A','c1'), (0,'C','c2'), (1,'A','c3'), (1,'B','c4'), (2,'B','c5'), (2,'C','c6')]
      linear, degree two: True  tight (exact): True
      group matrices diagonal and D invertible (full restriction over Q, entries 0/1, so over every field): True D = [[1,1,0],[0,1,0],[0,0,1]]
      edges of H_c' (group: b-values): {0: ('A','C'), 1: ('A','B'), 2: ('B','C')}
      degrees of the b-values: {'A': 2, 'C': 2, 'B': 2} -> component of p is a cycle through p, o, f
      forced typed groups (one vanishing cell): [1, 2]
      perfect induced matchings using admissible cells only: [((0,'C','c2'), (1,'A','c3'), (2,'B','c5'))]
    e2 (the same with the cell f2 moved to a new b-value C2: the component of p is a path)
      linear, degree two: True  tight (exact): True; full restriction: True
      perfect induced matchings using admissible cells only: [((0,'C','c2'), (1,'A','c3'), (2,'B','c5'))]
      cell of p in all of them: {(0,'C','c2')}  b-value A (of the unpicked x) covered in all of them: True
    g1: configurations in which all four pair choices fail: 4
      cells 4 pair shares (1,2,2,1) no child: tight False;  cells 4 pair shares (2,1,1,2) no child: tight False
      cells 6 pair shares (None,1,2,None) children via 2, 1: tight False (forced equal: groups 2, 3)
      cells 6 pair shares (None,2,1,None) children via 1, 2: tight False (forced equal: groups 2, 3)
      all failing configurations non-tight: True; failing configurations with exactly one child: 0
    s: patterns of one rank-2 group obeying (D), (O): 7 violations: {'vanishing': 0, 'S1': 0, 'S2': 0, 'S3': 0}

The examples e1, e2 in words: indices 0, 1, 2; group 0 = p of rank 2 with S_p = {0, 1}, i_p = 0, cells
x = (A, c1) with b = e_1, c = e_1 (the j-cell) and y = (C, c2) with b = e_0, c = e_0; group 1 = o of type c,
index 1, cells o1 = (A, c3) with b = c = e_1 and o2 = (B, c4) with b = e_2, c = 0 (vanishing); group 2 = f of
type c, index 2, cells f1 = (B, c5) with b = c = e_2 and f2 = (C, c6) with b = e_0, c = 0 (vanishing).
M_p = E_00 + E_11, M_o = E_11, M_f = E_22. Both o and f are forced; f points toward o, o toward p.

### Scope

Read completely: all 458 lines. Rederived by hand: 0.1 to 0.4, 1.2, 2.1, 3.1 to 3.4, the differences listed above,
the mixed case of G1. NOT re-audited in this pass: the arguments that are word for word those of Appendix B
(4.3 path case, 4.4 (c), 4.4', 4.6, 5.1 to 5.4), for which the verdicts of runs 41 to 44 are taken over; the
scripts named in the file (r693_s.py, r758_g1c.py, r841_rp.py, r843_g4.py, r877_rule.py) were not run.

### Verdict of pass 1

As a standalone proof of Lemma F this file: second AI audit: OPEN GAP (two false sentences: 4.1 last clause;
the cycle sentences of 4.2 / 4.3; three unproved steps: the mixed case of G1, siblings of a group with a killer,
the assembly 6.2 = G873). Every one of these five points is corrected or proved in Appendix B of
papers/subrank_complexity.tex (lem:B-onepath, lem:B-toggle, lem:B-G1, lem:B-killsib, lem:B-cons, lem:B-many),
whose audit (runs 41 to 44) found no gap. So no registered result loses support; the file should be cited as
history only. An Auditor revision with these pointers was appended to the proof file; no original text changed.

### Cross-reference added in the same run

The two ERROR items are not new: they are the sentences of rounds 747 and 748 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md,
copied into this file without the correction. The audit of those rounds (audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, lines
1666 to 1684: 'Round 747, Lemma (one path): ERROR in the last three sentences', 'Round 748, both-cycles paragraph:
ERROR') found both, with its own examples and brute-force counts (8274 of 8274 one-sided paths have the value
covered; 1646 of 3035 cycles contain a third group), and the independent review proofs/REVIEW_SUBRANK_PAPER_AGENT.md
(Issue 5.8) found the first. This pass found them again without knowledge of those notes, with a different example
(e1 / e2), so the two audits agree. The registry row R165 still carries the clause 'cycles through p contain only
p and q'; it is true for cycles without forced groups only (lem:B-toggle), and the conclusion of R165 is not affected.
The three GAP items (mixed case of G1, siblings of a killer group, 6.2) concern text that exists only in this file
and in Appendix B.
