# Item 17: submission packaging of papers/subrank_complexity.tex

Started round 909. Budget rounds 909-918. Target: an arXiv-ready PDF plus source.

| Step | Status |
|---|---|
| 1. Computations appendix (scripts, solvers, what is and is not used in proofs) | done round 909 (Appendix C) |
| 2. Author block, affiliation, MSC 2020 (15A69, 68Q17, 05C70), keywords | author block left as "math-research archive": owner's decision |
| 3. Abstract: check every claim against the body (FULL2 B-10 style) | done round 910: n^2-n bound marked new only for n = 3, Q(<3,3,3>) parenthetical fixed, 'one exact value' corrected, hardness factors attributed, Lemma K sentence softened |
| 4. Notation pass over the whole paper (FULL2 B-9 list; fix-check E5: B-G1 wording, B-cycles(c) outside partners) | done round 912: appendix (910) and main text (kernel matrix k -> K in Theorem mm, subspace V -> U and l_k -> l_s in Theorem mmn); remaining overloads (q as target rank and sibling, r as threshold and colour, D in different sections) are section-local and kept |
| 5. Literature pass: re-search subrank complexity, matrix multiplication subrank, induced matchings (2025-2026) and update Section 1 | done round 913: no overlap found (LITERATURE.md); Section 1 unchanged |
| 6. Final independent referee pass on the whole paper (main text + appendices) | done round 917: verdict minor fixes then ready; all fixes applied except author line and repository URL (owner's decision) |
| 3b. Remark K-O1 (border subrank of <2,2,2> breaks closed relaxations) added to the order-3 section | done round 912 |
| 7. arXiv build check: single .tex, no external files, pdflatex twice clean, no \today in the final version | done round 915: single file, date fixed, wide display split, emergencystretch; a LaTeX error from the round-908 edit script (corrupted '\X' in B-many(b2)) found and fixed; 0 errors, 1 overfull box of 5.9pt left |

Lemma K thread (every third round, next 911): see RESEARCH_PROTOCOL item 17.
