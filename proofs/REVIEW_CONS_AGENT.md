# Referee report: Lemma B-cons (consistency) and the restated rule, Appendix B of papers/subrank_complexity.tex

Scope: Appendix B from `\label{app:lemmaF}` to the end, focused on Lemma `lem:B-cons` and the restated rule after it.
The current file was used, including the later update: one-sided case via propagation, and the structural killer in B-killer(b).
No existing file was edited and nothing was committed.

## Verdict summary

| Claim | Verdict |
|---|---|
| B-cons(a): with a rank-2 owner only B-jcell constrains p, and p has no killer | checked, no issue |
| (1) one-sidedness forces the non-j-cell | checked, no issue (updated propagation argument) |
| (1) cross contact forces the non-j-cell | checked, no issue |
| (2) the non-j-cell is always allowed by B-nocross | checked, no issue (see 5.2 for the choice of which value to protect) |
| (3) killer vs one-sided | checked, no issue |
| (3) killer vs cross contact (same p) | checked, no issue |
| (3) killer vs G4 | checked, no issue (typo "O" for "o") |
| (4) uniqueness of exceptional walks / one request per walk | checked; the citation is incomplete (minor, see 4) |
| (5) the restated rule gives a perfect induced matching | **gap fixable**: a killer's picked j-cell can cover a value of a **sibling's** j-cell (same typed owner). No lemma handles this, and the written proof of B-cross is wrong in this situation. The rule is still completable: computationally there is no failure, and a short argument is given below. |

There is no counterexample to the rule. The test is described below.

## Line-by-line checks

### B-cons(a)
- Correct.
- The only exceptional walk at a value of a child's j-cell is the single owner `o_{p'}`, with S = {i_{p'}} ⊂ Π_r = {i_r, i_p}.
  - p' = r is excluded because `o_r = p` has rank 2.
  - Hence p' = p, and `o_p` must be typed.
- For p with rank-2 owner r, Π_p contains no typed index, so Lemma B-walk applies at both values of p's picked non-j-cell z.
  - The only possible exception would be a vector of z exactly on `e_{i_r}`, which would make z the j-cell.
  - So no typed group covers z's values.
- Rank-2 contacts of z:
  - siblings share only through j-cells;
  - a child shares only through the i-cell of p, and the child's j-cell is unpicked;
  - p is not on an owner cycle.

### (1) One-sided ⇒ the j-cell is covered
- Checked the updated text.
- The forced cell's vector is supported in {j} or {j,r}. Free type-c groups g_t only toggle their own indices i_{g_t} ∉ {i,j}, with r ≠ i,j by (S).
- So supp b_x ⊂ {j, r, i_{g_t}} ∩ {i,j} = {j}, and x is the j-cell.
- Remark: the argument in fact forces s = 0.
  - An index toggled in can never be toggled out again, since indices are distinct.
  - r can never be removed, since it is the index of a type-b group.
- The cycle variant (2-cycle {p,o} in H_c') is correct.

### (1) Cross contact ⇒ the j-cell
- Checked.
- The shared value has a typed vector on `e_{i_o} = e_j`.
- Lemma B-cross makes p take y.

### (2) Non-j-cell allowed by B-nocross
- Checked.
- Path, not one-sided: both choices are allowed (B-onepath), and the other value can be left uncovered.
- One-sided: the allowed choice is the non-j-cell, by (1).
- Cycle with a forced group: it is {p,o}, and the forced cell covers the j-cell's value.
- Free cycle {p,o}: either choice works.
- Groups without a j-cell can take **either** cell.
  - One-sidedness, cross contact and the killer all imply that a j-cell exists.
  - The test checks "either" universally (see below).

### (3) Exclusivity
- **Killer vs one-sided.** The killer needs o free; one-sidedness needs o forced. Correct.
- **Killer vs cross contact (same p).**
  - Cross contact makes y the i-cell (c_y on e_i), while the killer needs c_w[j] ≠ 0.
  - The latter holds because o is free and c_{x_r} is exactly on e_i (dual propagation).
  - Correct, and also correct in the dual type.
- **Killer vs G4.**
  - Every G4 walk at p contains o: in the one-group case the group is o; in the two-group case both owners are on the walk.
  - The endpoints of o's edge in G4 are j-cell values or v. These are never the values of w or x_r.
  - Correct.
  - Typo: "o_{p''} ≠ O" should read `o`.
- **Not stated but needed: at most one killer per typed owner.**
  - If siblings p and t (both owned by o) were both killers, o's single edge would have to be {c_w, c_{x_r}} = {c_{w_t}, c_{x_{r'}}}. This is impossible:
    - c_w ≠ c_{w_t}: a shared vector would be exactly e_j, and with b_w on e_i that contradicts (S2);
    - c_w ≠ c_{x_{r'}}, since Π_p ∩ Π_{r'} = 0.
  - Without this fact, "Distinct values" could fail: two picked killer j-cells with c-vectors on e_j could share a value.
  - Add one sentence.

### (4) Uniqueness of exceptional walks
Correct.
- H_b and H_c have maximum degree 2.
- A value shared by a rank-2 cell and a typed cell has degree 1, so an exceptional walk is a whole maximal free path, determined by any of its groups.
- A typed group lies in only one of H_b, H_c.

Minor: "a non-exceptional walk reaches no other rank-2 value (Lemma B-walk)".
- Lemma B-walk applies only at values whose vector contains no index of a typed group of that type.
- At values of p containing `j_p` with o typed of the walk's type, the justification is the segment lemma plus the "Many rank-2 groups" paragraph.
  - Groups lie in {o, o_{p''}}.
  - If o_{p''} has rank 2, then p'' is a child with vector e_{i_p}, which is exceptional from the child's side.
  - If o_{p''} is typed, the walk is a G4 walk.
- I checked this; the conclusion holds. Cite those results as well.

### (5) Missing interaction: killer j-cell vs sibling j-cell (gap fixable)

**Configuration.**
- p has typed owner o (say type b) and a killer w with child r.
- p takes w̄, with c_{w̄} on e_j.
- A sibling q (o_q = o, j_q = j) has its j-cell x_q at the c-value c_{w̄}.
  - This is allowed: the shared vector is e_j ∈ Π_p ∩ Π_q, and siblings share through their j-cells.
- So one value of x_q is covered by a **rank-2 pick**.

Nothing in B-nocross, B-cross, B-killer or B-cons covers this.
- B-cross proof: "If no edge on the c_x side is forced toward p, orient it away and c_x is uncovered." This is false here, because c_x = c_{w̄} is covered by p.
- B-killer(c) treats o as unconstrained: it leaves o's choice free, and "typed groups as above" assigns no orientation to killer routes.

**Concrete pattern (d = 4).** Found by the test: tight, connected, linear; 69 patterns, 2 of them with a killer.
- Cells: `(0,0,0),(0,1,1) | (1,2,0),(1,3,2) | (2,2,1),(2,4,3) | (3,0,2),(3,5,4)`, written as (group, b-value, c-value). Index i_g = g.
- Typing: group 0 is type b with b-vectors e_0; groups 1, 2, 3 are rank 2.
- b-supports: {0:[0], 1:[0], 2:[1], 3:[0,1], 4:[2], 5:[3]}.
- c-supports: {0:[0,1], 1:[1], 2:[0], 3:[2], 4:[3]}.
- Roles:
  - o = 0, p = 1, r = 2 (child of p), q = 3 (sibling of p, owner o);
  - w = (1,2,0) is a structural killer: it shares b-value 2 with x_r = (2,2,1), and o's edge joins c-values 0 and 1;
  - x_q = (3,0,2) has both vectors on e_0 = e_j, has cross contact with o's cell (0,0,0) at b-value 0, and shares c-value 2 with w̄ = (1,3,2).
- What the rule does:
  - The rule gives p → (1,3,2), r → (2,4,3), q → (3,5,4).
  - If o picks (0,0,0), then x_q is surrounded.
  - If o picks (0,1,1), the result is a perfect induced matching.
- So the rule is completable, but o's choice is dictated by q's cross contact, not by any stated lemma.

**Fix (sketch, checked).**
1. Only one sibling j-cell can share c_{w̄}, since a value lies in at most two cells.
2. Case: x_q has cross contact with o (o's cell at b_{x_q}).
   - o is free (killer), and both of o's cells are harmless for the killer route: picking the cell at c_w leaves b_w = b_{x_r} uncovered, and picking the cell at c_{x_r} likewise.
   - So o takes the cell not at b_{x_q}.
   - If o's other cell also has cross contact with another sibling q2, then:
     - c_{x_{q2}} ∋ j is not c_{w̄};
     - a free H_b walk from c_{x_{q2}} cannot reach a rank-2 value: by the segment lemma it would need o_{p'} = o;
     - so it is oriented away, and x_{q2} is safe.
3. Case: no cross contact (B-nocross for q).
   - The protected value must be b_{x_q}, i.e. left uncovered in H_c'.
   - This is possible because H_c' through q is not one-sided (o has type b) and is a path (toggling).
   - Typed walks from b_{x_q} are not exceptional: S ⊂ {i_q, j}, o_q = o is not of type c, and no rank-2 group has i = j.
   - Rank-2 contacts of b_{x_q} are other sibling j-cells, which are unpicked by the at-most-one-killer fact.
4. The dual case (o of type c) is symmetric.

To close the gap:
- add these sentences to B-cons, or as a remark after B-killer;
- extend the "Distinct values" / "No surrounded cell" paragraphs, which currently list only non-j-cell picks: "picked non-j-cells never sit on the child side" does not cover killer picks.

### Other interactions checked (no issue)
- **Several children:** one killer cell (w), and w̄ shares nothing with children.
- **Groups that are both a child and have children:** B-jcell with the owner's pick fixed. The exceptional walk exists only when o_r is typed, and that case is in B-jcell.
- **Siblings off cycles:** they share only j-cells, which are unpicked, except for the killer case above.
- **G4 pairs sharing groups:** every G4 walk at p contains o_p, so a j-cell is in at most one G4 walk, and only on one coordinate.
- **Owner cycles:** checked for siblings on cycles (B-jcell) and 2-cycle children (B-G1), using cycles(a) decoupling.

## Computational test (pattern level, field-independent)

**Setup.**
- Script: `/tmp/revcons/rule.py`, adapted from `experiments/s22/review866/pat.py` and using pysat.
- Supports: labelled supports with d groups of two cells; kept if linear, connected, tight (fast rank test) and **with** a perfect induced matching.
- Patterns: for each support, all reduced patterns (Z)(D)(O)(S) were enumerated by SAT with blocking clauses on (B, C, S, rank-2, type), with the symmetry break i_p = p and a per-support cap.

**Rule.**
- Off-cycle rank-2 groups take the non-j-cell.
- If the owner is typed and the i-cell is a **structural** killer (B-killer(b) as updated), the group takes the j-cell.
- Groups without a j-cell: **both** cells are tried and must each succeed (universal check). Cycles of length ≥ 3: the non-i-cell, with "either" checked universally.
- 2-cycles: existential.
- Typed groups: existential over non-vanishing, non-bad cells.
- Check: the completion is a perfect induced matching.
- An unrestricted check (any rank-2 choice, typed groups admissible) was also run.

**Sensitivity check.** Disabling the killer rule at d = 3 gives fail_all = 96, exactly the 96 killer patterns. The test detects rule errors.

Results (numbers as printed):

| run | supports lin+conn | tight with PIM | patterns | killer patterns | rule failures | unrestricted failures | capped supports |
|---|---|---|---|---|---|---|---|
| d=2 exhaustive | 34 | 32 | 2,380 | 0 | 0 | 0 | 0 |
| d=3 exhaustive (no cap reached) | 1,824 | 1,240 | 473,792 | 96 | **0** | 0 | 0 |
| d=4 exhaustive, shard 1 of 2 (cap 20,000 patterns/support) | 81,320 | 25,120 | 18,004,608 | 4,448 | **0** | 0 | 536 |
| d=4 shard 0 of 2 | still running at report time; result not available | | | | | | |
| d=5 sample (4,000 random labelled pairs, cap 2,000) | 1,239 | 337 | 212,084 | 21 | **0** | 0 | 82 |

Other observations:
- No anomaly flags were raised: no S3 violation, no killer without a j-cell, no typed group without an admissible cell.
- d = 4 shard 1 alone has 4,887,521 patterns with ≥ 2 rank-2 groups and 11,950,184 with a typed owner.

Caveats:
- Per-support caps mean that d = 4 is exhaustive over supports but not over all patterns of the 536 capped supports.
- Half of d = 4 (shard 0) had not finished; its log will be `/tmp/revcons/d4_0.log`.

## Conclusion
- Lemma B-cons (a), (b), (c) are correct as stated, with minor citation and typo issues.
- The assembly still lacks one interaction: a killer's picked j-cell covering a value of a sibling's j-cell. It also lacks the "at most one killer per typed owner" fact.
- Both are fixable in a few sentences, as above.
- Rule tests found no failure: d ≤ 3 exhaustive, d = 4 half exhaustive with caps, d = 5 sample.
