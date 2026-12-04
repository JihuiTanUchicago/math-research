# Referee report: Lemma B-killsib ("killer picks"), Appendix B of papers/subrank_complexity.tex

Scope: Lemma `lem:B-killsib` and its proof, the restated rule, and the "Distinct values" and "No surrounded cell" paragraphs.
I read these against `proofs/REVIEW_CONS_AGENT.md` §(5) and Lemmas B-struct, B-share, B-prop, B-seg, B-walk, B-onepath, B-nocross, B-cross, B-killer, B-G4 and B-cons.
No existing file was edited and nothing was committed. Scripts are in `/tmp/revks/`.

Conventions: o has type b (the type-c case is dual). The killer route is b_w = b_{x_r} = α (direct share), and o's H_b edge joins c_w and c_{x_r}. Then c_{w̄} is on e_j and supp b_{w̄} = {i,j} (B-killer(c); I re-derived this from (S1), (D) and (O)).

## Verdict summary

| Claim | Verdict |
|---|---|
| (a) no sibling of p has a killer | **checked, no issue** |
| (b) either cell of o is harmless on the killer route | **checked, no issue** (on its own scope; see (c) for other demands on o) |
| (c) x_q safe, cross-contact case | **checked; gap fixable (minor)**: a second sibling q2 with cross contact at o's other cell is not mentioned |
| (c) x_q safe, no-cross-contact case | **checked; gap fixable (minor)**: "is a path" and "not one-sided" are asserted with a thin or slightly wrong reason |
| (d) w̄ shares no value with another pick | **checked, conclusion correct**: the reason given for o is mislabelled (minor) |
| Assembly paragraphs (restated rule, Distinct values, No surrounded cell) | checked, no issue; they now cite B-killsib |

There is **no counterexample**. No claim is false. The fixes are wording and citation only.

## (a) No sibling has a killer

Checked.
- A killer route of q is through o_q = o and uses o's single H_b edge {c_w, c_{x_r}}. It would need {c_{w_q}, c_{x_{r'}}} to equal that edge.
- The two matchings of endpoints are:
  1. c_w = c_{w_q} and c_{x_r} = c_{x_{r'}};
  2. c_w = c_{x_{r'}} and c_{x_r} = c_{w_q}.
- Each matching contains one of the two shares the proof lists, so the dichotomy in the proof is complete.
  - **w, w_q share:** the vector is on e_j (siblings). b_w is on e_i, so this contradicts (S2).
  - **w, x_{r'} share:** p and r' are not owner, sibling or 2-cycle related.
    - o_{r'} = q and o_p is typed.
    - j_{r'} = i_q ≠ j.
    - i_q ∉ S_p.
- **Simpler argument (optional).** Each endpoint of o's edge lies in o's cell and in exactly one other cell, namely w resp. x_r. So q's route needs {w_q, x_{r'}} = {w, x_r}.
  - w_q ≠ w since q ≠ p.
  - So x_{r'} = w, i.e. r' = p. Then o_p = q, which is rank 2: contradiction.

## (b) Either cell of o is harmless on the killer route

Checked.
- α = b_w = b_{x_r} lies in at most two cells, w and x_r.
- Both are unpicked: p takes w̄, and r takes its non-j-cell.
- So x_r keeps α uncovered, and w keeps α uncovered too, whichever cell o picks.
- o's pick does not collide with w̄:
  - c_{w̄} ∉ {c_w, c_{x_r}};
  - o's b-vectors are on e_j, while supp b_{w̄} = {i,j}.

Note: (b) concerns the killer route only. Whether o is free for the choice demanded in (c) needs the further facts listed under (c).

## (c) Protection of the sibling j-cell x_q

Identification:
- x_q can share only c_{w̄} with w̄, because the shared vector must be on e_j and b_{w̄} is not.
- Since c_{w̄} lies in at most two cells, there is at most one such x_q.
- The other value of x_q is β = b_{x_q}. supp β ⊆ {i_q, j}, and supp β ≠ {i_q} by (S2), since c_{x_q} is on e_j.

### Cross-contact case

o's cell at a b-value of q is at q's j-cell (B-cross), which by (S3) is x_q. So β is shared with exactly one cell o1 of o. The rule has o take o2 ≠ o1, and then β is uncovered and x_q is safe.

For "allowed", the only demand on o is not the killer route alone. I checked every other possible demand on o:
- **Walks.** o lies on no other typed walk: both endpoints of its edge already carry two cells, o's and a rank-2 cell.
- **G4.** Neither p nor any sibling has a G4 walk.
  - Every G4 walk at a group owned by o contains o (B-G4, B-seg).
  - o's endpoints c_w, c_{x_r} are neither values of q, nor of a p'' with typed owner, nor typed-only values v.
  - This also answers the question "q has G4 walks": it cannot.
- **One-sidedness.** No sibling is one-sided: o is free in H_b, and o is not in H_c.
- **Another cross contact (not in the lemma).** o2 may have cross contact with another sibling q2 at b_{x_{q2}}. That value is then covered, and x_{q2} needs c_{x_{q2}} uncovered. This holds:
  - c_{x_{q2}} ≠ c_{w̄}, because only x_q sits at c_{w̄} besides w̄;
  - a forced H_b source toward c_{x_{q2}} would have index in {i_{q2}, j}, i.e. it would be o, which is free;
  - an H_b walk from c_{x_{q2}} reaching a rank-2 value would consist of o: impossible;
  - rank-2 partners at c_{x_{q2}} are unpicked sibling j-cells.
  - So the "orient away" branch of the B-cross proof applies to q2 regardless of o's choice. **Add one sentence.**
- **q with children.** By (a) q has no killer. So its children's j-cells are protected by B-killer(d): a route through o would need o's edge, which is used up.

### No-cross-contact case

β lies on q's edge in H_c'.

- **"Is a path."** Not proved in the lemma. Proof: by the toggling argument of B-nocross, a cycle through q's edge contains only q and possibly o, and o has type b, so it is not in H_c'. The cycle {q} alone would make x_q, y_q share their b-value, against linearity. **Cite B-nocross.**
- **"Not one-sided."** The stated reason ("o is free on the killer route") is about H_b. In H_c' the reason is that a forcing group must be o of type c (B-onepath), and o has type b. The conclusion is correct.
- **Left uncovered.** β can be left uncovered by B-onepath, and nothing else covers it:
  - A typed walk from β is non-exceptional. supp β ⊆ {i_q, j} contains no type-c index, and S = {j} or {i_q} would need p' = o or o_q of type c.
  - No forced source points toward β.
  - Rank-2 partners at β are sibling j-cells. These are unpicked by (a), and w̄ is not one of them because supp b_{w̄} = {i,j}.
  - Children's j-cells are excluded by (S2).
  - So B-onepath's "no rank-2 edge in the part" hypothesis is replaced by the "Many rank-2 groups" path-end argument.
- **q's own pick y_q is allowed in H_b'.**
  - A forced source toward c_{y_q} would be o, which is free.
  - A rank-2 partner at c_{y_q} is a child's unpicked j-cell. A sibling j-cell is impossible, since y_q is not the j-cell (S3).

So (c) holds in both cases, also when q has children; G4 walks at q cannot occur.

## (d) w̄ meets no other pick

The conclusion is correct. Checked both values of w̄.

- **c_{w̄} (on e_j).** The parenthetical "o (cross contact, excluded for p by B-cons(b))" is mislabelled. For o of type b, the shared vector would be a c-value, so it would be o's own H_b edge, not a cross contact.
  - The correct reason is B-killer(c): o's c-values are c_w, c_{x_r} ≠ c_{w̄}.
  - Type-c groups at c_{w̄} would be cross contact with p, hence o: impossible.
  - Other type-b groups lie on non-exceptional H_b walks, oriented away.
  - Rank-2 partners are sibling j-cells, unpicked by (a). Siblings are off cycles because their owner is typed.
- **b_{w̄} (supp {i,j}).**
  - Rank-2 partners would need S_{p'} = S_p, i.e. an owner cycle: impossible.
  - Type-b cross contact needs a vector on e_j: impossible.
  - The type-c walk is non-exceptional (B-killer(c)).

## Assembly

The restated rule, "Distinct values" (killer pick via (d)) and "No surrounded cell" (via B-killsib) are consistent with the above. Other cells:
- w and x_r keep α uncovered;
- o's unpicked cell keeps its b-value uncovered, since its rank-2 b-partner is a sibling j-cell, which is unpicked.

Recommendation: add a pointer in the proof of B-cross. Its sentence "orient it away and c_x is uncovered" is still literally false when c_x = c_{w̄}, and that case is now handled by B-killsib(c).

## Reviewer's d = 4 example

Cells: `(0,0,0),(0,1,1) | (1,2,0),(1,3,2) | (2,2,1),(2,4,3) | (3,0,2),(3,5,4)`, with the supports from REVIEW_CONS_AGENT.md. Output of `/tmp/revks/ex.py`:
- tight True;
- flags `[('killer', 1), ('sibshare', 1, 3), ('sibshare_cross', 1, 3)]`;
- o picks (0,0,0) with the rule's picks (1,3,2),(2,4,3),(3,5,4): **PIM False**;
- o picks (0,1,1): **PIM True**.

By hand: o's cell (0,0,0) shares b-value 0 with x_q = (3,0,2), so (c) has o take (0,1,1). This is exactly the working choice:
- x_q keeps b-value 0 uncovered;
- x_r = (2,2,1) keeps b-value 2 = α uncovered, shared only with w = (1,2,0), which is unpicked.

All 69 patterns on this support (`one.py`, uncapped): 2 killer patterns, both of the cross-contact kind. The prescribed choice works in both (0 failures), and the opposite o choice fails in both.

## Computational test

**Script:** `/tmp/revks/ks.py`. It adapts `experiments/s22/review874_cons/rule.py`, with the same enumeration and the same pattern SAT.

**Rule tested:**
- Killer groups take w̄.
- Other off-cycle rank-2 groups take their non-j-cell (universal); cycles as before.
- For the killer's owner o:
  - if a sibling's j-cell shares a value with w̄ and o has cross contact with that sibling, o is **fixed** to its cell not sharing a value with x_q;
  - otherwise o is **universal** over its cells (a strong test of (b)).
- Other typed groups: existential.

**Flags recorded:**
- two killers with the same owner (tests (a));
- w̄ not the j-cell;
- cross contact not at x_q;
- the fixed choice for o not unique.

**Control:** in the cross case, whether the opposite o choice fails.

Results as printed:

| run | tight+PIM supports | patterns | killer patterns | sibling share | of which cross / no-cross | rule failures | two killers same owner | other flags | control: opposite o fails |
|---|---|---|---|---|---|---|---|---|---|
| d=3 all (uncapped, 31 s) | 1,240 | 473,792 | 96 | 0 | 0 / 0 | 0 | 0 | 0 | – |
| d=4 all, shard 0/2 (cap 3,000, stopped at 470 s) | 1,706 | 2,602,500 | 576 | 104 | 0 / 104 | 0 | 0 | 0 | 0 |
| d=4 all, shard 1/2 (cap 3,000, stopped at 470 s) | 4,231 | 2,534,724 | 1,048 | 210 | 0 / 210 | 0 | 0 | 0 | 0 |
| d=4 random 3,000 pairs (seed 11, cap 1,500) | 402 | 168,126 | 70 | 18 | 14 / 4 | 0 | 0 | 0 | 14 of 14 |
| d=5 random 4,000 pairs (seed 7, cap 1,500) | 337 | 170,990 | 21 | 8 | 8 / 0 | 0 | 0 | 0 | 8 of 8 |
| reviewer's support, all patterns | 1 | 69 | 2 | 2 | 2 / 0 | 0 | 0 | 0 | 2 of 2 |

Reading of the results:
- In every cross case found, the choice prescribed by (c) gives a perfect induced matching and the opposite choice does not. So the test is sensitive to o's choice there.
- In every no-cross case, both choices of o work, as (c) and (b) predict.
- No pattern had two killers with the same owner.

**Caveats:**
- The d = 4 full runs hit the time limit and the per-support cap (capped supports: 559 in shard 0 and 246 in shard 1), so d = 4 is not exhaustive.
- d = 5 is a sample only.

## Conclusion

Lemma B-killsib closes the gap of REVIEW_CONS_AGENT.md §(5).
- (a) and (b) are correct.
- (c) is correct in all cases checked: cross contact or not, q with children, and G4 (which cannot occur at q).
- (d) is correct.
- Three small textual fixes are recommended:
  1. In (c), mention a second sibling with cross contact at o's other cell, protected by its c-value.
  2. In (c), cite B-nocross's toggling argument for "path", and give "o not of type c" as the reason q is not one-sided in H_c'.
  3. In (d), replace "cross contact" by "o's c-values are the killer-route endpoints (B-killer(c))".
- Optionally, add a pointer in the proof of B-cross.
