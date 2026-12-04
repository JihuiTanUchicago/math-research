# Fix check: Appendix B of papers/subrank_complexity.tex against REVIEW_APPB_FINAL_AGENT.md (R-1 to R-7)

- **Compared:** `/tmp/sub_before.tex` and the working-tree `papers/subrank_complexity.tex`, using `diff`.
- **Re-derived:** every new or changed argument, by hand.
- **Compile:** the paper compiles cleanly. Two `pdflatex` runs in a scratch copy gave no undefined or multiply defined references.
- **Edits:** no existing file was edited, and nothing was committed.

Severity: **G** = gap; **E** = exposition.

## 1. Table

| Item | Present | Correct | Comment |
|---|---|---|---|
| R-1 (i) B-many(a) forward use | yes | yes | Listed. B-many(a) indeed uses only B-struct, B-prop, B-seg and (Z)(D)(O)(S). It does not cite any later lemma: it mentions B-walk/B-G4 only to name cases. "uses only (S)" should read "(D),(O),(S)" (E, trivial). Not moved next to B-seg; listing it is acceptable. |
| R-1 (ii) (P1)-(P5) as standing hypotheses | yes | yes | Stated in the order paragraph. Small mismatch: (ii) lists B-G4 among the users, but B-many(c) says "Lemmas B-onepath--B-cross" (E). |
| R-1 (iii) walk lemma / B-cross | yes | yes | Checked. A cross-contact cell has its vector on e_{j}, so it is the j-cell, which (R1) leaves unpicked unless there is a killer. B-cons(b) excludes the killer using only algebra: B-cross gives c_y on e_i, while B-killer(c) needs c_w[j] != 0, which comes from "o free" (B-prop, (S2)). Not circular. The transitive use B-cross -> B-killsib(c) -> B-killer(c) -> B-walk is now stated. |
| R-1 (iv),(v) | yes | yes | Unchanged, still accurate. |
| R-1 (vi) onepath/(b0)/killsib(c) cycle | yes | yes | Re-derived. Siblings share only a vector on e_j (B-share(b)). The killer pick \bar w has (o type b) c_{\bar w} on e_j and supp b_{\bar w} = {i,j}. So its contact with a sibling is a c-value, i.e. in H_b', the graph of o's type. In the other graph no part ends at a picked rank-2 cell, so (P1) comes from (b1)-(b3) alone. B-killsib(a) leaves at most one killer among the siblings. The cycle is broken correctly. |
| R-1 completeness | -- | **E** | One new unlisted forward reference: the B-jcell no-j-cell sentence cites B-cons(a). It is not circular, and it is not needed, since (R1) already gives the result (see E2). A scan of all lemma blocks found no other unlisted forward \ref. B-toggle -> B-many is the admitted remark after B-toggle. |
| R-2 (R3) protection requests | yes | yes | The added clause covers requests by "Lemmas B-onepath--B-killsib". In label order this range includes B-nocross, B-cross, B-killer, B-G4, B-jcell, B-cycles, B-G1, B-cons and B-killsib: every requester listed in R-2. "No two different requests" follows from B-many(b4) and B-cons(c). A value lies in at most one cell of p and one typed cell, and a non-exceptional walk reaches no second rank-2 value. |
| R-3 B-killer(a) statement | yes | yes | It now parses as two sentences. The contradiction is checked: w shares with x_r a vector in Pi_p ∩ Pi_r = <e_{i_p}>. (S1) at p then puts \bar w's vector in the other coordinate, which is the value on o's edge, on {j_p}. This contradicts supp a = {i_p,j_p} in (W3). |
| R-3 "o is free", 2nd half | yes | yes | Checked. Suppose o's cell at x_r's value is vanishing (or bad, which is in fact impossible because that value already lies in x_r and o). Then B-prop puts w's vector on o's edge on {j_p}, and the bad-partner index lies outside Pi_p. w's other vector is on e_{i_p}. This contradicts (S2). It is the argument requested. |
| R-4 B-nocross path/path | yes | yes | G = the graph not of o's type. p is not one-sided in G, because a forcing group would be o (B-onepath). There is no (b0) picked cell in G (same reason as (vi)). Both components are paths in this branch, so B-onepath leaves the value of \bar z in G uncovered. If (b0) occurs in o's graph, the choice z is the one "allowed in the other graph", namely the non-j-cell, as in B-many(b0). The exception is stated at the end of B-many(c). |
| R-5(a) B-jcell, p without j-cell | yes | yes / **E** | Correct. With no vector of p on e_{j_p}, B-share(b) leaves only the j-cells of children of p as rank-2 partners. These children have the rank-2 owner p, are off the cycles, and are unpicked by (R1). For an exceptional walk, Sigma = {i_{p'}} with p' in {p, r}: p' = r needs a vector on e_{i_r} = e_{j_p}, which does not exist, and p' = p needs o_p typed, which is false (o_p = r). The text mentions only p' = r (E, terse). The lemma statement still mentions only the j-cell (E). |
| R-5(b) B-cross vanishing cell | yes | yes / **E** | The mathematics is correct: b_x lies only in x and a never-picked cell, so b_x is uncovered unless p picks x, and the B-nocross argument goes through. **Clash:** the remark says this "is not cross contact". But B-share(a) defines cross contact as any across-type share, and the shared vector b_x is nonzero, so by B-share(a) this case is cross contact (E1). |
| R-6 B-onepath "interval" | yes | yes | New argument re-derived. With no forced edge toward p, "all away" is a valid orientation: the far ends are free by (P1), and no two forced groups point at each other, by (P3). With a forced edge toward p: the nearest one has only free groups between it and p (by (P3)), so it is o (by (P2)). Then the free run must cover b_y, and the other part is oriented away. The citation "(Lemma B-prop)" should be (P2)/(P3) (E, trivial). |
| R-6 B-struct non-vanishing | yes | yes | If a vector of x is 0, (D) at i and at j make b_y[i], c_y[i], b_y[j], c_y[j] all nonzero. (O) at (i,j) then forces b_y[i] c_y[j] = 0. Contradiction. One (O) entry suffices. |
| R-6 B-rankone (1),(3) (FULL2 B-8) | yes | yes | Now at pattern level. (1): l != i_p by (S); (O) at (l,i_p) with c_x[i_p] != 0; two bad cells kill (D) at i_p. (3): (O) at (i_p,i_o) with both c-entries nonzero propagates b[i_p] != 0. Forced support {i_p,l}: from (D)/(O). The statement is reworded to "every group of rank one". Parts (1),(3) are still cited for mixed patterns, which is valid because the proofs are local. |
| R-6 B-red (FULL2 B-6, B-7) | yes | yes | B-6: the wording is fixed (a singleton group is a property of Z). B-7: a group that loses both cells has diag ⊆ {i} in every term, so its row is proportional to x's row and D is singular. Correct. The B-6 side remark ("vanishing cases kept on purpose") was not added (optional). |
| R-6 notation r / S / "protected" | mostly | -- | **E3:** S becomes Sigma everywhere in walk contexts, and r becomes l in B-prop, B-cross, B-cons, B-rankone and B-many(b2) (first bullet). Still left: r' as the other-type index at l.281 (B-toggle proof) and l.490 (B-many(b2)). The new l sits next to plain l in "entries (j,l) ... {j,l}" (l.320) and in "(O) at (l,i_g)" (l.233, l.272). "protected" is gone. The verb "protects" remains at l.337 and l.539 (harmless). |
| R-6 "points toward", "killer route" | yes | yes | Both are defined in B.0, before first use. The definition of "points toward" agrees with B-toggle's local one. |
| R-6 "rule below", stale pointer in B-cons(c) | yes | yes | Now "(R1)--(R3)" and "Lemma B-many(a),(b4)". |
| R-7 B-cross forced cycle | yes | yes | B-toggle gives o adjacent to p, at the side the forced groups point to (c_x). So k = 0, and w shares b_x and c_x with x, which contradicts linearity. |
| B-cycles(b) outside partners (table item) | yes | yes | Partners outside the cycle are the j-cells of children of cycle groups. These include off-cycle siblings, which are children of p_{t+1}. They are unpicked by (R1), and their walks are non-exceptional (by (a)). (c) has no such sentence. For 2-cycles B-G1 covers children, so this is E at most. |
| B-many (b3)/(P1) exception (table item) | yes | yes | Stated at the end of (c). |

## 2. Remaining issues (none is a gap)

- **E1 (B-cross remark vs B-share(a)).** The fix calls a contact through a vanishing cell of o "not cross contact". B-share(a) counts it as cross contact. Possible fixes:
  - define cross contact through a non-vanishing cell, in B-share(a) or B.0; or
  - reword the remark to "we treat this case as no cross contact: the proof of Lemma B-nocross applies verbatim".

  No downstream use is affected. B-walk's g_t are free, so their cells are non-vanishing. B-cons(b) puts x in the j-cell branch either way, and a killer is impossible because o is forced.
- **E2 (B-jcell).**
  - Replace "(Lemma B-cons(a))" by "(by (R1): their owner p has rank 2)". This removes an unlisted forward reference.
  - Add the case p' = p to the exceptional-walk parenthetical. It is excluded because o_p = r has rank 2.
  - Extend the lemma statement to "if p has no j-cell, its unpicked cell is safe".
- **E3 (notation).**
  - Rename r' at l.281 and l.490 to l'.
  - Rename the generic index l (l.233, l.272, l.320) to m, or something else that does not clash with l.
- **E4 (order paragraph).**
  - Align (ii) with B-many(c): either add B-G4 to "B-onepath--B-cross" in (c), or drop it from (ii).
  - In (i), say "(D),(O),(S)".
- **E5 (optional, table items outside R-1..R-7).**
  - The B-G1 wording "has its j-cell vectors on e_i" is unchanged.
  - B-cycles(c) has no outside-partner sentence.
  - The B-6 side remark was not added.

## 3. Verdict

**All fixes are present and mathematically correct. No new gap was introduced.**

These arguments were re-derived and found sound:

- B-struct non-vanishing;
- both halves of "o is free";
- the B-onepath replacement;
- B-nocross's choice of the graph not of o's type;
- the no-j-cell case of B-jcell;
- the vanishing-cell remark;
- dependency item (vi);
- the pattern-level B-rankone (1),(3).

Remaining issues are exposition only: E1 (terminology clash in the vanishing-cell remark), E2 (one new unnecessary forward reference and a terse case in B-jcell), E3 (leftover r' and an l/l clash), E4 (small inconsistencies in the order paragraph), E5 (optional). None is G.
