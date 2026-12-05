# Referee report (agent 3): "On the complexity of tensor subrank"

- **File:** papers/subrank_complexity.tex (626 lines).
  - A scratch copy (/home/claude/scratch/ref3) compiles with pdflatex to 24 pages.
  - There are 0 errors and 0 undefined references or citations.
  - There is 1 overfull hbox (5.9pt, Appendix B, paragraph "Distinct values", source line 576).
  - Every bibitem is cited.
- **Scope:**
  1. The new subsection 5.1 (sec:barriers, source lines 136-154), in depth.
  2. The whole paper, for arXiv readiness.
- **Earlier reports read:** REVIEW_SUBRANK_PAPER_AGENT, _FULL2_AGENT, _FINAL_AGENT, _RESPONSE_CLAUDE, REVIEW_R228_AGENT. I did not re-derive Appendix B, which was reviewed in depth earlier. I re-checked the main text against the earlier verdicts and found nothing new there.
- **Severity:**
  - **G** = gap or error (including inaccurate claims).
  - **E** = exposition.
  - **B** = arXiv blocker.
- **Scripts:** /home/claude/scratch/ref3 (zphi.py, fc.py, fc_run.py). They are not committed, and no repository file other than this report was edited.

## 0. Verdict

**Mathematically sound; not yet postable.**

- I found no false theorem.
- Subsection 5.1 is correct in substance, but it overstates in two places:
  - The "closed bounds" barrier does not apply to the instances Z(φ) (G1).
  - One computational claim was not supported by archived data. I have now verified it, but it needs to be stated precisely (G2).
- There are three arXiv blockers:
  - B1: the author line.
  - B2: substantive claims rest on two unpublished companion papers that are cited as archive paths.
  - B3: the computations are referenced through an unnamed repository with internal script names.
- Everything else is exposition or bibliography.
- After B1-B3 and G1-G2, the paper is ready.

## 1. Subsection 5.1 (sec:barriers): checks

| # | Claim (location) | How checked | Verdict |
|---|---|---|---|
| 1 | Closed bounds: any bound that also bounds border subrank is >= 3 on supp<2,2,2>, so it cannot prove Q = ν_ind on all tight degree-two supports (l.139) | supp<2,2,2> has degree two, is tight (u_1(ij)=x_i-y_j etc.) and has two cells per group. T_Z = <2,2,2> since all coefficients are 1. Its border subrank is 3: Strassen's degeneration has integer coefficients, so it works over every field. Geometric rank, support functionals and quantum functionals are monotone under degeneration and normalised. | Correct as stated, but see G1 (scope) and E1 (duplicate of l.133) |
| 2 | Prop. cert (l.142-147) | Fix a polynomial-time verifier V whose acceptance implies Q(T_φ) <= t_φ - 1, hence φ unsatisfiable. If unsatisfiable φ always have short accepted witnesses, then UNSAT ∈ NP, so coNP ⊆ NP, so NP = coNP. | Correct; precision issues E2 |
| 3 | Citation of Even-Selman-Yacobi for "standard observation ... under Karp reductions" | Read ESY (Inform. and Control 61(2) (1984) 159-173). ESY define NP-hardness of promise problems via **Turing** reductions. They conjecture that no NP-hard promise problem in NPP ∩ coNPP has its yes-set in NP. Their Theorem 4 exhibits a promise problem in NPP ∩ coNPP that **is** NP-hard under Turing reductions. ESY do not state the Karp-reduction observation; it is folklore. | Bibliographic data correct; attribution should be reworded (E3) |
| 4 | Consequences after Prop. cert: slice rank / slice covers exceed t-1 on some unsatisfiable instances; no class on which ν_ind = slice cover number and is NP-hard (l.148) | Slice covers are field-free, short and checkable, so that part follows. A slice decomposition is a short witness only over a fixed finite field (or another field with polynomial-size, checkable coefficients). Over ℂ or Q the deduction does not go through as written. "Slice cover number" is not defined in the paper. | Correct for slice covers and finite fields (E2) |
| 5 | Characteristic 2: Q and border subrank are <= the matching number of the support; this is exact on graph tensors; on Z(φ) this bound and hq are >= t (l.150) | I re-derived Lemma CB of term_rank_char2.tex. In the first-factor involution, the product is preserved because rows i, i' read the same slice; the sign is (-1)^{d-1}; per = det in char 2. I re-derived Prop. limit there: the box of the even-position cells S contains only S and clause cells; a clause cell in a transversal leaves its attachment's two cycle-edge values uncovered; so S is the unique transversal and Det = ∏ T_s ≠ 0. Own SAT check on the 26-cell instance: the matching number of the support is 13 >= t = 12. | Correct |
| 6 | Graph tensors: ν(G) <= Q(T_G); equality in char 2; reduction to graphs whose components are all factor-critical (l.152) | Slice step proved independently: if <q> = B' + C' with C' = a⊗M (slice rank 1, factor 1), pick i_0 with a_{i_0} ≠ 0, set P = I - a e_{i_0}^*/a_{i_0} on factor 1 (P a = 0, P e_i = e_i for i ≠ i_0), and delete coordinate i_0 in factors 2, 3. This gives <q-1> <= B'. The remainder is T_{G-v} up to zero slices. For the Gallai step, a maximum matching of G restricts to maximum matchings of the components, and K_1 counts as factor-critical. Agrees with REVIEW_R228_AGENT. | Correct; one-sentence justification missing (E4) |
| 7 | "Exact computation over F_3 confirms Q = ν on ... factor-critical graphs with at most 5 vertices, and the prism, where Q = 3" (l.152) | The archive (experiments/s24/r966_f3.txt, r963 'prism-v0') covers only 4 random instances with one colouring each (n = 3; n = 5 with 5, 6, 7 edges) plus prism-v0. There are 7 connected 3-colourable factor-critical graphs on 3 or 5 vertices (edge counts 3, 5, 6, 6, 7, 7, 8). I ran r963_gfp.py's model (fc_run.py) on **all** of them, with **all** proper 3-colourings up to colour permutation (15 tensors). Q >= ν+1 is UNSAT over F_3 in every case, in at most 6.4 s each. The prism value Q = 3 reproduces the R228 review. | Claim true, but it was not supported by archived data when written (G2) |
| 8 | Multiset clauses work "verbatim" (l.154) | Checked by hand. Positions 4j / 4j+1 are pairwise at distance >= 3, including wrap-around and k_x = 1. So: the six edges of a clause in Lemma A2 are distinct; no cycle edge meets two attachments (dependent edges are well defined and right-hand-side edges are free); a private label next to g_1 has its other edge outside the five right-hand-side edges (no vertex is adjacent to two attachments); the run counting (⌈g/3⌉ attachments) and 3m_S <= Σ 2d_x count distinct attachments. Computer check (zphi.py, own construction with random valid colourings): 300 random multiset formulas (1-3 variables, 1-4 clauses, tautological clauses included). In all of them ν_ind >= t iff satisfiable and ν_ind <= t; every 10th was also checked for tightness (generic nullspace labelling injective). 0 failures. | Correct |
| 9 | (x∨x∨x)∧(x̄∨x̄∨x̄): 26 cells, t = 12, ν_ind = 11; smallest unsatisfiable instance (l.154) | SAT (zphi.py, three colourings): 26 cells, degree two, linear, tight, ν_ind = 11 (12 is UNSAT). The cell count is 13m for m clauses, and an unsatisfiable formula with 3-literal clauses needs m >= 2, so 26 is minimal. | Correct |
| 10 | Opening sentence: "Theorem 11 needs Q(T_{Z(φ)}) <= t(φ)-1 ... Three facts restrict ..." (l.137) | Theorem condK is conditional on Lemma K. What NP-hardness through this reduction needs is the bound on unsatisfiable Z(φ). The subsection lists five paragraphs, not three, and the last two (graph tensors, small instances) are not restrictions. | E5 |

## 2. Issues

### G (gaps / inaccurate claims)

**G1 (l.137-139, also l.133).** The closed-bounds barrier is stated as a restriction on proving Q(T_{Z(φ)}) <= t-1, but it does not show that.
- supp<2,2,2> is not of the form Z(φ). Every Z(φ) has private values in all non-attachment cycle cells; supp<2,2,2> has none.
- So the barrier only rules out closed bounds as a proof of the **general** conjecture (or of Lemma K / Lemma F as stated for all tight degree-two supports). It says nothing about a closed bound on the reduction instances.

Change: reword to

> "Any upper bound that also bounds border subrank ... is at least 3 on the support of <2,2,2>, so it cannot prove Q = ν_ind on all tight supports of degree two, nor Lemma K in the generality of Theorem condK; it is not excluded that such a bound is at most t(φ)-1 on the instances Z(φ)."

Also merge with the remark at l.133, which says the same thing (see E1).

**G2 (l.152).** "Exact computation over F_3 confirms Q = ν on the small instances tested (factor-critical graphs with at most 5 vertices ...)" asserts complete coverage, but the archived run (r966_f3.txt) tested 4 random graphs with one colouring each. My run (Section 1, item 7) shows that the claim is true for all connected 3-colourable factor-critical graphs with at most 5 vertices and all their proper 3-colourings. Change:
- State it precisely: "for every connected 3-colourable factor-critical graph with at most 5 vertices and every proper 3-colouring (15 tensors), and for the prism C_3 × K_2 (Q = 3)".
- Note that T_G depends on the colouring.
- Archive the script and output (fc_run.py is reproduced in Section 4 below) and list them in Appendix C (see B3).

### B (arXiv blockers)

**B1 (l.8).** The author line "math-research archive" is not an author. Give the real author name(s) and affiliation. This is unchanged since the FINAL review, where it was deferred to the owner.

**B2 (bib PRH, TR2; l.150, l.152).** Two companion papers are cited as "companion paper (math-research archive, papers/....pdf), 2026", without authors or identifiers.
- Subsection 5.1 uses them substantively: TR2 for the characteristic-2 bound, its exactness on graph tensors and the "Limitations" statement; PRH for the definition of T_G.
- "[25, Section on inapproximability]" and "[26, Section 'Limitations']" are not resolvable for an outside reader.
- Change, either of:
  - (a) post TR2 (and PRH) first, or simultaneously, and cite them by arXiv identifier and section number;
  - (b) make 5.1 self-contained. Define T_G inline (one sentence; it is already half-defined). State the characteristic-2 bound as a cited result with its arXiv identifier. Or drop the paragraph "Matchings in characteristic two" and the char-2 clause of "Graph tensors" until TR2 is public.

**B3 (Appendix C, l.585-591; also l.152, l.154).** Appendix C refers to "the accompanying repository, directory experiments/s22/" and to internal script names (r722_sat.py, r737_drive.py, review*). It gives no URL, commit or archive DOI.
- The new computations of 5.1 are not listed at all: the F_3 graph-tensor runs (experiments/s24/r963_gfp.py, r966_fc.py) and the 26-cell check (experiments/s23/r958_pq.py).
- Change: give a public URL with a fixed commit, or a Zenodo DOI. Add the s23/s24 scripts with one line each. Replace "review*" with the actual directory names.

### E (exposition, accuracy of wording, bibliography)

**E1 (l.133 vs l.139).** The border-subrank remark at the end of Section 5 and the "Closed bounds" paragraph state the same fact twice. Keep one; the corrected wording of G1 is best placed in 5.1.

**E2 (Prop. cert and l.148).**
- Make the witness notion precise: "a polynomial-time verifier V and a polynomial p such that V(φ,w) accepts only if Q(T_φ) <= t_φ - 1, and for every unsatisfiable φ some w with |w| <= p(|φ|) is accepted". Soundness on satisfiable inputs is exactly what is used.
- In l.148, say "slice rank over a fixed finite field" (over ℂ or Q a slice decomposition is not known to have a short checkable encoding).
- Define "slice cover number": the least number of slices (sets {c : c_f = a}) covering the support.
- Add "under polynomial-time many-one (Karp) reductions" to the last clause. For promise classes this is essential, see E3.
- Consider calling Prop. cert an "Observation". It is a two-line folklore fact, and a "Proposition" label overstates it.

**E3 (l.146, ESY).** ESY introduced promise problems and studied NP-hardness under Turing reductions. Their Theorem 4 shows that a promise problem in NPP ∩ coNPP **can** be NP-hard under Turing reductions, and they conjecture the statement for yes-sets in NP. Suggested text:

> "This is the folklore fact that a promise problem whose yes- and no-instances both have NP witnesses is not NP-hard under Karp reductions unless NP = coNP; promise problems were introduced by Even, Selman and Yacobi [ESY], who show that the analogous statement fails for Turing reductions."

Optionally cite O. Goldreich, "On promise problems: a survey", in: Theoretical Computer Science, Essays in Memory of Shimon Even, LNCS 3895, Springer, 2006 (I could not open the publisher page to confirm the page range, so verify it).

**E4 (l.152).** "lowers ... Q by at most one (the slice has slice rank one)" uses a fact the paper does not state, namely <q> = B' + C' with sr(C') <= 1 implies <q-1> <= B'. Add the one-line proof: project factor f with P = I - a e_{i_0}^*/a_{i_0}, where C' = a ⊗ M in factor f and a_{i_0} ≠ 0, and delete coordinate i_0 in the other two factors. Also:
- Cite Gallai's lemma (T. Gallai, Neuer Beweis eines Tutte'schen Satzes, Magyar Tud. Akad. Mat. Kutató Int. Közl. 8 (1963) 135-139; or the Gallai-Edmonds chapter of Lovász-Plummer, Matching Theory; check the exact theorem number before citing).
- Say that isolated vertices count as factor-critical (K_1).
- Say that the reduced graph still has disjoint unions, so additivity over direct sums remains part of the question.

**E5 (l.136-137, structure and title).**
- Rephrase the opening: "NP-hardness through Theorem 8 requires Q(T_{Z(φ)}) <= t(φ)-1 for unsatisfiable φ (Theorem 11 would give this from Lemma K)."
- Replace "Three facts restrict how such an upper bound can be proved" with a sentence that matches the five paragraphs. For example: "two observations restrict the methods (closed bounds, short certificates); the next two record what is known for related bounds and tensors; the last gives the smallest instance."
- The title "What an upper bound ... must look like" overclaims. Suggest "Limits of upper-bound techniques".
- Say in one sentence why graph tensors are relevant here. They are the simplest family where Q versus the matching bound is open when 2 is invertible; they are not instances of Z(φ). Alternatively, move that paragraph to an open-problems remark.

**E6 (l.150).** The paper defines border subrank only over algebraically closed fields (l.19). TR2 uses ε-degenerations over F[ε]. Write "(and the border subrank over the algebraic closure)", or add one sentence on the F[ε] definition.

**E7 (abstract, l.13; introduction l.17).** Subsection 5.1 is not mentioned anywhere outside itself. Add one clause to item (4) of the abstract or one sentence to the introduction (for example, "we show that closed bounds and short certificates cannot prove the missing upper bound, and give the smallest open instance (26 cells)").
- The abstract also refers to "Appendix B" and uses the archive nicknames "Lemma K", "Lemma F". On arXiv, prefer descriptive names (for example "a group-deletion lemma (Lemma K)") and drop the appendix pointer from the abstract.

**E8 (Theorem 10 heading "Lemma F"; Theorem condK "Lemma K").** A theorem titled "Lemma F" reads oddly to outside readers. Rename it (for example "Theorem 10 (full subrank forces a perfect induced matching)") and keep "Lemma F" only as an informal tag, or drop it.

**E9 (typesetting).**
- Fix the overfull hbox at l.576 (rewording or \linebreak).
- Load hyperref (cross-references in Appendix B are dense; links help the reader).
- Optionally add a \tableofcontents for the 24 pages.

**E10 (bibliography).** Data verified against publisher, dblp, CWI or arXiv pages:

| Key | Current | Verified / required change |
|---|---|---|
| ESY | Inform. and Control 61 (1984) 159-173 | Correct (issue 2). |
| AW | FOCS 2018, 580-591 | Correct (DOI 10.1109/FOCS.2018.00061). |
| Cameron | DAM 24 (1989) 97-102 | Correct (24(1-3)). |
| BILPS | arXiv:1911.02534 with title "Variety membership testing, ..." | The arXiv entry (authors and title) is correct. Add the published version: "On the orbit closure containment problem and slice rank of tensors", Proc. SODA **2022**, 2565-2584, DOI 10.1137/1.9781611976465.152. This is where slice-rank NP-hardness appears under that title. Note: TR2 cites the SODA paper as "2021", which is wrong (2022). |
| KMZ | Discrete Analysis 2023:1 | Correct (DOI 10.19086/da.73322). |
| DMZ | J. London Math. Soc. (2024) | Add "(2) 110 (2024), no. 2, e12963". |
| AVZ | Electron. J. Combin. 27(3) (2020) | Add the article number P3.12. |
| CGZgap | arXiv:2212.01668 | Published: SIAM J. Appl. Algebra Geom. 7(4) (2023), DOI 10.1137/22M1543276. |
| GZ | arXiv:2307.06115 | Published: Linear Algebra Appl. 722 (2025) 1-11, DOI 10.1016/j.laa.2025.04.027. |
| BCLNWZ | arXiv:2503.22633 | Published: Proc. STOC 2025, 756-765, DOI 10.1145/3717823.3718221. |
| AY | LAA 656 (2023) 224-246 | Consistent (published online Nov 2022, DOI 10.1016/j.laa.2022.09.027). |
| ChenYe | arXiv:2506.16132 (2025) | Correct (title and authors). |
| CC | TCS 354(3) (2006) 320-338 | Consistent (DOI 10.1016/j.tcs.2005.11.029). |
| Others (Hastad, HL, EG, NS, Strassen87, Karp, HSS, HSSeccc, CFKLMPPS, Tao, Dieudonne, dSP24) | | Verified in earlier reports; no change. The Dieudonné year (1948/49) is still to be fixed by the owner. |
| PRH, TR2 | archive paths | B2. |

## 3. Novelty and literature (Subsection 5.1)

- **Prop. cert:** folklore; it should be presented as such (E2, E3).
- **Characteristic-2 matching bound:** TR2 is the source. My search ("subrank", "term rank", "first hyperdeterminant", characteristic 2) found only Amanov-Yeliussizov and Glynn, both already discussed in TR2.
- **Hardness of subrank:** a fresh search (December 2026) found no paper on the NP-hardness of subrank. arXiv:2604.17061 concerns hyperdeterminant vanishing and ∃ℝ-completeness, with no overlap. ECCC TR25-131 (geometric hyperdeterminant) was already cleared in round 894.

## 4. Reproduction

- **zphi.py.** It builds Z(φ) from scratch: positions 4j/4j+1, a random proper colouring satisfying Lemma A1's constraints, private values. It checks degree two and linearity, tightness (a generic rational point of the label nullspace is injective in each coordinate), ν_ind by SAT (pysat, Glucose4, sequential-counter cardinality), and the matching number. Output:
  - 26-cell: t = 12, tight, ν_ind = 11, matching number 13 (three colourings).
  - 300 random multiset formulas: 0 failures.
- **fc_run.py.** It enumerates the connected 3-colourable factor-critical graphs on 3 and 5 vertices (networkx atlas) and their proper 3-colourings up to colour permutation, and runs the SAT model of experiments/s24/r963_gfp.py over F_3 with q = ν+1. All 15 instances are UNSAT, the largest taking 6.4 s (the wheel W_4, 8 edges).

## 5. Summary

| Item | Status |
|---|---|
| Closed-bounds barrier | Correct for the general conjecture; does not apply to Z(φ) (G1) |
| Prop. cert | Correct; folklore; ESY attribution and witness notion need precise wording (E2, E3) |
| Char-2 matchings (TR2) | Correct (Lemma CB and Prop. limit re-derived); TR2 unpublished (B2) |
| Graph tensors, factor-critical reduction | Correct; slice step needs one sentence (E4); computational claim now verified but must be stated precisely and archived (G2) |
| Multiset construction and 26-cell instance | Correct (by hand and by computer) |
| Rest of the paper | No new mathematical issue beyond earlier reports |
| arXiv blockers | B1 author, B2 companion papers, B3 repository |
