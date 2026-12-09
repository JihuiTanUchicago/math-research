# Open problems and evidence gaps

## P0 source recovery

1. Retrieve the full five-step FPT proof and its audit trail. Match the
   five steps to the frozen outline and identify version discrepancies.
2. Retrieve the full unrestricted NP-completeness reduction, including the
   exact relative decision problem and the parameter accounting.
3. Recover the missing source proofs and exact definitions flagged in the
   theorem registry. Preserve original experiment scripts and outputs.

## Research questions on hold

- P versus NP remains the long-term objective and remains open.
- Is there a deterministic general \(2^{O(t^4)}\operatorname{poly}(n)\)
  proof with all five source steps independently verified?
- What is the precise effective obstruction dimension at \(t=1\)?
- What additional projection theorem would support the proposed \(t^3\)
  exponent? Its exact hypotheses require the original attempt.
- Explicit superlinear lower bounds and deficit classification remain
  unresolved in this archive.

## a-strength of direct sums (from R022–R026)

- Is \(s(T_{C_5}\oplus T_{C_5})\) equal to 5 or 6? Open after R025, R026.
  Remaining 5-product cases on 6-dimensional killers after R026, R027:
  radical 0 (two formless products) for all pairs, radical 2 with a vertex
  cover side. Then killers of dimension 7 to 10.
  Sub-question: for two non-cover killers, does
  \(P(B)=R_1R_2+R_3R_4\) have a solution with \(B\) nondegenerate
  (NOTES §6kr)? A negative answer would force a vertex cover side in
  every 5-product decomposition on a 6-dimensional killer.
- Additivity: is \(s(T_1\oplus T_2)=s(T_1)+s(T_2)\) on disjoint variables?
  CONJECTURE, no proof. Known instances: R024.
- 2+2 additivity for the strength-2 orbits A (166656), B (357120) of R088: is \(s(T_1\oplus T_2)=4\)? SETTLED by R091 [comp], round 512. Round 495 [comp]: no 3-pair
  decomposition with 6 independent forms on a split killer. Remaining: non-split killers of dim 6: (i) superspaces of split killers with zero reductions
  DONE in rounds 500-506 [comp], (ii) graph shapes (DONE rounds 507-508 [comp], solver-free) with c >= 3 incl. diagonal graphs; and decompositions with forms of rank <= 5.
- ADD-K2: is \(s(T+xuv)=s(T)+1\) for every cubic \(T\)? Known for \(C_5\)
  (R023) and \(\det_3\) (R024). Rounds 490/491 (R088, R089) [comp]: holds for ALL cubics
  in at most 7 variables. Next: 8 variables (31 orbits) or general 1+2, 2+2 sums.
- Flattening conjecture (strength form), see
  [ADDITIVITY](sources/claude-session/ADDITIVITY.md) §6.
- Independent audit of R025: an outside reimplementation of the case table.
- Unresolved inputs from the originating conversation: the definition of
  \(d(1)\) and the bound \(8\le d(1)\le10\); the text of the 3-SAT reduction.

## From the audit of R002 (round 309)

- Over \(\mathbb F_2\), does an affine space of alternating forms with all
  ranks at least \(2s\) have codimension at least \(s^2\)? Experiments for
  \(n=6\) (greedy search) and the exact case \(n=4\) agree with \(s^2\).
  A positive answer would replace \(q(d)\approx\sqrt{2d}\) by
  \(\lfloor\sqrt d\rfloor\) in R002 and improve the constants in R003 and
  R006.

## From the audit of R004 (round 311)

- Half-dimension lemma at the boundary: for \(T\in\ker\mu\) of rank
  \(2r\ge4\), can an \(r\)-dimensional subspace of its support consist of
  elements of rank greater than \(4r\)? Dimension \(r+1\) is impossible
  ([proofs/HALF_DIMENSION.md](proofs/HALF_DIMENSION.md)). A positive answer
  would be a counterexample candidate for the uniqueness threshold in R004.
  RESOLVED in round 312: impossible, by Lemma H4 of the same note.

## After the R008 audit (round 317)

- Independent review of the five notes listed in
  [proofs/FPT_SUMMARY.md](proofs/FPT_SUMMARY.md).
- Remove the \(\log t\): an explicit universal projection family into
  dimension \(O(t^2)\), or a different step 4.
  RESOLVED the same day by the alternative construction
  ([proofs/FPT_STEP4_ALTERNATIVE.md](proofs/FPT_STEP4_ALTERNATIVE.md)).
- Recover the original proofs to compare routes.

## Hardness side (round 323)

- With R029 available, NP-hardness of strength would follow from
  NP-hardness of strength modulo \(\{\sum A_iC_i\}\). A direct MinRank
  correspondence fails
  ([proofs/HARDNESS_ROUTE_NOTES.md](proofs/HARDNESS_ROUTE_NOTES.md)). Open:
  a family of instances with provable value of \(\sigma_{\rm mod}\) and a
  hard underlying combinatorial problem; or recovery of the original
  reduction of R007.

## Claim X (round 324): the missing step of an independent NP-hardness proof

- If \(Q_G\equiv RR'\) modulo the edge ideal \(I\) (notation of
  [proofs/GRAPH_STRENGTH_MOD_IDEAL.md](proofs/GRAPH_STRENGTH_MOD_IDEAL.md)),
  is the complement of \(G\) 3-colourable? With R029 and R031 a positive
  answer gives NP-completeness of deciding \(\sigma(Q)\le t\) by a reduction
  from 3-colourability. More generally: is
  \(\sigma_{\rm mod}(Q_G)=\operatorname{mr}(G)/2\)?
  Note (round 326): NP-hardness no longer depends on this question; see
  proofs/HARD02_CLIQUE_HARDNESS.md and its audit.


## Recovery update (originating conversation, 2026-11-29)

- R006 residual definitions, sharp probe threshold and full paired-plus-radical proof: RECOVERED in [R006_SHARP_FORCING](proofs/R006_SHARP_FORCING.md). Pending independent audit.
- R007 local rank-one modules, anchor rigidity, reverse guard argument and full linear-parameter reduction: RECOVERED in [R007_LINEAR_HARDNESS](proofs/R007_LINEAR_HARDNESS.md). Pending independent audit.
- Independent alternative NP-hardness proof: RECOVERED in [HARD02_CLIQUE_HARDNESS](proofs/HARD02_CLIQUE_HARDNESS.md).
- R002 external theorem's field hypothesis: published abstract of Quinlan (2011) explicitly covers arbitrary fields. No unresolved field-size restriction on this cited dependency.
- Do not continue redundant hardness parameter optimization or search for a new NP-hardness route unless a concrete flaw is found. Retain existing failed approaches as historical evidence. Prioritize independent audit, originality review and algorithm-side work. The earlier P0 hardness source-recovery entries now refer to the historical state; exact verbatim historical sources are still not claimed recovered.

## Active explicit exterior lower-bound problem

The current research objective is a polynomial-time explicit quartic family over F_2 with σ(Q_n)=ω(n). Phase A initial literature review and Phase B pilot are recorded in [EXPLICIT_LOWER_BOUNDS_PHASE_A.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md). S4 and XOR planes are excluded as superlinear targets by proved linear upper bounds. Complete two-product decisions for the n=8–10 cyclic AP candidates; seek additional explicit candidates outside LB04's low-cardinality pair-color class. Do not extrapolate finite gaps. All SAT/ALG research and hardness/FPT optimization are frozen; no deadline or ETH hypothesis.

## Phase B second batch status

See [EXPLICIT_LOWER_BOUNDS_PHASE_B.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md). Exact σ of XOR8, XOR9 and AP8 is now 2. Remaining AP9 [2,3], AP10 [2,4], XOR10 [2,3] are not decided exactly. Common-factor disjoint triples give an unbounded gap from quartic h_gamma but only linear strength; historical Theorem M already proves it. LB06 generalizes the certificate to nonzero residuals. LB07 eliminates natural pair-sum compression of odd cyclic AP, not all O(n) decompositions. Seek a dense explicitly specified candidate outside known linear-strength classes and pursue lower bounds within the exterior-only scope. No new graph-strength research line, SAT algorithm line, or hardness/FPT optimization.

- (round 329) Phase B: the n = 8 cases are settled (σ = 2, R032). Open: t = 2 for cyclic AP at n = 9 and for XOR at n = 10 (own solver undecided in 120 s).

## Phase C first target: symmetry-breaking cancellation

Q_p=Σ_{a,b} x_a y_b z_{a+b} w_{a+2b}, over F_2, has p≤σ≤p² and h_gamma≤p−2. For G the code translation group, individually invariant balanced components have exact minimum rank sum p²; invariant lifts have half-rank≥p²/6. The obstacle is that averaging arbitrary lifts may inflate rank; even a monomial orbit spans all p² terms. Quantify cancellation among noninvariant components without assuming that minimal lifts inherit symmetry. The full-flattening-only strategy is ruled out by LB08. See [proofs](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md). Phase B AP9 [2,3], AP10 [2,4], XOR10 [2,3] remain open; nine more solver branches timed out. No superlinear ordinary bound proved.

## Phase C second target: escaping the canonical factor space

See [LB12–LB14](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md). Ordinary p≤σ(Q_p)≤(p²+1)/2; exact minimum within S=span(F_c,B,D) is (p²+1)/2. Quantify changes to the forced W-block when outside factor directions are added. For arbitrary lifts, off-code and Fourier-charge tradeoffs are necessary but not sufficient to establish superlinear strength. AP9/AP10/XOR10 remain [2,3], [2,4], [2,3]; no new exact unrestricted values.

## Phase C third target: simultaneous multidegree residuals

[LB15–LB16](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md) show that substantial structured space expansion does not reduce rank, but that rank-two errors can acquire quadratic rank under rectangle reshuffling. The general rank-drop conjecture remains open. Investigate simultaneous constraints on shared deviations; do not estimate reshuffled residual ranks separately. No unrestricted superlinear bound, and AP9/AP10/XOR10 remain unresolved.

- (round 332) Is \(\sigma(Q_3)\) equal to 3 or 4? What is \(\sigma(Q_5)\) (between 5 and 25)? Is there a general construction with \(O(p)\) products for \(Q_p\)? The four-product witness for \(Q_3\) is not multihomogeneous.

## Phase C fourth batch priority

[LB17–LB18](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md): exact k=1 projected-fiber classification for selected cross block at p=3; with P={2,4}, only nine monomials and all-ones remain [4,5]. Other placements have larger projected-rank loss, not necessarily actual rank loss. Ordinary Q3∈[3,4] by R034; exact t=3 decision is highest priority. Investigate structure of the non-multihomogeneous four-product witness and actual simultaneous constraints, not dimension-percentage metrics. No general superlinear result.

## Phase C fifth batch

[LB19–LB21](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md) exclude rank-six Q3 lifts sharing at least three dimensions with the R034 support; any successful rank reduction from that lift needs a kernel correction of rank at least ten. The cases with support intersection 0,1,2 remain open, as does a general O(p) construction. Avoid repeating low-rank local walks or treating dimension of an allowed factor space as evidence of global progress. Three new solver variants returned UNKNOWN; ordinary Q3∈[3,4].

## Phase C sixth batch

[LB22–LB24](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md) exclude all rank-six Q3 lifts with support intersection ≥2 with the known witness U. Of 255 nonzero shared lines, f0+f1 is excluded by group projection; the remaining lines and disjoint supports are not decided. New global condition QABC=0 on any rank-six support is the next promising direction. Do not interpret the number of local intersection cases excluded as a percentage of the global problem. The general MDS superlinear lower bound and O(p) construction both remain open.

## Phase C seventh batch

[LB25–LB26](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md) rule out zero pure lifts under any whole-group deletion for hypothetical rank-six Q3 lifts. Resolve rank-two projected kernel lifts first, then ranks four and six. κ remains 4 or 5; ordinary sigma(Q3) remains 3 or 4. No general superlinear lower bound.

## Phase C eighth batch

[LB27–LB28](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md) leave only projected dimension/rank (5,4) and (6,6) for each group deletion of any rank-six Q3 lift. Classify rank-four kernel lifts, then test simultaneous degree-one and higher constraints. κ remains 4 or 5, and ordinary σ(Q3) remains 3 or 4. No general superlinear lower bound.

- (round 335) \(\sigma(Q_3)=3\) or 4. Equivalent form: is there a 3-product decomposition of \(Q_3|_{x_2=0}\) (11 variables; these exist) with factor space \(U\) such that \(\iota_{x_2}Q_3\in U\cdot V'\)? See proofs/Q3_STRENGTH_STATUS.md.

## Phase C ninth batch

[LB29–LB31](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md) reduce the rank-four pure kernel to a hyperplane in W, but its orientation and the fifth pure factor are not enumerated. Need complete lists of compatible pure data for r341.py in cases (5,4),(6,6); the latter need a different argument because rank-six kernel support may fill W. No decision of sigma(Q3) or unrestricted superlinear bound.

## Phase C tenth batch

[LB32–LB33](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md) leave 210 contraction pairs (12 orbits) for b=0 in case (5,4). Need handle dimension-two projected space D, b≠0 using round 337 gauge, and rank-six pure kernel case (6,6). No ordinary sigma(Q3) decision. No extrapolation from structural-case counts.

## FROZEN Q3 / ACTIVE R034 construction

3 ≤ σ(Q₃) ≤ 4，倾向 4；已排除交叠维数 ≥ 2 的情形、秩零与秩二纯 lift、秩四纯核 b = 0 分支的三维收缩像；剩余情形见归档。The remaining Q3 cases are frozen, not active targets. [R034 generalization](proofs/R034_GENERALIZATION_01.md): p²/3+O(p) explicit upper bound, but O(p^1.5) or O(p) remains unresolved. Seek a construction with more rows per orbit or multiple gadgets sharing an orbit. Q_p is still a candidate for superlinear strength; a subquadratic upper bound alone would not disprove that. Exact second original four-product witness needs recovery from collaborator logs; do not fabricate it.

- (round 341) Problem (\(\star\)) of proofs/R034_GENERALIZATION_CLAUDE_01.md: subspaces on the lines of three parallel classes of \(\mathbb Z_p^2\) with \(e_{i+j}\) in the sum at every point; is the minimum total dimension \(\Theta(p^2)\)? It equals the balanced rank of \(Q_p\) for decompositions invariant under a translation subgroup of order \(p\) fixing a variable group.

- [R034 code variants](proofs/R034_GENERALIZATION_03.md): harmonic obstruction is proved only for the existing three-monomial pure template; other support patterns not tested per latest owner directive. Row-subform lower remains p for k≥2. Retain original code as candidate; nonharmonic λ=3 is a comparison not a certified harder family. No asymptotic strength classification.

- [Wide nonharmonic test and exact harmonic row result](proofs/R034_GENERALIZATION_04.md): both pure factors of 3–4 terms still lack exhaustive coverage classification. Nonharmonic λ=3 co-primary; compare its two-row strength and seek explicit coefficient <1/2. Harmonic two rows have strength p, so uniformly positive row increment starting at k=1 is false. Harmonic three rows p5 ∈[5,7]. No Q3 decision work.

- [Two-row compatibility](proofs/R034_TWO_ROW_COMPATIBILITY_02.md): only active target is unrestricted nonharmonic two-row strength [p,p+1]; p7 lambda3 is the first genuine instance, p5 already exact 5. Beyond LB41 must allow multi-monomial pure factors, pure-product cancellations, or cancellations across row coefficients. Other branches remain frozen. The [spectral pricing note](proofs/VP_VNP_TRANSFER_NOTE.md) limits the direct uniform certificate but not all spectral techniques.

- (round 345) Problem (\(\star\star\)) of proofs/INVARIANT_LOWER_BOUND.md: balanced rank of \(Q_p\) for decompositions invariant under a translation subgroup of order \(p\) fixing no variable group: between \(p\) and \(O(p^2)\).

## Three-rows conjecture for orbit products (round 362)

For the translation \(g\) fixing the \(x\)-group and products \(A_iB_i\) with factors linear in \(x\) plus pure: do \(k\) products per orbit cover at most \(3k\) rows of \(Q_p^{(\lambda)}\)? Proved: rows \(\le\) number of cross-type pure monomials. Evidence: exhaustive single products at p = 5, exhaustive four-monomial spokes at p = 11 (proofs/R034_GENERALIZATION_CLAUDE_01.md sections 4, 15). Also open: tiles for infinitely many N (R044).

Update (round 413): k = 1 with a monomial P' is proved (R062: at most 3 rows for every P; R063: at most 2 for non-harmonic lambda). Open: k = 1 with general P' (|P'| = |P| = 2 is R059), and k >= 2. Round 418: partial reduction for a sharing binomial P' (section 72). Round 429: two products (monomial P'_i, |P_i| <= 4, p = 11): at most 5 rows for lambda = 3 (the R040 gadget), 6 for lambda = 2 (section 83). Round 430: refined conjecture for non-harmonic lambda: k products cover at most 3k - 1 rows (search: 2, 5, 8 for k = 1, 2, 3 at lambda = 3, matching hub-and-spokes; section 84). Round 431: false at special primes (p = 13: two products cover 6 rows for lambda = 3, 5, 8, where lambda^2+lambda+1 or lambda^2+1 vanishes mod p); restated for sufficiently large p (section 85). Round 437: six-row pairs also at p = 11 (exhaustive scan, r442.py); the 3k - 1 evidence is withdrawn (F026); open whether six-row pairs exist for all large p (would give leading constant 1/3 for lambda = 3). Rounds 438-439: none in the family at p = 17 (exhaustive) and p = 19 (99 %); they look like small-prime coincidences (3^2+2 = 11, 3^2+3+1 = 13). Round 422: map of the single-product theory in section 76 (proved: monomial P' or monomial P, any other side; |P'| = |P| = 2; normal form for a two-type sharing binomial P').

Update (round 387): one product with P' a monomial and |P| <= 2 is settled for all primes (R054: <= 3 rows, <= 2 unless lambda harmonic). Next case: |P| = 3 and general P'. Update (round 388): |P| = 3 share1+pair case proved (R055a); share3 open for general p, reduced to the heredity conjecture (rows of a share3 product are covered by a sub-product of <= 2 monomials; verified p = 11, 13). Update (round 389): share3 proved (R056); |P| <= 3 with P' a monomial is settled for all primes. Next: P' of two monomials, then k products (three-rows conjecture). Update (round 390): |P'| = |P| = 2 gives at most 2 rows for p <= 29 (R057, computational, 12(p-1) extremal configurations); proof for all primes open. Update (round 391): reduced to (C1) one row per grounded component and (C2) a non-sharing pair covers at most one row (section 45). Update (round 406): |P'| = |P| = 2 proved for all primes (R059). Note: the three-rows conjecture is trivial when the pure parts have at most 3k monomials in total; it is a statement about large pure parts. Update (round 392): one product with |P| = 4 (p = 11), 5, 6 (p = 7) sharing monomials, and hill climbing with |P| <= 6 at p = 11: never more than 3 rows (2 for lambda = 3); |P| = 6 at p = 7 gives only 1 row (section 46). Update (round 453): single-product status. Proved (PENDING AUDIT): P' a monomial, any P: <= 3 rows, <= 2 non-harmonic (R061-R063); |P'| = |P| = 2 (R059); P' = s(x+y) in three groups with P = sigma(x+y) + sL + eps xy: sigma empty (R066), 2 <= |sigma| <= p-2 (R065), |sigma| = |L| = 1 (R067), |sigma| = 1 and |L| = 2 (R071): <= 1 row non-harmonic, <= 2 harmonic; lemmas R068 (X-group support) and R070 (S-group support, eps = 1) hold for every L. Open: |sigma| = 1 with |L| >= 3, and the coupled chain cases in general; the k-product conjecture itself. Update (round 457): conjecture: for P' = s(x+y), P = sigma(x+y) + sL + eps xy with |sigma| = 1 and |L| >= 3 the product covers at most one row for every lambda (every second unit is an S-move of K0). Evidence: |L| = 3 exhaustive at p = 7 (all assignments) and p = 11 (two assignments), |L| = 4 at p = 7 (one assignment); lemmas R068, R070, R072 (sections 108-111).

## Unrestricted nonharmonic two-row strength

For p=7 and lambda=3, the exact strength remains 7 or 8. The fixed-lift single-row block decomposition conjecture is refuted at every pure projection dimension by [LB42](proofs/R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md). The unrestricted seven-product solver timed out; retain the full interval.

## LB34 minus one for all primes (round 379)

Prove \(\sigma(Q_p)\le(\lfloor p/3\rfloor+1)p+\lfloor p/3\rfloor+1\) for all primes \(p\ge7\). Verified for 7 <= p <= 43 (R049); the saving uses a four-monomial change of rows 0, 1 (p = 1 mod 3) or a change of rows 0, 3, p-2 (p = 2 mod 3). Section 32 of proofs/R034_GENERALIZATION_CLAUDE_01.md.

Update (round 380): LB34 minus one is proved for p = 1 mod 3 (R050); for p = 2 mod 3 a closed form is verified for 11 <= p <= 59, hand proof pending.

Update (round 381): LB34 minus one is proved for all primes (R050). Open: LB34 minus two (p = 5: impossible within LB34's pure parts, r393 UNSAT; p = 7 and 13 within R050's pure parts UNKNOWN; restricted row sets near the second chain end UNSAT).

- Round 468: OPEN_PROBLEMS-relevant: quartic strength hardness (S_{2,2}) now claimed (R082, PENDING AUDIT); membership of str over C in NP not addressed.

- Round 473: open: is full quartic strength (Schmidt rank, allowing linear*cubic products) NP-hard? R082/R083 cover only S_{2,2}.

- Round 474 (full strength): equivalent to robustness S_{2,2}(f|V') >= t+1-a on NO instances (R084); open.

- Round 480: FPT for S_{2,2} over F_q open (F029).

- (round 517) Direct-sum additivity does not amplify the t vs t+1 gap of R007/R082 (ratio unchanged); full-strength hardness needs restriction robustness (R085), not additivity. See proofs/ADDITIVITY_VALUE_CLAUDE.md.

- (round 524) k-slice strength S_{d-k,1^k} over any field for k+1 <= d <= 2k-1 (incl. d = k+1, products of d linear forms = Chow-rank type): complexity open; the hitting-set copy method needs d >= 2k.

- (round 528) Is the product (Chow) rank of every 3-tensor, viewed as a set-multilinear cubic, equal to its tensor rank (over finite fields)? Would give NP-hardness of Chow rank of cubics (F034). Equality holds on all 2x2x2 and all 2x2x3 tensors over F2, and on sampled 2x3x3 tensors (rounds 527, 532).

## C537: partition rank of the copy tensor (round 537) [proved in round 538 as R094]

For a 3-tensor T3 let C(T3) = sum T3_abc x_a y_b z_c w_c. Proved prk(C(T3)) <= sr(T3) and equality whenever a minimal decomposition avoids terms l(w)R(x,y,z) with l(all-ones) != 0. Conjecture prk(C(T3)) = sr(T3) (no counterexample in 320 exact F2 instances, n <= 4). Would give NP-hardness of 4-tensor partition rank. See proofs/SLICE_STRENGTH_FQ_CLAUDE.md, round 537.

## C540: strength of the copy polynomial (round 540)

F_T = sum T_abc x_a y_b z_c w_c. Proved str(F_T) <= sr(T) <= 6 str(F_T). Conjecture str(F_T) = sr(T) (exact F2 SAT: 123 instances, n <= 3). Would give NP-hardness of strength for degree-4 multilinear polynomials. Related: inapproximability of slice rank via antichain relabelling of hypergraph vertex cover would transfer to partition rank by R094.

## C543: partition rank on pair-injective antichain supports (round 543) [partly settled: R097 proves prk = cover when some 3-projection is an injective antichain; open beyond]

If the support of a 4-tensor is an antichain and every pair projection is injective, is prk equal to the slice covering number? Exact F2 evidence: 177 instances (random, Reed-Solomon type, maximal antichains of two further codes mod 5; covers up to 5), no counterexample. Round 545: one-split case proved (R096). Round 544: the Sawin-Tao pivot argument breaks because box pivots in the pair grid are not bounded by dimension (non-total product order) and mixed splits are not killed by one contraction. Antichain alone (F035) and rectangle-free projections (F036) are not sufficient. A case of Karam's Question 5.2 (arXiv:2311.03344).

## C546: two-split covering (round 546) [R097 covers the subclass with an antichain 3-projection]

If the support of a 4-tensor is an antichain both for (lex(x1,x2), x3, x4) and for (lex(x1,x3), x2, x4), does every decomposition into slice terms and (2,2) terms of splits {12|34} and {13|24} need at least slice-cover-many terms? Exact F2 evidence: 130 supports, no counterexample. R096 is the one-split case.

## C549: quartic strength on R097-type supports (round 549) [special case of Question 6.1 of arXiv:2607.21015]

For a set-multilinear quartic whose support has an injective antichain 3-projection, is str = slice covering number? (R098 proves the cubic analogue.) Exact F2 evidence: 60 supports (n = 2). The degeneration argument of R098 needs a linear factor; quartic products G H with deg G = deg H = 2 are the obstacle.

## C565: geometric rank on antichain supports (round 565) [FALSE in general (F038, Levi-Civita); refined to C576: generic coefficients] [proved for the R100 graph instances (R103) and for the private-vertex/matching class (R107)]

Is GR(T) = slice covering number for 3-tensors with antichain support? Evidence: 41 point-count estimates (n = 3, 4, R100 graph instances). Would transfer R100-R102 hardness/inapproximability to geometric rank.

## C572: subrank of the graph tensors (round 572)

Is Q(T_G) = nu(G) (matching number) for the R100 graph tensors? Proved: nu(G) <= Q(T_G) <= VC(G). F_2 SAT: equality with nu on 5 small graphs. Hardness of subrank in general remains open.


## C576: geometric rank for generic coefficients (round 576)

For an antichain support and generic nonzero coefficients, is GR = slice covering number? True on the private-vertex/matching class for all nonzero coefficients (R107) and whenever Z contains a class member with the same cover number (R108, about 90 percent of random supports); point counts support it on the remaining tested supports. Fails for special coefficients (Levi-Civita, F038).


## C580: asymptotic geometric rank of graph tensors (round 580)

For the R100 graph tensors, is lim GR(T_G^n)^{1/n} equal to Q~(T_G) = 2^{max_P min_i H(P_i)} (as for slice rank on tight tensors, CVZ)? For the 4-edge path tensor: is GR(T (x) T) = 6 (lower bound 6 from an induced matching; Q~^2 = 8)? A positive answer would show asymptotic GR is polynomial-time computable on a family where GR is NP-hard (R103, R110).

C580 settled by R111 (round 581). Remaining: closed form of h*(G); conjecture h*(C_{3k}) = log2 k + h(1/3) (verified k <= 6).

## C582: approximation hardness of SR / GR of fixed tensor powers (round 582)

Is SR(T^{(x)2}) (or GR) of tight 0/1 tensors NP-hard to approximate within a constant? Padding (R112) gives only exact hardness. Data: SR(T_G^2) is not a function of VC and |E|.

## C584: subrank of direct sums of W (round 584)

Is Q(W^{(+)k}) = k for all k over every field? (W = triangle graph tensor.) Known: Q(W) = 1, Q_F2(2W) = 2, Q_F2(3W) = 3; upper bound 1.89k from quantum functionals; subrank is not additive in general (Derksen-Makam-Zuiddam). A special case of C572 (disjoint triangles).

C584 update (round 585): reduced by R113 to Q(<r> - S) >= r - 1 for restrictions S = p1 q0 s0 + p0 q1 s0 + p0 q0 s1 of W with p0, q0, s0 of pairwise disjoint supports (true over F2 for r <= 4).

## C593: Chow rank of cubics (round 593)

Is the Chow rank S_{1,1,1} of cubic forms NP-hard (Brand-Kaski-Wang Remark 1)? Known: R(T)/6 <= Chow(f_T) <= R(T) for block-trilinear cubics; a gadget forcing each linear factor into a single block would give Chow(f_T) = R(T) and transfer Hastad.

## C594: block Comon conjecture in degree 3 (round 594)

Chow(f_T) = R(T) for all 3-tensors T (block-trilinear cubic f_T)? True on 10 small F2 cases and W over F3. Implies NP-hardness of Chow rank of cubics over finite fields via Hastad. Known general gap <= 3! = 6 (homogeneous vs set-multilinear depth-3).

C594 update (round 596): Jordan pencils n = 2, 3 satisfy Chow = R over F2; Chow(f_T) = min r with T = sum of r 3x3 permanents (columns in blocks) plus vanishing of the other block components; R <= 4 Chow in characteristic != 2 (Glynn).

## C597: subrank of hypergraph tensors with private indices (round 597)

Q(T_H) = nu(H) (matching number) for k-partite k-uniform H plus a private index per edge? 16/16 F2 cases (k = 3). Would give NP-hardness of subrank (3DM) and Omega(k/log k) inapproximability. Known: nu <= Q <= GR = VC <= k nu. Generalizes C572 (k = 2).

## C598: term-rank inequality for subrank (round 598)

Is Q(S) <= nu(supp S) for every order-k tensor S (nu = maximum set of support elements pairwise distinct in all coordinates)? Classical for matrices (rank <= term rank). 100/100 random F2 checks for order 3. With R118 it implies C597 and hence NP-hardness of subrank.
C598 is FALSE in characteristic != 2 (F045): the structure tensor of F[Z/2] has intersecting support (nu = 1) and subrank 2. Open in characteristic 2 (100 F2 checks, no violation). C597 survives (Q(T_H) = 1 for that H over F2 and F3).

C597 update (round 599): exact reformulation: Q(T_H) = max q with vectors u^f_v in F^q such that every e_j^{(x)k} (j <= q) lies in span{(x)_f u^f_{v_f(e)} : e in H}. C598 over F2 (0/1 tensors, sufficient for C597 over F2): 341 further checks, no violation.

C597 PROVED by R119 (round 600): Q(T_H) = nu(H). Remaining: hardness of subrank of order-3 tensors (C572 is polynomial-time if true).

## C604: border rank hardness via GR (round 604)

Find a family with GR = VC (lower bound for border rank) and border rank <= VC + c (explicit degenerations). Would answer the open complexity of border rank.

## C610: deciding whether a TENSOR is tight or oblique (round 610)

Support-level tightness is polynomial (R122). Is it NP-hard to decide whether some basis makes a given tensor's support tight (or oblique)?
C610 update (round 611): tightness of a tensor is in RP (R123). Remaining: complexity of deciding obliqueness or freeness of a tensor (no geometric characterization known, CGLV Problem 1.2).
C610 update (round 613): support-level obliqueness NP-complete (R124); tensor-level obliqueness/freeness still open.

## C614: tensor-level obliqueness on R124 instances (round 614)

For generic coefficients on an R124 support, is T_Phi oblique only if the NAE formula is satisfiable (i.e. every antichain basis is monomial-equivalent to the given one)? Would make obliqueness of tensors NP-hard.

## C620: hardness of symmetric subrank (round 620)

For S_H (symmetrized hypergraph tensor, char >= 5): nu(H) <= Q_s(S_H) <= psi(H) (singular-locus bound). Is Q_s(S_H) = nu(H)? Would give NP-hardness of symmetric subrank (order 4).
C620 is FALSE over C (F050): Q_s(S_H) >= 2 for a single hyperedge.

## C627: combinatorial formula for subrank of tight 0/1 3-tensors (round 627)

F052 shows Q != nu at order 3, and triangular extra cells already break the diagonal (e000+e111+e222+e012 has Q = 2). Observed nu_ind <= Q <= nu on 63 random F2 cases, Q = nu_ind in 62 (one case nu_ind = 2 < Q = 3 = nu). Find the invariant; if it is NP-hard on tight supports, subrank of order-3 tensors is NP-hard.
C627 update (round 628): Q = nu_ind in 239 of 240 random F2 tight supports; the single exception comes from merging two pendant cells that share one coordinate (a1+a3 makes (1,3,1)+(3,0,1) a rank-one slice). Refined question: is Q = induced matching number of the support closed under pendant merges? Missing ingredient: an order-3 upper bound of induced type.
C582 update (round 631): sr(T_H^{(x)2}) = tau(H^2) for simple H with private indices; tau(H x H') >= max(tau nu', nu tau') proved; tau(H^2)/tau^2 ranges over [<1, 1.5] in small cases (F054). A gap transfer needs hard instances with tau = nu and a minimum cover inside one part (then tau(H^2) = tau^2 exactly).

## C636: largeness of near-maximal geometric rank over a fixed finite field (round 636)

Is Pr_T[GR(T) < (1-eps) n] = o(1) for uniformly random T in F_q^{n x n x n}, q fixed (GR over the algebraic closure)? Known: AR over F_q and over F_{q^j} (j prime <= n) is near-maximal with high probability (R131, R133), but AR can exceed GR when top components of V(T) have no points over the field used (Frobenius orbits, large degree). Over q >= q0(n) a Schwartz-Zippel argument would work once an explicit polynomial vanishing on {GR <= (1-eps) n} of controlled degree is found. Needed to complete the natural-proofs statement R130 for GR.
C636 update (round 637): solved for q >= q0(n, eps) (R134, Schwartz-Zippel on a universal resultant system; degree D(n, eps) huge). Fixed q remains open; obstruction: Lang-Weil needs Q = q^j >= 2^{O(n)} with j divisible by Frobenius orbit sizes of top components, while the bias bound R133 covers only j <= n prime.
C627 update (round 639): on bipartite-sum supports (a_u + b_v mod p) Q > nu_ind in 43 of 117 F2 cases, 42 of them non-tight; so the conjecture must be restricted to tight supports (about 270 tight cases, 2 exceptions). experiments/s22/r639_bip.py, r639_tightchk.py.
C627 update (round 640): threshold 2 PROVED (R135): on tight supports Q >= 2 iff nu_ind >= 2, via the slice/star structure lemma. Next: Q >= r iff nu_ind >= r?
C627 update (round 641): FALSE in the induced-matching form at r = 3 (F055, every field, cancellation of two extra cells sharing one coordinate). Open: the right invariant (signed/cancellation-closed matchings), and whether it is NP-hard on tight supports.

## C642: subrank of degree-2 tight 3-tensors (round 642)

For tight supports in which every coordinate value lies in at most two cells, is Q = nu_ind (largest independent set of the 3-edge-coloured cell graph that surrounds no degree-3 vertex)? 1090/1090 random F2 cases agree (804 with Q >= 3); degree 3 fails (F055). Is this non-surrounding independent set problem NP-hard on the realisable graphs? Both together would give NP-hardness of order-3 subrank.
C642 update (round 643): nu_ind on degree-2 tight supports = |V| - (degree-3-total vertex cover) of the cell graph; claw-free cell graphs are polynomial; subdivision reductions reproduce the problem. Hardness open.
C642 update (round 644): the complexity side is PROVED (R136: nu_ind NP-hard on degree-2 tight supports). Order-3 subrank hardness now reduces exactly to C642 (Q = nu_ind on degree-2 tight supports), which holds on 1090/1090 random F2 cases.
C642 update (round 645): proved for bipartite cell graphs without degree-3 cells (R137). C642 implies C584 (Q(W^{(+)k}) = k), since the triangle cell graph is W; F2 data: Q = alpha for C5, C7, C3+C3, C3+C3+C3, C5+C3.
C584 update (round 645): now also needed for C642 (order-3 subrank hardness).
C584 update (round 646): Q(W (+) W) = 2 also over F3 (one-hot SAT); Q(C5-tensor) = 2 over F2 and F3. Proof for all fields open; slice-type bounds give only k + 1 for odd cycles.

## C647: star lemma (round 647)

For every field, r and star S = u(x)u'(x)w + u(x)v'(x)w' + v(x)u'(x)w', is Q(<r> - S) >= r - 1? Proved unless u, u', w' are nonzero with pairwise disjoint supports; no failure in 1362 F2/F3 tests (exhaustive for the disjoint case at r = 3 over F2). It implies Q(W (+) A) <= Q(A) + 1 for all A, hence C584 (Q(W^{(+)k}) = k), the W-part of C642.
C647 update (round 648): FALSE over F2 at r = 5 (R138, F056). C584 itself remains open (Q(W+W) = 2 over F2, F3).

## C650: superadditivity with W in characteristic 0 (round 650)

Is there A over C (or Q) with Q(W (+) A) = Q(A) + 2? R138 gives one over F2 (Q(A) = 3, Q(W (+) A) = 5); in characteristic 0 the same A has GR >= 4 (analytic rank 4.13 at p = 17), so the F2 proof does not transfer. Natural certificate wanted: GR(A) = r - 2 with A = <r> - (image of W).
C642 update (round 652): single odd cycles with colour counts (1,k,k) proved (R139); balanced colourings (Q = k over F2 for C7, C9) and direct sums remain open (F057).
C584 update (round 655): k = 2 PROVED over every field (R140, one-shot slice-space argument). Open for k >= 3.
C584 update (round 656): Q(W^{(+)3}) = 3 over F2 (SAT). Isotropic-subspace splitting lemma recorded as a step toward k >= 3.

## C663: claw-deletion lemma (round 663)

Supports with every coordinate value in <= 2 cells; a centre is a cell with no private value. Is Q(T_Z) <= max over cells y sharing a value with the centre z of Q(T_{Z-y}) (same coefficients, any field)? By R144 this is equivalent to C642 on supports whose centres are pairwise non-adjacent. Holds on 35/35 F2 instances (r663_claw.py), including non-tight ones. Two further needs for order-3 subrank hardness: (a) a proof of the lemma (substitution fails, F059; the claw slice-space argument of round 662 is the r = 3 case), (b) an NP-hard family for nu_ind with non-adjacent centres (the R136 gadgets have centre-centre edges at the attachments; a naive pendant attachment loses the clause constraint).
C642 note (round 663): tightness is essential: non-tight degree-2 supports with Q_F2 = nu_ind + 1 exist, e.g. {(2,1,1),(3,4,0),(3,0,0),(4,2,1),(4,3,4),(1,2,2),(1,0,3),(2,4,3),(0,1,2)} (Q = 4, nu_ind = 3).

C663 update (round 664): piece (b) is harder than expected (F060): uniform subdivisions of cubic multigraphs are polynomial or always reach the natural bound (nu_ind = |E| + P(K), P(K) = n/4 on 120/120 random cubic K). Open: is nu_ind polynomial on Z_cl? If yes, the R144 route needs an extension of C663 to adjacent centres.

## C665: local lemma L* (round 665)

For tight supports with every value in <= 2 cells and a centre z (no private value) having a non-centre neighbour: is Q(T_Z) <= max over y in N(z) of Q(T_{Z_y}), where Z_y = Z - y for non-centre y and Z_y = Z - {y, z} for centre y? By R145 this is equivalent to C642 on the class containing the R136 instances, so it alone implies NP-hardness of order-3 subrank. Contains C663 (all neighbours non-centres). F2: 61/61 tight cases with adjacent centres (r665_lstar.py); fails on non-tight supports exactly where Q > nu_ind, so tightness must enter the proof.
C663 update (round 665): superseded by C665 (R145 handles adjacent centres, so the search for hard instances in Z_cl, F060, is no longer needed).

C665 update (round 666): the observed non-tight failures all have two cells sharing two values; but linearity alone is not enough for all-centre components (F061: Wagner-graph support, nu_ind = 2, Q = 3 over F2 and F3). Refined question: does L* (equivalently C642, via the proof of R145, which never uses tightness except through the base case R143 and the class) hold for linear value-degree-2 supports whose components each contain a non-centre? No counterexample in 186 linear non-tight + 63 tight random cases. If yes, the proof of L* only needs linearity plus a non-centre in each component.

## C667: clause-covering lemma (round 667)

On the R136 gadgets, substitution with a free choice of covering cell fails only at clause cells (r667_good.py: all cycle and attachment cells are good on 27 gadgets; bad clauses lose exactly 0). Question: if a gadget (or a value-deleted sub-gadget) Z satisfies Z >= <r> with r > nu_ind(Z), is some diagonal index covered by a non-clause cell in every patterned decomposition? Together with goodness of non-clause cells on sub-gadgets this would give Q = nu_ind on the gadgets directly, hence NP-hardness of order-3 subrank, bypassing L*.

C667 update (round 668): CLOSED negatively as a pure substitution route (F062: the certified invariant mu is 7 > nu_ind = 6 on the one-clause gadget and 3 > 2 on a claw; isolatable claws make the excess unavoidable). Any proof must combine substitution with a claw-specific one-shot argument (L*, C665).

## C669: claw additivity (round 669)

Is Q(claw (+) X) <= Q(X) + 2 for every X (claw = e000 + e011 + e102 + e220)? Proved when, in the restriction, the claw centre covers a diagonal index (pivot lemma, round 669 notes). With it, the rigorous hybrid bound (substitution + slice covering + split rule, r669_hybrid.py) would absorb isolated claws; currently it gives 5 for claw (+) claw (nu_ind 4) and 7 for the one-clause gadget (nu_ind 6). Q(claw (+) claw) >= 5 over F2 unresolved by SAT in 9 minutes.

C669 update (round 670): equivalent to the claw lemma: Q(<r> - C) >= r - 2 for every claw-patterned C (C = a(x)b(x)g + a(x)b2(x)g2 + d(x)b(x)e + z(x)h(x)g). Proved when one of the four kill triples (a,b,g), (a,h,e), (d,b2,g), (z,b,g2) has two vectors with intersecting supports, or two coordinates carry a vector of every cell. F2 tests: no failure in 158086 (r = 4) + 5123 (r = 5) random images and 1580 certificate-free sparse images (r = 5, 6).

C669 update (round 671): projection certificates are not enough (705 uncovered hard sparse F2 cases, all still with Q(<r> - C) >= r - 2); the missing mechanism is merge-cancellation of two surviving cells sharing a vector (r671_ex.py).

C669 update (round 673): even if true, C669 does not suffice for the gadgets (F063: hybrid bound with the claw rule is still 7 > 6 on the one-clause gadget; minimal excess piece = C4 + pendant, where Q = nu_ind = 2 over F2 and F3). Local additivity Q(P (+) X) <= Q(P) + Q(X) would be needed for every small piece P with a centre.

C642 update (round 675): verified over F2 on 12 genuine R136 gadgets (one and two clauses, up to 26 cells) via the format SAT reduction (Q >= min dimension iff simultaneous diagonalisation of the slices with invertible diagonal matrix).

## C676: Lemma F, full-factor case of C642 (round 676)

For a tight value-degree-2 support Z whose smallest dimension is d: does Q(T_Z) = d imply nu_ind(Z) = d? Holds on 204351 random full tight supports over F2 (r676_full.py); fails without tightness. If an NP-hard family of tight supports with smallest dimension equal to the target T existed (nu_ind = T iff satisfiable), Lemma F would give NP-hardness of order-3 subrank. In the full case all a-group matrices of a patterned decomposition are diagonal with invertible diagonal matrix D; a Cauchy-Binet selection argument works in all but 50 of 433,000 F2 cases (r676_det.py). The R136 realisation has d >= T + 1 (parity obstruction, round 676 notes), so a new gadget is also needed.

C676 update (round 677): induction through a private-a cell reduces Lemma F to one exchange step (exclude that the neighbours y, w of x become surrounded); see notes round 677. Every private-a cell lies in a size-d induced matching in 279860/279860 F2 cases.

C676 update (round 722): R160: Lemma F for d <= 5 over every field (SAT zero-pattern certificate on the full d = 5 census: 43095 connected linear supports without PIM, only 6 admit a pattern, all non-tight).
C676 update (round 707): R155: Lemma F for d <= 4 over every field (field-free propagation kills every case); C707 (consistent case => PIM) would prove Lemma F in general.
C676 update (round 706): R154: Lemma F for d <= 4 in characteristic 0 (case-split Groebner). Open: d >= 5; a uniform proof (the case lemma suggests an induction on cases).
C676 update (round 705): R153: Lemma F over F2 for d <= 4 (312 d = 4 obstructions, none full over F2); d = 3 also in characteristics 2, 3 except one instance. Open: d = 4 in characteristic 0, d >= 5.
C676 update (round 704): R152: Lemma F holds for d <= 3 over characteristic 0 and F2 (exact Groebner bases [1] for the 19 d = 3 obstructions). Open: d >= 4, and the finitely many exceptional characteristics for d = 3.
C676 update (round 679): holds on 42017/42017 F3 full supports (r679_f3.py); the covered-index pattern version is false in every characteristic (cancellation inside 2-cell groups). Remaining: surround-type obstructions in the full case.

## C682: perfect induced matching (round 682)

Is it NP-hard to decide whether a tight support with every value in at most two cells has an induced matching using all values of its a-coordinate (PIM)? Equivalent SAT form: binary choice per two-cell a-group, 2-clauses for shared b/c values, 3-clauses (y or not u or not v) for surround. With Lemma F (C676) this would give NP-hardness of order-3 subrank (Q >= d is then equivalent to PIM). If PIM is polynomial, the Lemma F route cannot give hardness.

C682 update (round 683): ANSWERED, PIM is polynomial (R146: it is 2-SAT). The Lemma F route cannot give hardness (F064); Lemma F remains of interest as a polynomial-time case of C642 (it would make fullness decidable in polynomial time).

## C685: nu_ind parameterised by deficiency (round 685)

R147 gives time O(d^k poly) for nu_ind >= d - k. Is it FPT in k? It is 'delete k a-groups so that a 2-SAT instance becomes satisfiable', but deleting group p removes the clauses of its cells and also the witness clauses (not u or not v) for the partner pairs of its cells, which do not contain the variable X_p; with two Boolean variables per group (picked cell 1 / cell 2, soft clause 'at least one') the witness clause becomes the 3-clause (not mate(y) or not u or not v). So neither the clause-deletion Almost 2-SAT (FPT, Razgon-O'Sullivan) nor its variable-deletion version applies directly. Under C642 an FPT algorithm would make 'Q >= min dimension - k' FPT in k on tight value-degree-2 supports.

C676 update (round 687): proved for full restrictions without rank-1 two-cell groups (R148). Remaining: show a cancellation-free full restriction exists whenever Z is full.

C676 update (round 688): reduced (R148) to the existence of a clean full restriction (no genuine cancellation group); 173185/173185 F2 data.

C676 update (round 692): R149 reduces it to all-pairs supports whose full restrictions all have no vanishing cell and contain a genuine cancellation group.

## C698: Lemma K, deleting an a-group (round 698)
C698 update (round 925): by R218 it suffices (for NP-hardness of order-3 subrank) to prove Lemma K on tight degree-two supports whose (b,c)-graph is a forest; direct attempts on that class failed (F119), data in proofs/LEMMA_K_ACYCLIC_CLAUDE.md.

For a tight value-degree-2 support Z with d values in some coordinate f: if Q(T_Z) < d, is Q(T_Z) = max over values v of coordinate f of Q(T_{Z - cells(v)})? (Equivalently, some optimal restriction has a zero column in factor f.) Holds in 357/357 F2 checks (r698_K.py, r698_K2.txt). Lemma K together with Lemma F (C676) implies C642 for all tight value-degree-2 supports by induction on d (if Q < d delete a group and use nu_ind(Z - G_p) <= nu_ind(Z); if Q = d use Lemma F), hence NP-hardness of order-3 subrank with R136. This is an alternative to L* (C665) in which the hard part is split into a deletion lemma (K) and the full case (F, partly proved: R148, R149).

C698 update (round 703): local moves (F069): changing row j of B and row k of C works in 98.8% of single-entry cases, not always.
C698 update (round 702): R151 normal form <r> + e_0 (x) L in codimension one; deletable groups lie in supp kappa in 487/490 F2 cases, never needed outside except 3.
C698 update (round 701): R150 reduces Lemma K to: some optimal restriction has linearly dependent group matrices M_p (non-1-concise (B, C)-image); true for d > r^2; 81% of hard first solutions have M_p independent, and moving only B or only C fails in 36% of those (F068).
C698 update (round 700): 12152 F2 checks in total, no failure.
C698 update (round 699): Lemma K' proved (diagonal group matrices => a group can be deleted); in 95% of F2 optimal restrictions a zero column is already present; open when every optimal restriction has non-diagonal group matrices.
C698 update (round 759): generic zero-pattern relaxations are vacuous (F092); codimension-one normal form M_{p_k} + N_k M_q = E_kk recorded as the starting point for a structure lemma analogous to R154. F2 data: a group of {q} u supp N is deletable in 864 of 868 hard codimension-one cases; |K| = 1 is the majority (merged 4-cell group producing one slice).
C698 update (round 760): with Lemma F, codimension-one Lemma K is equivalent to C642 for d = r + 1 (near-full Lemma F). Merging (F093) fails; the codimension-one pattern system with R154 cases kills about half of the nu_ind = 2, d = 4 supports; an algebraic structure lemma for M_{p_k} + N M_q = E_kk is needed.
C698 update (round 761): image-level deletion (post-composing the current restriction) explains only about 40% of hard codimension-one |K| = 1 cases over F2 (F094); the structure lemma must use the group tensors.
C698 update (round 763): CEGAR certifies the |K| = 1 codimension-one case on all 6912 sampled tight d = 4 supports with nu_ind = 2 (72 blocked local patterns, infeasible over Q, GF(2), GF(3), GF(5), GF(7)); |K| >= 2 open.
C698 update (round 766): R174 (Sylvester rule) makes the |K| = 1 codimension-one case pattern-unsatisfiable on all sampled d = 4 (4216) and d = 5 (522) supports with nu_ind = d - 2, over every field. Open: |K| >= 2 (needs the sharing of q's matrix across pairs).
C698 update (round 767): ERROR found (F096): the normal form A = [I | N] used in rounds 759-766 is not WLOG; the correct targets are M_p + N_p M_q = D_p with D_p independent diagonal matrices (Lemma F structure plus one extra group). The |K| = 1 certifications of rounds 763 and 766 are withdrawn; the reformulation 'Q = d - 1 implies nu_ind >= d - 1' stands.
C698 update (round 769): F097: with circuit {p, q} (|K| = 1) the deletable group can lie outside the circuit (128 of about 37000 merged-full pairs at d = 4 over F2); the merged-group reformulation of round 768 is false as stated.

## C658: parameterised complexity of subrank (round 658)

Q(T) >= r is decidable in time n^{O(q r^3)} over F_q (R141). Is it fixed-parameter tractable in r (time f(r) poly(n)), or W[1]-hard?
C658 update (round 856): for sparse 0/1 tensors of UNBOUNDED order it is W[1]-hard with an ETH lower bound n^{Omega(r)} (R210, reduction from Independent Set, Q(T_G) = alpha(G)). Fixed order (3 or 4) remains open; hypergraph tensors with private indices cannot decide it (Q = nu is FPT at fixed order); the copy construction for bipartite induced matching has Q = rank (F113); by Chen-Ye, at order 3 GR is at most quadratic in Q. Over Q, is Q(T) >= 2 decidable in polynomial time (it asks for a rational point where the restricted hyperdeterminant is a nonzero square)?
C584 SOLVED (round 660): Q(W^{(+)k}) = k over every field (R142, substitution argument on star decompositions of <r>).
C642 update (round 660): holds for cell graphs whose components are triangles, paths, even cycles; open for balanced odd cycles of length >= 5 and degree-3 cells.
C642 update (round 661): proved whenever no cell has degree 3 (R143, any colouring, any field, no tightness needed). Open exactly for supports with degree-3 cells (claws), which the R136 gadgets need; the substitution bound is not sharp on a single claw (F052).

## C707: propagation-consistent case implies a perfect induced matching (round 707)

Update (round 721): tightness is needed. Among all 3321 connected linear all-pairs 8-cell supports (b-matchings up to symmetry, experiments/s22/r721_d5.py 8), 1745 have no PIM, and exactly one of them keeps a propagation-consistent case: {(0,3,3),(0,2,0),(1,2,1),(1,0,2),(2,0,0),(2,1,1),(3,1,2),(3,4,4)}; it is not tight, and it is not full over F2 (SAT) nor in characteristic 0 (case-split Groebner, 377 cases all [1]). So C707 fails for non-tight supports while Lemma F is unaffected.

Let Z be a tight all-pairs value-degree-2 linear support with d a-values. Call a case assignment (R154: for each a-group a support S_p, |S_p| in {1, 2}, with a system of distinct representatives, and for |S_p| = 1 a choice b or c) consistent if the zero/nonzero propagation of R155 reaches no contradiction. Conjecture: a consistent case assignment exists iff Z has a perfect induced matching. ('If' is clear: a perfect induced matching gives a monomial full restriction, whose case passes.) The 'only if' direction implies Lemma F (C676) for all d over every field, since a full restriction yields a consistent case. Data: exact agreement on all 19 d = 3 and 312 d = 4 obstructions and on random connected tight all-pairs supports: d = 3: 20426, d = 4: 1505, d = 5: 393, d = 6: 35 (experiments/s22/r707_d5.py, r707_prop2.py with backtracking search, r707_d5.txt, r707_d6.txt), no case without agreement.

## C708: two-step plan for C707 (round 708)

Update (round 712): R158 proves Lemma F for every full restriction whose a-group matrices all have rank one (mixed types). Lemma F now reduces to: a full restriction with rank-2 group matrices implies a perfect induced matching (or: some full restriction has no rank-2 group, C708(b) at the level of actual restrictions).
Update (round 711): R157 proves Lemma F (actual vectors, any field) when all group matrices have rank one and the same type; remaining: mixed types (in F2 samples 5967 mixed vs 3080 uniform all-rank-1 restrictions at d = 3) and rank-2 groups.
Update (round 710): R156 reduces (a) for all-rank-1 cases to excluding alternating share/mate cycles inside type-c groups (b-values) or type-b groups (c-values) among possible cells. Rank reduction (b) at the propagation level: on 54,485 random connected tight all-pairs supports (d = 3: 51704, d = 4: 2781; r710_rank1.py) a consistent case exists iff a consistent all-rank-1 case exists iff a PIM exists.
Update (round 709): (a) is false for actual full restrictions with 'carrier' read-off (F071: a d = 2 all-rank-1 full restriction over every field whose carriers share a b-value; the PIM uses the non-carriers). (a) is kept only at the propagation level (cells not forced to vanish).

(a) Read-off lemma: a propagation-consistent case assignment (or a full restriction) with at most one rank-2 group yields a perfect induced matching by choosing an SDR of the diagonal supports and a cell carrying each chosen diagonal entry. Data: no failure in 306,862 consistent assignments and 7,849 F2 full restrictions (F070). (b) Rank reduction: if a consistent case assignment (full restriction) exists, one with at most one rank-2 group exists. (a) + (b) give C707's hard direction and hence Lemma F (C676) in general. Data for (b) is implied by C707's data (a perfect induced matching gives a rank-1 assignment) but a direct exchange step is open.

## C710: a read-off rule for Lemma F with rank-2 groups (round 716)

Find K(x) and badness such that, for every full restriction of a tight all-pairs value-degree-2 support, a joint choice (one cell per group, distinct b- and c-values, SDR of carried indices) exists and every such choice is a perfect induced matching. R8 (F075) passes all 10,393 d = 3 restrictions (1378 with rank-2 groups) and all d = 4 all-rank-1 ones, failing once in 5 d = 4 restrictions with rank-2 groups. A rule passing everywhere, together with an R158-style proof, would prove Lemma F (C676) in general.

## C711: pattern-level Lemma F (round 723)

For tight connected supports whose a-groups all have two cells (value degree <= 2, linear): a zero pattern satisfying the necessary conditions of r722_sat.py exists iff a perfect induced matching exists. 'If' is clear (monomial restriction). 'Only if' implies Lemma F (C676) over every field. Evidence: exhaustive for d <= 5 (R160); random tight connected supports (experiments/s22/r723_c711.py, r723_a.txt to r723_d.txt): d = 6: 407 + 405 with PIM and pattern, 4365 + 4222 with neither; d = 7: 81 and 1510; d = 8: 26 and 669; no disagreement. The R157/R158 orientation argument is valid at the pattern level (it only uses that a vanishing two-term sum has both terms zero or both nonzero), so C711 is open only for patterns with rank-2 groups.

## C712: a smaller certificate for Lemma F (round 724)

The r722_sat.py conditions split into families: case zeroing (R154), diagonal carrier (for i in S_p some cell has b[i] c[i] != 0), SDR of the supports, off-diagonal pairing (the two products of an off-diagonal entry are both zero or both nonzero), out-of-support diagonal pairing, and rank-2 independence. Dropping the last two families keeps every one of the 19 d = 3 and 312 d = 4 obstructions infeasible, and 600 random d = 5 connected supports without PIM stay infeasible (experiments/s22/r724_fam.py; family-removal test: zero, diag, sdr are needed for every obstruction, off-diagonal pairing for 9 of 19 at d = 3 and 206 of 312 at d = 4). Conjecture C712: for tight two-cell-group supports, the system {case zeroing, diagonal carrier, SDR, off-diagonal pairing} is satisfiable iff a perfect induced matching exists. It implies C711 and Lemma F, and is a purely combinatorial statement about choosing supports, types and zero patterns with only four rule types.

## C713: local exchange lemma for pattern-level rank reduction (round 726)

Conjecture: in every solution of the reduced C712 system on a tight two-cell-group support with at least one rank-2 group, there is a rank-2 group p such that re-solving with p and its neighbours (groups sharing a b- or c-value with a cell of p) free and all other cases fixed yields a solution in which p has a rank-1 case and the number of rank-2 groups is strictly smaller. With R161 this implies C712 and hence Lemma F (C676) over every field. Data (experiments/s22/r726_radius.py, r726_drop.py, r726_show.py; r726_a.txt to r726_d.txt; random tight connected supports with a PIM): radius 0 (only p free) suffices in 53093 and radius 1 in the remaining 340 d = 5 solutions, 17555 and 62 at d = 6; with the strict decrease of the rank-2 count required: radius 0 in 51983 and radius 1 in 350 (d = 5), 16706 and 52 (d = 6); radius >= 2 never needed. Typical radius-1 exchange: two rank-2 groups sharing an index (supports {0,4} and {0,2}) both become rank one ({4} and {2}), releasing index 0 for a rank-1 neighbour.

## C714: one rank-2 group (round 731)

Special case of C713: in a reduced C712 solution with exactly one rank-2 group p, re-solving with all other groups' cases fixed and p forced to rank 1 always succeeds (then R161 gives a PIM). Data (experiments/s22/r731_one.py, r731_a.txt, r731_b.txt): 25739 of 25739 solutions at d = 5 and 10082 of 10082 at d = 6. The plain deletion move (only p's coordinates change) fails in 703 (d = 5) and 272 (d = 6) of them; in those, re-solving only the statuses of p's own value vectors suffices in 617 of 816 (d = 5) and 204 of 325 (d = 6) cases (r731_why.py, r731_c.txt, r731_d.txt); the rest also change statuses of neighbouring vectors. A proof of C714 would give Lemma F for all full restrictions with at most one rank-2 group.

Round 747: a direct global construction (non-vanishing non-bad cell per typed group, suitable cell of p) finds a PIM in all 92645 (d = 5) and 22719 (d = 6) sampled one-rank-2 solutions (r747_a.txt, r747_b.txt). R164 proves it when q has no cross-type contact with p and p's H_c, H_b edges are not both on cycles (about 42% of the data; both-cycles never occurred). Remaining: the cross-type configurations, local to the pair (p, q). In all 31352 sampled cross-type solutions (d = 5, r747_e.txt) exactly one cell of p has contact and p can take the other cell.

Round 748: proved as R165 (PENDING AUDIT). Next target: two rank-2 groups (C713 with the same global orientation method).

Round 749: R166 (segment lemma) makes all constraints between rank-2 groups local (through at most two owners). Lemma F in general now reduces to satisfiability of a local 2-SAT on the choices of the rank-2 groups.

## C715: the reduced-system contradiction is local to a 2-SAT contradiction cycle (round 733)

For a tight two-cell-group support without PIM, let K be the set of groups on a shortest contradiction (x =>* not x =>* x) of the PIM 2-SAT implication graph (R146) and N(K) the groups sharing a value with a cell of K. Conjecture: the reduced C712 system restricted to the rules of the groups in N(K) (all other groups keep only their case choice inside the SDR) is already unsatisfiable. This would give a local proof of C712 (hence Lemma F): translate each implication step into forced statuses on the cycle and its neighbours. Data (experiments/s22/r733_core.py, r733_suff.py, r733_rand.py; r733_a.txt, r733_b.txt): for all 19 + 312 obstructions of d = 3, 4 and for 6257 (d = 6) and 2354 (d = 7) random tight connected supports without PIM, the rules of N(K) suffice, including 1575 (d = 6) and 1079 (d = 7) cases where N(K) is a proper subset of the groups; the rules of K alone suffice in 273 of 331 (d <= 4: 18 of 19 and 255 of 312), 2828 of 6257 (d = 6) and 951 of 2354 (d = 7). No reduced solution without PIM appeared (C712 holds on these samples). Single groups whose rules are individually necessary are not always contained in K (58 of 312 at d = 4), so the cycle does not localise every certificate, only some certificate.

## C717: rank-2 groups interact only along owner relations (round 750)

In a reduced C712 solution: (a) a rank-2 group whose owner q_p is typed can take its non-degenerate cell (no b- or
c-vector supported exactly on {j_p}) regardless of the other rank-2 groups; (b) the remaining rank-2 groups (owner
in P) form owner chains/cycles whose choices are coupled only by equalities/disequalities and admit a consistent
choice. (a) and (b) imply C712 for full restrictions, i.e. Lemma F. Data (experiments/s22/r750_*.py): the combined rule
succeeds in 582 of 582 (d = 5) and 175 of 175 (d = 6) solutions with 2 or 3 rank-2 groups; the feasible set of rank-2
choices is 2-SAT definable in all 599 (d = 5) and 169 (d = 6) samples, and every interacting pair is owner-related
(8 at d = 5, 4 at d = 6).

Round 750: R167 proves the case without owner relations inside P (sketch, PENDING AUDIT). Open: owner chains/cycles inside P.

Round 751 (refined): rule V3 (every rank-2 group off owner cycles takes its non-degenerate cell; groups on owner cycles any cell) succeeds in 513 of 513 (d = 5) and 139 of 139 (d = 6) solutions. Lemma S2: for an owner pair p' = q_p the shared values lie on <e_{j_p}>, degenerate for p and non-degenerate for p'. Open: (a') chains, (b') owner cycles (mutual owners first). Later in round 751: V3 is false (F091, tight d = 3 support where the owner p' must take its degenerate cell). Restated with rule V4: rank-2 groups owning no rank-2 group take their non-degenerate cell, owners of rank-2 groups any cell; V4 succeeds in F091 and in 549 of 549 (d = 5) and 154 of 154 (d = 6) samples.

Round 752: checked against all reduced solutions (capped enumeration, d = 3 to 6): V4 holds in all 593180 owner-relation models, and the R165 and R167 rules in all 1531022 and 452493 models of their classes; the greedy all-non-degenerate rule fails in 5351 of 130295 owner-relation models at d = 3 (non-vacuity).

Round 753: R168 proves V4 for a single owner pair (two rank-2 groups, chain ending at a typed owner) via the killer analysis. Open: longer chains, several pairs interacting through shared owners, owner cycles.

Round 754: R169 settles an isolated mutual owner pair (decoupling + tightness excludes the crossed four-share). Open: several rank-2 groups combining chains and cycles; longer owner cycles; the all-rank-2 case.

Round 755: the all-cycle case is proved (R169, R170, R171). Open: rank-2 groups off the owner cycles beyond R167/R168 (longer chains, several chains, chains hanging into cycles).

Round 756: R172 gives a proof sketch of all remaining cases via rule RC5 (PENDING AUDIT; gaps to write out: several children of one group, 2-cycles with attached chains, vanishing cells). If R172 holds, Lemma F (C676) is proved over every field and route B reduces to Lemma K (C698/C716).

Round 757: full proof written in proofs/LEMMA_F_PROOF_CLAUDE.md with gaps G1 (2-cycles with attached children), G2 (vanishing typed cells, bookkeeping), G3 (typed-owner group with several children and cross contact). RC5 checked on all classes: 4221758 (d = 5) and 3092170 (d = 6) models, no failure.

Round 758: G1, G2, G3 closed (proofs/LEMMA_F_PROOF_CLAUDE.md); the proof of Lemma F (C676) is complete as written, PENDING AUDIT. Route B now depends only on Lemma K (C698/C716).

## C718: all-rank-2 solutions (round 754)

A tight connected support with a reduced C712 solution in which every group has rank 2 has a perfect induced matching.
By the corollary of R170 the owner permutation is then a single d-cycle: groups p_1..p_d with S_{p_t} = {i_t, i_{t+1}}.
d = 2 is R169. By R170, C718 implies Lemma F for all solutions whose rank-2 groups lie on owner cycles. Data: all 6132
(d = 3), 457 (d = 4), 10 (d = 5) sampled all-rank-2 models have a PIM (r754_cyc.py).

Round 755: proved (R171 for cycles of length >= 3, R169 for length 2; PENDING AUDIT).

## C716: bounded-radius absorption for Lemma K (round 742)

Conjecture: in the codimension-one hard case of Lemma K (d = r + 1, group matrices independent, R151), starting from any optimal restriction, a restriction with a zero A-column exists that differs only on the values of the groups within distance 2 of supp kappa in the group adjacency graph (groups adjacent when their cells share a value). Data (experiments/s22/r742_radius.py, r742_a.txt; r <= 4, F2): minimal radius 0 in 5823, 1 in 197, 2 in 1 of 6021 cases; the radius-2 case (support {(0,3,4),(1,4,2),(3,4,0),(2,3,2),(1,1,5),(4,0,3),(0,2,5),(4,2,1)}, r = 4) satisfies Lemma K by direct SAT. r <= 5 partial run (r742_radius5.py, r742_b.txt, cut by the time budget before the final line): 1062 cases radius 0 and 38 radius 1 at the last progress line. A bounded-radius statement would make Lemma K a local exchange problem like C713.
Update (round 743): codimension two (d = r + 2, group matrices independent, r <= 4; experiments/s22/r743_codim2.py, r743_a.txt): minimal radius 0 in 1437 and 1 in 3 of 1440 cases. Codimension one with r <= 5 (r742_radius5.py, r743_b.txt): radius 0 in 724 and 1 in 25 of 749. No case needed radius above 2 in any run.

## Round 805 update on C642
C642 is proved (PENDING AUDIT) for d = 4 on tight connected supports with two cells per a-value and every value in at
most two cells, over every field (R192): the nu_ind = 2 supports form exactly two isomorphism types, the polarized
Segre tensor (R190) and <2,2,2> (R191), both of subrank 2 over every field. Open: d >= 5, and supports with a-values of
degree one or disconnected supports at d = 4.

## (H_F) (round 820): the exact missing inequality for order-3 subrank hardness
(Round 987 note: by R234 over F_q and R235 over R, C, Q(T) >= k is FPT at fixed order, so any NP-hardness reduction must use thresholds k growing at least like (log n)^{1/3} at order 3 (q^{O(k^3)} poly(n) must be superpolynomial).)

For every unsatisfiable 3-CNF phi (three distinct variables per clause), Q_F(T_phi) <= t(phi) - 1 for the R136 tensor
T_phi. Implies NP-hardness of order-3 subrank over F (R201). Smallest open case (round 948): the 26-cell multiset conflict gadget (x x x)(-x -x -x) (R221; t = 12, nu_ind = 11). Previously: 8-clause formula on 3 variables
(104 cells, t = 48, nu_ind = 47). Proved base: one-clause gadget (R200). Candidate tool: a deficiency version of R199.

## W_k, wasted parts (round 821)

Let T = T_1 + ... + T_q with each part inside one slice. If Q_F(T) = q - k, are there k parts whose removal keeps the
subrank, Q_F(T - T_{s_1} - ... - T_{s_k}) = q - k? Then R199 applies to the remaining q - k parts (cover-tight), so every
leg part of the remainder is full. Evidence (experiments/s22/r821_waste.py, F_2, random supports with every value in at
most two cells, random part assignments): k = 1: 36 + 42 cases with Q = q - 1, a wasted part always exists; k = 2: 80
cases, always. For 0/1 supports W_k follows from C642 (an induced matching of size q - k meets at most q - k parts),
so it is weaker. Use for (H_F) (R201): with W_m, an unsatisfiable R136 instance with Q = t = q - m would have a
cover-tight remainder after removing m parts; (H_F) then follows if for the chosen decomposition every removal of m
parts leaves a leg part without a perfect induced matching (with Lemma F, R172) or containing an R200-type non-full
piece; this last condition is combinatorial (perfect induced matchings are 2-SAT, R146).

W_k update (round 823): the image version is false (F106), and per-leg conditions do not suffice for the unsatisfiable
8-clause instance (F107, sampled). Needed in addition: gluing of the per-leg perfect induced matchings (mixed Lemma F).

## Mixed Lemma F (round 825, active queue item 5)

For a support Z with every value in at most two cells and no two cells agreeing in two coordinates (tight), with slice
cover number s(Z) = n - mu(cell graph): if Q_F(T_Z) = s(Z) then nu_ind(Z) = s(Z). Generalises Lemma F (cover by one
leg). Known: R199 (each leg part full), R202 (cross-block vanishing). F_2 test (experiments/s22/r825_mlf.py,
r825_mlf.txt): 74 random supports, 25 with Q = s (24 with shared values in at least two legs), no failure.

Mixed Lemma F update (round 826): exact tightness filter added (r666_lin.tight_lp) and a read-off gluing test
(experiments/s22/r826_glue.py): for each tight support with Q_F2 = s(Z), a full SAT model (A, B, C) and a minimum cover
decomposition; R198 blocks checked (the leg vectors' supports partition [s]); READ-OFF: some choice of one cell per
part, each carrying a nonzero diagonal entry at an index of its leg block, the indices distinct, forms an induced
matching of Z. Result (seed 8261, F_2): {'tested': 519, 'tight': 468, 'Q=s': 226, 'nu=s': 226, 'r202ok': 226, 'readoff': 226}; no failure of mixed Lemma F, of the block partition, or of read-off.
Read-off conjecture (the gluing step in a checkable form): in every restriction of T_Z to <s(Z)>, the carrier cells
admit a system of distinct indices forming an induced matching. With R199 this is the three-leg analogue of the
read-off lemma of the Lemma F work (C707 (a)).

## Audit finding A1 in the Lemma F proof (round 834)

Lemma 3.3 (iii) of proofs/LEMMA_F_PROOF_CLAUDE.md ('no segment through typed groups joins a value of p to another
rank-2 group', for p with rank-2 owner q_p) is proved only when the target r is not q_p. Open: does a free typed group
g = q_{q_p} with one b-value shared with the j-cell of p and the other with q_p occur in reduced solutions on tight
supports, and if so, do Lemma 5.1 and RC5 survive it? (RC5 passed the all-model checks at d = 5, 6.)

A1 update (round 835): the configuration occurs (27876 models at d = 5, 25610 at d = 6); RC5 still meets the feasible set
in all of them; the written proof of Lemma 5.1 / the assembly misses this case (F109). Repair is the next task.

A1 update (round 837): candidate repair Rule A1-R (g picks away from p's j-cell value) is compatible with RC5 in all 64
dangerous A1 models at d = 5 (experiments/s22/r837_rule.py); proof pending, to be done with Section 4 (typed owners).

A1 update (round 841): Rule A1-R was false (F110); the correct repair is Rule A1-R' (the opposite-type group h avoids
the j-cell's partner z), proved as Lemma A1' (R204, PENDING AUDIT). A1 is closed in the written proof; remaining: re-read
Sections 5-6 with A1' in place.

Round 842: walk lemma and Section 5 re-derived (R205). Open item G4 in Section 6: R164/R165 are proved for one rank-2
group with a typed owner; two such groups p, p'' joined by a typed segment (groups in {q_p, q_p''}, length <= 2) are
not treated in writing. Lemma F becomes 'proved, ready for audit' once G4 is done.

Round 843: G4 proved (R206). The self-audit of Lemma F is complete (Sections 0-6 re-derived; A1 and G4 closed); the
proof awaits an independent audit. Lemma F is no longer an open problem of this repository, PENDING AUDIT.
Round 849: the full proof is in Appendix B of papers/partition_rank_hardness.tex (and proofs/LEMMA_F_COMPLETE_CLAUDE.md).

## K1 and (F4) (round 850, queue item 9)

K1: for a tight support Z with d groups (degree 2, two cells per group), Q(T_Z) = d - 1 implies nu_ind(Z) >= d - 1
(Lemma K in codimension one). By R207 a codimension-one restriction is a full restriction of a 'merged' tensor whose
slices are T_g - (u_g/u_h) T_h. K1 holds when |supp u| = 1 (Lemma F). (F4): Lemma F (weak sense, proofs/LEMMA_K1_CLAUDE.md)
for supports with exactly one four-cell merged group; (F4) implies K1 when |supp u| = 2.

K1 status (round 855, queue item 9 closed early, 6 of 10 rounds): not proved. Partial: R207 (merged diagonal form; its
|supp u| = 1 part is R193), R208 (with X != 0 no deletion keeps B, C; K1 iff some restriction has |supp u| <= 1). Failed:
F111 (merged zero patterns satisfiable on all 6912 sampled tight d = 4 supports with nu_ind = 2), F112 (supp u = {g, h}
need not make g or h deletable over F_2). Conditional theorem R209: Lemma K implies C642 and NP-hardness of order-3
subrank (paper Theorem thm:condK). Lemma K is now the only missing ingredient of Route B.

## G873: consistency lemma for Lemma F (round 873)

Found by the independent review (proofs/REVIEW_SUBRANK_PAPER_AGENT.md, issue 5.12). Lemma F (R172) is written in full
except for: for every rank-2 group p, the rules that apply to p (one-sidedness, cross contact, killer, Lemma B-G4,
owner cycles) select the same cell, and the induced requirements on typed walks are compatible. Needed: a case table over
(owner type, cross contact, killer, child or sibling relations, cycle membership). Evidence: hand checks of three
combinations; pattern-level SAT finds no counterexample for d <= 4 (exhaustive) and in a d = 5 sample; R160, R173.
Lemma F status: complete except G873, PENDING AUDIT. Next queue target (rounds 874-).

## Subrank of <n,n,n> for n >= 4 (round 873)

9 <= Q(<4,4,4>) <= 12 and 12 <= Q(<5,5,5>) <= 19 (R213 lower bounds by induced matchings, KMZ upper bounds). The
support method cannot close n = 4; a better lower bound needs a non-monomial restriction, a better upper bound must beat
geometric rank (which is tight for border subrank).

G873 update (round 874): closed in writing by the consistency lemma R214 (paper Lemma lem:B-cons): one uniform rule (non-j-cell, except the j-cell for killers) satisfies every lemma; killer exclusive with one-sided, cross contact and G4; exceptional walks unique per typed group. Under independent review (proofs/REVIEW_CONS_AGENT.md). Lemma F status: complete as written, PENDING AUDIT, pending that review.
G873 update (round 883): B-killsib reviewed, no false claim; G873 closed and reviewed. Lemma F: complete as written, all parts reviewed by separate sessions, PENDING AUDIT.

## G898: both-cycles case of Lemma B-nocross with forced groups (round 898)
For p in P with typed owner o and no cross contact, if both edges of p lie on cycles (of p and typed groups) in H_c'
and H_b', the cycle of the type other than o's may carry forced groups pointing away from p; the written argument
(Lemma B-toggle covers only free cycles) does not exclude this. Tests: the configuration never occurs (d = 3 exhaustive,
6200 patterns; d = 4 sample, 1632 patterns; experiments/s22/r896_toggle.py mode 'both'). The same point affects the
path claim in Lemma B-killsib(c). Independent attack launched (proofs/REVIEW_TOGGLE_AGENT.md). Lemma F status: complete
except G898, PENDING AUDIT.
G898 update (round 900): CLOSED by the strengthened cycle lemma R216 (proofs/REVIEW_TOGGLE_AGENT.md, Section 2): a cycle of p with typed groups lies in the graph of o's type, so both edges of p never lie on such cycles. Remaining for Lemma F (item 16): the many-rank-2 paragraph as a proved lemma; the referee's structural points.

Lemma F update (round 905): the many-rank-2 paragraph is now Lemma B-many (R217) with proof and tests; all steps of Appendix B known to be missing are written. Next: one final independent review of the whole appendix (item 16).

## C932: border subrank of graph tensors (round 932, queue item 22) [FALSE, F123: triangle gives W, border Q = 1 < VC = 2]
For the R100 graph tensors T_G (where GR = slice rank = VC(G), R103), is the border subrank equal to VC(G)? Would give NP-hardness (and 100/99 inapproximability) of border subrank at order 3. Lower bound route: combinatorial degeneration of supp T_G to a matching of size VC(G).

## C947: unit propagation, branching and conflict inequalities for (H_F) (round 947, queue item 25)
For the multiset R136 family (R221) over a field F: (U) Q(T_phi) <= Q(T_{phi|x=1}) + t(phi) - t(phi|x=1) if (x x x) occurs;
(B) Q(T_phi) <= max_b [Q(T_{phi|x=b}) + t(phi) - t(phi|x=b)] if no unit clause on x occurs; (C) Q(T_phi) <= t(phi) - 1 if
(x x x) and (-x -x -x) occur. By R222 they imply (H_F). Smallest instance of (C): (x x x)(-x -x -x), 26 cells, t = 12,
nu_ind = 11. Plain conflict-budgeted SAT cannot decide Q >= nu_ind + 1 even on the 13-cell gadget (r947_xxx.txt).
Details: proofs/BRANCHING_HF_CLAUDE.md.

## G1-G4: the subrank gain g (round 949, queue item 26)
g(A) = sup_R [Q(A (+) R) - Q(R)], Q <= g <= sr (R223). G1: g_F(W) = 1 for char F != 2? (implies C584 over F). G2: over
F2, g = sr? G3: g <= GR over algebraically closed fields? G4: g of the 26-cell conflict gadget (11 would give (C) of C947
against every R). Details: proofs/SUBRANK_GAIN_CLAUDE.md.

C598 update (round 952, queue item 27): threshold 2 over F2: every non-slice subset of a maximal intersecting family in
[m]^3, m <= 4 (45866 supports, r952_c598.py), has Q_F2 <= 1. Conjecture C952: an intersecting support has Q_F2 <= 1.
C598 update (round 953): C952 proved (R224: intersecting support implies Q_F2 <= 1, via a classification of intersecting families in [m]^3). Next case: nu = 2 implies Q_F2 <= 2.
C598 update (round 956): PROVED in characteristic 2 (R226: Q <= nu(supp T) over every field of characteristic 2, via a char-2 Cauchy-Binet identity for Cayley's first hyperdeterminant). False otherwise (F045).
C572 update (round 957): holds in characteristic 2 by R227 (reviewed round 960); open in characteristic != 2. (C584 was already settled over every field by R142.)

## C962: private-value supports (round 962, queue item 30)
If every support cell of a 3-tensor has a private value, is Q = nu(supp) over every field? (Q >= nu always, since every
matching is induced.) Known: characteristic 2 (R226); all private values in one coordinate ([Sub] Theorem det, R119);
every value in <= 2 cells (R143). Open core: C572 for graph tensors of maximum degree 3 when 2 is invertible.
C572 update (round 965): reduced to graphs whose components are factor-critical (R228); this needs both the factor-critical case and additivity of Q over disjoint unions (direct sums). Prism: Q = 3 = nu over F3.

## C974: real subrank at threshold 2 (round 974, queue item 33) [ANSWERED NEGATIVELY round 975: polynomial, R231]
Is deciding Q_R(T) >= 2 NP-hard (or ER-hard) for real n_1 x n_2 x 3 tensors? Q_F(T) >= 2 iff two diagonal values T(x_i, y_i)
are independent modulo the span of the two off-diagonal values; for n_3 = 2 this should reduce to the real Kronecker form
(polynomial), for n_3 >= 4 the generic stratum agrees with C. Real and complex differ already for C as an R-algebra
(Q_C = 2, Q_R = 1). Over finite fields every fixed threshold is polynomial (R141). proofs/REAL_SUBRANK_HARDNESS_CLAUDE.md.
C974 update (round 975): Q_R(T) >= 2 iff the 2 x 2 minors of the slice pencil span dimension >= 2 or one indefinite form (R231); polynomial time. Next question: threshold 3 over R.
C974 update (round 976): for every fixed k and one fixed dimension, Q_R(T) >= k is polynomial (R232, Grigoriev-Pasechnik). Open: (a) fixed k >= 3 with all dimensions unbounded; (b) growing k over R (NP-hardness of real order-3 subrank).
C974 update (round 978): every fixed threshold is polynomial over R for all formats (R233, coordinate projection to k^2 third-factor coordinates plus R232). Remaining real question: growing threshold, i.e. (H_R).
C974 closed with queue item 33 (round 979): real fixed thresholds are polynomial (R231-R233). (H_R) (the real version of (H_F); implied by (H_C)) remains open. Warm-start evidence (experiments/s25/r979_warm.py): real LM from an exact restriction onto <q-1> extends to <q> on the satisfiable gadget (x x x) (q = 6, residual 4.179e-09 after 5 starts, 9 s) but not on the 26-cell conflict gadget (q = 12, best residual 7.956e-05 after 5 starts, 348 s): weak numerical support for Q_R <= 11 there.

## C980: refutation degree of restriction systems (round 980, queue item 34) [CLOSED round 982 by F131: polynomial-size Nullstellensatz and polynomial-calculus refutations (and any refutations counted with bit size) are excluded unless NP = coNP; constant-degree Positivstellensatz over R is not covered (scope narrowed round 1054 after audit run 51); growing degree remains, as for every uniform argument]
For the R136 tensors of unsatisfiable phi, what is the Nullstellensatz / polynomial-calculus / Positivstellensatz degree
of the system (A x B x C)T_phi = <t>? Test beds: <2,2,2> at q = 3 (Q = 2 < border subrank 3, so every refutation must be
non-closed), <3,3,3> at q = 7 (R212), the 26-cell conflict gadget at q = 12. proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md.
C658 update (round 983, queue item 35): XP over finite fields and R by prop:fixedk (since round 990: Lemma lem:proj and Theorem thm:fptR); FPT route via Chen-Ye (Q < k => slice rank <= f(k)) plus a kernel for bounded slice rank (proofs/PARAMETERIZED_SUBRANK_CLAUDE.md).
C658 update (round 985): FPT over every finite field at every fixed order (R234, random completion of affine subspaces, q^{O(d k^d)} poly(n)); open over R, Q and C (R233 gives XP over R).
C658 update (round 987): FPT over R and C at fixed order by generic projection (R235); over Q the bounded instance needs rational points.

## C991: subrank over Q at threshold 2 (round 991, queue item 37) [ANSWERED round 1088 by R238: concise-core criterion, polynomial time over Q]
A rational 2 x 2 x 2 tensor is <2>-equivalent over Q iff its hyperdeterminant is a nonzero rational square (the P1
argument of the R231 review works over every field of characteristic != 2: a square discriminant gives two distinct
rational roots of the slice pencil). Hence Q_Q(T) >= 2 iff for some rational A, B the quadratic form f_{A,B}(c) = det(A T(c) B^T) contains a
hyperbolic plane over Q (a rational isotropic vector outside its radical). Example: Q(sqrt 2) as a Q-algebra has
f = c_1^2 - 2 c_2^2 (up to scaling), anisotropic over Q, so Q_Q = 1 < 2 = Q_C. Unlike R (R231) this is not a condition on
the span L(T) alone; for each fixed (A, B) isotropy is decidable (Hasse-Minkowski; forms of rank >= 5 are isotropic iff
indefinite by Meyer's theorem), but the quantifier over (A, B) is a Diophantine question in (A, B, c) of degree 6 whose
decidability was not settled. By Lemma lem:proj of the subrank paper the general threshold-k question over Q reduces to
bounded formats.
C572 update (round 994): on graph tensors in characteristic p > 2, R229 with distinguished factor f gives the largest edge set with degree <= p - 1 at vertices of colour f and <= 1 elsewhere (a b-matching bound); its minimum over f exceeds nu(G) already for the triangle (2 > 1), and for bipartite (two-colour) graphs it equals nu, which is already given by the one-free-factor bound R119. So R229 adds nothing to C572 beyond R119 and R227; the factor-critical cases (R228) remain open outside characteristic 2.
(H_F) status note (round 994): (H_F) is not the current queue item because every available upper-bound mechanism is excluded on the gadgets Z(phi): closed bounds (F116), short or polynomial-size certificates over finite fields including algebraic refutations (F126, F131), support/term-rank parameters in every characteristic (F129), and fixed thresholds are easy (R234, R235); no uniform non-certificate argument is known. It will be reopened when such an idea exists.

## C1074: explicit tensor rank beyond 3n (round 1074, queue item 40)
Over F_2 the multiplication tensor of F_{2^n} has rank >= 3.52n - o(n) (code argument, known); the field-independent
(3 + eps) n is open (AFT 2011, Dvir 2025). Q1: does the joint (three-direction, star-product) code structure of a
rank-r decomposition force mu_2(n) >= (3.5276 + eps) n? Q2: an explicit 0/1 tensor with rank >= (3 + eps) n over every
field. proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md.
C1074 update (round 1075): code amplification is capped at a factor g_2 = 4.40 per order (F132); field multiplication has rank exactly n over fields containing F_{2^n} and about 2n to 3n over F_{2^m} with gcd(m, n) = 1 (audit run 55), so Q2 needs a different family.
C1074 update (round 1077): inside the substitution scheme, Q2 is equivalent to Q2' (restriction-robust rank: explicit T with all restrictions (id x beta x gamma)T to n x t x t, t = O(sqrt n), of rank >= (1 + eps) n + 2t); true for random T by counting; F133. The implication Q2' => rank >= (3+eps)n holds without conciseness assumptions (audit run 55 repair).
C1074 status (round 1080): item 40 closed (F132, F133, F134, R236); Q1 and Q2' remain open, no route.

## C1080: Res(+) lower bounds beyond depth about N^2 (round 1080, queue item 41)
Exponential lower bounds for Res(+) are known for regular, top-regular and bounded-depth fragments (depth up to nearly N^2)
and SETH-type for depth n; general Res(+) is open. Target: identify the exact point where closure-based arguments stop and
test a strengthening. proofs/RES_PARITY_CLAUDE.md.
C1080 status (round 1083): item 41 closed early, resumable when full texts are accessible; no own route reached.

## C1083: R(<3,3,3>) >= 21 over F_2 (round 1083, queue item 42)
Known 20 <= R <= 23 over F_2. The slice-rank-weighted code bound is only 16 to 18; target: joint support constraints plus
substitution to reach 21. proofs/MATMUL_333_F2_CLAUDE.md.
C1083 status (round 1086): item 42 closed (F135, F136).
C991 update (round 1086, queue item 43): Sigma(T) (square classes of Det of rational 2x2x2 restrictions) is one class in format 2x2x2; for the 3x3x3 multiplication tensors of Q(cbrt 2), the cyclic cubic field and Q(sqrt 2) x Q, class 1 occurs (Q_Q >= 2). Conjecture C43: concise T with Q_C >= 2 and a factor of dimension >= 3 has Q_Q >= 2. proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md.
C991 update (round 1087): R237 (span criterion): Q_F(T) >= 2 over any infinite field of characteristic != 2 whenever some role assignment has generic span T(x)F^{n_c} + T(F^{n_a})c of dimension >= 3; exact witness identity Det = P^2. Open (C43'): tensors with span dimension <= 2 in every role (e.g. format 2 x 2 x 2).

## C1088: subrank over Q at threshold 3 (round 1088, queue item 44)
Is Q_Q(T) >= 3 decidable, and does the gap between Q_Q and Q_C at threshold 3 occur only on concise cores of a bounded list of
small formats (as format 2 x 2 x 2 at threshold 2, R238)? Witnesses would be 3 x 3 x 3 restrictions equivalent to <3>.
C1088 update (round 1089): for a field extension K/F of degree n >= 2, Q_F(Mult_K) <= n - 1 (norm form has no linear factor); with R238 every cubic field K/Q has Q_Q(Mult_K) = 2 < 3 = Q_C, so format 3x3x3 carries a threshold-3 gap. Next test: quartic fields (Q_Q >= 3?).
C1090 (round 1090): additivity conjecture for etale algebras: Q_F(Mult_{K_1 x ... x K_m}) = sum_i ceil([K_i:F]/2) over infinite F. Known: single fields (R239), two quadratic fields (R239 (iii)), K x F^j with the norm-form lemma when sum = n - 1. C1088 (threshold 3 over Q) is answered for field multiplication tensors by R239; the general threshold-3 criterion stays open.
C1090 update (round 1091): confirmed exactly over F_2 for F_4 x F_8, F_2 x F_4 x F_4, F_8 x F_8 (4), F_4 x F_16 (3); fields F_32, F_64 give 3 = ceil(n/2) although |F_2| < 3. Open cases: F_4^3 (is it 3?), and a proof (idea: unit lemma per factor).
C1090 update (round 1092): proved for two factors (R240). Open for m >= 3; the block is non-units supported on several factors (smallest unsettled case F_4^3 over F_2).
C1090 update (round 1093): F_4^3 over F_2 settled (Q = 3, exhaustive). Still open for m >= 3 in general. C1088 (general threshold 3 over Q) left open; see F137.
C1094 (round 1094, item 45): (a) R241 under the regular-graph promise of pequalnp (degree exactly (N-1)/2, half the edges); (b) LTF o MAJ (Forster sign-rank) size 2^(Omega(N)) for Clique via an edge-partitioned IP projection; (c) beyond the projection ceiling N^(3/2) gates (Lemma 2 of R241) for Clique in LTF o LTF.
C1094 update (round 1096): (a) answered by R242 (regular half-density promise, N = 6n + O(log n)). Open: (b) sign-rank transfer, (c) beyond N^(3/2).
C1094 update (round 1097): (b) answered by R243 (LTF o L^TF size 2^(Omega(N))/poly(NW) for Clique, also under the regular promise). Open: (c), plan in proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Section 7.
C1098 (round 1098): verify H_KW(T, L) (Kane-Williams restriction lemma with shrinkage L^(1/2) for the unbalanced Andreev restriction, truth table T >> kL) or prove it directly from Littlewood-Offord; if true, R244 gives Clique an Omega(N^(5/2)/polylog N) gate bound in LTF o LTF (M^(5/4) in the input length).
C1098 update (round 1099): answered: the restriction lemma needed for R244 is proved (R245 Lemma A); Clique has an Omega(N^(5/2)/log^(9/2) N) gate bound in LTF o LTF. Next: wires (does the same restriction give N^(7/2)-type wire bounds?), the regular promise for R245 (R242 padding with two address classes), and whether a three-class address (truth table on triangles is impossible for a graph, but on K-cliques of address classes?) can push T beyond N^2.
C1103 (round 1103, after item 45): Clique against depth-three threshold circuits (MAJ o LTF o LTF, LTF o LTF o LTF); the depth-two route is capped (F138). Also: average-case (correlation) versions of R245/R248 under the uniform distribution on the Andreev instance.
C1107 (round 1107): for one block, survival under the block restriction equals I_block(f)/L; middle gates over m LTFs reach influence ~min(m sqrt L, L) (staircase, parity). Depth-three lower bounds via restrictions need structure beyond influence (F139).
C1108 (round 1108, item 47): threshold degree of K-Clique on N vertices for K = Theta(N): Omega(N) <= thrdeg <= O(N^(5/3)) (R252); close the gap.
C1118 (round 1118, item 50): an edge-based dichotomy for CLIQUE that keeps half of the inputs per NOT gate would raise R255 from (1/2) log n to log n - O(log log n) NOT gates, the order of Fischer's bound (where NP not in P/poly would follow at log(n+1)); vertex splits keep a quarter (Section 3 of proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md).

## C1121 (round 1121): dense block families with polylogarithmic blocks
Does [m] carry a block family (N blocks of size R, any two sharing <= 1 point, every triangle of the union graph inside one
block; equivalently a point-block incidence graph of girth >= 8 with block size R) with R = polylog(m) and N = m^(2 - o(1))?
By R256 this would give superpolynomial size for CLIQUE(m, (log m)^3) with log2 n - o(log n) NOT gates (Fischer: log2(n+1)
suffice). Known: random deletion N ~ m^(3/2)/R^3; GQ(q, q^2) N ~ m^(5/4) with R ~ m^(1/4); both give (3/4) log2 n.
Upper bounds for C6-free bipartite graphs (de Caen-Szekely type) bound N R by about (m N)^(2/3), i.e. N <~ m^2/R^3, which
would still allow log2 n - O(log log n); this bound has not been checked here against the literature.
Note on C1121 (round 1122): answered in the weaker form needed for the bound: k-block families (every k-clique of the union graph inside one block, k = (log m)^3) with R = polylog m and N = m^2/polylog m exist by random deletion (R257). The original form with the triangle condition (T) remains open but is no longer needed.

## C1122 (round 1122): the last O(log log n) NOT gates
R257 handles log2 n - O(log log n) NOT gates for CLIQUE(m, (log m)^3) by reducing to an OR of disjoint copies of CLIQUE(R, k) with R = polylog m. Is there a monotone function f (or a restriction of CLIQUE) for which the analogue of Lemma D halves the residual instance while the final instance keeps superpolynomial monotone complexity in the ORIGINAL input size n with only n^o(1) inputs per remaining NOT gate budget? Concretely: can the residual 2 log2 R NOT gates be reduced to o(log log n), e.g. by blocks of size R = (log m)^(1+o(1)) with a monotone lower bound for CLIQUE(R, k) still superpolynomial in m (needs k >> log^2 m / log R ... impossible with Alon-Boppana's k <= R^(2/3)), or by a monotone lower bound stronger than Alon-Boppana at polylog input size?

## C1135 (round 1135): monotone correlation under biased product measures
Find a monotone f in NP, balanced under a product distribution mu, with correlation n^(-c), c > 1/2, with all poly-size
monotone NC1 circuits under mu. By Rossman's transfer (Lemma AV2, proofs/AVG_NEGATION_CLAUDE.md Section 3) this gives
average-case NC1 lower bounds against (c - o(1)) log2 n NOT gates, beyond Rossman's 1/2; the Poincare cap (Lemma AV3)
shows c <= 1 + o(1) is the limit (consistent with Fischer). Uniform-measure correlation is >= Omega(log n/sqrt n)
(O'Donnell-Wimmer), so the measure must be biased.
Note on C1135 (round 1136): Lemma AV4 closes the balancing gap (P[f = h] = 1/2 + 2 Cov(f, h) for balanced f), so the cap is exactly log2 n NOT gates; within Rossman's method C1135 is monotone hardness amplification against mNC1 under a p-biased product measure from 1/poly to n^(-c), c > 1/2 (O'Donnell's monotone combining barrier is 1/2 + 1/k; the uniform obstruction of O'Donnell-Wimmer does not apply to biased measures).

## C1142 (round 1142): monotone indistinguishability of moving-clique chains on structured backgrounds
Find k = k(m) -> infinity, a background distribution with clique number < k at constant density (e.g. random subgraphs
of a hidden balanced complete (k-1)-partite graph) and a moving-clique chain (unique k-clique, degree-preserving switch
destroying it, one edge creating the next) of length M >= 2K whose steps have one-sided monotone distinguishability
<= C k^c / n against all poly-size monotone circuits. By the ChatGPT distributional-chain criterion this gives
superpolynomial size for CLIQUE(m, k) with log2 n - c log2 k - O(1) NOT gates, i.e. log2 n - o(log log n) for slowly
growing k, beyond the halving barrier. Random G(m, p) backgrounds cannot work (Lemma MC1: deficit Theta(log log n)).
Details: proofs/STATE_REGIONS_CLAUDE.md Section 6.
Note on C1142 (round 1143): refuted for random subgraphs of hidden complete (k-1)-partite backgrounds by the codegree-tail statistic (Lemma MC2, F150); dense K_k-free backgrounds are essentially of this type (Kolaitis-Promel-Rothschild), so C1142 would need a non-partite dense background with clique number < k, which does not exist generically.

## C1147 (round 1147): Tseitin-Karp (CFI-type) pairs against monotone circuits
For 3-regular expanders B on N vertices let K(B, c) be the Karp clause graph of the Tseitin system with charges c
(m = 4N vertices; clique number N for even total charge, N - 1 for odd). Is every monotone circuit of size m^c unable to
distinguish random relabellings of K(B, even) and K(B, odd) with advantage more than O((log log m)^C / m^2)? Yes would
give milestone B (log2 n - o(log log n) NOT gates for CLIQUE / HALF-CLIQUE) via the ChatGPT fractional dual. The pairs
match edge counts, degrees, triangle, 4-cycle and K4 counts and are 1-WL and 2-WL equivalent on the bases tested
(experiments/s40/r1147_tseitin_clique.py); CFI theory gives k-WL equivalence for k = Omega(treewidth(B)).
Details: proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 6.
Note on C1147 (round 1149): answered NO by audit run 65 (Lemma SL: single-slice pairs that are separable in P/poly are separable by poly-size monotone circuits; Tseitin parity is in P). See F152.
Note on C1142 (round 1149): the refutation covers partite backgrounds (MC2); for random backgrounds Lemma MC1 has an open gap (shift (k-2)(1-p)^2), so the random dense case is not settled.

## C1151 (round 1151): density-mixture chain steps against monotone circuits
Let P_i (resp. N_i) be G(m, p) plus a planted K_k (resp. plus the count-neutral switched gadget of proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 10), with p drawn from a window of width (log log n)^(-C) inside a range where G(m, p) has clique number < k. Is d_s(P_i, N_i) = O((log log n)^C / n) for all poly-size monotone circuits? Lemma SLS gives only the lower bound max slice mass ~ (log log n)^C / n. Status: OPEN (PENDING AUDIT of the setting).

## C1152 (round 1152): band-hardness threshold of CLIQUE
Let b*(m, k) be the least b such that some band of b consecutive edge-count slices has superpolynomial monotone band complexity for CLIQUE(m, k) (monotone circuits agreeing with CLIQUE on the band). Known: b* >= 2 (Berkowitz), b* <= C m (log m)^4.5 for k = (log m)^3 (R255 plus Lemma ASM, proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 11). Milestone B needs b* <= (log n)^(o(1)). Question: is b* = O(1)? In particular, is there a two-slice band with superpolynomial monotone complexity, and is that already equivalent to a negation-limited bound with log2 n - O(1) NOT gates? Status: OPEN.
Note on C1152 (round 1153): every band of constant width has polynomial monotone complexity (Theorem BAND, R262: width b costs n^(O(b)) s0), so b* tends to infinity; the remaining question is the growth of b* (between omega(1) and C m (log m)^4.5) and the converse of Lemma ASM.
Note on C1152 (round 1155): for an explicit monotone function in P the band-hardness threshold is <= (log n)^(6+o(1)) (R263); worst-case strip cost is between exp(b^(1/6-o(1)))/n and n^(O(b)) s0. For CLIQUE the milestone-B window (width (log n)^(o(1))) is below every width reached by transfer from monotone bounds.

## C1159 (round 1159): graph-invariant NOT inputs
For graph properties (functions of the m-vertex graph invariant under vertex permutations) and circuits whose NOT gates read graph-invariant functions: is there a characterisation of t NOT gates by partitions of a small set of invariant statistics (edge count, degree profile) into 2^t cells with monotone cell circuits, analogous to R264? R265 shows that without invariance the band picture fails. Status: OPEN.
Note on C1159 (round 1160): Theorem MSC shows graph-invariant NOT inputs impose no restriction by themselves (cells may be CLIQUE-hard); the meaningful classes are statistics with cheap cells (edge count: R264; labelled degree sequence: Lemma DSL gives monotone simulation on point cells). Reformulated question: for NOT inputs that are functions of the labelled degree sequence, does CLIQUE need many NOT gates (equivalently, are wide convex degree-sequence cells monotone-hard)?
Note on C1152 (round 1161): answered up to the exponent: b* <= (log n)^(6+o(1)) for CLIQUE(m, (log m)^(1+delta)) at every middle position (R266); the restriction method cannot go below width (log m)^(2+o(1)).

## C1162 (round 1162): transfer of the hyperplane witness to CLIQUE
Given the ChatGPT hyperplane witness for binary matroid spanning (taken as correct), find either a CLIQUE-native witness with the same features (one added edge flips the clique number; density mixture over an interval; matching edge-count and degree laws as required by SL, SLS, SL-DEG) or a monotone projection of binary matroid spanning into HALF-CLIQUE with n (log n)^(o(1)) variables. Status: OPEN.
Note on C1162 (round 1163): route (a) construction CW (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 22); missing: discrepancy theorems under forest-independence / vertex-level t-wise independent colourings, without losses in |O_pi|/n = 1/(k-1).
Note on C1162 (round 1164): route (a) refined: unbalanced maxterms remove the outside-density loss (Lemma UNB); t-wise independence is impossible (Lemma TR, F158); the open step is a vertex-label conditioning version of the ChatGPT discrepancy theorems.
Note on C1162 (round 1167): route (a) now covers single probes (Lemma SP, Claim GR up to a log window) and large-probe monotone compositions (R267); the remaining gap equals the matroid side's: discrepancy against all polynomial-size monotone circuits.
Note on C1162 (round 1171): route (a) reduced (Lemma COMP) to the host-domination inequality avg_{G_pi} Inf <= polyloglog(n) avg_{H_pi} Inf for all polynomial-size monotone circuits on the giant-part witness; CLIQUE itself violates it maximally.

## C1174 (round 1174): host-domination ratio for K_k-free patterns (Conjecture PC)
On the giant-part CLIQUE witness (alpha >= 1/2), is C_P = E[copies of P created by a giant-internal pair]/(host-weighted average over host pairs) bounded by an absolute constant for every bounded-size pattern P with clique number <= k - 1? Known: cliques below size k (< 3, Lemma KC), P3, C4, diamond, K_(1,3), triangle (<= 1.04 numerically). Status: OPEN.
Note on C1174 (round 1177, after audit run 69): Conjecture PC is to be stated for patterns of CHROMATIC number <= k - 1 (C5 join K_(k-3) has clique number k - 1 but chromatic number k and never occurs in X).

## C1179 (round 1179): critical-pair count approximation on the CLIQUE witness
Is every size-s monotone circuit g on the giant-part CLIQUE witness covered, up to probability polyloglog(n)/n, by the critical pairs of a monotone combination A of poly(s) pattern-count thresholds of chromatic number <= k - 1 (i.e. Pr[(g(X), g(Y)) = (0,1) and (A(X), A(Y)) != (0,1)] <= polyloglog(n)/n)? By R268 / R269 a YES gives the B-target for the witness. CLIQUE analogue of the ChatGPT round-25 scalar sprinkling approximation lemma (open). Status: OPEN.
Note (round 1180) on C1179: empirical support: 108 random monotone threshold circuits (depth <= 3, m <= 50) satisfy (*) with C < 2 (experiments/s41/r1180_out.txt); Lemma GATE (first order) shows the approximator class is closed under AND / OR with C <= max C_P.
Note (round 1181) on C1174 / C1179: by R270 the constant in Conjecture PC and in C1179 must depend on pattern size (or circuit size s) at least as (alpha/x)^(Omega(|P|)) resp. (alpha/x)^(Omega(log s / log n)); C1179 should be read with error C(s)/n, C(s) = (alpha/x)^(O(log s / log n)).
Note (round 1182) on C1179: corrected target (*)_s with C(s) = polyloglog(n) (alpha/x)^(O(log s / log n)) (R270, R271). Open side question: quantify the F159 max-codegree advantage as a function of alpha in (1/(q+1), 1/2) to see whether an intermediate witness has both a small amplification rate and B-scale indistinguishability for degree statistics.
Note (round 1183) on C1179: for DNFs the remaining cases are (i) term patterns with O(1) vertices of degree > q/2 and (ii) non-spread (sunflower) term families, where a sunflower lemma with count-threshold cores (not clique indicators, F163) is needed (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 42(d)).
Note (round 1184) on C1179: residual after R273: DNFs that are unions of overlapping sunflowers (petals sharing vertices outside the core; conditioning on all sunflowers false couples the cores); plus O(1) high-degree vertices in term patterns. Conditional Theorem CT60 (Section 43) records what C1179 gives.
Note (round 1185) on C1179 / item 61: by R274 host domination for monotone DNFs reduces to the spreadness parameters omega (label-dependence of Pr[D = 0 | L]), Delta (local Janson) and pi (double creations); Delta-large structure is handled by cores (R273) via a recursive spread decomposition, still to be carried out. omega has no matroid-side analogue and may be the critical parameter.
Note (round 1186): C1179 is FALSE for the giant-part witness (R275, F165). New question C1186: is there a distribution (X, Y = X + e) with X K_k-free, Y containing K_k with probability Omega(1), such that the planted pair's codegree (and all local statistics up to radius O(1)) matches those of host edges, i.e. a codegree-equalised CLIQUE witness? Candidate: X a random (k-1)-partite graph with part-dependent densities chosen so that within-part and cross-part codegrees coincide (needs more than one density level), or a blow-up of a fixed K_k-free graph with equal codegrees (strongly regular K_k-free graphs).
Note (round 1187) on C1186: candidate sparse-part witness SPW (R276): planted part a with density eps <= p(1 - 1/q) to all dense parts; passes weighted codegree and rooted-clique local tests. Open: rooted statistics depending on many dense parts at once, and the global classes R267-R274 redone for SPW.
Note (round 1188) on C1186: SPW passes all constant-radius rooted monotone statistics at first order (R277) for eps <= p/2. Open: (i) rooted patterns with d_u > q/2 and spread labels (averaged label transfer); (ii) global classes (probes, counts, sparse patterns, sunflowers, DNFs) redone on SPW; (iii) fluctuation-level (second-order) local tests.
Note (round 1189) on C1186: on SPW the bounded-degree pattern-count layer has a uniform constant (R278). Open on SPW: high-degree patterns (stars K_(1, q/2) are polynomial-cost DNF terms), probes, and the DNF parameters omega, Delta, pi of R274.
Note (round 1190) on C1186: SPW local/count layers now cover all patterns except dense cores (degree > q/2 vertices) adjacent to both endpoints of the pair (R277-R279); probes on SPW still to do.
Note (round 1191) on C1186: single probes and gated-pair tests on SPW are at the B-scale (R280; Claim GR analogue numerically < 1.76). Remaining on SPW: dense cores at both endpoints, probe compositions (R267-type sprinkling with two densities), DNF parameters omega, Delta, pi.
Note (round 1192) on C1186: on SPW the composition layer (R269-type) transfers with a factor 1/rho (R281). What remains for SPW is C1179 itself (narrow critical gates in general) plus the dense-core local structures; SPW is the working witness for the next item.
Note (round 1193) on C1186: adversarially tuned R275 tests have zero discrepancy on SPW at m = 1000, 2000 (experiments/s41/r1193_out.txt).
Conjecture DC (round 1194): on SPW with eps <= p/2, every rooted pattern R with t_R(host) > 0 and t_R(planted) > t_R(host) contains, within distance 1 of u, a subgraph whose dense-side colourings use all q dense parts; in particular e(R) >= C(q, 2) (exhaustive support: all rooted patterns with <= 4 extras at q = 4, 6; experiments/s41/r1194_out.txt).
Note (round 1195) on C1179 for SPW: depth-2 narrow circuits reduced to omega, kappa - pi (R282). Open: omega for structured DNFs, overlapping sunflowers (kappa <= pi), depth >= 3.
## C1196 (round 1196): lambda-reduction on SPW
Can every monotone DNF D of size s on SPW with bounded-degree term patterns be replaced by a monotone DNF D' with lambda(D') = C(s) (expected number of satisfied terms) such that the critical pairs of D are covered by those of D' up to probability C(s)/n? With R283 a YES settles the DNF case of C1179 on SPW. Tools: sunflower plucking with per-level critical-pair error; R273 / SF' for single sunflowers. Status: OPEN.
Note (round 1197) on C1196: by R284, C1196 is equivalent to finding, for every small DNF, a grouping with max_g C_g = polyloglog and Lambda = polyloglog; sunflower grouping has group constant about 5 numerically (r1197).
Note (round 1198) on C1196: by R285 the DNF case needs a 'fine spread decomposition' on SPW: cores with relative spreadness Omega(t^2) (per-level loss 1 + O(1/t)) and polyloglog expected number of satisfied top cores; standard spread bounds give R = O(t log t) only.
Note (round 1199) on C1196: by R286 the DNF case on SPW needs only small pivotal counts Lambda_l^piv and Err_l <= Delta_l times level creation counts, summed over levels (no per-level multiplicative loss).
Note (round 1200) on C1196 / C1179 for SPW: F166: vertex-label transfer is incompatible with conditioning on D(X) = 0. Open: a pair-level coupling between the planted pair and host pairs on SPW (no vertex relabelling) that preserves D(X) = 0 up to bounded factors.
## C1201 (round 1201): posterior-odds bound on SPW
For every monotone circuit g of size s on SPW, with F_uv(X) = {g(X) = 0, g(X + uv) = 1, uv not in X}: sum_uv E[1{F_uv} Pr[u, v in a | X]] <= C(s) (E|G_a| / n_beta) sum_uv E[1{F_uv} beta(uv) Pr[uv host | X]] + C(s)/n. Equivalent to the B-target for SPW (exact rewriting of the discrepancy and the Russo-weighted host influence). Isolates label revealing (degrees reveal the planted part) as the obstruction. Status: OPEN.
## C1202 (round 1202): vertex-transitive witness family
Find vertex-transitive K_k-saturated graphs H_k (k -> infinity, |H_k| polynomial in k or at most m^(o(1))) such that for every non-edge {h, h'} the rooted statistics of polynomial cost (codegree, edges and small cliques in the common neighbourhood) are at most those of some edge at h. The p-blow-up of H_k with a planted pair between non-adjacent blobs is then a CLIQUE witness with typical endpoints (no label revealing, F166/F167 absent). Small circulant examples exist for k = 7 (n = 17, 18; experiments/s41/r1202_out.txt). Status: OPEN.
Note (round 1204) on C1202: random circulant search finds VTW hosts with strictly positive codegree and triangle margins up to k = 8 (n = 35, S = {2,5,6,7,8,9,11,13,15,16,17}); no family yet (experiments/s41/r1204_out.txt).
Note (round 1205) on C1202: candidate algebraic family CS6: H_p = Cay(Z_p, Z_p^* minus one sextic cyclotomic class), p = 1 mod 12 (complement of GP(p, 6)); found K_k-saturated with positive codegree and triangle margins at p = 61 (k = 15) and p = 97 (k = 20); k about 2 sqrt(p). Open: saturation and margins for all p (character sums), rooted K_4 margins.
Note (round 1206) on C1202 / CS6: rooted K_r margins (r <= 4) are positive at p = 61, 97, 109, 157 and grow with p (relative margins 5.7% to 21.9% at p = 157); margins are of square-root scale, so their sign is a Jacobi-sum (cyclotomic numbers of order 6) question; K_k-saturation checked only at p = 61, 97.
Note (round 1207) on C1202 / CS6: clique number w(H_p) = 14, 16, 19, 20 at p = 61, 73, 97, 109 (about 2 sqrt(p) - 1); K_k-saturation holds at 61, 97, 109 but FAILS at 73. A selection rule for p (or a different class choice) is needed; p >= 157 not computed (time).
Note (round 1208) on C1202: single-class omission (dense, k about 2 sqrt(p)) is saturated at p = 61, 97, 109, not at 73, no visible (A, B) pattern; two-class omission {0,1} with planting in class 1 is saturated at p = 61, 73, 97, 109, 157 but k stays at 8-13. Need: density of saturated p for single omission, or a dense construction with forced saturation.
Note (round 1209) on C1202: square-order hosts fail (F168: planted class codegree-elevated); prime-order single-class omission remains the only growing candidate, with irregular saturation (Section 67).
Note (round 1210) on C1202: prime-order cyclotomic hosts (d = 4, 6) satisfy saturation and non-elevated codegree / rooted-edge counts simultaneously at p = 61, 89, 97, 109, 233 (k = 15, 14, 20, 21, 20); the two properties look independent over 17 completed hosts. C1202 reduces to: infinitely many selected primes, plus higher rooted statistics.
Note (round 1211): VTW requires random blob labels (fixed blobs: discrepancy 1). R287 transfers LAM to VTW with orbital constants about 1 (max 1.0206 on 3-4-vertex patterns at the five selected hosts). Open: orbital constants for larger patterns (5+ vertices) and the grouping / general-circuit statements on VTW.
Note (round 1213): Theorem CT63 (Section 72): (H1) selected VTW hosts with bounded orbital constants for patterns up to size O(log n) plus (H2) C1179 on VTW imply the B-target and milestone B. Orbital constants on selected hosts <= 1.0249 for all patterns on <= 5 vertices.
Note (round 1214) on (H1): clique-pattern constants C_(K_r)(H) on selected hosts: p = 89, 97 below 1 up to K_7; p = 61 grows about 1.02-1.03 per step (1.077 at K_7); they diverge as r -> k, so (H1) is needed only for patterns far below the clique size.
Note (round 1216): on VTW, whole-event grouping (R288) of two-level hierarchies has C_top about 0.91-1.20 (H_97); open: an analytic bound on the orbital creation constant of nested monotone group events (inclusion-exclusion sign control).
Note (round 1217): R289 bounds VTW group constants by e^(2 lambda_g^max) C_pat/(kappa - pi); open: remove the factor e^(2 lambda^max) by comparing Pr[E = 0 | L] on planted-type versus host-type labellings (vertex-transitivity suggests cancellation; numerics give constants about 1).

- C1222 (round 1222, item 64): small-blob vertex-transitive witness SBW: host a uniform random Cayley graph Cay(Z_N, A) (clique number (2 + o(1)) log2 N, Green-Morris), blob size B = O(1), random blob labels, planted pair between non-adjacent blobs, k = (2 - eps) log2 N. Conjecture: every monotone circuit of size 2^polylog has discrepancy <= polyloglog(n)/n on SBW (B-target; (H2) of CT63 with a random Cayley host). Motivation: auditor Proposition TT (F170) excludes large blobs; with B = O(1) the twin obstruction costs O(1). Round 1223: uniform planting is not saturated on random Cayley hosts and the saturated class is elevated (F171); withdrawn in this form.

- C1225 (round 1225, item 65): planted-clique slice target: with p ~ Unif[p0, p0 + Delta], mu_X = G(n, p), mu_Y = G(n, p) + planted K_k (k = Theta(log n), G(n, p0 + Delta) K_k-free w.h.p.), every monotone circuit of size n^(O(1)) has advantage <= (log n)^(o(1))/n (round 1226 correction: not 2^polylog, since CLIQUE_k has monotone size 2^(O(log^2 n)); n^(O(1)) suffices for R295 with t <= log2 n). With R295 and hypothesis (S) it implies milestone B. The pair B-target gives only k^2 polyloglog/n (hybrids), so cancellation across planted edges is needed.

- C1228 (round 1228, item 65; replaces C1225 after audit run 76): planted-clique slice target at scale B': under the density mixture every monotone circuit of size N^(O(1)) (N = C(n,2) variables) has advantage <= (log N)^(O(1))/N between G(n, p) and G(n, p) + planted K_k (k = Theta(log n)); with R295 and hypothesis (S) this gives superpolynomial size with log2 N - O(log log N) negations (milestone B', NOT milestone B: deficit Theta(log log N); auditor Lemma EW shows planted cliques cannot do better). C1225 withdrawn as a route to milestone B (F172).

- C1229 (round 1229, item 65): density-matched planted-clique slice target: X = G(n, p), p ~ U[p0, p0 + Delta]; Y = G(n, p') + planted K_k with p' = (Np - C(k,2))/(N - C(k,2)) (equal mean edge counts); every monotone circuit of size N^(O(1)) has advantage <= (log N)^(o(1))/N. With R295 and hypothesis (S) it implies milestone B. Satisfies all fixed-subgraph moment conditions of Lemma MM (R298, Proposition DM). Not ordered, so the hybrid lemmas R296/R297 do not apply.

- (SPR) (round 1233, item 65): structured-versus-random sprinkling at one density: for every monotone m of size N^(O(1)) and p in the window, Pr[m(W + E(K)) = 1, m(W + Z) = 0] <= tau/N and Pr[m(W + Z') = 1, m(W + E(K)) = 0] <= tau/N, W ~ G(n, p'), Z / Z' random sets of C(k,2)(1 - p) +- tau Delta pairs (counts coupled), tau = (log N)^(o(1)). By R300 it implies C1229.
- (SPR) marginal form (round 1234): Pr[m(G(n, p') + E(K)) = 1] <= Pr[m(G(n, p + delta)) = 1] + tau/N; the joint coupling of Section 93 is not needed (best coupling of indicators). r1234: for max-degree thresholds delta = 0 fails (N * defect 7841-179100 at n = 200-100000) and a few hundred extra random pairs absorb it.

- C1243 (round 1243, item 66): second-derivative sharp-threshold inequality: for every monotone g on M bits and q in (0,1), |phi''(q)| <= C phi'(q) sqrt(M log(e/phi'(q)))/(q(1-q)), phi(q) = mu_q(g). Consistent with thresholds, ANDs, tribes, dictators (orders). With R306 it gives single-star (SPR) (R307).
- C1243' (round 1244, corrected form of C1243, which is ill-posed (F175)): |phi''(q)| q(1-q) <= C phi'(q) sqrt(M (1 + log^+(1/phi'(q)))) for every monotone g on M bits; exhaustive maximum of the ratio over all monotone functions with M <= 6: 0.6292 (r1244).
- C1243'' (round 1245, replaces C1243' after F176): |phi''(q)| q(1-q) <= C phi'(q) sqrt(M (1 + log^+(M/phi'(q)^2))) for every monotone g on M bits; exhaustive max (M <= 6) 0.4263; structured families max about 0.49; thresholds <= 1/2 asymptotically (Gaussian range and Pinsker in the large-deviation range). Round 1247 (R309): proved given LV1 when phi' <= 1, and up to sqrt(1 + log M) in general; open only in the sharp-threshold window phi' > 1. Round 1248 (R310): no longer needed for single-star (SPR), which follows from PL1 + window regularity given LV1.
- C1249 (round 1249, remainder of the vertex-moment expansion, R311): for every monotone g on the N pairs, the part R_4 of Pr_planted[g] - Pr_random[g] coming from sets S spanning >= 4 vertices satisfies N |R_4| <= C kappa^4 I polylog(n) / n, I = total influence at p. With R311 this gives (SPR) for all monotone g (given the p-biased level-k inequalities).
- C1249 revised (round 1250, after R312): each fixed v is proved (R312); open is the tail: for every monotone g, N |sum_{v > v_0} R_v| <= tau (1 + Delta I) with v_0 = c log n / log log n (the shape count exp(O(v^2)) of the expansion explodes there, not the moments a^v).
- C1249 (status after F178, round 1251): false for arbitrary monotone g; the correct remaining statement is the HIGH-LAYER bound for monotone circuits of size N^(O(1)): N |sum_{v > c log n / log log n} L_v(m)| <= tau (1 + Delta I(m)) (L_v the U-expansion layers of Section 111). This is an average-case monotone lower bound for planted versus random cliques of size Theta(log n) at constant density (compare Rossman, constant k at threshold densities).
- C1252 (round 1252, high layers for polynomial-size monotone circuits; replaces the circuit-size form of C1249): for every monotone circuit m of size N^(O(1)), p' fixed, kappa <= C log n: N |sum_{v > c log n / log log n} L_v(m)| <= tau (1 + Delta I(m)), tau = (log N)^(o(1)). With R311, R312 equivalent to (SPR) at milestone-B scale. Width-based approximation is insufficient (F179); a counting bound over the terms of approximators is needed.
- C1252 note (round 1253, R314): for polynomial-size DNFs of clique indicators the high missing-set part is negligible beyond a constant number of vertices; remaining for this class: the low part 3 <= v < v_0 = O(1) in the missing-set grouping against the relative allowance (R311 / R312 use the U-layer grouping), the reverse direction of (SPR), and approximation of circuits by clique-indicator DNFs at error scale 1/N.
- C1252 note (round 1255, R316): high missing-set part negligible for ALL polynomial-size monotone DNFs (depth 2); open for CNFs (hitting sets of failing clauses) and depth >= 3.
- C1252 note (round 1256, R317): high part negligible also for monotone CNFs with sub-exponentially many clauses and for OR-of-CNFs of polynomial fan-in (depth 3); open for AND-of-DNFs and general depth.
- C1257 (round 1257, weighted branching for AND-of-DNFs): for every monotone DNF D_i of size N^(O(1)), |U| <= C log n, W ~ G(n, p'): E_W[1[D_i(W) = 0] sum_{T: F_T(W) not inside E(U)} a^(|V(F_T(W)) - U|)] <= n^(-delta) Pr[D_i(W) = 0] + n^(-C'). Gives C1252 for polynomial-size AND-of-DNFs (depth 3) via R318's branching.
- C1257: false as stated (F181, round 1258). Replaced by C1258: for every polynomial-size AND of monotone DNFs, E_W[sum over minimal repairs U with |U| = v of a^v] <= poly(n) (C kappa n^(-1/2))^v (or any bound summable at scale 1/N beyond a constant v_0); gives C1252 at depth 3.
- C1258 (round 1258) may overcount (R319 (iii)); replaced by C1259 (round 1259): for every polynomial-size AND of monotone DNFs, Pr[D(W) = 0, D(W + E(K)) = 1, every repair inside K has >= v_0 vertices] <= poly(n)(C kappa n^(-1/2))^(v_0) + n^(-omega(1)).
- C1258 / C1259 (round 1260, R320): equivalent up to poly(n) and a square root; the depth-3 target is S_v = E[#minimal repairs inside K of size >= v] <= poly(n)(C kappa n^(-1/2))^v for polynomial-size AND-of-DNFs.
- C1261 (round 1261, the remaining core after R321): for every polynomial-size monotone circuit m, Pr[m(W) = 0 and the minimal repairs of W inside K have union >= v_0 vertices] <= e^(-3 kappa)(tau(1 + Delta I(m))/(2N))^2 for some constant v_0 (kappa <= C log n, constant p'). With R311, R312, R321 it gives two-sided marginal (SPR) at milestone-B scale. Single repairs: R316 (DNF), R317 (CNF) up to squaring; unions of several small repairs open.
- C1261 note (round 1262, R322): anchored growth steps (terms with support inside X + S) cost <= C(s, v_0) kappa^s/n each while |X| < v_0; open: pendant completions (repair vertex set a proper subset of V(t) - X, other vertices attached by present pairs), where candidacy is random and Harris decoupling goes the wrong way.
- C1263 (round 1263, R323): for polynomial-size monotone DNFs, E_{K,omega}[Pr_{W'}(D_omega = 0) Pr_{W'}(union over active t of V(t cap E(K) - omega) >= v_0)] <= poly(n)(C kappa n^(-1/2))^(v_0). Implies C1261 for DNFs.
- C1261 wording after audit run 81 (auditor Lemma ULR'): the sufficient condition is (*') Pr[B'_{v_0}(m)] <= (6 max(1, kappa))^(-2 v_0)(tau(1 + Delta I(m))/(2N))^2.
- (H2) of Theorem CT68 (round 1264): condition (*') for all polynomial-size monotone circuits; proved for localized circuits (R324), single-repair DNF/CNF parts (R316, R317), anchored growth (R319, R322); DNFs reduced to C1263 (R323). Item 69.
- C1263: false in its Harris product form (F182, round 1265). Replaced by C1265: for polynomial-size monotone DNFs, E_{K,omega}[sum over minimal families T of p'^|S_T| Pr(D_omega^{S_T} = 0)] <= poly(n)(C kappa n^(-1/2))^(v_0) (R326).
- C1266 (round 1266, linear DNFs, after R327): for every linear (pairwise edge-disjoint terms) monotone DNF of polynomial size with bounded support, E_K[exp(-(mu - mu_t(K))) (c_s mu_t(K))^r / r!] <= poly(n)(C kappa n^(-1/2))^(v_0)-type bound at the (*') scale; a large-deviation statement for the weighted pair count mu_t(K) inside the binomial random set K.
- C1266: proved for bounded term support (R328, round 1267). (H2) holds for every linear monotone DNF with bounded support, of any size. Next: general DNFs via decomposition into linear pieces plus overlap cores (C1267).
- C1267 (round 1267): every polynomial-size monotone DNF with bounded support decomposes into O(1) linear sub-DNFs and an overlap core whose contribution to Pr[B'] is controlled by forcing (R326); target (H2) for all bounded-support polynomial-size DNFs.
- C1268 (round 1268, after R329): polynomial-size bounded-support DNFs with heavy pairs (pair-degree > d): force the heavy pairs (kernels) and apply R329 to the light remainder; bound the number of kernels and the cost of forcing; target (H2) for all polynomial-size bounded-support DNFs.
- C1269 (round 1269, kernel iteration for bounded-support DNFs, after F183): after forcing the kernel parts of a minimal active family, the residual DNF fails with probability at most n^(-C) times the inverse of the number of families with the same in-K pattern, iterated over kernels of increasing size (at most C(s,2) levels); gives (H2) for all polynomial-size bounded-support DNFs.
- C1270 (round 1270, after R330): bounded-support polynomial-size DNFs with many heavy pairs: given the heavy-pair pattern P the DNF D^P is light (pair-degree <= d); bound B' when repairs inside K switch on many absent heavy pairs inside E(K) simultaneously (each adds only endpoints already in K; all D^(P') share the same far part).
- C1270 (round 1271): resolved by R331 up to the BK-type step (bounded overlap of residual witnesses through light pairs of degree <= d), which must be written out in full. Remaining for (H2) on polynomial-size DNFs: unbounded term support; for circuits: CNF / depth-3 union forms and general depth.
- C1271 (round 1271, after audit run 82): the multi-heavy case of R331: terms whose missing set inside K consists of several heavy pairs, for the minimal-repair event (Section 121). Note: C1265 is false as stated (audit run 82); R323 to R329 bound the larger Section 123 event, which suffices for linear / bounded pair-degree DNFs but NOT with heavy pairs.
- C1270: NOT resolved (R331 restricted).
- C1271: reduced by R332 (round 1272) to residual richness of heavy pairs. C1272 (round 1272): bounded-support polynomial-size DNFs with many heavy pairs of moderate degree (d < deg <= C log n) whose full residuals fail with probability n^(-O(1)) or more; R329's exponent degrades if d is raised.
- R331 BK step: completed by R333 (round 1273). (H2) for bounded-support DNFs with rich heavy residuals now holds with explicit constants (R329 + R331 + R332 + R333). Open: C1272 (moderate-degree heavy pairs), unbounded support, CNF / depth-3 union forms, general depth.
- After R334 (round 1274): (H2) for polynomial-size DNFs is reduced to support O(log n); the bounded-support constants do not reach that range (needs s^3 d <= log n / (2 log 6 kappa)). C1274: (H2) for polynomial-size DNFs of support O(log n), or a counterexample. Item 70.
- C1274: resolved for pair-degree n^(o(1)) by R335 + R334 (round 1275). Remaining DNF case: pairs of degree n^(Omega(1)) whose residuals (terms of size up to O(log n)) may fail with probability n^(-O(1)); C1272 restated for this regime.
- C1276 (round 1276, type (B) repairs): for polynomial-size DNFs and heavy threshold d = n^(1/2-eps), Pr[D(W) = 0, minimal repairs inside K completing terms with absent heavy pairs have union >= v] <= n^(-4-Omega(1)) for constant v; single heavy pair done (R331, R333); multi-heavy terms need E_P exp(-X) with X increasing in the heavy pattern P (Harris/FKG or cluster expansion over shared heavy pairs).
- C1277 (round 1277, replaces C1276 for multi-heavy terms): E_P[exp(-c X(P)) Y(P)] <= n^(-4-Omega(1)), X(P) = sum over terms with all heavy pairs present of p'^|light(t)|, Y(P) = expected number of type-(B) active families with union >= v; activity and Janson weights agree up to the constant p'^(-C(2c+5, 2)) (Section 137).
- C1277: false as stated (F186, round 1278). C1278: recursion through forced heavy pairs: Pr[kind (ii), union >= v] <= sum_h a^2 Pr[B'_{v/2-2}(D^h)] (R330), each level forcing a new absent heavy pair inside K; conjecture: closes with v_0 = v_0(c) independent of kappa.
- Hypothesis (S) of R295 (slice sizes): proved by R337 (round 1279, Lemma SLS) with sizes (2t+1)s + O(t^2); no longer an open hypothesis of the main chain.
- C1278: superseded (round 1280) by auditor Corollary ENC' (audit run 83) with R334; the halving recursion loses (6 kappa)^(v+4) and closes alone only for c < 5/4 - eps/2.
- C1279 (round 1280, item 70): large-repair event: for every monotone circuit m of size N^c there is j = j(c) with Pr[m(W) = 0, some minimal repair inside K has >= j vertices] <= n^(-5). With R338 this gives (*') for monotone functions with minterms of n^(o(1)) pairs. Section 140.
- C1279: false (F187, round 1281; edge-count threshold).
- C1280 (round 1281, item 70): first-moment large-repair target: for monotone circuits g of size N^c there is j = j(c) with E[C(|K|, v_0) 1_{L_j(g)}] <= tau (1 + Delta I(g)) / (C N), L_j(g) = {g(W) = 0, some minimal repair inside K has >= j vertices}. With R338 and R339 this gives (H2') for functions with minterms of n^(o(1)) pairs. Section 141.
- C1281 (round 1282, item 70): kappa-factor in (H2'): for monotone circuits m of size N^(O(1)) and constant u, E[#{minimal repairs U inside K, |U| = u}; m(W) = 0] <= C(u) (1 + Delta I(m)) tau / N, i.e. the factor kappa^u of Lemma RMI (choice of u - 2 further vertices of K) is paid by the allowance or cancels. Fails for no known circuit; RMI gives it up to kappa^u / (tau Delta). Section 142.
- C1281: false (F188, round 1283; max-degree threshold).
- C1282 (round 1283, item 70): signed tail: |sum_{v >= v_0} L_v(m)| <= tau (1 + Delta I(m)) / (2N) for every monotone circuit m of size N^(O(1)) at kappa = Theta(log n), tau = (log N)^(o(1)); repair-event bounds (H2), (H2') are false in general (F187, F188) and suffice only for classes with small repair mass (localized circuits, DNFs). With (H1) it gives (SPR) and milestone B (CT68 structure, R295, R337). Section 143.
- C1283 (round 1284, item 71): for f(U) = OR_{x in U} [c_x(U) >= r_x] (degree-type, c_x(U) = number of absent pairs from x to U - x), the Moebius coefficient mu_f(U) vanishes unless U is covered by critical vertices with sum of thresholds >= |U| - 1 (up to inclusion-exclusion over sets of critical vertices); with it, the signed tail C1282 holds for degree-threshold functions. Evidence: r1284 (v_0 = 5: signed tail consistent with 0, absolute 798/N at n = 100). Section 144.
- C1283: false as stated (round 1285; the Moebius support of an OR of m variables is every nonempty subset). Replaced by C1284.
- C1284 (round 1285, item 71): signed tail for the max-degree threshold: with Lemma CSV (R342) for single critical vertices and a bound O(kappa I/n) (relative) for two or more critical vertices in K, N |sum_{v >= v_0} L_v| <= C(v_0) kappa^(O(v_0)) sqrt(log n / n) I(g) <= tau (1 + Delta I(g)) for n large. Section 145.
- C1284 (refined, round 1286): for the max-degree threshold the signed tail is bounded by (i) the non-geometric correction of the degree law (order kappa^2 / n relative) plus (ii) configurations with more than v_0 / 2 critical vertices in K; prove both bounds (local limit theorem for degrees given the rest; probability of many critical vertices in K). By R343 this gives C1282 for degree thresholds. Section 146.
- C1285 (round 1287, item 71): structural reduction for the signed tail: for every monotone circuit g of size N^(O(1)), the restriction U -> g(W + E(U)) to subsets of K can be written (up to an error within the allowance) as a combination of thresholds [Phi_i(U) >= r_i(W)] of polynomial count statistics with monomials of bounded size whose thresholds have locally smooth laws over W; with R344 this gives C1282. Section 147.
- C1286 (round 1288, item 71): joint smoothness recovers the order lost per gate: for a monotone circuit whose gates threshold count statistics of the input or of earlier gates, the signed tail is O(eps^(c v_0)) for some c > 0 independent of the number of gates, using a joint local limit theorem for the gate thresholds instead of independent weights (Lemma COMP loses one order per gate under independence). Section 148.
- C1287 (round 1289, item 71): last-crossing principle: the signed tail of a monotone g is small whenever the threshold crossed by the vertices of K (the last crossing) has a locally smooth law over W; test the lattice case: for weights supported on a coset r = r_0 mod q, compute sum over the coset of A(m, r, s) (Lemma CSV) and decide whether arithmetic last crossings give large signed tails. Section 149.
- C1288 (round 1290, item 71): local smoothness of last crossings for polynomial-size monotone circuits: for every gate threshold that the vertices of K can cross, the law over W of the remaining distance to the threshold (in the natural unit of the gate's statistic) has consecutive ratios 1 + o(1) on the scale O(kappa); by R343-R346 this is the arithmetic content of C1287. Section 150.
- C1286 (restricted, round 1292): with Lemma ACT (R347), it suffices that for simultaneously active gates the order lost is per independent statistic (rank of the active count statistics), not per gate; OR of thresholds of one statistic loses nothing. Section 152.
- C1286: replaced by C1289 (round 1293).
- C1289 (round 1293, item 71): for gates that are thresholds of integer combinations of d base count statistics (monomials <= t) with locally geometric joint weights, any Boolean combination has weighted tail O(eps^(ceil(v_0/t) - d - 1)), independent of the number of gates; with R347, d is the rank of the active base statistics. Evidence: r1293 (d = 1 exact, d = 2 loss d or d + 1 for k <= 6). Section 153.
- C1289: replaced by C1290 (round 1294; the d + 1 losses are window artifacts by Lemma DIFF).
- C1290 (round 1294, item 72): finite-difference smoothness of active gate thresholds: for every active gate of a polynomial-size monotone circuit at a random (W, K) in the milestone-B regime, the law over W of the distance to its threshold (natural unit) satisfies |Delta^j w| <= C_j sigma^(-j) max w for j < v_0, sigma -> infinity; with R347-R349 this gives C1282 for circuits of count-threshold gates. Section 154.
- C1291 (round 1295, item 72; refines C1285): local/global dichotomy: for every polynomial-size monotone circuit g and random (W, K) in the milestone-B regime, F(U) = g(W + E(U)) = F_loc OR F_glob up to an event within the allowance, with F_loc of small repair mass (ENC-type bound) and F_glob = [Phi(U) >= r(W)] with a finite-difference-smooth threshold law (C1290). Section 155.
- C1291 (status, round 1296): with Lemma SPLIT (R350) the dichotomy reduces to the existence, for each gate of a polynomial-size monotone circuit at a typical (W, K), of a splitting F = F_loc OR F_glob (F_loc of small repair mass, F_glob a count threshold with smooth law under conditioning on F_loc(empty) = 0). Section 156.
- C1291 (status, round 1297): with R351 the open parts are (1) existence of a local/global decomposition of each gate at typical (W, K), (2) the union over polynomially many local parts in the remainder (sum of repair-inside-K probabilities), (3) C1290 for global counts of local structures (K4-count test at n = 40 inconclusive). Section 157.
- C1292 (round 1298, item 72; makes C1291 precise): influence cut: gates of influence <= I_0 = (log n)^C are local, others global; (i) local gates feeding the topmost global gates and the output can be grouped so that Lemma REM applies with total influence <= poly(I_0) x (number of distinct active local functions, O(1) in expectation); (ii) global gates satisfy C1290. Section 158.
- C1292: false as stated (F190, round 1300).
- C1293 (round 1300, item 72): cut at count-threshold gates: every gate of a polynomial-size monotone circuit, restricted to subsets of K at a typical (W, K), is constant, or a local function with a repair inside K (rare, encoding bound), or a threshold of a count statistic of the added pairs whose threshold law satisfies C1290. Section 160.
- C1290 (status, round 1301): holds for subset-count gates (binomial laws, Lemma SUB / R354) with rate sigma_S^(-(ceil(v_0/2)-1)) up to Hermite factors; open for gates that are not thresholds of counts.
- C1294 (round 1302, item 72): LLT' (uniform derivative local limit theorem): for B = Bin(M, p'), j <= C log^2 n and |x - M p'| <= sigma^(1+o(1)), |Delta^j Pr[B = x]| <= C_j (1 + |x - M p'|/sigma)^j sigma^(-j) max(Pr[B = x], Pr[B = x + j]); with R355 it gives C1282 for all edge-count thresholds. Section 162.
- C1294: proved in a sufficient form by R356 (round 1303, Lemma BIN-DIFF, extra sqrt(j)).
- C1295 (round 1305, item 73): characteristic-function decay for subgraph counts with a linear perturbation: for connected H, #H(G(m, p')) plus a polynomially bounded linear statistic has |phi(theta)| <= exp(-c sigma^2 theta^2) on |theta| <= theta_0 and <= n^(-omega(1)) on [theta_0, pi], uniformly over the conditioning on pairs touching K outside probability n^(-5); with R354 + R358 this gives C1290 and C1282 for H-count thresholds. Section 165.
- C1295: replaced by C1296 (round 1307; unit-scale route inefficient).
- C1296 (round 1307, item 73): mesoscopic Fourier bounds for subgraph counts (conditioned on pairs touching K): (i) X int_{|theta| <= theta_1} |phi - g-hat| = o(1/(sigma_T polylog)) with X of order kappa^2 n and g-hat a one-term Edgeworth approximation; (ii) int_{theta_1 <= |theta| <= pi} |phi(theta)|/|theta| d theta = o(1/(sigma_T polylog)). With R359 this gives C1282 for triangle (and connected subgraph) count thresholds. Section 167.
- C1297 (round 1308, item 73; the rest of C1296 (ii) for triangles): (a) |phi(theta)| bounds on [theta_1, n^(-1+delta)] (cumulant expansion or many-vertex decoupling); (b) near theta = pi: the parity of the conditioned triangle count is nearly unbiased, |E(-1)^(T+L)| small, via a decoupling without frequency doubling (Gowers-type bound for the GF(2) cubic). Section 168.
- C1297 (status, round 1309): (b) narrowed by R361 to the window |theta - pi| < n^(-1+delta); (a) the window theta in [theta_1, n^(-1+delta)] remains.
- C1298 (round 1310, item 73): scaling of the signed tail of G2 = [exists x: deg x >= d and tri(x) >= t] with n (n = 40, 60, 80, 100 at matched threshold quantiles): decide between slow cancellation (Lemma COMP order ceil(v_0/t) - 2, polynomially small relative to the allowance) and an obstruction to C1282. Section 170.
- C1298 (status, round 1311): G2 does not cancel at v_0 = 5 (n = 40..80) but cancels at v_0 = 7 (n = 60): composition order loss, not a counterexample to C1282.
- C1299 (round 1311, item 73): if at most k independent count thresholds are simultaneously active at a typical (W, K), the signed-tail requirement holds with v_0 >= t (k + 2); C1282 at polynomial size then needs k = O(1) at typical (W, K). Section 171.
- C1299 (refined, round 1312): at typical (W, K) the signed tail decomposes over active-threshold configurations at critical vertices, each contributing O(polylog) times the single-threshold signed tail (activity probability r_i/sigma_i balances the lost order sigma_i/r_i), so C1282 holds with a polylog-relaxed tau; the rank of the active statistics governs the order. Evidence: G2 (v_0 = 7 cancels), G4 (v_0 = 7 cancels). Section 172.
- C1297 (status, round 1313): (b) settled by auditor DEC1'' (audit run 88); (a) the window [theta_1, n^(-1+delta)] remains.
- C1299 (status, round 1313): proved for ANDs of independent degree-type thresholds at one vertex (R362); open for non-binomial or dependent statistics.
- C1297 (status, round 1314): (a) narrowed by R363 to C1300.
- C1300 (round 1314, item 74): for the (conditioned) triangle count, |phi(theta)| <= n^(-2-epsilon) on c/(n log n) <= |theta| <= C sqrt(log n)/n (decoupling over many vertices as in Gilmer-Kopparty). Section 174.
- C1301 (round 1315, item 74): conditions (J) (joint local smoothness and nondegeneracy of active count-threshold distances at scale n^eps) and (A) (exponential moment of the number of active count-threshold gates) hold for every polynomial-size monotone circuit whose gates are count thresholds; with R366 this gives C1282 for count-threshold circuits at the milestone-B' scale. Section 175.
- C1302 (round 1316, item 74; core of C1293): quasi-sunflower approximation at fine precision: every monotone circuit of size N^(O(1)) agrees outside probability polylog/N (under G(n, p') and the planted law) with a function whose restrictions to subsets of K at typical (W, K) are local or count-threshold combinations satisfying (J), (A). With R366 this gives C1282 at the B' scale. Section 176.
- C1303 (round 1317, item 74): quasi-polynomial ENC': monotone DNFs with L <= n^(C log log n) terms of support <= C log n vertices have signed U-expansion tail O(polylog/N) at kappa = Theta(log n); with inverse-polynomial per-gate robust-sunflower approximation this gives C1302 for the local part of every polynomial-size circuit. Section 177.
- C1303 (status, round 1318): holds via R367 (modulo auditor ENC') for DNFs with log L = o(log n (log n/log s)^(1/4)).
- C1304 (round 1318, item 74): fine-precision approximation: every monotone circuit of size N^c is approximated, with per-gate error N^(-c-1) under both the density-matched null and the planted-clique law, by DNFs with log L = o(log n (log n/log s)^(1/4)) terms of support s <= polylog plus count-threshold parts satisfying (J), (A). With R366 and R367 this gives C1282 (hence milestone B' with (H1)). Section 178.
- C1304: replaced by C1305 at constant density (F193, round 1320).
- C1305 (round 1320, item 74): count-threshold approximation: every monotone circuit of size N^c is approximated with per-gate error N^(-c-1) under both laws by bounded Boolean combinations of count thresholds (bounded monomials, (J), (A)) and local DNFs inside QENC's range; with R366, R367 this gives C1282 and, with (H1), milestone B'. Section 180.
- C1305 (status, round 1321): bounded-combination form false (F194); replaced by C1306.
- C1306 (round 1321, item 74): mean-field count-threshold approximation: level by level, active gates restricted to subsets of K are thresholds of a bounded number of distinct count statistics (up to rare patterns), seen by the next level through concentrating empirical distribution functions; the signed tail then reduces via R365, R359 to smooth mean functions plus fluctuations of relative order m_P^(-1/2). Section 181.
- C1306 (status, round 1322): supported numerically for m = 10 n inner gates (n = 40); the intermediate regime (moderate gates per pattern, several active thresholds) does not cancel at v_0 = 5 (m = n); restate C1306 with both regimes (mean-field for large m_P, MDIFF with v_0 >= t(k+2) for small). Section 182.
- Map (round 1362, R404): the planted-clique slice route has a one-sided regime (dominated laws, ceiling about log2 n - 2 log2 k, target C1317) and a two-sided regime (matched laws, ceiling log2 N - O(log log N), target C1313/C1314); hybrids do not help (F206). Section 223.
- C1318 (round 1363, item 78): hybrid negative side. For Y = G(n, p - d*/2) + K_k every monotone circuit of size n^(O(log n)) has advantage >= -k^2 polylog(n)/n^(3/2). If the slice lemma needs only the negative direction under hybrid laws (unproved), this gives about 1.5 log2 n - 2 log2 k negations. Evidence: R405 (degree statistics). Section 224.
- C1318 (status, round 1364): premise false (TWODIR, R406: both directions enter PREC); superseded by FLOOR (R406): best planted-clique law is near-matched, 1 - d/d* ~ n^(-1/2), with floor ~ k^2 sqrt(log n)/n^(3/2) and ceiling ~ 1.5 log2 n. Section 225.
- C1319 (round 1364, item 78): degree-corrected planted laws. Find a planted law (clique plus degree and edge-count correction, or another moment-matched planting) separated by an NP function with constant advantage whose monotone precision floor is N^(-1+o(1)); compute the floors of codegree and local triangle statistics first. Needed for the slice route to go beyond about 1.5 log2 n negations. Section 225.
- C1319 (status, round 1366): first-moment degree correction (R408) lowers the floor by about one order of magnitude (residual about 5e-3 at n = 200 versus target N^(-1+o(1)) about 5e-5); next: match triangle count and degree/codegree dispersion, and run a null control for the threshold-max estimator. Section 227.
- C1319' (round 1367, refinement of C1319): find a planted law separated by an NP function with constant advantage whose star law at each vertex and joint law of pairs of stars are within total variation N^(-1+o(1)) of the null's; global moment matching is insufficient (F208), the binding statistics are local extremes. Section 228.
- C1319 (status, round 1367): Yc floor at n = 200 is about 6e-3 in extreme statistics only (R409); Yc2 made it worse (F208); Thread B paused.
- C1317 (status, round 1368): edge-coordinate robust-sunflower accounting fails at threshold density for every k (R410 OBST, F209); next step is vertex-level clique-sunflowers: find a term-count bound L_v(l, p, beta) with S L_v^2 q_Y(l) <= (log n)^(-C) at S = n^(ln n), or replace the AND-gate union bound. Section 229.
- C1320 (round 1369, item 79): vertex-spread robust clique-sunflower lemma: every family of more than L l-sets (l >= sqrt(k)) contains a beta-robust clique-sunflower under G(n,p), with ln L <= c l^2 ln(1/p)/2 + O(l ln(l ln(1/beta))) and c < 1/2. With l about sqrt((k-1) ln n/(1-2c)) it satisfies the AND budget at S = n^(ln n) at threshold density. Section 230.
- C1317 (status, round 1369): reduced to C1320 plus a gate-level Harris bound (HARRIS-AND, R411) for the AND charges; union-bound schemes with l <= sqrt(k) are excluded for every sunflower bound (OBST-V). Section 230.
- C1320 (status, round 1370): false for k < about (ln n)^3/(ln l)^2 (CLQF, R412, F211).
- C1320' (round 1370): C1320 restricted to the near-complete regime k >= (ln n)^3 (p = 1 - Theta(ln n/k)), where the clique family is robust through large kernels. Section 231.
- C1317 (status, round 1370): for k < (ln n)^3 only gate-level Harris charging (HARRIS-AND, R411) remains; for k >= (ln n)^3 C1320' is open. Section 231.
- C1320' (status, round 1371): false (RANDF, R413, F212).
- C1321 (round 1371, item 79): differential accounting: bound adv(m) - adv(A~) by charging each gate's (propagated) error event by its advantage E_Y - E_X rather than its probability, with a per-gate bound of HARRIS order (max g/e); the first route to C1317 at threshold density not excluded by R411-R413. Section 232.
- C1317 (status, round 1371): one-sided per-gate approximation accounting closed at threshold density (R411-R413); only C1321 remains on this route. Section 232.
- C1321' (round 1372, refinement of C1321): for monotone circuits of size n^(ln n) at threshold density, sum over gates of adv(approximated inputs of g) times P[remainder R_g sensitive to g] <= (log n)^(-C); a global influence budget, since per-gate charges are of the order of input advantages (R414), which are only polynomially small. Section 233.
- C1321' (status, round 1373): supported on an OR-of-ANDs circuit (R415): the per-gate quantity is the advantage of 'gate on and remainder off', and the absolute sum is tight; needs an order-independent formulation and tests on deeper circuits. Section 234.
- C1321' (status, round 1374, Shapley form): for monotone circuits of size n^(ln n) at threshold density with approximators, sum over gates of |phi_g| <= (log n)^(-C), phi_g the Shapley charge of g's approximation error (R416); item 80 target. Section 235.
- C1321' (status, round 1375): Shapley charges can be negative (F213); the quantity to bound is the context-weighted input advantage sum_g a_g I_g, which controls sum |phi_g| to first order for independent gates (R417). Section 236.
- C1321' (status, round 1376): budget sum_g a_g W_g with W_g = Owen path influence plus interaction weight (R418); W_g <= 0.81 on a depth-3 instance; open whether bounded for deep remainders with planted correlations. Section 237.
- C1322 (round 1377, item 80): for read-once monotone remainders with independent inputs (means q_j, q_j + a_j), sum_i |phi_i| <= C sum_j a_j Inf_j(R; q) + O(a^2) with an absolute constant C (1.62 suffices on alternating trees of depth <= 10, R419). Section 238.
- C1322 (status, round 1378): false (F215).
- C1322' (round 1378): for every monotone remainder with independent inputs, first order, sum |phi| <= C max_j (a_j/q_j) max(1, sum_j q_j Inf_j(R; q)); proved for substitute and complement remainders (R420), supported on trees, flat ORs and fan-out graphs. Section 239.
- C1322' (status, round 1379): worst ratio 1.294 over 4000 random monotone DNFs (J <= 8) plus hill climbing (R421); extremal case a substitute pair with probabilities near 1.
- C1323 (round 1379, item 80): for monotone circuits of size n^(ln n) at threshold density, sum_g q_g Inf_g(R_g; q) <= n^(O(1)) (remainders as functions of the approximated gates). With C1322' and RA (R421) it gives C1321' for first-order, independent-gate charges. Section 240.
- C1323 (status, round 1380): ill-posed under duplication (F216); replaced by C1323'.
- C1323' (round 1380, item 80): for monotone circuits of size n^(ln n) at threshold density, the quotient-game Shapley charges over distinct approximated gate functions, under their true joint law, satisfy sum_d |phi'_d| <= (log n)^(-C). Section 241.
- C1323' (status, round 1381): by COUP (R424) it suffices to bound P[the planted clique flips some error indicator] or a weighted version (flips weighted by the change of R(g) - R(0)); correlation produced no cancellation on the tested graph circuit (R423). Section 242.
- C1323' (status, round 1382): by WCOUP (R425) the budget is the total plus twice the substitution loss E[sum_i (u_i(X) - u_i(Y))^+]; the union bound over distinct gates works only below about 1/rho(l) distinct gates. Section 243.
- C1323' (status, round 1383): on graph circuits the charges did not cancel (R423, R426), so the WCOUP loss is a bookkeeping overestimate; the gap is to bound the total for structured gate families. Section 244.
- C1313/C1314 (status, round 1384): coupling-based charge bounds (COUP, WCOUP, GCOUP) are first order and lose the second-order cancellation of the matched law (R427); they cannot address these conjectures. Section 245.
- C1324 (round 1384, item 81): for every family of clique indicators of size <= l <= 3k/4 at threshold density, the OR of the family has advantage at most C rho(l) polylog(n) under the dominated law, uniformly in the number of terms (extends HARRIS R402 and HARRIS-S R403). Section 245.
- C1324 (status, round 1385): holds for families with Janson overlap Delta = O(polylog n) by JH (R428); open for heavily overlapping families (Delta >> 1), where JH gives only g(l) sqrt(Delta). Section 246.
- C1324 (status, round 1386): holds for polylog local overlap degree (SM, R429) or polylog Delta (JH); heavy-overlap clique families show true adv <= g(l)/e (CF); remaining: a sharp lower-tail estimate of mu P[A(N)=0] for heavy-overlap families, and sunflower unions. Section 247.
- C1324 (status, round 1387): also holds for unions of non-robust sunflowers with bounded multiplicity s_max and polylog cross overlap (MSF, R430); open when terms lie in very many sunflowers or cross overlap is large. Section 248.
- C1325 (round 1388, item 81): every family of l-sets with no beta-robust clique-sunflower at threshold density has local overlap degree Delta/mu <= (ln(1/beta))^(O(1)) polylog(n); with SM (R429) it gives C1324 for all plucked families. Evidence: CLQF and RANDF families (R431). Section 249.
- C1325 (status, round 1389): proved for l = 3 and for the top kernel level for every l (TRI, R432); open for kernels of size 2..l-2. Section 250.
- C1325 (status, round 1390): proved for l = 3, 4 and with D <= C_l ln(1/beta)^(l-2) for each fixed l (R433); open uniformly in l.
- C1325' (round 1390): every family of l-sets with no beta-robust clique-sunflower has Delta/mu <= C l^(O(1)) ln(1/beta); evidence: edge-kernel masses at most about 3.3 ln(1/beta) for l = 4 (R433). Section 251.
- C1325' (status, round 1391): false (STARS, R434, F219).
- C1326 (round 1391, item 81): nested star unions of depth j <= sqrt(k-1) at threshold density give non-robust families with Delta/mu >= (c ln(1/beta))^j; if true, C1325 fails for k >> (ln ln n)^2 and C1324 for plucked families must be argued through the true advantage, not the local overlap. Section 252.
- C1327 (round 1392, item 81): for every family with no beta-robust clique-sunflower, adv <= polylog(n) max_b rho(b) p^C(b,2) times the number of kernel levels (kernel-chain gating, GATE R435), independent of the local overlap. Proved for families with a common kernel at every level. Section 253.
- C1327 (status, round 1393): consistent with Monte Carlo for up to three kernels (R436); the open case is many kernels per term, where an additive GATE sum would degrade to a union bound. Section 254.
- C1328 (round 1394, item 82): for every plucked family (no beta-robust clique-sunflower) at threshold density, sum_(a>=2) [k]_a/[n]_a E_X[N_a] <= polylog(n) max_b rho(b) p^C(b,2), N_a the expected number of pivotal a-sets (R437); implies C1327 and C1324. Section 255.
- C1328 (status, round 1395): pair part (a = 2) proved for every clique family (PAIR, R438); open for pivotal sets of size a >= 3. Section 256.
- C1328 (status, round 1396): with MIX (R439) the a >= 3 part is controlled up to the overlap factor 1 + Delta/mu; C1328 reduces to C1329.
- C1329 (round 1396, item 82): every family of l-sets (l <= 3k/4) with no beta-robust clique-sunflower at threshold density has Delta/mu <= n^(1 - c/k)/polylog(n); with MIX it gives C1324 for all plucked families. Section 257.
- C1329 (status, round 1397): supported by exact depth-1 and depth-2 nested stars (overlap <= V^0.46, R440); separate caps fail (F221); a proof must couple non-robustness with vertex consumption. Section 258.
- C1330 (round 1398, item 82): for the error events of approximated AND gates (monotone or not), the a >= 3 part of PIVG is at most polylog(n) times its pair part at threshold density; with PAIR for ORs of monomials this bounds every gate error by g-type weights. Section 259.
- C1331 (round 1399, item 82): for monotone circuits of size S at threshold density, the distinct minimal switching sets of all gate errors satisfy sum_a [k]_a/[n]_a E|Pi_a| <= S^(o(1)) max_g (switching weight of one gate error); with TV (R442) this bounds the global budget by one probability. Section 260.
- C1331 (status, round 1400): on the trivial clique circuit distinct switching pairs are half the per-gate sum (OR remainder) and switching k-sets are disjoint across gates (R443); nontrivial circuits untested. Section 261.
- C1331 (status, round 1401): now the only door to superpolynomial bounds in the covering framework (per-gate capacities are n^(-2+o(1)), F222, R444). Section 262.
- C1331 (status, round 1402): naive form refuted (F223, R445). Replaced by C1332: propagation-weighted distinct switching mass at a <= k/2 is at most S^(O(1)) n^(-Omega(a)) at threshold density. Section 263.
- C1332 (status, round 1403): refined to C1333: for S <= n^(ln n), after the approximation step the output-pivotal switching mass at size a <= l is at most S^2 n^(-c a); propagation alone gives only a constant factor (R446, F224). Section 264.
- Item 82 closed (round 1404): C1329 open (strong support), C1330 open, C1331 naive form refuted, C1333 is the target of item 83; F222 now heuristic (R447). Section 265.
- C1334 (new, round 1405, refines C1333): error mass at switching-set size l+1-j is at most S^(O(1)) p^(j l - C(j,2)) times the mass at size l+1; proved for the drop-three circuit (R448); open where inputs carry many overlapping terms (CAP setting, R444). Section 266.
- C1335 (new, round 1406, replaces C1334 after F225): (a) rarely-on gates (input probability <= n^(-epsilon)) obey the DROP3 decay; (b) constant-probability gates have pair capacity n^(-2+o(1)) and small circuits must contain n^(omega(1)) rarely-on gates on most planted paths. Section 267.
- C1336 (new, round 1407): for every approximated circuit detecting the planted clique with advantage adv at threshold density, P_K[some error on the path of K switches with minimal size > l] >= adv n^(-o(log n)); with R450 (iv) and R443 it gives S >= n^(Omega(log n)) for k = ln n. C1335 (b) is superseded: constant-probability gates also pay large switches (shares 0.29 to 0.52). Section 268.
- C1336 (status, round 1408): proved for depth 2 with edge-disjoint inputs (R451). C1337 (new): for any approximated circuit with P[C(X) = 0] >= beta, the output-pivotal small-switch mass over AND gates is at most polylog(n) ln(1/beta) rho* gamma; implies C1336. Section 269.
- C1337 (status, round 1409): proved for read-once formulas with prod_i d_i <= n^(2-eps) p (R452); open for circuits with sharing, where path multiplicity multiplies the bound; suggested route: charge each switch to one canonical path. Section 270.
- C1338 (new, round 1410, refines C1337): with leaves read-once and canonical charging, small-only <= 2 rho* ln(1/beta) prod_i nu_i with nu_i <= 1 + Delta_i/mu_i <= n^(o(1)); open: leaf sharing and witness counts over log n levels. Section 271.
- C1339 (new, round 1411, refines C1338): small <= 2 rho* ln(1/beta) prod_i (nu_i + nu_sh,i) gamma, gamma = correlation factor of overlapping leaf supports <= max (1 + Delta/mu); leaf sharing itself is handled (R454). Section 272.
- C1340 (new, round 1412, refines C1339): per-level factors nu_i, nu_sh,i, gamma_i of the small-switch ceiling are 1 + n^(-Omega(1)) except on levels with gates on in X with probability n^(-o(1)) (there polylog); product n^(o(log n)); implies C1336. Section 273.
- C1341 (new, round 1413, replaces C1340 after F226): leaf-level pivotal expansion adv <= sum_t (rho* gamma)^t E[N_t]; t = 1 is Lemma INF (R456); needed: terms t <= l/2 are n^(-Omega(t)) and terms t > l/2 obey the Razborov-type capacity (R450) for circuits of size n^(O(log n)). Section 274.
- Item 83 closed (round 1414): C1336 open (depth-2 case OPEN GAP per audit run 102, provable with the Janson correction for edge-disjoint gates); C1341 is the target of item 84; R451-R455 bounds read with ln(1/beta) + Delta_W/2 (R457). Section 275.
- C1342 (new, round 1415, refines C1341): for approximated circuits of size n^(O(log n)) at threshold density, E[N_(t+1)]/E[N_t] <= n^(2-eps) p for t <= l/2 (minimal jointly pivotal leaf sets); t > l/2 via R450. Section 276.
- C1343 (new, round 1416, replaces C1342 after F227): overlapping-support KILL: adv <= (1 - beta) sum_t (rho* gamma_t W)^t; detection with constant advantage needs W >= n^(2-o(1)) p/gamma; question: can approximated circuits of size n^(O(log n)) have such certificates with gamma_t = n^(o(t))? Section 277.
- C1344 (new, round 1417, refines C1343): split at t = k/2: for t <= k/2, gamma_A <= C^t (data C about 1.5 per shared vertex); for t > k/2 forced overlap gives Razborov-type weights; with W <= n^(o(1)) this would give adv <= n^(-2+o(1)) p^(-1) + S^(O(1)) n^(-Omega(k)). Section 278.
- C1345 (new, round 1418, refines C1344): the small-t part is irrelevant for real detectors (R461); needed: the forced-overlap part T_large lost by the approximation is at most S^(O(1)) L^2 [k]_(l+1)/[n]_(l+1) (Razborov counting in the forced-overlap regime). Section 279.
- C1346 (new, round 1419, refines C1345): small-t switches of approximated circuits are paid by local false positives (approximator term, C1329); large-t switches by Razborov-type AND errors (C1345). Open: union over perturbations X + E(A) in (a). Section 280.
- C1347 (new, round 1420): C1346 (a) is reduced to C1329 by Lemma FP (R463); with C1345 this gives S >= n^(Omega(log n)) for k = ln n. Open: C1329 and C1345. Section 281.
- C1348 (new, round 1421, refines C1345): every output switch missed by the approximation has, on a canonical certificate path, an AND gate whose error switches with a minimal set of more than l vertices, except with probability adv(C~) + n^(-Omega(1)); with R464 this gives S >= n^(0.44 k - o(k)) at k = ln n. Section 282.
- C1348 (status, round 1422): premise explicit (missed switches with t > k/2 only); small-t switches of the true circuit are its own local false positives and need a separate KILL-type bound (C1343-C1344 applied to C). Section 283.
- C1349 (new, round 1423, replaces C1348 after F230): P[some error on the canonical tree is of Razborov size] >= c P[missed switch with t > k/2] (data c >= 0.28 at n <= 24); with R464 gives S >= n^(0.44 k - o(k)). Also needed: local false positives of C at most adv/4 (R466). Section 284.
- Item 84 closed (round 1424): open: C1349 (constant share of Razborov-size errors on canonical trees), C1329 (overlap condition), hypothesis of R466 (local false positives of the true circuit at most adv/4); C1343/C1344 (a) read with C(W,t) in place of W^t (audit run 103). Section 285.
- C1349 (status, round 1425): proved for the chain detector with c -> 0.98 at k = ln n (R468); F230 shares (0.28-0.77) were a small-n artefact of extra k-cliques. Open for general circuits (first discarded union depends on X). Section 286.
- C1349 (status, round 1426): holds for chain, balanced, drop3 detectors with K canonical (c >= 0.61 at p <= 0.43; >= 0.957 at p = 0.14) by exact enumeration (R469); open for non-exact small circuits. C1343, C1344 withdrawn (audit run 104). Section 287.
- C1350 (new, round 1427, replaces C1349 after F231): for circuits with P[C(X) = 1] <= 1 - beta and local false positives <= adv/4, a Razborov-size error on the canonical tree with probability >= c times the missed forced-overlap switches; mechanism: many candidate pairs inside K force inputs on in X. Section 288.
- C1351 (new, round 1428, refines C1350): per-k-set detectors with P[C(X) = 1] <= 1 - beta require all but O(log(1/beta)) edges of each counted V, and then the Razborov share is >= c(beta); open for circuits not of per-k-set form and for the second moment in R471. Section 289.
- C1352 (new, round 1429, refines C1351): for monotone circuits with P[C(X) = 1] <= 1 - beta and weakly overlapping certificate family (Delta_F = O(mu), possibly after removing dominated certificates), Razborov share >= c(beta); the overlap condition is the certificate-level form of C1329. Section 290.
- C1353 (new, round 1430, refines C1352): (a) advantage carried by exact K_k cores or a sparse subfamily of d-cores (proved under the extension hypothesis, R473); (b) Razborov share on the canonical tree >= c(beta) (proved for chain, balanced, drop3; open in general). Section 291.
- C1353 (b) (status, round 1431): proved for single-candidate trees with share >= 1 - 3p^2 - o(1) (R474). C1354 (new): with N candidate terms inside K, P[small] <= N^2 (3p^2 + o(1)); needed: null-side cost of N > 1 as in R471. Section 292.
- C1355 (new, round 1432, refines C1354): share loss from candidate-rich leaves <= sum_leaves E[C(N(K),2)] (1 + Delta/mu)/mu, n^(-Omega(1)) if E[C(N(K),2)] <= mu^(1-eps) and Delta/mu <= mu^(eps/2); with R474: share >= 1 - 3p^2 - n^(-Omega(1)). Open: X-side errors on the tree (F228) and clustered leaves. Section 293.
- C1356 (new, round 1433, refines C1355): E_K[sum over gates g of the E(K)-certificate T(K) of P[D_g(X) = 1]] <= 1/2 for approximated circuits of size n^(O(log n)) detecting with constant advantage; with R464, R474-R476 gives S >= n^(0.44 k - o(k)) at k = ln n (conditional also on R466, R473 hypotheses). Section 294.
- Item 85 closed (round 1434): conditional chain R477 gives S >= n^(c sqrt k) at k = ln n under H1-H6 (H3: local false positives; H4: exact cores, extensions; H5: C1355; H6: C1356); n^(0.44 k) needs a robust-sunflower bound (audit run 105). Section 295.
- C1357 (new, round 1435, refines C1356): E_K[sum q_g over T(K)] <= 1/2 + mixing-gate contribution; conjecture: mixing contribution <= 1/4 for detectors of size n^(O(log n)) with P[C(X) = 1] <= 1 - beta. Vertex-local case proved (R478). Section 296.
- C1358 (new, round 1436, refines C1357): for detectors of size n^(O(log n)) with P[C(X) = 1] <= 1 - beta, most certificates T(K) contain a vertex-local branch with union > L2, giving share >= 1 - 3p^2 - n^(-Omega(1)); violating circuits must mix at every level below L2. Section 297.
- C1359 (new, round 1437): for monotone detectors of size n^(O(log n)) with P[C(X) = 1] <= 1 - beta, cut gates can be chosen (sunflower families replaced by cores) with D = n^(o(k)); with R480 gives S >= n^(Omega(log n)) at k = ln n without approximation. This is the sunflower obstruction in its cleanest form. Section 298.
- C1360 (new, round 1438, refines C1359): ALWZ-type decomposition of each cut family into n^(o(k)) pieces with cores of size Omega(k) or spread petals with Delta/mu = n^(o(k)); gives S >= n^(Omega(k)); with cores Omega(sqrt k) gives n^(Omega(sqrt k)). Open: spread-to-Delta translation for clique families, number of pieces. Section 299.
- C1361 (new, round 1439, refines C1360): cut families admit R*-spread core decompositions (R* about n^(u/k)) with m = n^(o(min(c_min, k))) pieces; then S >= n^(Omega(min(c_min, k))). The spread-to-Delta translation is proved (R482); the piece count is the open quantitative sunflower question. Section 300.
- C1362 (new, round 1440, replaces C1361 after F233): multi-level anchors: either effective core sizes c_s at the cut grow to Omega(k) (S >= n^(Omega(k))) or combining anchored gates across levels costs n^(Omega(1)) per doubling (S >= n^(Omega(log k))). Section 301.
- C1363 (new, round 1441, replaces C1362 after F234): gates shared between sub-circuits of different anchors are mixing gates priced by R483; then the anchor recursion gives S >= n^(k/4 - o(k)). Open: shared subfunctions not of mixing type. Section 302.
- Status of C1356-C1363 (round 1442): for constant k these follow from Rossman's theorem (average-case monotone complexity of k-Clique is n^(k/4 + O(1))); open on this route only: uniformity in k (k up to ln n). Section 303; R485.
- Round 1443: uniformity in k also covered (Cavalar-Kumar-Rossman); the only route-B question with non-monotone reach is the slice version (fixed edge number), which by Rossman's notes would imply P != NP at n^(Omega(k)); proposed item 87: locate where the cut argument fails on the slice. Section 304; R486.
- C1364 (new, round 1444, item 87): under G(n,m) versus planted G(n,m), does a cut inequality priced by mixed certificates (clique piece F inside E(K), required non-edges N disjoint from E(K)), with per-gate cost N*_u (1-p)^(-|N|), give a super-polynomial bound for monotone slice circuits, or does the number of admissible N cancel the gain? Section 305; R487.
- Round 1445: C1364 partly answered by R488: mixed certificates with at most about n^2/k^2 non-edges change the planted/null ratio by at most a factor e; the overlap term D for gates with non-edge literals remains open. C1365 (new): on the slice, beating the cut bound requires gates whose prime implicants all have Omega(n^2/k^2) non-edges (global density conditions). Section 306.
- Round 1446: overlap part of C1364 answered by R489 (planted excess D unchanged up to 1 + o(1) for nu = o(n^2/k^2)). C1366 (new): bound the null Janson term Delta for mixed-certificate gate families of a slice circuit; shared non-edges contribute (1-p)^(-s). Section 307.
- Round 1447: C1366 reduced by R490 (common cores condition out exactly; sunflowers plus plucking) to C1367 (new): for polynomial-size families of non-edge sets of size Theta(n^2/k^2) with pairwise intersections s_ij, is sum P_X[g_i] P_X[g_j] (1-p)^(-s_ij) <= poly(S) beta^2 at total null mass beta? Section 308.
- Round 1448: C1367 answered by R491 (mixed Janson with Delta/(1-mu), slice transfer at O(n), Delta/mu <= S: null side costs only polynomial factors). C1368 (new, sharpens C1365): for slice circuits of size poly(n), is the largest planted/null ratio of gates read through global mixed implicants (Theta(n^2/k^2) non-edges, null mass >= beta/S) at most n^(o(k))? Yes would give a super-polynomial slice bound via R489 (iv). Section 309.
- Round 1449: C1368 is vacuous (R(g) <= S/beta); by R492 the per-gate excess of the triangle-threshold gate is n^(-3/2+o(1)), so additive cut bounds on the slice are capped at n^(3/2+o(1)) (F237). C1369 (new): which non-additive mechanism of the monotone proofs (approximation with plucking, item 85; quasi-sunflower merging in Rossman 2010/2014) can be stated for slice circuits, and at which step does a threshold gate (subgraph-count threshold) break it? Section 310.
- Round 1450: by R493 every increasing approximator errs by >= min(p,1-p) on NOT x_e, so the approximation method fails on slice circuits at the first threshold literal (F238). C1370 (new, narrows C1369): an approximator class closed under the slice construction (containing NOT x_e up to error o(1/S)), excluding cheap low-error subgraph-count thresholds (R492), for which the planted/null error accounting still gives a super-polynomial bound. Section 311.
- Round 1451: R494: low-degree / PTF classes contain the triangle threshold (cap R492) and compose only at constant depth; width-bounded mixed DNFs exclude it but fail at NOT gates; constructive classes make the argument natural (Razborov-Rudich). C1370 therefore requires a non-constructive or non-large property; no candidate is known in this project. Section 312; F239.
- Round 1452: R495: the planted slice sampler has stretch -log2 E_X[cl_k] > 0 at route B threshold, so the strong form of the target implies PRFs and no natural proof of it exists (parameters to be tracked). C1371 (new, proposed for item 88): magnification for the planted slice problem at k = Theta(log n): does a slightly super-linear lower bound (for distinguishing or a gap version) imply super-polynomial bounds via shrinking/embedding self-reductions, and does the locality barrier apply? Section 313.
- Round 1453: R496 corrects R495 (iii): the planted slice PRG has seed Theta(n^2) and at most quasi-polynomial security, so the self-referential natural-proofs barrier is void (F240); only the standard Razborov-Rudich barrier (assumed 2^(s^eps) PRFs) applies. C1371 refined: embedding/shrinking self-reductions leave the threshold (null E[cl_k] becomes large or the planted clique disappears), so a magnification statement must relate thresholds with different constants c in k = c ln n. Section 314.
- Round 1454: C1371 answered negatively for self-reductions (R497, F241). C1372 (new, item 88): for the planted slice at k = Theta(log n), p = e^(-2), is |E_Y[(-1)^P] - E_X[(-1)^P]| <= n^(-omega(1)) for every GF(2) polynomial P of degree polylog(n)? A yes answer gives super-polynomial AC0[parity] lower bounds for planted clique (Razborov-Smolensky). Section 315.
- Round 1455: C1372 is false as stated (R498: the clique-count parity has GF(2) degree C(k,2) and advantage about 1), so the degree route cannot give super-polynomial AC0[parity] bounds at k = Theta(log n) (F242). C1373 (new): planted slice with k = n^delta, 0 < delta < 1/2: does every GF(2) polynomial of degree <= n^(c delta) have advantage <= 1/10? Yes gives depth-h AC0[parity] bounds exp(n^(Omega(delta/h))). Section 316.
- Round 1456: C1373 supported by R499 (exact star biases polynomially small; degree-bit parities up to GF(2) degree 32 show no advantage at n = 300, k = 13); AC0 versions are known (Rossman STOC 2008; Chen-Flum MFCS 2016: planted clique of any size), AC0[parity] not found in the literature search. Section 317.
- Round 1457: R500: Fourier norms cannot bound GF(2) polynomials (F243); reverse Razborov-Smolensky needs k >= sqrt(n). C1374 (new, base case of C1373): at k = n^delta, is the advantage of every GF(2) quadratic form x^T A x + b.x on the planted slice at most n^(-Omega(1))? Section 318.
- Round 1458: R501: max_S |Delta(S)| <= n^(-(2-4delta)+o(1)) and every function of r linear forms has advantage <= 2^(r/2) n^(-(2-4delta)+o(1)), so C1374 holds for quadratic forms of rank < (2-4delta-eps) log2 n. C1375 (new): high-rank GF(2) quadratic forms on the planted model at k = n^delta: are E_X[(-1)^P] and E_Y[(-1)^P] both n^(-Omega(1)) (p-biased bias bound via induced matchings or restrictions)? Section 319.
- Round 1459: R502 proves |E_p[(-1)^P]| <= (1-2p^2)^t for t induced-matching witness pairs. C1376 (new): for every GF(2) quadratic form with alternating matrix of rank 2r and 0 <= p <= 1/2, |E_p[(-1)^P]| <= (1-2p^2)^r (tight for inner product; equals 2^(-r) at p = 1/2; verified exactly on 124 forms at N = 16). With C1376, C1375 reduces to a middle-rank gap between R501 and about 27 C ln n witness rank. Section 320.
- Round 1460: R503 reduces C1376 via the coupling x = y AND z to C1377 (new): for alternating A of rank 2r and a q-random subset S, E_S[2^(-rank(A_S)/2)] <= (1 - q^2/2)^r; equivalently a good pivot pair always exists (true in 112/112 random forms; a fixed pivot can fail, 3/411). Section 321.
- Round 1461: R504 proves C1377 (hence C1376) for alternating matrices with a complete no-fill pivot sequence (forests, complete graphs, inner products, disjoint unions) and verifies C1377 on all graphs with <= 6 vertices. C1378 (new): the non-NF case (first examples C4, C5): weighted pivot inequality or multi-pair pivots. Section 322.
- Round 1462: R505: f is monotone under principal submatrices; C1377 reduces to nonsingular matrices and is certified by an NF nonsingular principal submatrix of full rank (all graphs <= 5 vertices, 89% on 6, cycles, 3x3 grid, Petersen). C1379 (new): nonsingular alternating matrices without such a certificate (3x4 grid, some random 3-regular graphs), where exact ratios f/target are about 0.8. Section 323.
- Round 1463: R506: assuming C1377, every GF(2) quadratic form has planted/null advantage <= eps for n >= n_0(delta, eps) (about 2^126 at delta = 0.3, eps = 0.1), so the quadratic case of C1373 reduces to C1377 (C1379); C1377 holds for all orders <= 6. Degree >= 3 untouched. Section 324.
- Round 1464: R507: C1377 holds to second order in q for every alternating matrix (gap e - r >= 0, zero only for matchings). C1380 (new, item 89 (b)): bias bounds for GF(2) cubic forms under p-biased and planted measures at k = n^delta (first step beyond quadratics toward C1373). Section 325.
- Round 1465: R508: g(q) = log f(A,q)/(r log(1-q^2/2)) is non-increasing on (0,1] for all tested graphs, from e/r to g(1) = 1. C1381 (new): g non-increasing for every alternating GF(2) matrix; implies C1377 and C1376. Section 326.
- Round 1466: R509 proves C1377 for every matrix with a good perfect matching via the coupling rank(A_S)/2 >= Bin(r,q^2). C1382 (new): rank(A_S)/2 dominates Bin(r,q^2) stochastically for every alternating GF(2) matrix (true on all tested graphs, also without good matchings); implies C1377 and C1376. Section 327.
- Round 1467: R510 reduces C1382 to C1383 (new): every nonzero alternating GF(2) matrix has a pivot pair satisfying the distributional recursion (REC) for all q; verified on all graphs with 6 vertices (99% of pivots work), the 3x4 grid (17/17) and random G(10,0.4) graphs. Section 328.
- Round 1468: R511: (REC) holds for all q whenever an exact-weight injection from bad sets to surplus sets exists (true for the min-degree rule on all 6-vertex graphs). C1384 (new): such a pivot and injection exist for every nonzero alternating GF(2) matrix (implies C1383-C1376). Cubic step: biased van der Corput identity proved; it needs a quadratic bias bound for heterogeneous biases (uniform on supp h, p~ = p^2/(p^2+(1-p)^2) elsewhere). Section 329.
- Round 1469: R512 proves |E_p[(-1)^C]|^2 <= E_h[2^(-rank(M_h on supp h)/2)] for cubic GF(2) forms (unconditional) and a heterogeneous good-matching bound for quadratic forms. C1380 refined: compare this bound under X and Y (planted E(K)) for cubic forms on edge variables at k = n^delta, and decide whether low-rank derivative structure is the only way a cubic form can have constant advantage. Section 330.
- Round 1470: R513: adv(P) <= Act(P) <= |Mon(P)| 2^d (k/n)^2 in the coupled planted model, so constant advantage needs many monomials. C1385 (new): dichotomy at k = n^delta: sparse polynomials are killed by activation, dense ones by derivative ranks (R512) unless their derivative structure is concentrated, in which case the advantage should still be small. Section 331.
- Round 1471: R514: adv(P) = |E_X[(-1)^P G_P]|/2 with the planted response G_P; bounds via Delta_K P alone cannot beat P[flip] (F244). C1386 (new): at k = n^delta, |E_X[(-1)^P G_P]| <= eps for every degree-d GF(2) polynomial (sparse case by R513; dense case needs near-orthogonality of (-1)^P to its own response). Section 332.
- Round 1472: R515: local canonical injections fail at 7 vertices while greedy matchings succeed; C1387 (new, Hall form of C1384): for the min-degree pivot, every family of bad sets at level y has at least as many surplus slots among its one-vertex deletions at level y - 1. Section 333.
- Round 1473: R516: no Hall violation for the min-degree pivot on 2500 random 7-vertex graphs, 250 random 8-vertex graphs and structured graphs (arbitrary pivots fail in 11-20%). C1387 remains the open quadratic statement; C1386 the open general one. Section 334.
- Round 1474: after audit run 110, R497 (ii) is open unless distinguishers are uniform over the clique-size window (R517); F241 unaffected. Item 90 targets C1387 (Hall condition for the min-degree pivot) and C1386 for cubic polynomials. Section 335.
- Round 1475: R518 proves that bad sets are exactly those with span(a,b) meeting col(A_S0) only in 0; the degree-ratio form of Hall fails for some 7-vertex pivots, so C1387 needs a structured matching (slot-side characterization still missing). Section 336.
- Round 1476: R519 characterizes surplus (u surplus at T iff a outside col and b or a+b inside, or a, b inside with omega(a,b) = 1). Remaining for C1387: the level condition y(S0 - w) = y(S0) - 1 in the same language and a canonical injection. Section 337.
- Round 1477: R520: y(S0 - w) = y(S0) - 1 iff w is outside supp ker(A_(S0+u+v)); almost all such deletions are surplus slots (77 exceptions of 55653). Remaining for C1387: bound the in-degree of slots (bad sets T + w per slot T) by the same kernel description and handle the exceptions. Section 338.
- Round 1478: R521: exceptional deletions are bad-to-bad; slot in-degree <= 2 on all tested cases. C1388 (new): (a) in-degree <= 2, (b) no omega = 0 slots from bad sets, (c) no closed configurations of out-degree-1 bad sets on capacity-1 slots; together they imply C1387. Section 339.
- Round 1479: R522/F245: C1387 (min-degree pivot) and C1388 (a) are false (counterexamples on 9 and 8 vertices). C1384 (some pivot with an injection) and C1383 (some pivot with (REC)) remain open and hold on all tested graphs, including the counterexamples. The pivot must be chosen from the bad/slot structure, or the proof should target (REC) directly. Section 340.
- Round 1480: R523: bad sets contain a fill pair; the minimum-fill pivot was Hall-good on every tested graph including the F245 counterexamples. C1389 (new, replaces C1387): the minimum-fill pivot admits the exact-weight injection for every nonzero alternating GF(2) matrix. Section 341.
- Round 1481: R524/F246: C1389 is false (minimum-fill pivots fail Hall with deficiency up to 7), but (REC) holds for nearly all pivots on the failures. C1390 (new): for q <= 1/2, some pivot satisfies (REC) via a fractional transport from bad mass at level y to surplus mass at level y - 1 using multi-vertex deletions (weight gain ((1-q)/q)^(|W|-1)). Section 342.
- Round 1482: R525: adversarial search on 8-10 vertices finds no graph where every pivot fails (REC); audit run 111 verified C1377 on all 2097151 labelled 7-vertex graphs. C1383 (some pivot satisfies (REC)) is the key open quadratic statement; C1390 its fractional-transport form. Section 343.
- Round 1483: R526: 4 adv(P)^2 <= E_h |E_(mu_h)[(-1)^(D_h P) G G_h]| (exact identity before the absolute value). C1391 (new, cubic form of C1386): bound this at k = n^delta using Fourier concentration of G_P and high derivative rank of dense P. Seeded (REC) search from the F245/F246 graphs found no failure. Section 344.
- Round 1484: R527: averaging the recursion over pivots suffices for the induction, and the uniform average holds on every tested graph. C1392 (new, symmetric form of C1383): for every nonzero alternating A, q and j, the edge-average of q^2 P(X_(A/uv) >= j-1) + (1-q^2) P(X_(A/uv) >= j) is at most P(X_A >= j); target of item 91. Section 345.
- Round 1485: R528 writes C1392 as a weighted sum over subsets U of D_j(U); per-U and per-size versions fail (F247), so a proof must compensate across sizes (pairing U with U + w, or a q-generating-function identity). Section 346.
- Round 1486: R529: the averaged recursion has a q-free certificate; C1393 (new): for every alternating GF(2) matrix, j >= 1 and m >= 0, sum over |U| = m+1 of A_j(U) plus sum over |U| = m+2 of B_j(U) is nonnegative (rank-indicator counts over edge-rooted subsets); true on all graphs with <= 6 vertices and random 7-9-vertex graphs; implies C1376. Section 347.
- Round 1487: R530: C1393 holds on all labelled graphs with <= 7 vertices (2097151 at N = 7, minimum coefficient 0), so C1376 is proved for interaction matrices of order <= 7. C1393 in general remains open. Section 348.
- Round 1488: R531 proves c_(j,m) = P1 + P2 - N_bad. C1394 (new): N_bad <= P1, i.e. 4-drop edge deletions (|U| = m+2, r(U) = 2j+2, r(U - e) = 2j-2) are at most the rank-stable one-vertex extensions across an edge (|Z| = m, r(Z) = r(Z + w) = 2j); true for all graphs with <= 6 vertices. Section 349.
- Round 1489: R532: a local matching from 4-drop configurations to rank-stable extensions inside U exists on all graphs with <= 6 vertices (F248: keeping the edge uv fails). C1395 (new): Hall for this local bipartite graph in general (implies C1394 and the quadratic chain). Audit run 112: C1388 (b) proved by the auditor; R523 (ii) used one-sided fill. Section 350.
- Round 1490: R533: C1396 (per-U bounds b(U) <= 2, I(U) >= 2b(U)+2, gluing load <= 1) would prove C1395 and hence C1376 for all orders. Open: N = 7 load, symplectic proof of b(U) <= 2.
- Round 1491: R534: C1395 now holds for all orders <= 7. Open: revised C1396 (I(U) >= 3 b(U), load <= 1) for N >= 8; a non-uniform weighting guided by DROP-OMEGA, since the uniform load is exactly 1 at N = 7.
- Round 1492: R535: C1395 and C1396 are false at N = 8; open target is C1394 with non-local images Z = U - x - y + t; also open: proof of I(U) >= 3 b(U).
- Round 1493: R536: C1397 (extended Hall with one outside vertex) for all graphs; first target j = 1, a statement about independent sets W, edges uv and complete multipartite graphs (J1-FORM); exhaustive N = 8 still open.
- Round 1494: R537: C1394 at j = 1 needs an injection for configurations with |N_W(u)| = 1 (classes (1,1,0), (1,2,1)) into bipartite or tripartite P1 images; item 92.
- Round 1495: R538: C1376 now proved for order <= 8. Open: C1398 (N_bad(1, m) <= P1_star(1, m)), an injection using leaf, second-centre and triangle images; C1394 for j >= 2.
- Round 1496: R539: C1376 proved for order <= 9. Open: C1399 (one-swap Hall at j = 1) in general, its analogue for j >= 2, and a structural proof.
- Round 1497: R540: C1400 (one-swap Hall for all j) is the single remaining combinatorial statement behind C1376; open: a Hall proof, starting from j = 1 with J1-FORM and the two-candidate lemma.
- Round 1498: R541: C1394, C1400, C1393 and the uniform C1392 are false (girth-5 graphs). Open: C1377 via a non-uniform pivot distribution (R527), e.g. edge weights decreasing in (d_u - 1)(d_v - 1); test on girth-5 graphs first.
- Round 1499: R542: the one-step pivot recursion fails for every pivot distribution on girth-5 graphs with 19 and 20 vertices. Open: a two-step recursion or a direct comparison with Bin(r, q^2) to prove C1382.
- Round 1500: R543: C1401 (two-step pivot recursion) would prove C1382; open: whether two steps suffice for dense girth-5 graphs (EXPAND coefficient |E| - 2 - |E(C)|), exact-arithmetic confirmation, and N <= 7 exhaustive test.
- Round 1501: R544: C1382, C1377, C1376 proved for all alternating matrices (pending audit). C1387 and C1392 to C1401 are superseded. Open on this line: the cubic case (C1391, C1386) and the assembly of the quadratic case of C1373 with R501 and R506.
- Round 1502: R545: quadratic case of C1373 assembled (pending audit of R501, R503, R506, R544). Open: C1402 (cubic domination by Bin(nu, s^3)) and the planted side for cubics (R513, R514 activation).
- Round 1503: R546: C1403 (cubic plus arbitrary quadratic, domination by Bin(nu, s^3) for s <= 1/2) would carry a monomial-pivot induction; the on-D branch is open.
- Round 1504: R547: C1403 reduces to C1404 (on-D branch, distributional); item 93 targets C1404 and then the planted side for cubics.
- Round 1505: R548: the cubic null-bias chain now rests on C1405 (shifted domination at a good pivot); a pivot selection rule is open.
- Round 1506: R549: C1405 is too strong (F265); open: C1404 itself, in particular for j >= 2.
- Round 1507: R550: C1404 is false; C1403 needs an argument that uses the off-D surplus, e.g. the deletion injection C1406 (j = 1) and its analogue for j >= 2; the planted side needs a quadratic-versus-sparse correlation bound.
- Round 1508: R551: C1406 needs a collision-free choice of the deleted vertex; open also the rank (general j) analogue of the Deletion Lemma.
- Round 1509: R552: j = 1, nu = 1 case proved; open: the product bound (1 - s^3)^nu at j = 1 (charging the pattern-m zero sets needs C_a to vanish on T - m, Section 372.3) and the general j.
- Round 1510: R553: the j = 1 product bound is the pure fibre statement C1407; open: exhaustive nu = 2 check over the constants and a proof using the affine structure.
- Round 1511: R554: C1407 proved computationally for nu <= 2; open: general nu (a charging that moves S, or tensorization), and the general-j case.
- Round 1512: R555: C1402, C1403 are false at j = 2 (F271). Live target: C1409, E_T[2^(-X_T)] <= (1 - s^3/2)^nu for s <= 1/2; exhaustive nu = 2 check of C1409 and a proof are open.
- Round 1513: R556: C1409 holds for nu <= 2; open: general nu via a charging argument that uses off-D surplus (common obstacle of F266, F270, F272).
- Round 1514: R557: C1409 exact for nu <= 2. Item 94: general nu, planted side for cubics, cubic case of C1373 for bounded nu.
- Round 1515: R558: planted cubic advantage reduced to rank(D_h P) >> J_* for most h; open: cubics with low-rank derivatives (structure theorem) and quantitative tests at n >= 30.
- Round 1516: R559: open C1410 (biased structure: low-rank derivatives for many h imply P = sum L_i Q_i + quadratic) and a proof that rank(D_h t) = N - O(n) for triangle parity.
- Round 1517: R560: C1411 (bounded deficiency of the Kronecker sum of two independent random symmetric F2-matrices with zero diagonal, edge density s) would make TRI-PLANT unconditional.
- Round 1518: R561: elementary bounds give only n log n; TRI-PLANT needs C1411 (or rank(D_h t) >= n^(1 + delta + eps)); C1412 is the single-matrix input.
- Round 1519: R562: triangle parity done unconditionally (pending audit). Open: extend VDC2 + SUBSPACE to all cubics (need rank of M_h[supp h, free] large, i.e. a structure statement replacing C1410), and sharpen the star bound.
- Round 1520: R563: the planted side for all cubics reduces to the support rank sigma_h(P); open: C1413 (low support rank implies sum of L_i Q_i) and the decomposition step for P = low-rank part + high-support-rank part.
- Round 1521: R564: cubic case of C1373 <- C1413 (decomposition into a bounded low-rank part plus a part of large support rank). C1409 (nu-form) is superseded by CUBIC-BIAS (sigma-form) for the purposes of C1373.
- Round 1522: R565: open C1414 (every cubic = bounded low-rank part + part with a large induced family), and a version with more general witnesses (stars, Kronecker blocks) for dense cubics.
- Round 1523: R566: open C1415 (no large multi-star implies bounded low-rank part plus a part with a multi-star), with a cleanness notion adapted to dense cubics.
- Round 1524: R567: generic cubics have linear support rank. Item 95: C1415, degree-d extension of R564, audit-ready write-ups.
- Round 1525: R568: degree-d bias via rank of the (d-2)-fold derivative on U; open: planted version and structure for degree d <= log N; C1373 at degree n^(c delta) needs a mechanism beyond iterated squaring (F275).
- Round 1526: R569: degree-d planted bound proved; open: a rows-in-U version of DEG-D-BIAS (R564-style) to avoid the 0.3^d loss, and the degree-d structure statement.
- Round 1527: R570: write-up of the degree-2/3 chain; open items unchanged (C1415; C1373 at degree n^(c delta); F275 limits iterated vdC to degree about log n).
- Round 1528: R571/F277: projective STS cubics have no clean star of size 2 but sigma_h = |supp h| - 1 (odd case proved), so C1415 must allow witnesses other than multi-stars. New C1416 (even case of STS-SIGMA: sigma_h >= |supp h| - O(1) with probability 1 - o(1)); proposed replacement of C1415 by a translate-rank witness (Section 393.5).
- Round 1529: R572: STS cubics have |bias|^2 <= exp(-N^(0.773 - o(1))) unconditionally (planted too for C(k,2) <= N^0.76); C1416 (exponential rate exp(-0.0055 N)) open, and the first-moment route fails (F278). COSET-BLOCK suggests C1415 witnesses of group-algebra type: an invertible translate block on some coset.
- Round 1530: R573: the cubic case of C1373 reduces to C1417 (for every c, eta there is R such that every cubic P with r3(P) > R has P(r3(P_(S)) <= c) <= eta and E_K P(r3(P_(K,S)) <= c) <= eta, S q-random, P_(K,S) = P with E(K) set to 1, coordinates outside S cup E(K) set to 0). Middle regime R < r3(P) <= 2 C(k,2) + c is where the planted part of C1417 is nontrivial, since r3(P_K) >= r3(P) - 2 C(k,2) only.
- Round 1531: R574: null and planted bias of any polynomial bounded by the sparse principal-block rank functional rho_d(P) = E 2^(-rank M[S,S]/2); C1418 (sparse inverse statement): rho_3(P) >= eta (null or planted) implies r3(P) <= c(eta), which with LOW-R3 gives the cubic case of C1373 and replaces C1417. The null half of C1417 itself is not proved (F279).
- Round 1532: R575: triangle parity advantage exp(-Omega((n - k)^2)) for every k; the bipartite block plus conditioning argument should extend to any cubic with a bipartite three-part structure (C1419: cubics whose monomials contain a large product configuration A x B1 x B2 with iid-like coefficients). 4-clique parity under SPARSE-VDC (degree 6) not yet computed.
- Round 1533: R576: numerically SPARSE-VDC handles the 4-clique parity (rank M[S, S] close to |S| for n >= 90), unlike the principal block on the direction supports (F276). C1420: for every fixed s, E 2^(-rank M[S,S]/2) <= exp(-c_s n^2) for the s-clique parity; rigorous block methods fail for s >= 4 (F281). Growing s is blocked by the factor 2^(C(s,2) - 2) in the exponent (F275), so s <= (2 log2 n)^(1/2) at most.
- Round 1534: item 95 closed. Open on this line: C1418 (sparse inverse statement for cubics), C1419 (product-configuration witness), C1420 (s-clique parity, s >= 4), C1416 (STS exponential rate), and the degree barrier F275 for C1373 at degree n^(c delta). Item 96 targets C1420 (s = 4), C1418, C1419.
- Round 1535: R578: the 4-clique parity now has a rigorous exp(-Omega(n)) bound. C1420 (exp(-c n^2)) remains open; a free-variable graph Y of girth >= 5 with about n^(3/2) edges keeps the conditioned polynomial cubic (every 4 vertices span at most 3 edges of Y) and is the candidate route to exp(-c n^(3/2)) (C1421).
- Round 1536: R579 proves C1421 in the form adv(4-clique parity) <= exp(-c (n - k)^(3/2)) (projective-plane free graph). C1420 (exponent 2) needs free variables that are not C4-free, i.e. a way to handle the degree-4 terms of 4-cycles (F283); C1422: allow C4s in the free graph and absorb the quartic terms by a second conditioning or a degree-4 SPARSE-VDC step with block structure.
- Round 1537: R580: star conditioning reduces the van der Corput depth for s-clique parity from C(s,2) - 2 to s - 3, so the clique family is handled up to degree Theta((log n)^2) given C1423 (G(w, p) has at least w/(2j) vertex-disjoint K_j with failure probability exp(-w^(1 - o(1))) for j <= (1 - eps) log_(1/p) w). C1424: for general polynomials of degree d, a conditioning step that lowers the effective van der Corput depth from d - 2 to O(log d) or O(d^(1/2)) (the clique case achieves depth about (2d)^(1/2)).
- Round 1538: R581: C1423 proved; the s-clique parity has vanishing planted advantage for s <= (1 - eps) ln n/2.693, i.e. degree Theta((log n)^2). C1425: for a fixed pattern H with a vertex v of degree Delta, the H-count parity has adv <= exp(-c_H n) with van der Corput depth Delta - 2 (proved when N_H(v) is a clique, by the mask argument; general H via ROW-ESCAPE needs a span condition). C1424 stays open for general polynomials (F285).
- Round 1539: R582 proves C1425 for patterns with two dominating vertices. Open: C1425 for general H (cancellation between direction blocks when the a-monomial does not determine the block), and the question whether any reduction from general degree-d polynomials to pattern parities exists (F286 rules out plain symmetrization).
- Round 1540: R583: C1419 made precise as a clean matrix-multiplication witness and proved to give exp(-Omega(w^2)); F287 shows such witnesses are rare (random cubics lack them), so C1419 is closed as a characterization. C1426 (mixed certificates): for every eps there are c, R such that every cubic either has r3 <= R or has a block witness (BLOCK-BIAS, R573) or an MM witness, of size giving bias <= eps in the null and planted models. C1418 is equivalent in spirit; no proof.
- Round 1541: R584: the planted sparse functional is at most E_K 2^(L_K/2) times the null one; this is far too lossy (observed ratio <= 2). C1427: for cubics in the edge variables and k = n^delta (delta < 1/2), E_K E 2^(-rank M_h[S - E(K), S - E(K)]/2) <= C (E 2^(-rank M_h[S,S]/2))^c + o(1). With SPARSE-VDC, C1427 reduces the cubic case of C1373 to the null-side structure statement C1418.
- Round 1542: R585 reduces the planted half of the cubic case to the null statement E_K Phi(D_K) <= exp(-omega(k^2)) (directions avoiding a random clique). C1428: every cubic in the edge variables either has bounded r3 or satisfies E_K Phi(D_K) <= exp(-omega(k^2)) for k = n^delta, delta < 1/2; with LOW-R3, SPARSE-VDC and R585 this gives the cubic case of C1373. The remaining regime is cubics of high r3 whose null functional is only exp(-O(k^2)) (sparse rank O(k^2) = O(n^(2 delta))).
- Round 1543: R586 reduces the null side to Psi(P) = E (1 - q1^2/2)^(rank M_h[T,T]/2) (dense rows and columns, directions of density p/2). C1429 (biased-direction U^3 inverse): for every eta there is c such that a cubic with E_h 2^(-rank M_h[T,T]) >= eta for directions of a fixed bias rho in (0, 1/2) has r3 <= c(eta, rho). With XOR-AMPLIFY, LOW-R3, R585 and R586, C1429 would give the cubic case of C1373 (null side directly, planted side through directions avoiding E(K)). The uniform-direction case (rho = 1/2, T = all) is the U^3 inverse theorem over F2.
- Round 1544: item 96 closed. The cubic case of C1373 reduces (null side through SPLIT-PIVOT and XOR-AMPLIFY, planted side through AVG-DELETION) to C1429, a biased-direction U^3 inverse statement. Open: C1429, C1420/C1422 (4-clique exponent 2), C1425 (general patterns), and the degree barrier F275/F285 for general polynomials of degree n^(c delta). Item 97 targets C1429, planted SPLIT-PIVOT, C1422.
- Round 1545: R588: C1429 holds when directions and rows range over all coordinates (BIAS-COMPARE + U^3 inverse + Kaufman-Lovett). The SPLIT-PIVOT chain produces the partitioned version (directions in a random set S1 of density p, rows in its complement), whose uniform form is the partial U^3 norm ||(-1)^P||_(U(S1,T,T))^8 = bias of the polarized cubic Q_(S1,T). C1430 (partial U^3 inverse / structure transfer): if this bias is >= eta for a set of S1 of probability >= eta, then r3(P) <= c(eta). C1430 implies C1429 in the needed form and hence (with LOW-R3, SPLIT-PIVOT, AVG-DELETION) the cubic case of C1373.
- Round 1546: R589: the null side of the cubic case reduces directly (COUPLING-D + Kaufman-Lovett) to the null half of C1417: if r3(P_S) <= c for a set of q-random S of probability >= eta, then r3(P) <= C(c, eta). C1430 is superseded. Restriction is monotone (r3(P_S) <= r3(P)), but restrictions to unions of sets are not controlled by the parts (monomials spread over several parts), which is the obstacle (F290).
- Round 1547: R590 proves the null half of C1417 for pivot sums sum x_(a_i) Q_i with a rank-independent family Q_i (restricted r3 >= min(qR/2, q^2 r/2) - 2). C1431: every cubic with r3(P) > R admits, after a random partition of the coordinates into pivots A (density alpha) and the rest, a pivot part sum_(a in A) x_a Q_a whose family has m >= c alpha R pivots and all nonzero combinations of rank >= c R, while the monomials with two or more coordinates in A contribute little; C1431 would give the null half of C1417 in general.
- Round 1548: R591 removes the remainder problem of C1431 (condition on the pivots that meet multi-pivot monomials; pure-Y cubic terms are harmless). C1431 is replaced by C1432 (subspace-averaged rank): if r3(P) > R then, for a random pivot set A of density alpha and q-random S, with probability bounded below, every subspace V of the surviving pivot space of dimension t satisfies E_(c in V) 2^(-rank M_c[Y cap S, Y cap S]/2) <= 2^(-gamma t) + 2^(-gamma R), and at least gamma alpha q R pivots survive. C1432 implies the null half of C1417 via R591.
- Round 1549: R592 bypasses r3 for the null side: |bias_p P| <= E E_c (1 - q^2/2)^(rank M_c[Y,Y]/2) over uniform combinations c of surviving pivot slices. C1433 (rank-weight structure): every cubic either has r3 <= R or has a pivot set A with |A2| >= c N/(max degree) and E_(c in F2^(A2)) (1 - q^2/2)^(rank M_c[Y,Y]/2) <= exp(-c |A2|); C1433 implies the cubic case of C1373 (planted loss (1 - q^2/2)^(-C(k,2)), harmless when |A2| >> k^2). C1432 is superseded (no maximum over subspaces is needed when q1 = 0).
- Round 1550: R593 reduces C1433 for a single pivot set to C1434: every linear space of alternating matrices over F2 whose members all have rank <= r0 contains a subspace of codimension f(r0) that is a compression space (common subspace U of codimension <= g(r0) on which all members vanish). C1435: if the pivot parts for a family of pivot sets covering most coordinates all have bounded r3, then P is close to a bounded-r3 cubic plus a part handled by LOCAL. Classical structure theorems for bounded-rank matrix spaces exist over large fields; their F2 alternating form is not verified here.
- Round 1551: R594: a biased cubic has low-r3 tripartite pivot parts for every split (A, Y1, Y2) (on a positive fraction of restrictions); C1434 is no longer needed. C1435 (gluing, precise form): if for every pivot set A of density alpha the tripartite part of P (one coordinate in each of A2, Y1, Y2) has r3 <= c with probability >= eta over the restriction S cap A, then r3(P) <= C(c, eta, alpha) up to a part supported on o(N/k^2) coordinates. C1435 with R594, PIVOT-BIAS, LOCAL and LOW-R3 gives the cubic case of C1373.
- Round 1552: R595: a biased cubic has bounded-r3 random rainbow sub-cubics (monomials kept according to a random colouring and a random restriction of the pivot class). C1436 (sub-cubic rank inheritance, the precise form of C1435): if P has r3(P) > R, then the random sub-cubic P_(chi, S) (rainbow monomials whose pivot coordinate lies in a q-random set) has r3 > c with probability >= 1 - eta(R), eta(R) -> 0. C1436 is a random-selection analogue of the null half of C1417 (which concerns restrictions to all three coordinates), and both are open.
- Round 1553: R596: fixing to 0 versus fixing at random makes no difference for U^3 norms of cubic restrictions; biased and uniform direction functionals are equivalent up to powers (BIAS-COMPARE and INVERSE-COMPARE). The inheritance problem becomes C1437: E_(S1) Lambda_(1/2)(S1, S1^c) <= f(||(-1)^P||_(U^3)^8) with f(x) -> 0 as x -> 0, for a q1-random S1 (partial U^3 along a random split versus the full U^3). C1437 is false without the averaging over S1 (all monomials inside T) and is the pivot form of the same inheritance core as C1417 and C1436.
- Round 1554: item 97 closed. The cubic case of C1373 is reduced to one inheritance core (high r3, or small U^3 norm, is inherited by random restrictions, random sub-cubics and random splits), stated as the null half of C1417, C1436 and C1437; it is proved for pivot sums (R590) and rank-weight cubics (R592). Item 98 targets a larger class, a counterexample search, and C1420/C1422.
- Round 1555: R598 settles the cubic case of C1373 (unconditionally, pending audit) for all polynomials of degree <= 3 whose cubic part has maximum coordinate degree <= n^(1/2 - delta - eps), via 3-separated pivots and LOCAL-QUAD; no r3 or inheritance statement is needed. Remaining cubic case: coordinates of degree larger than n^(1/2 - delta) (dense cubics such as triangle parity, already done separately, and STS-like or random dense cubics, for which only CUBIC-BIAS / SPARSE-VDC numerics exist). The inheritance core is now needed only for dense cubics.
- Round 1556: R599 raises the threshold of R598 to primal degree Delta <= n^(2 - 4 delta - eps): the cubic case of C1373 now holds for all such polynomials (for delta < 1/4 this exceeds the degree n of triangle parity). Remaining cubic case: cubics with coordinates of degree above n^(2 - 4 delta), i.e. very dense cubics (random dense cubics, 3-star and 3-matching counts), where each coordinate lies in a positive fraction of all possible monomials.
- Round 1557: R600: every cubic with an induced matching of size t >> k^2 in its monomial hypergraph has vanishing planted advantage, and all 3-edge subgraph parities are settled (very dense ones through F2 identities that reduce them to P_4 plus low-r3 terms). Remaining very dense cubics: those with no large induced matching, no low-degree structure and not reducible by symmetric-function identities (random dense cubics have induced matchings only of size O(log N), F297).
- Round 1558: R601 settles random cubics of every density rho >= N^(-1+eps) (with high probability over the cubic). C1438 (deterministic cubic gap): characterize the cubics P in the edge variables with primal degree > n^(2 - 4 delta), induced matching number O(k^2), r3(P) unbounded, and no F2 identity reducing them to settled ones; for every such P is adv(P) -> 0? No explicit member is known; algebraic constructions (STS-like) have induced matchings of size about N^(1/2) numerically, which is enough for delta < 1/2 if that growth holds.
- Round 1559: R602: the convolution cubic over F2^r (a dense, high slice-rank cubic) has induced matchings of size (2^r)^0.646 and is settled by INDUCED-MATCHING; join constructions reduce to LOW-R3/DECOMP plus sparse parts. The search for exceptional cubics (C1438) found none: every tested dense algebraic cubic has a polynomially large induced matching. C1439: every cubic with r3(P) > R has an induced matching of size f(R) -> infinity polynomially in R (this would make INDUCED-MATCHING + LOW-R3 a complete answer for the cubic case of C1373 when k^2 << f).
- Round 1560: C1439 is false as stated (F300): random cubics have high rank and nu_ind = O(sqrt(log N)), so induced matchings cannot carry the high-rank case alone. Replacement C1440 (three-way split): for delta < 1/2 and every cubic P on N = n^(1+o(1)) coordinates, after removing a part of r3 <= n^(o(1)) (LOW-R3), either nu_ind >= k^(2+eps) (INDUCED-MATCHING) or the SPARSE-VDC quantity E_S 2^(-rank M[S,S]/2) is <= exp(-k^(1+eps)) (as for random cubics, R601). Weak form proved: R603 gives nu_ind >= (5/18) sqrt(m / D_2) - 1/3 from any matching of size m, so cubics with a matching of size m >= D_2 k^(4+eps) fall in the second branch.
- Round 1561: R604 gives two sufficient conditions for branch II of C1440, both intrinsic to the links Q_g = d_g P: private pairs (contains INDUCED-MATCHING) and rank-metric spans (RANK-SPAN). C1441 (intrinsic form of C1440): for delta < 1/2, every cubic with r3 > n^(o(1)) has, for a q-random S with probability 1 - exp(-k^(1+eps)), disjoint U, W in S whose link matrices Q_g[U,U] (g in W) span a space of dimension >= k^(1+eps) with minimum nonzero rank >= k^(1+eps), or s >= k^(1+eps) private pairs. Random cubics satisfy the rank-metric branch (random alternating spans); C1441 implies the cubic case of C1373.
- Round 1562: R605 reduces C1420 for s = 4 to C1442: for independent p-random matrices G_L, G_R, q-random S and uniform h1, h2 in S, the (A x C) x (B x D) flattening of G_L[a,b] G_R[c,d] (U[a,d] V[b,c] + V[a,d] U[b,c]) has rank >= c m^2 with probability >= 1 - exp(-c m^2). Data at p = q = 1/2 suggest rank = (live rows) - O(m). The quartic terms of 4-cycles (F283, the obstacle behind C1422) are now the main term rather than a nuisance. C1442 is a pure random-matrix statement; the entries are not independent (each h-bit is shared by about m entries in a row), so RANDOM-RANK does not apply directly.
- Round 1563: R606 proves the tail half of C1442 at linear rank: P(rank F < c m) <= exp(-c m^2). The gap is from rank c m to rank c m^2: single diagonal blocks give rank O(m), and stacking blocks needs vanishing off-diagonal blocks, which in the random bipartite graph G_R means an induced matching, of size only O(log m) (F303). C1442 needs a genuinely global rank argument, e.g. conditioning on G_L, G_R, V and counting the U for which F has rank < c m^2 (F is linear in U).
- Round 1564: R607 gives rank F >= c m^2 except with probability exp(-c m), so C1442 now splits into a proved level statement (R607) and a proved tail statement at linear rank (R606); what is missing is their combination. C1443 (block non-degeneracy): in the matching-pivot of R607, P(min(rank Y_j, rank(Y_j + W_j)) < c m | past) <= exp(-c m). C1443 implies C1442 and hence C1420 for s = 4. Item 98 closed; open: C1440/C1441, C1442/C1443, C1438, planted versions of R603-R607, degree barrier F275/F285.
- Round 1565: C1443 is false as stated (F305). C1444 (replacement): along a live matching (a_j, d_j) of size >= m/2 chosen from the A x D bits, conditionally on the past, min(rank S_j, rank(S_j + W_j)) >= c m except with probability exp(-c m), the randomness coming from the masks of block j (S-bits on a_j x C and B x d_j, G_R[., d_j], G_L[a_j, .]), which are fresh along a matching, rather than from the shared B x C bits, which run out after O((pq)^(-2)) pivots. C1444 implies C1442 and C1420 for s = 4.
- Round 1566: R609 gives the first deterministic cubic proved to lie in branch II (rank-metric) of C1440/C1441: the overcomplete trace cubic Tr(XYZ) with X = sum_(i<L) x_i alpha^i, L of order r^2. C1445: the same conclusion for every cubic of the form Tr(A(x) B(y) C(z)) with linear maps A, B, C: F2^L -> F_(2^r) whose coordinate images are q-robustly spanning (every nonzero functional is nonzero on >= c L/r images), and with L = O(r) instead of r^2 (F306).
- Round 1567: C1445 is proved (R610): code cubics Tr(A(x) A(y) A(z)) with A given by a good code have |bias_p| <= exp(-c N), null and planted (delta < 1/2). C1446: the conclusion depends only on the link span being a rank-metric code (all nonzero elements of rank >= c|U| on every q-random U, with high probability); characterize the cubics with this robust property beyond field multiplication, e.g. trilinear forms T(x,y,z) = Tr(A(x) M(B(y)) C(z)) or bilinear-code constructions, and decide whether robustness is implied by high analytic rank alone (it is not in general: F307).
- Round 1568: R611 shows that, given everything except the A x D bits of U, the row blocks of the CYCLE-FLAT matrix are independent and at least m/4 of them have rank >= c m except with probability exp(-c m^2). C1447 (dispersion): for independent row blocks R_a of this form, rank F >= c sum_a rank R_a except with probability exp(-c m^2). C1447 implies C1442, hence C1420 for s = 4. Data at m <= 6 show dispersion losses of only 0.2-3.1. A natural route to C1447: reveal the blocks one at a time and show P(dim(rowspace R_a cap Pi) > (1 - c) rank R_a) <= 2^(-c m) for every fixed subspace Pi of dimension <= c m^2, using the m independent bits U[a, .] and the disjoint column blocks.
- Round 1569: R612 replaces the dispersion statement C1447 by a cleaner target. C1448: with x, y uniform (x_(a,c), y_(d,b) bits) and G_L, G_R, S typical, the expected number of nonzero Lambda in F2^(S_AD) with p_bc^T Lambda q_bc = 0 for every bc in S (p_bc[a] = G_L[a,b] x_(a,c) [ac in S], q_bc[d] = y_(d,b) [bd in S] G_R[c,d]) is at most 2^((1-c)|S_AD|). It is a per-Lambda anti-concentration statement for the q|B x C| bilinear conditions, summed with the multiplicity of each Lambda type; structured Lambda (few nonzero rows or columns) have weaker individual bounds but are few (F309). C1448 implies C1442 and C1420 (s = 4).
- Round 1570: R613 factorizes the per-Lambda probability of the dual count over columns: P(Lambda) = E_y phi_Lambda(y)^m, so C1448 reduces to C1449, a statement about one column: for typical Lambda and y, the span of the qm vectors v_bc = s_.c o G_L[., b] o (Lambda D_bc y_(., b)) (b in B, bc in S) has dimension >= gamma m except with probability 2^(-gamma m) over the column masks. Data show -log2(phi)/m growing with m for dense Lambda (0.19 at m = 10, p = q = 1/2; 0.59 at p = 0.7, q = 0.8). The column masks enter as fresh randomness (G_R[c,.], S-bits in column c), which is the structure that the earlier pivot arguments lacked (F304, F305).
- Round 1571: R614 reduces C1449 to C1450, a density statement about one masked matrix family: among the 2^m sums sum_(d in w) G_L o (lambda_d kappa_d^T) restricted to random R x C1, only a fraction 2^(-gamma m) max(p,1-p)^(-m) may have rank < 2 gamma m. Data at p = 0.7, q = 0.8 show this fraction decaying exponentially. The chain is now C1450 -> C1449 -> C1448 -> C1442 -> C1420 (s = 4). Note the recurring theme: each step reduces to a rank-metric density statement (RANK-SPAN, R604; CODE-CUBIC, R610; HYPERCUBE, R614).
- Round 1572: R615: all statements of the CYCLE-FLAT chain are now planted-robust (the planted matrix contains the null matrix of size m - k as an exact submatrix), so the planted 4-clique parity at exponent n^2 rests on the same null statement C1450. The planted INDUCED-MATCHING / PRIVATE-PAIR losses are C(k,2), harmless whenever the relevant counts exceed k^(2+eps).
- Round 1573: at the planted parameters (p = e^-2) the HYPERCUBE route needs the low-rank density of combinations to be <= 2^(-0.791 m), far below what the data at m <= 40 show, although the density decays (F313). C1451 (replacing C1450 as the target of the chain): for p-biased u = G_R[c, .], P(rank N_u[R, C1] < gamma m) <= 2^(-gamma m) for typical Lambda, K, G_L and with probability 1 - 2^(-gamma m) over (R, C1); this is C1449 itself for the single column, stated without passing through the uniform-w density, and it should be attacked with a p-biased Littlewood-Offord / sequential-pivot argument (the sparse vector u selects few rank-one terms, each a large random submatrix of G_L).
- Round 1574: R617 shows the one-column rank at the planted parameters growing nearly additively in the number of selected terms and concentrating (5% quantile 29 against mean 32.7 at m = 150), as C1451 predicts; F314 records why the naive p-biased pivot does not prove it. Item 99 closed. Main open targets for item 100: C1451 plus the exceptional Lambda count (F309) to finish C1442 and C1420 (s = 4); C1440/C1441 for general cubics; C1446.
- Round 1575: R618 removes G_L from the problem: the randomness of G_L gives exp(-c m^2) rank concentration for every good pattern, so C1451 reduces to C1452, a statement about the 0/1 pattern Q_u = Lambda D_u K restricted to R x C1 (at least c m rows of weight >= c m, except with probability 2^(-gamma m) over u, R, C1), required for Lambda outside 2^((1-c)|S_AD|) exceptions and y outside probability 2^(-gamma m^2). The remaining difficulty is concentration in the outer variables (F315).
- Round 1576: R619 closes the chain C1452 -> C1420 (s = 4) for every fixed edge density p in (0.293, 1/2]: |bias_p(4-clique parity)| <= exp(-c n^2), null and planted, pending audit of R605-R619. This answers C1420 for s = 4 in that range. Open: p <= 0.293, in particular the planted value p = e^-2 (F316), where the union over echelon tuples costs |u1| ~ p m bits per light vector but each light vector saves only delta |C1| ~ 2 p m log2(1/(1-p)) bits; C1453: C1452 for all fixed p in (0, 1/2] (needs a sharper count of light subspaces, e.g. using that light vectors must also be light on many columns simultaneously, or a second-moment bound replacing the union over coefficient tuples).
- Round 1577: C1453 is proved by R620 (BILINEAR-LIGHT), so the chain R605, R612-R615, R618-R620 gives C1420 for s = 4: |bias_p(4-clique parity)| <= exp(-c(p) n^2) for every fixed p in (0, 1/2], null and planted with k <= n/8, pending audit. This removes the obstacle F283/C1422 (quartic 4-cycle terms) for s = 4. Next: C1420 for s >= 5 (the s-clique parity with free cross edges gives degree up to C(s,2)-type terms; the CYCLE-FLAT method needs a higher-order flattening, C1454), and C1440/C1441 for general cubics.
- Round 1578: the end-to-end exponent -log2 E 2^(-rank F/2) / m^2 of the 4-clique CYCLE-FLAT matrix grows to 0.23 at m = 24 (R621). For s = 5, FIVE-FLAT identifies the flattening: F5[(a,c),(b,d)] = G_L[a,b] G_R[c,d] (sum_g G_R[c,g] G_R[d,g] Perm(ad, ag, bc, bg) + sum_x G_L[a,x] G_L[b,x] Perm(ad, bc, xc, xd)). C1455: rank F5[S] >= c m^2 except with probability exp(-c m^2); with degree-6 SPARSE-VDC (|bias|^16 <= E 2^(-rank/2)) it gives the 5-clique parity bound exp(-c n^2). The R612-R620 chain must be adapted: the h-dependence is now through degree-4 symmetric products of h-bits on the apex edges (F318).
- Round 1579: for s = 5, conditioning on h2, h3, h4 makes F5 affine in h1 and AFFINE-EXP-MOMENT gives E 2^(-rank F5) <= P_(x,y)(x^T W_ad y = 0 for all ad), but W_ad is cross-supported (row block a and column block d, apex leakage), so the column factorization of R613 does not apply directly. C1456: P_(x,y,rest)(x^T W_ad y = 0 for all ad) <= exp(-c m^2) for the cross-supported W_ad of F5. Possible route: x^T W_ad y = x_a^T (W_ad on row block a) y + (x restricted to other rows)^T (W_ad on column block d) y_d, and the two parts involve disjoint apex sums (g = d versus x = a), which may allow a two-step factorization (first over rows, then over columns).
- Round 1580: F320 shows that no choice of free cross-edge classes between parts A, B and C, D, E isolates a block-local 5-clique flattening: in every design the degree-6 part is attained by many part-types (all K_(2,3) and K_(3,2) configurations of the free bipartite graph), so apex sums, and hence the cross support of R622, are intrinsic. C1457: handle the cross support directly; order the pairs (a,d) and reveal the bits h1(ad) along an order in which the leakage of h1(ad) into row block a and column block d only touches blocks (a,d2), (a2,d) already revealed, so that a triangular version of the column factorization (R613) holds. C1456 remains the target for s = 5.
- Round 1581: R623 (i) identifies the SPARSE-VDC quantity for cubics with the analytic rank of the restricted trilinear form: |bias_p P|^4 <= E_S 2^(-arank_S(T)). C1458: for every cubic with arank(T) >= R, a q-random restriction has arank_S(T) >= c(q) min(R, ...) except with probability exp(-c R) (inheritance of analytic rank under random coordinate restriction); C1458 with R >= k^(1+eps) is branch II of C1440/C1441 and is the analytic-rank form of the inheritance core C1436/C1437. F307 shows C1458 cannot hold without removing a combinatorial (induced-matching) part, since diagonal parts lose rank under restriction at rate q^3 only. R623 (ii) adds random product cubics (partition rank <= N/3) to branch II.
- Round 1582: C1458 made precise: arank^(q)(T) := -log2 E_S 2^(-arank_S(T)) >= c(q) arank(T) for every cubic trilinear form T over F2 (S q-random). It is an expectation statement (F322: the tail form fails for diagonal cubics), it holds for diagonal cubics with c = 0.61 q^3 (R624 (i)), for random, product and code cubics (R601, R623 (ii), R610), and with R623 (i) and LOW-R3 it settles the cubic case of C1373, replacing the three-way split C1440/C1441 by one statement about trilinear forms. Open: C1458 in general; a natural approach is induction on the coordinates (reveal S one coordinate at a time and show that the expected 2^(-arank) increases by a bounded factor per coordinate on average), or a comparison with partition rank (analytic rank and partition rank are known to be within constant factors for trilinear forms over F2, which may transfer the question to the behaviour of partition rank under random restriction).
- Round 1583: C1459 (sharp C1458): for every cubic trilinear form T over F2 and q in (0, 1], arank^(q)(T) >= (log2(1/(1 - (21/32) q^3)) / a1) arank(T), a1 = log2(32/11), with equality for disjoint monomials. Supported by an exact adversarial search at N = 6, 7 (R625). A proof strategy would be a tensorization or symmetrization argument showing that splitting the mass of T over disjoint monomials is the worst case.
- Round 1584: R626 proves the sharp C1459 for block-disjoint cubics (sums of z_g x^T A_g y on disjoint supports) for q <= 0.7, including the planted q = 0.27; the general case needs a way to handle overlapping slices. Item 100 closed; item 101 targets C1458/C1459 in general, C1456/C1457 (s = 5), and an audit-support document for the s = 4 chain.
- Round 1585: the s = 4 chain is now written as one proof (proofs/S4_CHAIN_CLAUDE.md, R627) with explicit conditioning, quantifier order and constants; its only external dependencies are R574 (SPARSE-VDC, degree 4, p-biased and planted) and R575 (RANDOM-RANK). Auditing these two entries and the nine steps would settle C1420 for s = 4.
- Round 1586: R628 rewrites the restricted analytic rank exactly as a biased quantity; C1458 follows from C1460: for x1, y1 with iid coordinates (P(0,0) = 1 - 3q/4, each nonzero pair q/4), P(T(x1, y1, e_v) = 0 for every v in supp(x1) u supp(y1)) <= 2^(-c(q) arank(T)). For bilinear forms the analogous statement is the pivot bound (1 - alpha)^rank; for trilinear forms the set of x with low-rank slice T(x, ., .) is a variety rather than a subspace (F326), and a comparison of biased and uniform analytic rank (for example through partition rank, or through a symmetrization that replaces the biased law by a uniform law on a random subcube) is needed.
- Round 1587: R629 sidesteps the apex leakage of s = 5 by using the h1-bits on A1 x D2, whose only appearance in the (A1 x C) x (B x D1) submatrix is through the apex g = d in row block a. The 5-clique parity is reduced to C1461: for the vectors W_ad y (d in D2), with entries G_R[c,d] sum_(b, d2) G_L[a,b] y[b,d2] G_R[c,d2] G_R[d2,d] Pi3(a d2, b c, b d), the span has dimension >= gamma m except with probability 2^(-gamma m) over the row variables, for outer variables outside probability exp(-c m^2). The analogues of R618-R620 (averaging out the row variables, bilinear light counts) are the natural route; the new feature is the degree-3 symmetric product Pi3 of direction bits.
- Round 1588: R630 reduces C1461 to C1462: for fixed w in F2^(D1) with |w| >= eps m, the pattern Q_w = sum_(d2 in w) (G_R[C,d2] G_R[d2,D2]^T) o s_(d2) has at least c m rows of weight >= c m except with probability exp(-c m^2). Its rows are independent given the shared variables, and each row is uniform on the span of masked random vectors h_j(b, D2) o mu_b, so C1462 is a BILINEAR-LIGHT-type statement for a random code spanned by 2|B| masked uniform vectors; the s = 4 tools (R618-R620) should transfer.
- Round 1589: R631 proves C1461/C1462 by fixing the row configuration and using, in this order, the randomness of G_R[D1, D2] (rank of delta), G_R[C, D1] (sizes of U_c), the h-bits on B x D2 (span of eta), the h-bits on B x C (rows of Q uniform on that span) and G_R[C, D2] (final mask). With R621, R622, R629 and degree-6 SPARSE-VDC this gives C1420 for s = 5 in the null model: |bias_p(5-clique parity)| <= exp(-c n^2), pending audit and the S-mask bookkeeping (F329). Open: write the S-masks and the planted version; s >= 6 (C1463: the same APEX-ROW strategy with several apices).
- Round 1590: F329 is resolved by proofs/S5_CHAIN_CLAUDE.md (R632): C1420 for s = 5 holds for every fixed p in (0, 1/2], null and planted, pending audit (dependencies R574, R575 as for s = 4). Next: C1463 (s >= 6: the top-degree part has several apices; the off-block-bit strategy of R629 should extend by choosing the bits on a part that only one apex can reach), and C1458/C1460 for the cubic case.
- Round 1591: for s = 6 the flattening has two apices (x in L, g in R) and the off-block bits h1(ad), a in A1, d in D2, leak beyond row block a through the apex pair (x, g) = (a, d) into every row (a2, c) with G_L[a2, a] = 1 (F331). C1463 (general s): find a family of independent bits whose coefficient matrices are row-local (or block-triangular with respect to an order of the rows) in the s-clique flattening; for s = 6 a candidate is to take rows from A1, the x-apex from a separate part A2, and bits on A2 x D2, which reach only the entries whose apex pair is (x, g) and are therefore local in the apex rather than in the row (a dual factorization over apices).
- Round 1592: for s = 6, bits on the apex part A2 x E are clean (each enters through a single apex pair, R634), but the resulting dual conditions x^T W_(x0 g0) y = 0 are global. C1464: P(x^T W_(x0 g0) y = 0 for all (x0, g0) in A2 x E) <= exp(-c m^2), where W_(x0 g0) = (row mask G_L[a,x0] G_R[c,g0]) (column mask G_L[b,x0] G_R[d,g0]) G_L[a,b] G_R[c,d] cofactor_(x0 g0); a natural first step is to condition on the h-bits on A2 x (C u D) and A1 x E, B x E (which make the cofactor a polynomial in the bits on A1 x D and B x C only) and to look for a factorization over x0 for fixed g0 or vice versa.
- Round 1593: R635 shows the rank of the 5-clique flattening becoming a positive fraction of m^2 at m = 8-10 (rank/m^2 about 0.19), as R632 predicts; the s = 4 and s = 5 statements are now supported by proofs and by end-to-end simulations, s = 6 waits for C1464.
- Round 1594: R636 reduces C1464 to C1465: for the 3-tensor T[a,b,g] = G_L[a,b] sum over (c,d) of x[a,c] y[b,d] G_R[c,g] G_R[d,g] G_R[c,d] K_g(a,b,c,d) on A1 x B x E (one x-apex), arank(T) >= c m except with probability exp(-c m^2) over x, y, G (and the h-bits in K). Numerics with K = 1 give arank/m about 0.74 at m = 10. Natural route: for fixed g the slice is G_L[A1,B] masked product X_g G_R Y_g^T with X_g, Y_g column-masked copies of x, y; lower-bound arank by the rank of a generic linear combination of slices (arank >= c rank-type bounds via R622) and use the independence of the masks G_R[., g] across g. Open also: remove the hypothesis that K does not depend on the apex bits.
- Round 1595: R637 removes the hypothesis of R636; R638 reduces C1465 to C1466: for all u in F2^A1 outside a set of size 2^((1-c)m), the support pattern Supp_u = {(b,g): N_u[b,g] != 0} (N_u as in R638) has the property that a matrix with independent Bernoulli(q/2) entries on Supp_u has rank >= c m except with probability exp(-c m^2), and this holds except with probability exp(-c m^2) over x, y, G and the h-bits outside B x E. Sufficient: Supp_u contains c m rows with at least c m entries each in a pattern covered by PATTERN-DENSE (R619). The expected density of Supp_u is of order q^5 p^5 (five masked rows of the cofactor and the graph masks), so the constants are small (F333).
- Round 1596: R639 reduces C1465 (and C1466) to C1467: for each g and every u with |u| >= delta m, the matrix L_g (rows (b,k) in B x [6], columns (a,k1) in A1 x [6], entries u_a G_L[a,b] sum over (c,d) of x[a,c] y[b,d] G_R[c,g] G_R[d,g] G_R[c,d] omega_(k,k1)(a,b,c,d), omega a 4-row minor in h(ad), h(bc), h(x0c), h(x0d)) has rank >= rho m except with probability exp(-c m) over the masks G_R[., g], outside an exp(-c m^2) event of the shared family. This needs only an exp(-c m) tail (not exp(-c m^2)) and is of the type of the s = 5 ROW-SPAN argument (R631): linearize once more in h(bc) (rows of B x C) and use G_R[c,g], G_R[d,g] as independent masks. Numerics at q = 1: rank(L_g)/m = 4.4 at m = 8.
- Round 1597: R640 reduces C1467 to C1468: outside an exp(-c m^2) event of the shared family F, P over delta = G_R[D,g] that some Delta in C with |Delta| >= beta m has rank(sum over c in Delta of Lam_c(delta)) < 2 rho m is at most exp(-c m), where Lam_c(delta) = sum over d of delta_d G_R[c,d] Phi_cd and Phi_cd[(b,k),(a,k1)] = u_a G_L[a,b] x[a,c] y[b,d] omega_(k,k1)(a,b,c,d). C1468 is a rank-metric code statement for a family of m matrices indexed by c (the s = 4 CODE-CUBIC and RANK-SPAN tools, R610 and R606, are the natural inputs); numerics at m = 8, q = 1 give minimum combination rank 11-16 >= 8. The Delta-union costs 2^m, so the per-Delta tail must come from the shared randomness (G_L[A1,B], h(bc), h(ad)), not from delta alone.
- Round 1598: R641 reduces C1468 to C1469: Gamma_b = R_b sum over d of y[b,d] Xi_d, where R_b is the row mask u_a G_L[a,b] (Bernoulli(p) per a, on blocks of 6 rows) and Xi_d[(a,k1),(c,j)] = 1(c in Delta) x[a,c] delta_d G_R[c,d] nu_(0,k1,j)(a,c,d); need P(rank Gamma_b < 3 rho m) <= 2^(-c1 m) over (G_L[A1,b], y[b,.]) for F1 outside an exp(-c m^2) event. This has the shape of the s = 5 ROW-SPAN statement (R631: rows uniform on spans of masked random vectors, a fixed order of independent families); the remaining shared randomness (x, h(ad), h(x0 c), h(x0 d), G_R[C,D]) supplies the typical structure of Xi_d. Small-m numerics are weak (mean rank 15 of 48 at m = 8, F333-type sparsity from delta, G_R, x masks).
- Round 1599: R642 proves C1469 at p = 1/2 (q = 1) by a type decomposition of the cofactor (types h(x0c), h(x0d)), a Kronecker form G_R x M_vw and RANDOM-RANK; with R636-R641 this gives C1420 for s = 6 at p = 1/2 in the null model, pending audit. C1470: extend to every fixed p in (0, 1/2] and to the planted model. Obstacles: for q = 2p < 1 the S-masks add column masks on Theta_a (handled by Chernoff) but RANK-CODE SELECTION with gamma = G_R[C,g] of density p needs beta < p (with the sharper Bernoulli ball bound P(Bin(n,p) < beta n)), while the type argument needs beta > 2/31; for p < 0.07 refine the types (use more coordinates, or pairs of x-apices). The planted version should follow as for s = 5 (R632) by restricting to S1 = S - E(K).
- Round 1600: proofs/S6_CHAIN_CLAUDE.md written (F334: beta = 0.15). R643 makes the gamma-selection step valid for every p > beta = 0.15; for C1470 at p in (0.15, 1/2) the remaining obstacle is q = 2p < 1: h(a,D), h(b,C), h(bg), h(ag) are uniform only on S, so the images of Theta_a, Gamma_b, L_g must be taken on the S-coordinates (column masks of density q, private to the same vertex, handled by Chernoff and the Kronecker structure), and the types v_c = h(x0 c) are 0 with probability 1 - q (C1 shrinks to about q m). For p <= 0.15 refine the types (the 2/31 threshold comes from the 31 nonzero S5-types).
- Round 1601: R644 reduces C1458 to C1471: there are q0 < 1 and c0 > 0 with E_S 2^(-arank_S(T)) <= 2^(-c0 arank(T)) for every trilinear form T over F2 (S q0-random). DELETION (R644 (ii)) proves C1471 for forms with arank(T) >= 6 (1 - q0) N (then |S^c| <= 2 (1 - q0) N except exp(-c N) and arank_S >= arank/2), so C1471 is open only for forms with arank(T) <= 6 (1 - q0) N, i.e. of sublinear-in-(1-q0) density; for those the deleted coordinates are few compared with N but may carry the rank. The diagonal example (R624, c(q) of order q^3) shows that the exponent log c0/log q0 must be at least 3.
- Round 1602: R645 proves C1470 for p in (0.08, 1/2] in the null model. C1472: (a) p <= 0.08: the gamma-selection needs beta_gamma < p while the two-types argument needs beta_gamma > 2.2/31; refine the types (use the 2-dimensional span of (h(x0 c), h(x1 c)) for two apices, giving 3 * 2^10 / 2 classes, or condition on a second apex) so that the threshold drops below p; (b) the planted model, expected to follow as in R615/R632 by restricting to S1 = S - E(K) with |K| <= n/20 (the planted clique removes O(k^2) = o(m^2) free edges).
- Round 1603: R646 closes C1472 (b): the planted 6-clique parity has bias exp(-c n^2) for p in (0.08, 1/2] and any planted size k <= (1 - eps) n, by conditioning on the K-incident edges (monomials meeting K drop below top degree). Remaining for s = 6: C1472 (a), p <= 0.08. Note that the same reduction strengthens the planted s = 4, 5 statements to k <= (1 - eps) n.
- Round 1604: F335: for s = 7 the top degree 12 has completion types (3,4) and (4,3); the h1(x0 g0) coefficient still carries the masks G_L[a,x0] G_L[b,x0] G_R[c,g0] G_R[d,g0], but its cofactor part contains, through (4,3)-completions {a, b, x0, x1, c, d, g0}, the factor G_L[a,x1] G_L[b,x1] G_L[x0,x1] of a second L-apex x1, which is an apex bit of x1 when x1 is in A2; the conditions for different x-apices are coupled along the random graph G_L[A2] and the product of R636 fails. C1473 (s = 7 decoupling): find a choice of free bits whose coefficients are row/column masked by a single apex, e.g. apex bits on A2 x E for the (3,4) part combined with a part structure in which (4,3)-completions through two A2 vertices are excluded (A2 split into A2, A3 with bits only on A2 x E and the second apex forced into A3 by the part types), or a decoupling inequality P(all conditions) <= product over a linear-size set of apices of conditional probabilities.
- Round 1605: C1474 (multipartite route to general s): for the s-partite flattening of R647 at p = 1/2, P(rank F < c m^2) <= exp(-c m^2), where F[(p1 p3),(p2 p4)] = sum over the apices (v5, ..., vs) of det[h_j(e_i)] and the h_j are independent uniform direction vectors in F2^(D-2) on all inter-part edges. For s = 4 the entry is a single 4 x 4 determinant of the directions on p1 p2, p1 p4, p3 p2, p3 p4 (the analogue of U[a,d] V[b,c] + V[a,d] U[b,c]); the apex-type and Kronecker tools of R642 should apply with the roles of G_R taken by direction bits on the apex-part edges. With C1474 and R646 the s-clique parity would have bias exp(-c n^2) at p = 1/2 for every fixed s, null and planted.
- Round 1606: R648 proves C1474 for s = 4 (p = 1/2) with a three-level argument: linearity in the P3 x P4 directions, factorization over p4 (v(., p4) private), RANK-CODE SELECTION in v, and a row process over p3 with the u-matrices as the shared random matrix. C1475: the same template for s >= 5 (the extra apex sums over P5, ..., Ps enter the shared matrix through the directions on apex edges; the Levi-Civita symbol becomes a (D-2)-dimensional one and the cofactor of the apex rows must be shown nondegenerate as in the TYPE lemma of R642). Numerics for s = 4 give rank F / m^2 about 0.99.
- Round 1607: R649 finds min arank^(0.9)/arank = 0.620 at N = 4 (below the single monomial, 0.699), increasing to 0.72 and 0.77 at N = 5, 6 under shorter searches. The extremal small forms are not monomials but sparse forms in which every coordinate meets several terms, so that deleting any one coordinate destroys a large share of the rank; a proof of C1471 should bound the expected loss per deleted coordinate relative to its share of the rank (for example arank(T) - E a([N] - {v}) summed over v is at most C arank(T), a discrete-derivative inequality, which with a martingale over the deleted set would give C1471).
- Round 1608: R650 proves the multipartite rank bound for s = 5. C1476 (general s, multipartite): with D = C(s,2) and directions in F2^(D-2), F[(p1 p3),(p2 p4)] = sum over the apices (v5, ..., vs) of det[h(e)]; peel in the order z (P3 x P4), p4 (private v, apex directions of p4), p3 (private w, x, apex directions of p3), u (shared, P1 x P2), with the apex sums handled by unit-row reductions to minors of the apex-direction matrix; the only s-dependent input is NONDEGENERACY: for every nonempty Delta in [D-2] there are distinct i, l, k making the linear form in the p2-apex directions nonzero. Checked for s = 4 (R648) and s = 5 (R650); for s >= 6 the apex part is a sum over (s-4)-tuples, and the linear form is a sum of minors of a (4(s-4)) x (D-2) matrix, still multilinear in the p2-directions.
- Round 1609: R651 claims C1420 at p = 1/2 for every fixed s (multipartite peeling plus NONDEGENERACY via det[A; chi]), pending audit. Points an auditor should check first: the uniformity of the step (v) of R650 over the 2^(O(m)) choices of (Delta, p3-apex rows, p4-apex rows) for general s, the typicality of the shared apex-apex rows, and the constants c_s (which decay at least like 2^(-s^2)). C1477: every fixed p in (0, 1/2] for all s (the S-masks of q = 2p < 1 act as block masks private to the same vertices, as in R645; RANK-CODE SELECTION over v uses uniform y, and the selections over Bernoulli(p) variables need R643 with beta < p).
- Round 1610: proofs/SGEN_MULTIPARTITE_CLAUDE.md written; two gaps of R650/R651 found and repaired (F337, F338, R652). The claim C1420 at p = 1/2 for every fixed s now rests on that document; the auditor should focus on Section 6 (d)-(e) (column small ball by iterated linearity for s >= 6) and Section 7 (b) (Janson for disjoint transversal cliques of good eta-edges). C1477 (all p) unchanged.
- Round 1611: R653 reduces C1458 to C1478: for every trilinear form, sum over v of (a(S) - a(S - v)) <= 3 a(S), equivalently prod over v of B(S - v) <= B(S)^(|S|-3) for the bias B = E (-1)^(T(x,y,z)). This has the shape of a Shearer or Loomis-Whitney inequality for the bias (each monomial involves at most three coordinates, and deleting one coordinate loses at most 3). Equality holds for a single monomial. A proof could go through the formula B(S - v) = E[(-1)^T | x_v = y_v = z_v = 0] and an entropy or Fourier argument; C1478 also needs to hold for the symmetric forms of cubics (a subclass).
- Round 1612: R654 fills in SGEN Sections 6 (e) and 7 (b). Remaining soft spots for the auditor: the definition of good eta-edges must be uniform over the 2^(O(m)) choices of (gamma, delta, Delta) (Section 11 fixes them first, so the Janson bound is applied once per choice and the union is paid by exp(-c m^2)); and in Section 10 (i) the J-blocks for s > 6 depend on several later blocks, whose typicality is again a per-column 2^(-c m) event.
- Round 1613: R655 finds no counterexample to C1478 at N = 7, 8 (maximum ratio exactly 3, monomials). A proof strategy suggested by the extremal case: write 2^(-a(S)) = P_(x,y)(T(x,y,e_g) = 0 for g in S) and compare, coordinate by coordinate, the event for S with the event for S - v through the three slices of T that contain v (one per argument), aiming at prod over v of B(S - v) <= B(S)^(|S| - 3) by an entropy (Shearer-type) argument in which each monomial is covered three times.
- Round 1614: R656 proves the closed form for single-slice forms z_c x^T M y and checks C1478 exhaustively for all 4 x 4 slices (maximum exactly 3, the monomial). For single slices C1478 reads: sum over v of (f(r) - f(r_v)) <= 2 f(r) with f(r) = -log2(1/2 + 2^(-r-1)) and r_v the rank of M with row and column v deleted (at most 2 below r, and r_v < r for at most 2r coordinates, the coloops of rows and of columns); a proof for this class is an elementary inequality on f, a first step toward C1478 in general.
- Round 1615: R657 claims C1477 (every p for every s) via SGEN Section 12, pending audit; with R646 this is the full statement C1420 (s-clique parity, every fixed s and p, null and planted). C1472 (a) (bipartite s = 6 for p <= 0.08) is superseded for the purposes of C1420. The audit of proofs/SGEN_MULTIPARTITE_CLAUDE.md (Sections 0-12) is now the single most important open item of the Claude line.
- Round 1616: R658 referee pass: two further defects found (F339 constant, F340 Janson event form) and repaired; one soft spot left (SGEN 13.6: independence of the J-blocks of Section 10 (i) after marking designated eta-edges, to come from the unmarked edges). The external audit should start from Section 13.1 (layers) and 13.6.
- Round 1617: R659 proves C1478 for single slices (one z-coordinate). With ADDITIVITY (R656) it holds for sums of single slices on disjoint coordinate sets. Next: two or more z-slices sharing coordinates; a natural generalization of the coloop count is to consider 2^(-a) = E_z 2^(-rank M_z - 1) + 1/2 type formulas, i.e. 2^(-a) = E_(z in F2^S) 2^(-rank sum z_g M_g) restricted, and to bound the deletion loss through coloops of the matrix pencil. SGEN soft spot 13.6 remains open.
- Round 1618: R660 closes SGEN soft spot 13.6; the general-s document (Sections 0-14) has no known open gap. It remains the single most important audit target; the author has found four defects in it so far (F337, F338, F339, F340), all repaired.
- Round 1619: R661: C1478 survives all two-slice tests. In pencil form C1478 reads: for B(S) = E_(z in F2^S) 2^(-rank M_z[S,S]) (M_z = sum z_g M_g), prod over v of B(S - v) <= B(S)^(|S| - 3). A route: apply the single-slice coloop bound to each pencil member M_z and combine the members with Holder or a log-convexity argument in z; the difficulty is that deleting v also restricts z to z_v = 0.
- Round 1620: R662. C1478 (for forms with separated z-coordinates) reduces to (I1) and (I2). (I2) is the inequality prod over g of P_p(z_g = 0) <= p(0) for p proportional to 2^(-rank M_z), a positive-definite weight on F2^k (it is the Fourier transform of the law of W = (x^T M_g y)_g); proved for k = 2, true in all tests for k = 3, and the FKG route fails (F341). A Shearer or Han inequality for the law of W (P(W = 0) against the marginal events W_(-g) = 0) is the natural tool. (I1) needs the per-member drop bound to survive averaging over the pencil.
- Round 1621: R663 and F342: (I2) is a genuinely bilinear statement. Reduced form: with U_x the image of the linear map y -> (x^T M_g y)_g and q(x) proportional to 1/|U_x|, show E_q prod over g of (1 + [e_g in U_x]) >= prod over g of (1 + q(e_g in U_x)) (or the weaker prod over g of (1 + q(e_g in U_x)) <= E_q |U_x|). Since {x : e_g in U_x} is not a subspace, the natural route is an induction on k that uses the k = 2 case (rank subadditivity) and the linearity of x -> L_x.
- Round 1622: R664/F343: (I2) holds in all bilinear tests at k = 3, 4 but cannot be proved through positive correlation of the events {e_g in U_x}. Remaining candidate: an induction on k that peels W_k: P(W = 0) = P(W_(-k) = 0) P(W_k = 0 | W_(-k) = 0), where conditionally on W_(-k) = 0 the pair (x, y) ranges over a bilinear variety and W_k is again bilinear; the k = 2 step is rank subadditivity. The (I1) part of C1478 is untouched this round.
- Round 1623: R665/F344. Three generic routes to (I2) are now closed (positive definiteness F342, positive correlation F343, log-supermodularity F344), while (I2) holds in every bilinear test with equality cases. What (I2) needs is weaker than supermodularity: only the k chain-ends A = [k] - g are compared with the full set. A possible approach is a fractional (Shearer-type) version of the disjoint supermultiplicativity of R665 applied to a fractional cover of [k] by the sets [k] - g, but the fractional cover is not disjoint, which is exactly where F344 bites.
- Round 1624: audit run 131 of proofs/SGEN_MULTIPARTITE_CLAUDE.md: s = 4, 5, 6, every p, null and planted: no gap found (conditional on R574, R622, R640, R646, constants as in the auditor revision); s >= 7: OPEN GAP. C1479 (NESTED MULTILINEAR SMALL BALL, the auditor statement R4): for every r >= 1, for the family (Q_v)_(v in [m]) of multilinear forms of degree r obtained from the determinant sum by fixing all but r blocks of one vertex family, #{v : Q_v != 0} >= c_r m except with probability 2^(-c_r m) over the r blocks, for all typical values of the fixed row families, outside an event of probability exp(-c m^2) for the apex-apex rows. C1479 for all r implies C1420 for every s at every p; r = 1 is proved (s = 5, 6). The claims of R651, R652, R654, R657 for s >= 7 are conditional on C1479. Also accepted: the DELETION remark 466.3 needed a larger constant (audit run 130).
- Round 1625: R666 proves (pending audit) C1479 for r = 2, hence the multipartite theorem for s = 7 at every p. C1479 for r >= 3 (s >= 8) remains open: the depth-t block matrices have entries multilinear in deeper blocks, and their robust rank must hold uniformly over typical deeper values; SGEN 16.6 describes the recursion but does not prove it.
- C1324 (status, round 1392): routed through C1327 instead of C1325; the extremal overlap families (STARS) have advantage O(g(4)) (R435).
- C1324 (status, round 1388): reduced for plucked families to C1325. Section 249.
- C1321' (status, round 1377): for read-once remainders the budget is at most about 1.62 max_j a_j I(R; q) numerically (R419); the next obstacle is fan-out.
- C1313 (status, round 1364): check required whether the min-degree statistic violates the top-window bound with normalisation (1 + Delta I)/N of Section 202 under the planted-clique law (F207, Section 225 self-critique 3).
- C1313 (status, round 1365): safe against the min-degree statistic (R407, independent-degree model): top window times N below 1 from n = 400; the F207 floor is a low-layer effect. Section 226.
- Map (round 1364, R406, F207): the two COMP regimes merge; every planted-clique law has floor at least about k^2 sqrt(log n)/n^(3/2), ceiling about 1.5 log2 n. Supersedes the round 1362 map line.
- C1317 (status, round 1361): approximator advantage controlled for single sunflowers (R403); the approximation step fails with classical plucking at threshold density (F205); dominated laws cap the negation count at about log2 n - 2 log2 k (edge-count floor). Open: quasi-sunflower error analysis with explicit k-dependence. Section 222.
- C1317 (status, round 1360): the approximator advantage is controlled for independent terms by Lemma HARRIS (R402); the remaining step is correlation control of sunflower-structured approximator terms (Janson-type upper bound on P[A(N)=0]), which a sanity check identifies as the true obstruction. Section 221.
- C1317 (status, round 1359): classical union-bound accounting fails (F204); needs a trimming-type bound P[A(Y)=1] - P[A(N)=1] <= (log n)^(-C) for ORs of clique indicators of size l >> sqrt(k) at threshold density (R401). Section 220.
- C1317 (status, round 1358): must be set with a dominated planted law Y = G(n,p) + K_k (Lemma PREC1, R400); then a one-sided approximation bound with delta(k) <= (log n)^(-C) suffices; Alon-Boppana's colouring distributions are unusable (F203). Section 219.
- C1317 (status, round 1357): reduced (R399) to the k-dependence of the error term delta(k) of approximation-method bounds with growing k; needs delta(k) <= (log n)^(-C) at some k -> infinity with eps_gate = n^(-omega(1)). Section 218.
- C1317 (status, round 1356): novelty check done (R398): no general-circuit negation-limited lower bound beyond (1/6) log log n found; C1317 would be new for general circuits; analogue of Rossman 2015 (NC^1) for unbounded depth. Section 217.
- C1317 (round 1355, item 78): intermediate precision target: a planted distribution separated by k-CLIQUE (k -> infinity) with every monotone circuit of superpolynomial size S having advantage <= (log2 n)^(-C), C > 1/6; with R397 gives a superpolynomial lower bound for k-CLIQUE with C log log n negations (beyond Amano-Maruoka). Candidate: quantitative error term in Rossman's threshold-density theorem with k growing slowly. Section 216.
- Status (round 1354): item 77 closed; C1314 (equivalently round 1252's obstacle at the B' scale) is the open core; item 78 reconsiders the planted distribution. Section 215.
- C1314 (status, round 1353): classical clique-indicator plucking cannot reach precision 1/N at constant density (R396); C1314 needs count-threshold parts to absorb the plucking error (item-74 obstacle F194). Section 214.
- C1316 (status, round 1352): holds for sunflower-structured DNFs with disjoint petals (R395, margins of 58+ orders of magnitude); unions of polynomially many sunflowers by joint core conditioning (sketch); recursive (overlapping-petal) structures open. Section 213.
- C1316 (status, round 1351): holds in the Poisson/independent-sets model for DNFs of up to n^4 clique indicators (R394), and for n^(0.8t) terms only at n >= 1e9; needed for a proof: a Janson/FKG-type upper bound for correlated families of small missing sets of overlapping terms. Section 212.
- C1316 (round 1350): CIDU (union version of CID): \|window(D)\| <= sum_j E #{j-families of minimal missing vertex sets inside K with union spanning > v_c vertices}, and this is <= polylog/N for D an OR of <= n^(0.8 t) clique indicators. Replaces the single-set form of R388 (false, F202). Section 211.
- C1315 (status, round 1350): DNF part conditional on C1316 (the single-set CIDW used in round 1349 fails, F202).
- C1315 (status, round 1349): proved modulo audit for D an OR of <= n^(0.8 t) clique indicators and G an edge-count threshold (R389-R392 + R356), conditional on CIDW's regrouping (Section 113); degree/subset-count G by the same argument. Remaining for C1314: iterated composition and the precision-1/N approximation step. Section 210.
- C1315 (status, round 1348): reduced by R390 (Lemma CROSS) to (LL) local limit of the outside count, (SM) smoothness of D's acceptance in the outside count (possibly only at scale sqrt N), and a link/slice version of CIDW. Section 209.
- C1315 (round 1347): cross-term cancellation: for D an OR of <= n^(0.8 t) clique indicators and G a bounded-span count threshold with a local limit law, \|window(D . dG)\| <= polylog (1 + Delta I(DG))/N, dG = G(W+E(U)) - G(W); first composition obstacle of C1314 (R389). Section 208.
- C1314 (round 1346): hybrid approximation at precision 1/N: every polynomial-size monotone m agrees except with probability polylog/N (null and planted at k in [t, (1+eps)t]) with H(D_1..D_a, G_1..G_b), D_i ORs of <= n^(0.8 t) clique indicators, G_j count thresholds of bounded vertex span, H monotone preserving the window bounds; with R387, R388 it implies C1313. Section 207.
- C1313 (status, round 1345): via approximators requires errors polylog/N under the planted law at size k and the null (R387, F200); next: CID (R314) with quasi-polynomially many clique-indicator terms (sunflower bounds at l of order log n). Section 206.
- Status (round 1344): C1306, C1307, C1309, C1310, C1311 and C1312 are subsumed by C1313; C1308 is a restatement of (SPR). C1313 is the target of item 77. Section 205.
- C1313 (status, round 1343): equivalent to C1252 at the B' scale and fixed planted size given R385; known for polynomial-size DNFs of clique indicators (CID, R314); false for CLIQUE_s, s in {t-1, t} (R386). Sections 203-204.
- C1313 (round 1342): top-window form: for polynomial-size monotone m and t(n,p) <= k <= (1+eps) t(n,p), \|sum_(v = k - C log log n)^(k) c_v(m) [k]_v/[n]_v\| <= polylog (1 + Delta I)/N. With R385 (LAYERS), (H1), R295, R337, R364 it gives milestone B'. Section 202.
- Alignment (round 1342): R383 and R384 rediscover the U-expansion and F178 of Section 111 (round 1251); the new content is Corollary CS per layer (R385).
- C1312 (final form, round 1341): for p in the mixture range, k in [omega + 1, C log n] and every polynomial-size monotone m: \|a-bar_m(k) - P_(omega - C_0 - 1)[a-bar_m](k)\| <= polylog (1 + Delta I)/N (equivalently, the signed vertex-span spectrum above omega - C_0 is small). Gives milestone B' with (H1), R295, R337, R364, R383; false for CLIQUE_s (R384). Section 201.
- C1312 (round 1340): high-span spectrum: for every polynomial-size monotone circuit m and omega(n,p) - C <= k <= C' log n, \|sum_(v >= omega - C)^(k) c_v(m) [k]_v/[n]_v\| <= polylog (1 + Delta I(m))/N (c_v: signed p-biased Fourier mass on edge sets spanning v vertices, weighted by ((1-p)/p)^(\|S\|/2)). Equivalent to C1282 (averaged) by R383; supersedes C1306, C1307, C1309-C1311 (low spans unconditional). Section 200.
- C1311 (status, round 1339): spread side proved for thresholds of any count statistic modulo a local limit law (R382, Lemma PROJ); open: local limit laws at scale sigma, and non-threshold compositions. Section 199.
- C1311 (round 1338): locality-or-spread dichotomy: every degree->= v_0 contribution to the clique-size profile of a polynomial-size monotone m at constant density comes either from structures of size t hit by >= v_0 planted vertices (weight (kt/n)^(v_0) polylog) or from statistics of spread >= sqrt(n/polylog) (weight (k^2/s)^(v_0/2)); implies C1310. Section 198.
- C1310 (status, round 1338): consistent with ORs of subset clique events (R381).
- C1310 (status, round 1337): consistent with ORs of rare steep degree events (R380); mechanism: hitting probability t/n against steepness of order t^(-1/2). Next check: subset clique events [S_j contains K_r] with r growing. Section 197.
- C1310 (status, round 1336): low-influence case split: exact vertex-juntas proved (R379), rare events harmless by absolute size, constant-probability low-influence non-local functions open (F198 rules out junta approximation). Section 196.
- C1310 (status, round 1335): restated through Lemma STAR (R378) as smoothness of the star-effectiveness ratio rho_m(l) along the clique path (rho_m(2) = 1); sharp-threshold transfer fails (F197); next: low-influence structure (Hatami) for I(m) <= polylog. Section 195.
- C1309, C1310 (status, round 1334): restated for the averaged profile a-bar(i) (uniform i-set V), as required for the non-symmetric slices of R337 (R377). C1310 is the target of item 76. Section 194.
- C1310 (status, round 1333): consistent with max degree (exact, n up to 1e6) and majority-of-subset-majorities (curvature proportional to 1/n) (R376); main open hypothesis of the milestone-B' route after item 75. Section 193.
- C1310 (round 1332): scale of the clique-size profile: a(i) = G_m(i) + r(i), |G_m^(j)| <= C_j delta_m s_m^(-j), s_m >= k N^(1/v_0) polylog, |r| <= polylog (1 + Delta I)/N; with the constant-clique bound it gives C1309 (R375). Section 192.
- C1309 (status, round 1331): consistent with K_s count and detection circuits at constant density (R374). Open risk: oscillating (jump-free, non-smooth) profiles of polynomial-size circuits. Section 191.
- C1309 (round 1330): profile smoothness: |a(k) - P_(v_0 - 1)[a](k)| <= polylog (1 + Delta I(m)) / N for every polynomial-size monotone circuit m, k <= C log n, a(i) = E m(W + E(V)), |V| = i. Equivalent to C1282 at fixed |K| (R373); implied by C1306; subsumes C1307. Next check: subgraph-detection circuits [contains K_s], v_0 <= s <= log n. Section 190.
- Status (round 1329): C1308 is equivalent to (SPR) up to polylog (R372, F195), so it is kept as a restatement. C1306 is again the non-circular route to C1282, and C1307 is reopened as part of it. Numerical support for C1308: ratio R of about 1 to 2 at n = 100..800. Section 189.
- C1308 (round 1328): flip bound: Pr[m(W) = 0, m(W + E(K)) = 1] <= polylog (1 + Delta I(m)) / N for every polynomial-size monotone circuit m, kappa = Theta(log n); with R371 it gives C1282 at the milestone-B' scale. Section 188.
- C1307 (status, round 1328): not needed at the milestone-B' scale (R371); milestone-B question only. C1306 (status, round 1328): superseded at the B' scale by C1308.
- C1307 (round 1327): depth accumulation: each level with non-count outputs (min/max of counts) costs polylog in the ratio without decay (R370); C1282 along depth d needs the losses not to multiply. Section 187.
- C1306 (status, round 1327): two-level step holds at polylog ratio (R370); reduced to C1307 for unbounded depth.
- C1306 (status, round 1326): base case for two edge-count thresholds proved modulo audit (R369); open: the next level must take min-of-counts outputs (not count statistics) as inputs. Section 186.
- C1306 (status, round 1325): consistent with closed-walk tests tr(A^L) (R368, Section 185).
- C1306 (status, round 1323): intermediate regime not confirmed: m = n at v_0 = 7 gives 1.8 se and ratio 0.206 (n = 40); weakest point of the route.
- C1306 (status, round 1324): consistent with edge-count, triangle-count, max-degree and codegree tests (all polylog/N under the density mixture; max degree N|adv| = 1088 to 1570 at n = 1.6e4 to 1e3).
