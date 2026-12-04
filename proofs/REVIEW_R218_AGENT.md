# Referee report on R218 (proofs/ACYCLIC_REDUCTION_CLAUDE.md)

Scope: R218 (i)-(ii), checked against Appendix A of papers/subrank_complexity.tex (construction of Z(phi), Lemmas A0-A2,
proof of Theorem r136), Theorem condK and Theorem lemmaF (statement and Lemma B-red for singleton groups). The proof of
Lemma F itself (Appendix B) was not re-refereed; R218 (ii) uses it as a black box for all tight degree-two supports.

## Verdict
**Correct, with small fixable gaps in the write-up.** No mathematical error found. Every step below was checked by hand;
the forest claim was also tested exhaustively over *all* admissible modified colourings of random instances (not only
the one colouring the archive script picks).

## Checked steps

| # | Step | Result |
|---|------|--------|
| 1 | Segments: attachments at 4j or 4j+1, so consecutive attachments are 3, 4 or 5 edges apart; for k_x = 1 the single segment is the whole 4-cycle (d = 4), both end edges at the same attachment, with distinct colours {1,2,3} \ {r} | OK |
| 2 | Modified colouring, 1 in {a,b}: nothing to do; the A1 greedy completion is unchanged | OK |
| 3 | Modified colouring, 1 not in {a,b} (so a,b in {2,3}): colour the first interior edge 1 (allowed, a != 1); d = 3: this single interior edge must avoid a and b, and 1 does (covers a = b and a != b); d >= 4: complete greedily, last interior edge avoiding its predecessor and b (<= 2 forbidden colours) | OK |
| 4 | k_x = 1: r = 1 gives ends {2,3}, interior edges 2 and 3 of the wrap-around segment: colour edge 2 with 1, edge 3 with the colour outside {1, b}; r = 2,3 gives 1 at an end | OK |
| 5 | (b,c)-graph H vs cell graph G: vertices of H are the coordinate-2/3 values (colour-2/3 edges of G, or private values, which are leaves); edges of H are cells. A cycle of H is a cyclic sequence of distinct cells and distinct shared values, i.e. a cycle of G with all edges coloured 2 or 3; 2-cycles of H are excluded by linearity. Conversely a {2,3}-cycle of G gives a cycle of H | OK (wording in R218 imprecise, see C1) |
| 6 | Degrees in G_{23} (colours 2,3 only): non-attachment cycle vertex: its two cycle edges; clause vertex: edges to a_2, a_3; a_1: its two cycle edges (colours 2,3); a_2: clause edge (2) + cycle edge coloured 3; a_3: clause edge (3) + cycle edge coloured 2. All degrees <= 2, so components are paths or cycles | OK |
| 7 | Walk from a_2 (resp. a_3) into the adjacent segment: its first edge has colour 3 (resp. 2), so the segment's colour-1 edge is some e_k with k >= 2, k <= d; the walk passes only non-attachment vertices v_1..v_{k-1} (degree 2 in G) and stops at e_k before reaching the next attachment | OK |
| 8 | Walks through several clause vertices: impossible, a clause vertex's {2,3}-component is a_2-side tail, c, a_3-side tail, both tails dead-ending inside segments (step 7) | OK |
| 9 | Walks starting at / passing a first-literal attachment a_1: both cycle edges have colours 2,3; both adjacent segments contain a colour-1 edge not incident to a_1, so both directions die; for k_x = 1 both directions run into the same segment and stop at its (interior) colour-1 edge: the component is a path | OK |
| 10 | Walk entering an attachment from inside a segment (last edge coloured 2/3): at a_1 it continues into the next segment (dies, step 9); at a_2/a_3 it goes to the clause vertex and out to the other attachment, then dies (step 7). No cycle of G_{23} through a clause vertex; no cycle inside C_x since each C_x has a colour-1 edge. H is a forest (in fact a union of paths) | OK |
| 11 | Tightness (Lemma A2): the labels are attached to edges/private values defined by G(phi) only (g_i, h_i, clause edges); cell sums and distinctness of the linear forms never use colours; injectivity per coordinate follows from global distinctness | OK, colouring-independent |
| 12 | nu_ind (Lemma A0, proof of Theorem r136): uses only adjacency in G(phi), attachment positions (parity), runs on cycles; Z(phi) is linear of degree two with cell graph G(phi) for every proper colouring | OK, colouring-independent |
| 13 | Closure: deleting a first-coordinate group deletes cells = edges of H, so H stays a forest; tightness (restrict u_f), linearity and degree two persist; groups with one cell (private first value, e.g. cells without a colour-1 edge) are deleted the same way | OK |
| 14 | Induction: Q(T_Z) <= d; Q = d: Lemma F (stated for all tight degree-two supports, singleton groups handled by Lemma B-red) gives nu_ind = d; Q < d: Lemma K on the class gives G with Z - G in the class and d - 1 groups, induction gives Q(T_{Z-G}) = nu_ind(Z-G) <= nu_ind(Z) (cells of G have unused first value) <= Q(T_Z) = Q(T_{Z-G}). Unused coordinate values after deletion do not change subrank | OK |
| 15 | NP-hardness: Q = nu_ind on the class, and nu_ind is NP-hard on the Z(phi), which lie in the class | OK (given Lemma F and Lemma K on the class) |

## Experiments
- Archive test rerun: `r925_acycgadget.py 9250 400`: 400/400 degree two, linear, acyclic; first 60 tight. Reproduced.
- Limitation of the archive test: `seg_colour` takes the lexicographically first admissible segment colouring, so it
  tests one colouring per instance.
- Independent script (/tmp/rev218/check.py, not committed): 150 random formulas (3-5 variables, 1-3 clauses; 522 cycles,
  239 with k_x = 1, r = 1/2/3: 74/79/86). Enumerated *all* proper cycle colourings with the attachment rule and filtered
  those with a colour-1 edge in every segment; every cycle had at least one; 27,312 instances built from products of
  these (exhaustive when <= 200 combinations, else 200 random): **0 cyclic**. Unrestricted admissible colourings:
  64/450 cyclic (requirement needed). 120 unrestricted instances: all tight (exact test), nu_ind (SAT, from the
  definition of induced matching, not via Lemma A0) = t for all (all satisfiable).
- Unsatisfiable / larger cases (/tmp/rev218/unsat.py): the 8-clause unsatisfiable formula on 3 variables (104 cells,
  t = 48) and four random 8-12-clause formulas on 4 variables, each with one modified and two unrestricted random
  colourings: tight in all cases; nu_ind identical across colourings (47 = t - 1 for the unsatisfiable one, t for the others).

## Required changes (all presentational)
- C1. Replace "the (b,c)-graph is the subgraph of colours 2 and 3 of the cell graph, read as a graph on the edges" by the
  precise statement of step 5: cycles of H correspond to cycles of G(phi) all of whose edges have colour 2 or 3 (private
  values are leaves; linearity excludes 2-cycles).
- C2. In the colouring proof, say "colour the *first* interior edge 1"; with "one interior edge" the completion rule
  "the last interior edge avoiding its predecessor and b" does not literally apply when the chosen edge is the last one
  (the edge before a fixed edge must avoid both neighbours; still <= 2 forbidden colours). State the d = 3 and k_x = 1
  cases explicitly (steps 3-4).
- C3. In the forest argument, state the a_3 case (cycle edge coloured 2), note that the segment's first edge is not
  colour 1 so the colour-1 edge is reached before the next attachment, and treat walks starting at a_1 (both directions,
  including k_x = 1 where both go into the same segment) and walks entering an attachment from a segment (steps 9-10).
  Simplest form: every vertex of G_{23} has degree <= 2, so it suffices to show each component has an end.
- C4. State in (ii) that Lemma F is used for all tight degree-two supports (not only acyclic ones), with singleton groups
  covered by Lemma B-red, so R218 inherits Lemma F's audit status; only Lemma K is restricted to the class.
- C5. Make the colouring-independence of Lemma A2 and the nu_ind proof explicit in one sentence each (steps 11-12).
- C6. Checks section: the "/tmp variant, seed 9251" is not in the archive; either add it (e.g. a flag in
  r925_acycgadget.py) or drop the number. Note that the archive script tests one colouring per instance.
- C7. The "Status and significance" remark (acyclic class = all minors of the slice pencil are monomials, forest rank =
  term rank) is not proved in R218; mark it as a remark or give a reference/proof. It is not used by (i)-(ii).
