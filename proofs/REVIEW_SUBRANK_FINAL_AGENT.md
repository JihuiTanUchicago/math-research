# Referee report (final pre-arXiv check): "On the complexity of tensor subrank"

- **File:** papers/subrank_complexity.tex (587 lines, HEAD fadb4d7). A scratch copy compiles with pdflatex to 22 pages, with no undefined references.
- **Scope:**
  - The main text (Sections 1-4) and Appendix A were re-derived by hand.
  - Appendix C was checked against the repository.
  - Appendix B was spot-checked: B-diag, B-red, B-struct, B-share, B-prop, B-seg, B-rankone. I also confirmed that the open items of REVIEW_APPB_FIXCHECK_AGENT.md were addressed (for example, the vanishing-cell remark in B-cross now reads "such contact is ignored", and the order paragraph says "(D), (O), (S)").
  - Earlier reports were read only to avoid duplication. All judgements below are my own.
- **Scripts:** in /tmp/refF (not committed). No existing file was edited.
- **Severity:** **G** = gap or error; **E** = exposition or presentation.

## 0. Verdict: **minor fixes, then ready for arXiv**

- **Every main-text result is correct as stated.** I found no error in Theorems det, TH, mm, mmn, r136 (Appendix A), condK, Corollary hard, Proposition W1, or the border-subrank remark.
- **All approximation factors match their sources.**
- **One real (small) error:** the "threshold r = n^2 - n" remark after Theorem mmn is false for n = 2 unless restricted to n >= 3 (item 1).
- **One arXiv blocker:** the author line ("math-research archive") is not an author.
- **Everything else is exposition.**

## 1. Checked claims

| # | Claim | Location | Checked how | Verdict |
|---|---|---|---|---|
| 1 | Q(T) <= m(T) via Cayley's first hyperdeterminant; same for border subrank | Thm det, l.22-29 | Re-derived the expansion. Det((A_1⊗...⊗A_k⊗C)T) = Σ Π_f det(A_f[:,a^1_f..a^q_f]) Π_i C[i,e^i] T_{a^i,e^i}, by Leibniz in each non-free factor. Det(<q>) = 1 (only identity permutations survive). The border version holds because Det is a polynomial vanishing on all restrictions. | Correct |
| 2 | Q(T_H) = ν(H) | Thm TH | m(T_H) = ν(H): the free index is private, and in a k-partite hypergraph two edges are disjoint iff they differ in each part. The lower-bound maps are well defined on a matching, and the entry formula checks out. | Correct |
| 3 | NP-hard at order 4, NP-complete over each fixed finite field | Cor hard | The reduction from k-DM preserves the value and is polynomial; at fixed order the dense encoding is polynomial. A restriction is a certificate over F_q. | Correct |
| 4 | Factors 95/94 (order 4), 48/47 (order 5), 30/29 (order 6), 23/22 (order 7), Ω(k/ln k) | Cor hard | Checked against the sources. CC (ECCC TR03-026): 3-DM 95/94, 4-DM 48/47. HSS (ECCC TR03-020): 4-DM 54/53, 5-DM 30/29, 6-DM 23/22, and O(k/ln k). The order k+1 corresponds to k-DM. | Correct (54/53 for 4-DM is correctly superseded by CC's 48/47) |
| 5 | Z/2 group algebra: subrank 2, but no two support cells are distinct in all coordinates | Remark after Cor | The support is a Latin square of order 2: every pair shares a row, column or symbol. F[Z/2] ≅ F×F in characteristic ≠ 2. | Correct |
| 6 | Order 3: m(T) is a bipartite matching number | same Remark | Immediate from the definition. | Correct |
| 7 | W[1]-hardness and ETH bound (no f(r)N^{o(r)}) | Prop W1 | Legs l of v and w agree iff {v,w} = e_l (all cases checked), so m(T_G) = α(G). On an independent set at most one endpoint of e_l uses value 0, so the maps are well defined. N = O(nm) = poly(n), so N^{o(r)} = n^{o(r)}. | Correct |
| 8 | Over fixed F_q and fixed r, Q(T) >= r is decidable in n^{O(qr^3)} at order 3 | l.54 | The indicator Π(1-(E-δ)^{q-1}) has degree 3(q-1)r^3. In the polynomial reduced mod x^q - x, nonvanishing as a function is equivalent to being a nonzero polynomial. The monomial count is (rn)^{O(qr^3)}. | Correct (notation clash: q, item 6) |
| 9 | Σ_{uv∈E} e_u⊗e_v⊗e_u has subrank equal to the rank of the biadjacency matrix | l.54 | T = Σ_u e_u⊗w_u⊗e_u. Upper bound: the rank of the second flattening. Lower bound: pick independent rows w_u and map them to e_i. | Correct |
| 10 | <2,2,2> agrees with the tensor of M(x,z) up to permutations of the first and third factors | Sec 3, l.58 | Index check: (G,r,s) = (j,i,k). | Correct |
| 11 | Border subrank of <2,2,2> is 3 | l.58 | Strassen's lower bound ⌈3n²/4⌉; KMZ Thm 6.1 gives the upper bound. | Correct |
| 12 | Q(<2,2,2>) = 2 over every field | Thm mm | Re-derived every step. β is onto with 1-dimensional kernel. R(Φ) = X^T diag(Φ,Φ) Z. Normalisation by GL_2×GL_2 reduces to K ∈ {I, E_11}. Block lemma via Cauchy-Binet. Irreducibility of a²+bc over every field (all coefficient cases checked, including characteristic 2). In the E_11 case, the rank-one argument for R(E_22) gives a contradiction via R(E_21) or R(E_12). | Correct |
| 13 | Polarised Segre tensor has subrank 2 | l.96 | Re-derived R(E_12), R(E_21), R(E_22) for AΦC^T + BΦ^TD^T, and the (3,3)-entry contradiction. | Correct |
| 14 | Q(<n,n,n>) <= n²-n for n >= 3 | Thm mmn, Steps 1-4 | Step 1: a block minor is nonzero only if s_G = r_G = c_G, and Σ s_G > n(n-1) forces some s_G = n. Step 2: Dieudonné. Step 3: dimensions of the intersections: {Φu=0}∩{Φu'=0} has n²-2n, {Φu=0}∩{w^TΦ=0} has (n-1)², and two hyperplanes of U meet in n²-n-1 > (n-1)² iff n > 2. Step 4: adj of a rank-(n-1) matrix is λuv^T, so v^TAu = 0 for all v. | Correct |
| 15 | Q(<3,3,3>) >= 6 from the six listed cells | Thm mmn | SAT check (/tmp/refF/im.py): the six cells are pairwise distinct and no other cell lies in S1×S2×S3. The induced matching number of the support of <3,3,3> is exactly 6 (7 is UNSAT). | Correct |
| 16 | Border subrank of <3,3,3> is 7 | Thm mmn | Strassen's lower bound; KMZ Thm 6.1 upper bound. | Correct |
| 17 | Induced matching numbers 9 and 12 for the supports of <4,4,4> and <5,5,5> | l.94 | Own SAT runs: ≥9 SAT, ≥10 UNSAT; ≥12 SAT, ≥13 UNSAT. | Correct |
| 18 | BCLNWZ: moment polytope separation gives n²-n+1, and the paper reproves ⌈3n²/4⌉ | l.94 | arXiv 2503.22633: "Q(M_n) <= n²-n+1, which is not optimal", and it reproves the optimal bound. | Correct |
| 19 | Threshold r = n²-n: U cannot consist of singular matrices | l.94 | Correct for n >= 3: (n-1)·rank Y ≠ 1. **False for n = 2**, where n-1 = 1 and the conclusion would contradict Q(<2,2,2>) = 2. The paragraph does not state n >= 3. | **G (minor)**, item 1 |
| 20 | KMZ Thm 6.1 gives Q(<n-1,n,n>) <= n(n-1) - ⌊(n-1)²/4⌋ | l.94 | KMZ Thm 6.1 for e <= h <= l: eh - ⌊(e+h-l)²/4⌋. The cited bound is for **border** subrank, which is stronger. | Correct |
| 21 | Tight supports are linear; Q(T_Z) >= ν_ind | Sec 4 | Injectivity of u_3. | Correct |
| 22 | ν_ind is NP-hard on tight supports of degree two | Thm r136, App A | Lemma A0 (linearity gives 3 distinct neighbours). Attachment spacing >= 3, including wrap-around and k_x = 1. Lemma A1 greedy colouring for d = 3 and d >= 4. Lemma A2: the dependent edges are well defined and the RHS edges are free; all label shapes checked; a private value next to a dependent edge has g ≠ h_1 (cycle length >= 4). Counting: Σ(g_i - 1) = 2d_x, and ⌈g/3⌉ <= g-1, so 3m_S <= 2Σd_x and |S| <= t - Σd_x/3. The equality case recovers a satisfying assignment. | Correct |
| 23 | Lemma F (outline) and Appendix B | Thm lemmaF, App B | Spot-checked as listed above; earlier reviews' items are addressed. Not fully re-derived by me. | No error found |
| 24 | Computer verification of Lemma F for d <= 6 | Remark after Lemma F | Logic: B-red, then connected supports with two cells per group, then the field-free pattern SAT; UNSAT certifies the result. The counts 64,341 / 43,095 and 1,711,989 / 1,337,124 appear in experiments/s22 outputs and logs. 46080 = 2^6·6!. | Consistent |
| 25 | Conditional Theorem condK | Thm condK | Induction: Q(T_Z) = Q(T_{Z-G}) = ν_ind(Z-G) <= ν_ind(Z) <= Q(T_Z). Deleting a group keeps tightness and degree two, and the cells of G have an unused first coordinate. | Correct |
| 26 | Border-subrank remark: the support of <2,2,2> is in the class with Q = ν_ind = 2 < 3 <= border subrank | l.125 | Degree two: each value of ij, jk, ki lies in 2 cells. Tight via u_1(ij) = x_i - y_j, u_2(jk) = y_j - z_k, u_3(ki) = z_k - x_i. ν_ind >= 2 via (00,00,00),(11,11,11). | Correct; last sentence over-phrased (item 9) |
| 27 | Appendix C scripts exist | App C | All named scripts and directories are present in experiments/s22/ (review866 ... review905_final). | Correct |

## 2. Citation check

| Ref | Claim attributed | Verdict |
|---|---|---|
| Strassen87 | Definition of subrank; border lower bound ⌈3n²/4⌉ | Correct |
| KMZ | Q <= GR; tight border bound for <n,n,n>; Thm 6.1 | Correct. For "Q <= slice rank", also cite Tao (2016) (item 7) |
| AVZ §1.4.1 | "complexity of subrank largely unknown" | Correct. §1.4.1: "Not much is known about the complexity of computing subrank ..." |
| Hastad | Tensor rank NP-hard | Correct |
| BILPS | Slice rank of 3-tensors NP-hard | Correct (abstract: deciding slice rank <= r is NP-hard) |
| AY | Hyperdeterminant gives slice/partition rank lower bounds | Correct. The journal data (LAA 656 (2023) 224-246) were not verifiable from the arXiv page |
| ChenYe | Bounds on GR in terms of subrank | Correct (arXiv 2506.16132) |
| CC, HSSeccc, HSS, Karp | k-DM hardness factors | Correct (see claim 4) |
| CFKLMPPS | Independent Set W[1]-hard, ETH lower bound | Correct (standard) |
| Dieudonne / dSP24 | Bound n²-n for singular spaces and its equality case; exception only for affine spaces with n = |F| = 2 | dSP24 Thm 1.1 states exactly this over a general field. Not checked: Dieudonné's original Théorème 1 numbering |
| BCLNWZ | n²-n+1 and a new proof of ⌈3n²/4⌉ | Correct |
| CGZgap, GZ, DMZ | Subrank gaps and generic subrank | Correct (GZ authors: Gesmundo, Zuiddam) |

## 3. Novelty check (web searches, December 2026)

| Topic | Closest prior work found | Overlap |
|---|---|---|
| Complexity of computing subrank (NP-hardness, inapproximability, W[1]) | AVZ (open as of 2020). Hastad (rank). BILPS (slice rank). Hillar-Lim, "Most tensor problems are NP-hard" (rank, eigenvalues and norms; not subrank). Recent subrank papers checked: GZ, ChenYe, symmetric subrank arXiv 2604.12801, BCLNWZ. None treats hardness. | None found. Hillar-Lim is worth citing (item 7) |
| Q(T) <= m(T) via Cayley's first hyperdeterminant | AY: hyperdeterminant gives a slice/partition rank lower bound. Dobes, arXiv 2512.03093, and arXiv 2603.14378 and 2607.19168 concern the hyperdeterminant or slice rank only. | The method is AY's, which the paper acknowledges. The subrank and support statement was not found anywhere |
| Q(<2,2,2>) = 2 | KMZ gives only border bounds (3). No paper found that states the non-border value. | Not found, but plausibly folklore. The current hedge "we found no earlier statement" is appropriate |
| Q(<3,3,3>) = 6 and Q(<n,n,n>) <= n²-n | KMZ (border 7). BCLNWZ (n²-n+1 for border). | Not found. The separation Q < border Q for <3,3,3> appears new |
| NP-hardness of induced matching on tight degree-two supports | Graph induced matching is NP-hard (Cameron 1989; Lozin 2002, bipartite max degree 3). Independent set is NP-hard on cubic graphs. | No result for this hypergraph class found. The gadget is standard, so cite one graph induced-matching hardness result for context (item 7) |

## 4. Required changes

1. **G** (l.94, threshold remark). Add "for n >= 3". For n = 2 the final step fails, because (n-1)·rank Y = rank Y can be 1. Read literally, the remark would then give Q(<2,2,2>) <= 1. Since the remark is motivated by n >= 4, writing "for n >= 3" (or n >= 4) at its start suffices.
2. **E (arXiv blocker)** (l.8). Replace "math-research archive" with the real author name(s) and affiliation. arXiv requires named authors, and the PDF title page shows this line.
3. **E** (abstract, (1)). "pairwise distinct in all but one coordinate" can be read as "any one coordinate may coincide". Write "pairwise distinct in every coordinate except one fixed (free) coordinate". Optionally note that the bound holds for each choice of free coordinate, hence Q <= min over the k+1 choices.
4. **E** (abstract, (2)). The body states "no f(r)N^{o(r)} algorithm"; the abstract says "n^{Ω(r)}". Use N, or define n.
5. **E** (Section 3 title). "The 2×2 matrix multiplication tensor" also contains Theorem mmn (n×n). Retitle to "Matrix multiplication tensors".
6. **E** (notation clashes).
   - q denotes the subrank value (Sec 2), the field size (F_q, l.54) and a coefficient (t_3 = pΦ12 + qΦ21 + ..., diag(0,μ,q), l.74-75).
   - Q denotes subrank and also a block in "diag(P,Q)" (l.69).
   - l.70 has a typo: "k^\perp" should be "K^\perp" (twice).
   - Rename these.
7. **E** (references).
   - Cite Tao (2016 blog/notes) or Blasiak et al. for "subrank <= slice rank", not only KMZ.
   - Add a citation for the cap-set, sunflower and laser-barrier sentence (l.16).
   - Mention Hillar-Lim when listing tensor problems known to be hard.
   - In Sec 4 or App A, cite one graph induced-matching hardness result (Cameron 1989; Lozin 2002) for context.
8. **E** (Cor hard).
   - State the input model (a dense {0,1} array, or a list of nonzero entries; both are fine at fixed order).
   - Say "NP-complete over every fixed finite field", and note that membership in NP over Q or other infinite fields is not claimed.
9. **E** (l.125, last sentence). "a proof must use the exact restriction equations" is stronger than what is shown. What is shown is that no upper bound that is also valid for border subrank can prove the conjecture. Rephrase to exactly that.
10. **E** (l.54, last sentence). "supports where it equals the induced matching number of a support of bounded value degree" is vague. Say which families are meant (with a reference or a pointer), or drop the clause.
11. **E** (l.96). The sentence "Thus the subrank of <2,2,2> is strictly smaller than its border subrank" sits at the end of the polarised-Segre paragraph, where it does not follow from that paragraph. Move it to right after Theorem mm, or drop it, since the abstract and l.58 already say this.
12. **E** (Sec 4, l.109). "(this is conjectured)": say who conjectures it ("we conjecture"), and give the conjecture a label so that Theorem condK and the border-subrank remark can refer to it.
13. **E** (typography).
    - l.114: 'killer' uses straight quotes; use `killer'.
    - l.204: "neither ... one-sided" uses straight double quotes; use ``...''.
14. **E** (Appendix B readability, optional before arXiv). The "Order of the arguments" paragraph (l.204) lists six forward references in one block. Consider moving it to a short dependency list or a figure at the start of B.2. This is not a correctness issue: I checked items (i)-(vi) against the lemma texts and found no circularity.
15. **E** (Appendix C). Add the repository URL (or a Zenodo snapshot or commit hash), because "the accompanying repository" is not resolvable for arXiv readers.

## 5. Summary

- The main results are correct:
  - order-4 NP-hardness, with the stated approximation factors;
  - W[1]-hardness;
  - Q(<2,2,2>) = 2;
  - Q(<n,n,n>) <= n²-n, with Q(<3,3,3>) = 6 < 7;
  - NP-hardness of ν_ind on tight degree-two supports;
  - the conditional order-3 result.
- The literature search found no prior statement of these results.
- After item 1 (a one-phrase fix) and item 2, the paper can be posted. Items 3-15 are exposition improvements.
