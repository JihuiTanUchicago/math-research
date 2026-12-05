# Referee report on R221 (multiset extension of R136 / companion Appendix A)

Scope: THEOREM_REGISTRY.md row R221; proofs/BRANCHING_HF_CLAUDE.md Section 1; papers/subrank_complexity.tex,
Appendix `app:r136` (Lemma A0, construction, Lemma A1, Lemma A2, proof of Theorem `thm:r136`).

**Verdict: correct.** No step of Appendix A uses that the three variables of a clause are distinct. A few wording fixes
are needed (listed at the end); none changes the mathematics. Tautological clauses (x, -x, ...) cause no problem.

Setting. A multiset clause is written as an ordered triple of occurrences (l_1, l_2, l_3); k_x is the number of
occurrences of x counted with multiplicity; occurrence j of x (j = 0..k_x-1, any fixed order) is attached to C_x at
position 4j+1 (positive) or 4j (negative); the clause vertex is joined to the attachments of its three occurrences, the
edge to the attachment of l_i getting colour i.

Basic geometric fact (F). Occurrence positions on C_x (length 4k_x) are pairwise at cycle distance >= 3: positions 4j+e and
4j'+e' with j != j', e,e' in {0,1} differ by at least 4|j-j'|-1 >= 3, also around the wrap (for k_x = 1 there is only one
attachment). Hence (F1) every attachment is a distinct vertex, (F2) the two cycle edges at different attachments are four
distinct edges, (F3) no cycle edge meets two attachments, (F4) no non-attachment vertex is adjacent to two attachments.
(F) is a property of the positions only; it holds whether or not two occurrences lie in the same clause.

## Step-by-step

| Step | Uses distinct variables per clause? | Reason |
|---|---|---|
| Lemma A0 | No | Statement about arbitrary linear degree-two supports. |
| Graph G(phi) simple; proper colouring at clause vertex | No | By (F1) a clause with two occurrences of x is joined to two *different* vertices of C_x, so no multi-edge; clause edges have colours 1,2,3. Triangles/short cycles through a clause vertex are irrelevant (and in fact impossible, since attachments are non-adjacent). |
| Z(phi) linear of degree two, cell graph G(phi) | No | Values = edges of a simple graph with proper 3-edge-colouring plus private values. |
| Lemma A1 (colouring) | No | Works cycle by cycle on segments between consecutive attachments (length d >= 3 by (F)); the prescribed colours come from the occurrences on that cycle, regardless of which clause they belong to. |
| A2: "these six edges are distinct" | No, but the stated reason changes | Original: different cycles. Multiset: (F2). |
| A2: dependent edges well defined | No | Each attachment belongs to exactly one (clause, position) pair, so g_1(c) is chosen by one clause only; by (F3) g_1(c) meets no other attachment, so the right-hand side h_1, g_2, h_2, g_3, h_3 contains no dependent edge (h_1 != g_1; the others are at a_2, a_3 != a_1, disjoint from the edges at a_1 by (F2)). |
| A2: cell sums vanish | No | Pure algebra at each vertex. |
| A2: shapes of the labels | No | Free edge (1+); dependent edge (5-, five *distinct* free variables by (F2)); ca_1 = g_2+h_2+g_3+h_3 (4+); ca_2, ca_3 and private labels with two free edges (2-); private label next to g_1(c) (5+,1-): its other edge h is not among {h_1,g_2,h_2,g_3,h_3} -- h != h_1 since h is not at a_1, and h is not at a_2,a_3 by (F4) -- so no cancellation. A non-attachment cell cannot meet two dependent edges by (F4). |
| A2: distinctness within shapes | No | (1+): distinct edges. (5-), (4+), (5+,1-): different clauses have disjoint attachment sets (F1), hence disjoint edge sets (F2), so the positive/negative sets differ; one (5+,1-) cell per clause. (2-): minus the sum of the two cycle edges at a vertex; distinct vertices of a cycle of length >= 4 give distinct pairs. |
| Theorem, satisfiable direction | No | Alternating class on each C_x; an attachment is chosen iff its literal (occurrence) is false; a satisfied clause has a true occurrence, hence an unchosen neighbour. Unchosen attachments have their clause vertex unchosen. |
| Theorem, run bound "<= 2 d_x" | No | Only (F): a run of g >= 2 vertices contains <= ceil(g/3) <= g-1 attachments. |
| Theorem, 3 m_S <= sum 2 d_x | No | Needs the map (clause in S, position i) -> attachment to be injective: (F1), one attachment per occurrence. A clause (x x x) in S charges three distinct attachments of C_x, each counted once. |
| Theorem, equality case | No | Same as original; "true literal" read as "true occurrence". |

## Tautologies

A clause containing x and -x (e.g. (x -x y), (x -x x), (x -x -x)) has its x-occurrences at two distinct attachments
(positions 4j+1 and 4j'), so the construction, colouring and tightness are unaffected. In the count, such a clause
is always satisfied, consistently with both directions of the proof: in the satisfiable direction one of its two
x-attachments is unchosen for either value of x. No problem arises.

## Independent computer check (own implementation, /tmp, not in repo)

Own builder following the text of Appendix A literally (occurrence positions 4j / 4j+1, prescribed colours, greedy
segments), asserting: simple graph, proper colouring, degree two, linearity, six distinct edges per clause, no dependent
edge on the right-hand side of another, all cell sums zero as linear forms, label forms distinct in each coordinate;
then nu_ind via SAT at thresholds t+1, t, t-1 versus brute-force satisfiability.
7 hand cases ((x x x); (x y y); (x x x)(-x -x -x); (x -x y); (x -x x); (x -x -x)(x x x)(-x -x -x); a 4-clause
unsatisfiable formula on two variables with repeated literals) plus 800 random multiset formulas (1-4 variables,
up to 7 clauses, tautologies included): all assertions pass; nu_ind > t never; nu_ind = t exactly for the 781 satisfiable
ones; nu_ind = t-1 (so <= t-1, and t-1 attained) for the 40 unsatisfiable ones (counts over 3 runs, 821 formulas,
the hand cases included in each run). r947_tight.py rerun: output as stated in
BRANCHING_HF_CLAUDE.md (13, 13, 26, 39, 39 cells; nu_ind - t = 0, 0, -1, -1, 0; all tight).
Note: r947_rand.py checks tightness and nu_ind but not degree two/linearity; the new check covers those.

## Required fixes (all wording)

1. Appendix A (if R221 is to be cited from it): replace "clauses have three distinct variables" by "clauses are
   multisets of three literals, written as ordered triples of occurrences"; say that k_x counts occurrences with
   multiplicity and that occurrences, not variables, receive attachments; colour i goes to the i-th occurrence.
2. Lemma A2, "these six edges are distinct": add the reason "attachments of different occurrences are distinct vertices
   at distance >= 3, so their cycle-edge pairs are disjoint" (currently it is implicit in "different cycles").
3. BRANCHING_HF_CLAUDE.md Section 1 and the R221 registry row: "use only that distinct occurrences have distinct
   attachments" should read "... distinct attachments at pairwise cycle distance >= 3" (automatic from the positions,
   but it is what A2 and the run bound use). The description of the A2 distinctness argument should also mention
   (a) disjointness of edge sets of different clauses for the (5-), (4+), (5+,1-) shapes and (b) the absence of
   cancellation in the (5+,1-) shape (the extra edge is not among the five, by (F4)); "only that two edges of a cycle
   of length >= 4 determine their common vertex" is incomplete.
4. Restriction paragraph: state that t(phi|x=b) sums only over variables still occurring, that the empty formula
   (all clauses deleted) gives Z empty, nu_ind = t = 0, and that the padding rule is a fixed choice (any choice works;
   the construction does not care which literal is repeated).

Out of scope (not checked in detail): Proposition `prop:acyclic` for multiset clauses. A quick reading suggests the
colour-1-per-segment argument is unaffected (walks through a clause vertex still stop inside the adjacent segments,
even when a_2 and a_3 lie on the same cycle), but R221 does not claim it and anything downstream that needs the acyclic
version should be checked separately.
