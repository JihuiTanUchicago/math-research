# Response to the independent review of papers/subrank_complexity.pdf (round 873)

Review: proofs/REVIEW_SUBRANK_PAPER_AGENT.md (separate session, rounds 866-872). Review scripts copied to
experiments/s22/review866/ (appA.py, appA2.py, irr.py, pat.py, q3.py, r1.py, sanity.py, sym.py).
Line numbers in the review refer to the version before Theorem thm:mmn was inserted; the passages were located by text.
Status of every result stays PENDING AUDIT.

## Classification

| Issue | Verdict | Action |
|---|---|---|
| 3.1 polarised Segre remark | confirmed (last step of the "same argument" fails; claim true) | remark rewritten with the corrected last step via R(E22) |
| 3.2 KMZ attribution "subrank of matrix multiplication open" | confirmed (unverified) | clause deleted |
| 4.1 Lemma A2 "different kinds differ in number of terms or signs" | confirmed (false sentence, conclusion true) | label shapes listed; two-negative-term labels identified with vertex edge pairs; distance >= 3 stated |
| 4.2 unverifiable claims (computed cases, substitution argument, Lemma K partial results) | confirmed | removed |
| 4.3 abstract item (4) overstated | confirmed | item (4) softened: Lemma F has a proof outline with one remaining gap |
| 5.1 groups of at most two cells | confirmed | added to the setting |
| 5.2 A = D^{-T} | confirmed (typo; with A e_p and rows diag M_p one needs A = D^{-1}) | fixed |
| 5.3 patterns vs coefficients | confirmed (exposition) | sentence added after (Z)(D)(O)(S) |
| 5.4 zero vector in "multiple of e_i" | confirmed | sentence added |
| 5.5 t not in X'' | confirmed | sentence added |
| 5.6 walk lemma reorientation claim | confirmed (intermediate claim false, conclusion true) | statement and proof now define the orientation directly (every g_t covers v_t) |
| 5.7 other cell at v_k | confirmed (muddled) | simplified: that cell is vanishing |
| 5.8 onepath false clause | confirmed (clause unused) | replaced by "b_{z-bar} is covered; z-bar must be protected in the other graph" |
| 5.9 nocross free cycle | confirmed | toggling argument moved before the case split (both papers) |
| 5.10 jcell siblings on owner cycles | confirmed | the two cases (length >= 3 via cycles(b); 2-cycle via G1) stated |
| 5.11 G1 mixed case | confirmed | impossibility of the mixed case added |
| 5.12 assembly for several rank-2 groups | confirmed (gap) | recorded as an explicit gap in both papers; Lemma F status changed (see below) |
| 5.13 H_c vs H_c' | confirmed | convention fixed: H_c, H_b typed groups only |
| killer (a),(c), G4, cycles small omissions | confirmed | sentences added |
| 6.1 "bounds independence numbers from below" | confirmed (direction) | rewritten: Q >= nu_ind of the support, Q <= slice rank, geometric rank |
| 6.2 analytic rank | confirmed (needs a precise form) | dropped |
| 6.3 ChenYe uncited | confirmed | cited in the introduction |
| 6.4 AVZ location | confirmed | fixed in round 875: Section 1.4.1 of arXiv:1905.03148 |

No issue was disputed.

## Status change

Lemma F (R172, paper Theorem thm:lemmaF): from "proof complete as written, PENDING AUDIT" to "proof outline complete
except one written gap (G873), PENDING AUDIT". Gap G873: a lemma stating that for every rank-2 group the rules that
apply to it (one-sidedness, cross contact, killer, Lemma B-G4, owner cycles) select the same cell and induce compatible
requirements on typed walks. Evidence: three combinations checked by hand in the review; reviewer's SAT search finds no
reduced pattern on tight connected two-cell-group supports without a perfect induced matching (d = 3: 512 tight supports,
d = 4: 96,960, exhaustive; d = 5: 66,728 tight in a 300,000 sample); earlier full-restriction checks R160, R173 (d <= 6).
Consequence: Theorem thm:condK of the short paper is now stated as conditional on Lemma F and Lemma K.

## Round 874: response to proofs/REVIEW_MMN_AGENT.md (Theorem thm:mmn)

| Issue | Verdict | Action |
|---|---|---|
| Steps 1, 2, 4 and the induced matching | checked by the reviewer, no issue | none |
| Step 3 citation: Dieudonne equality case over every field | confirmed (citation gap, statement true) | cite Dieudonne Theoreme 1 and arXiv:2409.19631 Theorem 1.1 (affine exception only for n = |F| = 2); unused bibitem dSP removed |
| Step 2 does not need Dieudonne (Step 1 gives det|_V nonzero) | confirmed (remark) | kept as is (harmless) |
| Border subrank 7 asserted without citation | confirmed | Strassen (lower) and KMZ (upper) cited in the theorem |

Reviewer's computations (scripts in experiments/s22/review873_mmn/): no restriction of <3,3,3> to <7> over F_2 (exhaustive over the 17 orbits); singular 6-dimensional subspaces of M_3(F_2): 14, all with a common kernel or left-kernel vector. R211/R212 unchanged.

## Round 874: G873
Closed in writing by Lemma B-cons (R214); independent review launched (proofs/REVIEW_CONS_AGENT.md).

## Round 881: response to proofs/REVIEW_CONS_AGENT.md (Lemma B-cons)

| Claim / issue | Verdict | Action |
|---|---|---|
| (a), one-sided, cross contact, nocross, no-j-cell groups, killer exclusivities | checked by the reviewer, no issue | none |
| typo O in the G4 exclusivity | confirmed | fixed (o / q) |
| uniqueness of exceptional walks: citation incomplete at values containing j_p | confirmed | segment lemma and many-rank-2 paragraph cited |
| killer pick w-bar vs a sibling's j-cell at the same value (example at d = 4 in the review) | confirmed (gap, fixable; rule still completable) | new Lemma B-killsib: (b) either cell of o is harmless on the killer route, (c) o avoids x_q under cross contact, else onepath protects x_q's other value |
| at most one killer per typed owner | confirmed (missing fact) | Lemma B-killsib(a) |
| Distinct values / No surrounded cell paragraphs omit killer picks | confirmed | both paragraphs now cite Lemma B-killsib |

Reviewer's test (rule.py, copied to experiments/s22/review874_cons/): 0 rule failures at d = 2, 3 exhaustive (473,792 patterns at d = 3, 96 killer patterns), d = 4 shard 1 of 2 (18,004,608 patterns, cap 20,000 on 536 supports), d = 5 sample; sensitivity check: killer rule off gives exactly the 96 killer failures at d = 3.

## Round 883: response to proofs/REVIEW_KILLSIB_AGENT.md (Lemma B-killsib)

| Claim | Verdict | Action |
|---|---|---|
| (a) no sibling has a killer | checked, no issue | none |
| (b) either cell of o harmless | checked, no issue | none |
| (c) cross-contact case: second sibling q2 at o's other cell not mentioned | confirmed (fixable) | sentence added (protected as in B-cross; its j-cell is not at the value of w-bar) |
| (c) no-cross case: "is a path" and "not one-sided" reasons | confirmed (fixable) | toggling argument of B-nocross cited; reason: o free and not of that graph's type; walk not exceptional |
| (d) wrong reason (sharing with o is o's edge, not cross contact) | confirmed | reason replaced by B-killer(c): o's values on its graph are those of w and x_r |
| optional: B-cross "orient it away" false when c_x = c_{w-bar} | confirmed | pointer to B-killsib(c) added |

Reviewer's test (experiments/s22/review881_killsib/): 0 rule failures (d = 3 uncapped 473,792 patterns; d = 4 full shards capped, 5,137,224 patterns; d = 4 and d = 5 samples); sensitivity: the opposite choice of o fails in every cross case (14/14, 8/8, 2/2). No claim false: G873 closed, reviewed.

## Round 892: response to proofs/REVIEW_R215_AGENT.md
| Issue | Verdict | Action |
|---|---|---|
| connected group acting on a finite set: continuity not justified | confirmed (fixable) | superseded: the paper now uses the reviewer's short slice-rank proof |
| corollary equivalent to the claim; known and weaker than KMZ Thm 6.1 | confirmed | paper remark rewritten (short proof, KMZ Thm 6.1 cited as stronger); registry and README updated |
| our note 'no rectangular formula found' | confirmed wrong | corrected in MMN_N4_CLAUDE.md |
Reviewer scripts copied to experiments/s22/review889_r215/.

## Round 893: response to proofs/REVIEW_SUBRANK_FULL2_AGENT.md (full referee pass, recommendation: major revision)

Main text and Appendix A: no error found (re-derived by the referee). Appendix B: no false step found, but not yet a
certifiable proof (undefined notions, rule stated twice and late, forward references, the unstated 'toggling argument',
several asserted steps).

| Issue | Verdict | Action |
|---|---|---|
| drafting/audit language (lines 8, 12, 109, 154) | confirmed | removed (round 893) |
| Lemma F status inconsistent across abstract, line 109, Theorem 10, line 154 | confirmed | unified: 'proof over every field (Appendix B)' (round 893) |
| abstract claims 'exhaustive pattern-level checks for d <= 4' not in the body | confirmed | removed from the abstract |
| BCLNWZ called 'weaker' without saying it reproves ceil(3n^2/4) | confirmed | reworded |
| HSS: small-k constants are in the ECCC version | confirmed | attribution split |
| border subrank defined over algebraically closed fields, Theorem 7 says 'every field' | confirmed | 'over the algebraic closure' added |
| Dieudonne year 1948 vs 1949 | open | Arch. Math. 1 is dated 1948/49; to check |
| Appendix B structure (definitions, rule, toggling lemma, asserted steps) | confirmed (major) | planned restructure, rounds 894-897: B.0 definitions (owner, child, sibling, owner forest/cycle, leaf, structural killer, orientation, safe), the rule stated once at the start, a stated and proved toggling lemma (including cycles through other rank-2 groups), proofs for the interval claim of B-onepath, the status-change claim of the walk lemma, and the assembly paragraphs; lemmas in dependency order |
| line-94 threshold remark: make a proposition or delete | confirmed | to do with the restructure |
| missing references (Amanov-Yeliussizov 2107.08864; cap set, sunflower, barrier papers; Hillar-Lim) | confirmed | to add |
| novelty of Q(<2,2,2>) = 2 vs Strassen87 and BCS Ch. 15 | open | literature check pending (round 894) |
| ECCC TR25-131 (appeared for 'subrank NP-hard'; page blocked) | open, high priority | could not open (fetch needs the owner's approval); must be checked for overlap |
| SAT values n = 4, 5 reproducible | confirmed | scripts in experiments/s22 (r873_im_nnn.py, outputs); referee confirms 9 (n = 4) and >= 12 (n = 5) |
| notation clashes (r, p, q, d, D, V, k, S) | confirmed | notation pass continues |

## Round 900: response to proofs/REVIEW_TOGGLE_AGENT.md
All items confirmed; no dispute. Applied in both papers: the reviewer's Lemma B-toggle (cycle lemma, with proof), the
remark on forced groups, the new proof of B-nocross (statement no longer excludes 'both cycles'), the B-cross cycle
case, the B-killsib(c) path argument, the B-cons(b) clause. G898 closed. Out of scope and still open: cycles through
other rank-2 groups (many-rank-2 paragraph). Test outputs experiments/s22/r899_*.txt, script r899_cycledir.py.

## Round 905: proofs/REVIEW_MANYR2_AGENT.md (many-rank-2 lemma)
Read line by line: classification (a) via the support argument (distinct indices, (O), (D), seg lemma); (b0)-(b4);
(c) list of facts used. Accepted. Pasted as Lemma B-many after Lemma B-killsib in both papers (owner symbol q in the
partition paper; lem:B-rankone -> thm:rankone there); the 'Many rank-2 groups' paragraph now points to it; the (S1) step
added to Lemma B-killer(a). Correction accepted: walks through o to a child are exceptional walks, killer routes only
when the parent's cell also shares the other value.

## Response to proofs/REVIEW_APPB_FINAL_AGENT.md (round 908)
Verdict received: complete up to fixable gaps. All required changes applied to papers/subrank_complexity.tex (Appendix B):

| Item | Class | Action |
|---|---|---|
| R-1 dependency order | G | "Order of the arguments" rewritten with forward references (i)-(vi): B-many(a) dependencies, (P1)-(P5) as standing hypotheses discharged by B-many(b),(c), the walk lemma uses only the algebraic part of B-cross (with (R1) and B-cons(b)), the B-onepath / (b0) / B-killsib(c) chain is broken by the graph-not-of-o's-type case distinction. Stale sentence after B-cross replaced. |
| R-2 rule (R3) | G | (R3) now includes the protection requests for unpicked rank-2 cells; uniqueness by B-cons(c) and B-many(b4). |
| R-3 B-killer(a) | E+G | Statement rewritten (two sentences, (W3) cited); second half of "o is free" added ((S2) argument). |
| R-4 B-nocross | G | Path/path case: always leave uncovered the value in the graph not of o's type; (b0) excluded there. B-many(c) "(b3) gives (P1)-(P3)" now states the (b0) exception. |
| R-5(a) no j-cell / no i-cell | G | One-line case added at the end of B-jcell; B-cycles(b) proof covers partners outside the cycle. |
| R-5(b) vanishing cross contact | G | Remark added to B-cross statement. |
| R-6 | E | B-struct non-vanishing proved; B-onepath "interval" replaced by the two-case argument; B-rankone restated and proved at pattern level (FULL2 B-8); B-red wording (B-6) and the missing line (B-7); bad-partner index renamed l, walk-lemma support renamed Sigma; "protected" replaced by "safe"; "points toward" and "killer route" defined in B.0; "the rule below" and the stale B-cons(c) pointer fixed. |
| R-7 | E | B-cross forced-cycle case shortened (k = 0 by B-toggle). |

Fix-check: independent referee launched round 908, report to proofs/REVIEW_APPB_FIXCHECK_AGENT.md.

## Response to proofs/REVIEW_APPB_FIXCHECK_AGENT.md (round 908)
All R-1..R-7 fixes confirmed present and correct, no new gap. Exposition items applied: E1 (vanishing cross contact reworded as harmless contact, consistent with the definition in B-share(a)); E2 (B-jcell no-j-cell case cites (R1) instead of B-cons(a), covers p' = p, statement extended); E3 (remaining r' bad-partner indices renamed l'); E4 (order item (i) lists (D), (O), (S); item (ii) lists B-onepath-B-cross, with B-G4 using only (P2)). E5 (optional) left for item 17's final notation pass.

## Response to proofs/REVIEW_SUBRANK_FINAL_AGENT.md (round 917)
Verdict: minor fixes, then ready for arXiv. No error in Theorems det, TH, mm, mmn, r136, Cor hard, Prop W1, Thm condK; novelty check found no prior work on any of the main results.

| # | Class | Action |
|---|---|---|
| 1 | G (one phrase) | Threshold remark now starts "For n >= 3". |
| 2 | E (arXiv blocker) | Author line: owner's decision (left as is; flagged in the report to the owner). |
| 3 | E | Abstract: "every coordinate except one fixed (free) coordinate". |
| 4 | E | Abstract: N^{Omega(r)} with N the input size. |
| 5 | E | Section 3 retitled "Matrix multiplication tensors". |
| 6 | E | k^perp -> K^perp (display), diag(P,Q) -> diag(P,P'), coefficients p, q -> sigma, tau in Theorem mm. |
| 7 | E | Citations added: Tao (slice rank, cap set), Ellenberg-Gijswijt, Naslund-Sawin, Alman-Vassilevska Williams, Hillar-Lim, Cameron. |
| 8 | E | Cor hard: input as arrays; NP-complete over every fixed finite field; NP membership over infinite fields not claimed. |
| 9 | E | Border-subrank remark softened to what is shown. |
| 10 | E | Vague 'families' clause shortened. |
| 11 | E | Misplaced sentence after the polarised Segre paragraph removed. |
| 12 | E | "(we conjecture that it does)". |
| 13 | E | Quotes fixed. |
| 14 | E (optional) | Not done (order paragraph kept; checked non-circular by the referee). |
| 15 | E | Repository URL: owner's decision (with item 2). |
Recompiled: 23 pages, 0 LaTeX errors, 0 undefined references or citations.

## Response to proofs/REVIEW_R218_AGENT.md (round 926)
Verdict: correct with small presentation gaps, no mathematical error (reviewer's exhaustive colouring check: 27,312 instances, none cyclic).
| Item | Action |
|---|---|
| C1 | Correspondence (b,c)-graph cycles = colour-{2,3} cycles of the cell graph stated, with leaves and linearity. |
| C2 | 'First interior edge', 3-edge segments and k_x = 1 spelled out. |
| C3 | Forest argument completed (a_1 both directions, a_3, walks entering attachments). |
| C4 | Dependence on Lemma F stated. |
| C5 | Colouring-independence of Lemma A2 and of the nu_ind proof stated. |
| C6 | Unarchived variant count dropped; reviewer's archived check cited (experiments/s22/review925_r218/). |
| C7 | Monomial-minor statement marked as a remark not used by R218. |
R218 added to papers/subrank_complexity.tex as Proposition prop:acyclic after Theorem condK (23 pages, 0 errors).
