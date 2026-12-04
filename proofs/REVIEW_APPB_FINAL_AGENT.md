# Referee report: Appendix B ("Proof of Lemma F", app:lemmaF) of papers/subrank_complexity.tex

- **Text reviewed:** Appendix B as of 2026-12-04 12:25 (commit 70b33d4; PDF 21 pages per `pdfinfo`). That commit only adds a remark to the main text. Appendix B is unchanged from 2f826be.
- **Scope:** Sections B.0 to B.6 were read from start to end, line by line, against the earlier reports REVIEW_SUBRANK_FULL2, _CONS, _KILLSIB, _TOGGLE and _MANYR2.
- **Edits:** no existing file was edited, and nothing was committed.
- **Scripts:** in /tmp/revfinal. They are copies of r877_pat.py, r877_rule.py, r899_cycledir.py and manyr2.py with import paths fixed, plus a new end-to-end test `e2e_full.py`.

Severity: **F** = false or fatal; **G** = gap, fixable; **E** = exposition; **T** = typo.

## 0. Overall verdict

**Complete up to fixable gaps.**

I found no false lemma statement and no false step that would need a new idea.

- **Cases are covered.** Every case I could construct is covered by some lemma.
- **Assembly works.** Distinct values, no surrounded cell and vanishing cells really do give Theorem B-main once the remaining gaps are closed.
- **Tests agree.** In my pattern-level tests (Section 3), the complete rule (R1)-(R2) plus admissible typed picks always extends to a perfect induced matching. That is 0 failures in about 647,000 reduced patterns, with d = 3 exhaustive.

The remaining problems are of three kinds:

1. **The dependency order is still not well-founded as written (G).** The "order of the arguments" paragraph lists 3 exceptions. There are at least 4 more forward uses, one of them a lemma-level cycle that is broken only at the level of cases.
2. **The rule (R3) does not say what it must (G).** It does not include the orientation requests that protect *unpicked* rank-2 cells. Those requests are what Lemmas B-onepath, B-nocross, B-cross, B-jcell, B-cycles, B-G1 and B-killsib(c) actually use.
3. **Two small uncovered sub-cases (G, one line each)** and several exposition defects. One of the defects is a garbled sentence in the statement of B-killer(a).

None of these needs new mathematics. I give a fix for each.

## 1. Verdict per lemma

| Lemma | Verdict | Notes |
|---|---|---|
| B-diag | checked, no issue | |
| (Z)(D)(O)(S) derivation | checked, no issue | Diagonal zero outside S_p follows from (Z); worth one sentence. |
| B-red (components, vanishing, singletons) | checked, no issue | E: wording "some full restriction has a singleton group" is unchanged (FULL2 B-6). The claim "Z'' keeps the other d-1 groups" still needs its one line (FULL2 B-7, only partly addressed). |
| typed vectors | checked, no issue | Immediate from (Z). |
| B-struct | checked; **E** | "Both cells are non-vanishing" is stated but not proved. Proof: if b_x = 0, then (D) at i and j forces y; then (O) at (i,j) fails. |
| B-share | checked, no issue | |
| B-prop | checked, no issue | |
| B-seg | checked, no issue | |
| B-walk | checked, no issue | The use of B-cross is only "a cross-contact cell of p'' is unpicked". That is the algebraic first part of B-cross together with (R1). See R-1. |
| B-rankone | checked, no issue | E: (1) and (3) are still in coefficient language (FULL2 B-8). The statement is about full restrictions but is used for patterns. |
| **B-toggle (cycle lemma)** | **checked, no issue** | I re-derived every step: strict growth; propagation from forced groups; the backward^a forward^b argument; "no cell of C is bad"; adjacency of o with the value exactly on e_{j_p}; the rank-2-owner case. |
| B-onepath | checked; **E** | "Feasible positions ... form an interval" is still asserted (FULL2 B-5). It is not needed. Not one-sided means neither part has a forced group toward p, so both parts can be oriented away. One-sided with choice z means the \bar z part is forced toward p. Replace the sentence by this. |
| **B-nocross (rewritten)** | checked; **gap fixable (G, minor)** | Path/path case: "say the H_b' one is not one-sided" leaves the graph free to choose. If the chosen graph is the graph of o's type, the value of \bar z there can be the value of a killer sibling's picked j-cell. This is case (b0) of B-many, and then "leave it uncovered" fails. Fix: always leave uncovered the value in the graph **not** of o's type. That graph is never one-sided, contains no cycle of p (B-toggle), and contains no picked rank-2 cell at a value of p. See R-4. |
| **B-cross (incl. cycle case)** | checked; **E** | Path and cycle cases both correct. In the forced cycle case B-toggle already gives k = 0, so the k >= 1 branch is redundant. Not covered: a cross contact through a *vanishing* cell of o (o's cell at b_x with c = 0). Then B-cross assumes w non-vanishing, and B-nocross assumes no cross contact. It is trivial (b_x lies only in x and a never-picked cell), but neither lemma states it. See R-5. |
| B-killer | **E (statement garbled), G (minor)** | (a) The inserted clause "and if o joins a value of \bar w ... (W3)" splits the sentence "covered only directly by w ... ; or through o, when ...". As printed, the statement does not parse. (b) "o is free": only the case where the inadmissible cell of o is at the value of w is argued. The other case (inadmissible cell at the value of x_r) needs one line. That cell cannot be bad (the value is in x_r and o only); if it vanishes, B-prop puts w's vector at o's other value exactly on e_j, which contradicts (S2) with w's vector on e_i. (a) also cites B-many(a), a forward reference that is not listed. (c) and (d) are checked, no issue. |
| "Several children" paragraph | checked, no issue | |
| B-G4 | checked, no issue | I re-did the three-option argument for W2: one value of each j-cell lies in exactly two cells, so X_1 and X_2 cannot both have cross contact with u. |
| B-jcell | checked; **G (minor)** | Correct for the j-cell. A rank-2-owner p **without** a j-cell (rule: "either cell") has an unpicked cell that no lemma protects. One line suffices: no vector of p is exactly on e_{i_r}, so its only rank-2 partners are unpicked child j-cells, and both walks are non-exceptional. See R-5. |
| B-cycles | checked; **E** | (b) and (c) consider only shares inside the cycle. Outside partners need one sentence: child or sibling j-cells are unpicked, and typed walks are non-exceptional and oriented away (see R-2). I re-verified the 4-cell parity support as non-tight by script. |
| B-G1 | checked, no issue | The case analysis (share/share, mixed, mirror, child/child) is complete. Script check of both 6-cell supports (the stated one and its b↔c mirror): linear, not tight. E: "has its j-cell vectors on e_i" should read "loses both values only if both its vectors are on e_i". |
| B-cons | checked; **E** | (c) still cites "the paragraph on many rank-2 groups", which no longer exists. Replace it with Lemma B-many(a),(b4) (requested in REVIEW_MANYR2, not done). "the rule below" should read "the rule (R1)-(R3)". B-many is stated after B-cons: an unlisted forward reference. |
| **B-killsib (a)-(d), incl. new (c)** | **checked, no issue** | (c) cross-contact case: o's free choice is allowed by (b). A second sibling q_2 cannot be at c_{\bar w} by degree two. Its c-side part cannot contain o, because o's values lie in rank-2 cells. (c) non-cross case: the shared vector is on e_j, so it is the value of \bar w in o's coordinate, and the other value lies in the non-o graph (path, not one-sided). Correct. |
| **B-many (a)-(c)** | **checked; E/G minor** | (a) I re-derived W1, W2, W3 and W3' (both orders for k = 2; supp v_1 = ∅ in the wrong order). (b0)-(b4) checked. (b2) killer exclusion: one endpoint outside w'' and x_{r''} suffices; correct. Defect: "(b3) gives (P1)-(P3)" is not exactly true. (b3) has the exception (b0) (a killer sibling's picked j-cell at an empty part), which (P1) does not mention. Add "except case (b0), handled by Lemma B-killsib(c)". This is the same point as R-4. |
| Assembly (distinct values / no surrounded / vanishing) | checked; **E** | Sound, given the lemmas. "No surrounded cell" should also cite the two one-line cases in R-5. |

## 2. Required changes

**R-1 (G). Dependency order.** The "order of the arguments" paragraph lists 3 exceptions. It omits these forward uses:

- (i) B-killer(a) uses B-many(a) (W3).
- (ii) B-onepath, B-nocross, B-cross and B-G4 use the part structure (P1)-(P5) of B-many(b),(c). This is admitted in the remark after B-toggle and in B-many(c), but is not listed.
- (iii) B-cons(c) and its conclusion use B-many(a),(b4).
- (iv) A lemma-level cycle: B-onepath needs (P1) ← B-many(b3) ← (b0) ← B-killsib(c) ← B-onepath. It is not circular in substance, but only because of a case distinction. B-killsib(c) applies B-onepath in the graph not of o's type, where (b0) with a picked cell cannot occur. A killer pick's e_j-vector value lies in o's coordinate, and its other vector has two-element support, so it shares with no sibling. This must be said.

The claim "the proof of B-cross does not use the walk lemma" is false transitively: B-cross → B-killsib(c) (deferred case) → B-killer(c) → B-walk. It is harmless, because B-walk uses only the algebraic part of B-cross plus (R1). State that.

Recommended fix:

- Move B-many(a) next to B-seg, since it uses only B-prop, B-seg and B-struct.
- State (P1)-(P5) as standing hypotheses of B-onepath, B-nocross and B-cross, discharged by B-many.
- Give a correct dependency list.

**R-2 (G). Rule (R3) is incomplete.** (R3) orients only walks "from a value of a picked rank-2 cell". The protection of unpicked cells needs walks oriented away from a value of an *unpicked* cell:

- B-onepath and B-nocross (c_{\bar z});
- B-cross (the c_x side);
- B-jcell (both values of x);
- B-cycles(b),(c) and B-G1;
- B-killer(d) and B-killsib(c).

B-cons(c) and B-many(b4) do treat such requests ("requested by at most one rank-2 value"), but the construction as stated does not contain them. Add to (R3): "...and every walk whose orientation is requested by Lemmas B-onepath–B-killsib for an unpicked rank-2 cell is oriented as requested".

**R-3 (E). B-killer(a) statement.** Rewrite it as two sentences:

> A value of x_r is covered only directly by the i-cell w of p (sibling j-cells are unpicked), or by o along the exceptional walk (W3). If o joins a value of \bar w to one value of x_r while w shares the other, (S1) at p puts \bar w's vector there on {j_p}, contradicting supp a = {i_p, j_p} of (W3).

Also add the missing half of "o is free" (see the table).

**R-4 (G, minor). B-nocross path/path case.** Replace "say the H_b' one is not one-sided" with: "leave uncovered the value of \bar z in the graph not of o's type". That graph is never one-sided, carries no cycle of p, and has no picked rank-2 cell at a value of p. This is (b0): a killer pick shares only its e_j-vector, which lies in o's coordinate. Then delete "except (b0)" from (P1), or state it explicitly.

**R-5 (G, minor). Two unstated sub-cases.**

- (a) Rank-2-owner p (or a cycle group) without a j-cell (or i-cell): its unpicked cell is safe. Its values carry no vector exactly on e_{i_r}, so its rank-2 partners are unpicked child j-cells, and its walks are non-exceptional (B-walk).
- (b) Cross contact through a vanishing cell of o: b_x lies only in x and a cell that is never picked.

**R-6 (E). Leftover items from earlier reports.**

- B-onepath "interval" (FULL2 B-5): use the two-line argument in the table.
- B-struct non-vanishing proof.
- B-rankone coefficient wording (FULL2 B-8).
- B-red wording (B-6, B-7).
- Notation:
  - r is both a bad-partner index (B-prop, B-cross, B-cons) and a child group (B-killer, B-many);
  - S is both the support in B-walk and S_p;
  - "protected" is used three times, undefined; use "safe".
- "points toward" is used in B-walk before its definition in B-toggle.
- "killer route" is never defined: say "the edge of o in the definition of a killer".
- "the rule below" in B-cons.
- The stale "paragraph on many rank-2 groups" in B-cons(c).

**R-7 (E). B-cross forced cycle case.** By B-toggle, o is adjacent to p, so "k >= 1 ... propagates" is vacuous there. Shorten it.

## 3. Earlier referee issues: status

| Issue | Status |
|---|---|
| FULL2 B-1 undefined notions | mostly resolved (owner cycle, child, sibling, leaf, orientation, killer, safe defined in B.0). "killer route", "protected" and "points toward" (used before its definition) remain: E. |
| FULL2 B-2 rule stated twice / at the end | resolved (B.0 only). R3 incomplete: R-2. |
| FULL2 B-3 forward references | **partly resolved**: R-1. |
| FULL2 B-4 toggling argument | **resolved** by B-toggle together with B-many(b) for other rank-2 edges. |
| FULL2 B-5 asserted steps | partly: B-many replaces the paragraph; "interval" in B-onepath and "Distinct values" remain terse (E). |
| FULL2 B-6/B-7/B-8/B-9 | not or partly addressed (E). |
| CONS (5) sibling j-cell at a killer pick | resolved (B-killsib(c), B-cross pointer). |
| KILLSIB (c) second sibling, path reason; (d) label | resolved. |
| TOGGLE replacements (toggle, nocross, cross cycle, killsib(c), cons(b)) | all applied verbatim; checked. |
| MANYR2: insert B-many; update l.288 pointer; update B-cons(c) pointer; S1 step in B-killer(a) | first two done; **B-cons(c) pointer not updated**; S1 step inserted but makes (a) garbled (R-3). |

## 4. Computations (pattern level; numbers copied from output)

New script `/tmp/revfinal/e2e_full.py`. It enumerates tight, connected, linear supports with 2 cells per group, as pairs of matchings, including supports **without** a perfect induced matching. For each support it takes up to K reduced patterns (Z)(D)(O)(S) by SAT, blocking earlier ones. It then imposes the complete rule:

- off-cycle rank-2 groups: non-j-cell, or j-cell exactly when the structural killer test of r877_rule.py holds;
- cycle groups on cycles of length >= 3: non-i-cell;
- 2-cycles: free;
- typed groups: admissible cells only.

It checks the following:

- **fail:** some perfect induced matching satisfies all these constraints.
- **fail_either:** for every group the rule leaves free ("either cell"; 2-cycles excluded), both choices extend.
- **bad:** for every killer, o is free, and \bar w's vectors are one exactly on e_j and one with 2-element support.

| command | output line |
|---|---|
| `python3 e2e_full.py 3 all 50 1 450` | `3 all 50 complete {'sup': 1752, 'pat': 56720, 'withR2': 24485, 'cyc': 0, 'killers': 2, 'freeg': 221, 'fail': 0, 'fail_either': 0, 'bad': 0}` |
| `python3 e2e_full.py 4 all 5 1 480` | `4 all 5 stopped at time limit 480s {'sup': 84829, 'pat': 226015, 'withR2': 41316, 'cyc': 1402, 'killers': 16, 'freeg': 2, 'fail': 0, 'fail_either': 0, 'bad': 0}` |
| `python3 e2e_full.py 4 3000000 20 2 480` | `4 3000000 20 stopped at time limit 480s {'sup': 34756, 'pat': 311480, 'withR2': 106080, 'cyc': 4257, 'killers': 11, 'freeg': 246, 'fail': 0, 'fail_either': 0, 'bad': 0}` |
| `python3 e2e_full.py 5 10000000 5 3 480` | `5 10000000 5 stopped at time limit 480s {'sup': 40254, 'pat': 53160, 'withR2': 9205, 'cyc': 95, 'killers': 2, 'freeg': 4, 'fail': 0, 'fail_either': 0, 'bad': 0}` |

**What the counters mean.**

- `cyc` is incremented once for each rank-2 group whose owner chain is found to close into a cycle. Its d = 3 value of 0 is genuine.
- `freeg` counts groups for which the rule allows either cell.

**What the first d = 3 run showed.** It reported 2 `KILLER-SUPP` hits. Both were a bug in my script: it indexed the unpicked cell instead of \bar w. After the fix the run above has bad = 0.

**Coverage.**

- d = 3 is exhaustive for up to 50 patterns per support. In that run no support needed more than 50, since `pat` stayed below the cap.
- The d = 4 and d = 5 runs are partial (time limit).
- `fail` = 0 also covers supports without a perfect induced matching: no reduced pattern exists on them.

Two further script checks:

- The 6-cell support of B-G1 and its b↔c mirror are linear and not tight.
- The 4-cell parity support of B-cycles(c) is linear and not tight.

The tests do not check the proof text itself. They support the claims R-4 and R-5 (rule completable, "either cell" free) and do not contradict any lemma.

## 5. Summary

- **Lemmas with no issue:** B-diag, typed vectors, B-share, B-prop, B-seg, B-walk, B-toggle, B-G4, B-G1, B-killsib.
- **Lemmas with exposition issues only (E):** B-struct, B-rankone, B-onepath, B-cross, B-cycles, B-cons, B-many, the assembly.
- **Fixable gaps (G):**
  - the dependency order (R-1);
  - the construction (R3) does not include the protection requests (R-2);
  - B-nocross's choice of graph (R-4);
  - B-killer's "o free" half-case and garbled statement (R-3);
  - two one-line sub-cases (R-5).
- **Nothing false.**

**Overall: complete up to fixable gaps.** After R-1 to R-5 the appendix can be certified.
