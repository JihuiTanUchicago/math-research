# Referee report: "Hardness of rank measures of tensors: slice rank, partition rank, geometric and analytic rank, strength and subrank"

File: `papers/partition_rank_hardness.tex` (559 lines). Reviewer: independent agent, 2026-12-04. Context read: `papers/subrank_complexity.tex`, `THEOREM_REGISTRY.md`, earlier `proofs/REVIEW_*` (used only as context).

## Verdict

**Minor fixes to the mathematics, but not ready for arXiv until the presentation work is done.**

I re-derived the core chain and it holds: labelling lemma (applied cases), Sawin-Tao, the identity prk(C_k(T)) = sr(T), the vertex-cover transfers, the stratifications for GR, AR and strength, the border versions, R112, R129 and R130, R119, R142 and R143.

No fatal error. Three statement-level errors or gaps:
- **G1.** The labelling lemma is false as stated. All applications in the paper are unaffected.
- **G2.** The order ≥ 4 asymptotic claims cite a 3-tensor theorem.
- **G3.** The NP factor of R114 is vacuous at k = 3.

Over-claims: border strength, abstract (i), and the Discussion section.

Presentation blockers: no bibliography; the author line "math-research archive (all results pending audit)"; research-log content (R/C/F numbers, file paths, "pending audit", timeouts) in the main text; outdated Lemma F wording now that the companion paper's Appendix B carries a proof.

## Checked claims

| # | Claim (location) | Check | Status |
|---|---|---|---|
| 1 | Constant-sum labelling lemma (l.51-56) | Digits: each fresh power appears in ≤ 2 labels, so the digits stay in {-1,0,1}. The coefficient α of K is bounded, so base 4 with K = 4^{N+5} already gives uniqueness and the "base 2k" aside is unnecessary. **Counterexample to the statement:** take an M-edge {u,w,m} where m also lies in an edge {u',w',m} with u' private, plus an edge {u,w,p} with p private. The hypotheses hold, but (u,w,m) and (u,w,p) differ in one coordinate, so they are comparable; also label(p) = label(m). The only failure mode is an edge with a private vertex sharing its k-1 other vertices with an M-edge. | **G1**, statement fix only |
| 2 | Lemma 1 hypotheses in applications (R095 gadget, R100, R101, R114, R129, R130) | None has an edge sharing k-1 vertices with another edge. In R095 the 3-clause and 2-clause edges join distinct variables. In R130 the unit-tensor cells are disjoint from everything. | Correct |
| 3 | Sawin-Tao: sr = sc for antichain support, every field | Karam 2311.03344 Prop. 1.3 attributes it to Sawin-Tao Prop. 4. | Correct |
| 4 | R094 upper bound prk(C_k T) ≤ sr T | The lift is linear in the z-index, so each lifted slice term has partition rank 1. | Correct |
| 5 | R094 lower bound | Contraction with an information-set vector v ∈ K: bad terms vanish, good terms keep prk ≤ 1, diag(v)^{-1} on S, n-\|S\| ≤ t. Last step k=1: every bipartition of 3 factors has a singleton, so prk = sr. | Correct |
| 6 | Corollary: prk NP-hard (d ≥ 4), NP-complete over finite fields | BILPS Thm 1.4/5.1 holds for an arbitrary fixed field and uses Sawin-Tao (confirmed). | Correct |
| 7 | Karam counterexample Σ x_a y_b z_{n-1-a} w_{n-1-b} | It factors as (Σ x_a z_{n-1-a})(Σ y_b w_{n-1-b}). The support is an antichain and sc = n. | Correct |
| 8 | R096 | Lead(V1⊗F + F⊗V2) = P1×[n] ∪ [n]×P2 (dimension count). The functional Φ⊗ψ3⊗ψ4 isolates s by the antichain property. | Correct |
| 9 | R097 | Greedy λ_c ∈ {0,1} works over every field. Injectivity of π means no cancellation. Implicit assumption: the contracted coordinate d is not one of the 3 projected coordinates. | Correct (E) |
| 10 | R100: sr(T_H) = VC(G); 100/99 on cubic graphs; Brooks; UG 4/3 | K4 components can be removed without hurting the gap. UG 2(k-1)/k on k-partite graphs with the partition given is Bérczi et al., arXiv:1612.00156 §3.5 (confirmed). | Correct |
| 11 | R101 (UG 2(d-1)/d), prk via R097 | The projection to parts 1-3 is injective and every projected edge has a private vertex. | Correct |
| 12 | R102 (1.36, large d) | Logic fine. The bounded-degree source (arXiv:1502.03316 Cor. 15) could not be fetched. R102 is dominated by R114 whenever d ≥ d_0(ε). | Correct, redundant |
| 13 | R114: sr = S_{D-1,1} = GR_D = prk = VC(H) | GR_D ≤ prk (a factor without x_D vanishes on a hypersurface). The zero set is a union of the cover subspaces. | Correct |
| 14 | R114 factors k/2-1+1/(2k) (NP), k/2 (UG), k ≥ 3 | Sachdeva-Saket Thm 1.4 is for **k ≥ 4**. At k = 3 the factor is 2/3 < 1, so the claim is vacuous. Guruswami-Saket UG k/2 holds for k ≥ 3. | **G3** |
| 15 | R116: VC/2 ≤ ψ/2 ≤ str(f_H) ≤ VC | codim Sing ≤ 2 str (product rule, any characteristic). The stratification gives ψ. The factors are > 1 only for k ≥ 6 (NP; D ≥ 7) and k ≥ 5 (UG); the registry says D ≥ 8, which is wrong. | Correct (E: state ranges) |
| 16 | R095 gap lemma, 1+ε/(81B) | Upper bound, lower bound (ex_k accounting, ≤ 3 occurrences per gadget) and n = 3m arithmetic re-derived. | Correct (superseded) |
| 17 | R098 sr_K ≤ str_F ≤ sr_F | Torus limit in the Grassmannian is graded, and f(a+b+c) = f(a,b,c). AKZ Rem. 1.2 uses strength (Def. 1.1), so the attribution is right. | Correct |
| 18 | R099 S_{D-1,1} ≥ sr_{F̄} | Same argument with the d-group torus. | Correct |
| 19 | R103 GR(T_G) = VC(G) | Strata (A,B): codim = \|A\|+\|B\|+#{w: N(w) ⊄ A∪B}. This is the size of a vertex cover, and a minimum cover attains it. | Correct |
| 20 | R107, R109, R106 | Same stratification; a solved private coordinate stays nonzero generically. | Correct (sketch level) |
| 21 | R104 bounds VC ± n12·log | Formula, ≤ 2^{n12} strata, optimal stratum ≥ (1-1/q)^{n12}; n12 ≤ 2D·VC. | Correct |
| 22 | R105 trace construction | T'(x,y,·) = 0 iff T(x,y,·) = 0, so AR_q(T') = m·AR_{q^m}(T). T' is not {0,1}; the statement does not claim it is. | Correct |
| 23 | R117 border sr/prk ≥ GR_D; border str ≥ ½ codim Sing | Closedness by fibre-dimension semicontinuity of cones. **But** border strength gets only ½ψ, so it does **not** inherit the R100-R102 factors (½·100/99 < 1). It inherits R116 only, as the registry says. | **E/over-claim** (item 5) |
| 24 | R119 Q ≤ m(T) via Det | Leibniz expansion, Det(⟨q⟩) = 1, columns coincide when the a^i_f repeat; extends to the closure. "Pairwise distinct in the first k coordinates" must read "in each of". | Correct (E) |
| 25 | Q(T_H) = ν(H); 95/94, 48/47; Ω(k/ln k); k/(12+ε) | CC: 95/94 and 48/47 for 2-regular Max-3DM and Max-4DM (confirmed). LST 2409.17831 Thm 1.1: k/(12+ε) unless NP ⊆ BPP (confirmed). 30/29 and 23/22 are Hazan-Safra-Schwartz (the companion says so); unattributed here. | Correct (E) |
| 26 | R120-R121(a),(b): Ryser ratio, border subrank, fixed powers | Aharoni τ ≤ 2ν; Det is continuous; padding with ν additive. | Correct |
| 27 | R121(c), R127, R128 at order ≥ 4: Q̃ = 2^{max min H} | CVZ 1709.07851 states the tight-tensor results for **3-tensors**. R127 can be repaired: τ(H^{⊗n}) = n^n by regularity, and Aharoni gives ν(H^{⊗n}) ≥ n^n/2, so Q̃ = n. R121(c) and R128 need a reference at order ≥ 4, or must be restricted. | **G2** |
| 28 | R126: 3DM NP-complete on 3-regular instances | Plausible; no source given, and none was found in a quick search. | E (citation) |
| 29 | R111, path example, R112 | Q ≤ GR ≤ sr plus the Tao-Sawin entropy bound plus Strassen (order 3). R112: direct-sum decomposition, Gowers 2105.08394 additivity, digit choice m = 2^nN^n+1. | Correct |
| 30 | R129 (order 3): sr = Q̃ iff VC(G0) > t | Re-derived: join, double subdivision, colouring, part-one cover, k stars of size 2k; leaf mass ½ gives H ≥ log 2k. | Correct |
| 31 | R130(1) padding to threshold ⌈(1-ε)n⌉ | m = O(n0/ε); the ceiling increases in steps of 1. | Correct |
| 32 | R130(2) counting (sr: 3^n q^{-εn³+O(n²)}; prk: 2^{Dn} q^{-εn^D+O(n²)}) | r·n^{D-1} < (1-ε)n^D and r·n ≤ n². | Correct |
| 33 | R130(3) AR: Markov 3q^{-εn}; hardness over F_{2^s} | E[bias] ≤ 3q^{-n}. AR(⟨1⟩) = 2-log_q(2q-1). Error terms ≤ ¼ + ¼. | Correct |
| 34 | R133(a),(b) | (a) Pr = q^{-n·dim XY} is right. (b) is a sketch only ("universal resultant systems"). Its threshold (1-ε)n-1 ≠ the hardness threshold ⌈(1-ε)n⌉. | E |
| 35 | Abstract (iv): "almost all tensors satisfy them" | Holds for sr, prk and AR over F_q, and for GR only with q ≫ n (R133b, shifted threshold). | E |
| 36 | R135 (Q ≥ 2 iff ν_ind ≥ 2) | Quadruple exclusion correct. The star case check is only asserted; W-form gives Q = 1. | Correct (sketch) |
| 37 | F055 restriction to ⟨3⟩ | Recomputed exactly (sympy): the image is ⟨3⟩. The support is tight (generic labels injective). | Correct |
| 38 | R136 NP-hardness of ν_ind | Counting re-derived: Σ(g_i-1) = 2d_x, ⌈g/3⌉ ≤ g-1, clause vertices ≤ (2/3)Σd_x. Two steps are asserted, not shown: realising the graph as a **tight** degree-2 support, and the edge-colouring with prescribed free colours. | E (add argument) |
| 39 | R137, R142, R143 | R142: re-derived all three cases (u1,u'1), (u1,w'1), (u'1,w'1). R143: induction on patterned decompositions. | Correct |
| 40 | R138 Q(W⊕A) = 5 over F_2 | The lower bound is the identity S + A = ⟨5⟩. The upper bound uses Q(X⊕Y) ≤ Q(X)+sr(Y), which is not proved or cited. It is true: kill Y with information-set projections, then induct on the triple overlaps, since \|J\|+\|J1∩J2∩J3\| ≤ s. Q(A) = 3 is computational. | Correct (E) |
| 41 | R145, R146/147 2-SAT, R154, R157/158 | Spot-checked; consistent with the companion paper. | Correct |
| 42 | R172 Lemma F | Delegated to the companion's Appendix B, which was recently refereed. Not re-checked here. | See items 9-10 |
| 43 | R209 (conditional on Lemma K) | Induction correct given Lemma F and R136. | Correct |
| 44 | R210 W[1]-hardness | a_l(v) = 0 on e_l: legs agree iff adjacent; R119 plus restriction. | Correct |

## Citation table

| Citation | Attributed content | Verified? |
|---|---|---|
| Bläser-Ikenmeyer-Lysikov-Pandey-Schreyer, SODA 2021 | sr ≤ r NP-hard for 3-tensors (Thm 1.4/5.1), field arbitrary, via Sawin-Tao Lemma 5.1 and bom-SAT | Yes. The SODA title is "On the orbit closure containment problem and slice rank of tensors"; give the full reference. |
| Brand-Kaski-Wang, arXiv:2607.02241 (ESA 2026) | NP-hardness of S_{d-1,1} (d ≥ 3) and S_{d-2,1,1} (d ≥ 4), characteristic 0, exact | Yes (Thm 4). Title "Partition Rank and Algebraic Circuit Lower Bounds"; no partition-rank hardness. Chow rank d = 3 is left open, matching the paper's open problem. |
| Sawin-Tao via Karam 2311.03344 Prop. 1.3; Question 5.2 | antichain sr = sc; question on rank = covering number | Yes |
| Adiprasito-Kazhdan-Ziegler 2102.03659 Rem. 1.2 | Schmidt rank (= strength, Def. 1.1) = slice rank for d ≤ 3 | Yes |
| Chlebík-Chlebíková | VC on cubic graphs 100/99; Max-3DM 95/94 and Max-4DM 48/47 (2-regular) | 95/94 and 48/47 confirmed (ECCC TR03-026). 100/99 not located online, but it is the standard citation (TCS 2006). |
| arXiv:1612.00156 | UG 2(k-1)/k for VC on k-partite graphs, §3.5 | Yes. Bérczi, Chandrasekaran, Király, Lee, Xu, "Global and fixed-terminal cuts in digraphs". Name the authors. |
| Sachdeva-Saket 1105.4175; Guruswami-Saket | NP k/2-1+1/(2k) for **k ≥ 4**; UG k/2 for k ≥ 3 | Yes. The paper's "k ≥ 3" is wrong for the NP part (G3). |
| Dinur-Safra via 1502.03316 Cor. 15 | 1.36 on bounded degree | Not verified (fetch blocked). |
| Hazan-Safra-Schwartz | Ω(k/ln k); 30/29 and 23/22 for k = 5, 6 | Ω(k/ln k) is standard. 30/29 and 23/22 are unattributed here (the companion cites HSS ECCC TR03-020). |
| Lee-Svensson-Thiery 2409.17831 | k-DM hard within k/(12+ε) unless NP ⊆ BPP | Yes |
| CVZ 1709.07851 Thm 4.4/Cor 4.5 | Strassen's tight formula | The abstract and intro speak of tight **3-tensors**. Used at order ≥ 4 in R121(c), R127, R128 (G2). |
| KMZ 2002.09472 | Q ≤ GR ≤ sr; Rem. 6.3 (not submultiplicative); Rem. 6.5 (not supermultiplicative) | Yes. Their claim that the subrank of MM is open was not found in KMZ; rephrase. |
| Gowers 2105.08394 | sr additive under ⊕ | Yes (title "The slice rank of a direct sum") |
| Chen-Ye 2506.16132 | GR ≤ quadratic in Q (order 3); additivity gap ≤ quadratic | Yes. Algebraically closed fields for the ⊕ statement. |
| Chen-Zhao 2607.21015 Q6.1 | "str(f_T) = prk(T)?" | Yes. Authors Chen-Zhao; name them. |
| "2022 survey" | hardness of non-traditional ranks open | Juvekar-Nadjimzadah, "Notions of tensor rank", OJAC 18 (2023). Says exactly this, but postdates BILPS. Cite it. |
| Amanov-Yeliussizov | Cayley hyperdeterminant gives sr/prk lower bounds | Yes (LAA 656, 2023; cited in the companion) |
| Feige 1998 | 3SAT-5 gap | Standard; fine |

## Novelty table (web searches, December 2026)

| Topic | Prior work found | Overlap |
|---|---|---|
| Exact hardness of slice rank | BILPS 2021 | Cited. This paper adds approximation hardness (none found before). |
| Partition rank hardness | None. BKW 2607.02241 studies partition rank for circuit lower bounds but proves hardness only for slice/two-slice strength. | New |
| Strength / slice strength | BKW: S_{d-1,1} and S_{d-2,1,1} NP-hard in characteristic 0 | Cited. New here: all fields, approximation, cubic strength. Two-slice strength hardness is BKW's and not claimed here. |
| Geometric / analytic rank hardness | None. Juvekar-Nadjimzadah list it as open. | New |
| Subrank hardness | None, except the companion paper | **Duplicate content.** R119, the corollaries, R142, R143, Lemma F/K and ⟨2,2,2⟩ overlap heavily with `subrank_complexity.tex`. Two arXiv papers with the same theorems need cross-referencing, not repetition. |
| Near-maximal rank properties / natural proofs | None found for tensor rank measures | New |
| Q(W^{⊕k}) = k, Q(⟨2,2,2⟩) = 2 | Not found. Possibly folklore; DMZ, CGZ and GZ don't state them. | Keep the hedge |
| Explicit subrank superadditivity | DMZ and Chen-Ye (non-explicit or asymptotic) | Explicit F_2 example is new (computer-dependent) |

## Required changes

1. **G** (Lemma 1). Add to the hypotheses: "no edge with a private vertex shares all of its other k-1 vertices with another edge (in particular with an M-edge)". Simpler: "two distinct edges share at most k-2 vertices". Drop the "base 2k" aside; base 4 suffices because K's coefficient is separated. Recheck the injectivity sentence.
2. **G** (R114, abstract (i), table). The NP factor k/2-1+1/(2k) holds for k ≥ 4 (D ≥ 5) only; at k = 3 it is < 1. State k ≥ 4 for NP and k ≥ 3 for UG.
3. **G** (R121(c), R127, R128, abstract (iii), table row "asymptotic … Q"). CVZ/Strassen's tight formula is for 3-tensors.
   - For R127, give the direct proof: regularity gives τ(H^{⊗n}) = n^n, and Aharoni gives ν ≥ n^n/2.
   - For R121(c) and the order-4 part of R128, cite a theorem valid at order ≥ 4 or restrict to order 3.
4. **G-minor** (R126). Cite NP-completeness of 3DM on instances where every element lies in exactly three triples, or reduce to it explicitly.
5. **E/over-claim** (R117, table, abstract). Border strength inherits only the halved R116 factors, not those of R100-R102. Also say that R116's factors exceed 1 only for D ≥ 7 (NP) and D ≥ 6 (UG).
6. **E/over-claim** (abstract (i)). "For order D the factors grow linearly" must not include analytic rank, which is not treated at order > 3. In (iv), state the GR largeness exactly: q ≥ q(n,ε), threshold (1-ε)n-1.
7. **E/over-claim** (Discussion ¶2). "Every one-shot measure … NP-hard to approximate … and the same for every fixed tensor power" is false as written:
   - powers are only exactly hard (R112 padding);
   - order-3 subrank is open;
   - border strength only gets halved factors.
   Rephrase. Also "computable in polynomial time" for 2^{H(Φ)}, an irrational value of a concave program, should say "approximable to any precision in polynomial time".
8. **E** (R138). Prove or cite Q(X⊕Y) ≤ Q(X)+sr(Y). The short proof: information-set projections plus induction on \|J1∩J2∩J3\|.
9. **E** (R136). Show that the reduction graph is realisable as a *tight* degree-2 support (e.g. generic solution of the label system, ruling out the forced equalities). Show also that the prescribed free colours at attachments are achievable on the 4k-cycles.
10. **E** (Lemma F, outdated statements).
    - l.441 "if C676 holds" and l.445 "Lemma F (conjecture C676)": now Theorem R172.
    - l.472 C712: the proof now shows the four rules suffice on tight supports. Restate.
    - l.506: says the full proof is "in Appendix B and proofs/…", but Appendix B only points to the companion, and the ingredient list still contains "shielding" and then says it is replaced. Keep one consistent pointer: companion Appendix B with theorem numbers.
    - Compress R155/R160/R164-R171/R173 into a "partial results and computer checks" remark.
11. **E** (arXiv blockers).
    - Add a bibliography with full references (BILPS, BKW, Sawin-Tao, Tao, Naslund, KMZ, Gowers-Wolf, AKZ, Karam, CC, Bérczi et al., Sachdeva-Saket, Guruswami-Saket, Dinur-Safra, HSS, LST, Aharoni, Strassen, CVZ, Gowers, Chen-Ye, Chen-Zhao, Juvekar-Nadjimzadah, Razborov-Rudich, Amanov-Yeliussizov).
    - Replace the author line with named authors.
    - Remove "pending audit" from the title block, abstract and Discussion.
12. **E** (archive residue). Remove R/C/F labels, `experiments/…` and `proofs/…` paths, "timeout patterns", SAT-loop narration and counts of sampled cases from the main text (l.281-285, 516-518). Move computational evidence to Appendix A with a reproducibility statement. l.47 says the labels run "R094-R147", but R198-R210 appear.
13. **E** (overlap with the companion). Replace the subrank material (R119 corollary, R142/R143, Lemma F/K, ⟨2,2,2⟩, R210) by statements with citations to `subrank_complexity`, or merge the two papers. Duplicate theorems in two submissions will be flagged by moderators and referees.
14. **E** (R119). "pairwise distinct in each of the first k coordinates". Attribute 30/29 and 23/22 to Hazan-Safra-Schwartz.
15. **E** (R097). State that the contracted coordinate is outside the three projected coordinates. The claim "for d = 5 a 4-coordinate projection does not suffice" needs an example or should be removed.
16. **E** (R102). Note it is dominated by R114 once d ≥ d_0(ε), or drop it. Name the authors of arXiv numbers cited bare (1612.00156, 1502.03316, 2607.21015).
17. **E** (R133b, R135). Expand the sketches (resultant-system argument; the star case check), or label them as sketches in the statement.
18. **E** (intro). Cite the 2022 survey explicitly, and note that BILPS already settled exact slice rank. Fix "KMZ state that subrank of MM is open" (not found in KMZ).

## Sources consulted
- BILPS SODA 2021: https://core.ac.uk/download/459153956.pdf ; https://livrepository.liverpool.ac.uk/3129310/
- BKW: https://arxiv.org/abs/2607.02241 ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/LIPIcs.ESA.2026.63/LIPIcs.ESA.2026.63.pdf
- Bérczi et al.: https://arxiv.org/pdf/1612.00156 ; Sachdeva-Saket: https://ar5iv.arxiv.org/html/1105.4175
- Chlebík-Chlebíková: https://eccc.weizmann.ac.il/report/2003/026 ; LST: https://arxiv.org/pdf/2409.17831
- Karam: https://arxiv.org/pdf/2311.03344 ; AKZ: https://arxiv.org/pdf/2102.03659 ; Chen-Zhao: https://arxiv.org/pdf/2607.21015
- CVZ: https://ar5iv.arxiv.org/html/1709.07851 ; KMZ: https://arxiv.org/pdf/2002.09472 ; Chen-Ye: https://arxiv.org/html/2506.16132v1
- Survey: https://hosted.math.rochester.edu/ojac/vol18/299.pdf ; Gowers: https://arxiv.org/pdf/2105.08394
- Could not be fetched: arXiv:1502.03316 (permission not granted).
