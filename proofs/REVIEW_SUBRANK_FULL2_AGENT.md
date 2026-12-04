# Referee report (second full review): "On the complexity of tensor subrank"

- **File reviewed:** papers/subrank_complexity.tex, 356 lines, timestamp 2026-12-04 10:54 (PDF: 17 pages per `pdfinfo`).
- **Concurrent edits:** the file was edited while this review was running (for example, line 82 now writes M(x,z)). Line numbers refer to the 10:54 version.
- **Scope:** this is an independent review. Earlier reviews (REVIEW_SUBRANK_PAPER_AGENT, _MMN_, _CONS_, _KILLSIB_) were read only to avoid repeating them. Every proof in Sections 2-4 and Appendix A was re-derived by hand. Appendix B was re-checked lemma by lemma at the level of its claims, with a focus on whether it reads as a complete proof.
- **Scripts:** in /tmp/ref2 (not committed). No existing file was edited.

Severity scale: **F** = fatal, **G** = gap (fixable), **E** = unclear exposition / presentation, **T** = typo / bibliographic.

## 0. Recommendation

**Major revision.**

- **Sections 2-4 and Appendix A are correct.** I re-derived Theorems 1, 2, 6 and 7, Corollary 3, Proposition 5, Theorem 8 with Appendix A, and Theorem 10. I found no mathematical error in any of them.
  - The order-4 hardness, the W[1] and ETH result, Q(<2,2,2>) = 2 and Q(<3,3,3>) = 6 are nice, short and (to my knowledge) new.
  - All approximation constants match their sources.
- **Appendix B (Lemma F) does not yet read as a complete proof**, even though I found no false lemma statement in it. It is a chain of compressed claims with:
  - undefined notions;
  - forward references;
  - a choice rule stated twice;
  - several "by the toggling argument" or "is a path" steps that are asserted rather than proved.
- **Lemma F's status.** The extensive pattern-level computations (earlier reviews; d <= 4) make the statement very plausible. As written, however, a referee cannot certify it.
- **Lemma F is not load-bearing.** Lemma F only feeds the conditional Theorem 10, and the order-3 question stays open even with Lemma F. The cleanest option for a journal is:
  - (i) move Section 5 + Appendix B into a separate paper; or
  - (ii) state Lemma F as a conjecture with computational evidence, and keep the proof as a supplement.
- **Drafting artefacts and literature.** Remove the drafting artefacts (author line, "pending audit", "added after an independent review"). Add the missing literature (hyperdeterminant and slice rank; novelty of Q(<2,2,2>)).

## 1. Correctness: main text

### Theorem 1 (det bound, l.22-29): checked, correct
- Expanding Det((A_1⊗…⊗A_k⊗C)T) gives prod_f det(A_f[:,a_f^1..a_f^q]) · prod_i C[i,e^i] T_{a^i,e^i}. I checked this index by index.
- The border clause holds: Det is a polynomial in Y that vanishes on the set of restrictions, hence on its Zariski closure.
- Det(<q>) = 1.

**[S2-1, E, l.26]**
- Say explicitly that Det is defined on (F^q)^{⊗(k+1)}.
- Say that C: F^{n_{k+1}} → F^q need not be square.
- Note that the bound holds with any factor declared free, so Q(T) <= min over the k+1 choices.

**[S2-2, G (literature), l.16/26]** Amanov–Yeliussizov, "Tensor slice rank and Cayley's first hyperdeterminant" (arXiv:2107.08864, Thm 1.1/4.3), already use Cayley's first hyperdeterminant to bound slice and partition rank. A referee will require this citation and a sentence on the difference: there, non-vanishing gives a lower bound on slice rank; here, vanishing on all restrictions gives an upper bound on subrank via the support.

### Theorem 2 (l.31-36): checked, correct
- The A_f are well defined because matching edges are disjoint.
- The entry formula holds because only e = g^i survives C.

### Corollary 3 (l.37-42): checked, correct
- k-DM ↦ T_H preserves the value exactly, and it is polynomial even with dense encoding.
- The numbers are checked in Section 3.

**[S2-3, E]**
- State the input model: dense {0,1} array of dimensions |V_1|×…×|V_k|×|E|.
- "NP-complete over finite fields" means over each *fixed* finite field. Say so.

### Remark 4 (l.43-45): checked
- For F[Z/2], every pair of the four support triples shares a coordinate; I checked all 6 pairs.
- F[Z/2] ≅ F×F in characteristic ≠ 2, so Q = 2.

### Proposition 5 (l.48-53): checked, correct
- Legs l, v, w agree iff {v,w} = e_l; I checked all three cases.
- At most one vertex of an independent set has a_l(v) = 0, so the restriction maps are well defined.
- N = O(nm log n), so N^{o(r)} = n^{o(r)} and the ETH bound transfers.

**[S2-4, T]** The CFKLMPPS citation needs theorem numbers.
- The book states W[1]-hardness of Independent Set (Ch. 13) and the ETH lower bound for Clique/Independent Set (Ch. 14; I believe Thm 14.21).
- I could not open the book in this session, so the location is **unverified**.

### Paragraph after Proposition 5 (l.54)
- The XP algorithm is correct. The indicator is prod over r^3 entries of (1-(E-δ)^{q-1}), of degree 3(q-1)r^3 in N = r(n_1+n_2+n_3) variables. The reduced form has N^{O(qr^3)} monomials.
- The bipartite encoding Σ_{uv} e_u⊗e_v⊗e_u has Q = rank_F of the biadjacency matrix. My check: the upper bound is the second flattening; for the lower bound, restrict factors 1 and 3 to ρ independent rows and solve B r_{u_i} = e_i.

Issues:
- **[S3-1, E]**
  - "n" is undefined here.
  - "For fixed order the question is open": say which question (W[1]-hardness at fixed order).
  - The rank depends on char F; write rank_F.
- **[S3-2, E/over-claim]** The parenthesis "supports where it equals the induced matching number of a support of bounded value degree" is vague, and it is not clear which family is meant.
  - If it refers to the order-3 supports of Section 5, then Q = ν_ind there is only conjectural.
  - Either make it precise or delete it.

### Theorem 6, Q(<2,2,2>) = 2 (l.57-77): checked, correct
I re-derived each step:
- (x_i, z_j, β) form: rows of A, B, C.
- R(Φ) = AΦC^T + BΦD^T.
- Normalisation: g M h^T, with kernel g k h^T.
- Block lemma: the a≠b blocks vanish and the a=b case gives det Φ · Φ_rs. Then Cauchy–Binet.
- Irreducibility of a²+bc: I re-did the coefficient comparison.
- The E_11 case: rank(α_2γ_2^T + β_2δ_2^T) = 1 forces a dependent pair, and the column-space argument holds.

**[S4-1, E]** Line 58 defines M(x,y) and line 63 uses z_j. Since the file is being edited, unify the letter. Also say once that β is the third restriction map C.

**[S4-2, G (novelty/literature)]**
- The claim "we found no earlier statement of Q(<2,2,2>)" (l.96) should be checked against:
  - Strassen 1987 (§§ on subrank);
  - Bürgisser–Clausen–Shokrollahi, *Algebraic Complexity Theory*, Ch. 15 (exercises on subrank and degeneration).
- CGZgap (arXiv:2212.01668) does not mention the subrank of any matrix multiplication tensor; I checked this.
- I did not check GZ or DMZ.

**[S4-3, E, l.96]** The "polarised Segre tensor" is never defined or motivated, and its relation to <2,2,2> is not explained.
- I verified the corrected last step: rows 1-2 of R(E_21) and R(E_12) give δ_2 ∈ <e_2> and γ_2 ∈ <e_1>, which forces R(E_22)[3,3] = 0.
- Either explain why this tensor is of interest, or drop the paragraph.

### Theorem 7, Q(<n,n,n>) <= n²-n and Q(<3,3,3>) = 6 (l.78-93): checked, correct

**Step 1.** Block minors with Σs_G = r > n(n-1) force some s_G = n. Correct.

**Step 2.** Correct. As noted before, Dieudonné is not needed here: det|_V divides a nonzero product of linear forms.

**Step 3.**
- The intersection dimensions are n(n-2) and (n-1)².
- Two distinct hyperplanes of V meet in dimension n²-n-1, which exceeds (n-1)² iff n >= 3. Correct.
- The equality case for *linear* spaces over every field when n >= 3: I verified the statement of dSP24 Thm 1.1 (see Section 2 below).

**Step 4.** adj(Φ_0) = λuv^T and the coefficient of t is tr(adj Φ_0 · A). Correct.

**Lower bound.** My own SAT run (/tmp/ref2/im.py) finds an induced matching of size 6 in the support of <3,3,3>, and none of size 7.

**[S4-4, E, l.79]** Theorem 7 is stated "for every field", but border subrank is defined (l.18) only over algebraically closed fields. Write "over an algebraically closed field its border subrank is 7".

**[S4-5, E, l.94]** The threshold paragraph (r = n²-n, singular V) is correct in outline. Checks:
- V = {Φu = 0}.
- Z' is n(n-1)×r and square.
- det R is a polynomial in the maximal minors of Φ'.
- SL_{n-1} is connected and has no characters, so it fixes each factor line.
- There are no invariant linear forms when n-1 >= 2.

Two problems:
- The step "In particular Q(<n,n,n-1>) <= n(n-1)-1" does not follow "in particular". It needs a sentence identifying <n,n,n-1> with the pencil on M_{n×(n-1)} and checking that the whole space plays the role of V.
- The paragraph is a dense remark containing a new theorem. Either promote it to a proposition with proof, or delete it.

**[S4-6, E, l.94]** The claim "a SAT search gives induced matching number 9 and 12 for <4,4,4>, <5,5,5>" cannot be reproduced from the paper.
- My run confirms 9 for n = 4: SAT at 9, UNSAT at 10.
- For n = 5 I confirmed **>= 12** (SAT at 12). The run for 13 did not finish within 150 s, so I have **not** verified "= 12".
- The paper should give the encoding and solver, or a certificate.

**[S4-7, E, l.94]** BCLNWZ: the n²-n+1 bound appears in their Introduction, in the subsection "Degeneration obstructions and border subrank of matrix multiplication", where they call it "not optimal". The same paper also re-proves the optimal ⌈3n²/4⌉ bound (§4.2) with an extension of the technique. Calling the moment-polytope bound "the weaker bound" without saying that is slightly misleading. Add "their extended method recovers ⌈3n²/4⌉".

### Theorem 8 and Appendix A (l.103-151): checked, correct
- **Lemma A0:** correct.
- **Lemma A1:** correct. Distances between consecutive attachments are >= 3, and = 4 for k_x = 1; the greedy argument works.
- **Lemma A2:** I re-did the shape count. The five shapes are distinct:
  - 1 positive term;
  - 5 negative terms;
  - 4 positive terms;
  - 5 positive + 1 negative term;
  - 2 negative terms.

  Two further checks hold. The five edges in the definition of x_{g_1} are free, because no edge meets two attachments. No non-attachment vertex is adjacent to two dependent edges.
- **Counting argument:** I re-did the run decomposition Σ(g_i-1) = 2d_x and ⌈g/3⌉ <= g-1, and the inequality |S| <= t - Σd_x/3.

**[SA-1, T, l.150]** The bound "at most k_x <= 4k_x" is correct, but it is clearer as "k_x <= 2d_x = 4k_x".

**[SA-2, E]** Theorem 8's proof in the main text is labelled "Proof sketch". Since the full proof is in the appendix, label it "Outline". Also state in the theorem that the problem is NP-hard under the decision version ν_ind >= t.

### Theorem 10 (conditional, l.116-121): logic checked, correct

**[S5-1, E/consistency]**
- The theorem is conditional only on Lemma K, which treats Lemma F as proved.
- But line 109 says Lemma F's last step "has not yet been reviewed itself", and the abstract hedges.
- The repository has since reviewed B-cons and B-killsib (REVIEW_CONS_AGENT, REVIEW_KILLSIB_AGENT), so line 109 and line 154 are **stale**.
- Decide on one status and state it the same way in the abstract, line 109, Theorem 10 and line 154. My recommendation: "conditional on Lemma K (and on Lemma F, whose proof is in Appendix B)" until Appendix B is refereed.

## 2. Citations (each \cite and bibitem)

| Cite (line) | Claim in paper | Source checked | Verdict |
|---|---|---|---|
| Strassen87 (l.16, 58, 79) | subrank introduced; border subrank lower bound ⌈3n²/4⌉ | not opened (journal). Attribution confirmed second-hand: KMZ intro credits "Strassen's well-known lower bound from 1987" on the border subrank | plausible; **give section/theorem** (T) |
| KMZ (l.16, 58, 79) | Q <= slice rank, geometric rank; matching upper bound on border subrank of <n,n,n> | arXiv:2002.09472 abstract (GR upper-bounds subrank, GR <= slice rank, tight border subrank bound matching Strassen); ar5iv intro: section "The border subrank of matrix multiplication" is §6 | correct. The paper uses GR >= *border* subrank, which is in KMZ §6 but not in the abstract: **give the theorem number** (T) |
| ChenYe (l.16) | "bounds in the other direction" | arXiv:2506.16132, Chen–Ye, "Bounds for geometric rank in terms of subrank": GR bounded by a function of subrank; quadratic for order 3 over any field | correct |
| Hastad (l.16) | tensor rank NP-hard | standard (J. Algorithms 11 (1990) 644-654); AVZ §1.4.1 also cites it | correct |
| BILPS (l.16) | slice rank of order-3 tensors NP-hard | arXiv:1911.02534 abstract: "deciding if a given 3-tensor has slice rank at most r is NP-hard" | correct |
| AVZ §1.4.1 (l.16) | complexity of subrank "largely unknown" | arXiv:1905.03148 §1.4.1: "Not much is known about the complexity of computing subrank, asymptotic subrank and asymptotic rank." | correct |
| Karp (l.41) | 3DM NP-complete | standard | correct |
| CC (l.41) | 95/94 (3-DM), 48/47 (4-DM) | TCS 354(3) 320-338 (2006), abstract: NP-hard to approximate Max-3-DM within 95/94; 4-DM 48/47; ECCC TR03-026 same | correct (source has no ε; the paper's -ε is weaker, fine) |
| HSSeccc (l.41) | 30/29, 23/22 | ECCC TR03-020 abstract: 54/53-ε (4-DM), **30/29-ε (5-DM)**, **23/22-ε (6-DM)**; O(k/ln k) for k-DM | correct; order 6 ↔ 5-DM, order 7 ↔ 6-DM matches |
| HSS (l.41) | Ω(k/ln k) | Comput. Complexity 15(1) 20-39 (2006): Ω(k/ln k) for k-set packing, "extends to k-Dimensional-Matching"; journal abstract does not list the small-k constants | correct; **attribute 30/29, 23/22 to the ECCC version specifically** (T) |
| CFKLMPPS (l.52) | IS W[1]-hard; no f(k)n^{o(k)} under ETH | not opened | standard and true; **location unverified, add theorem numbers** (T) |
| Dieudonne Thm 1 (l.86) | dim <= n²-n with equality case | via dSP24, which attributes the theorem to "théorème 1 in [4]" | correct. **The year differs:** dSP24 lists Arch. Math. 1 (**1948**) 282-287 and the paper has 1949 (T, check) |
| dSP24 Thm 1.1 (l.86) | statement over arbitrary fields, exception n = \|F\| = 2 affine | arXiv:2409.19631 Thm 1.1: affine subspace without invertible matrices has dim <= n²-n; equality ⇒ common kernel vector, or for the transpose, or n = \|F\| = 2 and equivalent to upper-triangular with trace 1 | correct |
| BCLNWZ (l.94) | moment polytopes give n²-n+1 for border subrank | arXiv:2503.22633 Intro: "From our moment polytope separation (Theorem 1.4) it follows that Q(M_n) <= n²-n+1, which is not optimal"; optimal bound re-proved in §4.2 | correct; see S4-7 |
| CGZgap, GZ, DMZ (l.96) | no earlier statement of Q(<2,2,2>) | CGZgap checked: no statement on matrix multiplication subrank. GZ, DMZ not checked | partially verified (S4-2) |

**Missing citations [S2-5, G/literature]:**
- Amanov–Yeliussizov (see S2-2).
- The cap-set bounds (Ellenberg–Gijswijt; Tao's slice rank).
- Sunflower bounds (Naslund–Sawin).
- Laser-method barriers (e.g. Alman–Williams; Christandl–Vrana–Zuiddam). These are alluded to on l.16 without citation.
- Hillar–Lim, "Most tensor problems are NP-hard" (natural related work).

**Blocked page.** A search hit, ECCC TR25-131 (eccc.weizmann.ac.il/report/2025/131), came up for "subrank … NP-hard". Its page was **blocked in this session** (permission prompt not answered), so I could not check whether it overlaps with this paper. The authors must check it before submission.

## 3. Numbers

| Number | Where | Check | Result |
|---|---|---|---|
| 95/94, 48/47 | Cor. 3 (orders 4, 5) | CC abstract | match (3-DM, 4-DM) |
| 30/29, 23/22 | Cor. 3 (orders 6, 7) | HSS ECCC abstract | match (5-DM, 6-DM) |
| Ω(k/ln k) | Cor. 3 (order k+1) | HSS journal + ECCC | match |
| n^{Ω(r)} / f(r)N^{o(r)} | abstract, Prop. 5 | IS ETH bound + N poly(n) | correct |
| degree 3(q-1)r³, time n^{O(qr³)} | l.54 | own derivation | correct |
| ⌈27/4⌉ = 7 | Thm 7 | arithmetic; KMZ/Strassen | correct |
| ⌈3n²/4⌉ = 12, 19 (n = 4, 5) | l.94 | arithmetic | correct |
| ν_ind(supp <4,4,4>) = 9 | l.94 | own SAT: 9 SAT, 10 UNSAT | **confirmed** |
| ν_ind(supp <5,5,5>) = 12 | l.94 | own SAT: 12 SAT; 13 not finished | **>= 12 confirmed; = 12 not verified** |
| ν_ind(supp <3,3,3>) = 6 | l.92 | own SAT: 6 SAT, 7 UNSAT | confirmed |
| "remaining 21 triples" | l.92 | 27-6 | correct |
| n²-n-1 > n²-2n+1 iff n >= 3 | l.88 | arithmetic | correct |
| 4k_x cycle, positions 4j / 4j+1, distance >= 3 | App. A | own check | correct |
| PDF 17 pages | task | `pdfinfo` | 17 |

## 4. Appendix B: does it read as a complete proof?

**Verdict: no, not yet (severity G overall).** No step I examined is false. The reasons it does not read as complete are listed below.

**[B-1, G] Undefined notions used in proofs.** The following are never defined:
- *owner cycle*: the cycles of the functional graph p ↦ o_p on P;
- *child* and *sibling*: used from l.268 on, defined only parenthetically on l.319;
- *leaves* (l.306). Since the i_p are a permutation of the d indices, every rank-2 group has an owner, so "leaves" can only mean "no child"; say so.
- *killer route*;
- *points toward / forced toward*;
- *orientation*;
- *protected* (l.246, before "safe" is defined on l.243);
- "the construction" (walk lemma, l.228, before any construction is fixed).

**[B-2, G] The choice rule appears only at the end, in two versions.** "The rule" (l.306) and "The rule, restated" (l.325) differ in wording ("leaves" in one version, "either cell if it has none" in the other). Lemma B-cons (l.311) refers to "the rule below". Required restructuring:
- (i) all definitions;
- (ii) the explicit choice function: typed orientations, rank-2 picks, cycle picks;
- (iii) one theorem listing the two properties to verify (distinct values; no surrounded cell);
- (iv) the case lemmas, each stating exactly which cell type it protects.

**[B-3, G] Forward and cross references.**
- The walk lemma uses B-cross (stated later).
- B-cross uses B-killsib(c) and the notion of killer (both later).
- B-jcell uses B-cycles(b) and B-G1 (later).

The authors add a non-circularity remark for one case (l.265). A dependency graph of the lemmas is needed to show the whole chain is well-founded.

**[B-4, G] "Toggling argument" (l.256, 263, 319) is used three times and never stated.**
- It must cover cycles of H_c′ or H_b′ that contain *other* rank-2 edges, not only typed ones.
- Example I worked through: a cycle p – o – r – p, with r a child of p, a direct b-share, and o of type c. It is excluded by a short (S1)/(D) argument on r (both cells of r would have b on {j_r}, so (D) fails at j_r). The text never gives this argument.
- Write it as a lemma: "a cycle of H_c′ through an edge of p contains only p and possibly o_p, and then o_p is of type c".

**[B-5, G] Unproved assertions to expand.**
- B-onepath: "the feasible positions of the uncovered vertex form an interval".
- Walk lemma: "only cells at γ, v_1, …, v_k change status".
- B-cons(c): "a non-exceptional walk from a rank-2 value reaches no other rank-2 value", which leans on "the paragraph on many rank-2 groups" (l.308), itself unlabelled prose.
- Assembly "Distinct values" (l.327): a list of claims without proofs.

**[B-6, E] Reduction statement (l.175).** "Some full restriction of T_Z has a singleton group" mixes a property of Z (group size) with a property of the restriction. Rephrase.

Also say which parts of Theorem B-main are actually needed. After the reduction there are no vanishing cells. The proof nevertheless carries vanishing cases throughout. That is harmless but lengthens the argument; say it is stated for general patterns on purpose.

**[B-7, E] Lemma B-red, Singletons.** "Z'' keeps the other d-1 groups" needs one line: no group other than x's loses both cells, because then its M_p ∝ E_ii and D would be singular. I checked this, and the other steps of the S(Z,X) induction I examined:
- the y_2 analysis;
- j is not an index of X;
- t ∉ I''.

**[B-8, E] Pattern versus coefficient arguments.** B-rankone(1) and (3) argue with coefficients (γβe_r + γ′b_{x′} = δ e_{i_p}). Theorem B-main is claimed to use only (Z)(D)(O)(S). Rewrite those steps as pattern statements, or prove the remark on l.173 explicitly.

**[B-9, E] Notation clashes, which are severe in this appendix.**
- r: rank threshold, rank-2 group, index of a bad partner, Φ_rs.
- p: group, and coefficient in t_3.
- q: field size, target rank, sibling group.
- d: number of groups, and path length in Lemma A1.
- D: matrix of diagonals, and a 3×2 matrix in Thm 6.
- V: value sets V_f, and subspace V in Thm 7.
- k: order-1, kernel matrix k, and k_x.
- i, j: generic indices, and the fixed i_p, j_p.
- x, y: cells, and vectors in M(x,y).
- S: support S_p, induced matching S, and support set S in the walk lemma.

**[B-10, E] Abstract claim not in the body.** The abstract (l.12) claims "exhaustive pattern-level checks for d <= 4", but the paper never describes them. Either add a section (encoding, counts, code location) or remove the claim.

**What I would accept for Appendix B:** a restructured proof as in B-2 with B-1, B-3, B-4 and B-5 fixed, plus an appendix describing the computational verification. Alternatively, take option (ii) of Section 0.

## 5. Over-claims and presentation (main text)

- **[P-1, E/F for submission] Drafting artefacts.** None of these can appear in a submitted paper:
  - author line "math-research archive (draft; all results pending independent audit)" (l.8);
  - "was added after an independent review" (abstract, l.12);
  - "closes a gap found by an independent review and has not yet been reviewed itself" (l.109);
  - "All statements are pending independent audit" (l.154).
- **[P-2, E] Title and abstract.** The title "On the complexity of tensor subrank" is fine. But the abstract presents item (4) at length although it proves no hardness. Shorten it: "we reduce NP-hardness at order 3 to two combinatorial lemmas and prove one of them".
- **[P-3, E] Labels.** "Theorem [Lemma F]" and "Lemma K" (a hypothesis, not a lemma) are confusing. Rename them, for example "Theorem 9 (full-subrank lemma)" and "Hypothesis K".
- **[P-4, E] Abstract item (3).** "its border subrank (the lower bound from an induced matching)" is ambiguous. The induced matching gives the lower bound for the *subrank* 6, not the border subrank. Rephrase.
- **[P-5, E] Undefined term.** ν(H) and "k-dimensional matching" are used before they are defined (l.32, l.41). Define the hypergraph as balanced k-partite.
- **[P-6, T] Bibliography.**
  - Dieudonné year (1948 per dSP24).
  - BILPS, CGZgap, GZ, BCLNWZ, dSP24 are cited as arXiv-only: add the journal versions if they exist.
  - Give theorem/section locations for Strassen87, KMZ and CFKLMPPS.

## 6. Summary table

| ID | Line(s) | Severity | Issue | Required? |
|---|---|---|---|---|
| P-1 | 8, 12, 109, 154 | E (blocking for submission) | drafting/audit artefacts | yes |
| B-2 | 306, 311, 325 | G | choice rule stated twice, at the end; restructure the Appendix B proof | yes |
| B-1 | 243-325 | G | undefined notions (owner cycle, child, sibling, leaves, killer route, orientation, protected) | yes |
| B-4 | 256, 263, 319 | G | "toggling argument" never stated; must cover cycles with other rank-2 edges | yes |
| B-5 | 249, 231, 308, 316, 327 | G | asserted steps to be proved | yes |
| B-3 | 231, 263, 288 | G | forward references; give a dependency order | yes |
| S5-1 | 12, 109, 117, 154 | E | inconsistent / stale status of Lemma F | yes |
| B-10 | 12 | E | abstract cites computations absent from the paper | yes |
| S2-2 / S2-5 | 16, 26 | G (literature) | Amanov–Yeliussizov hyperdeterminant; cap set, sunflower, barrier refs; Hillar–Lim | yes |
| S4-2 | 96 | G (literature) | novelty of Q(<2,2,2>) vs Strassen87 / BCS Ch. 15; GZ, DMZ unchecked by me | yes |
| (blocked) | – | – | ECCC TR25-131 could not be opened; check for overlap | yes |
| S4-5 | 94 | E | threshold paragraph contains an unproved "in particular" corollary; make it a proposition or delete | yes |
| S4-6 | 94 | E | SAT values must be reproducible; =12 for n=5 not verified by me | yes |
| S4-4 | 79 | E | border subrank only defined over algebraically closed fields | minor |
| S4-7 | 94 | E | BCLNWZ also re-proves the optimal bound | minor |
| S4-3 | 96 | E | polarised Segre tensor undefined / unmotivated | minor |
| S3-1, S3-2 | 54 | E | undefined n; vague family; rank_F | minor |
| B-6, B-7, B-8 | 175-180, 239 | E | reduction wording; one missing line; pattern vs coefficient steps | minor |
| B-9 | passim | E | notation clashes | minor |
| P-2..P-5 | 12, 32, 41, 110, 117 | E | abstract/labels/definitions | minor |
| S2-1, S2-3 | 26, 38 | E | explicitness of Det domain, input model | minor |
| S2-4, P-6 | 52, biblio | T | theorem locations; Dieudonné year | minor |
| SA-1, SA-2, S4-1 | 150, 106, 58/63 | T/E | small wording | minor |

**No fatal mathematical error found.** Theorems 1, 2, 6, 7, 8 and 10 and Corollary 3 are correct as stated. Lemma F's statement is plausible; its proof as written is not referee-checkable.

## 7. Prioritised list of required changes

1. Remove all drafting/audit language (P-1). Make the status of Lemma F consistent everywhere (S5-1).
2. Either restructure Appendix B as described in B-2, fixing B-1, B-3, B-4 and B-5, or downgrade Lemma F to a conjecture with documented computational evidence and move the proof to a supplement or a separate paper.
3. Add the related work: Amanov–Yeliussizov, the cap-set/sunflower/barrier references, and Hillar–Lim. Check novelty of Q(<2,2,2>) = 2 against Strassen87 and BCS Ch. 15, and check ECCC TR25-131.
4. Make the computational claims reproducible (S4-6, B-10), or delete them.
5. Turn the threshold paragraph (l.94) into a proposition with proof, or delete it. In particular, justify Q(<n,n,n-1>) <= n(n-1)-1.
6. Add precise theorem locations for Strassen87, KMZ (GR >= border subrank; §6), CFKLMPPS, and HSS (ECCC for 30/29, 23/22). Fix the Dieudonné year.
7. Remaining minor exposition: S2-1, S2-3, S3-1, S3-2, S4-1, S4-3, S4-4, S4-7, B-6 to B-9, P-2 to P-5, SA-1, SA-2.

## Appendix: reviewer computations

**/tmp/ref2/im.py** (pysat, CaDiCaL 1.5.3, sequential-counter cardinality). It encodes a maximum induced matching in supp<n,n,n>:
- pairwise distinct coordinates;
- for each non-chosen cell, not all three values covered.

Outputs:
- n = 3: K = 6 SAT, with the matching {(00,01,10), (02,20,00), (10,02,21), (11,10,01), (21,11,12), (22,22,22)}; K = 7 UNSAT.
- n = 4: K = 9 SAT, K = 10 UNSAT.
- n = 5: K = 12 SAT. K = 13 was not completed: the first combined run hit the 500 s timeout.
