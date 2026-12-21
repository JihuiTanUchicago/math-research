# Proof audit checklist (memory of the recurring audit session)

Rules: see the scheduled prompt. Wording of verdicts: "second AI audit: no
gap found", "second AI audit: gap repaired", "second AI audit: OPEN GAP".
Never PROVEN. "Audited commit" is the last commit that modified the proof
file at audit time; re-audit if `git log -1 -- <file>` shows a newer one
that is not an auditor commit.

| # | File (under proofs/ unless noted) | Done | Date | Audited commit | Verdict | A later pass should look at |
|---|---|---|---|---|---|---|
| 1 | BASIC_IDENTITIES.md (R001, R011 first statement) | done | 2026-11-30 | aca1a31 | no gap found; misprint in Lemma A1 corrected | rest of R011 has no proof in the repository |
| 2 | DIVIDED_POWER_BOUND.md (R010) | done | 2026-11-30 | aca1a31 | no gap found | agreement with classical divided powers, if ever quoted |
| 3 | FPT_STEP1_CLUSTERING.md | done | 2026-11-30 | 43cf121 | no gap found; two clarifications | interface with step 3: bound 12t and the same centers |
| 4 | FPT_STEP3_GAUGE.md | done | 2026-11-30 | f68ffae | no gap found; G4 also confirmed by exhaustive search for n <= 5 | rederive G4 from scratch; use in step 5 |
| 5 | FPT_STEP4_ALTERNATIVE.md | done | 2026-11-30 | 8af9449 | no gap found; one remark added ; pass 2 on 2026-12-18 (run 264): no gap found, one remark (a second round needs log2 n > 80 + 84 D) | pass 1 items closed in pass 2; nothing specific left |
| 6 | FPT_STEP5_EXTENSION.md | done | 2026-11-30 | fdeed41 | no gap found; one remark added; time bound with the two-stage family conditional on item 8 ; short pass 2 on 2026-12-18 (run 264): no gap found | end-to-end toy implementation of steps 1 to 5 does not exist |
| 7 | papers/fpt_theorem.tex against the notes (and pdflatex) | done | 2026-11-30 | 291a50f | no gap found; compiles (6 pages); one paragraph of notes appended; one-round lemma confirmed exhaustively at the prescribed field size for n <= 5, D <= 2 ; pass 2 on 2026-12-18 (run 265, blob b9d48f5665): no gap found, independent planted test of Lemmas 16 to 18 and of step 2 with a non-injective projection (324 of 324) | a true end-to-end toy run (greedy centers, enumeration) still does not exist; pieces: audit_fpt_step1_pass2.py, audit_fpt_paper_pass2.py |
| 8 | FPT_STEP4_PROJECTION.md | done | 2026-11-30 | 0fa3486 | no gap found; three remarks (set R, formal roots, stage count and family size of the full iteration in P4) ; pass 2 on 2026-12-18 (run 265): no gap found, formal test in the regime N >= n + 1 (collisions in R), claim (ii) on all triples of R | nothing specific (second route, not used by the paper); step 5 bound (log n)^{O(t^4)} as before |
| 9 | HALF_DIMENSION.md (R004) | done | 2026-11-30 | 3598be0 | no gap found; stale 'partial' title annotated; a linear-algebra consequence of H4 confirmed for r <= 3 ; pass 2 on 2026-12-18 (run 266, blob ace119e920): no gap found, all lemmas rederived; core of H4 tested on 65 000 subspaces U'' (n = 6); non-Lagrangian case r = 2 and R004 for t = 1 confirmed exactly on 22 pencils (n = 10 to 12) | use of R004 inside R007 (hardness items); R004 for t = 2 on an instance; registry row R004 proof column still has the round-311 sentence |
| 10 | RANK_GAP_DECODING.md (R005) | done | 2026-11-30 | 375ae81 | no gap found; independent implementation recovers planted instances with t = 1 (n = 26) and t = 2 (n = 82) ; pass 2 on 2026-12-18 (run 266, blob 67f1c0df9a): no gap found, claims rederived; t = 1 instances with rank exactly R + 2 = 26 in n = 28, 30 decoded | instance with ranks just above R; original procedure unrecovered |
| 11 | LOW_RANK_REPRESENTATIVE.md (R002, conditional) | done | 2026-11-30; pass 2 2026-12-18 | 9f1f1a7; pass 2 blob a0b40787c1 | no gap found (both passes); (T) over F2 for r <= 4 confirmed by two independent exhaustive searches (7805 six-dimensional spaces, none of dimension 7, planted control found); R002 free of citations for d <= 9 | cited theorem (Quinlan 2011) still not read by any auditor run (fetch refused): needs a human; self-contained proof of (T) over F2 missing (partial reduction in the audit file) |
| 12 | KERNEL_SUPPORT_RANK.md (R003) | done | 2026-11-30; pass 2 2026-12-18 | 8af9449; pass 2 blob 864c9e7d20 | no gap found (both passes); chain retested for s = 2 with new generators; rank E_k = 4s attained at s = 2 | final inequality tested only for s = 1; for s = 2 the largest support rank found is 8 against the bound 16 (find more or prove 8); tightness claim has no proof |
| 13 | ADDITIVITY_HIGH_RANK.md (R028) | done | 2026-11-30; pass 2 2026-12-18 | 44eaa4b; pass 2 blob 7662245b48 | theorem: no gap found (both passes); Remark 2 false as written, corrected in pass 1; pass 2: unconditional part also follows from R029 with A_i = 0 (threshold 8(t_X+2s)^2 suffices), stale sentence of Remark 3 annotated, steps 2 to 4 run on 1000 non-minimal lifts with 253 planted controls | a linear threshold R >= c t is open (half-dimension lemma H4 bounds the image of S cap U in the block by r - 1 but does not give 0): research, not audit |
| 14 | PROBE_GADGET.md (R029) | done | 2026-11-30; pass 2 2026-12-18 | HEAD 0e11176 (shallow clone); pass 2 blob ae6b6a8cfc | no gap found (both passes); pass 2: item 2 rederived, Steps 3, 4 executed on 2500 random non-minimal lifts with Z cap M = 0 tested directly (controls fail), Step 1 bound 2 rho attained at rho = 4; quotations in R006_SHARP_FORCING, R007 Section 4, GRAPH_STRENGTH_MOD_IDEAL, HARDNESS_ROUTE_NOTES agree with the statement | nothing specific; the theorem as a whole is beyond enumeration; a human should read Step 3 |
| 15 | DIRECT_SUM_2C5.md sections 2 to 3 | done | 2026-11-30; pass 3 2026-12-18 | HEAD 0e11176 (shallow clone; blob in the audit file); pass 3 blob 873b3b1837 | no gap found (sections 1 to 3); two clarifications (choice of h'_5, h'_6 with b = 0; t < 4 by padding) ; pass 3 on 2026-12-18 (run 269): no gap found; Lemmas 3.2, 3.4, 3.5 implemented as existence tests from the statements, planted decompositions of new kinds pass (40 + 24 + 30), controls fail; one MINOR (Lemma 3.5 excludes nothing when C(u) = 0; does not occur in its use) | the index convention question of pass 1 is closed (same pass sets as sat/so8 on the 45 pairs of section 7); a planted r = 7 family that is not degenerate at first order |
| 16 | DIRECT_SUM_2C5.md sections 4 to 9 (hand lemmas, case table logic; cheap scripts only) | done | 2026-11-30; pass 3 2026-12-18 | blob before the auditor note: see the audit file; pass 3 blob 873b3b1837 | hand part: no gap found; DATA of section 4, orbit counts, group of 8(b), first order of 6.1 reproduced independently; two clarifications (conventions of the counts; Darboux basis of B) ; pass 3 on 2026-12-18 (run 269): no gap found; reproduced by independent programs: row (2,2,3) (0 admissible on 21,336 (K, u)), row (3,4,0) first order (180,788 = 178,400 + 2,388 for the cover, 21,504 per non-cover pair) and second order (all 610,868 fail 3.5), second-order selection of the 1,196 matrices on all 45 pairs of section 7 (counts equal); one MINOR (266,804 counts one four-vertex killer per non-cover representative; over the 36,455 pairs the number is 610,868) | STILL NOT reproduced: rows (3,3,1), (3,5,0), (3,4,1), (3,3,2), (2,3,3), (2,2,4), first-order selection of the 45 pairs among 344,035, annihilator tests of 6.1, all exact instances (281 + 1,196). Next: exact instances with an independent encoder; row (2,3,3) with audit_2c5_p3_lib.py; sample of (3,3,1) |
| 17 | COUNTING_CUT_LIFT.md | done | 2026-11-30; pass 2 2026-12-18 | blob 88e60f9d66 (HEAD 6ce667d) | no gap found; dangling pointer to the rank check annotated ; pass 2 on 2026-12-18 (run 270, blob 30dfd248fc): no gap found; proposition added: for the inner-product matrix the truncation modulo 2^p is sharp (q >= sum_{j<=min(p,r)} C(r,j) terms for arbitrary integer factors) | sharpness of the truncation for other matrices is not claimed; nothing else specific |
| 18 | CNF_CUT_OVERLAP.md | done | 2026-11-30; pass 2 2026-12-18 | blob 3890874f46 (HEAD 6ce667d) | no gap found ; pass 2 on 2026-12-18 (run 270, blob 3890874f46): no gap found; w >= ceil(m/2^k) is tight; rank can be far below the number of indexed terms, as the note allows | nothing specific; no registry row depends on it |
| 19 | CONDITIONED_CONTRACTION.md | done | 2026-11-30; pass 2 2026-12-18 | blob c3c3582fee (HEAD 6ce667d) | no gap found ; pass 2 on 2026-12-18 (run 270, blob c3c3582fee): no gap found; two clarifications (the O(n/sqrt(log n)) quote is supported in ETH_CONTRACTION_NOTE.md for one preprint only; exact treewidth q + 1, the bound q - 1 is not sharp) | exponents against the ETH preprints themselves (never opened) |
| 20 | FPT_SUMMARY.md and FPT_REFEREE_NOTES.md (consistency with steps) | done | 2026-11-30 | blobs c8d4b38fd8, 8b2603689c (HEAD 0199f40) | no gap found; three reading notes (direction of 'H = 0 means Q = 0'; letter D in two senses; size of the systems) ; pass 2 on 2026-12-18 (run 271, blobs c8d4b38fd8, 79ea24e584): no gap found; scaled end-to-end run of steps 1, 2, 3, 5 written from the statements (true thresholds 8t, 12t; t = 1 at n = 32 on 36 skeletons, t = 2 at n = 60): accept, planted E_j rebuilt exactly, 738 perturbed tuples rejected; skeleton by oracle, coordinate projection, no enumeration | the real projection family of step 4 inside the pipeline of audits/scripts/audit_fpt_end_to_end_scaled.py; non-generic instances (dependent or low-rank factors, L-values at distance <= 8t) |
| 21 | papers/paper_I.tex | done | 2026-11-30 | blob cd87b3eaa1 (HEAD 0199f40) | R018, R019 (the only proof in the file): no gap found; rest is a record of claims with stale 'awaits source recovery' sentences (comment appended); compiles, 4 pages ; pass 2 on 2026-12-18 (run 271, blob 1dfeed891d): no gap found; R019 executed exactly at d = n = 6, t = 1 (2^30 pairs): sigma <= 1 on all of Lambda^4 F_2^6, confirmed by hand on the four orbits; R018 support dimensions 0, 4, 6, 6 | nothing specific |
| 22a | R006_SHARP_FORCING.md (audited independently of the author family's _AUDIT.md) | done | 2026-11-30; pass 2 2026-12-18 | blob 83e1d8d3a4 (HEAD 0199f40); pass 2 blob a7bb9a512b | no gap found, conditional on the cited theorem (Quinlan) through R002; reverse chain verified on 60 planted instances with nonzero mixed parts; four remarks ; pass 2 (run 272): no gap found; case t = 1, s = 0, r = 1 worked by hand; section 2 at a = 1 decided exhaustively in dimension <= 8 (bound 4 attained) | section 2 at a = 2 by randomized search; the cited paper has never been read by an auditor; necessity of the rank hypothesis untested |
| 22b | R007_LINEAR_HARDNESS.md (independently of its _AUDIT.md) | done | 2026-11-30; pass 2 2026-12-18 | blob 809069afae (commit 1c1715f); after note b6f1e4ea3e; pass 2 blob b6f1e4ea3e | no gap found (conditional on Quinlan via R006; unconditional via R029); forward direction machine checked on the full construction (58 and 114 variables); four reading notes ; pass 2 (run 272): no gap found; I_4(U) computed exactly for s = 2 (criterion, steps 2 to 5 component claims, table of step 4), reduced reverse model of steps 4, 5 exhaustive on a slice and sampled | same exact computation on an unsatisfiable formula (s = 4); steps 1, 2 on a real anchor; forcing end to end for m = 1 |
| 22c | HARD02_CLIQUE_HARDNESS.md (independently of its _AUDIT.md) | done | 2026-11-30; pass 2 2026-12-18 | blob 1c09c23450 (commit 1c1715f); after note e64f4e93d2; pass 2 blob e64f4e93d2 (unchanged) | no gap found; sections 2, 3, 4 confirmed exhaustively on small instances (section 3 over arbitrary subspaces; section 4 with 37 NO instances); four reading notes ; pass 2 (run 273): no gap found; section 4 decided exactly at K = 2 (1,320 tensors, 91 NO instances, one padded direction; control L = 2K fails, so L = 2K + 1 is sharp); section 6 reverse chain executed on 690 planted non-standard decompositions with the probes at the threshold of the file; kernel bound exhaustive at a = 1 in dimension <= 8; proof file not modified | kernel bound 8a^2 at a = 2 on a kernel element that is not a sum of rank-2 ones; section 4 at K = 2 with two padded directions; composed reduction never run end to end |
| 23 | GRAPH_STRENGTH_MOD_IDEAL.md, R009_DEFINITION.md, Q3_CASE_54.md, Q3_STRENGTH_STATUS.md | done | 2026-12-04; pass 2 2026-12-18 (GRAPH_STRENGTH_MOD_IDEAL.md in run 273, the other three in run 274) | blobs 7c9eb255f9, 4bfec9d165, d23d812572, c31655d6c7 (HEAD f0d636e); pass 2: GRAPH_STRENGTH_MOD_IDEAL.md blob 9cefa693f0 before, afdc228507 after the auditor note | hand arguments: no gap found; C_7 reproduced; ERROR in a count of Q3_CASE_54 section 2 (four inhomogeneous equations, not three), annotated; two reading remarks in Q3_STRENGTH_STATUS; R009 bounds conditional on R011, LB02 ; pass 2 (run 273, GRAPH_STRENGTH_MOD_IDEAL.md only): no gap found in R031, corollary, Lemma C; MINOR: "C_7 plus one chord" is true for the chord 0-3 only (chord 0-2: mr = 2, product exists), annotated; Claim X still open, 16 new 7-vertex instances agree (complement of Moser spindle and relatives)  ; pass 2 (run 274, R009_DEFINITION.md blob 4bfec9d165 before, auditor note appended; Q3_CASE_54.md blob 511cd5d357, Q3_STRENGTH_STATUS.md blob f6de941dae, unchanged): no gap found; MINOR in R009_DEFINITION: n_min(1) = 7 exactly (bound 4t + 4 not sharp), so d(1) >= 7, and n_min(1) <= 8 holds without R011; Theorem M step of CASE_54 section 2 tested on 1000 kernel lifts; fact 1 of Q3_STRENGTH_STATUS tested as a decision procedure (24 of 24) | harder instance for Claim X; SAT data of the Q3 notes never re-run (needs a solver; fact 2 witness not archived); d(1) itself, n_min(2); fact 1 at t = 2 |
| 24a | EXPLICIT_LOWER_BOUNDS_PHASE_A.md (LB01 to LB04, small-case table) | done | 2026-12-04; pass 2 2026-12-18 | blob 9606d837ec (HEAD 1aae836) | no gap found; four remarks; all witnesses, h_gamma values and the n = 7 one-product exhaustion reproduced ; pass 2 on 2026-12-18 (run 274, blob 4014aa6c46): no gap found, every construction of LB02 to LB04 executed from its statement on new instances, parity counts for n = 4, 8, 16, high-bit recursion confirmed | cited papers not read (needs web access or a human) |
| 24b | EXPLICIT_LOWER_BOUNDS_PHASE_B.md (LB05 = Theorem M, LB06, LB07) | done | 2026-12-04; pass 2 2026-12-18 | blob 5dff670aa4 (HEAD 1aae836); pass 2 blob cd394498ab | no gap found; four remarks; planted tests of LB05, LB06 with negative controls; AP criterion of LB07 enumerated for odd n <= 27 ; pass 2 on 2026-12-18 (run 275): no gap found; LB05 on 360 unstructured kernel lifts (t = 2, 3), LB06 with t = 2 and Q_0 of height 2 (proper ideals), LB07 by elimination through n = 23; t = 1 by hand and on 3000 cubics | historical source of Theorem M and the graph-cubic sentence never opened; observation: in dim W = 6 every sampled T with gamma_2(T) = 0 has sigma(zT) <= 1 |
| 24c-1 | EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md (LB08 to LB11) | done | 2026-12-04; pass 2 2026-12-18 | blob 8627de4933 (commit b225077); pass 2 blob 3ecf044371 | no gap found; two wording clarifications (traces in LB08; the involution of LB10 exchanges groups 2 and 3); heights 1, 3, 5 and the invariant rank sum 9 at p = 3 reproduced ; pass 2 on 2026-12-18 (run 275): no gap found; lift chain of LB11 tested on 450 random invariant lifts (p = 3, 5, 7); LB10 counts N = 88, 4524, 140692 for p = 11, 13, 17 (N and N/p even, no invariant matching); LB08 ranks for m = 18, 24 | sampled invariant lifts all have rank >= 2p^2 (low-rank invariant lifts unexplored: research); h_gamma(Q_11); literature paragraph not opened |
| 24c-2 | EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md (LB12 to LB14) | done | 2026-12-04 | blob f820a91131 (commit b225077) | no gap found; one wording clarification (sign of the reflections in LB13); kernel dimension 2 and lift ranks N + 1 reproduced for p = 3, 5, 7 ; pass 2 on 2026-12-18 (run 276, blob ddd67b7813): no gap found; LB13 conclusion also holds in the cases tested outside its hypothesis (Z/9, F_9, p = 5, 7 with any fourth form a + mb); LB14 chain and Fourier-charge version tested on non-invariant decompositions at p = 3 (min of sum s_i r_i is 9 = N) | proof of LB13 for Z/9 or general odd side (only observed); Fourier-charge version at p = 5 (F_16) |
| 24c-3 | EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md (LB15, LB16) | done | 2026-12-04 | blob 178f801b6e (HEAD 352425a) | no gap found; LB15 confirmed on the complete kernel for p = 3 (33 spaces) and p = 5 (9 spaces); two remarks ( ; pass 2 on 2026-12-18 (run 276, blob c4ee33b6e4): no gap found; complete kernel at p = 7 for all 18 spaces with |P| = 2 and at p = 5 for all 33 spaces: W-W block in span(J) and selected block zero on every kernel basis element; LB16 ranks also for composite odd p | minimum for |P| = 3 (research question, proof method fails there); asymmetry of kernel dimensions for the split 14|23 (not claimed by the note) | <= 2 is needed by the proof: controls with |P| = 3; centralizer without splitting field) | is the minimum still (N+1)/2 for |P| = 3; complete kernel at p = 7 |
| 24c-4 | EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md (LB17, LB18) | done | 2026-12-04 | blob dbd7868add (HEAD 352425a) | no gap found; pass 2 on 2026-12-18 (run 277, same blob): no gap found, LB17 distributions for all 511 directions and three placements recomputed from the complete kernel of mu on Lambda^2(S0 + E), LB18 by direct ranks of H + A^B (all 30 kernel elements with A in U, 3000 with D cap U = 0); pass 1: all finite data of LB17 (p = 3 complete, three p = 5 directions) and LB18 reproduced by an independent implementation | ten exceptional directions keep [4,5] (MinRank on a 176-dimensional affine space: research); p = 5 directions recomputed only in pass 1; Z3 runs and walks are not evidence |
| 24c-5 | EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md (LB19 to LB21) | done | 2026-12-04 | blob 8570093ad5 (HEAD 2c42f4e) | no gap found; pass 2 on 2026-12-18 (run 277, same blob): no gap found, "gamma_2 determines K" exhaustive over all 2^28 bivectors of F_2^8 (and dimension 6; false in dimension 4, consistent with the text), steps of LB20 on random K, planted and negative controls for the relative one-product solver; pass 1: every finite datum (ranks of mu_j, equation (1) on all 255 + 10,795 + 97,155 subspaces, the 13 / 43 / 42+1 cases of LB21) reproduced by an independent C program | recompute the 43 (J, C) cases with the Python solver of pass 2 (audit_lb_phase_c_05_pass2.py `solver`) |
| 24c-6 | EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md (LB22 to LB24) | done | 2026-12-04; pass 2 2026-12-18 | blob ae02d832a3 before the auditor remark (HEAD 2c42f4e); pass 2 blob 76738374f9 | no gap found; all 10,795 planes of LB23 reproduced (sole survivor span(f_0,f_1), dim 46, fiber 659); exceptional plane and the 28 slices of LB24 reproduced; one remark (uniform proof of LB24 for all groups) ; pass 2 on 2026-12-18 (run 278): no gap found; positive and negative controls for LB22 and the K_J test on planted rank-six lifts (n = 12); sigma(Q'') >= 2 confirmed without Theorem M (complete kernel, 65,535 quadrics) | a planted form with gamma_2 = 0 not divisible by a variable and with QAB != 0; sigma(Q') >= 3 independently of Theorem M |
| 24c-7 | EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md (LB25, LB26) | done | 2026-12-04; pass 2 2026-12-18 | blob fd01ed74a4 before the auditor remark (HEAD dbc3354); pass 2 blob a25c116ded | no gap found; structural lemma confirmed on all 788,035 subspaces; the whole enumeration re-implemented independently, all counts reproduced (5004, 1788, 9,550,572, 384, 0), final test strengthened to T_a in W.B; certificate, (rho, r) table and rank-two lemma checked; one clarification (gamma_2(lB) = 0 for a cubic) ; pass 2 on 2026-12-18 (run 278): no gap found; the hand step "B inside P_a, image of B_j is d_j" machine-checked on the complete solution space for all 1029 (a, L_a); LB26 first paragraph tested on lifts | kappa = 4 or 5 open (research); nothing specific for LB25 >= 4 short of a human reading |
| 24c-8 | EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md (LB27, LB28) | done | 2026-12-04 | blob bd9691dcbe before the auditor remark (commit 2b2c46b) | no gap found; every count used by LB28 reproduced by an independent C program (106812 maps, 36 / 72 survivors, 1179576, 7488, 36, 36, 0); positive controls pass; two clarifications ; pass 2 on 2026-12-18 (run 279, blob b168bcd6e8): no gap found; Step 3 decided a second time without quotients (membership in W F0 + W G0 + L Lambda^2 W, 7782 records x 7 slices, all verdicts equal), planted controls for the membership routine (100800 of 100800), the count 3624250608 reproduced | nothing specific; Step 3 in the second formulation covers the 7488 + 36 relevant classes and a sample, not all 1179576 |
| 24c-9 | EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md (LB29 to LB31) | done | 2026-12-04 | blob 0abacc1f08 before the auditor remark (commit 2b2c46b) | no gap found; missing derivation of P T_i = a_i P C_0 supplied; all finite data reproduced (215 / 176 / 160781, spectra, 7914, rank 81); LB29 conditional on the cited classification of alternating pencils over F_2, confirmed by brute force for n = 4, 5 only ; pass 2 on 2026-12-18 (run 279, blob 2d03068564): no gap found; LB29 tested without the classification on 455,848 independent quadruples from pencils outside the block family (all pairs on a 4-space, random small-rank pairs; support 8 attained, never exceeded; 50,489 without a rank-two element); LB30 identity exact on 636 shapes (t = 3, 4) and triple products zero on 12,317 kernel quadruples | LB29 case 2 still conditional on the cited classification in dimension 9 (needs a human reader of Scharlau / arXiv:1406.3163, or block family completeness for n = 6 in C, or a classification-free proof); finite data of pass 1 not recomputed in pass 2 |
| 24c-10 | EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md (LB32, LB33) | done | 2026-12-04; pass 2 2026-12-18 | blob 2162ffc2c2 before the auditor revision (HEAD 4d7b3f7); pass 2 blob b913ed3 (shallow clone) | gap repaired: the archived zero-pair test saw 3 of 7 planes (counts 3465 / 3636 / 603 are 3411 / 3456 / 837); ten untested dimension-three projected spaces (two whole orbits) excluded by a supplementary run; conclusion unchanged; hand arguments: no gap found; 7914, 108, 12 orbits, c = 0 orbit, 8707 / 60 / 2574 reproduced ; pass 2 (run 280): no gap found; graph stage for ALL 30085 four-dimensional records and the final systems reproduced by an independent script (280 triples, 52 (space, h), 6 orbits / 270 pairs, 952 lifts, 7616 systems all inconsistent; 120 planted controls consistent) | pass 1 items closed; left: planted control for the graph-stage kernel equation; the prefilter count 8707 is still from cover.cpp (no longer needed for the exclusion) |
| 25a | R034_GENERALIZATION_01.md (LB34; 70 lines) | done | 2026-12-04; pass 2 2026-12-18 | blob 6c40917d4e before the auditor revision (commit 7908c89); pass 2 blob 32cf93c (shallow clone) | no gap found; identity (1) re-derived (24-term table appended) and verified for p <= 13, all r, s; decompositions reproduced for p = 5..31; witness statements of Step 1 reproduced; remark: valid for every odd modulus >= 5 ; pass 2 (run 280): no gap found; second implementation, every odd modulus 3..33 (all r, s), failure for even modulus located (J reindexing), decomposition and count for odd n up to 61 and n = 101, lift half-rank reproduced for p = 5..31 | pass 1 item closed (half-rank); left: analysis.txt, the derived second witness of Step 1 |
| 25b-1 | R034_GENERALIZATION_CLAUDE_01.md sections 1 to 4 (criterion R035, p = 5 enumeration) | done | 2026-12-04; pass 2 2026-12-18 | blob 0a61b7b645 before the auditor revision (HEAD d2566af); pass 2 blob 8fc0674 (shallow clone) | no gap found; Proposition verified by full expansion on 300 pairs; independent criterion code agrees with r351.c on (1,2), (2,2); table row 2 re-run; two MINOR notes (informal hypothesis of the ceil(p/m) bound; table counts tuples, P' = 0 included) ; pass 2 (run 280): no gap found; all three rows of the section 4 table reproduced by an independent C program, rows 1 and 3 also by re-running r351.c | pass 1 item closed; left: the searches of section 2 (evidence only) |
| 25b-2 | R034_GENERALIZATION_CLAUDE_01.md sections 5 to 11 (problem (star), linear lower bound, five-row gadget R040, hub and spokes R041) | 2026-12-04; pass 2 2026-12-18 | 2026-12-04; pass 2 blob 8fc0674 (shallow clone) | blob cc6278ade4 before the auditor revision (HEAD 3ea667c) ; pass 2 (run 281): no gap found; (1,2) impossible at p = 7 confirmed exhaustively without a solver and proved by hand for all p >= 7 (Proposition A of the audit file, uses two lines only); R041 exhaustive at p = 5, 7 (all gamma, V, T; hypothesis needed and sufficient in 2384 configurations); section 9 enumeration claim c = e = -3b/2 reproduced at p = 7, 11, 13; section 10 by a second implementation (875 triples, invariant remainder) | pass 1 items partly closed; left: (2,3) SAT at p = 7 and the UNKNOWN entries of section 6, 'character twists' clause, 550 third products and greedy 85 % of section 11 | | SAT data of section 6 at p = 7, 11 not reproduced; 'character twists' clause |
| 25b-3 | R034_GENERALIZATION_CLAUDE_01.md sections 12 to 14 (R042, R043, R044: full decompositions, extra hubs, tiles) | done | 2026-12-04; pass 2 2026-12-18 | blob 7324541474 before the auditor revision (HEAD e2b1d73); pass 2 blob 8fc067437a (shallow clone) | no gap found; six stored witnesses multiplied out by an independent verifier; all other values of R042, R043 re-obtained by an independent implementation; maximum packings confirmed exactly; tiles confirmed (exhaustive for N <= 44); one MINOR wording note; by-product: 346, 518, 656 products at p = 29, 37, 41 (R043: 347, 519, 658), witnesses in audits/witnesses/ ; pass 2 (run 282): no gap found; correction ranks 15, 53, 71 of the r376 checks reproduced with the author's representatives; tiles decided exhaustively (exact cover, no solver): lambda = 3 exactly N = 5, 8, 11, 17, 20, 32, 44, 59, 68 up to 68 (none for 47 to 65), lambda = 2 exactly 5, 8, 11, 20, 35, 44; bound of the proof of R044 tested literally at seven primes; by-product: NEW tiles for lambda = 3: N = 80 (m = 26, coefficient 27/80) and N = 122 (m = 40, coefficient 41/122 = 0.33607 < 23/68), the only ones for 71 <= N <= 125 (note appended to the proof file; registry not edited) | pass 1 items closed; left: tiles for lambda = 3 with N >= 128 (the C program has 128-bit masks; N = 116 needed 67 million nodes); R052-type explicit correction count for the N = 80, 122 tiles; tables of sections 12, 13 only by pass 1 |
| 25b-4 | R034_GENERALIZATION_CLAUDE_01.md sections 15 to 27 (rows <= monomials, sporadic six-row gadget, F017 to F021, line picture, star lemma) | done | 2026-12-04; pass 2 2026-12-18 | blob 510ebe3cbc before the auditor revision (HEAD 626f592); pass 2 blob 8fc067437a (shallow clone) | hand arguments: no gap found; ERROR in a data statement of section 17 (closed form covers five rows at p = 29, not four), annotated, no consequence; three MINOR (wording in 20; misprint 333 015 in 23; r386.py skips 66 / 114 four-monomial configurations at p = 7 / 11, all connected configurations re-enumerated, conclusions unchanged); tables of 16, 17, 23, 25 and p = 7 of 24 reproduced ; pass 2 (run 282): no gap found; scope: sections 15, 26, 27 rederived; line picture, star lemma and the criterion in terms of points and edges confirmed for EVERY linear form l at p = 5 (lambda = 2, 3, 4; 5.2 million (P, l), 26 million criterion cases); support bound confirmed under the two exclusions of the run 22 remark (false without them: 912 cases); section 24 lines p = 11 (both lambda) and p = 7, lambda = 3 reproduced | sections 16 to 23, 25 only by pass 1; table of section 15 still not reproduced independently; SAT runs (no solver) |
| 25b-5 | R034_GENERALIZATION_CLAUDE_01.md sections 28 to 32 (R045 to R049: kernel re-choice of linear parts, SAT records, LB34 minus one for 7 <= p <= 43) | done | 2026-12-04 | blob 9420007798 before the auditor revision (HEAD 732f13b) | no gap found; all 16 stored witnesses verified by an independent verifier; inaccurate description of the corrections of the 48-product witness in section 29 annotated (no consequence); three MINOR (blank dim K, scope of UNSAT, dangling p = 11 file name and row sets without stored witness at p = 7, 11, 17); four-monomial change of section 32 made explicit and confirmed for p = 7, 13, 19, 31 ; pass 2 on 2026-12-19 (run 283, blob 3e45643): no gap found; UNSAT lines decided without a solver: p = 5, r = 1 exhaustively (0 solutions among all kernel choices, 7.6 s in C); p = 7 'no single row' by linear algebra (also p = 11, 13); p = 7 pairs: {0,1}, {3,5} work, 10 pairs impossible, 9 undecided | still unreproduced: r = 3 UNSAT at p = 11, r = 2 UNSAT at p = 7 lambda = 3, nine pairs at p = 7 ((0,3) (0,4) (0,5) (1,3) (1,4) (1,5) (2,3) (2,4) (2,5)), pairs and triples at p = 11, 'three monomials UNSAT' of section 32; scripts audit_r034_claude_sec30_pass2.py / .c |
| 25b-6 | R034_GENERALIZATION_CLAUDE_01.md sections 33, 34 (R050: LB34 minus one for every prime p >= 5) | done | 2026-12-04; pass 2 2026-12-19 | sections as of commit a54418b; pass 2 blob 3e456433cd (HEAD c3359d1) | no gap found; both proofs redone term by term; constructions with the displayed corrections expanded for all primes 7 <= p <= 97 (and odd composite n prime to 3: primality is not used) ; pass 2 (run 284): no gap found; both theorems re-proved by a computation with formal indices that does not depend on p (every odd n prime to 3); expansion for all 51 such n up to 160; remark: the section 34 construction also works at n = 5 (12 products); "three is UNSAT at p = 7" of section 32 confirmed exhaustively without a solver, all rows free (also p = 11, 13) | "six or fewer UNSAT" at p = 11 only reproduced up to three changed coefficients: write a C version of audits/scripts/audit_r034_claude_sec32_delta_pass2.py (K at p = 11 has 8 / 48 / 217 elements of weight 1 / 2 / 3; weights 4 to 6 by meeting in the middle); the enumeration has no second implementation |
| 25b-7 | R034_GENERALIZATION_CLAUDE_01.md sections 35 to 39 (R051, R052: explicit corrections for the five-row gadget and for tiles; table of section 38; F022) | done | 2026-12-04; pass 2 2026-12-19 | blob 403e36d309 before the auditor revision (HEAD d952eb7); pass 2 blob 4a5493f58a (HEAD e591947) | no gap found; both block lists rederived; decompositions with exactly the displayed corrections expanded (N = 5 for all primes <= 67, N = 8, 11, 17, 20, N = 68 at p = 229, 233, 307); table recomputed, five witnesses p = 47..67 verified; one MINOR wording note ; pass 2 (run 285): no gap found; block list of section 37 typed again and compared with an independent residual for all eleven tiles (three primes each); flattening rank = number of distinct classes everywhere (grouping is optimal in its shape); R052 rows computed for N = 32, 44, 59, 80, 122 (N = 122: 41/122 p^2 + 236 p + 161, p > 354); reading note: R052 values are above (p^2+1)/2 for small p (N = 68: up to p = 907) | SAT reports of sections 37 to 39 still unreproduced (p = 7, r = 2; p = 13, r = 4: beyond the enumeration of run 284); literal expansion of the new tiles only at J = 1 |
| 25b-8 | R034_GENERALIZATION_CLAUDE_01.md sections 40 to 43 (R053 to R056: one orbit product, P' a monomial, at most three monomials in P) | done | 2026-12-04; pass 2 2026-12-19 | blob 5cdad04b0e before the auditor revision (commit fefab9c); pass 2 blob 97ea964949 | no gap found; R054, R055(a), R056 rechecked case by case, table of six assignments rederived; two MINOR (false sentence "three distinct lines" in Case S, conclusion unchanged; two missing lines in case (1,0) of section 43) completed; exhaustive independent test with the literal criterion: all lambda for p = 5 to 17, selected lambda to p = 31 ; pass 2 (run 286): no gap found; Lemma 1 tested on its own (union-find against elimination, 0 disagreements, p = 5 to 17); the counts are proved for all p >= 5 (Propositions C, D of the audit file: 12, 18, 24 times (p-1); harmonic 14 + 2, 20 + 2); exact row sets of every case asserted on every configuration; heredity R055 (c) follows for share3 | pass 1 leftovers closed; left: r398 to r404 never run; one-row claim of cases (2,0), (0,0) of section 43 machine-checked only to p = 17; registry wording of R055 (c) still says conjecture (research session may update) |
| 25b-9 | R034_GENERALIZATION_CLAUDE_01.md sections 44 to 52 (R057 data, R058: single product with two monomials on each side, both pairs sharing) | done; pass 2 done | 2026-12-04; pass 2 2026-12-19 | blob a9f375f701 before the auditor revision (commit 0b479f8); pass 2 blob e0198ca7d5 | no gap found; R058 redone sub-case by sub-case; two MINOR missing lines completed (e = 0 in Step 2 case (2); [ca] != [db]); sharpening: the joined component has at most one row; all data of sections 44 to 51 reproduced independently (half counts: three representatives), p = 5 to 19 ; pass 2 (run 287): no gap found; R058 re-read (not rederived); R057, (C1), (C2) on all configurations at p = 23, 29, 31, 37; section 46 counts reproduced; hill climbing of 46, 47 replaced by exhaustive enumeration (P' = m0: all valid P, |P| <= 8 at p = 7, <= 5 at p = 11; |P'| = 2, |P| = 3 at p = 5 to 13) | |P'| = 3 and |P'| = 2 with |P| = 4 (section 47) never enumerated; the counts 36(p-1), 32(p-1), 4(p-1) of mode C have no proof; R058 rederived from scratch only once (pass 1) |
| 25b-10 | R034_GENERALIZATION_CLAUDE_01.md sections 53 to 60 (R059: R057 for all primes) and the data paragraph of 61 | done; pass 2 done | 2026-12-04; pass 2 2026-12-19 | blob c76999ed51 before the auditor revision (commit ebcd2a0); pass 2 blob 2c99e7bdde | gap repaired: Step 1 of section 60 omitted one case of partner class 3 (types SA, SB; impossible, argument supplied); three MINOR (Lemma E proves only equal types; section 59 reduction superseded; wording of classes 2, 4); Lemmas Z, E, M, Steps 1 to 3 and all counts of sections 54, 57, 59 confirmed exhaustively, p = 5 to 17 ; pass 2 on 2026-12-19 (run 288): no gap found; all hand steps rederived (the pass 1 gap found again independently, repair confirmed); Steps 2, 3 asserted as exact span statements and Lemmas Z, E, M, Step 1 on every configuration for p = 5 to 31 and p = 3 | whether R059 needs p >= 5 at all (Steps 1 to 3 do not; depends on R058); one-row counts 24(p-1), 24(p-1), 48(p-1) are observed, not proved |
| 25b-11 | R034_GENERALIZATION_CLAUDE_01.md sections 62 to 65 and the Lemma of 66 (R060, R061, R062) | done; pass 2 done | 2026-12-04; pass 2 2026-12-19 | commit ebcd2a0 plus the auditor revision for 53 to 60; pass 2 blob d4b403d2cb | gap repaired: 'Groups U, V' of section 63 is false for Gamma_W = W (counterexample), R061(a) completed for full W-sets; R060, R061(b), R062, lemma of 66: no gap found; all statements confirmed on all 2^(4p-2) sums P, p = 5, 7 ; pass 2 (run 289): no gap found; everything rederived by hand before reading (run 26 repair confirmed); R060 sharpened to an exact row count (unit criterion) and tested as an equality; section 66 data reproduced (text counts are per six representatives: 10 per kind for one m0); all P with at most 4 sharing monomials at p = 11, at most 3 at p = 13, 17; random large P up to p = 23 | r424, r425 not read; histograms of section 65 not reproduced as such; for |P| >= 5 at p >= 11 only random; |Gamma_W| = 2 gives one row in all cases seen (unproved) |
| 25b-12 | R034_GENERALIZATION_CLAUDE_01.md sections 66 (data), 67, 68 (R063: monomial P', at most two rows unless lambda is harmonic) | done; pass 2 done | 2026-12-04; pass 2 2026-12-19 | blob da5e77b28d before the auditor revision of run 27 (HEAD 127afd4); pass 2 blob 66b3cbb89a (HEAD f5e4769) | no gap found; two minor points written out; R063 independent of the false paragraph of section 63; exhaustive test for |Gamma_W| = 1, 2 at p = 5, 7, 11 ; pass 2 on 2026-12-19 (run 290): no gap found; R063 rederived in translation coordinates; exact set of covered rows for Gamma nonempty, Delta empty proved and appended (|Gamma_W| >= 2: only d(m0); |Gamma_W| = 1: explicit list; three rows iff slope of the diagonal is 1/2, 2(p-1) products per assignment); verified as an equality of row sets, exhaustive p = 3, 5, 7, sparse exhaustive p = 11, 13, 17, random p = 19 to 31 | pass 1 leftovers closed (one row for |Gamma_W| = 2 is proved); nothing specific; the same coordinates could give exact row sets for R061(a) |
| 25b-13 | R034_GENERALIZATION_CLAUDE_01.md sections 69 to 73 (data of 69 to 71, reduction of 72, R064: normal form of P for P' = s(x+y) of two types) | done; pass 2 done | 2026-12-04; pass 2 2026-12-19 | blob d9300f0a70 before the auditor revision of run 28 (HEAD 2f826be); pass 2 blob 34c51ccf21 before the auditor note of run 291 | no gap found; R064 rederived from scratch and confirmed completely (kernel of P -> Tr(P P') has dimension (7p-1)/2 and equals the R064 span, every position and group assignment, p = 5 to 23); tables of sections 70, 71 reproduced up to a uniform factor 2; three minor remarks ; pass 2 on 2026-12-19 (run 291): no gap found; R064 rederived by hand, holds at p = 3 too; section 69 hill climbing replaced by exhaustive enumeration (all binomials P', all valid P, |P| <= 4 at p = 5, 7, |P| <= 3 at p = 11): at most 2 rows for |P| >= 2 modulo P -> P + P'; MINOR: literally P = m + P' (|P| = 3) covers 3 rows for harmonic lambda, sentence of section 69 annotated; new: normal form for the one-type binomial s(x + x'), kernel dimension (9p-3)/2, proved by hand and confirmed as an equality of spaces p = 3 to 13 | pass 1 leftovers closed (section 69 exhaustive at small size; one-type normal form now in the Auditor note of run 291) ; left: row bound for the one-type normal form (data: 2, and 1 for |P| >= 2) and a normal form for disjoint binomials (kernel dimension not constant): research; a human should read the Proposition of the run 291 note, it is new text by the auditor ; factor 2 of the tables of sections 70, 71 unexplained |
| 25b-14 | R034_GENERALIZATION_CLAUDE_01.md sections 74 to 80 (lemmas of 74, 75, 77; R065; R066) | done; pass 2 done | 2026-12-04; pass 2 2026-12-19 | blob e787999d02 before the auditor revision of run 29 (HEAD f31d7ab); pass 2 at commit 26367bd (sections unchanged since pass 1 apart from auditor notes) | R065 and the lemmas: no gap found (the normalization by g^-c of section 75 is correct); R065 extended by the auditor to \|sigma\| = p - 1 (remark with proof); R066: gap repaired (the proof excluded sx, sy from P, the statement does not; case of exactly one of them supplied; bound 2 confirmed on all L at p = 5); the 'mixed' row of section 80 not re-run ; pass 2 on 2026-12-19 (run 291): no gap found; lemmas of 74, 75, 77, R065 and R066 (eps = 0, both parts nonempty) rederived by hand; independent script: R065 as an equality of spaces for all C at p = 5, 7 (histograms identical to pass 1) and sampled at p = 11, 13; R066 rows <= 2 for every L at p = 5 and |L| <= 3 at p = 7, <= 2 at p = 11 | paper: does papers/upper_bounds_Qp.tex quote R066 with x, y allowed in L (item 29) ; pass 2: R066 for eps = 1 and for one empty part of L, and the run 29 repair, were tested but not rederived by hand |
| 25b-15 | R034_GENERALIZATION_CLAUDE_01.md sections 81, 82 (equation of the mixed form; finite-support lemma) | done; pass 2 done | 2026-12-04; pass 2 2026-12-19 | same blob as 25b-14; pass 2 blob 65f01f86ad (HEAD e23f74e) | no gap found; equation verified on the formal kernel (15 000 samples); ERROR in a data sentence of sections 80, 81 ('mixed: at most 1 row' fails at harmonic lambda: p = 7, lambda = 2, sigma = y_1, L = {z_5}), annotated; consistent with R067, R071 ; pass 2 on 2026-12-19 (run 292): no gap found; matches of B_c(t) rederived; Lemma of 82 tested on the exact beta-support for all (C, L_Y) at p = 5, 7 and sampled p = 11, 13, 17; new proposition (proved): beta = all ones is a solution iff L_Y minus y is g^{-C} y or its complement, so in the fully coupled case the support is all of Y in that family | fully coupled, L_Y larger than g^{-C} y: support <= |C| + |L_Y| + 1 is data only (a proof would extend the Lemma); data of section 81 (r435.py) not re-run |
| 25b-16 | R034_GENERALIZATION_CLAUDE_01.md sections 83 to 98 (data of 83 to 97; R067) | done; pass 2 of section 98 done | 2026-12-04; pass 2 2026-12-19 | blob d2431a9ade before the auditor revision of run 30 (HEAD c97b5d7); pass 2 blob 65f01f86ad | R067 for l not in {x, y}: no gap found; all spans, units and rows of the proof confirmed in every configuration at p = 5, 7 (all lambda), p = 11 (lambda = 2, 3); gap repaired: the case l in {x, y} (allowed by R064 and by the registry wording) is not covered and the unit clause is false there; auditor remark with proof (units K_0 and [sigma x y], at most one row); two MINOR steps written out; the nine displayed product systems of sections 85 to 91 reproduced ; pass 2 on 2026-12-19 (run 292, section 98 only): no gap found; every case rederived by hand (the eps = 1 S-group step checked against coinciding S^2 X classes); R067 with the run 30 remark tested as one exact statement (unit set, dimension, rows by the line map) for all l in X u Y: exhaustive p = 5, 7, 11, 13, sampled p = 17, 19, 23 | searches of 83 to 95 still not re-run (pass 2 did not touch sections 83 to 97 beyond the counts implied by R067); the manuscript statement of R067 (item 29) |
| 25b-17 | R034_GENERALIZATION_CLAUDE_01.md sections 99 to 106: R068 (101), R069 (103), R070 (105), R071 (106) | done; pass 2 done | 2026-12-04; pass 2 2026-12-19 | blob 0dc6b907a1 before the auditor revision of run 31 (HEAD 97cbffd); pass 2 blob 7c1050848b | R069, R070, section 102: no gap found; R068: no gap for x not in L_X, false for x in L_X (counterexample L_X = {x, x-e}; hypothesis annotated); R071: gap repaired (subcase l = x-e, m != y-c missing from the nine types; x or y in L not covered: L = {x, y} has the second unit [sigma x y], so the unit clause needs L != {x, y}; row bound true for all 2-subsets); all units confirmed in every configuration at p = 5, 7 (lambda = 2, 3), partly p = 11 ; pass 2 on 2026-12-19 (run 293): no gap found; all proofs rederived (nine no-chain types of R071 by hand); R071 with the run 31 hypotheses tested as one exact unit-set statement on the joint yzw-span for all 2-subsets L: exhaustive p = 5, 7, 11, sampled p = 13, 17; R068, R070 on exact group kernels (p <= 17); two MINOR additions (sharper support set for R070 (b), proved; V_X = V_Y, U_X = U_Y and a dimension formula in R071) | p = 13 exhaustive data of section 102 only sampled; X-group solution space has dimension <= 3 in all data (file bound |L_X| + 3): no proof; manuscript thm:mixed2 (item 29) |
| 25b-18 | R034_GENERALIZATION_CLAUDE_01.md sections 107 to 116: R072 (110), R073 (113), R074 (114), R075 (115), R076 (116); data of 108, 109, 111, 112 | done; pass 2 done | 2026-12-05; pass 2 2026-12-19 | blob 74064c6d23 before the auditor revision of run 32 (HEAD 036e415); pass 2 blob e7b05fd1c0 | R073, R074, R075, R076: no gap found (R074, R076 also for x in L); R072: no gap for x not in L_X, false for x in L_X (L_X = {x}, {x, x-2e}; hypothesis annotated); conjecture of section 109 false as worded when x, y in L (L = {x, y, g^{-2d}x}, eps = 0, harmonic lambda: two rows); needs x, y not in L ; pass 2 on 2026-12-19 (run 293): no gap found; proofs of 109, 113 to 116 rederived; R074, R076 as exact unit-set statements for all C, 2 <= |C| <= p-2 (p = 5, 7 exhaustive; 11, 13 sampled); new proposition (proved): the excluded case k = p-1 of R076 also has the single unit K_0 for every nonempty proper L in one group; section 108 as an exact unit-set statement for all 3-subsets L (p = 5, 7 exhaustive; 11, 13 sampled), new two-unit family eps = 0, L = {a, g^d x, g^d y}, a in {x, y} (second unit [sigma x y], rows <= 1; data); table of section 112 (p = 7, |L| = 2) reproduced | proof of the new family and of rows <= 1 when exactly one of x, y is in L (|L| = 3); |L| = 4 data of section 109 never re-run; k = p-1 with L the whole group (data only); OPEN_PROBLEMS.md wording of the conjecture |
| 25b-19 | R034_GENERALIZATION_CLAUDE_01.md: any section added after 116 (none at HEAD 036e415) | done (nothing to audit) | 2026-12-11 | blob 8fc067437a (HEAD 3461595) | run 160: the last section of the file is still 116 (round 462); only auditor revisions follow it | reopen only if a section 117 appears |
| 26a | ORDER4_SUBRANK_NP_HARD_CLAUDE.md (R119; 125 lines) | done | 2026-12-05; pass 2 2026-12-19 | blob fea9bd91d3 before the auditor revision (commit da3af89, HEAD 2d72604) | no gap found; Theorem A confirmed exhaustively on a family with m(T) = 1 and full flattening ranks over F_2, F_3; remark: Remark A' holds over every field ; pass 2 on 2026-12-19 (run 294, blob e39be459c8): no gap found; Theorems A, B rederived; order 3 over F_2 with each factor free: no <min_f m_f + 1> on 801 tensors (51 not excluded by flattening ranks), Theorem B for k = 2 on 33 graphs; Hazan-Safra-Schwartz and Lee-Svensson-Thiery statements confirmed through a web reader; one MINOR note (k fixed in Theorem C (2)) | Chlebik-Chlebikova 95/94, 48/47 still unverified (paper not opened): needs a human or access; nothing else |
| 26b | NU_IND_NP_HARD_CLAUDE.md (R136; 146 lines) | done | 2026-12-05; pass 2 2026-12-19 | blob eccd24ef2a before the auditor revision (commit da3af89, HEAD 2d72604) | no gap found; nu_ind <= t and (= t iff satisfiable) confirmed by exact search on 39 formulas incl. the smallest unsatisfiable one; remark: three unstated facts in Lemma 2 ; pass 2 on 2026-12-19 (run 294, blob c0126472d8): no gap found; exact nu_ind by an algorithm independent of the counting argument (validated by the definition on small supports): 15 unsatisfiable formulas (8, 9, 10 clauses) all have nu_ind = t - 1, the value 47 of row R201 reproduced; interface with R201 consistent | unsatisfiable formulas not derived from the 8-clause one (needs a faster implementation); nothing else |
| 26c-1 | SUBRANK_PARAMETERIZED_CLAUDE.md (R210; 91 lines) | done | 2026-12-05; pass 2 2026-12-19 | blob dc4d5c5353 before the auditor revision (commit 346a6c1, HEAD 54dcacd) | no gap found; R210 confirmed on 300 random graphs; clean linear-bound version of Round 858 (c) appended ; pass 2 on 2026-12-19 (run 295, blob fd73113d08): no gap found; R210 rederived, Theorem A reread for unbounded order; exact Q(T_G) = alpha(G) over F_2 by complete search without Theorem A on 44 small graphs (3 vertices; 4 vertices with at most 3 edges except stars) | Chen-Ye and Yang statements still unverified (arxiv.org not readable in run 295); exact search for C_4, C_5 needs a smarter method |
| 26c-2 | SEGRE_SUBRANK_CLAUDE.md (R190, R191, R192; 133 lines) | done | 2026-12-05; pass 2 2026-12-19 | blob 732f405901 before the auditor revision (commit 346a6c1, HEAD 54dcacd) | no gap found; Q < 3 confirmed by complete search over F_2 and F_3 for both tensors; R192 reproduced independently (2 types; 192 labeled supports, not 60: convention) ; leg permutation needed in the Setting (annotated) ; pass 2 on 2026-12-19 (run 295, blob 4437f9a2b4): no gap found; R190, R191 recomputed by hand; Q < 3 for both tensors by complete search over F_4 and F_5 (new method, no normalisation of k; <2> counts agree with pass 1 over F_2, F_3) | R135, R172 (used by R192) if not audited elsewhere; cited border Q(<2,2,2>) = 3 not verified |
| 26c-3 | BORDER_SUBRANK_ORDER3_CLAUDE.md (F123, F124; 50 lines) | done | 2026-12-05 | blob ddce4dc89f before the auditor revision (commit 35d9161, HEAD 353533a) | no gap found; border Q(W) = 1 rederived (hyperdeterminant), Q(W) = 1 over F_2, F_3 exhaustively; private-index case rederived by Konig + closedness of slice rank; two annotations | cited values (border Q(<2,2,2>) = 3, GR(W) = 2) not verified from the sources; border Q(T_G) for C_5 PASS 2 (2026-12-19, run 296, blob 74bd3e4c4f, HEAD 41bb464): no gap found, no finding; orbit dimensions 8 / 7 (second route to border Q(W) = 1); GR(W) = 2 and GR(<2,2,2>) = 3 proved by hand and by point counts; border Q(<2,2,2>) >= 3 by an explicit combinatorial degeneration. Later: border Q(T_{C_5}) (research); KMZ and BCS97 15.30 still cited |
| 26c-4 | ORDER3_CONDITIONAL_CLAUDE.md (R201, conditional; 60 lines) | done | 2026-12-05 | blob 2e1386d9d8 before the auditor revision (commit d613722, HEAD 353533a) | no gap found in the conditional theorem; (H_F) open; nu_ind = 47 on the 104-cell instance confirmed in both directions; slice-deletion inequality proved in the auditor revision | R198 to R200, F102 to F104 not audited (COVER_RIGIDITY_CLAUDE, CLAUSE_GADGET_CLAUDE in the queue) PASS 2 (2026-12-19, run 296, blob 8898853702 before the second note, HEAD 41bb464): no gap found in the conditional theorem; one MINOR (smallest unsatisfiable formula not unique; nu_ind = 47 on three other 8-clause formulas); slice deletion tested with exact Q over F_2 (3600 pairs). (H_F) open |
| 26c-5a | MMN_N4_CLAUDE.md (R215 and rounds 881 to 885 (a); 130 lines) | done | 2026-12-05; pass 2 2026-12-19 | blob 67e8de0732 before the auditor revision (commit 4d00cbb, HEAD ca23ee4) | no gap found; determinant identity of R215 and the criterion of round 884 confirmed numerically; Dieudonne equality case over F_2, n = 3 confirmed exhaustively (14 spaces); three remarks ; pass 2 on 2026-12-19 (run 297, blob e6f25acdf6): no gap found; third proof of R215 appended (rank R <= n rank Phi' on rank-one matrices, no group theory); round 887 rank-7 observation reproduced; the values 5, 10, 16 of round 892 rederived as codim {XY = 0}; nu_ind(supp <3,3,2>) = 4 | KMZ (Q <= GR, Theorem 6.1) and Dieudonne still not read; SAT logs of rounds 885 to 888 not reproduced; R211 belongs to item 29 |
| 26c-5b | LEMMA_K1_CLAUDE.md (R207, R208; 111 lines) | done | 2026-12-05; pass 2 2026-12-19 | blob 4c503c2e75 before the auditor revision (commit 4d00cbb, HEAD ca23ee4) | R207, R208 (2), round 853 converse: no gap found (conditional on Lemma F); ERROR in R208 (1) first half ('X != 0: no group can be deleted keeping B, C' is false for |supp u| = 1; counterexample with 3 cells), corrected by annotation, later statements unaffected ; pass 2 on 2026-12-19 (run 297, blob 33dbc79aec): no gap found; K1 tested exactly at d = 4 over F_2: 2500 of 2500 tight degree-two supports with nu_ind = 2 have Q < 3 (2386 not forced by a flattening), 200 controls pass | K1 is still open (no proof); test limited to F_2, 4 values per coordinate, d = 4; a census or d = 5 would need a smarter search; data of rounds 851, 853 not reproduced; R150 in SLICE_STRENGTH_FQ_CLAUDE |
| 26c-6a | LEMMA_K_ACYCLIC_CLAUDE.md (item 18 log: forest rank fact, consequences; 117 lines) | done | 2026-12-05 | blob e7a3803fae before the auditor revision (commit f8064d8, HEAD 37047e9) | no gap found; forest rank = term rank tested over F_2, F_3, F_5; one MINOR (round 921 needs kappa_p = kappa_q) ; pass 2 on 2026-12-19 (run 298, blob d87602e9ed): no gap found; target statement without counterexample at d = 4 over F_2, F_3, F_4, F_5, F_7 (conditional on Lemma F, R143) | SAT data of rounds 919 to 924 not reproduced; nothing else unless item 18 is reopened |
| 26c-6b | LEMMA_K_GADGET_CLAUDE.md (item 19 log; 66 lines) | done | 2026-12-05 | blob 85404ed90f before the auditor revision (commit b19b1fd, HEAD 37047e9) | observations of rounds 927 to 929: no gap found; ERROR in the unregistered closing note of round 928 (d <= 4 base case false with one-cell groups: 212 acyclic tight supports with nu_ind = 2), annotated; remark: Hall condition of F121 automatic for two-cell supports ; pass 2 on 2026-12-19 (run 298, blob 80dcaec88d before the auditor note): no gap found; the 144 exceptional d = 4 supports have Q < 3 over F_2, F_3, F_4, F_5, F_7 (new complete search), 48 of them over every field (hand proof), term-rank condition in three directions refutes none | field-independent proof of Q < 3 for the remaining 96 supports (five classes, dims (4, 3, 4)); SAT data not reproduced |
| 26c-7a | ACYCLIC_REDUCTION_CLAUDE.md (R218; 64 lines) | done | 2026-12-05 | blob 96f2ce8bbc before the auditor revision (commit 085635a, HEAD ce07566) | no gap found; (ii) conditional on Lemma K and Lemma F; forest claim confirmed on all 262,864 admissible colourings of 40 small formulas ; pass 2 on 2026-12-19 (run 299, blob 9923ef4686 before the auditor note): no gap found, no new finding; unsatisfiable direction tested on the acyclic support from the definition (8-clause formula: nu_ind = 47 = t - 1; its 8 subformulas: nu_ind = t = 42) | nothing specific in this file; Lemma F (own rows) and Lemma K (open); the random part of audit_acyclic_pass2_unsat.py did not finish |
| 26c-7b | CLAUSE_GADGET_CLAUDE.md (R200; 87 lines) | done | 2026-12-05 | blob 9f97f1501c before the auditor revision (HEAD ce07566) | no gap found; Q(X) <= 2 confirmed by complete search over F_2, F_3, F_5, F_7, F_11; one wording remark (Step 2) ; pass 2 on 2026-12-19 (run 299, blob c582dd6496 before the auditor note): no gap found in R200; second proof of Step 3 (determinant factorisation); Q(X) <= 2 by complete search over F_q, q = 2, 3, 4, 5, 7, 8, 9, 11, 13, 16; ERROR in a remark of the closing section (slice cover number of an m-clause instance is not always t + m; counterexample with cover 13 = t + m - 1), annotated, R200 not affected | Q(T) <= 6 for the 13-cell tensor itself is still not tested by computer; any later text quoting cover = t + m |
| 26c-7c | COVER_RIGIDITY_CLAUDE.md (R198, R199, R202, R203; 121 lines) | done | 2026-12-05 | blob 0acfc13df1 before the auditor revision (HEAD ce07566) | no gap found; R198 exhaustive over F_2 (q <= 4), F_3 (q <= 3); two wording remarks ; pass 2 on 2026-12-19 (run 300, blob 6d446417eb before the auditor note): no gap found, no new finding; R198 rederived as a Hadamard product statement (dim(U * V) >= dim U + dim V - q, equality only for coordinate subspaces) and confirmed exhaustively, degenerate leg vectors included, for q <= 6 over F_2, q <= 5 over F_3, q <= 4 over F_4, F_5, F_7, F_8, q <= 3 over F_9; R202 pattern and R203 identity tested on full solution spaces of (*) over F_2, F_3, F_5 | r826_glue.py still not reproduced (needs pysat; its counter r202ok tests the R198 partition only); a field-free direct proof of the Hadamard form would give a second proof of R198 |
| 26c-8a | ADDITIVITY_VALUE_CLAUDE.md (strategy note, round 517; 27 lines) | done | 2026-12-05 | blob 31cc420bc8 before the auditor revision (commit 8418793, HEAD 3781883) | no gap found; the file contains no proof, its factual statements are correct as quoted ; pass 2 on 2026-12-19 (run 300, blob de31d0ece6): no gap found; one MINOR (t = Theta(m) is the registry statement for R007 only; for R082 not checked, conclusion of G2 independent of it) | size of t for the R082 instances (anchor R080), only if the note is ever quoted |
| 26c-8b | TERM_RANK_F2_CLAUDE.md (R224, R225, R226, R227; 146 lines) | done | 2026-12-05 | blob 3d32929122 before the auditor revision (commit 3781883 = HEAD) | no gap found; R225 conditional on R220 (not audited); R226 exhaustive for 3 x 3 x 3 over F_2; three wording remarks ; pass 2 on 2026-12-19 (run 300, blob 4c79b3e91a before the auditor note): no gap found, no new finding; char-2 Cauchy-Binet verified as a polynomial identity over F_2 (up to q = 3 in 4 x 4 x 4 with three maps, q = 4 single leg, orders 4 and 5); R226 on 24000 planted sparse tensors, q <= 5 | literature of Remark (4) still UNVERIFIED (web fetch of arXiv not permitted in the unattended run): a human should check Amanov-Yeliussizov Theorem 1.2, Proposition 3.6, Remark 3.4; SAT data not reproduced |
| 26c-9 | papers/term_rank_char2.tex against TERM_RANK_F2_CLAUDE.md (163 lines) | done | 2026-12-05 | b6251f7 (HEAD b182ebc) | no gap found; compiles (7 pages); Lemma 2.1 with signs tested for even d over F_3, F_5; Proposition 7.1 rederived and tested; one wording remark (Theorem 6.2) ; pass 2 on 2026-12-19 (run 301, blob be77fd5ea7 before the auditor revision, 195 lines): no gap found; Section 5 added after pass 1 (thm:charp, prop:groupalg) rederived, identity of thm:charp verified over Z and mod p (p = 2, 3, 5) with controls, thm:nu1 exhaustive over F_2, F_3, F_4, F_5, F_7, F_9; misprint 'agree with p' corrected in the tex; compiles (9 pages) | the committed PDF was not rebuilt; novelty against Glynn 1998 (now also for thm:charp); AY Theorem 1.2, Maillet, Paige, Hall-Paige not opened; is the threshold p - 1 of thm:charp needed (open, research) |
| 30a | papers/subrank_complexity.tex Appendix B (current proof of Lemma F), slice 1: lines 185 to 286 (B-diag, rules, B-red, B-struct, B-share, B-prop, B-seg, first half of B-walk, B-rankone) | done | 2026-12-05 | 76e0943 (blob aa65837) | no gap found; MINOR: invariant of S(Z,X) not verified for I in the singleton induction (comment line added to the tex) | second half of B-walk goes with slice 2 |
| 30b | Appendix B slice 2: lines 287 to 374 (Section B.4: free cycles, one path, no cross contact, cross contact, killers, G4) and the second half of B-walk | done | 2026-12-05 | b844278 (before the auditor comment line) | no gap found (local statements, under the standing hypotheses (P1) to (P5) of B-many); four wording MINOR as one tex comment; B-killer(a) last sentence too strong as a pattern statement (occurs only with a never-picked cell of o, no consequence); tests at d = 3 (600 supports) and a d = 4 sample | G4 two-group shape and killers never exercised at d >= 4: targeted generator; negative control for the R1 test on non-tight obstructions |
| 30c | Appendix B slice 3: Section B.5 (j-cell protection, owner cycles, 2-cycles with children), lines 377 to 397 | done | 2026-12-05 | blob ed6c55df02 (HEAD 317b781), before the auditor comment line | no gap found (local statements; compatibility of the requested orientations is slice 30d); four wording MINOR as one tex comment line; d = 3 complete, d = 4 all-rank-2 patterns on 6000 supports; both non-tight obstructions seen as negative controls | cycles of length >= 4 with children (d >= 5); requests from unpicked cells in B-cons(c) |
| 30d-1 | Appendix B slice 4a: Lemma B-many(a) (statement and proof: walks (W1), (W2), (W3), (W3')), Lemma B-cons, Lemma B-killsib | done | 2026-12-05 | blob ed6c55df02 (HEAD 317b781), before the auditor comment lines of run 43 | no gap found (B-cons(c) and the last sentences of B-cons rely on B-many(b),(c): slice 30d-2); four wording MINOR as one tex comment line; (W2) reached by a targeted family (768 walks), killers 576 times at d = 3 | killsib(c) has no direct test; killers at d >= 4 seen only 12 times |
| 30d-2 | Appendix B slice 4b: Lemma B-many(b),(c) with proofs (b0) to (b4), the final verification after the lemma, and the forward-reference scheme (i) to (vi) of B.0 | done | 2026-12-05 | blob f1cabdcb81 (HEAD 3c64a7c), before the auditor comment line of run 44 | no gap found; scheme (i) to (vi) not circular (rank-2 picks are functions of the pattern); two wording MINOR and two remarks as one tex comment line; (b0) to (b2) and 'every allowed combination of rank-2 picks extends' asserted on all d = 3 patterns, a d = 4 sample and the (W2) family; Appendix B now read completely once, no gap in any slice | the killer-sibling case of (b0) / B-killsib(c) never occurred in a test (needs a targeted d = 4 family); literal implementation of (R1) to (R3) as an algorithm; SAT verification for d <= 6 not reproduced |
| 26c-10a | R034_GENERALIZATION_02.md (fixed-pure-seed obstruction; 16 lines) | done | 2026-12-05 | blob 10a224f51e (commit ce349e2, HEAD f14e734) | no gap found; image dimensions 62, 74 and rows [0,1,2] reproduced ; pass 2 on 2026-12-19 (run 301, same blob): no gap found; row condition rederived; support condition tested on 2000 random pure seeds (p = 5, 7; lambda = 2, 3, 5), 0 violations | nothing specific |
| 26c-10b | R034_GENERALIZATION_03.md (LB35, LB36, LB37; 55 lines) | done | 2026-12-05 | blob 0495634fe8 (commit ce349e2, HEAD f14e734) | no gap found; LB35 confirmed for p <= 13 and all lambda, t; both gadgets, classes, heights, 16^2 claim reproduced ; pass 2 on 2026-12-19 (run 301, same blob): no gap found; 16^3 search reproduced (minimum residual rank 2 at p = 5, 3 at p = 7, 11, 13); x-line projection sentence settled by reasoning | LB37 tested only on decompositions with a common vector (pass 1); nothing else |
| 26c-10c | R034_GENERALIZATION_04.md (LB38, LB39; 37 lines) | done | 2026-12-05 | blob 7e915fb20f (commit ce349e2, HEAD f14e734) | no gap found; LB39 verified for p <= 17 and all row pairs; LB38 derivation and counts verified, enumeration NOT reproduced ; pass 2 on 2026-12-19 (run 302, blob 7e915fb20f): no gap found; the 1163067 records of LB38 enumerated independently (maximum 2 rows; audits/scripts/audit_lb38_pass2_enum.c), classification of trace-zero G confirmed by brute force (p = 5, 7), the p = 5 counts 4392 / 136 / 32 reproduced | randomized trials and the p = 5 residual linear systems not reproduced; R035 criterion is the foundation |
| 26c-11a | R034_TWO_ROW_COMPATIBILITY_02.md (LB40, LB41; 43 lines; taken first because LB43 to LB47 rest on LB40) | done | 2026-12-05 | blob 5a2879a09b before the auditor revision (commit 52273a3, HEAD 7e18db8) | no gap found; equality lemma exhaustive for p = 2, 3 (49, 343 subspaces); two-row isotropy sentence written out (auditor note); LB41 uniqueness claim confirmed for p <= 17 and all lambda ; pass 2 on 2026-12-19 (run 302, blob af76330f2d): no gap found; equality lemma and L0 != L1 rederived; local step of LB41 enumerated completely (4096 products); relabelled LB39 for lambda = 1/2, -1 multiplied back (p <= 13) | end-to-end search of the LB41 subclass at p = 7, lambda = 3; check.py, local_pair.py not run |
| 26c-11b | R034_TWO_ROW_COORDINATE_COVERS.md (LB43; 31 lines) | done | 2026-12-05 | blob 9d65684b6c (commit 52273a3, HEAD 7e18db8) | no gap found; archived script reproduced; statement covered by the grid test of LB44 ; pass 2 on 2026-12-19 (run 303, blob 9d65684b6c): no gap found; proof rederived; statement exhaustive at p = 4 on one configuration (81 x 81 coordinate cover pairs, 20160 bases; audits/scripts/audit_lb43_lb44_pass2.c); solvable when a pair is shared (control) | nothing specific |
| 26c-11c | R034_ONE_COORDINATE_COVER.md (LB44; 23 lines) | done | 2026-12-05 | blob fa90601100 (commit 52273a3, HEAD 7e18db8) | no gap found; statement confirmed by direct solution of all 172872 linear systems on the 3 x 3 grid (p = 3); archived script reproduced ; pass 2 on 2026-12-19 (run 303, blob fa90601100): no gap found; proof rederived; all 27 first covers on the grid; p = 4 exhaustive (2401 line covers x 20160 bases) for 4 pairs (configuration, first cover); hypothesis "at most one" shown necessary at p = 2, 3 | p = 4: 79 + 79 first covers of configurations A, B not done (2.5 min each); p = 5 only sampled; exhaustive p = 5 out of reach |
| 26c-12a | R034_ZERO_PURE_LIFT_EXCLUSION.md (LB45; 23 lines) | done | 2026-12-05 | blob 400d3ff5a2 (commit 447149e, HEAD 5f00bf5) | no gap found; 'T1 = 0 mod A exactly for coordinate common transversals' confirmed on all 7^p covers for p = 3 (all row pairs), p = 5 (all lambda), p = 7 (lambda = 3); archived script reproduced ; pass 2 on 2026-12-19 (run 304, blob 400d3ff5a2): no gap found; proof rederived; item of pass 1 closed: the full system T0 = sum l_i C_i, T1 = sum b_i C_i solved for ALL 343 x 343 line covers and 168 bases at p = 3 (19 765 032 systems, rows (0,1) and (0,2)), none solvable, without LB44; samples at p = 5 (300 000 per lambda) and p = 7 (lambda = 2, 3), none solvable | equality lemma of LB40 by machine at p = 3 (all 788035 three-dimensional subspaces of F2^9); p = 5 only sampled |
| 26c-12b | R034_RANK_TWO_COMMON_DIVISOR.md (LB46; 27 lines) | done | 2026-12-05 | blob d5ce489335 (commit 447149e, HEAD 5f00bf5) | no gap found; pair counts 50 / 182 / 168 reproduced; the linear system T_r = sum l_ri F_i + u G_r unsolvable on all 50 configurations at p = 5 (lambda = 2, 3) with all permutation matchings, plus 150 random covers each ; pass 2 on 2026-12-19 (run 304, blob d5ce489335): no gap found; proof rederived; item of pass 1 closed: system solved for all ordered pairs of common coordinate transversals with t >= 1, every nonzero u of the intersection and ALL 20160 matchings at p = 5, lambda = 2, 3 (15 785 280 systems each), none solvable | p = 7 for the full system (generalize mode B of audit_lb45_lb46_pass2.c to N = 21 and sample GL6); note that every lambda is harmonic at p = 5 |
| 26c-12c | R034_RANK_TWO_PENCIL_EXCLUSION.md (LB47; 21 lines) | done | 2026-12-05 | blob a12929ed38 before the auditor revision (commit 447149e, HEAD 5f00bf5) | no gap found; one MINOR (origin of C D = 0 written out as an auditor note); pencil classification confirmed exhaustively in Lambda^2 F2^4 (105 + 210 pencils, one orbit) and by kernel dimensions for ranks 6, 8 ; pass 2 on 2026-12-19 (run 305, blob 7b23b43ef3): no gap found; both halves rederived; matching lemma tested as an abstract statement with ALL invertible M for m = 1, 2, 3 and 324 matrices at m = 4 (solvable iff M = I and matched triples share two coordinates); pencil classification confirmed for every C in Lambda^2 F2^5, F2^6 and by rank representatives in dimensions 7, 8 | nothing specific (m = 4 abstract model over all 20160 matrices not run) |
| 26c-13a | R034_TWO_ROW_EQUALITY_OBSTRUCTION.md (25 lines) | done | 2026-12-05 | blob 5396a96412 before the auditor revision (commit 3c64a7c, HEAD 7ed82b3) | no gap found; two clarifications (equality identity written out; LB39 slice valid for every odd p); the opening-paragraph error was already retracted by the author ; pass 2 on 2026-12-19 (run 305, blob 9243516f0d): no gap found; item of pass 1 closed: the upper bound p + 1 comes from Section 2 of R034_GENERALIZATION_03.md, rederived by hand and verified for any two distinct rows (3486 cases, p <= 13); equality identity tested on 238 decompositions with nonzero cancelling pure products | nothing specific |
| 26c-13b | R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md (LB42; 81 lines) | done | 2026-12-05 | blob 8334d74021 before the auditor revision (commit 3c64a7c, HEAD 7ed82b3) | no gap found; three notes (conjecture stated; archived script covers rho = p, p + 1 only, auditor script all rho for p <= 4; Z3 model read, not run) ; pass 2 on 2026-12-19 (run 305, blob 555266fda6 before, ce9ff852a3 after the auditor note): no gap found; one clarification added (block permutations, maps inside blocks and shears are all automorphisms of xT, so the obstruction is canonical; stabilizer of T at p = 2 counted: 56448 = 168^2 x 2); height two of the two-row form confirmed | the Z3 two-row model was never run (no solver); sentences on LB22, LB37, LB30 unchecked and unused |
| 26c-14 | SUBRANK_GAIN_CLAUDE.md (R223; 70 lines) together with R220 = lem:Qsr and the proof of R138 in papers/partition_rank_hardness.tex | done | 2026-12-05 | blob d7d1ca5847 before the auditor revision (commit 3c64a7c, HEAD 0a5c923) | no gap found (R223, R220); one MINOR wording (spectral points: pointer appended to AUDIT.md); proof of R220 executed on 4000 instances over F2; Q(A) = 3 of R138 re-decided exhaustively without SAT ; pass 2 on 2026-12-19 (run 306, blob 1ea624d726): no gap found, Lemma and R220 rederived; proof of R220 executed over F_3, F_5 (end statement checked with the composed maps); sr_F2(<5> - S) = 5 confirmed exhaustively | sr of the conflict gadget (g(T_conf) <= 13); the rest is research (G1 to G4) |
| 26c-15a | REAL_SUBRANK_HARDNESS_CLAUDE.md (R231, R232, R233; 157 lines) | done | 2026-12-05 | blob e9a46177cd before the auditor revision (commit cd78dd3, HEAD 02910f7) | no gap found; R231 confirmed exactly on 104 tensors (witness or Delta > 0 certificate against the criterion); projection lemma exhaustive over F_2 on 610 tensors; R232, R233 conditional on the cited Grigoriev-Pasechnik statement (not checked against the source); one MINOR note ; pass 2 on 2026-12-19 (run 306, blob ea1d465fd4): no gap found; Grigoriev-Pasechnik Theorem 1.2 and Corollary 1.6 compared with Section 1 of the arXiv version and found as quoted (condition of pass 1 lifted to that extent); finite-field remark exhaustive over F_3; one-minor case of R231 with witnesses built by the proof (337 of 400) | nothing specific; the proof of the cited theorem itself is not read |
| 26c-15b | PARAMETERIZED_SUBRANK_CLAUDE.md (R234; 89 lines) | done | 2026-12-05 | blob 07d9063778 before the auditor revision (commit 8088373, HEAD 02910f7) | no gap found; bias bound tested over F_2, F_3; step count 2^(kn - k rank M_1) exact on planted witnesses; one MINOR (transposition) ; pass 2 on 2026-12-20 (run 307, blob f9ad77c80a): no gap found; the cited small-bias constructions replaced by a proved family D = {(Tr(y x^i))_i}, bias <= (m - 1)/q^l, exact on 7 parameter sets (lemma appended to the proof file); prop:fpt of the manuscript agrees | Chen-Ye (arXiv:2506.16132) and Yang (arXiv:2405.11699) not read (fetch failed in run 307); the family over F_4 or F_9 |
| 26c-16a | FPT_INFINITE_FIELDS_CLAUDE.md (R235; 47 lines) | done | 2026-12-05 | blob c4344504f3 before the auditor revision (commit a372a35, HEAD 8c3186a) | no gap found (conditional on the cited decision procedure for the reals); bound D of the family V_t rederived and tested; projection lemma executed on planted instances; one MINOR (exponent of f(k, d)) ; pass 2 on 2026-12-20 (run 307, blob 5f10cbb80b): no gap found; lem:proj and thm:fptR of the manuscript agree with the file (one immaterial MINOR: 2 d r^d real variables over C); lemma executed at k = 3, d = 3 and k = 2, d = 4 with dim U maximal; Remark (1) exhaustive | exact statement of Renegar Theorem 1.1 against the source (still not read) |
| 26c-16b | CHARP_TERM_RANK_CLAUDE.md (R229, R230; 64 lines) | done | 2026-12-05; pass 2 2026-12-20 | blob d7b8f9ef95 (commit a372a35, HEAD 8c3186a) | no gap found; divisibility of N(phi) by prod m_j! confirmed (d = 3, 5); R230 confirmed for 9 pairs (p, m); random tensors do not discriminate for p >= 3 ; pass 2 on 2026-12-20 (run 308, blob d7b8f9ef95): no gap found; thm:charp and prop:groupalg of the manuscript agree; auditor Lemma M with proof (d = 3: Q >= q >= 3 forces q cells distinct in two coordinates and not constant in the third, over every field), so no support-level discriminating example exists at p = 3, q = 3; integer tensor Z[x]/(x^3 - 1) in the basis of powers of x - 1 discriminates (Q = 3 mod 7, 13; Q < 3 mod 3) | Lemma M needs a second reading and a test at q >= 4; support-level test of R229 at p = 3, q = 4; Glynn 1998 unread |
| 26c-16c | PRIVATE_VALUE_CLAUDE.md (R228 and records of rounds 962 to 966; 51 lines) | done | 2026-12-05; pass 2 2026-12-20 | blob 252ceaec15 before the auditor revision (commit a372a35, HEAD 8c3186a) | no gap found; prism-v0 over F2, F3 reproduced without SAT; the case undecided over F5 decided (Q >= 3 false over F5, F7; auditor datum) ; pass 2 on 2026-12-20 (run 308, blob 6cf3e10b6b): no gap found, R228 and the ear step rederived; auditor datum: a 7-vertex factor-critical graph of maximum degree 3 has Q = nu = 3 over F_3 (exact program, positive control at q = 4) | scripts of rounds 963, 964, 966 still not re-run; the same 7-vertex instance over F_5 (too slow in the time box); other 7-vertex instances need a part of size 4 |
| 26c-17a | PARITY_BOUND_CLAUDE.md (F129; 15 lines) | done | 2026-12-05; pass 2 2026-12-20 | blob b7e6de5e44 (commit 321cdcf, HEAD dda46b2); pass 2 blob b7e6de5e44 before the auditor note (commit ae2709a) | no gap found; box of the alternating class (13 cells, one transversal) derived by hand and by an independent builder; auditor datum: all 169 independent 12-sets of the conflict gadget have exactly one transversal ; pass 2 on 2026-12-20 (run 309): no gap found; prop:limit of papers/term_rank_char2.tex (general F129) rederived; auditor datum pq = nu(supp) = t + 1 on all three gadgets (new builder) | is pq = nu(supp) on every Z(phi)? (not needed); r958 scripts never run (pysat) |
| 26c-17b | BRANCHING_HF_CLAUDE.md (R221, R222, F127; 88 lines) | done | 2026-12-05; pass 2 2026-12-20 | blob fca3ebc9bd before the auditor revision (commit 321cdcf, HEAD dda46b2); pass 2 blob afdea498c2 before the auditor revision (commit ae2709a) | no gap found; R221 confirmed on 130 multiset formulas by exact search; induction of R222 executed on 300 unsatisfiable formulas for every choice of variable; slice cover 13 confirmed; two MINOR ((U) undefined when both unit clauses occur; (U), (B) needed only for unsatisfiable phi) ; pass 2 on 2026-12-20 (run 309): R221 and R222 no gap found, Appendix A of papers/subrank_complexity.tex agrees with the multiset wording (new builder, exact tightness, 66 formulas); FINDING: hypotheses (U), (B) of C947 are incompatible with the conjecture Q = nu_ind (Lemma K): nu_ind(phi_B) = 47 > 46, nu_ind(phi_U) = 29 > 28, so (U) or (B) forces Q(T_conf (+) T_conf) >= 23 = nu_ind + 1; weaker (U*), (B*) proposed in the proof file | a human should choose between Lemma K and the quantitative (U), (B); smallest deciding instance Q(T_conf (+) T_conf) in {22, 23} (52 cells); a smaller pair (phi, x) than 65 cells; Section 4 (c) SAT records never reproduced |
| 26c-17c | ALGEBRAIC_CERTIFICATES_CLAUDE.md (F131; 63 lines) | done | 2026-12-05; pass 2 2026-12-20 | blob caa618e49b before the auditor revision (commit 321cdcf, HEAD dda46b2); pass 2 blob 42c1e30b8c before the auditor revision | gap repaired (scope): the degree-to-NP transfer is proved for Nullstellensatz only, not for Positivstellensatz (bit size); round 981 datum reproduced, confirmed independently and extended to multiplier degree <= 5 over three primes by a grading argument ; pass 2 on 2026-12-20 (run 310): gap repaired in the round 1054 response: 'degree-d PC refutability decided in time n^{O(d)}' is in field operations, over Q the reduced basis has 2^(n-1)-bit entries on x_1 - 2, x_{i+1} - x_i^2; repair by Lemma P (witness prime of n^{O(d)} bits, verification over F_p, soundness by R136); NP = coNP conclusion kept, 'UNSAT in P' only over a fixed finite field | F131 text in FAILED_APPROACHES still says 'even gives UNSAT in P'; is degree-d PC over Q in P at all; multiplier degree 6 to 8 with the full torus grading; F126 has no audit file; Clegg, Edmonds, Impagliazzo Theorem 3 and Hakoniemi beyond the abstract not read |
| 26c-17d | Q444_NUMERICAL_CLAUDE.md (F125; 48 lines) | done | 2026-12-05; pass 2 2026-12-20 | blob 312518f6a4 before the auditor revision (commit 321cdcf, HEAD dda46b2); pass 2 blob e68b9ed0fe | no gap found (record of numerical evidence); counts and norms match the outputs; 9-matching and the tenth-row obstruction verified exactly (over every field); one MINOR ; pass 2 on 2026-12-20 (run 310): no gap found; r936_numsub.py run on the proved cases n = 3 (q = 6, 7) and n = 2 (q = 2, 3): exact runs at residual 1e-10 and norm sqrt(3q), impossible cases only border-type or residual 1 (n = 2, q = 3 reaches 5e-05 at norm 13); one MINOR on reading the evidence | n = 4 runs not repeated; R212 (Q(<3,3,3>) = 6) |
| 26c-18a | LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 1 to 131 and round 471 first part (R077, R078, R079, R080: symmetric dual representatives, kernel bound, forcing, anchor) | done | 2026-12-05 | blob 61851c16d3 before the auditor revision (commit b8a5d96, HEAD 8c02864) | no gap found; every step rederived; reverse argument of R079 executed on 450 planted lifts over F3, F5, F7; general-field versions conditional on the cited matrix-space theorem; MINOR reading notes (rho' <= rho, D = im K#, sharpening a f(a)) ; pass 2 on 2026-12-20 (run 311, blob 83fef7524d): no gap found, all proofs rederived; the cited matrix-space bound h(h-1)/2 confirmed by exhaustive search over F_3 for h <= 3 and F_5 for h = 2 (attained); abstract of de Seguins Pazzis arXiv:1102.2493 states it for every field with at least three elements | body of arXiv:1102.2493 or Quinlan (2011) still unread (human); rank thresholds of R078 to R080 untested (no feasible size); exhaustive search for h = 4 over F_3 not done |
| 26c-18b | LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 133 to 249 (R081, R082, R083: commutative relative construction, NP-hardness of (2,2)-strength) against R007_LINEAR_HARDNESS.md | done | 2026-12-05 | same blob | no gap found; criterion, guard table (indeterminate coefficients), step 5 and forward direction checked by an independent stdlib program; one missing line supplied (str >= s + k on YES instances); remark: Boolean blocks redundant over a field ; pass 2 on 2026-12-20 (run 311, same blob): no gap found; interfaces R079 / R081 / R082, coefficients in {0, 1, -1} (with a named basis of D) and the bound s + k + 1 checked by hand; Lemma 2 in the polynomial ring tested over F_3, F_5 (no syzygy above pencil rank 2(d - 1)) | a scaled machine run of the whole reverse direction of R081 (steps 1 to 5 on a planted relative decomposition) still does not exist |
| 26c-18c | LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 251 to 461 (R084, R085, R086, R087; negative notes of rounds 476 to 486) with HALF_DIMENSION.md and R006 re-read over F_q, q even | done | 2026-12-05 | same blob | no gap found (R086, R087 conditional as stated); field counts of R004 redone for q = 2^k; remark: budget t is quadratic in m with the disjoint-block anchor; one MINOR (bias remark of round 484 not justified as written) ; pass 2 on 2026-12-20 (run 312, blob 83fef7524d): no gap found; R084, R085 and the accounting rederived with the interface to R079; R004 for t = 1 and the linear form of H4 for r = 2 confirmed over F_4 on 90 random pencils (n = 10, 11, 12), controls with one low-rank F_4-combination fail as they must (audits/scripts/audit_r087_f4_pass2.py) | R004 for t = 2 over F_4 out of reach (n >= 18); no end-to-end instance of the chain R087 |
| 26c-18d-1 | LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 463 to 678 (rounds 487 to 499: ADD-K2, R088, R089, R090; procedure r488) | done | 2026-12-05 | blob 8a5eae4832 before the auditor revision of run 53 (commit d2d02ed) | no gap found beyond the two the author repaired (round 496, round 510); killer enumeration confirmed by brute force in all seven s = 2 cases; rank-3 exclusion proved by hand; all FO / SO / FO3 / SO3 counts reproduced with the corrected code; SAT-dependent rows not reproducible (pysat absent)  ; pass 2 on 2026-12-20 (run 312, blob 83fef7524d): no gap found; FO / SO (and FO3 / SO3) rederived by hand; independent implementation without the symplectic gauge on ALL brute-force killers (audits/scripts/audit_r498_so_pass2.py): survivors 0 for R090 (= R088 orbit 357120), R088 orbit 166656, R089 classes 3, 6, 9, 10 and 833 = 7 x 119 for class 7, as in the file | R089 class 7: third-order enumeration in C (solution spaces of dimension 18 and 30, see the audit file); the s <= 1 rows rest on SAT (orbit count of R089: proved in run 161, row 26c-5c) |
| 26c-18d-2 | LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 680 to 942 (rounds 500 to 519: 2 + 2 additivity, R091; round 510 bug fix) | done | 2026-12-05 | blob before the auditor revision of run 54: see the audit file (slice 5) | no gap found in the hand arguments; killer case list rederived; round 507 table, diagonal FO, graph killers (B+B (1,1) completely: 12,096 / 10,584 / 1,512; (2,1) on samples) and isotropic rank 4 for all killer pairs reproduced without SAT; R091 still rests on unreproduced SAT runs (split, case (i)) and on FO5 / SO5 ; pass 2 on 2026-12-20 (run 313, blob 83fef7524d): no gap found; rank 5 (FO5 / SO5) re-implemented independently in basis-free form (audits/scripts/audit_r511_rank5_pass2.py): no surviving class for A+A, A+B, B+B, totals 7261 / 3072, 6160 / 9168, 10699 / 13536 equal to the sums of the archived per-killer lines; symplectic rank 4 finished for all data (audits/scripts/audit_r509_symp_pass2.py + .c): W never a product; one MINOR (rounds 511, 512 quote partial-run totals; auditor note in the proof file) | split rank-6 killers and case (i) (rounds 492 to 506): re-run FO / SO on all of them, then replace the fixed-form SAT by an exhaustive third-order search or a solver with proof logs; own orbit computation for the representatives of rounds 492, 504 |
| 26c-19a | TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md (whole file, rounds 1074 to 1079: F132, F133, R236, F134) | done | 2026-12-05 | c24a090 (blob baece93bc4) | gap repaired (Section 7: reduction of (3 + eps) n to Q2' needed conciseness; argument without it added); rest no gap found; R236 exhaustive check and all code lengths reproduced; N_2(6,6) = 15 proved by the auditor ; pass 2 on 2026-12-20 (run 314, blob 1106b8bd30): no gap found; uniqueness of the [8,4,4] code enumerated (15 column multisets = hyperplane complements); mu_2(4) >= 9 confirmed by a direct test of all 8! bijections, independent of the plane argument; Ballet-Le Brigand Theorem 21 and the Bshouty-Kaminski / 3.52 bounds confirmed against the sources | read Sections 8, 9 of arXiv 1906.07456 directly (mu_2 values; attribution of mu_2(4) = 9, one MINOR unverified); other rows of Section 1; arXiv 1107.1184 |
| 26c-19b | RES_PARITY_CLAUDE.md (rounds 1080 to 1082: literature map, small PDT data, XOR-lift lemma) | done | 2026-12-05 | 4a8f5f3 (blob db6a36c064) | no gap found; missing step of the lemma (derivation of the substituted axioms) written out; table reproduced ; pass 2 on 2026-12-20 (run 314, blob 3c3149cbe2): no gap found; lemma rederived; table reproduced by a new C solver; open row XOR-lifted C4 (n = 8) decided: DT 6, PDT 5 = 3 + 2 | literature map of Sections 1, 4 still unverified; re-audit if rounds after 1082 are added |
| 26c-20a | SUBRANK_Q_THRESHOLD2_CLAUDE.md (rounds 1086 to 1089: R237, R238, threshold-3 lemma; 103 lines) | done | 2026-12-06 | 3cb5652 (blob 54477ad68d before the auditor revision) | ERROR in R237 (ii) as stated (span >= 3 with a- or c-flattening rank 1: e_1 (x) I_3 has Q = 1) and in one clause of its Corollary; corrected statement and proof appended; R238: gap repaired, statement unchanged ; pass 2 of Sections 1 to 4 on 2026-12-20 (run 315, blob 1e5865825e): no gap found; lemmas and corrected criterion rederived; criterion confirmed from the definition over F_2, F_3, F_5, F_7 in formats up to 3 x 3 x 3 with no deviation (audits/scripts/audit_r238_finite_pass2.c) | literature overlap still unread (fetch refused); the criterion seems to hold over finite fields too (no proof: research, not audit) |
| 26c-20b | MATMUL_333_F2_CLAUDE.md (rounds 1083 to 1086: code bound, tight-support lemma, F135, F136; 60 lines) | done | 2026-12-06 | f36d42d (blob e7cdbb1636) | no gap found; LP bound 63/4 reproduced exactly by orbit reduction; integer programs not reproduced (no scipy) ; pass 2 on 2026-12-20 (run 315, same blob): no gap found; feasible point 18 reproduced by an independent search with certificate (audits/scripts/audit_r1083_code18_pass2.c); LP optimum 0 of F135 shown by hand (uniform point) | citations unread (fetch refused); gap 16 to 18 of r_code open, as the file says |
| 26c-20c | SUBRANK_Q_THRESHOLD2_CLAUDE.md Sections 5 to 7 (rounds 1090 to 1092: R239, R240, C1090 data; lines 154 to 236) | done | 2026-12-06 | blob c365336d72 before the auditor revision (commit 7945ab9) | no gap found; three MINOR notes (norm-form lemma for algebras written out; finite degree; which F_2 values now follow from R240); auditor datum Q_{F_2}(F_4^3) = 3 ; pass 2 on 2026-12-20 (run 316, blob 1e5865825e): no gap found; R239 (i), unit lemma, R240 confirmed exhaustively over F_3, F_5 on small algebras; new m = 3 data Q_{F_3}(F_3 x F_9 x F_9) = 3, Q_{F_5}(F_5 x F_5 x F_25) = 3; Chen-Ye Prop. 3.1 read through a fetch agent: gives the lower bound of R239 (ii), no upper bound there | Chen-Ye Prop. 3.1 against R239 when readable; any proof of C1090 for m >= 3; new rounds of item 44 ; after pass 2: F_9^3 over F_3 (size 4, timeout at 300 s) with orbit pruning; C1090 for m >= 3 is research |
| 26c-21a | SLICE_STRENGTH_FQ_CLAUDE.md lines 1 to 140 (R092, R093, round 524; rounds 525 to 528 are notes) | done | 2026-12-06 | blob 047f374c74 before the auditor revision (commit 7fc5cbc) | no gap found; three MINOR notes (conventions of the Lemma; 0-based indices in round 524; dependence on BKW Lemmas 9, 10 as described in the file) ; pass 2 on 2026-12-20 (run 316, blob 4b091a47cd): no gap found; R093 copy construction, block padding and mirror k = 3 tested on 266 cases (antichain, hs = hs_k, no subspace of dimension hs - 1), two controls; one MINOR (lemma numbers 10, 11, 12, 14 in the ESA version; paper read through a fetch agent) | next slice from line 141 (round 532 onward); BKW paper in the original ; after pass 2: nothing specific; exact S_{d-k,1^k} for k >= 2 needs a SAT solver |
| 26c-21b | SLICE_STRENGTH_FQ_CLAUDE.md lines 141 to 232 (rounds 532 to 540: R094 copy construction, prk(C_k(T3)) = sr(T3); factor-6 bound of round 540) | done | 2026-12-06; pass 2 2026-12-20 | blob 51a4c6dc99 (commit e021f76); pass 2 blob ec2bf21b31 | no gap found; induction checked step by step; exhaustive check on all 2x2x2 tensors over F_2 (small); Corollary conditional on Blaeser et al. as quoted ; pass 2 (run 317): no gap found; R094 at k = 1 tested where sr = 3 (6000 tensors 3x3x3 over F_2, 3266 with sr = 3, exact decision of prk <= 2, no mismatch); MINOR citation note (arXiv numbering of Blaeser et al. is Section 8.1, Lemmas 8.1 to 8.3) | Section 8.1 of arXiv:1911.02534 verbatim (only the introduction was read, through a fetch agent); k = 2 at sr = 3 |
| 26c-21c | SLICE_STRENGTH_FQ_CLAUDE.md lines 233 to 336 (rounds 541 to 550: R095 inapproximability gadget, R096 one-split case, R097 injective antichain 3-projection, R098 cubic strength >= slice rank) | done | 2026-12-11; pass 2 2026-12-20 | blob 51a4c6dc99 before the auditor revision of run 163 (HEAD af6b4cb); pass 2 blob ec2bf21b31 | no gap found in R095 to R098; one false sentence (hypothesis of the labelling lemma as summarized in round 542, 3-edge counterexample; the paper has the correct hypothesis; no consequence); three MINOR; sharpenings: VC = 9n + minUnsat exactly (factor 1 + eps/(27 B)), sr_F <= str_F over every field without algebraic closure; exhaustive 2x2x2x2 test of R096, R097 ; pass 2 (run 317, lighter for R095, R098): no gap found; R096, R097 rederived; R097 tested at d = 4, n = 3 with cover 3 (6000 supports, no mismatch; sharpness control of round 548 reproduced) | gap lemma on an instance with minUnsat >= 2; Feige / Sawin-Tao / Karam / AKZ in the originals; SAT data not re-run |
| 26c-21d | SLICE_STRENGTH_FQ_CLAUDE.md lines 337 to 402 (rounds 551 to 560: R099 slice strength >= slice rank, factor-2 lemma, R100, R101, R102 inapproximability constants from vertex cover on coloured graphs) | done | 2026-12-11; pass 2 2026-12-20 | lines unchanged since commit dbf867c; blob after the first auditor revision of run 163: see the audit file; pass 2 blob d33359aba6 | no gap found (R100 to R102 conditional on the quoted vertex-cover hardness theorems, not read); one MINOR (K_4 components); sharpening: S_{d-1,1} >= sr_F over every field itself; reduction tested on 118 coloured graphs (labels, antichain, sc = VC, 3-projection) ; pass 2 (run 318): no gap found in R099 to R102 and the factor-2 lemma; ERROR in a remark of R101 (53/52 < 100/99 is false; NP constant for d >= 4 is 53/52, annotated, Auditor revision of run 318); exact sr_F2(T_G) = VC(G) on 62 graph tensors by subspace enumeration | cited hardness statements in the originals (fetch of arXiv:1612.00156, 1502.03316 refused in run 318); exact prk = VC at d = 4; registry R101 / paper could state 53/52 for d >= 4; str = prk data needs SAT |
| 26c-21e | SLICE_STRENGTH_FQ_CLAUDE.md lines 403 to 497 (rounds 561 to 572: notes on Question 6.1 at strength 2, C563, C565; R103 GR = VC, R104 analytic rank bounds, R105 restriction of scalars, R106 GR_d = VC, Q >= nu) | done | 2026-12-11; pass 2 2026-12-20 | blob a257838e97 before the auditor revision of run 164 (HEAD 83d3081); pass 2 blob d33359aba6 | R103, R106, bounds of R104: no gap found; Corollary of R104 and R105: gap repaired for 100/99 and 4/3 (bounded degree not in the UG source; Nemhauser-Trotter gives n <= 2 VC, no degree bound needed); OPEN GAP for 'c < 1.36' at order 3 (instances not 3-coloured; paper states it correctly); auditor note N6: order-d analytic rank bounds ; pass 2 (run 318): no gap found in R103, R104 bounds, R105 (100/99, 4/3 with G1), R106; auditor note N6 rederived, no gap; R104 / N6 bounds confirmed on brute-force counts over F_2 to F_5 (232 instance-field pairs, loose test); G2 (1.36 at order 3) still OPEN GAP | next slice from line 498 (round 573); N6 needs review; KMZ and Nemhauser-Trotter in the originals; R115, R131 use R104: check constants; s22 scripts r561 to r572 not re-run |
| 26c-21f | SLICE_STRENGTH_FQ_CLAUDE.md lines 498 to 538 (rounds 573 to 579: R107 GR = VC on the private-vertex/matching class, F038 Levi-Civita, R108 sub-support bound, R109 class W, plane a+b+c = 2) | done | 2026-12-11; pass 2 2026-12-20 | blob 84c85764e6 (after the first auditor revision of run 164); pass 2 blob 7c074ec505 | R107, R109: gap repaired (upper-bound recipe must be iterated; explicit 5-edge instance where one pass gives an empty piece; statements unchanged); F038, R108, round 579: no gap found; exhaustive zero-set check on 300 instances ; pass 2 (run 319): nothing beyond G3; the piece analysis gives an exact count of Z(F_q), equal to the count from the definition on 480 (instance, q) pairs (q = 2, 3, 5, 7), degree N - VC on 120 instances; F038 and plane counts also at p = 2, 7 | KMZ Lemma 5.5, Theorem 3.2 in the originals; n = 4 gap supports; F_4; paper sketch of R107 should say the adjustment is iterated; s22 scripts r573 to r579 not re-run |
| 26c-21g | SLICE_STRENGTH_FQ_CLAUDE.md lines 539 to 588 (rounds 580 to 583: R110 asymptotic subrank of graph tensors, R111 asymptotic GR = SR = Q~ on tight tensors, R112 fixed powers NP-hard by padding, cycle formula, product lemma, F039) | done | 2026-12-12; pass 2 2026-12-20 | blob 2d92d7b6d0 (HEAD 28c4fcc); pass 2 blob 7c074ec505 | no gap found (R110, R111 conditional on Strassen / CVZ, Tao-Sawin, KMZ, not read); three MINOR annotations; h*(4-edge path) = 3/2 proved by hand; sc = 2, 6, 14, induced matchings 6 and 14, padding formula (n = 2, 3), cycle and path values reproduced independently ; pass 2 (run 319): no gap found; MINOR M1 annotated (h*(G), Q~(T_G), SR of the square depend on the 3-colouring: path 3/2 against 1, C_6 3.78 against 3); R112 padding tested with the triangle tensor; product lemma on 63 pairs | Strassen / CVZ, Tao-Sawin, KMZ, arXiv:2105.08394 still unread by any auditor run (needs a human or a working fetch); registry row R112 names h*(C_{3k}) without the colouring; random-graph ranges of r580_asym not re-run |
| 26c-21h | SLICE_STRENGTH_FQ_CLAUDE.md lines 589 to 633 (rounds 584 to 588: subrank data, R113 W-additivity reduction, rounds 586, 587 partial constructions, R114 hardness factors linear in the order) | done | 2026-12-12; pass 2 2026-12-20 | blob 2d92d7b6d0 (HEAD 28c4fcc); pass 2 blob 8a139bd0f5 | R113 (equivalence, cases (a), (b)), round 586 (r = 3), round 587 algebra: no gap found; target lemma (L) is refuted over F_2 by the later R138 (annotated); R114: gap repaired (step (iii): projection to {1,2,D} not an antichain; the author's round 634 correction GR_D <= prk <= sr rechecked); NP factor < 1 at k = 3 annotated ; pass 2 (run 320): no gap found; R113 (c) reproduced without SAT at r = 3 (512) and extended at r = 4 to all 245 760 cases; Q_F2 of the R138 tensor = 3 confirmed by an exhaustive search, so (L) is false over F_2 | vertex-cover sources unread (fetch refused again); R113 (c) census at r = 5 (did not finish in 420 s); R138 tensor over F_3; round 584, 587, 588 data not re-run |
| 26c-21i | SLICE_STRENGTH_FQ_CLAUDE.md lines 634 to 665 (rounds 589 to 591: F041, R115 analytic rank of the R114 tensors, R116 strength of degree-D forms within factor 2, F042, R117 border versions) | done | 2026-12-12; pass 2 2026-12-20 | blob 797967ca49 before the auditor revision of run 166 (HEAD 7c8c0be); pass 2 blob 8a139bd0f5 | R115 bound, R116, R117: no gap found; Corollary of R115: gap repaired in two forms ((a) conditional on gap form and polynomial weights of the sources; (b) unconditional with q >= 2^N, where |AR_q - VC| <= 1), original form 'every fixed q >= q_0' OPEN GAP; MINOR: NP factor of R116 exceeds 1 from k = 6; cone argument for closedness in R117 supplied; sharpening nu <= str(f_H) <= VC ; pass 2 (run 320): no gap found; R116 stratification confirmed by point counts on 40 cases with psi < 2 VC; paper Theorems R116, R117 read against the notes; Corollary of R115 unchanged (OPEN GAP in the original form) | weights in Sachdeva-Saket Section 4 and the UG source (G1 (a)), still unread; paper proof of R117 lacks the cone remark N2; exact strength of a small f_H with psi odd |
| 26c-21j | SLICE_STRENGTH_FQ_CLAUDE.md lines 666 to 716 (rounds 593 to 599: Chow rank sandwich F043, C594, F044, permanent characterization, derivative bound, C597, R118, C598 false outside characteristic 2 (F045), reformulation of Q(T_H)) | done | 2026-12-12; pass 2 2026-12-20 | blob after the first auditor revision of run 166 (commit 399ca8f); lines unchanged since the research session; pass 2 blob 1dc0967ad3 | no gap found; one MINOR ('k = 2 is C572' inaccurate: k = 2 of C597 is a theorem, C572 is about graphs on three parts); auditor data: Chow = R on all 255 tensors 2x2x2 over F_2, Q(T_H) = 1 on all 80 supports in [2]^3 with nu = 1 ; pass 2 (run 321): no gap found; all hand statements rederived; C594 exhaustive on 2 x 2 x 3 over F_2 (Chow = R on all 4095 tensors, max rank 3); Q_F3(T_H) = 1 for all intersecting supports in [2]^3 | C594 on 2 x 3 x 3 (needs a three-product decision; not attempted); SAT data r594 to r599 not re-run; sources unread |
| 26c-21k | SLICE_STRENGTH_FQ_CLAUDE.md lines 717 to 789 (rounds 600 to 610: R119 free-factor matching bound and subrank hardness, R120, R121 border / powers / asymptotics, F046 to F048, 8-edge example, round 609 tools, R122) | done | 2026-12-12; pass 2 2026-12-20 | 2836f5c (lines unchanged since the research session); pass 2 blob 1dc0967ad3 | R119, R120, R121 (a), (b), F048, round 609, R122: no gap found; round 608: gap repaired (pinning memberships not forced, support {i, j} is); R121 (c) at order >= 4: gap repaired by a direct type-class proof (G2, new auditor text) ; pass 2 (run 321): no gap found; G2 read a second time (no gap) and tested on small hypergraphs; Det expansion of R119 and F048 polynomials tested exactly over Z; power formula of R121 (b) by exact matching; reading note N2 (round 609 (2)) | cited hardness sources (Kann, Karp, Aharoni) unread; R122 and round 609 (2) by machine; Q of the 8-edge example by machine over F_3 |
| 26c-21l | SLICE_STRENGTH_FQ_CLAUDE.md lines 790 to 826 (rounds 611 to 617: R123 tightness of a tensor in RP, definitions, R124 support-level obliqueness NP-complete, rounds 614, 615, R125 constants and split bound) | done | 2026-12-12; pass 2 2026-12-20 | 0357ded (lines unchanged since the research session); pass 2 blob d39619bed6 | no gap found; one MINOR (R123 is about tightness over the algebraic closure; over Q the test accepts the Q(i) tensor, which is not tight over Q; registry already says 'over C'); hand audit only, no machine test ; pass 2 (run 322): no gap found; R124 tested by machine for the first time (reduction built from the text, orderability decided by an order solver validated against brute force: orderable iff NAE-satisfiable on 90 formulas, 11 of them unsatisfiable; completeness ordering verified on 79); Q(i) example of M1 confirmed by exact linear algebra | Chlebik-Chlebikova constants and CGLV Section 2.1 at the source (never opened); R123 test itself (random element, discriminants) not implemented by any auditor run; R124 only up to 66 support elements |
| 26c-21m | SLICE_STRENGTH_FQ_CLAUDE.md lines 827 to 895 (rounds 618 to 626: F049, C620, F050, F051, R126 Q = GR NP-hard, R127 Q = Q~ NP-hard, R128 sr versus asymptotic sr at order 4, R129 the same at order 3 with GR) | done | 2026-12-12; pass 2 2026-12-20 | 38716e6 (blob 5219ca9230; lines unchanged since the research session); pass 2 blob d39619bed6 | R126, R127, R129: no gap found (R127 by round 942 or G2 of run 167; R129 needs t <= n - 2, annotated; R126, R127 conditional on the 'exactly three' 3DM statement); R128 at order 4: gap repaired (asymptotic sr of tight supports at every order by Sawin-Tao on powers and type classes; restores the statement withdrawn in round 942) ; pass 2 (run 322): no gap found (R126, R127, R129; R128 as repaired by G1 of run 168, G1 itself not reread this pass); entropies of the round 625 and 626 distributions computed exactly on 40 + 40 instances (first machine check of Q~ = 2m, 2k); tau = n on 60 exactly-3-regular 3-partite hypergraphs (3 without perfect matching); Aharoni bound sanity on 300 hypergraphs | G1 of run 168 by a human or by a pass that rederives it (not reread in run 322); 'exactly three' 3DM at its source (Papadimitriou-Yannakakis adaptation); rounds 620, 621 (symmetric subrank) have no machine test by an auditor |
| 26c-21n | SLICE_STRENGTH_FQ_CLAUDE.md lines 896 to 939 (rounds 627 to 630: F052 order-3 obstruction, C627 exception, F053, GR / analytic rank data) | done | 2026-12-12; pass 2 2026-12-20 | c9004bc (lines unchanged since the research session); pass 2 blob d39619bed6 before the auditor revision of run 323 | no gap found (F052 and the second example over every field; exception of round 628 re-verified over F_2; data not re-run); one note (231 versus 240 cases) ; pass 2 (run 323): F052 and the hand facts: no gap found (Q = 2 of both F052 tensors exhaustive over F_2, F_3, F_5, F_7 without SAT; 629 (a), (b) over F_2 to F_11; round 628 support tight); ERROR in data sentences (E323, annotated, no consequence): the round 628 exception is one of the 25 F053 supports, so Q < sr in 53 cases (not 54), 24 (not 25) in the second group, and 'AR_13 exceeds Q on every case' fails there; round 628 counts 177 / 6 / 239 of 240 are 181 / 19 / 243 of 244 in the stored outputs; all 75 values of r630_gr.txt and the table of round 629 reproduced independently | Q values are still the author's SAT outputs (no SAT solver in the audit environment; only the F052 tensors and the exception have auditor-side decisions); GR = tau on the 25 supports is numerical only (ratio |V| / p^(N - tau) in [2, 12] for p <= 23); tightness of the round 628 support is now checked |
| 26c-21o | SLICE_STRENGTH_FQ_CLAUDE.md lines 940 to 1011 (rounds 631 to 637: F054 squares of hypergraph tensors, R130 near-maximal slice rank large and coNP-hard, R131 analytic rank version, correction of R114 and R132 partition rank, R133 extension fields, R134 GR largeness for large q) | done (R134 hand only; author scripts not re-run) | 2026-12-12; pass 2 2026-12-20 | 857f2bb (lines unchanged since the research session); pass 2 blob d39619bed6 before the auditor revision of run 323 | no gap found; stale R097 remark of round 633 annotated; R104 stratum formula against brute force, R131 (b) decision in exact arithmetic on 240 instances, all quoted R133 numbers reproduced; notes: R134 gives GR >= (1 - eps) n ; pass 2 (run 323): no gap found; R134 first machine test at toy size (n = 4, eps = 1/2: bad event of (*) at rate about p^-3, planted control 300 of 300; n = 3, eps = 1/3: always bad, so n >= n0(eps) is needed; exact n0 computed); tau = nu = 3 with tau(H^2) = 11 reproduced by an exact solver (6 of 40); sr <= 1 counted exactly (82 of 256, 705 of 6561, 10046 of 2^27); E[bias] exact at n = 2, q = 3 (217/729) | R134 beyond toy size (needs Groebner bases); the linear Cauchy-Davenport theorem at its source (R133 is conditional on it); tau(H^2) = 12 at tau = nu = 3 not reproduced (only 11); R132 (b) has no machine test at order 4 |
| 26c-21p | SLICE_STRENGTH_FQ_CLAUDE.md lines 1012 to 1075 (rounds 639 to 644: R135 threshold 2 on tight supports, F055, C642 and graph reformulation, round 643 reformulations, R136 nu_ind NP-hard on degree-2 tight supports) | done (round 639 data, counts of 642, Q statements on the one-clause gadget not re-run) | 2026-12-12; pass 2 2026-12-20 | 857f2bb (lines unchanged since the research session); pass 2 blob adff46c8f9 before the auditor revision of run 324 | R135, F055, R136: no gap found; ERROR in the unregistered remark 643 (iv) (double subdivision formula false for K_{3,3}; corrected formula with proof, conclusion unchanged); R136 notes: colouring and tightness hold for every instance by an explicit argument ; pass 2 (run 324): no gap found; R135 rederived, Lemma A exhaustive on all (T1),(T2) supports of [3]^3 and [3]x[3]x[4] (it does not need tightness), Lemma B universal in 2x2x2 over F_2, F_3; F055 holds for all coefficients; R136 on 75 formulas with 19 unsatisfiable (exact solver, deficit always 1), tightness by exact linear algebra up to 104 cells | E1's corrected formula of 643 (iv) still read by one run only; counts of rounds 639, 642 never reproduced; Q_F2 on the one-clause gadget (>= 7 undecided); Lemma B over F_4, F_5 (not needed, the proof is field-free) |
| 26c-21q | SLICE_STRENGTH_FQ_CLAUDE.md lines 1076 to 1130 (rounds 645 to 650: R137 bipartite claw-free cell graphs, star lemma C647 and its proved cases, R138 / F056 superadditivity with W over F_2, data of 649, 650) | done (random-star statistics, C3+C3+C3 and C5+C3 SAT, F_3 time-outs not re-run) | 2026-12-12; pass 2 2026-12-20 | 1cb39f9 (lines unchanged since the research session); pass 2 blob adff46c8f9 before the auditor revision of run 324 | no gap found; false parenthesis in R138 ('entries in {-1,0,1}': A has entries -3, -2 over Z) annotated; Q_F2(A) >= 4 false re-established without SAT; AR_p reproduced for p <= 11; heuristic GR sentence of 650 annotated; R137 does not need tightness ; pass 2 (run 324): no gap found; NEW DATUM: Q_F3 of the R138 tensor is exactly 4 (explicit maps to <4>, all 121^3 kernel triples, 6 hits; F_2: none, third confirmation), so R138 is F_2-specific for this A; annotation at round 649; proved star cases on 897 stars over F_2, F_3, F_5; R137 identities on 288 supports | Q(A) of the R138 tensor over F_5 (781^3 triples: too heavy as written, needs a smarter search) and in characteristic 0 (C650); SAT data of rounds 645, 646 for C3+C3+C3, C5+C3; Sawin-Tao unread (not needed) |
| 26c-21r | SLICE_STRENGTH_FQ_CLAUDE.md lines 1131 to 1167 (rounds 652 to 655: Det-type bounds, R139 odd cycles with colour counts (k, k, 1), round 653 reformulation, R140 Q(W (+) W) = 2 over every field) | done (C9 (3,3,3) over F_2 not re-run) | 2026-12-12 | 1cb39f9 (lines unchanged since the research session) | no gap found; implicit hypotheses of R139 spelled out; support-functional numerics reproduced; C5, C7 and W (+) W decided exactly over F_2 (C5, W (+) W also F_3) ; pass 2 on 2026-12-20 (run 325, blob 0eaf6d58d1): no gap found, R139, R140 rederived; R140 decided exhaustively from the statement over F_2, F_3, F_5, F_7 (auditor's pencil search, positive controls); numerics of 652 reproduced with an independent optimiser | C9 (3,3,3) over F_2 (63^3 triples, needs C) ; after run 325: C9 (3,3,3) is covered by R143 (row 26c-21t), no longer needed |
| 26c-21s | SLICE_STRENGTH_FQ_CLAUDE.md lines 1168 to 1207 (rounds 656 to 660: facts on W^(+)k, F058, R141 constant thresholds, round 659 assessment, R142 Q(W^(+)k) = k) | done (literature of 659, 660 not opened; Q(W^(+)3) over F_2 not recomputed) | 2026-12-12 | 7c66038 (lines unchanged since the research session) | no gap found; R141 (a) run as an algorithm for q = 2, r = 2; Det criterion over F_3, F_5, F_7; substitution step of R142 on 1021 random stars; F058 reproduced ; pass 2 on 2026-12-20 (run 325, blob 0eaf6d58d1): no gap found, R141, R142, facts of 656 rederived; Q(W^(+)3) = 3 over F_2 confirmed by an independent exhaustive search (12301 pencils, no triple); R142 step on 2656 random stars over four fields; F058 reproduced independently | cited literature; Q(W^(+)3) over F_2 in C ; after run 325: Q(W^(+)3) over F_2 done; left: Q(W^(+)4) over F_2, Q(W^(+)3) over F_3 by machine; Chen-Ye citations unverified |
| 26c-21t | SLICE_STRENGTH_FQ_CLAUDE.md lines 1208 to 1265 (rounds 661 to 665: R143 degree <= 2, F059 and claw addendum, R144, F060, R145) | done (author programs not read; mu on R136 gadgets, R136 in Z* not re-derived) | 2026-12-12 | 7c66038 (lines unchanged since the research session) | no gap found in R143 (first hypothesis), R144, R145, claw addendum; false 'equivalently' in the statement of R143 annotated (4-cycle support, Q = 1, alpha = 2); two false formulas of round 664 corrected (independent S; nu_ind = n + #{m_e = 3})  ; pass 2 on 2026-12-20 (run 326, blob 0eaf6d58d1): no gap found in R143, R144, R145, claw addendum (rederived; R143 on 80 supports with an independent exact solver; nu_ind facts at 2513 centres); ERROR E326 in a remark of round 662 ('mu = sum 2k_x on the gadgets' is false: mu = alpha >= sum 2k_x + 1; annotated, no consequence); MINOR M326 round 664 (three neighbours needs linearity) | after run 326: gadget items closed (Z*, not Z_cl, tight, mu from the definition); L, L* are conjectures; unsatisfiable gadgets not built in this pass |
| 26c-21u | SLICE_STRENGTH_FQ_CLAUDE.md lines 1269 to 1330 (rounds 666 to 672: F061 W8, substitution invariant mu F062, C669 pivot lemma, claw lemma certificates, round 671 example) | done (SAT / ILP data lines, gadget values, author programs NOT rerun or read) | 2026-12-12 | 0a6f59a | no gap found in the proved parts (pivot lemma, kill certificates, equivalence C669 <=> claw lemma, example of round 671); MINOR annotated: W8 has Q = 3 over F3 only for an even number of coefficients -1 (odd: Q = 2 = nu_ind)  ; pass 2 on 2026-12-20 (run 326, blob 0eaf6d58d1): no gap found (pivot lemma, kill certificates, C669 <=> claw lemma rederived; the four kill triples are all; W8 and the merged support of 668 confirmed; 671 example over F_2, F_3, F_5, F_7; claw lemma r = 4 on 3977 tensors) | data lines with a SAT solver; W8 sign classes over F5, F7; claw lemma at r = 5 |
| 26c-21v | SLICE_STRENGTH_FQ_CLAUDE.md lines 1331 to 1374 (rounds 674 to 677: value-deletion rule, format reduction, full case structure, steps (1) to (8) toward Lemma F) | done (gadget data of 675, counts of 676 / 677, padding obstruction of 676 NOT checked) | 2026-12-12 | 0a6f59a | no gap found in steps (1) to (8) (checked by hand and on 2885 full restrictions, d <= 3); two MINOR annotated in 677 (6), (8) (c_{y2} != 0; support of c_y is {j} or {i, j}) ; pass 2 on 2026-12-20 (run 327, blob 96b0a35365): no gap found in steps (1) to (8) on EVERY full restriction over F_2 (377814 restrictions, d <= 3; 1728 at d = 4); format reduction confirmed against the definition; Lemma F holds on 3000 tight supports with d = 4; MINOR M327 (padding obstruction: reason incomplete, correct count d_c = T + (U_c + m)/2, annotated) | step (8) with t alive never occurred (needs larger formats or a proof); F_3; data lines still not reproduced |
| 26c-21w | SLICE_STRENGTH_FQ_CLAUDE.md lines 1375 to 1423 (rounds 678 to 684: pattern version, index structure, 681 observation, row replacement, R146 2-SAT, R147 bounded deficiency, hereditary fullness) | done (all data lines NOT reproduced; author programs not read) | 2026-12-12 | 130c0f8 (research: 10e0184) | no gap found (R146 on 8205 selections, R147 on 5000 supports, row replacement on 19217 cases); MINOR annotated in round 680 (loop has one orientation; a double edge is not a whole component) ; pass 2 on 2026-12-20 (run 327, blob 96b0a35365): no gap found in R146 (exhaustive in [3]^3 and [2]x[4]x[4]), R147, index structure, 681 observation, row replacement (all restrictions); ERROR E327 in a remark of round 679 (dichotomy Hall type / surround type not exhaustive, 6-cell tight counterexample Z0 with covering number d; annotated, no registered consequence) | class (ii) of the E327 annotation: non-fullness is only empirical there; F_3; data lines still not reproduced |
| 26c-21x | SLICE_STRENGTH_FQ_CLAUDE.md lines 1424 to 1470 (rounds 686 to 690: R148 and its strengthening to clean restrictions, torus degeneration) | done (rounds 686, 687 first part are heuristic and were only read; data lines NOT reproduced) | 2026-12-12 | 130c0f8 (research: 10e0184) | R148: gap repaired (steps 687 (c), 688 (d) treat a double edge as a whole component: false in characteristic != 2, 6-cell example; new Lemma DE and rewritten selection argument in the Auditor revision of run 173; original proof complete over F2); torus degeneration: no gap found ; pass 2 on 2026-12-20 (run 328): no gap found; Lemma DE rederived and exhaustive over GF(3), GF(4), GF(5), GF(7), GF(8), GF(9); the original steps also fail over GF(4) (example); planted double-edge test 94869 of 94869 | the repair needs an independent reader; planted test with a double edge plus pendant edges; characteristic 2 fields larger than F2; do later files quote the double-edge step ; after pass 2: planted tests with vanishing cells and longer cycles; GF(16); a human reader for Lemma DE |
| 26c-21y | SLICE_STRENGTH_FQ_CLAUDE.md rounds 691 to 696 (deficiency-k remark, R149, corollary of 693, components of 694, cancellation deletion lemma, example of 696) | done (data lines of 693 to 696 NOT reproduced; author programs not read) | 2026-12-12 | aaa9b8c (research: 10e0184) | no gap found; induction step of R149 tested universally (37732 steps, F2, F3, F5, both readings of 'proportional'); d <= 2 enumeration redone; 696 example exists over F2 (exhaustive); four MINOR reading points in the Auditor revision ; pass 2 on 2026-12-20 (run 328): no gap found; S(Z, X) itself on all F_2 restrictions of 443 full supports (d <= 4), 215308 instances; census 19 reproduced; MINOR M328 ('212' is a labelled count, 4 non-tight classes) | S(Z, X) at d = 5; the census of 19 supports with d = 3 (round 694) with own code ; after pass 2: S(Z, X) at d = 5 or over F_3 (new enumerator needed) |
| 26c-21z | SLICE_STRENGTH_FQ_CLAUDE.md rounds 699 to 703 (Lemma K', R150, R151, first sentence of 703) | done (data lines and F069 NOT reproduced; rounds 697, 698 are not in the file) | 2026-12-12 | 5b2f2d9 (research: 10e0184) | Lemma K', R150, normal form of R151: no gap found; ERROR in the last clause of R151 and the first sentence of 703 ('a zero column needs (B, C) with a different row space'): counterexample over F2 on Z = {(0,0,0),(1,1,1),(2,2,1)}; corrected criterion for L = E_jk proved in the Auditor revision (r = 2: always reachable by basis change) ; pass 2 on 2026-12-20 (run 329, blob e8004e3798): no gap found; R150 and Lemma K' on 13500 restrictions of supports (4746 hard); run-174 criterion rederived independently and confirmed on 535 single-entry hard cases on supports (0 mismatches); no later file uses the false clause | the criterion needs an independent reader; does F096 / R174 / R186 / R208 (codimension one) rely on the false clause (grep found no use); general L ; after pass 2: general L (rank 1 not single entry, rank 2); a human reader for the criterion |
| 26c-21aa | SLICE_STRENGTH_FQ_CLAUDE.md rounds 704 to 707 (R152, R153, R154, R155: Lemma F for d <= 4) | done (Groebner runs of R152 / R154, SAT runs, C707 data NOT reproduced; author programs not read) | 2026-12-12 | ed75786 (research: 10e0184) | no gap found; census 19 and 182064 / 101904 / 96960 / 312 reproduced; R155 certificate reproduced with own code (d = 3: 6498 cases, d = 4: 195000 cases, none survives); soundness controls on 2500 sampled full restrictions ; pass 2 on 2026-12-20 (run 329): no gap found; non-fullness by exhaustion over B (no propagation): 19 supports of d = 3 over F_2, F_3, F_5, F_7 (F_11, F_13 for 11 of them), 312 supports of d = 4 over F_2, 132 of them over F_3 | C707 backtracking data (d = 5, 6); the d = 5, 6 certificates of R160, R173 when their rounds are reached ; after pass 2: d = 4 over F_3 for the other 180 supports (fullp, about 10 min), over F_5 |
| 26c-21ab | SLICE_STRENGTH_FQ_CLAUDE.md rounds 708 to 713 (F070, F071, R156, R157, R158, R159, F072) | done (author data of F070, F072 and of rounds 710 to 712 not reproduced; author programs not read) | 2026-12-12; pass 2 2026-12-20 | f376d2c (research: 10e0184); pass 2 blob 630f6b1748 | no gap found; R157 / R158 rederived, Hall argument and three implicit facts written in the Auditor revision; MINOR: F071 example has three PIMs (inline note), all-pairs hypothesis of the status sentence of round 712; tested on about 7000 constructed all-rank-1 restrictions over F2, F3, F5, F7 and exhaustively for d = 2 over F2 ; pass 2 on 2026-12-20 (run 330): no gap found; R157 / R158 on ALL all-rank-1 full restrictions over F_2 of all 199 supports of d = 3 (1151868) and of all 1743 supports of d = 4 with nb <= 5 (529416), plus 60 sampled supports with nb = nc = 6; R159 on all 2600916 full restrictions of d = 3; existence of a type proved (Auditor revision) | d >= 4 thinly covered by the sampler (construct() rarely succeeds): a sampler that starts from a PIM-containing support and perturbs the monomial restriction would cover d = 4, 5 ; after pass 2: d = 5 (lister stops at d = 4); exhaustive over F_3 at d = 3 (fullp of run 329 lists existence only); R156 at the propagation level not retested |
| 26c-21ac | SLICE_STRENGTH_FQ_CLAUDE.md rounds 714 to 729 (F073 to F082, C710 to C713, R160, R161, round 729 remark) | done for the hand statements; data of F073 to F082, C711, C713 and the d = 5 census of R160 NOT reproduced (no SAT library) | 2026-12-12; pass 2 2026-12-20 | f376d2c (research: 10e0184); pass 2 blob 630f6b1748 | R161, round 729 remark: no gap found (R161 tested with an own backtracking solver of the reduced system); R160: rules sound, matching counts and orbit numbers reproduced, census not reproduced ; pass 2 on 2026-12-20 (run 330): ERROR E330 in the second sentence of the round 729 remark (fixed (B, C): 'iff the group matrices span only r dimensions' false, 3-cell counterexample, annotated, no consequence); census input counts 3321 / 1745 (d = 4) and 64341 / 43095 (d = 5) reproduced; R161 not retested | R160 census for d = 5 with a pure-Python solver (solutions() of audit_slice_strength_fq_r714_729.py extended to rank-2 cases; 43095 supports without PIM) ; after pass 2: the SAT side of R160 is still unreproduced (needs a complete solver of the zero-pattern system with rank-2 cases on the 43095 supports; audit_r721_r722_counts_pass2.py lists them) |
| 26c-21ad | SLICE_STRENGTH_FQ_CLAUDE.md rounds 731 to 748 (C714: R162, R163, R164, R165; C713 to C716 and F085 to F087 are data) | done for the proofs; data of rounds 731 to 745 and the d = 5, 6 sample counts of 747 / 748 NOT reproduced | 2026-12-12; pass 2 2026-12-21 | f6d06a3 (research: 10e0184); pass 2 blob 487646f8fb | R162, R163: no gap found. R164, R165: gap repaired: (1) one-path Lemma of 747 false in its last clause (one-sided path: the excluded value is always covered); (2) 'a cycle through e_c contains only p and possibly q' false with vanishing cells (3-group example); cycle and vanishing-cell sketches replaced by auditor Lemmas C, D; statements unchanged ; pass 2 on 2026-12-21 (run 331): no gap found; Lemmas C, D of run 176 reread cold and confirmed on ALL solutions of the abstract cycle system (k <= 6, control fails); sharpening: q is adjacent to p on the cycle and, with a forced group, takes a b-value of p | Lemmas C and D are auditor hand proofs: reread them cold; rerun t1 / t4 at d = 6; R164's cycle hypothesis is vacuous (check that R166 onward do not rely on the false sentences) ; after pass 2: Lemmas C, D need a human reader, not a third AI pass; t1 / t4 at d = 6 still not rerun; data of rounds 731 to 748 still unreproduced |
| 26c-21ae | SLICE_STRENGTH_FQ_CLAUDE.md rounds 749, 750 (R166, R167; C717) | done for the hand statements; data NOT reproduced | 2026-12-12; pass 2 2026-12-21 | 948edc7 (research: 10e0184); pass 2 blob 487646f8fb | R166: no gap found. R167: gap repaired (length-2 segment in the crossed order g_1 = q_p', g_2 = q_p occurs and was not treated; both ends are degenerate) + contact wording; the sketch still has one unwritten step (simultaneous orientation with several rank-2 edges in one component); rule tested on 9318 solutions, no failure ; pass 2 on 2026-12-21 (run 331): R166 and R167 steps (1), (2): no gap found (exhaustive on abstract segments, k <= 4: one pattern for k = 2, the crossed one; none for k >= 3); R167 step (3): OPEN GAP as a written proof: the run-176 parenthesis (R158 between consecutive forced groups suffices) is withdrawn; missing = simultaneous compatibility of the (ii) demands of several rank-2 groups (shared runs of length 1, 2; common owner with two contact cells) | write the missing step or find where LEMMA_F_PROOF_CLAUDE.md does it; non-tight d = 3 support with mutual owners has solutions without PIM: check that R169 to R172 use tightness ; after pass 2: write the case analysis of item 4 of the Auditor revision of run 331, or test it: enumerate solutions with two rank-2 groups sharing a run or an owner and check that SOME orientation satisfies all (ii) (run 176 tested the rule on samples only) |
| 26c-21af | SLICE_STRENGTH_FQ_CLAUDE.md rounds 751 to 753 (Lemma S2, V3 / V4, F091, R168) | done for the hand statements; SAT data NOT reproduced | 2026-12-12; pass 2 2026-12-21 | 7894e87 (research: 10e0184, as recorded in run 176; only auditor commits since); pass 2 blob 8bd0d79806 | Lemma S2, F091, Steps 1 to 4 of R168 as local statements: no gap found (vanishing-cell case of q' written out). R168: OPEN GAP as a written proof (Steps 1, 4, 5 exclude forced takings only; compatibility of the R158 orientations with (ii) for x is not argued; = F109 / A1 of the research session, claimed repaired by R204 / R205); V5 tested on 65372 solutions, no failure; complete search on 440 supports without PIM: no solution ; pass 2 on 2026-12-21 (run 332): Lemma S2, 'at most one degenerate cell', Steps 1 to 4 of R168: no gap found, exhaustive on the abstract triple p, p', q' over all 3854 sharing patterns (16 killer patterns, all of the F091 shape; no vanishing cell of q' in a killer configuration); R168 as a written proof: OPEN GAP unchanged (final proof is Appendix B, row 26c-5i) | the open step is global (orientation compatibility), abstract local models cannot reach it; R204 / R205 in LEMMA_F_PROOF_CLAUDE.md still not audited as such; d = 5 samples thin |
| 26c-21ag | SLICE_STRENGTH_FQ_CLAUDE.md round 754 (R169, R170, Corollary) | done for the hand statements; SAT data NOT reproduced | 2026-12-12; pass 2 2026-12-21 | 45103f2 (research: 10e0184, as recorded in run 176); pass 2 blob 8bd0d79806 | no gap found (sketch level: orientation of the typed part relies on R158; one line added for walks with non-free interior groups); F = PIM(Z_P) in 42470 solutions (tight and non-tight), F empty only on non-tight supports; enumeration of L redone ; pass 2 on 2026-12-21 (run 332): no gap found; L empty exactly for the crossed four-share (third enumeration; crossed four-share has model solutions, so tightness is used); decoupling completed by three written facts D1 to D3 (degree 2, growth lemma, neighbours free or forced away) in the Auditor revision of run 332; pass-1 question on facing forced groups answered (excluded by the rules alone); one sentence of R170 (1) corrected (MINOR) | D1 to D3 are auditor text without a human reader; forced-run script only m <= 3; R170 (2) and Corollary not retested in pass 2; d = 5 thin |
| 26c-21ah | SLICE_STRENGTH_FQ_CLAUDE.md rounds 755, 756 (structure lemma S1 to S3, R171, Corollary C718, RC5 / R172, R173) | done for the hand statements; SAT data, coverage table and the d = 6 census NOT reproduced; LEMMA_F_PROOF_CLAUDE.md not read | 2026-12-12 | 3ef78d4 (research: 10e0184, as recorded in run 176; only auditor commits since) | structure lemma (complete enumeration, 7 patterns), R171, Corollary: no gap found; MINOR: R171 uses linearity (false without it: 6-cell example without PIM). R172: OPEN GAP as a written proof in this file (sketch; (a) and (c) false as written: free g = q_{q_p} reaches the j-cell of a shielded group, typed groups hold values of the j-cell; = F109 / A1); RC5 meets F in 199727 of 199727 solutions on tight supports (d = 3 to 6). R173: 93255 and 29 confirmed, census not reproduced | audit LEMMA_F_PROOF_CLAUDE.md with R204 / R205 / R214 (closes R168 and R172 or not); owner cycles of length >= 5 and more killers in the sample; the dangerous A1 sub-case of F110 |
| 26c-21ai | SLICE_STRENGTH_FQ_CLAUDE.md rounds 757 to 768 (760 reformulation, 761 image-level deletion lemma and pivot cases, R174 Sylvester rule, 767 rank rules and corrected normal form, 768 reformulation; the rest is a research diary) | done for the statements with an argument; ALL data lines, CEGAR / Groebner runs NOT reproduced; author programs not read (except r761_pivot2.py) | 2026-12-12 | 7810dfc (research: 10e0184, as recorded in run 176; only auditor commits since) | 760 (conditional on Lemma F), deletion lemma, R174 (complete check over F2, r = 3: 204480 solutions), 767: no gap found; ERROR in the 'special cases' sentence of 761 (pivot / extended pivot false: X = E_00 + E_02 + E_10; corrected iff-criterion proved; F094 counts are hypothesis counts); no registered result affected | the main part of the file is now audited up to round 768 (end of the research text); nothing specific here; the |K| >= 2 pattern claims are data only |
| 26c-22 | CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md (whole file, rounds 1094 to 1101: R241 to R247; Sections 1 to 11) | done | 2026-12-06 | blob b4d89e2d73 (commit 47570f7) and Section 11 of commit 12a5fc4, before the auditor revision | ERROR in a remark ("projection route saturated at N^(3/2)": false, refuted by R245; annotated); gap repaired (R243 regular part, all m >= 3); R241, R242 no gap found conditional on Kane-Williams as quoted; R244 (i), R245, R246, R247: no gap found; Lemma A exact in 81 cases | full text of Kane-Williams against R241; whether the k^2 in Lemma A can be k (data say yes); rounds after 1101; R245 / R246 are the results that most need a human expert |
| 26c-5 | remaining proof files added later (compare proofs/ with the audits/ file names): (TENSOR_RANK_LOWER_BOUNDS_CLAUDE and RES_PARITY_CLAUDE done: rows 26c-19a, b); the long ones: SLICE_STRENGTH_FQ_CLAUDE (2512 lines, slice it; lines 1 to 939 done: rows 26c-21a to 26c-21n; next slice from line 940), LOWER_BOUND_PROGRAM_CLAUDE_01 (done: rows 26c-18a to 26c-18d-2), STATUS_ROUTE_B_CLAUDE (proof content only), main body of papers/subrank_complexity.tex (prop:thr2, lem:proj, thm:fptR, prop:fpt), papers/partition_rank_hardness.tex, (quartic_strength_hardness.tex, quartic_strength_hardness_full.tex, strength_hardness_survey.tex done in runs 181, 182: rows 26c-5j, 26c-5k, 26c-5l), (slice_strength_all_fields.tex and additivity_small_cases.tex done in run 161: rows 26c-5c, 26c-5d); REVIEW_*, STATUS_CLAUDE_*, SUBMISSION_* are records, not proofs | no | | | |
| 26c-5c | papers/additivity_small_cases.tex (report on R088 to R091; 91 lines) against LOWER_BOUND_PROGRAM_CLAUDE_01.md rounds 486 to 512 | done (theorems rest on rows 26c-18d-1, 26c-18d-2; SAT runs, FO / SO tests NOT re-run) | 2026-12-11 | blob d9f36695e4 before the auditor notes (commit 884a6be, HEAD 19887d3) | hand statements: no gap found (SPLIT rederived and tested on all subspaces of F_2^6, F_2^7); gap repaired: the count of 11 nonzero GL_7(F_2)-orbits behind R089 was quoted from an unread preprint, now proved by the mass formula (orbit sizes of the 11 classes add up to 2^35 - 1); 6-variable orbit table, strengths and stabilizers of A, B reproduced without SAT; 2 MINOR | strengths of the seven s = 2 classes at n = 7 without SAT (extend s_le_1 of audit_additivity_small_cases_orbits.c to 7 variables); SAT-dependent rows |
| 26c-5d | papers/slice_strength_all_fields.tex (R092, R093; 85 lines) | done (Brand-Kaski-Wang unread; quoted SAT checks not reproduced) | 2026-12-11 | blob ecb8edc4be before the auditor notes (commit 884a6be, HEAD 19887d3) | no gap found; Lemma tested over F_2, F_3, F_5 in the polynomial ring; all four constructions tested (antichain, hs = hs_k = vc); exact S_(2,1) over F_2 on 12 instances; 3 MINOR (mirror formula is 0-based and wrong if read 1-based; placement of fresh variables for d >= 5; distinct sets) | a human with the Brand-Kaski-Wang paper should confirm the abstract's description of their proof |
| 26c-5e | papers/subrank_complexity.tex Sections 1 to 3, lines 13 to 92 (thm:det, thm:TH, cor:hard, prop:W1, witness description, prop:fpt, lem:proj, thm:fptR, prop:thr2); Appendix B checked unchanged since run 44 (git diff 3bdd5a46 HEAD touches lines 13 to 184 and 652 to 667 only) | done (inapproximability factors, small-bias constructions, Renegar's theorem NOT checked against the sources) | 2026-12-12 | blob 6587326cb4 before the auditor edits (research commit d90b43e4) | run 179: no gap found; wording MINOR fixed in prop:thr2 (the case of vanishing minors; original text kept in a tex comment); witness criterion against brute force (163840 pairs), lem:proj exact on 150 tensors, lowest-monomial argument on 400 matrices, prop:thr2 on 300 tensors; compiles | lem:proj with all three factors larger than mu (needs C); cited theorems with web access; audits/AUDIT_subrank_complexity_main.md pass 1 |
| 26c-5f | papers/subrank_complexity.tex Section 4, lines 93 to 134 (thm:mm, thm:mmn = R211 / R212, singular case at r = n^2 - n, polarised Segre paragraph) | done (SAT values 9, 12, KMZ and moment-polytope statements, exception clause of Dieudonne's theorem NOT checked) | 2026-12-12 | same blob | run 179: no gap found; misprint fixed in the block lemma; remark: t_1...t_r is squarefree, so Step 3 alone ends the proof of thm:mmn (Step 4 correct, not needed); Step 4 confirmed for all 6272 pairs (W, A) over F_2, n = 3; lower bound cells checked | equality case of Dieudonne over fields other than F_2 is cited only; Q(<3,3,3>) = 6 is the statement of this paper that most deserves a human reader; pass 2 of the same audit file |
| 26c-5g | papers/subrank_complexity.tex Section 5 (thm:r136 sketch, thm:lemmaF outline and remark, thm:condK, prop:acyclic, prop:cert, graph tensor paragraph, small instances) and Appendix A (lem:A0, lem:A1, lem:A2, proof of thm:r136) | done (SAT counts of the remark, statements quoted from [TR2], F_3 data for graph tensors NOT checked; unsatisfiable direction with distinct variables not re-run) | 2026-12-12 | blob 6587326cb4 (research commit d90b43e4) | run 179: no gap found; construction rebuilt from the paper text: colouring, linearity, forest, labels of lem:A2 on 300 formulas; nu_ind exact on small instances (26-cell instance: 11 < 12); no text changed | Appendix C (Computations) and the bibliography are the only unread parts of this paper; pass 3 of audits/AUDIT_subrank_complexity_main.md |
| 26c-5h | papers/subrank_complexity.tex Appendix C (Computations) and the Remark after thm:lemmaF (computer verification for d <= 6), against experiments/s22/r722_sat.py, r722_chunk.py, r723_chunk.py, r724_sat.py, r737_drive.py, r906_recheck.py, r722_out/, r723_out/ | done (SAT scripts not run: no PySAT; d = 6 pattern census re-run only on a sample and a part, see the audit file; r896, r899 and review* except review866/pat.py not read) | 2026-12-12 | blob 5aa5dd0c88 before the auditor revision | run 180: no gap found; MINOR fixed: three inexact statements of Appendix C (d = 5 driver name; MiniSat used for d = 6; tightness test of the census is floating point, exact confirmation added for all 66 pattern supports); census rebuilt without SAT: d <= 5 complete (64341 / 43095 / 6, none tight), d = 6 filters complete (1711989 / 1337124), the 60 d = 6 patterns re-found and exactly non-tight | DONE in run 181 (pass 5 of the audit file: all 1337124 instances, 60 patterns, none tight; data in audits/data/appC_d6_patterns_run181.txt). Old note: finish the d = 6 pattern census with audits/scripts/audit_subrank_paper_appC_search.c (measured: 6 of 40 pieces = 200932 instances in 9.5 minutes on 2 cores, 20 patterns, none tight; the whole census needs about 65 minutes on 2 cores, so two runs: sort the dump file to make the pieces reproducible, record finished pieces in audits/, or first improve the search, for example by branching on a shared value); identify the '6-cell obstruction' of the outline; PDF not rebuilt |
| 26c-5i | LEMMA_F_COMPLETE_CLAUDE.md (458 lines; history file of the proof of Lemma F) against Appendix B of papers/subrank_complexity.tex, differences only | done (arguments identical to Appendix B not re-audited; scripts named in the file not run) | 2026-12-12 | blob 403dd390e0 before the auditor revision | run 181: as a standalone proof OPEN GAP: ERROR in 4.1 last clause and in the cycle sentences of 4.2 / 4.3 (counterexample d = 3, tight, 0/1 restriction, cycle p, o, f with a second forced group); unproved: mixed case of G1, siblings of a killer group, assembly 6.2 (G873); all five resolved in Appendix B (runs 41 to 44: no gap found); Auditor revision appended; the 6-cell obstruction of the outline identified (support of Lemma G1, four groups) | LEMMA_F_PROOF_CLAUDE.md (571 lines) is an older assembly of the same text: not worth a pass unless a registry row cites it as the proof; a pattern-level census at d = 3, 4 of lem:B-toggle (cycles with forced groups) would test the corrected statement directly |
| 26c-5j | papers/quartic_strength_hardness.tex (141 lines; R077 to R083 as a paper) | done (no new program; quartic_strength_hardness_full.tex not read) | 2026-12-12 | blob 44bae05fc5 before the auditor revision | run 181: gap repaired (Theorem 1: str >= s + k on satisfiable instances was not proved in the paper; one sentence added); all proofs rederived from the paper text, no other gap; MINOR: U'_0 undefined, 'sum of squares' needs coefficients; compiles, 4 pages | papers/quartic_strength_hardness_full.tex (29 KB) against this audit: check that it has the lower bound on YES instances and defines U'_0; the matrix-space bound: de Seguins Pazzis arXiv:1102.2493 abstract confirms it for fields with at least 3 elements, full text still unread |
| 26c-5k | papers/quartic_strength_hardness_full.tex (313 lines, 8 pages; R077 to R083, R086, R087 as a detailed paper) | done (Section 8, characteristic two, read for logic only: conditional on R007 / R087, row 26c-18c; scripts r465 to r478 of the appendix not re-run; citation Quinlan not read in full) | 2026-12-12 | blob 4861ff4 before the auditor revision | run 182: gap repaired (Section 7: str >= t in every case was not proved, one sentence added; Theorem 4.1: lifts of rank below rho, one sentence added); all proofs of Sections 2 to 7 rederived, no other gap; Step 3 defines U'_0 and treats the y, z terms; forward identity with explicit cofactors exact over Z on 3 formulas (all satisfying assignments), coefficients in {0, 1, -1}, k equal to the stated count; Step 4 table exact modulo a prime for s = 3 with the true D; compiles | the citation in full text; Theorem 4.1 and Proposition 5.1 have no machine test (thresholds out of reach); audits/AUDIT_quartic_strength_hardness_full_tex.md |
| 26c-5l | papers/strength_hardness_survey.tex (11 pages): Section 2 = verbatim copy of quartic_strength_hardness_full.tex Sections 2 to 8, Section 3 = verbatim copy of slice_strength_all_fields.tex (both by diff), Section 4 (open problems), Section 5 (checklist table) | done (Sections 2, 3 through rows 26c-5k, 26c-5d; Section 4 is a record of obstacles, only its checkable statements were tested; Shitov, Hastad, Arvind-Joglekar-Raja citations not read) | 2026-12-12 | blob 7c1a0f7 before the auditor revision | run 182: same gap repaired as in row 26c-5k (same two sentences); ERROR in a remark of Section 4 ('t = Theta(m)': the S_{2,2} instances have t = s + k = Theta(m^3)), annotated, no consequence; F034 data reproduced exactly (pr = tr on all 255 nonzero 2x2x2 tensors over F_2: 27 / 162 / 66); tr <= 6 pr checked by hand; pointer to the four reading notes of the slice paper added; compiles | nothing specific; re-audit only if modified |
| 26c-5m | papers/partition_rank_hardness.tex lines 1 to 111 (Lemma 2.1 constant-sum labelling, Theorem R094, corollary, R096, R097); the paper has 516 lines | done for this slice (results table of the introduction not checked; Blaser et al. and Sawin-Tao cited, not read; R094, R096, R097 by hand only) | 2026-12-12 | blob 504bb22 before the auditor revision | run 182: no gap found; MINOR in the proof of Lemma 2.1 (alpha in {-1,0,1} fails for k >= 4, conclusion unaffected) repaired by one parenthesis; injectivity step written out in the audit file; labelling tested on 16000 random hypergraphs with a negative control | next slice from line 112 (Section 4: R100, R101, R102, R114, direct reduction and gap lemma), then Sections 5 to 8, 9 to 11, 12 (Lemma F appendix by diff against subrank_complexity.tex); audits/AUDIT_partition_rank_hardness_tex.md |
| 26c-5n | papers/partition_rank_hardness.tex Sections 4 to 9 (lines 112 to 328 of blob 2865321: R100, R101, R102, R114, direct reduction and gap lemma, R098, R099, R116, R103, R107, R109, R108, R106, R104, R105, Section 7 remarks, R117, R111, R110, R112, R122 to R124) | done for this slice (two paragraphs of Section 7 that depend on R136 deferred; quoted theorems not read, two statements seen through a web reader; numerical range of R110 not rerun) | 2026-12-12 | blob 2865321 (commit 2ca8207) before the auditor revisions | run 183: gap repaired in the UG clause of R104 and R105 (n_12 = O(VC) needs Nemhauser-Trotter, known in the notes since run 164 but not carried into the paper); three MINOR parentheses (K_4 components in R100, source of the bounded-degree 1.36 in R102, copy cycle of length one in the gadget); everything else no gap found; gap lemma tested with exact VC on 372 instances | next slice: Section 10 (R128 to R134; R133 (b) is a declared sketch), Section 11 with the deferred paragraphs, appendix by diff; the gap lemma test has few unsatisfiable instances: plant minUnsat >= 2; open [DS] for the bounded-degree statement; audits/AUDIT_partition_rank_hardness_tex.md |
| 26c-5o | papers/partition_rank_hardness.tex Section 10 (lines 342 to 373 of blob 76a5fd8: R128 / R129, R130 to R132, R133 / R134) | done for this slice (R133 (b) is a sketch declared by the paper; quoted theorems not opened) | 2026-12-12 | blob 76a5fd8 (commit 6329602) before the auditor revisions of run 184 | run 184: no gap found; two MINOR parentheses (R129 needs t <= n - 2: with t = n - 1 and an isolated vertex the equivalence fails, known in the notes since run 168 and not carried into the paper; R130 (1) needs the 3-colouring); R133 (a) exponent inequality and exact expected bias in four small cases | Section 11 next; uniform degree bound D(n, eps) of R134 is unwritten; linear Cauchy-Davenport at its source |
| 26c-5p | papers/partition_rank_hardness.tex Section 11, first half (cell graphs, R135, F055, R136 statement, R137, R142, R143, Lemma lem:Qsr; lines 380 to 439 as of commit bac78b3) | done for this slice (R136 is quoted from the companion paper; data sentences and the remarks after R143 on support functionals not checked) | 2026-12-12 | commit bac78b3 before the auditor revisions of pass 6 | run 184: no gap found; two MINOR parentheses ('properly edge-coloured' is false beyond degree 2; slice case of R135); the unwritten case check of R135 written out and confirmed exhaustively on the 4 x 4 x 4 grid | from R138 (line 441 of blob 8eea620) to R209; deferred paragraphs of Section 7; appendix by diff |
| 26c-5q | papers/partition_rank_hardness.tex Section 11, second half (R138, R145, R146 / R147, Lemma F statement, R209; lines 441 to 486 as of commit 4df4671), the two deferred paragraphs of Section 7, Sections 12, 13 and the appendix | done for this slice (Q(A) <= 3 of R138 not re-run, see run 48; Lemma F and R136 are black boxes from the companion paper; data sentences not checked; Sections 12, 13 read for consistency only) | 2026-12-12 | 4df4671 before the auditor revisions of pass 7 | run 185: no gap found; three MINOR annotations (L* is equivalent to (Q) on the class Z only; stale sentence on fullness now settled by Lemma F; misquotation of R150 in the open problems, explicit 3-cell instance) | the paper is now read completely (passes 1 to 7); a later pass: rebuild the PDF; re-run Q(A) <= 3; the introduction claims against the theorems |
| 26c-5r | STATUS_ROUTE_B_CLAUDE.md (4080 lines, running status log; proof content only), header and rounds 770 to 779 (lines 1 to 194: normal form F096, round 774 explicit point, R175, R176, R177, F098, R178) | done for this slice (CEGAR runs, Groebner verdicts, timings, rule implementations and header counts not checked; sympy not available) | 2026-12-12 | 12764f4 | run 185: no gap found; three MINOR bracketed notes (R150 quoted without its second alternative, twice; misprint in R175 (b)); exact points of rounds 774, 777 reproduced with fractions; R175 / R178 pattern arguments confirmed exhaustively over F_3 | from round 780 (R179 binomial lattice rule, R181, R182, R183, ...); audit file audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md |
| 26c-5s | STATUS_ROUTE_B_CLAUDE.md rounds 780 to 790 (lines 197 to 344: R179 statement and hand derivation, cores of round 781, R180, R181, R182, R183) | done for this slice (CEGAR runs, sympy Groebner verdicts, lattice code of R179, soundness generator and core sizes not checked; rounds 786 to 789 are engineering) | 2026-12-12 | 12764f4 (file last touched by auditor commit 7a4da2e) | run 186: R179, R180: no gap found; R181, R183: gap repaired (the clause 'over every field' is not supported by the code, which records neither the coefficient of a closing monomial nor the integer content of factorizations; all recorded verdicts confirmed over every field by an independent division-free propagator over Z, mod 2 and mod 3, and one four-line hand proof for r789_dump_4_191_1); R182: verdicts over Q only (note) | a later pass: the lattice code of R179; whether any later every-field statement rests on R181 / R183 / Groebner verdicts alone (at d = 4 none: superseded by R190 to R192) |
| 26c-5t | STATUS_ROUTE_B_CLAUDE.md rounds 791 to 806 (lines 346 to 515 before the notes of run 186: R184, R185, R186, R187, method of R188 and round 800, R189; R190 to R192 are row 26c-2) | done for this slice (finite-field runs, F_5 segments, isomorphism-type counts of round 805, round 806 data not checked) | 2026-12-12 | 12764f4 | run 186: no gap found; R186 proved in both directions and confirmed exhaustively (d = 3, F_2) and by samples (d = 4, F_2, F_3); isomorphism of the seed-191 support with the polarized Segre support found by search; Q < 3 over F_2 reproduced by the generic R189 criterion; |Lambda| = 64, 128 reproduced | from round 807 (general-d F_2 checker, d = 5 types); the '2 isomorphism types' count of round 805 |
| 26c-5u | STATUS_ROUTE_B_CLAUDE.md rounds 807 to 815 (R193, R194, R195, F100, evaluation argument of round 811, deletion inequality of rounds 808 / 814 and F102) | done for this slice (d = 5 computations R196, classification R197, F101, F103, the F102 search, protocol paragraphs not checked) | 2026-12-12 | 12764f4 | run 186: no gap found; one MINOR bracketed note (full-support differences of R195 / F100 exist over every field, also over F_2: rank-2 idempotents; 560 pairs over F_2); R195 exhaustive over F_2 | from round 816; R196 / R197 (d = 5 over F_2) are unreproduced computations: an independent d = 5 checker for one type would be the valuable test |
| 26c-5v | STATUS_ROUTE_B_CLAUDE.md rounds 816 to 855 (lines 625 to 1117: reports of queue items 3, 5, 6, 7, 8, 9; rounds 844 to 855 contain only pointers to LEMMA_F_COMPLETE, Appendix B, LEMMA_K1 (R207, R208), R209, all with their own audits; F104 to F108 of FAILED_APPROACHES.md; 'W_k' and 'Mixed Lemma F' of OPEN_PROBLEMS.md; the proofs R198 to R206 are in files with their own audits) | done for this slice (SAT-based numbers, F104 search, F107 ILP, A1 / G4 censuses, DMZ citation not checked; two-clause C_k numbers only rerun with the author script) | 2026-12-12 | a05fef9 (only auditor commits since the last research commit) | run 187: no gap found; F106 reproduced independently over F_2, F_3 (one MINOR note: 1062 / 27100 count unordered pairs; 354 / 9060 multisets, 21 / 456 bad); C_0 = 14 of 24, C_1 = 0 for the one-clause gadget rebuilt; F108 holds over every field by hand | from round 856 (parameterized subrank, then the subrank paper rounds, R211 in round 872); an independent small test of W_1 over F_2 needs a subrank decision procedure (q3_f2 of audit_routeB_r791_806.py handles only d = 4 supports) |
| 26c-5w | STATUS_ROUTE_B_CLAUDE.md rounds 856 to 892 (lines 1118 to 1398: queue items 10 to 15; R210, F113 in SUBRANK_PARAMETERIZED; paper rounds; R211, R212; R213; G873 repair reports; R215) | done for this slice (literature statements, SAT pattern tests of rounds 876 to 881, round 882 numerics, searches of rounds 885 to 888 not reproduced; upper bound 12 of R213 for n = 5 NOT reproduced) | 2026-12-12 | a05fef9, blob 64a7a8e569 (only auditor commits since the last research commit) | run 188: no gap found; Q(<2,2,2>) = 2 confirmed without R186 over F_2, F_3, F_5 (exhaustive) and F_7 (orbit reduction), positive control passes; nu_ind(supp <3,3,3>) = 6 and nu_ind(supp <4,4,4>) = 9 confirmed by exact backtracking (no SAT); n = 5: a matching of size 12 found | from '## Round 893' (line 1399); R213 n = 5 upper bound: exhaustive search needs more than 280 s with audits/scripts/audit_r213_im_nnn.c (add degree pruning or the remaining S_5^3 symmetry); nu_ind(supp <n,n,n>) is a tripartite Ruzsa-Szemeredi number |
| 26c-5x | STATUS_ROUTE_B_CLAUDE.md rounds 893 to 956 (lines 1399 to 1660: queue items 15 to 27; Appendix B repairs R216, G898, R217; R218; F116 to F128; R219 to R226) | done for this slice (every named proof has its own audit file; data sentences, census counts, SAT and numerical searches, citations NOT reproduced) | 2026-12-13 | a05fef9, blob 64a7a8e569 (only auditor commits since the last research commit) | run 189: no gap found, except the side sentence of round 914 'cycle binomials' (false in the cyclic case, harmless; bracketed note); round 931 constant 10 rederived; F116, F117, F123 facts confirmed; MINOR: round 910 'weaker for n >= 4' is equality at n = 4 | from '## Round 957' (line 1661); the 229/6200 and 215/6200 toggling counts of rounds 896, 898 were never reproduced by an auditor |
| 26c-5y | LEMMA_K_IDEAS_CLAUDE.md (84 lines; K-O1 / F116, K-I1 / F117, K-I2, rounds 916, 917 data; first audit) | done (census counts of rounds 916, 917 not reproduced) | 2026-12-13 | 2836f5c, blob ba21168890 before the auditor note | run 189: gap repaired by annotation: K-I2 'the full minor of a cycle is a binomial' is false (two tight counterexamples: 6-cycle gives 2 pqr, 8-cycle gives 0); F116, F117: no gap found (border subrank 3 of <2,2,2> rederived) | exact Q over F_2 of the two degenerate cycle supports; rerun r916 / r917 if the census data exist |
| 26c-5z | STATUS_ROUTE_B_CLAUDE.md rounds 957 to 1073 (lines 1661 to 2133: queue items 28 to 39, R227 to R235, F129 to F131, C991; rounds 998 to 1073 are minimal-mode status lines) | done for this slice (every named proof has its own audit file; SAT and numerical data, referee reports, citations NOT reproduced) | 2026-12-13 | a05fef9 plus the auditor note of run 189 | run 189: no gap found; hyperdeterminant square criterion for the orbit of <2> confirmed on all tensors over F_3, F_5; nu(supp F[Z/m]) for m <= 9 | from '## Round 1074 (item 40 opened)' (line 2134) |
| 26c-5za | STATUS_ROUTE_B_CLAUDE.md rounds 1074 to 1122 (lines 2134 to 2332: queue items 40 to 50, R236 to R257, F132 to F144) | done for this slice (every named proof has its own audit file; integer programs, LP values, Monte Carlo, literature NOT reproduced; registry carry-over of the corrections of audit runs 55 to 61 not re-verified) | 2026-12-13 | a05fef9 plus the auditor note of run 189 | run 189: no gap found; R239 confirmed over F_2 for n = 2, 3, 4 by exhaustive search from the definition, lower bound for n = 5 | from '## Round 1123' (line 2333); registry carry-over of the corrections of audit runs 55 to 61 checked at the end of run 189 (rows R237, R241, R244, R250, R251 amended in place; R243 by the registry note of run 58): nothing to do |
| 26c-5zb | STATUS_ROUTE_B_CLAUDE.md rounds 1123 to 1150 (lines 2333 to 2444: end of queue item 50, items 51 to 57 round 6; R258 to R261, F145 to F153, C1135, C1142, C1147) | done for this slice (every named proof has its own audit file; SAT minimisations, Tribes and Monte Carlo runs, WL computations, literature NOT reproduced) | 2026-12-13 | blob 06bfe49bef (e120e00) | run 190: no gap found; LW1 protocol simulated exhaustively for n <= 8 and on random pairs to n = 1000; exact planted-model error of BP1 for five small (m, k, e); Tseitin-Karp table of round 1147 recomputed from the definition (identical) | continued in row 26c-5zc |
| 26c-5zc | STATUS_ROUTE_B_CLAUDE.md rounds 1151 to 1164 (lines 2445 to 2500: end of queue item 57 and item 58; R262 to R266, F154 to F158, C1151, C1152, C1159, C1162) | done for this slice (every named proof has its own audit file; gluing experiments, adversarial computations, simulations, the ChatGPT notes, literature NOT reproduced) | 2026-12-13 | blob 06bfe49bef (e120e00) | run 190: no gap found; SAND, ASM, Theorem BAND, SNC (a), CF (3) rederived; Theorem BAND confirmed at n = 6 with genuine Berkowitz circuits and with the extreme sandwich functions (12600 bands, 0 failures); SNC breakpoint bound confirmed | continued in row 26c-5zd |
| 26c-5zd | STATUS_ROUTE_B_CLAUDE.md rounds 1165 to 1174 (lines 2501 to 2540: queue item 59; R267, R268, F159, Lemmas SP, GR, ID, NP, MED, CD, ALPHA, COMP, KC, PC) | done for this slice (every named proof has its own audit file; probe numerics, statistic batteries, sprinkle ratios, the ChatGPT theorems, literature NOT reproduced) | 2026-12-13 | blob 06bfe49bef (e120e00); MILESTONE_B_FILTERS_CLAUDE.md Section 33 annotated | run 190: no gap found; one MINOR: the Monte Carlo table of Lemma PC recomputed exactly at first order (15 values within 0.022; triangle 1.048, not 'at most 1.04') | from '## Round 1175 (item 60, round 1/10)' (line 2541) |
| 26c-5ze | STATUS_ROUTE_B_CLAUDE.md rounds 1175 to 1194 (lines 2541 to 2620: queue items 60, 61; R269 to R281, F160 to F165, CT60, SPW, Conjecture DC) | done for this slice (every named proof has its own audit file; r1178 to r1181, r1186, r1187, r1189 and the giant-part half of r1193 NOT re-run) | 2026-12-13 | blob 06bfe49bef (HEAD 64656bf) before the notes of run 191; MILESTONE_B_FILTERS_CLAUDE.md blob d971dac69b, Sections 52, 53 annotated | run 191: no gap found in proved statements; MINOR: 'zero discrepancy' of round 1193 is one branch of the test, the total on SPW is Theta(1/n) (n * disc about 14 + 4); Conjecture DC (round 1194) false as stated: K_(q-2) join C_5 through u, ratio (1 - w_a)/w_a + 2q(eps/p)^q, N(u) (q-1)-colourable; search of Section 53 reproduced exactly | from '## Round 1195 (item 62, round 1/10)' (line 2621); auditor variant DC' (R - v not q-colourable) is unproved: prove it or search 5 extras at q = 3 (needs C); OPEN_PROBLEMS and JOINT file still carry the original DC |
| 26c-5zf | STATUS_ROUTE_B_CLAUDE.md rounds 1195 to 1204 (lines 2621 to 2660: queue item 62; R282 to R286, F166, F167, C1201, VTW searches r1202 to r1204) | done for this slice (every named proof has its own audit file; r1195, r1197, r1199 and the random search r1204 NOT re-run; R282 still not rederived) | 2026-12-13 | blob 06bfe49bef (HEAD 64656bf) before the notes of run 191; MILESTONE_B_FILTERS_CLAUDE.md Section 62 annotated | run 191: no gap found; circulant search reproduced (285, 34, 12); MINOR: the VTW stress values of round 1203 omit the raised-codegree flips (total n * disc about 3 to 4, constant in m, not 'decreasing') | from '## Round 1205 (item 63, round 1/10)' (line 2661); check every later 'n * discrepancy' simulation of gated or codegree tests for the same omission (grep 'Mx<th2' / 'Mx>=th2' in experiments/s41) |
| 26c-5zg | STATUS_ROUTE_B_CLAUDE.md rounds 1205 to 1214 (lines 2661 to 2700: queue item 63; cyclotomic VTW hosts, R287, CT63) | done for this slice (lemmas have their passes in runs 74, 75; Section 72 beyond K_5 at p = 61, tri / twinco tests of Section 71 and p = 233 NOT re-run) | 2026-12-13 | blob 577314f92b (HEAD 12883ac) before the notes of run 192; MILESTONE_B_FILTERS_CLAUDE.md blob 85ef0261a2, Sections 62, 64, 71, 73 annotated | run 192: no gap found; three MINOR: totals 224 / 64 of round 1205 are cut by a 480 s limit (complete census 271 / 73); round 1212 values omit two flip types (codegree test: n * disc about 6, constant in m; this also corrects the run 191 figures: C_18 about 5, C_13 about 7); round 1214 reproduced exactly, full clique profiles and p = 109 added | (C') term on SPW (round 1193) not re-simulated; orbital constants of sparse patterns of size 8 to 12 were never computed |
| 26c-5zh | STATUS_ROUTE_B_CLAUDE.md rounds 1215 to 1224 (lines 2701 to 2742: queue item 64; R288 to R294, F169 to F171) | done for this slice (lemmas have their passes in runs 75, 76; grouping simulations r1215, r1216, r1219, r1222 NOT re-run) | 2026-12-13 | same blobs; Section 83 annotated | run 192: no gap found; random Cayley computations of rounds 1223, 1224 replicated with other seeds (saturated ratios K2 1.124, K3 1.188, K4 1.265; uniform flat) | from '## Round 1225 (item 65, round 1/10)' (line 2743); in any later simulation of a local test, count ALL planted pairs that change the statistic, including pairs not containing the test vertex |
| 26c-5zi | STATUS_ROUTE_B_CLAUDE.md rounds 1225 to 1234 (lines 2743 to 2785: queue item 65; R295 to R300, F172, C1228, C1229, DM, (SPR)) | done for this slice (lemmas have their passes in run 76 and row 26c-42j; r1226, r1227, r1231, r1232, r1234 NOT re-run; hypothesis (S) not examined) | 2026-12-13 | blob 43276de3a1 (HEAD 00b43dc) before the second notes of run 192; MILESTONE_B_FILTERS_CLAUDE.md blob b3eb81f291, Section 89 annotated | run 192: no gap found; Proposition DM confirmed by an exact formula for all connected F on <= 5 vertices (shift = c_F (k)_3 n^(v-3), c_F explicit) | write the expansion giving c_F as a proof; uniformity of DM in v(F); r1234 without the independence approximation |
| 26c-5zj | STATUS_ROUTE_B_CLAUDE.md rounds 1235 to 1244 (lines 2786 to 2825: queue item 66; R301 to R307, F173 to F175, C1243, C1243') | done for this slice (lemmas have their passes in rows 26c-42k to 26c-42m; r1236, r1238, r1241, r1243 NOT re-run) | 2026-12-13 | same blobs; Section 104 annotated | run 192: no gap found; exhaustive search of round 1244 reproduced (7,828,354 functions, 553 level vectors, maxima 0.4088 to 0.6292); two MINOR (grid-dependent 'maxima' of the ill-posed form; constant of C1243' is at least 0.6521 by AND of 17 bits) | from '## Round 1245 (item 67, round 1/10)' (line 2826); r1246, r1247 of row 26c-42m are still not re-run |
| 26c-5zk | STATUS_ROUTE_B_CLAUDE.md rounds 1245 to 1254 (lines 2826 to 2865: queue item 67; R308 to R315, F176 to F180, C1243'', C1249, C1252) | done for this slice (lemmas have their passes in rows 26c-42m to 26c-42o; Sections 108 to 114 compared, not rederived; r1248 n = 3000, r1249 to r1251, r1253, r1254 NOT re-run) | 2026-12-13 | blob 48ae4ad749 (HEAD ba251f0) before the notes of run 193; MILESTONE_B_FILTERS_CLAUDE.md blob 689196a9af, Sections 105 to 107 annotated | run 193: no gap found; exhaustive C1243'' maxima for M <= 6 reproduced (0.3023 to 0.4263); three MINOR (0.4904 is not the maximum over thresholds: 0.4926 at M = 400, sup tends to 1/2 from below; garbled comparison in Section 106; PL1 ratios are grid values); run 79 correction on F177 carried into the status text | from '## Round 1255 (item 68, round 1/10)'; LV1 / LVk against the literature is still the main open dependency of R309 to R312 |
| 26c-5zl | STATUS_ROUTE_B_CLAUDE.md rounds 1255 to 1264 (lines 2866 to 2905: queue item 68; R316 to R325, F181, C1257 to C1263) | done for this slice (lemmas have their passes in rows 26c-42p to 26c-42r; Sections 117 to 120, 122 compared, not rederived; r1258 NOT re-run) | 2026-12-13 | same blobs; Sections 116, 121 annotated | run 193: no gap found beyond the gap of R321 repaired in run 81 (round 1261 quoted the unrepaired constant: note added); Lemma ULR' confirmed for all 7581 monotone functions on 5 points and end to end on 4 vertices (6400 cases); table of r1256 reproduced in all 20 cells | from '## Round 1265 (item 69, round 1/10)'; row 26c-42r: C1265 false as stated, deduction of (H2) in R328 / R329 repaired: check that rounds 1265 to 1269 carry this |
| 26c-5zm | STATUS_ROUTE_B_CLAUDE.md rounds 1265 to 1274 (lines 2906 to 2945: queue item 69; R326 to R334, F182, F183, C1265 to C1272) | done for this slice (lemmas have their passes in rows 26c-42r to 26c-42t; Sections 126 to 134 NOT reread in this pass; the run 83 revision reread completely) | 2026-12-13 | same blobs; run 83 revision of MILESTONE_B_FILTERS_CLAUDE.md annotated | run 193: no gap found beyond the gaps repaired in runs 82, 83 (two carry-over notes: C1265 false as stated; ENC' removes the obstacle of round 1274); auditor Lemma ENC / Theorem ENC / Corollary ENC' reread as a hostile referee and retested independently (all families of 2-sets on 6 points; 6-vertex exact tests): no gap found | from '## Round 1275 (item 70, round 1/10)'; Lemma ENC still needs a human reader; R334 TRUNC by another route |
| 26c-5zn | STATUS_ROUTE_B_CLAUDE.md rounds 1275 to 1284 (queue item 70; R335 to R341, F185 to F188, C1276 to C1283) | done for this slice (lemmas have their passes in rows 26c-42t to 26c-42v; Sections 139 to 143 reread completely, 135, 136, 144 statements and auditor notes only, 137, 138 NOT reread) | 2026-12-13 | blobs as of commit 8d92f8e | run 194: no gap found beyond the gaps repaired in runs 83, 84; three notes (round 1276: R336 needs v_0 >= 8; round 1281: 'threshold satisfies (**)' false, not carried from run 84; round 1283: MINOR, F188 uses E[#top given maxdeg = d - 1] = O(1) without proof, Monte Carlo 1.23); RMI retested in exact arithmetic (3540 tests), threshold counterexample by full minimal-repair enumeration on 6 vertices and pointwise ratio 8.6e3 to 7.0e4, SLS on negation chains | from '## Round 1285 (item 71, round 1/10)'; RMI over ALL monotone functions on 4 vertices (7,828,354; needs C); a proof of E[#top given maxdeg = d - 1] = O(1) if F188 is ever quoted |
| 26c-5zo | STATUS_ROUTE_B_CLAUDE.md rounds 1285 to 1294 (queue item 71; R342 to R349, F189, C1284 to C1290) | done for this slice (lemmas have their passes in rows 26c-42w, 26c-42x; Sections 145, 146, 152 and the run 85, 86 revisions reread completely; 147 to 151 NOT reread) | 2026-12-13 | blobs as of commit 8d92f8e plus the notes of pass 22 | run 194: no gap found beyond the findings of runs 85, 86; OPEN GAP of R347 (c) (general vertex-local gates) stands; three carry-over notes (rounds 1286, 1287, 1292); auditor Lemma ACT' reread as a hostile referee and tested exactly on 6 vertices from the definition of activity (504 tests, j <= 3); CSV, GEO, DIFF re-implemented (0 mismatches; same method as run 85) | from '## Round 1295 (item 72, round 1/10)'; R344, R345, R346, R348 by a method other than exact polynomials in eps; ACT' at n where m* is small (exact formula for j = 3) |
| 26c-5zp | STATUS_ROUTE_B_CLAUDE.md rounds 1295 to 1304 (queue item 72; R350 to R357, F190, C1291 to C1294) | done for this slice (lemmas have their passes in rows 26c-42x, 26c-42y; Sections 155 to 164 and the run 86, 87 revisions reread completely; author Monte Carlo scripts NOT rerun) | 2026-12-13 | blobs 138260d6d4 (status), 0639a0b47a (milestone B), HEAD d3334d7 | run 195: no gap found; R356 as repaired in run 87; MINOR: DEG-EDGE (c) made explicit (mu_q^(L)(S) <= abs(S) a^2 C(C(L,2)-1, q-1)/q, series converges for sigma_S >= C e L^2 (2 + abs z)), which settles the author's self-critique (1) of round 1304; (c) tested end to end for clique and bipartite S (order attained); BIN-DIFF constant tends to 8/9 at j = 1, abs z = sigma/4 (0.64 of run 87 was for M <= 1600) | from '## Round 1305 (item 73, round 1/10)'; BIN-DIFF at M >= 40000 (script mode 'bindiff big' too slow in Python: write it in C with GMP-free modular or log arithmetic); (c) at kappa = log n |
| 26c-5zq | STATUS_ROUTE_B_CLAUDE.md rounds 1305 to 1309 (first half of queue item 73; F191, R358, R359, R360, R361, C1295 to C1297) | done for this slice (lemmas have their pass in row 26c-42z; only Section 169 reread completely; Sections 165 to 168 and the run 88 revision statements only; r1306 NOT rerun) | 2026-12-13 | blobs 30c3d3d32f (status), 13fcb8ba20 (milestone B), HEAD 51e7280 | run 195: no gap found beyond the findings of run 88 (R359 gap repaired, R360 ERROR repaired by DEC1', DEC1''), three carry-over notes (rounds 1307, 1308, 1309); Lemma PAR reproduced by an independent route (Gray code over all graphs, n <= 8; rank distribution for m <= 6; constant 1.646015) | from '## Round 1310 (item 73, round 6/10)'; DEC1' / DEC1'' by an independent route (still not done); PAR with the linear perturbation L at n <= 7 |
| 26c-5zr | STATUS_ROUTE_B_CLAUDE.md rounds 1310 to 1319 (second half of queue item 73, first half of item 74; C1298, C1299, R362 to R367, C1300 to C1304, F192) | done for this slice (lemmas have their pass in row 26c-42za and were not retested; Sections 170, 171 audited for the first time in row 26c-42z2; literature of rounds 1316, 1317 not checked) | 2026-12-13 | blobs a8baddc087 (status), 13fcb8ba20 (milestone B), HEAD 6b4acaa | run 196: ERROR in two data readings (round 1310: '5 se, 37 percent' is an outlier, true value -46.5 (se 5.7), 7.1 percent; round 1311: the signed tail of G2 at v_0 = 5 decays with n); no gap in a lemma beyond run 89; six notes (three carry-overs) | from '## Round 1320 (item 74, round 6/10)'; do later rounds quote the G2 data as evidence |
| 26c-5zs | STATUS_ROUTE_B_CLAUDE.md rounds 1320 to 1324 (second half of queue item 74; F193, F194, C1305, C1306, r1321, r1322, r1324; no R-numbered result) | done for this slice (carry-over check only; Section 182 reread completely, Sections 180, 181, 183, 184 run 90 notes only; nothing recomputed) | 2026-12-13 | blobs 0f033a75fb (status), 626aa4b6cf (milestone B), HEAD 3ec94c0 | run 196: no gap found beyond the findings of run 90 (ERROR in the reading of Section 182 was not carried into round 1322: note added); five carry-over notes | from '## Round 1325 (item 75, round 1/10)'; Sections 180, 181, 183, 184 were not reread line by line in this pass |
| 26c-5zt | STATUS_ROUTE_B_CLAUDE.md rounds 1325 to 1344 (queue items 75, 76; R368 to R386, F195 to F199, C1306 to C1313) | done for this slice (carry-over check; Sections 185, 190, 200 to 202 and Lemma LAYERS' reread completely, the other sections of 186 to 205 run 90 to 93 notes only; no Monte Carlo or mpmath table recomputed) | 2026-12-13 | blobs 4c5c59fec7 (status), 626aa4b6cf (milestone B), HEAD f211e64 | run 197: no new gap in the author's text beyond runs 90 to 93 (three ERRORs of those runs were not in the status lines: twelve notes); gap repaired in the auditor's own Lemma LAYERS' (false step k^15 n^(-5/2) <= polylog / N^2; statement unchanged); table of Section 202 re-derived, 240 new settings | from '## Round 1345 (item 77, round 1/10)'; a proof of LAYERS' (b) with a reasonable n_0; tables of Sections 197 to 199, 201 still not recomputed |
| 26c-5zu | STATUS_ROUTE_B_CLAUDE.md rounds 1345 to 1364 (queue items 77, 78; R387 to R406, F200 to F207, C1314 to C1319) | done for this slice (carry-over check only; Lemma CIDW reread completely, Sections 206, 208 to 226 run 94 to 96 notes only; one confirmation test, no table recomputed; literature unchecked) | 2026-12-13 | blobs 63783f3a13 (status), f4abe7fffb (milestone B), HEAD 4743d22 | run 197: no new gap beyond runs 94 to 96; fifteen carry-over notes (status lines of rounds 1346, 1349, 1353, 1354, 1364 stated withdrawn or unsupported conclusions); CIDW counterexample re-derived by hand and by a second program; OPEN GAP of R390 and of R407 (ii) stand | from '## Round 1365 (item 79, round 1/10)'; does item 79 (C1319, Thread B) build on the 1.5 log2 n cap |
| 26c-5zv | STATUS_ROUTE_B_CLAUDE.md rounds 1365 to 1384 (queue items 79, 80; R407 to R427, F208 to F217, C1319 to C1323') | done for this slice (carry-over check; Section 238 and the auditor lemma W_j <= 3 reread completely, other sections run 96 to 99 notes only; R419 table recomputed independently; no Monte Carlo table rerun; literature unchecked) | 2026-12-13 | blobs 53b7a9f8b3 (status), f4abe7fffb (milestone B), HEAD 77793d1 | run 198: ERROR in R419 (i), (iii): constant 1.62 and 'no depth loss' hold for the tested signal sets only (one signal leaf: 2.20 at d = 4, 3.44 at d = 10, about 4.1 at d = 30); no dependent result; seventeen carry-over notes (status lines of rounds 1365, 1369, 1373, 1379 stated unsupported conclusions); OPEN GAP of R407 (ii) and R410 stand | from '## Round 1385 (item 81, round 1/10)'; does item 81 use the refined envelope of R428 (run 99); R423, R426 Monte Carlo tables never rerun; a proof that W_j / sens_j is bounded on critical alternating trees |
| 26c-5zw | STATUS_ROUTE_B_CLAUDE.md rounds 1385 to 1404 (queue items 81, 82; R428 to R446, F218 to F224, C1324 to C1333) | done for this slice (carry-over check; Sections 250 (2), 252, 253 reread completely, other sections run 99 to 102 notes only; exact advantage of STARS computed; no Monte Carlo table rerun; literature unchecked) | 2026-12-13 | blobs 6752f40051 (status), 3e7ce16eee (milestone B), HEAD 1d65f1d | run 198: no new gap beyond runs 99 to 102; sixteen carry-over notes (status lines of rounds 1388, 1401 stated unsupported conclusions); exact STARS advantage = first term times 1.0150, 1.0140, 1.0000 (confirms the author and run 100); OPEN GAP of R444 (CAP) stands | from '## Round 1405 (item 83, round 1/10)'; exact advantage of depth-2 nested stars (same generating-polynomial method, two levels); R436, R443 Monte Carlo tables never rerun |
| 26c-5zx | STATUS_ROUTE_B_CLAUDE.md rounds 1405 to 1424 (queue items 83, 84; R448 to R467, F225 to F230, C1335 to C1349) | done for this slice (carry-over check; Sections 281 and MIX of 257 reread completely, other sections: verdict part of the run 102 to 105 notes only; R463 (ii), (iii) rederived and table recomputed; no Monte Carlo table rerun) | 2026-12-13 | blobs ec2657c01f (status), 433a1e0558 (milestone B), HEAD 39f974c | run 198: no new gap beyond runs 102 to 105; twenty carry-over notes (status lines of rounds 1408, 1419, 1421, 1423, 1424 stated unsupported conclusions); R463 now no gap found in all parts (pair term dominant up to l = k - 2; bound sharpened to min(mu, 1 + Delta/mu) rho(l)); OPEN GAP of R451, R461 (iii), R464 figure stand | from the heading of round 1425 (grep '## Round 1425'); does any later round price the positive plucking errors or still quote n^(0.44 k); the notes of runs 102 to 105 were read only in their verdict part in this pass |
| 26c-5zy | STATUS_ROUTE_B_CLAUDE.md rounds 1425 to 1444 (queue items 85, 86; R468 to R487, F231 to F235, C1350 to C1363) | done for this slice (carry-over check; Section 295 and the run 105 pricing note reread completely, other sections: first 900 characters of the run 106 to 109 notes only; final inequality of R477 rederived and pricing recomputed; no Monte Carlo table rerun) | 2026-12-13 | blobs 25201e0382 (status), 541b7b273f (milestone B), HEAD 3b47dd4 | run 199: no new gap beyond runs 106 to 109; twenty carry-over notes (status lines of rounds 1429, 1432, 1437, 1442, 1443 stated unsupported conclusions); MINOR on the auditor's own run 105 figures: n^2.8 .. n^15.8 become n^2.1 .. n^15.6 with the union bound over gates and plucking steps (form n^(c sqrt k) unchanged, limit 0.272 sqrt k); OPEN GAP of R472 (iv), R475 (iv), R480 (ii) stand | from the heading of round 1445 (grep '## Round 1445'); the run 105 notes in Sections 282, 285 still show the old figures (pointer added in the revision section only); Blasiok-Meierhofer parameter range at alpha = beta = ln n needs a human |
| 26c-5zz | STATUS_ROUTE_B_CLAUDE.md rounds 1445 to 1464 (queue items 87, 88; R488 to R507, F237 to F243, C1364 to C1379) | done for this slice (carry-over check; Section 325 and Lemma COUPLING reread completely, other sections: first 1000 characters of the run 109 to 111 notes only; Sections 312, 322, 323 have no note and were not reread; R507 verified exactly; no Monte Carlo table rerun) | 2026-12-13 | blobs 9c4db56325 (status), 07a0f56070 (milestone B), HEAD e56cc7a | run 199: no new gap beyond runs 109 to 111; twenty carry-over notes (status lines of rounds 1445, 1446, 1448, 1450, 1452, 1454 stated unsupported or withdrawn conclusions); R507 no gap found (cubic coefficient (e(N-2) - T)/2 >= 0, exact on 1094 graphs); OPEN GAP of R488 (iv), R489 (iv), R497 (ii) stand | from the heading of round 1465 (grep '## Round 1465'); Sections 312 (R494), 322, 323 have never had an annotated second reading; R490 (i), (iii), (iv) and R491 (iv) unchecked |
| 26c-5zza | STATUS_ROUTE_B_CLAUDE.md rounds 1465 to 1484 (queue items 89, 90; R508 to R527, F244 to F246, C1380 to C1392) | done for this slice (carry-over check; Section 326 reread completely, other sections: first 850 characters of the run 111 to 113 notes only; sections without a note not reread; R508 (ii) verified with an independent program; no author script rerun) | 2026-12-13 | blobs b965b3e0ec (status), 1834b86fc7 (milestone B), HEAD 1adc1ce6 | run 199: no new gap beyond runs 111 to 113; twenty carry-over notes (status lines of rounds 1473, 1474, 1478, 1480 stated refuted conclusions); R508 no gap found, two MINOR (matchings have g = 1 identically; C5 value at q = 0.25), proved remark g'(1) = -(2r - d)/(r ln 2) <= 0 | from the heading of round 1485 (grep '## Round 1485'); R512 to R514, R518, R519 have no annotated second reading in the section body; R508 (iii) pivot rules; second-order behaviour of g at q = 1 when d = 2r |
| 26c-5zzb | STATUS_ROUTE_B_CLAUDE.md rounds 1485 to 1504 (queue items 91, 92; R528 to R547, F247 to F263, C1393 to C1404) | done for this slice (carry-over check; Sections 346 to 356, 361, 363, 364 reread completely, for 357 to 360, 362, 365 to 367 headings, conjecture statements and all auditor notes; F259 and C1376 verified with independent programs; no author script rerun) | 2026-12-13 | blobs 08560ba639 (status), 5f4d6a7625 (milestone B), HEAD e3f311d3 | run 200: no new gap beyond runs 113 to 116; twenty carry-over notes (C1392 to C1395, C1397 to C1400, C1402, C1403 false; status lines of rounds 1486, 1488, 1494, 1497, 1502 to 1504 stated them as live); F259 reproduced for the first time (MINOR: failure range 0 < q <= 0.107 / 0.115); C1376 exact for all degree-2 polynomials on <= 7 variables, p <= 1/2 necessary | (continued in row 26c-5zzc; bullet format from round 1490 on); never re-run: N = 9 exhaustive run of R539, 361.1, 361.2, 362.2 to 362.4; 363.4 (iii) against the repaired R506 |
| 26c-5zzc | STATUS_ROUTE_B_CLAUDE.md rounds 1505 to 1524 (queue items 93, 94; R548 to R567, F264 to F274, C1405 to C1415) | done for this slice (carry-over check; Sections 368 to 389 reread completely; Theorem 377.2 and Lemma CUBIC-BIAS verified exhaustively with independent programs; no author script rerun) | 2026-12-13 | blobs 978848b85a (status), 5834adaffe (milestone B), on HEAD 47786173 | run 200: no new gap beyond runs 116 to 119, 125; twenty carry-over notes (C1406, C1407, C1409 false for general nu; 'cubic case reduced to C1415' OPEN GAP as stated; thresholds 837 / 1667); Theorem 377.2 exact on all cubic forms with <= 6 variables; CUBIC-BIAS on all degree-3 polynomials with <= 5 variables and all cubic parts with 6 | (continued in row 26c-5zzd); C1410 to C1415 untested; 377.2 for p off the grid k/20; an end-to-end test of TRI-UNCOND is impossible at small n |
| 26c-5zzd | STATUS_ROUTE_B_CLAUDE.md rounds 1525 to 1544 (queue items 95, 96; R568 to R587, F275 to F288, C1416 to C1429) | done for this slice (carry-over check; Sections 390 to 409 reread completely; SPARSE-VDC and SPLIT-PIVOT verified exhaustively with an independent program; STS rows of table 397.6 reproduced; no author script rerun) | 2026-12-13 | blobs 92d19ec2e9 (status), 964d7b3f21 (milestone B), HEAD 1e17245a | run 201: no new gap beyond runs 119 to 121, 162; twenty carry-over notes (391.1 constant repaired, 391.2 OPEN GAP, C1420 corrected, reduction to C1429 repaired to C1430; 'general cubic case reduced to C1429' OPEN GAP as stated: planted half not covered); SPARSE-VDC (d = 2, 3) and SPLIT-PIVOT exact on all polynomials of degree <= 3 with <= 5 variables and all cubic parts with 6; two new MINOR (planted STS bound at C(k,2) = N^0.76 vacuous for N < 2^399; C1418 needs a range of k) | from '- Round 1545 (topic check)' (grep it); C1416 to C1429 untested; planted SPLIT-PIVOT untested; SPARSE-VDC for d >= 4 only on a few polynomials (run 119); experiments r1541, r1542, r1543 never rerun; random-cubic rows of 397.6 |
| 26c-5zze | STATUS_ROUTE_B_CLAUDE.md rounds 1545 to 1564 (queue items 97, 98; R588 to R607, F289 to F304, C1430 to C1443) | done for this slice (carry-over check; Sections 410 to 429 reread completely; no proof rederived except the NEW points; no author script rerun) | 2026-12-13 | blobs caaec91c3e (status), 720b9822d5 (milestone B), HEAD fe606f7 | run 202: no new gap beyond runs 121 to 124, 162; twenty carry-over notes ('C1440 / C1441 implies the cubic case' OPEN GAP as stated: planted half; C1433, C1436 false as stated; Corollary of 414.2 repaired); NEW: literature lead, null half of C1417 from Briet and Castro-Silva arXiv 2212.13728 Theorem 1.8 (not verified against the PDF); MINOR: line of round 1556 overstated (threshold n^(2 - 4 delta - eps)); table 425.3 reproduced; nu_ind of the projective STS exact for m <= 5 | from '- Round 1565 (topic check)' (grep it); read arXiv 2212.13728 (Theorem 1.8, naturality of Schmidt rank, Section 3) and compare with C1458 / C1460 of rounds 1581 to 1586, which may be the same statement; C1437 untested; hill-climbing row of 425.3 and rows m >= 6 of 423.2 not rerun |
| 26c-5zzf | STATUS_ROUTE_B_CLAUDE.md rounds 1565 to 1584 (queue items 99, 100; R608 to R626, F305 to F324, C1444 to C1459) | done for this slice (carry-over check; Sections 430 to 449 reread completely; no proof rederived except the NEW points and part (a) of the repair of 449.2; no author script rerun) | 2026-12-13 | blobs b3a5bcea6a (status), 720b9822d5 (milestone B), HEAD 738043f | run 203: no new gap beyond runs 124 to 127; twenty carry-over notes (C1444 false as stated; 'C1440 / C1441 implies the cubic case' and 'cubic case reduced to C1458' OPEN GAP as stated; 441.4 and 449.2 repaired earlier); NEW MINOR: 'every fixed edge density' in rounds 1577, 1584 is p in (0, 1/2]; NEW: EXP-MOMENT + dual count verified end to end in exact rationals (274 instances, m = 2, 3); repair of 449.2 rechecked with other cells | from '- Round 1585 (topic check)' (grep it); E1 at m = 3 has few informative instances at small q (a C version could reach m = 4); p > 1/2 for the 4-clique parity is not covered by anything; Monte Carlo tables of Sections 433 to 439 and 447.2 never rerun |
| 26c-5zzg | STATUS_ROUTE_B_CLAUDE.md rounds 1585 to 1604 (queue items 101, 102; R627 to R646, F325 to F335, C1460 to C1473) | done for this slice (carry-over check; Sections 450 to 469 reread completely; S4/S5/S6_CHAIN not reread; rederived in this pass only: 462.1, 465.3, 466.2, corrected 466.3, monomial values of 451.2, degree argument of 468.1; no author script rerun) | 2026-12-13 | blobs b75dcf4ccd (status), 720b9822d5 (milestone B), HEAD 5c1ca05 | run 204: no new gap beyond runs 127 to 130; twenty carry-over notes (single-apex C1465, C1466, C1467 false as stated; 461.3 (a) repaired earlier; ERROR in the constant of 466.3 carried; s = 4, 5, 6 chains no gap found, conditional on R574, R575, R622, R643); NEW MINOR M1 (C1460 is sufficient for C1458, not 'exact'), M2 (wording of the open case of C1471); NEW: RANK-CODE SELECTION and its sharp form verified end to end in exact rationals (60 families; ball inequality to n = 40) | from '- Round 1605 (topic check)' (grep it); OPEN_PROBLEMS.md rounds 1594 to 1596, 1601 print the false forms without a note (shared file, not edited); tables 459.3, 460.3, 461.5, 462.3, 463.4 never reproduced; T2 at n >= 12 would need C |
| 26c-5zzh | STATUS_ROUTE_B_CLAUDE.md rounds 1605 to 1624 (queue items 103, 104; R647 to R665, F336 to F345, C1474 to C1479) | done for this slice (carry-over check; Sections 470 to 489 reread completely, 472 and 478 for the first time; SGEN_MULTIPARTITE not reread; rederived by hand: 471.2 (iv) check, 474.3, 476.2, 482.2, 485.2 (b), 486.2, 488.1; no author script rerun) | 2026-12-13 | blobs 2916471186 (status), 720b9822d5 (milestone B), HEAD 3ae58e5 | run 204 (second unit): no new gap beyond runs 131, 133 ('every fixed s' had an OPEN GAP for s >= 7 at that state, closed later; 'C1478 would close the cubic case': OPEN GAP of 447.3; C1478 a conjecture); NEW MINOR F1: Section 472 table, 0.620 is not the minimum at N = 4 (symmetric monomial form 0.6095; N = 5, 6 rows are search artifacts), note inserted after 472.3; values of 472.1 reproduced; C1478 sampled independently (2057 forms, 0 violations); single-slice inequalities exact to r = 400 | from '- Round 1625 (topic check)' (grep it); is 0.6095 the true minimum of arank^(0.9)/arank at N = 4, 5 (needs C); hill climbing of 478.2 and tables 484.2 to 488.2 never rerun by an auditor; write-up Sections 16, 17 (row 26c-43c) |
| 26c-5zzi | STATUS_ROUTE_B_CLAUDE.md rounds 1625 to 1644 (queue items 105, 106; R666 to R685, F346 to F350, C1479 to C1484) | done for this slice (carry-over check against runs 132 to 135; Sections 490 to 509 reread completely; SGEN, SPARSE_VDC, DET_FORM, C1458_PROOF not reread; no author script rerun) | 2026-12-13 | blobs 020a3d7311 (status), 03ef863886 (milestone B), HEAD 3a816c9 | run 205: no new gap beyond runs 132 to 135; twenty notes; NEW MINOR G1 (constants 0.6 to 0.7 of rounds 1631 to 1633 are sample minima; 0.4456 on three coordinates), G2 (round 1628: C1478 is sufficient, not equivalent); R681, R683 remain conditional on four external theorems, two of them never opened by an auditor | from '- Round 1645 (topic check)' (grep it); open arXiv 2404.19704, 2303.03485, 2212.13728 if a run has working web access (refused in runs 135, 205) |
| 26c-5zzj | STATUS_ROUTE_B_CLAUDE.md rounds 1645 to 1664 (queue items 107, 108; R686 to R705, F351 to F355, C1485 to C1493c) | done for this slice (carry-over check against runs 135 to 138; Sections 510 to 529 reread completely; hand lemmas of runs 135 to 138 not rederived; R697 (ii) still never audited) | 2026-12-13 | blobs e48924b3cc (status), 6614729e78 (milestone B), HEAD 44ba48e | run 206: no new gap beyond runs 135 to 138 (R702 gap repaired; GAP in the conclusion of F354); twenty notes; NEW MINOR W1 (round 1646: 'bounded U^D norm' means bounded below), W2 (F355: no mismatch at [aaaa]); large-rank side in every degree and R698 (iii) remain conditional on external theorems never opened by an auditor | from '- Round 1665 (topic check)' (grep it); R697 (ii): exact slice rank of the 2^14 balanced forms at N = 4 needs a C routine or GL_4 orbits (python: about 8 minutes) |
| 26c-5zzk | STATUS_ROUTE_B_CLAUDE.md rounds 1665 to 1684 (queue items 109, 110; R706 to R724, F356 to F363, C1493d to C1503) | done for this slice (carry-over check against runs 138 to 141; Sections 530 to 551 reread completely; hand lemmas of runs 138 to 141 not rederived; R722 is an outline, no verdict) | 2026-12-13 | blobs 5a425d78d0 (status), e0a6ae2449 (milestone B), HEAD b90872f | run 207: no gap in proved statements; ERROR in a conjecture, NEW: C1497 false at d = 4 (199 of 2^24 forms; basis-free version holds at d = 4); C1502 false at d = 5 carried; twenty notes; MINOR: 125 should be 25 (R715), wording of R711 (iii); H-TZ and external theorems never opened | from '- Round 1685 (topic check)' (grep it); basis-free C1497 at d = 5 (120 -> 465 * 16 pairs (U, u); needs a hostile search, the coordinate version fails at rate 1.2e-5); F358 counts; F363 N = 7 (author script needs more than 4 minutes) |
| 26c-5zzl | STATUS_ROUTE_B_CLAUDE.md rounds 1685 to 1704 (queue items 111, 112; R725 to R744, F364 to F371, C1505 to C1512) | done for this slice, with a weaker scope than rows 26c-5zzh to 26c-5zzk (author text of Sections 552 to 572 read completely; auditor notes of runs 141 to 143 read in part, verdicts carried from this checklist; no hand lemma rederived) | 2026-12-13 | blobs a0014788ba (status), a82d3cd304 (milestone B), HEAD 40d97016 | run 207: no new gap beyond runs 141 to 143 (interface gap of R726 to R728 repaired; ERROR in conclusions of R736 / R737 / C1508b and in the literature status of C1511); twenty notes; NEW MINOR in data: R733 values at D = 2, 3 and the D = 3 row of 568.2 are not maxima (MAJ3 = 1.5 rho; 39/128 at n = 6, D = 3) | from '- Round 1705 (topic check)' (grep it); R730 table 557.1, R737 table, 568.2, n = 7 rows of 569.2 never re-run; a later pass could reread the run 141 note (non-classical extension) line by line |
| 26c-5zzm | STATUS_ROUTE_B_CLAUDE.md rounds 1705 to 1724 (queue items 113, 114; R745 to R764, F372 to F376, C1513 to C1518) | done for this slice (author text of Sections 573 to 592 and the auditor revisions of runs 143, 144, 145, 157 inside them read completely; run 146 verdict on 591, 592 taken from this checklist; R752, R753 rederived by hand) | 2026-12-13 | blobs d3a39e6d0a (status), d48064a763 (milestone B), HEAD 312f0c09 | run 208: no new gap beyond runs 143 to 146, 157; carried ERROR: status sentences of rounds 1722 to 1724 false as written (R762 (i) withdrawn, F385; witness 21/8 > 2); NEW auditor lemmas: N_1 = d + 1 iff diagonal orbit, N_1 = d impossible; MINOR in data (law entry of 576.2 at u = 2) | from '- Round 1725 (topic check)' (grep it); a human should read the two short lemmas after Section 580; random rows of 576.2, 587.2, 590.2, R761 (i) never audited |
| 26c-5zzn | STATUS_ROUTE_B_CLAUDE.md rounds 1725 to 1744 (queue items 115, 116; R765 to R784, F377 to F385, C1519 to C1523) | done for this slice (author text of Sections 593 to 612 and the auditor revisions of runs 146, 147 inside them read completely; run 148 verdicts taken from this checklist; R768 row lemma, R770, R771 (ii), R772 (i) rederived by hand) | 2026-12-13 | blobs da67e8aeab (status), bdd736e4ac (milestone B), HEAD 35df2295 | run 208: no new gap beyond runs 146 to 148; carried ERRORs in conclusions (R765 'below a fifth'; cycle lengths 3 or 4; at most two modified witnesses; ZZ); NEW: R766 matching rows confirmed by an exact independent computation, MINOR 0.5971 at D = 32 | from '- Round 1745 (topic check)' (grep it); star rows of 594.1, d = 5 hill-climbing rows of 602, 605 to 607, table 610.2 never re-run |
| 26c-5zzo | STATUS_ROUTE_B_CLAUDE.md rounds 1745 to 1764 (queue items 117, 118; R785 to R804, F386 to F389, C1523 to C1529) | done for this slice (author text of Sections 613 to 632 and the auditor revisions of runs 148, 149, 150, 156 inside them read completely; R795 (a), (c), R798 (ii) for both beta rederived by hand; author programs not read) | 2026-12-13 | blobs db3526d843 (status), ad79bb6884 (milestone B), HEAD b9e2156 | run 209: no new gap beyond runs 148 to 150, 156; carried limits (mod-3 rule false at d = 6; cycle indicators; Y2); NEW: auditor lemmas A, B on disjointness of pendant trees; planted d = 6 test of R795 to R798 and the tree rule, 0 exceptions on 3.4 million 3-cycles | from '- Round 1765 (topic check)' (grep it); unselected tree nodes at level >= 2 (disjointness is data); R800 (ii), (iii), R801 (iii) to (v) never rerun |
| 26c-5zzp | STATUS_ROUTE_B_CLAUDE.md rounds 1765 to 1784 (queue items 119, 120; R805 to R824, F390 to F392, C1530 to C1537) | done for this slice, WEAKER scope (author text of Sections 633 to 652 and the auditor revisions of runs 150 to 152 inside them read completely; run 153 verdicts taken from this checklist; no proof rederived line by line) | 2026-12-13 | blobs 2921c6982a (status), 155c230644 (milestone B), HEAD b16affa | run 209: no new gap beyond runs 150 to 153; carried: K1 (R806), Q1 and P1 (R820), F392; NEW: machine check of the tree induction at k = 2, 3 with beta free (d = 7, 756,121 trees of depth 3), 0 failures | from '- Round 1785 (topic check)' (grep it); steps k >= 4 by hand only (needs a planted d = 8 chain: extend the pass 50 program to 256 points) |
| 26c-5zzq | STATUS_ROUTE_B_CLAUDE.md rounds 1785 to 1804 (queue items 121, 122; R825 to R844, F393 to F396, C1538 to C1547) | done for this slice, WEAKER scope for rounds 1785 to 1797 (verdicts of runs 153, 154, 157 taken from this checklist; Sections 666 to 672, R842 to R844 and the run 155 revision read completely; R838 (k = 1), R841 (a), R842 (a) rederived) | 2026-12-13 | blobs 75115646e4 (status), ba8b0172a4 (milestone B), HEAD 4783850 | run 210: no new gap in proved statements; ERROR in a remark (670.3 item 2, supp v inside S when s = 0: false at d = 5); NEW: random d = 5 test of the t = 3 repair statements (6 million forms): F396-type forms not isolated (115), C1547 holds on all forms searched | from '- Round 1805 (topic check)' (grep it); R827 (c), F395, 672.2 never rerun |
| 26c-5zzr | STATUS_ROUTE_B_CLAUDE.md round 1805 (R845), the last round of the file at HEAD f6a522a | done (carry-over from run 155, one note) | 2026-12-13 | HEAD f6a522a | run 210, second unit: no new finding; X2 of run 155 carried; rarity of F396-type forms quantified (115 of 173,763) | if the research session adds rounds after 1805, continue from there (grep '- Round 1806') |
| 26c-22b | CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Sections 12 to 17 (rounds 1102 to 1107: R248 to R251, F138, F139) and the new parts of papers/clique_threshold_depth2.tex | done | 2026-12-06 | blob 89489578ef before the auditor revision of run 59 (commit 959e07a) | R248, R249: no gap found (Lemma A'' exact in 56 cases); R250: gap repaired (displayed constant valid only if middle gates read bottom gates only; product statement proved in that model by Lemma S, false at s = 0 otherwise); R251: third branch W' >= T sqrt(L)/(c k^4) missing, false as stated at s = 0, corrected; MINOR: limit of the constant is 2^(-12.085) | is the displayed R250 inequality false in the general model; discriminator lemma and Kane-Williams as quoted; new rounds of item 46 |
| 26c-23 | CLIQUE_THRESHOLD_DEGREE_CLAUDE.md (R252, round 1108; 29 lines) | done | 2026-12-06 | blob 16ff9a9bd4 before the auditor revision (commit a9dd8d0) | ERROR in a corollary sentence (thrdeg >= min(K-1, N/2) is false: K = N is an AND), corrected to min(K-1, N-K+1) with proof and exhaustive check; rest: no gap found | later rounds of item 47; Klivans-Servedio and Minsky-Papert as quoted |
| 26c-23b | CLIQUE_THRESHOLD_DEGREE_CLAUDE.md Sections 2, 3 (rounds 1109, 1110; F140) | done | 2026-12-06 | blob 45c7d47283 before the auditor revision (commit 90782af) | ERROR: the CNF constraint (R241 Lemma 2, CNF half) is false; composition ceiling: gap repaired (Lemma C, DNF only); F140 closing argument weaker than stated (OPEN); LP data reproduced, (6,4) and (6,5) added | does a DNF with 2^(sqrt n) terms reach threshold degree n^(1/2+delta); thrdeg for N = 7; whether the research session corrected F140 and the paper lemma |
| 26c-24 | SAT_CIRCUIT_LINEAR_CLAUDE.md (rounds 1111 to 1113; F141; 69 lines) | done | 2026-12-06 | blob 2cf6f92cb9 before the auditor revision (commit 0a269e2) | lemma and data: no gap found; ERROR in a quotation (L041 at k = 1 against the exact value 5 at n = 6); n = 10 minimum is 10 or 11; Section 3 (b) heuristic | exact statement of L041 (pequalnp not read); 10 or 11 at n = 10 |
| 26c-25 | CLIQUE_FORMULA_CLAUDE.md (rounds 1114 to 1116: R253, R254, F142; 38 lines) | done | 2026-12-06 | blob cb31410cb0 before the auditor revision (commit a8d1ca5) | R253, R254: no gap found (conditional on the cited shrinkage theorem); ERROR in the Nechiporuk remark (transversal partition gives L_B2(A) = Omega(TL), so Omega(N^3/log N) for Clique over B2); F142: two ERRORs in the argument (DNF size not multiplicative, certificate 24 < 25; Pr[non-constant] <= p I(g) false for OR_3), gap repaired, conclusion stands | exact constant of Nechiporuk's theorem; Nechiporuk on Clique directly; the half-density promise (R247) |
| 26c-26 | CLIQUE_NEGATION_LIMITED_CLAUDE.md (rounds 1117 to 1120: R255, dichotomy lemma, Lemmas S, T, F143, F144; 120 lines) | done | 2026-12-06 | blob 83a5c2e764 before the auditor revision (commit 4ff087a) | no gap found (R255 conditional on Alon-Boppana); MINOR: NOT-gate count has a further - log log log m | circuit-level test with real NOT gates; literature status needs a human expert; cited theorems not read |
| 26c-27 | CLIQUE_NEGATION_LIMITED_CLAUDE.md Sections 6 to 11 (rounds 1121 to 1126: Lemma D, R256, Lemmas E, D', E', R257, Lemma D0, R258, Lemma F, R259, R260, Lemmas G, H, F145, F146) | done | 2026-12-06 | blob 149c3421e1 before the auditor revision of run 62 (commit 171f530) | R256, R257, R258 (a), R259, R260 and all lemmas except H: no gap found (conditional on cited bounds); Lemma H / F146: gap repaired in restricted form (Lemma H': equivalence only at Fischer's exact count); R258 (b) withdrawn by its own proof; five MINOR | cited theorems unread (Alon-Boppana, CKR, Goos-Pitassi, Pitassi-Robere, CCC 2025, Fischer); converse of Lemma G below Fischer's count |
| 26c-28 | SLICE_FUNCTIONS_CLAUDE.md (round 1127: quoted facts on slice functions, exact sizes of the 11 classes of 2-slices on 4 variables, plan; 30 lines) | done | 2026-12-06 | blob 0dae44745f before the auditor revision (commit bc84313) | no gap found; computation reproduced by exhaustive enumeration without SAT (values 7,5,5,4,6,3,4,5,3,5,7); one MINOR (KW sentence) | later rounds of item 52 in this file; quoted literature unread |
| 26c-29 | SLICE_FUNCTIONS_CLAUDE.md Sections 3 to 5 (rounds 1128 to 1130: Lemmas CS, BP1, BP2, LW1, LW2, F147, F148) | done | 2026-12-06 | blob 4e5a0b1b82 before the auditor revision (commit 30e1c2a) | no gap found (CS, BP1, LW1, LW2); BP2 is a heuristic; four MINOR | simulate LW1; exact BP1 error for small m; quoted sources |
| 26c-30 | CLIQUE_SLICE_KW_CLAUDE.md (rounds 1131 to 1133: fooling sets, Lemma SK, Lemma EMB = R261, range) | done | 2026-12-06 | blob f50b921c29 before the auditor revision (commit b94dd7d) | R261: gap repaired (balancing step false; copy variables, k = s + 2N + 1; range C(k,2) + N(k-4) <= e < t); Lemma SK no gap found | do later rounds quote R261 with s' <= s + N; EMB test with larger s |
| 26c-31 | AVG_NEGATION_CLAUDE.md (round 1134: Lemma AV, obstacle) | done | 2026-12-06 | blob 05f20e47f3 before the auditor revision (commit b61a7a1) | no gap found (conditional on O'Donnell-Wimmer); one MINOR (class must contain majorities) | later rounds of item 54 in this file |
| 26c-32 | AVG_NEGATION_CLAUDE.md Sections 3 to 7 (rounds 1135 to 1139: Lemmas AV2, AV3, AV4, C1135, expected-bias computations) | done | 2026-12-06 | blob ac477968b3 before the auditor revision (commit 70d35d3) | no gap found (AV2 conditional on Rossman's lemma); exact cap t < log2(n+1) - 1; three exact and two Monte Carlo values reproduced | read Rossman's lemma (product measures, unbalanced monotone circuits); Tribes(32,5) and the other Monte Carlo entries not re-run |
| 26c-33 | STATE_REGIONS_CLAUDE.md (whole file, rounds 1139 to 1141: Lemmas SR, CH, BB, PREC; 75 lines) | done | 2026-12-06 | blob 593cea0498 before the auditor revision (commit 35ae05e) | SR no gap found (cuts strengthened to monotone size s + T); CH gap repaired (threshold 1/(2K) false, mean eps < 1/K); BB constant corrected (K >= M + 1) | the file will grow (item 55): audit sections after round 1141; n = 5 SAT line not re-run (no pysat) |
| 26c-35 | STATE_REGIONS_CLAUDE.md Sections 6, 7 (rounds 1142, 1143: Lemma MC1, C1142, Lemma MC2, F150) | done | 2026-12-06 | blob e2887fab3a before the auditor revision of run 65 (commit b0e9ba9) | Lemma MC1: OPEN GAP (triangle shift is (k-2)(1-p)^2, sd has a factor sqrt(1-p); the cap Theta(log log n) is shown only for k = O(log m); void for k >= (ln m)^3); minimiser corrected; Lemma MC2 no gap found | a statistic for complement-sparse random backgrounds; the chain after step 1 |
| 26c-36 | MILESTONE_B_FILTERS_CLAUDE.md Sections 1 to 6 (rounds 1145 to 1147: Lemmas BAT, CS2, OBS, SCALE, TS, C1147) | done | 2026-12-06 | blob 5510231d19 (commit 3cd4f5a) | BAT, CS2, OBS no gap found; ERROR in Section 6: Tseitin-Karp pairs lie on one slice and are separated by a poly-time decoder, hence by a poly-size monotone circuit (auditor Lemma SL): d_s = 1, C1147 answered NO; new filter: edge counts must spread over ~ n / polylog weights | Lemma SL itself (classical slice argument) by a human; gate count |
| 26c-37 | MILESTONE_B_FILTERS_CLAUDE.md Sections 7 to 12 (rounds 1148 to 1153: Lemmas TW, DEL, HYB, DC, PN, SLS, F154, SAND, BB2, ASM, SLS-b, Theorem BAND = R262) and TENSOR_RANK_ROUTE_CLAUDE.md (18 lines, round 1144: Lemma ST, F151) | done | 2026-12-06 | blobs d817482e71 (commit 0773978), ace66ec840 (commit af70096), HEAD 6e2b7db | no gap found; two constants corrected (band width 2^(g+1), not 2^(g - O(1))); Lemma DC is heuristic; BAND confirmed on genuine Berkowitz circuits (3360 bands) | Kardes Thm 5.2 / Section 5 against BAND; explicit inverter for ASM; sections after 12 |
| 26c-38 | MILESTONE_B_FILTERS_CLAUDE.md Sections 13 to 19 (rounds 1154 to 1160: Lemmas RL, SLB = R263, PAD, CNT, F155, DEG, F156, Theorem SNC = R264, Theorem CF = R265, Theorem MSC, Lemmas DSL, SL-DEG) | done | 2026-12-06 | blob 3ce03b9bbb (commit 60f0888), HEAD a55a88e | R263, R264, R265, PAD, DSL, SL-DEG: no gap found; Lemma RL: gap repaired (proof's instance fails for t >= w + 2; new function up(u) OR strict-up(v)); Lemma CNT: gap repaired (two functions); Lemma DEG: false for merely monotone simulators (Th_k), true with the sandwich; Theorem MSC: false for a general poset (n = 2 counterexample), true for the order generated by comparable points; remark of Section 13 corrected (log2 log2 n, not log2 log2 log2 n) | quotes of Theorem MSC in OPEN_PROBLEMS / registry note / JOINT file; R258 from scratch; literature exponents unchecked |
| 26c-39 | MILESTONE_B_FILTERS_CLAUDE.md Sections 20 to 26 (rounds 1161 to 1167: Lemma BR, R266, Lemmas WB, IMP, CW1, FI, UNB, TR, F158, SP, Claim GR, GR-dense, Theorem SPR-CW = R267) | done | 2026-12-06 | commit 84637e0 (blob 03dc0ec), before the auditor revision of run 68 | BR, R266, WB, IMP, FI, UNB, SP, GR-dense: no gap found; CW1 (c): ERROR (p1 for p0) corrected and proved (auditor Lemma EXT); Lemma TR: ERROR (maxterms are not all multipartite: C5 join K_{k-3}), F158 restated (Lemma TR'); Claim GR: gap repaired for independent labels (auditor Lemma GR-ind), exact-size OPEN; R267 Consequence (d): gap repaired (needs Pr[f = 0] = O(1/n)) | Lemma GR-ind Step 3 needs a fresh reading; the ChatGPT round-24 theorem is unaudited; CKR range |
| 26c-40 | MILESTONE_B_FILTERS_CLAUDE.md Sections 27 to 34 (rounds 1168 to 1175: Lemmas ID, NP, MED, CD, F159, ALPHA, COMP, KC, Theorem CC = R268, Lemma PC, Conjecture PC, Lemmas SUB, CL, Theorem MS = R269) | done | 2026-12-06 | blob b76c8f8ab4 before the auditor revision of run 69 (HEAD 0380cd9) | R268: gap repaired (concentration step void for clique sizes growing with k; replaced by auditor Lemma UE and Theorem CC'; union over clique sizes gives O(log log n / n) for any L); Conjecture PC false as stated (C5 join K_(k-3): chromatic, not clique, number); 'B-scale' sentence of Section 34 wrong for polynomial fan-in; medium-probe sentence of Lemma MED overreaches; Lemma COMP normalisation MINOR; ID, NP, CD, ALPHA, KC (now proved), SUB, CL, MS no gap found | Lemma UE / Theorem CC' have no second reading; table of Section 27 against ChatGPT rounds 25 to 29; r1170, r1171, r1174 not re-run |
| 26c-41 | MILESTONE_B_FILTERS_CLAUDE.md Sections 35 to 41 (rounds 1176 to 1182: Lemmas HYB, RC, F160, F161, CF-sparse, LR, F162, SC, F163, C1179, GATE, BR = R270, UBP = R271, (*)_s) | done | 2026-12-06 | blob ba99350 before the auditor revision of run 70 (a6ebe84, HEAD af4bc68) | Lemmas RC, BR, UBP, F161, reduction of Section 38: no gap found. ERROR in the consequences of R270 (count circuit of P_N has size n^(N + k - 2), not n^(O(N)); no cap on (*) for k -> infinity) and GAP in (*)_s of R271; ERROR in Lemma GATE's parenthesis (C_P < 3); MINOR in LR, SC, HYB, F163. New auditor Lemma LD (C_P bounded for low-degree patterns) | Lemma LD second reading; a monotone circuit of size n^(o(k)) with the bridge mechanism; r1180 not re-run |
| 26c-42a | MILESTONE_B_FILTERS_CLAUDE.md Section 42 (round 1183: first-order DNF formula, regime correction of R270, Lemma SPARSE = R272) | done | 2026-12-06 | blob 174064a (dfc3f93) | Lemma SPARSE: gap repaired (denominator not positive in general; auditor Lemma SPARSE': C_P <= 8 for d <= q/2, q - d >= 2, all alpha); (a) MINOR; (b) no gap found | SPARSE' second reading; conjecture C_P <= 1 for d <= q/2 |
| 26c-42b | MILESTONE_B_FILTERS_CLAUDE.md Sections 43 to 48 (rounds 1184 to 1189: SF R273, JH R274, LCT R275, GRAM R276, DOM R277, UNI R278) | done | 2026-12-06 | blob e926d4cf6d before the auditor revision of run 71 (HEAD a4a4352) | R273 OPEN GAP (auditor Lemma SF' covers core directions and petal pairs with a free endpoint); R274(b) constant wrong, repaired (kappa); R276(b) needs mu on adjacent parts; R275 host bound off by q, F165 stands; R277, R278 no gap found | machine check of SF'; petal pairs inside V(K); SPW versus non-pattern tests |
| 26c-42c | MILESTONE_B_FILTERS_CLAUDE.md Sections 49 to 56 (rounds 1190 to 1197: HD R279, SP2 R280, MS2 R281, DNF-SPW R282, LAM R283, GRP R284) | done | 2026-12-06 | blob d031fd90f8 before the auditor revision of run 72 (HEAD 7144aa5) | R280 gap repaired (auditor Lemma PM, constant 4; constant 1 numerically); R279, R281, R283, R284 no gap found; R282 read only | proof of 1/(rho (h + 1)); SPW Claim GR; Theorem MS reread; R282 rederived |
| 26c-42d | MILESTONE_B_FILTERS_CLAUDE.md Sections 57 to 63 (rounds 1198 to 1204: REC R285, ADD R286, F166, F167, C1201, VTW computations) | done | 2026-12-06 | blob d6645fa58c before the auditor revision of run 73 (HEAD 509391a) | R285 OPEN GAP (recursion step false: omega cannot be dropped, example E2); R286 ERROR (counterexample E1, star gates, rho = 1/10; Russo identity for pivotal counts false); F166, F167, C1201 no gap found; six VTW circulants recomputed, agree | later uses of R285 / R286; r1199, r1202 to r1204 not rerun |
| 26c-42e | MILESTONE_B_FILTERS_CLAUDE.md Sections 64 to 69 (rounds 1205 to 1210: cyclotomic VTW hosts CS6, saturation tables, F168, bitset scan; computations) | done | 2026-12-06 | blob 7306c97c89 before the auditor revision of run 74 (HEAD 1497fa1) | no gap found: all quoted hosts recomputed independently and agree; five MINOR remarks; auditor Lemma CM (codegree margin = max (e,e) - (0,0) - 2) and closed form for F168 added | totals 224 / 64 of Section 64 not rerun; Baumert-Mills-Ward formula quoted from memory of the literature, check the source |
| 26c-42f | MILESTONE_B_FILTERS_CLAUDE.md Section 70 (round 1211: Lemma VLAM, R287) | done | 2026-12-06 | version of commit c5d4ce7 | no gap found; rederived; three MINOR points (1 + O(v^2 |H|/m) factor, non-injective homs, denominator = all neighbours); constants recomputed for four of five hosts | p = 233; patterns on 5+ vertices and near K_(k-1) |
| 26c-42g | MILESTONE_B_FILTERS_CLAUDE.md Sections 71 to 78 (rounds 1212 to 1219: VGRP R288, JHV R289, LW R290, SFV R291, Theorem CT63; computations 71, 73, 75 not rerun) | done | 2026-12-06 | blob ac5e8a05b7 before the auditor revision of run 75 (HEAD 7af845c) | R291 (b) ERROR (position bound rho_pet false: 1.51 against 1.25 at p = 109, also p = 89, 97; balanced labels do not factorise), repaired by auditor Lemma SFV' (factor (1 - q)^(-|Z_i|)); R290 (b) gap repaired (extra factor e^(2 |V_j| lambda_*)); R288, R289, R290 (a) no gap found; CT63 rests on an unverified transfer of R268 / R269 | reread SFV' and LW (b) repairs; finite-B check of the sfvc design; group-level violation of SFV (d); R268 / R269 on VTW; r1215 / r1216 with Lambda(p1) - Lambda(p0) |
| 26c-42h | MILESTONE_B_FILTERS_CLAUDE.md Section 79 (round 1220: Lemma DEC, R292) and a test of CT63 / Section 71 | done | 2026-12-06 | Section 79 as of commit ccdb95b | R292 (c) OPEN GAP (VGRP is not pointwise in L; needs the constant restricted to {delta >= delta0}); (a), (b) no gap found; auditor Proposition TT (twin transfer): f = OR_u' (x_(u'v) AND codeg(u,u') >= theta) has Delta n_H disc of order B, so (*) / the B-target fail on VTW unless B = O(polyloglog); CT63 vacuous for polylog-size hosts; bearing of Section 71 false | Proposition TT reread; run on H_61 with large B; how later rounds react |
| 26c-42i | MILESTONE_B_FILTERS_CLAUDE.md Sections 80 to 85 (rounds 1221 to 1226: R293 SPG, F169 to F171, R294 BT, R295 SLC, Proposition EC, C1225, R296 HYB; computations not rerun) | done | 2026-12-06 | Sections as of commit 7d1d302 | R293 (a)-(c) no gap found, consequence with R288 OPEN GAP (grouping depends on (L, p)); R294 no gap found, bearing overstated (Turan host); R295 SLC no gap found but per-slice target ERROR (n = vertices instead of variables; C1225 false at milestone-B scale by auditor Lemma EW: edge-count advantage >= (E e(Y) - E e(X))/N); R296 conclusion ERROR (no slack) | reaction of the research session to EW; near-twin form of TT; rerun r1223 / r1224 |
| 26c-42j | MILESTONE_B_FILTERS_CLAUDE.md Sections 86 to 94 (rounds 1227 to 1234: R297 DPC, F172, C1228, R298 MM / DM, C1229, R299 NOC, R300 RDOM, (SPR); computations not rerun) | done | 2026-12-06 | Sections as of commit 17f5173 | DPC, MM, NOC (a)-(c), RDOM no gap found; DM exact for v = 3, sketch otherwise; NOC bearing overstated (R_3 same order as second order: triangle count); (SPR) joint form of Section 93 GAP, closed by the author's marginal form (Section 94), confirmed; marginal (SPR) with delta = tau Delta / N fails numerically up to n >> (log n)^7 (exact degree-tail means); constants in Sections 91, 92 (1) MINOR | DM for v = 4; r1234 without independence approximation; lower side of (SPR) |
| 26c-42k | MILESTONE_B_FILTERS_CLAUDE.md Section 95 (round 1235, Lemma SDNF, R301) | done | 2026-12-06 | Section as of commit 72d5031 | no gap found; Corollary 1 chain in the wrong direction (final bound correct) | SLC and (S) for the binomial-planting witness |
| 26c-42l | MILESTONE_B_FILTERS_CLAUDE.md Sections 96 to 102 (rounds 1236 to 1242: R302 SMON, R303 VB, R304 SXC, R305 RCH, R306 STAR, F173, F174; r1236, r1238 not rerun) | done | 2026-12-06 | Sections as of commit 9f13f44 | R302, R303 (a), R304, R305 no gap found (exhaustive check on 5 vertices); R306 (a), (b), bound of (c) no gap found, comparison clause of (c) ERROR as stated (sup over [p', q1] against phi'(p); AND of the whole star), restricted statement given; three MINOR | STAR for OR-like g; sup phi' <= C (1 + phi'(p)); exact max-degree orders of F174 |
| 26c-42m | MILESTONE_B_FILTERS_CLAUDE.md Sections 103 to 107 (rounds 1243 to 1247: R307 D2S, C1243 / C1243' / C1243'', F175, F176, R308 FD2, F177, R309 PL1) | done | 2026-12-06 | Sections as of commit 7459bb02 | R308, R309: no gap found (R309 conditional on LV1); R307 conditional, and its stated conclusion follows from PL1 + LV1 without C1243''; ERROR in the explanation of F177 (for thresholds Cauchy-Schwarz is tight, the loss is in sum ghat(i)^2 <= W_1^2; with the true level-1 weight the Talagrand route gives C1243'' for equal-influence functions); 3 MINOR (misquoted 0.4590, 2 pi misplaced, registry formula of R307) | LV1 and the q-biased Talagrand level-2 lemma against the literature (constants in min(q,1-q)); r1244 M = 6, r1246, r1247 not rerun (numpy); whether sqrt(log n) in the R307 condition is affordable for the per-slice target; Section 103 (a) orders by computation |
| 26c-42n | MILESTONE_B_FILTERS_CLAUDE.md Section 108 (round 1248: Lemma WR, Theorem SST, R310) | done | 2026-12-06 | Section as of commit 9350406c | no gap found (conditional on LV1); MINOR constant in SST (ii) for K > 32/(1-p')^4; r1248 numbers for n = 200, 1000 reproduced in exact decimals | n = 3000 rows of r1248; LV1 in the literature |
| 26c-42o | MILESTONE_B_FILTERS_CLAUDE.md Sections 109 to 114 (rounds 1249 to 1254: R311 MV3, R312 RV, F178, R313 MONL, F179, C1252, R314 CID, R315 PLK, F180; r1249, r1250 not rerun) | done | 2026-12-07 | Sections as of commit 4fe3bfeb | no gap found (R311, R312 conditional on LVk); five MINOR: I >= n^(-K) unnecessary; sum bound in RV proved by concavity of x (log(e/x) + s)^s; first bracket of Section 111 needs WR at M = N; F178 table uses N Pr <= 1 instead of the forced Pr <= 1/n + tau/N (conclusion unchanged); MONL (c) sign | LVk in the literature; n = 6 tables; K4 ratio; literature of Sections 111, 114 |
| 26c-42p | MILESTONE_B_FILTERS_CLAUDE.md Sections 115 to 121 (rounds 1255 to 1261: R316 DNFH, R317 CNFH, R318 ADH, F181, R319 ANC, R320 SQR, R321 ULR; r1256 rows 2+ not recomputed) | done | 2026-12-07 | Sections as of commit e13e6b4 | R316 to R320 no gap found (three MINOR); R321 (b) gap repaired (middle inequality false, 2^|K| false from |K| = 28; auditor Lemma ULR': |T_v| <= 2^v C(k, v), constant min((6 kappa)^(v_0), e^(4 kappa)), condition (*')); F181 confirmed, ERROR in the quoted repair cost (minimal repairs are {w} + non-neighbours, 4.8e-11 not 1.39e-130) | ULR' by another route; bounds on Pr[B'] (unions of small repairs); later uses of (*) |
| 26c-42q | MILESTONE_B_FILTERS_CLAUDE.md Section 122 (round 1262: Lemma ANCs, R322) | done | 2026-12-07 | Section as of commit 3a69585 | no gap found; MINOR: rate comparison true for s = 1 only (n^(-1) per step is what is proved) | version with random X; the 'Needed' conditional form if it becomes a lemma |
| 26c-42r | MILESTONE_B_FILTERS_CLAUDE.md Sections 123 to 128 (rounds 1263 to 1268: R323 KFD, R324 LOC, R325 CT68, F182, R326 KFD', C1265, R327 LIN, R328 LINB, R329 PDB) | done | 2026-12-07 | Sections as of commit 76646b5 | R323, R324, R326, R327 no gap found; R325 assembly no gap found; R328, R329: deduction of (H2) gap repaired (binomial tail at mu near 8 kappa^2 is n^(-0.386 C); split at n^(1/8)); C1265 false as stated and one sentence of F182 wrong (B' of Section 123 is not the minimal-repair event of Section 121) | Section 129 (F183, C1269) not audited; explicit constants in the spanning-tree count; minimality in any successor of C1265 |
| 26c-42s | MILESTONE_B_FILTERS_CLAUDE.md Sections 129, 130 (rounds 1269, 1270: F183, C1269, R330 Lemma KER1) | done | 2026-12-07 | Sections as of commit caba9ae | R330 no gap found (threshold can be floor(v_0/2) - 1); MINOR: F182's DNF covered directly, not via PDB; Section 129 is a failed attempt and a plan | C1270 (many heavy pairs inside K) if it becomes a lemma |
| 26c-42t | MILESTONE_B_FILTERS_CLAUDE.md Sections 131 to 136 (rounds 1271 to 1276: R331 HVY, R332 MH, R333 CLU, R334 TRUNC, R335 PDB', R336 PDB'', C1276) | done | 2026-12-07 | blob 9e96ad54df before the auditor revision of run 83 (HEAD 0c70fd9) | R331 / R332 (b): gap repaired (single-pair repairs use the full residual, the proof only the light one; auditor Lemma ENC: Pr[B'_{v_0}] <= C(q, v_0, p') a^(v_0) for every DNF with terms of <= q pairs); R336: gap repaired (v_0 >= 8, tail n^(eps/3)); ERROR in the calibration of Section 132 (eta_h >= 1 - p'); R333 (with BK), R334: no gap found; R335: sketch, two constants corrected | Lemma ENC / Corollary ENC' by an independent route and a 6-vertex exact test with size-restricted missing sets; step (2) of Section 135 is not written out |
| 26c-42u | MILESTONE_B_FILTERS_CLAUDE.md Sections 137, 138 (rounds 1277, 1278: F185, C1277, F186, C1278) | done | 2026-12-07 | Sections as of commit 49f30a8 | F185, F186: no gap found (failed attempts, confirmed by hand); the recursion inequality of C1278 is unjustified as written (annotated; unregistered) | C1278 if it becomes a lemma; whether Lemma ENC makes it unnecessary |
| 26c-42v | MILESTONE_B_FILTERS_CLAUDE.md Sections 139 to 144 (rounds 1279 to 1284: R337 SLS, R338 ENC-m, F187, R339 FM, R340 RMI, R341 CT68', F188, heuristic of 144) | done | 2026-12-07 | Sections as of commit f2f4bf5 | R337, R338, R340: no gap found (independent tests); R341 no gap found (conditional, hypothesis false at kappa = Theta(log n)); R339: implication OK, remark (a) ERROR (mixed mixture / pointwise conventions: the edge-count threshold violates (**) by 2c(2 kappa)^(v_0)/(v_0! tau Delta)); Section 144 heuristic ERROR (Moebius transform of an OR has full support, mu({x,y,z}) = -1) | rigorous F188; whether item 71 uses the corrected coefficients (-1)^(|S'|-r) C(|S'|-1, r-1) |
| 26c-42w | MILESTONE_B_FILTERS_CLAUDE.md Sections 145 to 151 (rounds 1285 to 1291: R342 CSV, R343 GEO, R344 GEO-Phi, R345 COMP, R346 LAT, computations, heuristic applications) | done | 2026-12-07 | Sections as of commit f59f916 | R342 to R346: no gap found (exact polynomial tests of all five); ERROR in data: Section 146 table, v_0 = 7 at n = 1e5, 1e6 (float lgamma noise; exact values 5.946e-10, 4.376e-12); auditor identity sum_r w_r A(m,r,s) = sum_j C(m,j) Delta^(j-1) w(1): no kappa^2/n correction term; missing hypothesis in the applications (higher differences of the threshold law, not ratios 1 + o(1); C1288 gives first order only) | whether rounds 1292+ rely on C1288 as worded; proof of the binomial difference bound; r1288 2500-sample run; Sah-Sawhney / Berkowitz attribution |
| 26c-42x | MILESTONE_B_FILTERS_CLAUDE.md Sections 152 to 159 (rounds 1292 to 1299: R347 ACT, R348 ONE, R349 DIFF, R350 SPLIT, R351 LOCPAT, R352 REM, C1289 to C1292) | done | 2026-12-07 | Sections as of commit 79b49c1 | R347 (a), (b), R348 to R352: no gap found; R347 (c): ERROR in the product bound Pr[|A| >= j] <= C(k, j) (rho kappa / n)^j (exact ratio 1.44 at the author's parameters; 52 for two gates on one vertex), gap repaired for degree gates at distinct vertices (auditor Lemma ACT'), OPEN GAP for general vertex-local gates; three MINOR | later uses of R347 (c); joint anti-concentration for several count statistics; r1296 not rerun |
| 26c-42y | MILESTONE_B_FILTERS_CLAUDE.md Sections 160 to 164 (rounds 1300 to 1304: R353 DISJ, F190, R354 DIFF-Phi / SUB, R355 EDGE, R356 BIN-DIFF, R357 DEG-EDGE) | done | 2026-12-07 | Sections as of commit 6db57ef (HEAD 41af475) | R353, R354, R355, R357: no gap found; R356: gap repaired (statement unchanged; proof steps: bound of H' false for j > sigma (1 + abs z), polygamma bound not uniform in m, Cauchy radius, step (iv)); exact tests of DISJ, DIFF-Phi, BIN-DIFF (all j, M <= 1600), EDGE and degree tails | DEG-EDGE (c) has no numerical test; BIN-DIFF only M <= 1600 |
| 26c-42z | MILESTONE_B_FILTERS_CLAUDE.md Sections 165 to 169 (rounds 1305 to 1309: F191, R358 CHF, C1295, R359 MESO, C1296, R360 DEC1, C1297, R361 PAR; r1306 not rerun) | done | 2026-12-07 | Sections as of commit 164f3f3 (HEAD 6b71b3a) | R358, R361, MESO proper: no gap found; R359 Fourier form of the window error: gap repaired (display false: Bin(400, 1/2) against Gaussian 5.97e-3 > 1.25e-4; two more terms, consequence unchanged); R360: ERROR in the stated bound (factor 2 theta; n = 3, theta = pi/2: 0.78125 > 0.75), gap repaired by auditor Lemma DEC1' (factor theta, linear star terms allowed) and DEC1'' (proved rate for all abs theta <= pi): C1297 (b) void, no gap near pi; table column pi/2 of Section 168 is a Monte Carlo artefact; six MINOR | DEC1' / DEC1'' by an independent route; later uses of the factor 2 theta or of the window near pi; n = 8 value of PAR |
| 26c-42za | MILESTONE_B_FILTERS_CLAUDE.md Sections 172 to 178 (rounds 1312 to 1318: G4, R362 BAL, R363 CUM, R364 TAU, R365 MDIFF, R366 CTC, C1302, C1303, R367 QENC; r1312 not rerun) | done | 2026-12-07 | Sections as of commit f748fb0 (HEAD 838e05d) | R362, R364, R365, R367: no gap found; R363: gap repaired (perturbed case drops (log n)^2; auditor Lemma CUM' by redistribution gives abs theta <= c / m; open window now c / n to C sqrt(log n) / n); R366 sketch: no gap found, (J) to be read conditionally on the pattern; MINOR: BAL needs r_i >= 1, QENC (**) at v_0 = 3 and vacuous below n = 10^1000, Hamiltonicity | Lemma CUM' and the cited cumulant bound against the source; auditor ENC' (run 83) by an independent route; uses of CTC with unconditional (J) |
| 26c-42z2 | MILESTONE_B_FILTERS_CLAUDE.md Sections 170, 171 (rounds 1310, 1311: G2 computations, C1298, C1299; first audit) and the G4 table of Section 172 (G3 and I(G2) not recomputed) | done | 2026-12-13 | blob 13fcb8ba20 (HEAD 6b4acaa) | ERROR in two data readings, annotated: G2 at n = 60, v_0 = 5 is -46.5 (se 5.7), not -232.5 (heavy-tailed estimator, batch sd 60.5); the signed tail decays with n (0.138, 0.071, 0.036 of the absolute tail at n = 40, 60, 80); v_0 = 7 at n = 60 consistent with 0 confirmed, at n = 40 not zero; G4 table reproduced within errors (no power at v_0 = 7, 9); no lemma affected | G3; n = 120, 160 at v_0 = 5; OPEN_PROBLEMS C1298 status line still says 'does not cancel at v_0 = 5' |
| 26c-42zb | MILESTONE_B_FILTERS_CLAUDE.md Sections 180 to 184 (rounds 1320 to 1324: F193, F194, C1305, C1306, r1321, r1322, r1324, synthesis of item 74; no R-numbered result) | done | 2026-12-07 | Sections as of commit 5774803 | Sections 180, 181, 184: no gap found (MINOR wording; F194 reproduced independently, (A) fails already at m = n; r1324 reproduced). Section 182 (and its use in 183): ERROR in the reading of the data: the contrast m = 10 n cancels / m = n does not is a single-run fluctuation (ten seeds: pooled ratios 0.018 and 0.019; original circuits on fresh samples: N E[tail] = -28.7 (se 11.4) and -31.2 (se 16.4)); test not in the mean-field regime | whether the author withdraws the 'two regimes' reading (OPEN_PROBLEMS C1306 status lines); a test with m >> 2^abs(K) and several n; robust-sunflower bound against the source |
| 26c-42zc | MILESTONE_B_FILTERS_CLAUDE.md Sections 185, 186 (rounds 1325, 1326: R368 closed walks, R369 Lemma AND2) | done | 2026-12-07 | Sections as of commit 6f2b144 | R368: ERROR in the scaling (proxy is Theta(k^3 / (Delta n)) for every fixed L, not O(k^L n^(3-L) / Delta); false for L >= 5; conclusion for fixed L stands). R369: lemma no gap found; Reading in the near-locked regime: gap repaired (truncated Moebius bound gives polylog / max(s_A, s_C)); case s_A = 0 < s_B supplied; 'locked: decays' is an artefact of offset 0 | truncated Moebius bound of Section 164 as used in the repair; allowance of an AND gate; closed walks at L growing with n; registry rows R368, R369 |
| 26c-42zd | MILESTONE_B_FILTERS_CLAUDE.md Sections 187 to 189 (rounds 1327 to 1329: R370 TAILF, R371 FLIP, Proposition FLIP vs SPR / F195) | done | 2026-12-07 | Sections as of commit 404239c | R370, R371: no gap found (FLIP needs v_0 constant; TAILF holds also at k = v_0). Proposition FLIP vs SPR: sketch, no gap found given regularity of I_q; FLIP implies the joint form without regularity; lower side of (SPR) is free at the B' scale. Ten MINOR ('15 of 24' is 19; 'c = 0 decays' not general; tail order k^(v_0 - 1)) | R357 as quoted; failure of regularity of I_q (sharp thresholds); adversarial statistic for C1308; registry rows R370 to R372 |
| 26c-42ze | MILESTONE_B_FILTERS_CLAUDE.md Sections 190 to 196 (rounds 1330 to 1336: R373 NEWTON, R374, R375 INC, R376, R377 NEWTON', R378 STAR, R379 VJUNTA, F196 to F198) | done | 2026-12-07 | Sections as of commit 7e1d637 | R373, R375, R377, R378: no gap found. R379: gap repaired (auditor Lemma VJUNTA', sharper, no 2^s). ERROR: threshold-width sentence of Section 192 (edge majority). GAP: Friedgut-Kalai inference in Observation 196.1 (only I = o(log n)). Seven MINOR | later quotes of the width sentence / 196.1; r1330 and r1333 B on other seeds (needs numpy); local limit law used by R374 |
| 26c-42zf | MILESTONE_B_FILTERS_CLAUDE.md Sections 197 to 204 (rounds 1337 to 1343: R380, R381, R382 PROJ, R383 VSPEC / CS, R384, R385 LAYERS, R386, F199, C1312, C1313); Section 205 read | done | 2026-12-07 | Sections as of commit 18c08b8 (205: 5776043) | R382, R383: no gap found (exact tests on 5 vertices). R385: ERROR in the statement for fixed epsilon > 0 (window is k - t + O(1) layers, not O(log log n)); gap repaired (auditor Lemma LAYERS': t - C_1 <= v_c <= t - 1). GAP in the constant of C1312, same repair. Five MINOR | items (i), (ii) of Section 202 (transfer of PL1/WR, RV to fixed-size weights); weak-detection claim of 201; tables of 197 to 199, 201 not recomputed (mpmath) |
| 26c-42zg | MILESTONE_B_FILTERS_CLAUDE.md Sections 206 to 211 (rounds 1345 to 1350: R387 WERR, R388 CIDW, R389 PROD, R390 CROSS, R391 SMD, R392 CIDW', R393 MU, F200 to F202, C1314 to C1316); Section 212 (R394 CIDU-P) read | done | 2026-12-07 | Sections as of commit 6655b93 (212: e785353) | R387, R389, R393, R394: no gap found. R388: ERROR (withdrawn by the author; finite counterexample to the displayed inequality added). R390 and the consequence under R392: OPEN GAP (max_L, pointwise (SM), low-order link tails, CS under conditioning); corrected reduction written. R391: model, plus r = 1 proved. ERROR: '|window| <= H1 + U2' (three disjoint pairs). Four MINOR | asymptotic status of the CIDW inequality at fixed p; does the author rewrite CROSS (E_L, v_0 = v_c + 1); tables of 207, 210, 212 (mpmath) with Decimal; Section 212 second reading |
| 26c-42zh | MILESTONE_B_FILTERS_CLAUDE.md Sections 213 to 219 (rounds 1352 to 1358: R395 CIDU-S, R396, synthesis of item 77, R397 PREC, R398, R399, F203, R400 PREC1) | done | 2026-12-07 | Sections as of commit 06b7a7a | R395: gap repaired (terms with r = 0 omitted from the generating function; family count exceeds the right side by 328 in an explicit case; statement stands because such a term makes mu_W a point mass at C_Y); R396: ERROR in the petal count (sign of C(c,2) ln 2; two table entries are 0); R397, R400, F203, accounting of 219: no gap found; R399 valid through PREC1 only; synthesis ignores the OPEN GAP of run 94 | literature of Sections 216 to 218 unchecked (needs sources); unions-of-sunflowers extension; whether later rounds use R396 or R399 uncorrected |
| 26c-42zi | MILESTONE_B_FILTERS_CLAUDE.md Sections 220 to 226 (rounds 1359 to 1365: F204, R402 HARRIS, R403 HARRIS-S, F205, R404 COMP, R405 SIGN, R406 TWODIR and FLOOR, F207, R407 MDW) | done | 2026-12-07 | Sections as of commit 42fd324 | R402, R403: no gap found (exhaustive on 5, 6 vertices); R406 FLOOR: ERROR in the scaling law (model gives k^3 log n/n^2 at the matched law for large n, so F207 and the 1.5 log2 n cap are unsupported); TWODIR: ERROR in the slice count, conclusions unaffected; R404 (ii) false (author corrected); R407 (ii) misattributed, absorption claim OPEN GAP | true-graph (not model) second-order min-degree term; compare a(0) - null with the allowance (1 + Delta I)/N of R385 / Section 202; whether item 79 (C1319, Thread B) builds on the 1.5 log2 n cap; literature unchecked |
| 26c-42zj | MILESTONE_B_FILTERS_CLAUDE.md Section 227 (round 1366: Lemma DC1, R408, degree-corrected planted law) | done | 2026-12-07 | Section as of commit 9dab437 | law and separation: no gap found; ERROR in the reading of the Monte Carlo table (exact edge-count advantage 4.5e-4, 1.5e-4, 4.1e-5, table entries are selection noise; degree residuals real at n = 200 and decay like 0.29 k^2 ln n/n^2 in the model, not 'same size at n = 400, 800') | codegree and triangle rows with a split-sample or exact estimator; whether later rounds of item 79 use the 5e-3 residual |
| 26c-42zk | MILESTONE_B_FILTERS_CLAUDE.md Sections 228 to 231 (rounds 1367 to 1370: R409 MOM, R410 QSF-ACC and OBST, R411 OBST-V and HARRIS-AND, R412 CLQF, F208 to F211) | done | 2026-12-07 | Sections as of commit 9321bbf | R410 QSF-ACC: OPEN GAP (closure error [K_A][K_A'] versus [K_(A u A')] at AND gates under the dominated law; obstruction results unaffected, positive targets C1320, C1320' lack the term); R409: ERROR in two null reference values (codeg^2 null, triangle variance factor 2), degree dispersion shifted by -0.037 sd; R411 OBST-V: gap repaired; R412 CLQF: no gap found, F211 boundary is (ln n)^2.15 to 2.3 in the tables' range and a window of l is covered only for S = n^(ln n) | whether later rounds charge the closure loss; Yc2 with (i) alone; tables of Section 229; ALWZ and CKR statements against the sources |
| 26c-42zl | MILESTONE_B_FILTERS_CLAUDE.md Sections 232 to 239 (rounds 1371 to 1378: R413 RANDF, R414 DIFF, R415 TL, R416 SHAP, R417 SHF, R418 OWEN, R419 RO, R420 PIS, F212 to F215, C1321, C1322, C1322') | done | 2026-12-07 | Sections as of commit f5ada03 | C1322' FALSE (tribes counterexample, ratio linear in the number of leaves); R413 no gap found (kernel criterion completed for every b; exceptions l = 3 at p near 1, families that do not fit); R415 (ii) overstated (coincidence J q = 1); R414, R416, R417, R418, R420 identities no gap found; added W_j <= 3; R420 case (i) is the flat OR only | Monte Carlo tables of Sections 234 to 237 not rerun; whether later rounds still use C1322' or max a/q; relative advantages a/q of real approximated gates |
| 26c-42zm | MILESTONE_B_FILTERS_CLAUDE.md Sections 240 to 246 (rounds 1379 to 1385: R421 RA, R422 GROUP, R423 CORR, R424 COUP, R425 WCOUP, R426 SUBS, R427 GCOUP, R428 JH, F216, C1323, C1323', C1324) | done | 2026-12-07 | Sections as of commit 0928abb | R428 gap repaired (envelope exponential in Delta; refined to sqrt(Delta/e) for Delta >= 1); C1322' still listed as open though false, and violated at C = 2 inside the author's search class (ratio 2.91); R421, R422, R424, R425, R427 no gap found (tables reproduced exactly); mediant bound proved for edge-disjoint terms | Monte Carlo tables of Sections 242, 243, 244, 246 not rerun; mediant bound for overlapping families; R402 constant g(l) against rho(l) for l near k; whether item 81 uses the refined envelope |
| 26c-42zn | MILESTONE_B_FILTERS_CLAUDE.md Sections 247 to 253 (rounds 1386 to 1392: R429 SM/CF, R430 MSF, R431 LOD, R432 TRI, R433 L4, R434 STARS, R435 GATE, F218, F219, C1325, C1325', C1326, C1327) | done | 2026-12-07 | Sections as of commit d0274ef | no gap found in R429 to R435; C1326 construction completed for every fixed depth, so C1325 is false for growing k; LOD/L4 need kernel robustness (factor p^(-3) for disjoint petals); nested-star use of GATE overclaimed; table corrections in Sections 247, 251, 253 | exact (not leading-order) advantage of STARS and of depth-2 trees; whether item 81 rounds 9, 10 still cite C1325 as open or apply GATE to several kernels; RANDF sentence of Section 249 |
| 26c-42zo | MILESTONE_B_FILTERS_CLAUDE.md Sections 254, 255 (rounds 1393, 1394: R436 MK, R437 PIV, close of item 81, item 82 plan) | done | 2026-12-07 | Sections as of commit 363794a | R437 gap repaired (N_a must count pivotal sets inside a term, or minimal ones; as worded the bound is 2^(k-2) times weaker and about 10 times the table); R436 inequality is a theorem (subadditivity plus GATE) | Monte Carlo table of 254.2 not rerun; whether item 82 uses PIV' / PIV''; whether C1325 / C1326 statuses get updated |
| 26c-42zp | MILESTONE_B_FILTERS_CLAUDE.md Sections 256 to 262 (rounds 1395 to 1401: R438 PAIR, R439 MIX, R440 NS2, R441 PIVG, R442 TV, R443 COVER, R444 CAP, F221, F222, C1329, C1331) | done | 2026-12-07 | Sections as of commit 0f94cf4 | R438, R439, R441: no gap found; R442 (iii) and R443 gap repaired (on-switching sets alone do not bound the switches; counterexample m = e OR f); R444 / F222 OPEN GAP (heuristic, false for f_1 = f_2; proved replacement: two-sided pair capacity >= w Var_X(D)/p); MIX fact (ii) false as equality; MIX table rows l = k - 1 are truncation artefacts | Monte Carlo tables of Sections 259 to 261 not rerun; whether later rounds use COVER with on-only sets for plucking steps, or cite F222 as closing the per-gate route; C1329 polylog |
| 26c-42zq | MILESTONE_B_FILTERS_CLAUDE.md Sections 263 to 269 (rounds 1402 to 1408: R445 DIST, R446 PROP, R447 CON82, R448 DROP3, R449 CAPS, R450 TWO-OFF, R451 D2, F223 to F225, C1332 to C1337) | done | 2026-12-07 | Sections as of commit 0d9f65b | R445 (i)-(iii), R448, R449 (i), R450 (i)(ii): no gap found; R450 (iii)(iv) gap repaired (false for fan-in >= 3, path counterexample; d = 2: L^2 [k]_(l+1)/[n]_(l+1)); R451 (ii)-(iv) OPEN GAP (Harris in the wrong direction; counterexample S copies of a gate; proved for pairwise edge-disjoint gates or with Janson term); DIST (iv) 'bounded' false asymptotically; PROP K4 gates feed nothing | tables of Sections 263, 264, 266, 267, 269 were not reproduced (scripts not re-run); R451 (iv) beyond the pair term; a proof or counterexample of D2 (iii) for overlapping gates (needs MIX for C itself) |
| 26c-42zr | MILESTONE_B_FILTERS_CLAUDE.md Sections 270 to 277 (rounds 1409 to 1416: R452 D3, R453 SHARE, R454 LEAF, R455 GAMMA, R456 NU/INF, R457 CON83, R458 EXP, R459 KILL, F226, F227) | done | 2026-12-07 | Sections as of commit 93dc228 | R452 statements, R455 (i)-(iii), R456, R457 (i), R458: no gap found (D3 sharpened: no (1 - m) factors); R459 (i) ERROR (re-weighted terms count sets of on pivotal leaves, not minimal kill sets; AND(a,b)), gap repaired: adv <= (1 - beta)((1 + rho*)^W - 1); R453 (iii) constant 4 not 2 (exact counterexample), (iv) nu <= 1/(1 - m) false; R453/R454/R455 (iv) output step OPEN GAP under sharing (Janson term) | graph-model test of SHARE with shared h-gates; tables not re-run; F227 direct bound is a sketch |
| 26c-42zs | MILESTONE_B_FILTERS_CLAUDE.md Sections 278 to 280 (rounds 1417 to 1419: R460 OVL, C1344, R461 CERT, R462 EXACT; author scripts not rerun) | done | 2026-12-08 | Sections as of commit b67d0f3 | R462 (iii) ERROR (overlap terms not smaller: j = 2 term n^(-2+o(1)), cover detector 0.0275 against 2.3e-4), repaired in polynomial form; R461 (iii) OPEN GAP (R460 (iii) applied to edge-sharing leaves, conjectural C^t); C1344 (a) false with absolute C (star through one vertex, gamma^(1/t) of order n/k); R460, R461 (i)-(ii), R462 (i), (ii), (iv) no gap found | Sections 282 to 285 (281, R463: (i) no gap found, (ii) not rederived, MINOR in (iv)); R466 (a) quotes the false n^(-k) exponent; second-moment lower bound for the cover detector |
| 26c-42zt | MILESTONE_B_FILTERS_CLAUDE.md Sections 282 to 285 (rounds 1421 to 1424: R464 RZ, R465 PATH, R466 SMALLC, R467 CON84; Monte Carlo tables of 283, 284 not re-run) | done | 2026-12-08 | Sections as of commit 0293f65 | 'Razborov part n^(0.44 k)': OPEN GAP (positive plucking errors unpriced; with Erdős-Rado plucking at most n^(Theta(sqrt(k)))); R464 (iii) GAP repaired (pluck after AND gates); R464 (i), (ii), R465 (iii), R466 inequality no gap found; two MINOR | Sections 286 to 292; does any later round supply a robust-sunflower term bound or still quote n^(0.44 k) |
| 26c-42zu | MILESTONE_B_FILTERS_CLAUDE.md Sections 286 to 288 (rounds 1425 to 1427: R468 CHAIN1, R469 TREE, R470 UNC; Monte Carlo table of 286 not re-run) | done | 2026-12-08 | Sections as of commit f02e1f8 | R468 (i)-(iii), R469 table (13 rows), R470 (i)-(ii) and table: no gap found, reproduced independently; R468 (iv) false without conditioning on X clique-free, repaired; R470 OR-chain estimate exp(-C(L2,2) p^3): ERROR, exact formula supplied, conclusion unchanged; two MINOR | Sections 289 to 292; does R474 / R477 quote the OR-chain rate |
| 26c-42zv | MILESTONE_B_FILTERS_CLAUDE.md Sections 289 to 292 (rounds 1428 to 1431: R471 DENSE, R472 SHAPE, R473 CORE, R474 ONE, F232; author scripts and the share columns of 289 not re-run) | done | 2026-12-08 | Sections as of commit 0293f65 (HEAD 82e4d7c) | R471 first moment, R472 (i)(ii), R474: no gap found; R472 general claim 'R_F >= n^(-o(1)) only for near-cliques': ERROR (complete (k/2)-partite graph with parts of 5: R_F >= 10^3.55), hence OPEN GAP for (iv), C1352 and the core-free term of R473 (i); R473 (ii): ERROR in the second-moment display (independent pairs dropped), gap repaired (factor 1/beta); R473 (iii) only for extension-free certificates; three MINOR | Sections 293 to 295; a weighted bound over core-free certificates; share columns of Section 289 |
| 26c-42zw | MILESTONE_B_FILTERS_CLAUDE.md Sections 293 to 295 (rounds 1432 to 1434: R475 CAND, R476 XS, R477 CHAIN85; author scripts not re-run; final inequality of R477 not rederived) | done | 2026-12-08 | Sections as of commit e9a92f0 (HEAD 34738dd) | R475 (iv) / C1355 / (H5): ERROR in the displayed bound (leaves of the tree are selected by K: displayed 10^(-64), true >= 0.329), OPEN GAP, replacement (H5') stated; R475 (ii) gap repaired (Chebyshev, no mu >= 1); R476 (i): ERROR in min of E(H) (121 / 1936 / 31506, balanced disjoint cliques), gap repaired, conclusion unchanged; R476 (ii)(iii), R477 combination: no gap found | Sections 296 to 300; does R480 CUT use mu^2/(mu + Delta) |
| 26c-42zx | MILESTONE_B_FILTERS_CLAUDE.md Sections 296 to 300 (rounds 1435 to 1439: R478 LOCAL, R479 MIX0, R480 CUT, R481 CORECUT, R482 SPREAD; author scripts r1435, r1436 re-run, r1437 to r1439 recomputed independently) | done | 2026-12-08 | Sections as of commit 409ef66 | R480 (ii): ERROR (no cut with unions in [s, 2s] for unbalanced certificates; caterpillar counterexample), OPEN GAP: R480 / C1359 valid only for s-balanced certificates, in general about n^2; R482 (ii), (iii): gap repaired (Janson with Sigma <= 1/(4 ln(1/N*)); max instead of min); R478, R479, R481: no gap found (two unstated hypotheses in R478 (i)) | Sections 301 to 305; does R483 use the cut Q_s(K); literature claims of R485, R486 |
| 26c-42zy | MILESTONE_B_FILTERS_CLAUDE.md Sections 301 to 305 (rounds 1440 to 1444: R483 PIECES, R484 ANCHOR, R485 CAL, R486 SLICE-RECORD, R487 SLICE-BREAK; author tables recomputed independently; three cited papers read through a fetch) | done | 2026-12-08 | Sections as of commit 7314a83 | R483 (ii): ERROR in P[g off] <= (1 + D_core) exp(-N p^C(c,2) q) (all triangles on 6 vertices, p = 0.7 to 0.9), gap repaired: cost <= 2(1 + D) max N*_c/(e m0), still conditional on the cut of R480; R484 (i): gap repaired by hypothesis; R485, R486: Rossman is constant k, two thresholds, not planted; planted case at k = ln n is Blasiok-Meierhofer, not CKR; R487: no gap found | Berkowitz slice statement not rederived; C1362, C1363 not audited; later sections quoting 1/(e q) |
| 26c-42zz | MILESTONE_B_FILTERS_CLAUDE.md Sections 306 to 310 (rounds 1445 to 1449: R488 MIXED-RATIO, R489 MIXED-OVERLAP, R490 CORE-COND, R491 MIXED-JANSON, R492 PER-GATE-CAP; author scripts not re-run) | done | 2026-12-08 | Sections as of commit 59201ea | R488 (ii): ERROR for large nu (R = 22.75 > 20.09 at n = 6), gap repaired with exponent nu K2/(M - f - K2 - nu + 1); R488 (iv), R489 (iv): OPEN GAP (ratio R used where the cut inequality needs the excess R - 1), superseded by Section 310 and F237; R489 (i)-(iii), R490 (ii), R491 (i), R492 (i): no gap found (MINOR: incompatible pairs in the Janson proof, factor 2, shift constant 0.95) | R490 (i), (iii), (iv), R491 (iv) extended Janson, R492 (ii) Monte Carlo not checked |
| 26c-42zzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 311 to 315 (rounds 1450 to 1454: R493 to R497, F238 to F241) | done | 2026-12-08 | 2c51e09 | R493 (i) slice sentence ERROR (T_m(x_(-e)) is increasing, error 0), corrected with minterm width s: gap repaired; R496 (v) / R497 (i) embedding GAP repaired (inner count resampling); R497 (ii) OPEN GAP (exact clique size), no consequence for F241; rest no gap found, numbers reproduced | does any later section quote R493 (i) on the slice or R497 (ii); cited theorems not opened |
| 26c-42zzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 316 to 318 (rounds 1455 to 1457: R498 to R500, F242, F243) | done | 2026-12-08 | 2c51e09 | no gap found; all exact numbers reproduced (character biases, star biases, n = 7 exhaustive TV 0.541, best character 0.045, triangle parity 0.354); one MINOR (star bias scales like (k/n)^3) | Monte Carlo of R499 (ii) and local-search values not re-run; literature paragraph not opened |
| 26c-42zzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 319 to 328 (rounds 1458 to 1467: R501 to R510, C1375 to C1383) | done | 2026-12-08 | 9b8b682 | R506 (i) ERROR (P[t >= 3] bound false: triangle) and (ii) GAP (large r), gap repaired (constant-order nonsingular principal submatrix); R510 (ii) ERROR in a side clause (good-matching pairs and (REC)), corrected; rest no gap found; C1377 confirmed exhaustively on 7 vertices (41 values of q) | slice transfer of Section 319; R508 (ii)-(iii); 'good matching implies NF certificate' open; conjectures C1376 to C1383 are evidence only |
| 26c-42zzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 329 to 341 (rounds 1468 to 1480: R511 to R523, C1384 to C1389) | done | 2026-12-08 | 89ab333 | R520 (i) GAP in the proof, gap repaired; R521 (i) partial proof completed by a new lemma (proves C1388 (b)); R523 (ii) ERROR (script counts created edges, lemma defines fill as A2 != A; F245 row false with the stated definition); C1387, C1388 (a), C1389 false (author's F245, F246, reproduced); rest no gap found, all tables reproduced | fill count used in r1481_minfill.py (Section 342 (i)); F244 heuristic; conjectures C1384 to C1389 are evidence only |
| 26c-42zzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 342 to 348 (rounds 1481 to 1487: R524 to R530, F246, F247, C1390 to C1393) | done | 2026-12-08 | 61a0677 | R526 (i), R527 (i), R528 (i), R529 (i), R530: no gap found (closed formula = direct Schur computation and C1393 on all graphs with at most 7 vertices, independent program); C1390 gloss '(REC) itself' false (sufficient only, counterexample); R524 counts valid only for one-sided fill, C1389 as stated fails at 7 vertices; all author scripts reproduced | bound column of R526 (ii); conjectures C1390 to C1393 are evidence only |
| 26c-42zzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 349 to 352 (rounds 1488 to 1491: R531 to R534, C1394 to C1396) | done | 2026-12-08 | bc26378 | R531, R534: no gap found (identities and the 4-drop criterion verified exhaustively for order at most 7 with own code; C1394 holds there); 351.2 ERROR: max b(U) at N = 6 is 8, not 2, joint counts truncated, C1396 (a) false already at N = 6 (corrected by annotation, no consequence); R532 reproduced with the author's programs only | independent implementation of the local Hall check (R532, C1395) |
| 26c-42zzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 353 to 356 (rounds 1492 to 1494: R535 to R537, F250 to F253, C1397) | done | 2026-12-08 | e58c092 | J1-FORM (a), (b), (c) and the star-image lemma: no gap found (rederived; exhaustive against ranks for order at most 7); F250, R535 counts, row 1 of 354.1 confirmed with independent code; independent local Hall check exhaustive for order at most 7; 353.1 ERROR in a descriptive sentence (tight images at N = 7 are of two types, not one); all tables reproduced, missing seeds recorded | independent extended-Hall check at densities other than 1/2; C1394, C1397 are evidence only |
| 26c-42zzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Section 357 (round 1495: R538, F254, C1398) | done | 2026-12-08 | f6b2921 | no gap found: atlas reduction correct and atlas complete for 7 vertices (orbit count); table of 357.1 reproduced with independent code (C1393, C1394 hold for all 8-vertex graphs); 357.2 reproduced, MINOR: leaf images = star images of R537; 357.4 criterion rederived and verified | r1495_leaf.c not re-run; C1398 is evidence only |
| 26c-42zzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 358 to 362 (rounds 1496 to 1500: R539 to R543, F255 to F259, C1399 to C1401) | done | 2026-12-08 | 243b23d | hand lemmas (359.3, GIRTH5, EXPAND, F255): no gap found, tested with independent code; N = 10 counterexample to C1394 / C1400 confirmed (N_bad 132 > P1 126); MINOR: seeds and script arguments not recorded | NOT reproduced: N = 9 exhaustive runs, rule tables, 361 (LP), 362.2 two-step data (route superseded by R544) |
| 26c-42zzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Section 363 (round 1501: R544 MIXED-PIVOT, GOOD-EDGE, F260) | done | 2026-12-08 | 243b23d | no gap found: proof of C1382 checked line by line, GOOD-EDGE rederived without R534; good edge, Schur identity and domination verified exhaustively for at most 7 vertices (exact arithmetic) and on the two F259 graphs | 363.4 (ii), (iii) against R503 / repaired R506 (Section 364); author programs of 363.6 and F260 not re-run |
| 26c-42zzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 364 to 368 (rounds 1502 to 1505: R545 QUAD-THM, R546, R547 CUBIC-REDUCE, R548 SHIFT) | done | 2026-12-08 | f50cef9 | ERROR: C1402 (revised), C1403, hence C1406, C1407 and the nu-based cubic bias bound refuted by C_m = (x_1+..+x_m)(y_1+..+y_m)(z_1+..+z_m) (j = 2 from m = 2; j = 1 from m = 16 at s = 1/2); implications 366.1, 368.1: no gap found; GAP in the explicit threshold of QUAD-THM repaired | whether the research session took the counterexample over (statuses of C1402, C1403, C1406, C1407; a linearly invariant parameter instead of nu) |
| 26c-42zzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 369 to 378 (rounds 1506 to 1514: R549 to R557; Deletion Lemma, ONE-MONOMIAL, fibre reduction, NU2-EXHAUST, BIAS-FORM, NU2-BIAS, NU2-CERT) | done | 2026-12-08 | d0466b1e | ERROR: C1409 (bias form, the declared live target) false for general nu (C_m: m >= 9 at s = 1/2), C1407 false from m = 16; proved lemmas and all nu <= 2 computations: no gap found, reproduced independently with an exact Bernstein certificate | whether the research session marked C1407 / C1409 refuted; tight profile only from the product case (unchecked); 369.1, 373.3, hill climbing not reproduced |
| 26c-42zzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Section 379 (round 1515: R558 JUNTA-VDC, heterogeneous R544) | done | 2026-12-08 | 22dc86bb | no gap found; heterogeneous R544 completed by monotone coupling; constant 16 can be 4; c = 1 removes the null-bias term, so item 94 does not need C1409; chain verified exactly on toy instances | end-to-end non-vacuous test needs about 30 vertices; 380.2 only hand checked |
| 26c-42zzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 380 to 387 (rounds 1516 to 1523: R559 TRIRANK / LOW-RANK-CUBIC, R560 KRON / TRI-PLANT, R561 BLOCK, R562 TRI-UNCOND, R563 SUPPORT-RANK, R564 CUBIC-BIAS / PLANT-BIAS / DECOMP, R565 INDUCED-FAMILY, R566 MULTI-STAR) | done | 2026-12-08 | b68190bb | no gap found; MINOR: thresholds of 383.5 are 837 / 1667 (not 828 / 1659), 380.2 quotes the unrepaired R545 threshold, loss in 385.2 can be C(k,2), rate 0.00328 in 386.1; every lemma verified by independent code | end-to-end test of 383.5 impossible at small n (tested link by link); conjectures C1410 to C1415 untested |
| 26c-42zzzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 388 to 396 (rounds 1524 to 1531: R567 SIGMA-SCALING, R568 DEG-D-BIAS, R569 DEG-D-PLANT, R570 corollary 392.2 only, R571 STS-SIGMA, R572 COSET-BLOCK / STS-BIAS, R573 COUPLING-D / LOW-R3 / R3-REDUCTION, R574 SPARSE-VDC / TRI-GROUP) | done | 2026-12-08 | 726a635 | gap repaired in 391.1 (factor (1 + o(1)) false for d >= 4: correct factor c_d^(-C(k,2)), no rank loss); OPEN GAP in the conditional sketch 391.2 (superseded by 396.4); no gap found elsewhere; phi(5) = 0.923893438640 and all thresholds confirmed | Kaufman-Lovett quoted, not read; C1416 to C1418 untested; Monte Carlo of 396.3 only to order of magnitude |
| 26c-42zzzzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 397, 398, 400, 401 (rounds 1532, 1533, 1535, 1536: R575 TRI-QUAD / RANDOM-RANK, R576 DET-ENTRY / K4-SPARSE, R578 K4-STAR, R579 K4-PLANE; Section 399 is a summary, not audited) | done | 2026-12-08 | 2e9dffd | no gap found in R575, DET-ENTRY, R578, R579; statement of conjecture C1420 corrected (planted case needs (n - k)^2; exponent 2^(C(s,2) - 2)); minor: crossover 560 (397.5), threshold 3718 (400.5) | 397.6 Monte Carlo and 398.2 rows n >= 50 not re-run; C1419, C1421, C1422 untested |
| 26c-42zzzzzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 402 to 411 (rounds 1537 to 1546: R580 KS-STAR / BIASED-SZ, R581 CLIQUE-PACK / KS-GROW / ROW-ESCAPE, R582 JOIN-PATTERN, R583 MM-WITNESS, R584 RANK-DELETION / LOCAL, R585 AVG-DELETION, R586 SPLIT-PIVOT / XOR-AMPLIFY, R587 summary, R588 BIAS-COMPARE / C1429-FULL, R589 DIRECT-NULL) | done | 2026-12-08 | 5632e25 (Sections 402 to 411 before the auditor notes of run 121) | R586 reduction to C1429 (408.2 'In particular', 408.3): gap repaired (law of (h, T) after SPLIT-PIVOT is 'uniform on S1, rows on the complement'; direct Markov argument gives the partitioned quantity, target C1430); all proved lemmas: no gap found (R588 C1429-FULL, R589 conditional on quoted theorems); MINOR: 402.4 constant, CLIQUE-PACK needs j >= 3, rate /s in KS-GROW, 403.4 clique-neighbourhood sentence, 405.3 (iii), 'equivalent' in 411 | quoted theorems (U^3 inverse over F2 and its attribution, Kaufman-Lovett, Bogolyubov) in the literature; experiments r1537 to r1546 not rerun; KS-GROW with explicit n_0; Monte Carlo of the rank for JOIN-PATTERN on 6 vertices |
| 26c-42zzzzzzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 412 to 418 (rounds 1547 to 1553: R590 R3-CORR / PIVOT-SUM, R591 GENERAL-PIVOT, R592 WEIGHT-AVERAGE / PIVOT-BIAS, R593 PIVOT-BOGOLYUBOV / COMPRESSION-DECOMP, R594 PIVOT-KL-TRI, R595 RAINBOW, R596 U3-FIX-INVARIANCE / INVERSE-COMPARE) | done | 2026-12-08 | 0b59851 | all proved lemmas: no gap found (exact tests on 9 coordinates); corollary of 414.2: gap repaired (E lambda^(|A2(S)|) is not exp(-Omega(E|A2|)): hub pivot; use an independent pivot subset); conjectures C1433 and C1436 false as stated (padded disjoint monomials; dense cubics have A2 empty); auditor lemma RAINBOW-BOX (|bias P|^8 <= bias of the rainbow part) and C1436' | tight test of RAINBOW-BOX; whether the author took over C1436' and the corrected corollary; C1437 untested; literature behind the C1434 remark |
| 26c-42zzzzzzzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 419 to 424 (rounds 1554 to 1559: R597 summary, R598 SPARSE-CUBIC / LOCAL-QUAD, R599 PRIVATE-RANK / PRIVATE-PIVOT, R600 INDUCED-MATCHING / THREE-EDGE, R601 RANDOM-DENSE, R602 TENSOR-POWER / CONV-CUBIC) | done | 2026-12-08 | 54099fa | no gap found in R598 to R602 (exact tests on 11 to 13 coordinates, identities on 1774 graphs); three MINOR proof corrections (LOCAL-QUAD conditioning; middle term of RANDOM-DENSE; constants); conjecture C1439 not well posed as stated | Monte Carlo for RANDOM-DENSE; source for the tricoloured sum-free upper bound; r1556_private.py, r1558_stsmatch.py, r1559_conv.py not rerun |
| 26c-42zzzzzzzzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Section 425 (round 1560: R603 INDUCED-DELETION / CODEGREE-INDUCED / LINEAR-INDUCED, F300 refutation of C1439, C1440) | done | 2026-12-08 | fe4df98 | R603: no gap found (499 exact comparisons with nu_ind); F300: gap repaired (arank <= 3 r3; restricted first moment covering the removal of a part of r3 <= B); 'C1440 implies cubic C1373': OPEN GAP as stated (planted half; needs (II') or (II'')) | whether C1441 / later sections carry the planted half; r1560_adversarial.py table not rerun |
| 26c-42zzzzzzzzzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 426 to 432 (rounds 1561 to 1567: R604 to R610) | done | 2026-12-08 | ae8a57f | R604, R605, R608 (i)(ii), R609, R610: no gap found; R606: gap repaired (count of good pairs in step (i)); R607: two false intermediate statements corrected (success probability q/2, not 1/2; rank W_j tail exp(-c m), not exp(-c m^2)), Claim unchanged; C1444 false as stated (fails at j = 1 with probability >= 1/3), C1444', C1444'' proposed; 'C1441 implies cubic C1373': OPEN GAP as stated (planted half); remark of 427.3 false (all-ones gives F = 0) | do later rounds use C1444 uncorrected or Bernoulli(1/2); planted CYCLE-FLAT; author scripts r1561 to r1567 not run |
| 26c-42zzzzzzzzzzzzzzzzzzzzzzzz | MILESTONE_B_FILTERS_CLAUDE.md Sections 433 to 439 (rounds 1568 to 1574: R611 to R617) | done | 2026-12-08 | 732a694 | R611 to R615: no gap found after corrections (R611 (ii): false intermediate 'm/2 columns with ad in S' corrected to qm/4 with full proof; R611 (i): hypothesis ad in S added; 433.3 sequential form false for c >= 2pq; quantifiers of C1448, C1449, C1451 made explicit); R616, R617 computations not rerun | author tables with other seeds; does item 100 state C1451 with the quantifiers; exceptional-Lambda count |
| 26c-42-r126 | MILESTONE_B_FILTERS_CLAUDE.md Sections 440 to 444 (rounds 1575 to 1579: R618 to R622) | done | 2026-12-08 | ef978a4 | gap repaired: echelon step in LIGHT-SUBSPACE (441.4) false, replaced by a pivot-column argument, same bound; R618, R620, R621, R622: no gap found (MINOR: t <= r + 1 in 440.1; prefactor 2^t in 442.1 (iii); K is Bernoulli(q/2), = p via q = 2p); chain to the n^2 exponent of the 4-clique parity: no gap found, AI audits only | explicit constants c(p) through the chain for one p; numerical check of E 2^(-rank F) <= E_Lambda P(Lambda) at m = 3, q = 2p; a human check of SPARSE-VDC d = 4 |
| 26c-42-r126b | MILESTONE_B_FILTERS_CLAUDE.md Sections 445, 446 (rounds 1580, 1581: design computation, R623) | done | 2026-12-08 | 50bc130 | no gap found in R623 (RESTRICTED-ARANK, PRODUCT-CUBIC); 445.1 row 3: wrong label and wrong example type (counts correct) | C1458 as made precise in Section 447 (R624) |
| 26c-42-r127 | MILESTONE_B_FILTERS_CLAUDE.md Sections 447 to 449 (rounds 1582 to 1584: R624, R625, R626) | done | 2026-12-08 | 548fb3c | R624 DIAGONAL-EXACT, R626 BLOCK-ARANK: no gap found; R626 C1459 for block-disjoint cubics: gap repaired (grid replaced by Bernoulli + monotone cells); 'C1458 settles cubic C1373' (447.3, 449.4 (3), write-up 13.3): OPEN GAP as stated (planted half needs arank >= 3 C(k,2); LOW-R3 only to r3 = O(log n); uncited structure theorem); 448.1 N = 7 row is a search artifact; C1459 verified exhaustively at N = 6 | sharper DROP constant; real search for C1459 at N = 7; rows 2 to 4 of 447.2 not recomputed |
| 26c-42-r127b | MILESTONE_B_FILTERS_CLAUDE.md Sections 450, 451 (rounds 1585, 1586: R627 pointer, R628) | done | 2026-12-08 | 548fb3c | R628 BIASED-ARANK: no gap found; 'C1460 implies cubic C1373': open gap of 447.3; monomial value corrected (1 - 3 q^3/8) | F326 not audited |
| 26c-44 | S4_CHAIN_CLAUDE.md (R627, 102 lines: the consolidated s = 4 chain) | done | 2026-12-08 | 331ce72 | no gap found, conditional on R574 (degree-4 SPARSE-VDC, planted form) and R575 as registered; MINOR: tau <= 1/2, prefactor 2^(t1), unused bound on u, equal-size sub-parts in Step 9 | R574 in degree 4 from scratch, or a human expert on it; numerical c(1/2); author scripts not rerun |
| 26c-45 | S5_CHAIN_CLAUDE.md (R632, 79 lines: the consolidated s = 5 chain with S-masks and planted version) | done | 2026-12-09 | 1e2bac6 | no gap found, conditional on R574 (degree-6 SPARSE-VDC, planted form) and R575; two MINOR points repaired by annotation (exceptional counts m/8 must be q m/16, otherwise no good row for p < 1/4; aggregation over b for the thinned masks in step (4)); 'K independent of the partition' not needed | R574 in degree 6 from scratch, or a human expert on it; explicit c(1/2); lower-tail simulation of steps (2) to (5) |
| 26c-42-r128 | MILESTONE_B_FILTERS_CLAUDE.md Sections 452 to 455 (R629 APEX-ROW, R630 ROW-LINEAR, R631 ROW-SPAN, R632) | done | 2026-12-09 | bc18657 | no gap found; all identities confirmed by independent code (E1 to E4); 453.2 is an unmasked reduction to C1462, superseded | nothing specific beyond row 26c-45 |
| 26c-42-r128b | MILESTONE_B_FILTERS_CLAUDE.md Sections 456 to 458 (R633 DET-FORM and s = 6 flattening, R634 APEX-PAIR, R635 Monte Carlo) | done | 2026-12-09 | bc18657 | no gap found; F6 formula and APEX-PAIR confirmed against finite differences of the full 6-clique parity with |L|, |R| up to 5; Monte Carlo reproduced | C1463, C1464 open; nothing is claimed for s = 6 |
| 26c-42-r129 | MILESTONE_B_FILTERS_CLAUDE.md Sections 459 to 461 (R636 APEX-FACTOR, R637 K-INDEPENDENCE, R638 B x E LINEARIZATION, R639 COLUMN-PROCESS) | done | 2026-12-09 | 5895df0 | R636 to R638: no gap found; R639: gap repaired (S-mask on H_g in 461.3 (a)); ERROR in conjecture statements: single-apex C1465, C1466, C1467 false as stated (zero-apex event of probability >= 2^(-6m)), corrected forms in the Auditor revision after Section 461 | tables 459.3, 460.3, 461.5 not reproduced; the corrected C1467' against S6_CHAIN Sections 4, 5, 7 |
| 26c-46 | S6_CHAIN_CLAUDE.md (R642/R643 consolidation of the s = 6 chain, 108 lines, new in round 1600; Section 10 added in round 1602) | done (duplicate row) | 2026-12-11 | see next row | run 160: this row was a leftover duplicate; the audit is the next row (run 130) | nothing |
| 26c-46 | S6_CHAIN_CLAUDE.md (108 lines: consolidated s = 6 chain at p = 1/2, Section 10 for p in (0.08, 1/2], Section 11 planted) | done | 2026-12-09 | 19ace02 (blob 82147fbf7f before the auditor notes) | no gap found, conditional on R574 (degree 9), R575, R622, R643; three MINOR points annotated (dropping indices outside C1, D1 is valid only on rows (b,0); rho = 1/8 incompatible with R/24 and eps < rho/24 insufficient: take rho = c gamma/72; missing S-mask on h(bg) in Section 10) | R574 in degree 9 from scratch or a human expert; R643 (Section 465) for Section 10; lower-tail simulation of 7.3 to 7.5 |
| 26c-42-r130 | MILESTONE_B_FILTERS_CLAUDE.md Sections 462 to 464 (R640 RANK-CODE SELECTION, R641 ROW-BLOCK PROCESS, R642 TYPE-KRONECKER) | done | 2026-12-09 | 5f06ad8 | no gap found as conditional statements; identities confirmed by independent code (A1 to A4); one note after 464.7 (k = 0 rows; rho <= R/(72 m); Delta1 inside D1 and delta) | tables 462.3, 463.4 not reproduced |
| 26c-42-r130b | MILESTONE_B_FILTERS_CLAUDE.md Sections 465 to 469 (R643 SHARP RANK-CODE SELECTION, R644 BOOTSTRAP, R645, R646 PLANTED-REDUCTION, F334, F335) | done | 2026-12-09 | d689a2d | R643, R644 (i) to (iv), R646: no gap found; ERROR in the constant of remark 466.3 (threshold 6 (1 - q0) N does not follow; counterexample N = 9; corrected to 2 log2(1 + 7 (1 - q0)) N), annotated; OPEN_PROBLEMS round 1601 carries the same constant | table 466.4 and the s41 scripts not rerun; F335 script |
| 26c-47 | SGEN_MULTIPARTITE_CLAUDE.md (157 lines, Sections 0 to 14: general-s proof document, multipartite route; R652, R654, R657, R658, R660) | done | 2026-12-09 | 3e1ced9d (blob 568d13108d before the auditor notes) | s = 4, 5, 6 (all p, null and planted): no gap found, conditional on R574, R622, R640, R646, with constants as in R1 to R3 of the Auditor revision; s >= 7: OPEN GAP (induction of 10 (i) and last sentence of 14 are not proofs: J blocks depend on further eta rows and on alpha_t(p1, .), t >= 7; missing lemma NESTED MULTILINEAR SMALL BALL, R4) | whether the lemma gets written (audit s = 7 first, exact dependency check at d0 = 19); R574 in general degree; Fourier-over-lambda alternative for the s = 6 column small ball |
| 26c-42-r131 | MILESTONE_B_FILTERS_CLAUDE.md Sections 470, 471, 473 to 476 (R647, R648, R650, R651, R653); 472 (R649, computation) not read | done | 2026-12-09 | 9fca086 | R647, R648, R653 (conditional on conjecture C1478): no gap found; R650 (v), R651 step 5 superseded by the document (F337, F338); R651 'every s' inherits the open gap of row 26c-47 for s >= 7 | Section 472; nothing else specific |
| 26c-42-r131b | MILESTONE_B_FILTERS_CLAUDE.md Sections 477 to 486 (R654 to R663); 477, 480, 481, 483 through SGEN (row 26c-47); 478 (R655) not read | done | 2026-12-09 | 16308f40 | R659 (C1478 for single slices), R661 pencil formula, R662 proved pieces, R663 W-form and structure lemma: no gap found; R659 confirmed on all 65535 nonzero 4 x 4 matrices | Section 478 and write-up Section 16; (I1), (I2) for k >= 3 are open conjectures, audit any claimed proof |
| 26c-47b | SGEN_MULTIPARTITE_CLAUDE.md Sections 15 to 17 (R666 s = 7, R667 NESTED ROW PROCESS; rounds 1624 to 1626), with MILESTONE_B Sections 489 to 491 | done | 2026-12-09 | f21235f | no gap found (run 131 gap R4 closed at AI-audit level); four MINOR repaired in Auditor revision R5 to R8 (general form of NRP, 'm/2' row sets versus good fraction, S-masks of pair edges at p < 1/2, nested typicality with Markov step) | author's full write-out of GENERAL NRP with constants, if it appears; Section 12 at p < 1/2 end to end |
| 26c-48 | SPARSE_VDC_CLAUDE.md (R668, 60 lines: R574 / R573 in general degree, null and planted), with MILESTONE_B Section 492 | done | 2026-12-09 | 61ce4d6 | no gap found; Theorem checked exactly null and planted for D = 2, 3, 4; one MINOR (Jensen over the conditioned edges) added | DET-FORM (R633) in general degree; R622, R640, R646 |
| 26c-49 | DET_FORM_CLAUDE.md (R675 DET-FORM general degree, R676 flattening R647; 78 lines, whole file), with MILESTONE_B Sections 499, 500 | done | 2026-12-09 | 99aafc5 (blob 22ec82c011 before the auditor revision) | no gap found; lemma checked on full normal forms for D = 2..6; flattening checked with leftover vertices, planted K, several tau at s = 6; three MINOR clarifications (D1 setting of Section 6 narrower than SGEN Section 0; D2 S-masks; D3 wording) | p < 1/2 reading of F inside SGEN Section 12 end to end |
| 26c-51 | AFFINE_EXP_MOMENT_CLAUDE.md (R677; 52 lines, whole file), with MILESTONE_B Section 501 | done | 2026-12-13 | f3e217a (blob 28bb865ae2 before the auditor revision) | run 205: no gap found; identity, inequality, equality case exact on 300 families; Section 5 table stale in two rows (annotated) | Section 3 depends on the linearization of SGEN Section 2 (run 131); re-audit only if modified |
| 26c-47c | SGEN_MULTIPARTITE_CLAUDE.md Section 18 (R671 GENERAL NRP with explicit constants), with MILESTONE_B Section 495 | done | 2026-12-09 | f1524b3 (blob 5b3d6b255a before the auditor revision) | no gap found; three MINOR repaired (R9 failure exponent exp(-x g m^2/16) not exp(-x m^2/4); R10 count of failing rows; R11 the bound is for x_1 and is exp(-Theta(s^2 log s)), not quasi-polynomial); recursion checked numerically s = 6..14 | values of a_s, g; Section 12 at p < 1/2 as one pass |
| 26c-42-r133 | MILESTONE_B_FILTERS_CLAUDE.md Sections 487, 488 (R664, R665, F343, F344) | done | 2026-12-09 | 98c0e5f | R665 (disjoint supermultiplicativity): no gap found (rank subadditivity and independence); R664 (I2) is an observation, reproduced independently (0 violations in 3350 families, k <= 5, tight), not a proof; F344 reproduced (overlapping log-supermodularity fails) | (I2) for k >= 3 and (I1) remain open conjectures (C1478) |
| 26c-50 | C1458_PROOF_CLAUDE.md (R679, R680; 86 lines, whole file), with MILESTONE_B Sections 503, 504 | done | 2026-12-09 | af51258 | no gap found in Sections 1 to 6 (every inequality rederived; exact checks T0 to T4c); one MINOR (Cauchy-Schwarz step for the rho_3 form); citation GAP in 7 (a) and 503.4: srk <= C ark over F2 is not in Cohen-Moshkovitz (F != F2 only) | confirm a source for srk <= C ark over F2 (AKZ, Lampert); re-audit only if modified |
| 26c-42-r134 | MILESTONE_B_FILTERS_CLAUDE.md Sections 505, 506 (R681, R682, C1482 to C1484) | done | 2026-12-09 | 34852bc | no gap found; R681 conditional on Samorodnitsky and Kaufman-Lovett (not checked against the texts); R682 (ii) holds with 2 rho^2; MINOR wording of the R681 consequence (dichotomy) | statements of the two external theorems; coupling of the uniform k-set in 506.2; 506.3 script |
| 26c-42-r135 | MILESTONE_B_FILTERS_CLAUDE.md Sections 507 to 513 (R683 to R689), with C1458_PROOF_CLAUDE.md Section 10 | done | 2026-12-09 | 096f513 (C1458_PROOF: aae9a47) | no gap found; R683 (kernel, cubic case of C1373) and R687 conditional on external theorems NOT opened by the auditor (Draisma-Karam, Lampert, Milicevic / Moshkovitz-Zhu: web fetch refused); MINOR: additive terms of Lampert's bound in 507.1, exponent alpha^3/4, factor 2 between advantage and TV in R688, c = 4, wording of eps in 511.1; remark: AFFINE-EXP-MOMENT not needed in R686 | open the four sources (F2 included? subtensor = index restriction?); Section 514 (R690) and later; the bounded-arank side for D >= 4 is open by the author's own account |
| 26c-42-r135b | MILESTONE_B_FILTERS_CLAUDE.md Section 514 (R690: odd graph of an integer quadratic mod 4) | done | 2026-12-09 | 3d0efcd | no gap found in (i) to (iv); table of 514.2 reproduced; remark on the planted kernel (R = I u J); clique data to N = 64 (arank about 0.83 nu) | C1488, C1489 are conjectures; mixed families untreated |
| 26c-42-r136 | MILESTONE_B_FILTERS_CLAUDE.md Sections 515 to 520 (R691 to R696: rank of the odd graph, C1488b with 0.2284, degree-2 phases, mixed cubic phases, balanced forms) | done | 2026-12-09 | a4037b6 | no gap found; two MINOR (slice rank 6 per hyperbolic piece; quantifiers in R692 (iii)); all identities and tables reproduced by independent code; bijection of R696 exhaustive at N = 3 | literature of 518.2, 520.3 NOT opened (BFHHL abstract p >= 2?; Tao-Ziegler bias implies low rank = C1490 (b)?); Section 521 (R697) |
| 26c-42-r136b | MILESTONE_B_FILTERS_CLAUDE.md Section 521 (R697: integration at N = 4), PARTIAL | done (partial) | 2026-12-09 | 4b0c515 | R697 (i) no gap found (spans 10 and 14, the 15 slice-rank-1 cubes reproduced); R697 (ii) not audited | exact slice rank of the 16384 balanced forms and the BFS 'max summands' column: write an independent slice-rank routine for 4x4x4 over F2 |
| 26c-42-r137 | MILESTONE_B_FILTERS_CLAUDE.md Sections 522 (R698 INTEGRATION LEMMA, degree 3) and 525 (R701 U4 bypass) | done | 2026-12-09 | 46cb024 | no gap found; R698 (iii) conditional on Lampert's bound (citation not opened) | open Lampert (Discrete Analysis 2025) for the constant and the field F2; sharper block test at N >= 8 for codim 2 |
| 26c-42-r137b | MILESTONE_B_FILTERS_CLAUDE.md Sections 523.2 (R699 (ii) quartic realization rule) and 526 (R702 PAIR INTEGRATION LEMMA) | done | 2026-12-09 | 46cb024 | R699 (ii) no gap found (finite proof by monomials); R702 gap repaired (proof by multilinear coefficients of P P2 written out; statement unchanged) | 523.3 / R699 (iii) (coset step, cited partition-rank bounds) and Section 524 (R700) NOT audited; 'every realizable form is realized' in the basis-free form |
| 26c-42-r138 | MILESTONE_B_FILTERS_CLAUDE.md Sections 527 (R703 span of pair pieces), 528 (R704 linear quartic phases; F354) | done | 2026-12-09 | 206ade2 | R703, R704: no gap found (rank-1 spanning proved for every N; exact spans N = 4 to 8); F354: OPEN GAP in the conclusion: C1493b is not refuted by l^4 (legal remainder, vanishes on (ker l)^4); C1493b, C1493c, C1493d are equivalent | Naslund 2020 not opened; the real content is the integration of a remainder vanishing on V^4 (coset step 523.3) |
| 26c-42-r138b | MILESTONE_B_FILTERS_CLAUDE.md Sections 529.1 (R705), 532 (R708 (i), (ii)), 533 (R709 (i), (ii)) | done | 2026-12-09 | 206ade2 | no gap found; C1496 tested exhaustively for (n, m) = (2,2), (2,3), (3,2), (3,3), (4,2): no violation, many equality cases | F355 data, R708 (iii) halving sketch, searches of 533.3 NOT audited; C1496 at n = 4, m = 3 needs C |
| 26c-42-r139 | MILESTONE_B_FILTERS_CLAUDE.md Sections 530 (R706), 531 (R707) | done | 2026-12-09 | 2e3428b | no gap found; the pair identification R706 (ii) (a sketch in the file) proved in full in the auditor note; value-table recomputation N = 4, 5 | C1493d open; nothing else specific |
| 26c-42-r139b | MILESTONE_B_FILTERS_CLAUDE.md Sections 534 to 542 (R710 to R717: diagonal lemma, normal form, rank dominance) | done | 2026-12-09 | 2e3428b | no gap found in the proved parts; 3 MINOR (R710 (iv) 'pivot' wording, counts are unordered tuples, range of the Abel sum); d = 3, 4 spectra, dominance, maximizers = GL orbit reproduced with independent C code; no violation of C1496 / C1500 in hostile searches up to d = 7 | NOT audited: F4/F5 counts (R713 (iv), R715), R714 at d = 4, 5, coordinate rules R711 (iii); C1500 at t = 2 is the next thing a proof attempt should be checked on |
| 26c-42-r140 | MILESTONE_B_FILTERS_CLAUDE.md Sections 543, 544 (R718, R719, C1502: VC dimension, greedy basis) | done | 2026-12-09 | b01198b | R718 and R719 (t = 1): no gap found; C1502 FALSE at d = 5, t = 3 (5 explicit forms, one with both tie orders failing); C1501, C1500 survive; greedy statement exhaustive at d = 4 | whether the author's replacement for C1502 (if any) survives the climb './vc 5 2 6000 11'; C1501 at d = 6 cannot be searched over all bases: needs a smarter test |
| 26c-42-r140b | MILESTONE_B_FILTERS_CLAUDE.md Sections 545, 546.1, 548 (R720, R721 (i), R723 (i) (ii)); R722 read only | done (R722: no verdict) | 2026-12-09 | b01198b | no gap found; table values reproduced; H-TZ matches Tao-Ziegler Theorem 1.20 in an AI web read of the arXiv extract | R722 line by line when written (uniformity over cubic phases); R721 (ii) (iii), R723 (iii), Section 549 F363, write-up Section 23 not audited; a human should confirm Theorem 1.20 on the published text |
| 26c-42-r141 | MILESTONE_B_FILTERS_CLAUDE.md Sections 551 to 557 (R724 to R730: degree-4 case R726, uniform degrees R727, every fixed degree R728, recursion R729, R730) | done (R730: no verdict) | 2026-12-09 | 68b80f1 | R726 to R728: gap repaired (SPARSE-VDC / R686 / R687 were classical only; non-classical extension written out, 900 exact cases); conditional on Tao-Ziegler Theorem 1.20 (unopened); 2 MINOR (554.2 arithmetic, m in 555.1); R729 one table entry wrong (113 is 999); R724, R725 no gap found | Theorem 1.20: T-valued hypothesis, K independent of dimension (human or web run); is single-P Gamma o P the intended degree-4 form of C1373; R730 (ii) independent restricted-bias code |
| 26c-42-r142 | MILESTONE_B_FILTERS_CLAUDE.md Sections 558 to 565 (R731 to R737: single-step bounds, degree versus advantage) | done (R733, R737 tables not re-run) | 2026-12-09 | b9a506e | R731, R732, R734, R736 numbers: no gap found; ERROR in the conclusion of R736 / R737 and in C1508b: square waves of the edge count have degree <= D and advantage about 0.6 D single-edge units (plus-minus one), not D^(1/2); auditor lemma: first-order optimum 3/2 at D = 2 | degree of the wave at m = 832 by the full rule; exact optimum over all symmetric functions at D = 16; non-matching supports for the wave; re-run r1693, r1697 |
| 26c-42-r143 | MILESTONE_B_FILTERS_CLAUDE.md Sections 566 to 573 (R738 to R745: level decomposition, first and second order) | done (568.2, n = 7 rows of 569.2, random rows of 567.2, last column of 573.1 not re-run) | 2026-12-09 | f3caed3 | tables and identities: no gap found; ERROR in the literature status of R742 (iii) / C1511 (L_(1,1) <= 4d is a theorem of CHLT 2019); auditor lemma: L_(1,2) <= 21/8 for all quadratics; two minor wordings | open the CHLT paper itself; exhaustive level 2 at N = 7, D = 2 (2^28); the rows not re-run |
| 30 | FIXED_DEGREE_PLANTED_CLAUDE.md (R735, consolidated fixed-degree theorem) | done | 2026-12-09 | 2dab8a7 | no gap found (assembly); conditional on E1, E2, E3 and on arank <= prank (E5, citation missing, added in the auditor revision); L4 no longer pending | cited papers with web access; L2 with the union of index sets; positive control for the L3 test |
| 26c-42-r144 | MILESTONE_B_FILTERS_CLAUDE.md Sections 574 to 578 (R746 to R750: composition lemma, clique probabilities, vertex Moebius decomposition, matchings, stars / cliques / K_(a,b)) and 580 to 583 (R752 to R755: N_1 <= d + 1, I odd, residues, polynomial-method criterion) | done (579, table 576.2 not audited) | 2026-12-11 | 10e0184 | no gap found; all tables and exhaustive counts reproduced by independent code; three MINOR annotated (per-term versus sum criterion in 575.2, last row of 575.2, wording of R755 (ii)) | Section 579; whether N_1 = d is impossible in general (data at d = 3, 4 only); CHLT original |
| 26c-42-r146 | MILESTONE_B_FILTERS_CLAUDE.md Sections 591 to 596 (R763 to R768: constant c_2(D), mixture identity, adversarial second-order data, growing degree, span bound 1 + L + Q, structure of C1519) | done (593.1 n = 7 row, most of 594.1 not rerun) | 2026-12-11 | 10e0184 | no gap found in R763, R764, R766, R767, R768; R767 sharpened: dim span = 1 + L + Q exactly, so C1519 <=> C1516b at t = 2 (auditor lemma B2); R765 maxima not converged, "below 0.2 rho D" false (0.3021 at n = 6, k = 4, D = 2) | exact or structured maximizers for R765; R766 rows beyond matching k = 32; whether later sections (597 onward) use ">=" where "=" now helps |
| 26c-42-r145 | MILESTONE_B_FILTERS_CLAUDE.md Sections 584 to 590 (R756 to R762: Rado test and slack of C1516, multi-count functions on matchings, star plus matching, spectral bound for sparse quadratics, level-2 data, withdrawn Markov lemma) | done (579, 587.2, R761 (i), 590.2 not audited) | 2026-12-11 | 10e0184 | no gap found in R756 to R759, R760 (i); wrong number 0.3684 in R760 (ii) corrected (true maximum 1/2); R761 hill-climbing entries at D = 4, 5 replaced by 3.375, 3.5625; C1517 gap repaired for M <= n/(8k) by auditor lemma J (any function of m edges: tail <= 32 m^2 (k/n)^3/(1 - 2mk/n)); 590.1 annotated as withdrawn (F385) | lemma J by a human (short); C1517 for M > n/(8k); r1717_adv.c and r1721_l12cubic.c unread; Section 579 |
| 26c-42-r147 | MILESTONE_B_FILTERS_CLAUDE.md Sections 597 to 602 (R769 to R774: dichotomy test, capacity lemma, image-intersection lemma, arc graph, modified witnesses at d <= 4 and d = 5) | done (author programs r1730 to r1733 not read; d = 5 row of R774 not reproduced, arguments unrecorded) | 2026-12-11 | 10e0184 | no gap found; all exhaustive counts reproduced independently; explicit C1519b violators (C1); cyclic d = 6 forms exist by direct sum and satisfy C1521 on 1.37 x 10^6 tested forms (C3); "two modifications more often at d = 5" is an artifact | proof of "cyclic implies singular" (Sections 615, 623, 633, 634); is there a form needing 3 modified witnesses (direct sums of two cyclic blocks at d = 6, 7 are the natural candidates) |
| 26c-42-r147b | MILESTONE_B_FILTERS_CLAUDE.md Sections 603 to 607 (R775 to R779: structure of cyclic forms, repairing shifts, global rules, witness method at t = 3, C1522 data) | done for the exhaustive rows and the lemma (rule G prime, rule C column, all hill-climbing rows, R779 not rerun) | 2026-12-11 | 10e0184 | no gap found in R775 to R778; rule D proved (D1); "shortest cycles of length 3 or 4 only" fails from d = 5 (C_L has girth L at d = L) (D3); C1522b answered: NO, the number of modified witnesses needed is at least corank N, which is 3 for C_3 + C_3 + C_3 at d = 9 (D4) | Section 608 (R780) next; whether target 0 at SOME rank-2 fibre of a shortest cycle always repairs when corank N = 1 (target 0 at some such fibre repairs every single-repair form in 0.9 x 10^6 cyclic forms at d = 5, 6); compare D4 with R810, R824 when those are audited |
| 26c-42-r152 | MILESTONE_B_FILTERS_CLAUDE.md Sections 643 to 649 (R815 level-2 selection, R816 level-2 rows, R817 depth-3 data, R818 induction step, R819 (N_k) and pairs, R820 C1535 and induction, R821 L-cycles and beta repair) | done (planted families and author programs not rerun; steps k >= 3 by hand only; R821 (e) conditional on C1536) | 2026-12-11 | 10e0184 | gap repaired in R820 (c): circular use of T(k) inside Z(k), auditor lemma P1; R820 (a) false as stated for all pendants (u, u + c), true for S; beta defects of R819 (i), R820 (a) found independently = F392, author repair R821 confirmed for every L; R815, R818, R819 (ii), R820 (b): no gap found | Section 650 next; a tree of depth 3 with beta free (d = 7) for an independent machine check of the steps k >= 3; P1 second reading |
| 26c-42-r153 | MILESTONE_B_FILTERS_CLAUDE.md Sections 650 to 655 (R822 C1536 depth-1 formula for L-cycles, R823 spanning data, R824 corank = nu = tau data, R825 reduction to disjointness, R826 disjointness for L <= 8, R827 uniform row step) | done (author programs and planted, hill-climbing, direct-sum rows not rerun; R827 (c) not reproduced; depth >= 2 on cycles of length >= 4 not in the samples) | 2026-12-11 | 10e0184 | no gap found; seven missing or superfluous lines recorded (T1 to T7); d = 4 rows reproduced; d = 5, 6 random samples with pendants on 4- and 5-cycles | R827 (c) with consistent() of run 151; a planted family with depth 2 on a 4-cycle; R809 (e) is the only computer-assisted step of the disjointness theorem |
| 26c-42-r153b | MILESTONE_B_FILTERS_CLAUDE.md Sections 657 to 659 (R829 chord lemma, R830 window lemma, R831 independence of all cycles and the left-kernel theorem) | done (656 = R828 NOT audited, superseded; R827 (c) not reproduced; author programs not read) | 2026-12-11 | 10e0184 | no gap found; tables 658.2, 658.3 (m <= 8), 659.3 reproduced; case 3 of 659.2 is empty for m >= 5, not "the same solution" (U3); rotation needs a globally minimal window (U2) | a search for forms with long cycles (L >= 9, d >= 9) as an end-to-end test of independence; R809 (e) and m <= 4 remain computer-assisted |
| 26c-42-r154 | MILESTONE_B_FILTERS_CLAUDE.md Sections 660 to 662 (R832 repair criterion, R833 cycle-local right kernel, R834 C1541 data and F393) | done (author programs not read; hill-climbing and 3 + 4, 4 + 4 samples not rerun; write-up Section 34 not read) | 2026-12-11 | 692aa30 | R832: no gap found; R833: gap repaired in (b), false identification of the local matrix in (a) annotated (rank drops under restriction for 3-cycles; counterexample d = 4), (c) no gap; R834 reproduced at d = 4 and part (ii) proved (V2, V4) | whether R835 (663) or the write-up Section 34 use the kernel vector of the restricted form instead of z_C; why A never has size 2 |
| 26c-42-r154b | MILESTONE_B_FILTERS_CLAUDE.md Sections 663 to 665 (R835 predecessor rule: C1521, C1523 at t = 2; R836 C1500 at t = 2 and t = 3 data; R837 C1543 at d <= 4) | done (cycle statistics at t = 3 and d = 5 rows NOT reproduced; author programs not read; R773, R755 not re-audited) | 2026-12-11 | c514aed | no gap found in R835, R836 (a); R837 and singular counts reproduced at d <= 4; shorter end of the 3-cycle case (W1), wording (W2) | nu, tau, overlaps and the predecessor rule at t = 3 (R836 (c)); R755 and R773 as the last links of C1500 at t = 2 |
| 26c-42-r157 | MILESTONE_B_FILTERS_CLAUDE.md Sections 656 (R828 corank-two dependencies and certificates) and 579 (R751 adversarial search for C1500, C1496) | done (computations; r1711_dom5.c not read; corank three only partially; F1 to F5 starts not used) | 2026-12-11 | 6aaf4d0 | data reproduced; registry sentence "3 dependencies need L - 1 groups" false (exactly one, the total sum; exact minimum profiles in Z3); "all pairs" is not all corank-two classes for L >= 8 (Z1), harmless by R813; auditor extension: corank two excluded exhaustively at L = 9, 10; R751: exhaustive per t at d <= 4, no violation in an independent per-t search at d = 5, 6, 7 | hand proof for the total-sum dependency from its uniform certificate; corank three in full at L = 9, 10 |
| 26c-42-r158 | MILESTONE_B_FILTERS_CLAUDE.md Sections 583, 601, 664.1: second pass on R755 (i), the proof part of R773, R836 (a), as the last links of C1500 at t = 2 | done (data of R755 (iii), R773 not rerun; chain R806 to R835 not re-read) | 2026-12-11 | 1ec77a5 | no gap found; end-to-end certificate test (independent functions of degree <= 2 built form by form): all 512 forms at d = 3, about 70000 forms at d = 4 to 7, direct sums up to d = 9, no failure | certificate test on forms with many cycles at d = 6, 7 (search), since seeded families have at most two cycles |
| 1-p2 | BASIC_IDENTITIES.md, pass 2 (new angle: exhaustive small cases, annihilator route to sigma >= 2) | done | 2026-12-11 | blob ae942ffd9a (HEAD 1ec77a5) | no gap found; A1 exhaustive at n = 5; gamma_2(A) of rank 8, 10, 12 is not a single product inside the support, without divided powers (multiplication by it is injective on Lambda^2) | hand proof of that injectivity; same test with V larger than the support; rest of R011 has no proof |
| 2-p2 | DIVIDED_POWER_BOUND.md, pass 2 (new angle: exhaustive n <= 4, second proof of Lemma 3, classical divided powers) | done | 2026-12-11 | blob 268e080941 (HEAD eba7a1e) | no gap found; Lemma 2 and the two facts of a shorter proof of Lemma 3 exhaustive at n = 4; gamma_j = classical divided power mod 2 on Lambda^{even,+} (integer lift test) | uses of R010 with a basis change must stay on elements without linear part |
| 3-p2 | FPT_STEP1_CLUSTERING.md, pass 2 (new angle: adversarial instances with close L-values and dependent factors, interface with step 3 and fpt_theorem.tex) | done | 2026-12-11 | blob 42e9b051f5 (HEAD eba7a1e) | no gap found; Proposition 1 holds on instances where one center serves 16 L-values (n <= 44, t <= 3, three orders); interface (centers with repetitions, M, rho = 12t) consistent | t >= 4 not run; no end-to-end run of steps 1 to 5 |
| 4-p2 | FPT_STEP3_GAUGE.md, pass 2 (new angle: G4 rederived from the statement, independent brute force to n = 6) | done | 2026-12-11 | blob 647dc7bf93 (HEAD eba7a1e) | no gap found; sharpening G4' (y . J(l) = 0 already forces l_j(y) = 0 for y in S_j) proved by the same argument and confirmed on all minimizers | minimal totals <= 6 only; is G4' useful in step 4 or 5 |
| 26c-42-r156 | MILESTONE_B_FILTERS_CLAUDE.md Sections 620, 621, 630 (R792 vertex blocks and sparse data, R793 dense data, R802 Krawtchouk formula and symmetric data) | done (random, hill-climbing, n = 7 Walsh rows, n = 8 sparse row, T3 column NOT rerun; r1752_vblocks.py, r1753_dense.py not read) | 2026-12-11 | 53152f3 | no gap found in R802 (i) (so R811 step (3) is no longer conditional); Table 630.2 reproduced in every cell; reading corrected (Y2): symmetric functions on a star have ratio independent of n, maximum 21/32 at m = 7, D = 2, and about 0.56 for square waves at every D = 2^j; no violation of C1518d | non-symmetric search for abs(W2) <= D^2 on one star (m <= 12, D = 2, 3); unaudited data rows |
| 26c-42-r155 | MILESTONE_B_FILTERS_CLAUDE.md Sections 666 to 673 (R838 k-row lemma, R839 pushforward form, R840 double counting, R841 linear test, R842 quadratic test, R843 and R844 F396, R845 off-support lemma) | done (proofs read in the registry rows; author programs not read; d = 5, 6 samples, corank-2 lines, F395 and corank-4 repairs NOT rerun) | 2026-12-11 | 629b177 | R838 to R842, R845 (i): no gap found; R845 (ii) second half and (iii): false as general lemmas (corank can rise to 2; counterexample diag(0,1,1)), corrected statement X2, harmless for F396; R839 (i) needs x != 0; auditor X1: degree-2 test is exact at t <= 3 (C1545 = C1546); F396 form confirmed independently; all d <= 4 numbers reproduced | later uses of R845 (iii); d = 5 sample counts; F395; supp(v) inside S when s = 0 |
| 26c-42-r151b | MILESTONE_B_FILTERS_CLAUDE.md Sections 639 to 642 (R811 C1518d for symmetric functions, R812 cycle pairs by linear algebra, R813 independence for L <= 8, R814 pair (4,5)) | done (R811 step (3) conditional on R802 (i), not audited; r1773_single.py, r1774_share_fast.py not read) | 2026-12-11 | 10e0184 | no gap found; R812 to R814 reproduced by an independent program (solver validated against all 512 forms of dimension 3); L = 8, r = 4 added; (5,5) completed: 208 patterns, 2304160 configurations, none consistent; R811: n >= 6 against "starts at n = 5" (N1); missing line for r <= m - 1 supplied (N4) | Section 643 next; R811 once 620, 621, 630 are audited |
| 26c-42-r205 | MILESTONE_B_FILTERS_CLAUDE.md Sections 493, 494, 496, 497, 498, 501, 502 (R669, R670, R672 to R674, R677, R678, F347 to F350; first audit) | done (hand lemmas rederived; author tables 493.2, 496.1 K counts, 497.3, 498.2, 502.3 NOT rerun) | 2026-12-13 | blob 03ef863886, HEAD 3a816c9 | run 205: no gap found (lemma 496.2, greedy witness lemma, formula 497.2, R678, F350); MINOR G1 (data: min chat at N = 4 is at most 0.4456, not 0.618), G2 (wording); remark: R678 holds in the sharper form exp(-q^3 im/14) | whether 0.4208 q-limit is the infimum of chat over all N (not needed: C1480 superseded by R679) |
| 26c-42-r206 | MILESTONE_B_FILTERS_CLAUDE.md 523.3 (R699 (iii)), Section 524 (R700), F355 data of 529.1 (first audit) | done (523.3 by hand; 524 by an independent exact program with exhaustive families; F355 by rerunning r1664_slice.py, r1664_slicefit.py and a hand example) | 2026-12-13 | blob 6614729e78, HEAD 44ba48e | run 206: no gap found; MINOR A1 (523.3: the pair pieces left on V are unsymmetrized; with the reading 'sums of REAL(S(B, B2))' the reduction is false, example e(x_0/16); coset step automatic), A2 (524: family (B) as scripted has degree <= 4 only at N = 4 and is not the pair family of R702; the 120 excluded members are all in (S)) | nothing depends on these; the cited partition-rank bounds (Milicevic; Moshkovitz-Zhu) were not opened |
| 26c-42-r207 | MILESTONE_B_FILTERS_CLAUDE.md 534.2 / 535.3 coordinate rules (R710 (v), R711 (iii), C1497), 537.3 (R713 (iv)), 538 at d = 4, 5 (R714), 540 (R715), 548 R723 (iii), 549 F363 at N = 5, 6 (first audit) | done (independent exhaustive C program; brute-force python recount of the counterexamples; r1674_fq.py and r1683_sep.py rerun, the latter to N = 6) | 2026-12-13 | blob e0a6ae2449, HEAD b90872f | run 207: C1497 FALSE at d = 4 (example A = (59, 47, 31, 1), |Z| = 65, |Z_t| <= 21); R714, R713 (iv), R715, R723 (iii) no gap found; MINOR: F5 d = 2 has 25 forms; new data: F4 d = 3 exhaustive OK, F5 d = 3 violated (1225 > 729) | F363 N = 7, F358 counts, 533.3 searches, hill-climbing 183 not audited; basis-free C1497 at d >= 5 untested |
| 26c-42-r207b | MILESTONE_B_FILTERS_CLAUDE.md Section 560.2 (R733 table; first audit) | done (independent exact code, explicit candidates and a steepest-ascent search) | 2026-12-13 | blob a82d3cd304, HEAD 40d97016 | run 207: MINOR in data: best advantages at D = 2, 3 are not maxima (MAJ3 gives 1.5 rho at n = 6, 7; a cubic gives 1.5234 rho at n = 6) | exact maximum at D = 2, n = 6 is unknown (2^120 quadratics); nothing depends on it |
| 26c-42-r208 | MILESTONE_B_FILTERS_CLAUDE.md 573.1 (symmetric column), 576.2 (rows MAJ3 matching, square wave, law), 580 (equality case and gap of N_1; first audit / auditor lemmas) | done (exact rationals; independent C program, exhaustive at d = 3, 4, planted and random forms at d = 5, 6) | 2026-12-13 | blob d48064a763, HEAD 312f0c09 | run 208: no gap found; both table parts reproduced; MINOR: law entry at u = 2 is 0.0010; lemmas N1EQ, N1GAP added as an auditor note after Section 580 | does the gap extend to t = 2 (which values of N_2 below the binomial sum occur)? random and hill-climbed rows of 576.2 |
| 26c-42-r208b | MILESTONE_B_FILTERS_CLAUDE.md Section 594.1 (R766), matching rows (independent test) | done (float scan for the maximizer, exact integers there, Parseval tail bound) | 2026-12-13 | blob bdd736e4ac, HEAD 35df2295 | run 208: no gap found; values confirmed, abs(full/first - 1) <= 6.8e-11 for k = 32, 251, 501; MINOR last digit at D = 32 | star rows; a family where the second order does not vanish by symmetry would be a more informative test |
| 26c-42-r209 | MILESTONE_B_FILTERS_CLAUDE.md Section 622.1 (R794), column 'trees sharing nodes' (first audit), with a new planted test of 623 to 626 | done (3-cycles only; d = 4 exhaustive and 6 million planted d = 6 forms) | 2026-12-13 | blob ad79bb6884, HEAD b9e2156 | run 209: no gap found; 0 shared nodes in 3360 + 42,287 pairs; proved: selected trees of node-disjoint cycles are disjoint (Lemma A, uses R809 (a), R825), level-1 pendant sets of 3-cycles are disjoint (Lemma B); MINOR wording in 623.1 (c) (two arcs from C never occur, needed and unstated) | 4- and 5-cycle trees in the sharing test; a proof for unselected nodes at level >= 2; a second planted shape (two cycles joined by pendants) |
| 26c-42-r209b | MILESTONE_B_FILTERS_CLAUDE.md Sections 646 to 649 (R818 to R821), machine check of the steps k = 2, 3 with beta free (follow-up of row 26c-42-r152) | done (planted d = 7 chain family, 4 million forms, all 3-cycles of each form; negative control) | 2026-12-13 | blob 155c230644, HEAD b16affa | run 209: no gap found; F(k), Z = L = T, (I_k), (N_k), P1, left kernel: 0 failures at k <= 3 | k >= 4 (d = 8); depth >= 2 on cycles of length >= 4; a planted family whose tree nodes are not basis vectors |
| 26c-42-r210 | MILESTONE_B_FILTERS_CLAUDE.md Sections 666 to 672 at d = 5 (R838 k = 1, X1, 670.3 item 2, C1545, C1547; first test independent of the author's hill-climbing seeds) | done (random normal forms, six densities, 6 million forms; three forms rechecked by a second program) | 2026-12-13 | blob ba8b0172a4, HEAD 4783850 | run 210: R838 and X1: 0 violations; 670.3 item 2 false at d = 5 (E51); 115 new F396-type forms, all with s = 0; C1547: corank 1, 2, 3 all repaired with corank or (corank 1 only) corank + 1 modifications | corank >= 4; common structure of the 115 forms (is abs(S) = 2 abs(P) forced?); t = 4; a proof of C1547 at corank 1 from R845 |
| 26c-42-r151 | MILESTONE_B_FILTERS_CLAUDE.md Sections 636 to 638 (R808 sandwich bounds, R809 neighbour lemmas and disjoint 3-cycles, R810 direct sums, F390) | done (d = 5, 6 data rows not rerun; R808 (ii), (iv) checked as implications) | 2026-12-11 | 10e0184 | no gap found; d <= 4 rows reproduced with unbounded cycle search (nu = tau = corank, no shared node, also d = 1, 2); direct-sum lemma on 162 sums and F390; out-neighbour data of R809 (b) is dominated by the origin (M1) | nothing specific; R809 (d), (e) are computer-assisted (now also by R812 without exhaustive data) |
| 26c-42-r150b | MILESTONE_B_FILTERS_CLAUDE.md Sections 632 to 635 (R804 4-cycle data, R805 4-cycle row-sum lemma, R806 row sums for independent cycles, R807 span closure and independence for L <= 5) | done (d = 5, 6 author rows not rerun; "all shortest", "one length per form" at d = 5, 6 not checked) | 2026-12-11 | 10e0184 | gap repaired in R806 (iii): the three vectors of the proof are only two for abs(I) = L - 1 (K1), rank L - 1 shown directly; R805, R807: no gap found; d = 4 cycle census reproduced with no length bound (K2) | Section 636 next; independence for L >= 6 is open (author); uses of R806 with L >= 6 later in the file must carry the independence hypothesis |
| 26c-42-r150 | MILESTONE_B_FILTERS_CLAUDE.md Sections 626 to 629 and 631 (R798 exact depth-1 formula, R799 level 2, R800 (i), R801 inheritance refuted, R803 direct-sum lemma) | done (630 = R802 NOT audited; R800 (ii), (iii), R801 (iii) to (v) not rerun; author d = 5, 6 rows replaced by independent samples) | 2026-12-11 | 10e0184 | no gap found; two missing lines supplied (H1: w in span(C) in R798 (iii); H2: consequence of R798); d = 4 data of R801, R803 reproduced for all four coordinates; 152 native level-2 nodes at d = 6 all selected, closure at depth 2 | Section 632 next (R804); 630 with 620, 621; a proof that level-2 nodes are selected / the tree closes is missing (author says so) |
| 26c-42-r149b | MILESTONE_B_FILTERS_CLAUDE.md Sections 622 to 625 (R794 data; R795 3-cycle row-sum lemma, R796 pendant lemma, R797 walk lemma) | done (620, 621 NOT audited; d = 5, 6 author rows replaced by independent samples; "trees sharing nodes" of 622.1 not checked) | 2026-12-11 | 10e0184 | no gap found in the three proofs (case table of R797 (b) rederived); d = 4 rows reproduced; false data sentence of R795 ("partner unselected") annotated (G2); 0 omitted in R795 (b) (G1, harmless) | Section 626 next (R798: check the four "rank >= 3" points and step (iii)); 620, 621 still open |
| 26c-42-r149 | MILESTONE_B_FILTERS_CLAUDE.md Sections 615 to 619 (R787 to R791: cycle row sums, pendant description of the left kernel, pendant rule, C1525e as a predicate, pendant trees) | done (d = 5 hill-climbing rows and d = 6 lift rows replaced by independent random samples; author programs not read) | 2026-12-11 | 10e0184 | no gap found; all d = 4 numbers reproduced; R788 (i), R789 (i) proved (F1); bijection between rejected pendants and pendants with B(u, succ) = 0, u + succ in R_2 proved (F2); native singular d = 6 forms by random sparse sampling, 37 depth-2 trees, tree rule holds (F3) | Section 620 next; tree depth >= 3 never seen in random samples (compare the planted trees of R823); F2 leaves open why the image pendant is selected (compare R798); 616.1 count "6720 each" unchecked |
| 26c-42-r148 | MILESTONE_B_FILTERS_CLAUDE.md Sections 608 to 614 (R780 to R786: per-clique second order, correction F385 and sweep, kernel-indicator symmetry, two-repair forms at d = 4, mod-3 target rule, pairing lemma) | done (610.2 and the d = 5 hill-climbing rows not rerun; author programs not read) | 2026-12-11 | 10e0184 | no gap found in the proofs (R783 (i), R786 (i)); all exhaustive numbers reproduced; mod-3 rule C1523b, "ZZ never repairs" and the type map of R786 (iii) are false at d = 6 (C_3 + C_3: repairs are exactly Z/Z, Z/Pc, Pc/Pc) (E3, with a direct-sum lemma); E2: the three type vectors of a fibre sum to zero (proved) | Section 615 next; compare E3 with R810 (direct-sum lemma, Section 638) and with the proof of C1523 in R835 (Section 663: "predecessor" must be the cycle predecessor); a two-repair form at d = 6 of neither shape (4-cycles, overlapping cycles) was not found |
| 26c-42 | MILESTONE_B_FILTERS_CLAUDE.md (Sections 493, 494, 496 to 498, 501, 502 done in row 26c-42-r205) (523.3, 524, 529 F355 data done in row 26c-42-r206) 532.4, 579 and 620, 621 (R792, R793) 630 (R802) and anything from 643 (639 to 642 done in row 26c-42-r151b, R811 conditional on 630; 636 to 638 done in row 26c-42-r151; 632 to 635 done in row 26c-42-r150b; 626 to 629, 631 done in row 26c-42-r150; 622 to 625 done in row 26c-42-r149b; 615 to 619 done in row 26c-42-r149; 608 to 614 done in row 26c-42-r148; 603 to 607 done in row 26c-42-r147b; 597 to 602 done in row 26c-42-r147; 591 to 596 done in row 26c-42-r146; 584 to 590 done in row 26c-42-r145; 574 to 578, 580 to 583 done in row 26c-42-r144; 566 to 573 done in row 26c-42-r143; 558 to 565 done in row 26c-42-r142; 551 to 557 done in row 26c-42-r141; 549 F363 data done for N = 5, 6 in row 26c-42-r207, N = 7 not audited; 543 to 548 done in rows 26c-42-r140, 26c-42-r140b; 530, 531, 534 to 542 done in rows 26c-42-r139, 26c-42-r139b, and R711 (iii), R713 (iv), R714 d >= 4, R715 in row 26c-42-r207 (F358 counts, 533.3 searches still not audited); 527, 528, 529.1, 532, 533 done in rows 26c-42-r138, 26c-42-r138b; 522, 523.2, 525, 526 done in rows 26c-42-r137, 26c-42-r137b; 515 to 521 in rows 26c-42-r136, 26c-42-r136b; 507 to 514 done in rows 26c-42-r135, 26c-42-r135b); 503 to 506 done in rows 26c-50, 26c-42-r134; Sections 487, 488, 495, 499, 500 done in rows 26c-42-r133, 26c-47c, 26c-49; Sections 489 to 492 done in rows 26c-47b, 26c-48; (470 to 486 done in rows 26c-42-r131, 26c-42-r131b, R647 to R653, F336 to F338, to be read with SGEN_MULTIPARTITE_CLAUDE.md; Sections 440 to 469 done in rows 26c-42-r130, 26c-42-r130b, 26c-42-r129, 26c-42-r126, 26c-42-r126b, 26c-42-r127, 26c-42-r127b, 26c-42-r128, 26c-42-r128b; rows 26c-42r to 26c-42zzzzzzzzzzzzzzzzzzzzzzz and 26c-42zzzzzzzzzzzzzzzzzzzzzzzz cover 123 to 439, with 281 (ii) not rederived; Section 399 (R577 summary) to be read with row 26c-43) and later entries of STATUS_ROUTE_B_CLAUDE.md, JOINT_MILESTONE_B.md | no | | | | |
| 26c-43a | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 1 to 6 | done | 2026-12-08 | efdde45 | Sections 2, 3.1 to 3.4, 4: no gap found (VDC2 hypothesis interval corrected); 3.5 QUAD-THM threshold: gap repaired by restating (run 116 correction was not applied in the write-up; exponent 127.4 not 126; corrected about 103); Section 5 'C1415 implies cubic C1373': OPEN GAP as stated (R(t) must be O(log t) / <= t/250) | test the heuristic example sum x_i Q_i(y) for C1415; R501, R506 only cited |
| 26c-43 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 10 to 12 ONLY (Sections 1 to 6 done in row 26c-43a, Sections 7 to 9 done in row 26c-43b, run 160; leads for 10 to 12: 10.4 quotes C1436, false as stated by the note of run 122 after 417; 11.4 says C1441 implies the cubic case of C1373, see the notes of runs 123, 124 after 425.4 and 426.4 on the planted half; 12.3 needs the hypothesis ad in S of the note of run 125 after 433.2) (R570, 138 lines; self-contained write-up of the degree-2 and degree-3 planted chain; only its corollary 4.7 was checked, in run 119; the file has grown: Sections 7 to 9 added in rounds 1532 to 1544; Section 9 repeats the reduction to C1429 and needs the note of run 121 on 408.2 / 408.3) | done | 2026-12-11 | blob c0dbbdf975 before the auditor notes (HEAD 12764f4) | 10.4 'each form gives the cubic case of C1373': OPEN GAP as stated (new: the inheritance forms are null statements; middle regime R < r3(P) <= R + 2 C(k,2) uncovered); 11.4 'C1441 implies the cubic case': OPEN GAP as stated (runs 123, 124, not carried); rest of 10 to 12: no gap found, MINOR annotations (unamended PIVOT-BIAS, repaired rank-weight corollary, C1436', 'live' = 'ad in S', code-cubic rate) | Sections 13 to 35 of the write-up as a file (new row 26c-43c); prove or refute unamended PIVOT-BIAS with pivot-pivot quadratic terms; registry rows R597, R607 |
| 26c-43c | WRITEUP_LOWDEG_PLANTED_CLAUDE.md, all sections now have one pass (Section 13 done in row 26c-43c-r219; Section 14 in 26c-43c-r218b; Section 15 in 26c-43c-r218; Section 16 in 26c-43c-r217b; Sections 17, 18 in 26c-43c-r217; Section 19 done in row 26c-43c-r216b; Section 20 done in row 26c-43c-r216; Section 21 done in row 26c-43c-r215b; Section 22 done in row 26c-43c-r215; Section 23 done in row 26c-43c-r214b; Section 24 done in row 26c-43c-r214; Sections 25, 26 done in row 26c-43c-r213; Section 27 done in row 26c-43c-r212b; Sections 28, 29 done in row 26c-43c-r212; Section 30 done in row 26c-43c-r211c; Section 31 done in row 26c-43c-r211b; Sections 32, 33 done in row 26c-43c-r211; Sections 34, 35 done in row 26c-43c-r210) (originally 13 to 35; lines 333 onward; summaries of rounds 1574 to 1803, whose sources are audited in rows 26c-42-*; check that the auditor corrections of those runs are carried, and whether any section repeats 'the inheritance core gives the cubic case of C1373') | done (closed by run 219) | 2026-12-14 | see the sub-rows | see the sub-rows 26c-43c-r210 to r219 | re-audit only sections modified by the author after the sub-row hashes; new sections after 35 |
| 26c-43c-r210 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 34 and 35 ONLY (theorem 34.1 = R831, 35.1 = R835, 35.2 = R836, t = 3 summary) | done (read completely against R806, R842 to R844, milestone 666 to 672 and the verdicts of runs 153 to 155; milestone 653 to 665 not reread) | 2026-12-13 | blob 2719f7484e, HEAD f6a522a | run 210: no gap found; four annotations (MINOR: 'only in C' must include 0; 35.3 and 35.5 'exactly corank' is sample-specific); new test of 34.1 (i), (ii), (iv), 35.1, 35.2 on 8.4 million random and 2.28 million planted forms at d = 4, 5, 6: no violation | Sections 13 to 33 (row 26c-43c stays open); pendant-tree basis on the planted L >= 4 family; d = 7 |
| 26c-43c-r211 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 32 and 33 ONLY (32.1 to 32.5 = R805 to R813 summaries; 33.3 = pendant-tree theorem R818 to R822) | done (read completely against registry rows R810, R811 and the verdicts of runs 150 to 153, 156, 209; milestone 632 to 652 not reread; 33.4 (4) to (6) not rederived; data rows not rerun) | 2026-12-13 | blob 4511ffb90a, HEAD 38645db | run 211: no gap found; six annotations, three MINOR (Z = L = T needs k >= 2; 'point' = nonzero point of R_2; hypotheses of R811 dropped in 32.5); new test of 33.3 written from the write-up text alone: 1,725,126 cycles, 0 failures, first machine check at depth 2, 3 on 4-cycles, depth 2 on 5-cycles, depth 4 on 3-cycles; 32.4 confirmed on 14,900 direct sums | Sections 13 to 31 (31 next, backwards); tree test at d = 9, 10 for L = 6, 7, 8 with depth >= 2; L = 8 untested |
| 26c-43c-r211b | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 31 ONLY (R794 to R803 summaries: 3-cycle table, row-sum lemma, pendants and walk, depth-1 formula, level 2, inheritance, Krawtchouk formula) | done (read completely against registry rows R798, R799, R801 and the verdicts of runs 149, 150, 156; milestone 622 to 631 not reread; data of R794, R800, R801 (iii) to (v), ratios of 31.6 not rerun) | 2026-12-13 | blob b12f98ec76, HEAD 0f71e5e | run 211: no gap found; four annotations (two arcs not excluded by the determinant argument, harmless; 'N = 0 in all data' of 31.4 is sample-specific: depth 3, 4 exist); 31.3, 31.4 statements tested on 787907 pendants and 57871 nodes of level >= 2, R803 on 2712 forms, c2 formula against brute force: no exception | Sections 13 to 30 (30 next, backwards) |
| 26c-43c-r211c | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 30 ONLY (R784 to R793 summaries: pairing lemma, 3-cycle lemma, pendant trees as data, sparse and dense second order) | done (read completely against the verdicts of runs 148, 149, 156; milestone 608 to 621 not reread; data of R784, R785, R791 to R793 not rerun) | 2026-12-13 | blob f44f069ad3, HEAD 99438cb | run 211: no gap found; pairing lemma rederived and tested (58,403 cases); three annotations: MINOR wording 'cyclic group'; E3 (run 148) and Y2 (run 156) not carried by the write-up; d = 4 cycle census recomputed exhaustively (58,800 cycles, 20,160 3-cycles with pendants); no depth-2 tree at d = 5 in 6.5 million planted cycles | Sections 13 to 29 (29 next, backwards) |
| 26c-43c-r212 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 28 and 29 ONLY (R764 to R783 summaries: second order, extremal families, rank dominance at t = 2, witness repairs, F385 correction) | done (read completely against registry rows R755, R764 to R767, R770 to R776, R778 to R783 and notes B3, D1 to D4, E3; milestone 592 to 611 not reread; R765, R766, hill-climbing rows at d = 5, 6, R782 checks not rerun) | 2026-12-13 | blob 469d877df3, HEAD acb5973 | run 212: no gap found in the quoted proofs (all rederived by hand); carried ERRORs in four summary sentences, not carried by the write-up until now (28.1 'below 0.2 rho D'; 29.1 girth 3 or 4, two kernel indicators never repair, at most two modified witnesses), annotated; all exhaustive d = 3, 4 numbers at t = 2 and t = 3 recomputed by a new program; new remark: at t = 3, d = 4 girth reaches 7 and two kernel indicators repair 47040 of 87360 two-repair forms | Sections 13 to 27 (start at 27, backwards); a hand proof of 'target 0 at some rank-2 fibre of a shortest cycle repairs when corank is 1' is implied by the pairing lemma and z_C (35.1) only for L >= 4: check L = 3 |
| 26c-43c-r212b | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 27 ONLY (R754 to R763 summaries: polynomial-method criterion, Rado tests, vertex blocks of multi-count functions, sparse quadratics, second order by V. Markov) | done (read completely against registry rows R754 to R763 and notes A1, A5; milestone 582 to 591 not reread; lemmas of R758 to R760 and lemma J not rederived; hill-climbing rows not rerun) | 2026-12-13 | blob 8f1554eb66, HEAD 126950d5 | run 212: no gap found in what still stands; 27.3 V. Markov sentence is the known withdrawn ERROR (F385), annotated in place, F376 omitted by the correction paragraph; NEW exhaustive data: signed W_2 = 5/2 > 2 at D = 2 (5 variables), abs(W_1) <= D holds for m <= 6 (D <= 2) and m <= 5 (D = 3); MINOR in 27.1 (1/7 sample at d = 4, t = 3, closed by R778) | Sections 13 to 26 (start at 26, backwards); is abs(W_1(A)) <= D true for F2-degree D (max 7/4 at D = 3, m = 5)? m = 6, D = 3 needs 2^42 functions: use symmetric or hill-climbed f; a human should read lemma J |
| 26c-43c-r213 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 25 and 26 ONLY (R735 to R753 summaries: degree-aware single step, level structure, vertex Moebius decomposition, rank dominance at t = 1 and t = d - 1) | done (read completely against registry rows R738 to R753 and the verdicts of runs 142 to 144, 157, 208; milestone 566 to 581 and FIXED_DEGREE_PLANTED_CLAUDE.md not reread; hill-climbing data and large-n square-wave values not rerun; CHLT paper not opened, only its quotation in arXiv 2107.10797) | 2026-12-14 | blob 99ccc32901, HEAD e200c08 | run 213: no gap found in proved statements; ERROR as written in 25.2 (square wave has degree <= D only for D a power of 2; D = 3 has degree m; no consequence); carried ERRORs of 25.3, 25.4 annotated; auditor lemma 21/8 confirmed exhaustively at N = 7 (brute force) and N = 8 (coset count), which closes the open item of run 143; new: L_(1,1) <= 3/2 for every quadratic; closed forms of 26.3 tested exactly by new code; Conjecture 6, 7 numbering is that of arXiv 2107.10797 | Sections 13 to 24 (start at 24, backwards); open the CHLT paper itself (theorem number of 4d); a human should read the two-line graph argument for 21/8 |
| 26c-43c-r214 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 24 ONLY (R725 to R733 summaries: fixed-degree theorem, limits of the induction, a^D loss, single-step routes); includes the FIRST AUDIT of R730 (milestone 557) | done (read completely against registry rows R686, R687, R725 to R733, milestone 555 and 557 and the verdicts of runs 140 to 142, 207; milestone 552 to 554, 556, 558 to 560 not reread; random-form rows of 557.1 only re-run with the author's script; Tao-Ziegler Theorem 1.20 not opened) | 2026-12-14 | blob d0ed751474, HEAD 7f1a043 | run 214: no gap found; three MINOR (audit column out of date for R725, R730, R731 to R733; 'intrinsically constant-degree'; p = 1/2 not stated for R732); R730: all DIAG / BLOCK exponents and both recursion tables reproduced, closed forms supplied, auditor lemma c_BLOCK <= q^D (loss q^D necessary; sufficiency unproved); R728 (i) formula and bound confirmed for all edge sets at n = 5, 6 (s_1 at p = e^(-2) is at 3-sets, not a single edge); R731, R732 reproduced by new code | Sections 13 to 23 (start at 23, backwards); a D-linear form with restricted-bias exponent below c_BLOCK; Theorem 1.20 on the published text (human) |
| 26c-43c-r214b | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 23 ONLY (R716 to R723 summaries: rank dominance, symmetric quartic, conditional degree-4 theorem) | done (read completely against registry rows R716 to R723 and the verdicts of runs 139, 140, 141, 207; milestone 541 to 549 not reread; C1502 counterexamples of run 140 not recomputed) | 2026-12-14 | blob 2a5461545e, HEAD 3145989 | run 214: no gap found in the proved statements (Abel step and t = 1 lemma rederived; J4 ten-term decomposition and Lucas tested; dominance, independence of rank-one fibres on all 512 forms at d = 3 and 6000 random or sparse forms at d = 4 to 7); carried ERROR annotated: 23.1 and 23.4 (b) rely on C1502, refuted by run 140; audit column out of date | Sections 13 to 22 (start at 22, backwards) |
| 26c-43c-r215 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 22 ONLY (R702 to R714 summaries: integrable pieces, halving map, diagonal lemma) | done (read completely against milestone Sections 532 to 539, R708, OPEN_PROBLEMS rounds 1666 to 1688 and the passes of runs 138, 139, 207; milestone 526 to 531 not reread) | 2026-12-14 | blob c2429ca313, HEAD afc29b3 | run 215: no gap found in the proved statements (Jensen step and the normal-form reduction rederived from scratch and tested step by step; chain unconditional for N <= 4, all 32768 realizable forms; ratio maximum 2.1544 at l^4; no violation of C1496 on the maps B_y at N = 5, 6); carried ERROR annotated: 22.2, 22.5 and the table name the classical C1495, false by F362; three MINOR | Sections 13 to 21 (start at 21: F354 sentence in 21.5, C1493c in 21.6); R708 (iii) halving sketch has no audit |
| 26c-43c-r215b | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 21 ONLY (R695 to R704 summaries: realization, degree-3 integration, pair and linear quartic pieces) | done (read completely against milestone 523 with its auditor notes, R698, OPEN_PROBLEMS rounds 1652 to 1663 and the verdicts of runs 135 to 138, 206; milestone 520 to 522, 524 to 528 not reread; 21.1, 21.4 compared with verdicts only) | 2026-12-14 | blob 191598f327, HEAD 8ec3177 | run 215: no gap found in the proved statements; realization conditions rederived (entry depends only on the support; second condition redundant; N = 3, 4, 5); carried ERROR annotated: 21.5 presents F354 as a refutation (withdrawn after run 138); two MINOR | Sections 13 to 20 (start at 20, backwards); R697 (ii) unaudited |
| 26c-43c-r216 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 20 ONLY (R685 to R694 summaries: inheritance in every order, large-rank side in every degree, LINEAR-MOD, integer quadratics mod 4, mixed cubic phases, C1490) | done (read completely against registry rows R685 to R694 and the verdicts of runs 135, 136, 140; milestone 509 to 518 not reread; external theorems not opened; K_5 check of R694 not re-run) | 2026-12-14 | blob 99111c36b8, HEAD ae3a164 | run 216: no gap found in the proved statements (inheritance, LINEAR-MOD, both rank inequalities for T_Q, low-rank degree-2 phases and the third-derivative identity rederived and tested); no ERROR; three MINOR; status line and 20.6 out of date, annotated | Sections 13 to 19 (start at 19, backwards); abstract of arXiv 1212.3849 (p >= 2 or p > 2) needs a human look; R697 (ii) unaudited |
| 26c-43c-r216b | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 19 ONLY (R675 to R684 summaries: audit closure of C1420, C1458, cubic case of C1373) | done (read completely against registry rows R675 to R684 and the verdicts of runs 126 to 135; milestone 499 to 508, C1458_PROOF, SGEN, DET_FORM not reread; 19.1 compared with checklist rows only; external theorems not opened) | 2026-12-14 | blob 5fd1d0b0ce, HEAD 3cc5632 | run 216: no gap found in the proved statements (null and planted chains for cubics retested on K_4, K_5 with new code; kernel inequality for all 3-sets); no ERROR; two MINOR; audit column of 19.3 out of date, annotated | Sections 13 to 18 (start at 18, backwards); R697 (ii) unaudited |
| 26c-43c-r217 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 18 and 17 ONLY (R656 to R674 summaries: every p, referee pass, cubic program with C1478; audit history of the general-s theorem, explicit constants, C1480 and witness routes) | done (read completely against registry rows R656 to R674, SGEN Section 18 with its run 133 revision, and the verdicts of runs 131 to 133, 204, 205; milestone 479 to 498, SGEN 12 to 17, SPARSE_VDC not reread; 17.1, 17.2, 18.1 compared with checklist rows only; external theorems not opened; author tables not rerun) | 2026-12-14 | blob 1f7970270c, HEAD 4e21366 | run 217: no gap found in the proved statements (pencil formula, single slices on all 65535 4 x 4 matrices, (I2) at k = 2, disjoint supermultiplicativity, equivalence C1458 / C1480, greedy witness lemma rederived and tested with new code); two carried ERRORs annotated (18.2: bound is for x_1 and is exp(-Theta(s^2 log s)), not quasi-polynomial, run 133 R11; 18.3: constant 0.6 to 0.7 is a sample minimum, 0.4456 for the cyclic form, run 205 G1); 17.1, 17.2, 17.4, 18.1, 18.4 out of date, annotated | Sections 13 to 16 (start at 16, backwards); SGEN Section 12 at p < 1/2 end to end (asked by run 133, no row); R697 (ii) unaudited |
| 26c-43c-r217b | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 16 ONLY (R647 to R655 summaries: multipartite flattening, templates s = 4, 5, every s, derivative reduction of the cubic case) | done (read completely against registry rows R647 to R655 and the verdicts of runs 131, 204; milestone 469 to 478 and SGEN not reread; peeling proofs of 16.3, 16.4 and F335, F336 NOT rederived, compared with rows 26c-42-r131, 26c-47 only; author searches not rerun) | 2026-12-14 | blob 9fb7b5130d, HEAD 47c754c | run 217 (second unit): no gap found within that scope (flattening formula retested from the definition for s = 4, 5; Laplace identity and NONDEGENERACY at s = 5; supermartingale step of R653 rederived, recursion gives about 0.45 q^3); no ERROR; 16.4, 16.6 out of date, annotated | Sections 13 to 15 (start at 15, backwards); from-scratch rederivation of the s = 4 peeling (R648) |
| 26c-43c-r218 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 15 ONLY (R636 to R646 summaries: 6-clique parity for p in (0.08, 1/2], planted reduction, bootstrap for the cubic case) | done (read completely against S6_CHAIN Sections 7, 9, 10, 11, milestone 466, 467, registry rows R642 to R646 and the verdicts of runs 129, 130, 130b, 204; S6 Sections 1 to 6, 8 and milestone 459 to 465, 468 not reread; chain of 15.2 NOT rederived; author scripts not rerun) | 2026-12-14 | blob b30f525fd6, HEAD 83115f9 | run 218: no gap found within that scope (TYPE lemma exhaustive on 4096 pairs; R644 (i) to (iv) and the Jensen step on 100 forms; planted reduction for s = 4, 5, 6); no ERROR; three MINOR (five steps called four; wording; threshold 0.08 not forced by the 31 types, 1.1/31 < beta < p suffices); 15.5 out of date, annotated | Sections 13 and 14 (14 next); the S6 chain for p in (0.036, 0.08] is unchecked beyond the threshold arithmetic (moot after R657) |
| 26c-43c-r218b | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 14 ONLY (R626 to R635 summaries: BLOCK-ARANK, BIASED-ARANK, the s = 4 and s = 5 proof documents, DET-FORM and APEX-PAIR at s = 6) | done (read completely against registry rows R626 to R635, milestone 449 with the run 127 note, planted statements of S4/S5_CHAIN, verdicts of runs 127 to 128b; milestone 450 to 458 and S4, S5 documents not reread; 14.3 NOT rederived; F325 to F332 not checked) | 2026-12-14 | blob 1c9c2aa32c, HEAD 93c04c5 | run 218 (second unit): no gap found within that scope (BLOCK-ARANK formula, restricted identity, matching bound, ratio 1.0132 and F324 threshold; BIASED-ARANK identity on 36 cases; DET-FORM s = 6 on 424 coefficients); no new ERROR; one MINOR (S4 planted range |K| <= n/8); two arank conventions annotated; 14.5 out of date and carries the open gap of run 127 | Section 13 (last one; 13.3 open gap of run 127); S5 row-span argument from scratch |
| 26c-43c-r219 | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 13 ONLY (R617 to R625 summaries: closing the 4-clique chain, 5-clique flattening, restricted analytic rank) | done (read completely against registry rows R617 to R625 and the verdicts of runs 126, 127; milestone 439 to 448 not reread; FIVE-FLAT, CROSS-SUPPORT, R618 (ii) compared with verdicts only; Monte Carlo and R625 search not rerun) | 2026-12-14 | blob d26b8702f6, HEAD 15854ec | run 219: no gap found within that scope (RESTRICTED-ARANK rederived and tested exactly, null and planted; DIAGONAL-EXACT constants; BILINEAR-LIGHT column bound and MASKED-RANDOM-RANK (i) exhaustive on small sizes); no new ERROR; one MINOR (q = 2p and arank convention not stated); carried correction of run 126 (echelon step) and 13.4 out of date, annotated; open gap of run 127 in 13.3 stands for that route, superseded by R683 (conditional) | nothing specific; FIVE-FLAT by finite differences not repeated since run 126 |
| 26c-43b | WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 7 to 9 (R573 to R586 restated: COUPLING-D, SPARSE-VDC, TRI-GROUP, TRI-QUAD, conditioning tools, clique and pattern parities, witnesses, SPLIT-PIVOT, XOR-AMPLIFY, chain to C1429) | done | 2026-12-11 | blob 84ca8d1ea1 before the auditor notes (HEAD 0a9a670) | 9.2 (second clause) and 9.3: gap repaired (the run 121 gap of the source had not been carried over: chain goes through C1430, not C1429; Markov argument written out); 7, 8, 9.1: no gap found, four MINOR (directions in S' in the planted SPARSE-VDC, hypotheses of RANDOM-RANK, crossover 560, MM-WITNESS wording); phi(5), thresholds, constants recomputed | Sections 13 onward: do they still quote the chain through C1429; registry row R586 and R587 wording |
| 26c-34a | MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md (ChatGPT round 24, 93 lines; R267, R269 rest on it) | done | 2026-12-06 | 993399d | no gap found (Sections 1 to 4 rederived); MINOR wording of the column-independence hypothesis | hypotheses of Section 1 for the round-22 / 23 candidates; tightness of (1) |
| 26c-34b | MONOTONE_MATROID_LARGE_CONTRACTION_ROBUSTNESS_CHATGPT.md (ChatGPT round 19, 58 lines; no registry number) | done | 2026-12-07 | 76630ad | no gap found in Sections 1, 2 and the reductions of Section 3 (exact rank law, 1650 brute-force instances of the pruning lemma); (2), (3) conditional on Theorem 4.3 of arXiv 2512.19515, not checked against the source (page not reachable in an unattended run); two MINOR | Theorem 4.3 / Definition 4.2 against the source; round-18 note |
| 26c-34c | CLIQUE_NESTED_CUTS_CHATGPT.md (ChatGPT, 40 lines, whole file; no registry number) | done | 2026-12-14 | blob 3b26745754, HEAD a0692a7 | run 219: no gap found in Sections 1, 2 (state-to-cut and cut-to-state rederived; 400 random circuits; consistency with Markov's theorem for all functions of 3 variables); three MINOR in Section 3; the Kardeş weight-strip bound NOT checked (paper not located; it is not arXiv 2512.19515); converse conditional on Fischer's inverter | locate the Kardeş paper; compare the quoted Theorem 4.3 of arXiv 2512.19515 (side note in the audit file) with row 26c-34b |
| 26c-34d | CLIQUE_NEGATION_LIMITED_CHATGPT.md (ChatGPT, 57 lines, whole file; weighted clique-cover lemma, 8 + eps corollary) | done | 2026-12-14 | blob 9f0493b96b, HEAD 93c4119 | run 220: no gap found in Sections 2, 3 and the arithmetic of Section 4 (NOT-elimination step exhaustive on 168 monotone B; partition recurrence equals direct enumeration, bound sharp); three MINOR (the cited range is met only from about log2 log2 m = 68); all external theorems NOT opened (fetch permission not answered) | Blasiok-Meierhofer Corollary 5 exact range; Kardes Lemma 5.1 and the width-D simulation of line 50 |
| 26c-34e | CLIQUE_GREEDY_BLOCK_HOSTS_CHATGPT.md (ChatGPT, 66 lines, whole file; degree-capped greedy, 6 + eps) | done | 2026-12-14 | blob a46b71178b, HEAD a01b5bc | run 220: no gap found in Sections 2, 3 and the arithmetic of Section 4 (process simulated at the prescribed N; conditional containment exact on a tiny instance); two MINOR (size of 'eventually'; arXiv number of Andrades inconsistent between the two notes); refinement with varying delta conditional on the cited proof, NOT checked | Blasiok-Meierhofer Theorem 14 and proof of Theorem 3 with delta = V/(2U) |
| 26c-34f | CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md (ChatGPT round 2, 60 lines, whole file; alternating decomposition, distributional-chain inequality (2), capacity bound) | done | 2026-12-14 | blob c6c3356f5f, HEAD 5f47ee8 | run 221: no gap found in Sections 1 to 3 (all formulas rederived; 4485 random chains in a class model; repeated-pair inequality sharp); four MINOR (wording); (2) holds for every Boolean f; Andrades Lemma 3.1 NOT opened | Andrades Lemma 3.1 and Amano-Maruoka Theorem 3.2 on the sources |
| 26c-34g | CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md (ChatGPT round 3, 84 lines, whole file; fractional LP Lambda_s, equivalence with L_t, dual, strip identity, degree-marked test) | done | 2026-12-14 | blob 6811c569bb, HEAD 5f47ee8 | run 221: no gap found in Sections 1 to 5 (exact LP: Lambda = Markov parameter for all 256 functions of 3 variables; dual, ratio formula, robust corollary, chain bound, strip identity tested exactly for n = 4; Section 5 exhaustive for m = 5, 6); three MINOR; (ii) conditional on Fischer; Section 4 conditional on a strip simulation (Kardes Lemma 5.1 NOT opened; R262 is an internal substitute) | Kardes Lemma 5.1 and the arXiv numbers; numerical run of the sampling step; LP at explicit small size bounds against brute-force L_t |
| 26c-34h | CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md (ChatGPT round 4, 81 lines, whole file; thinned affine plane host, 4 + eps deficit for HALF-CLIQUE) | done | 2026-12-14 | blob a3fbf3aaa9, HEAD f6566bd | run 221: no gap found in Sections 2 to 4, CONDITIONAL on Stevens-de Zeeuw Corollary 14 and Blasiok-Meierhoefer Corollary 5, both NOT opened; 2a, 2b counting, paddings, Section 4 inequality tested on small sizes; three MINOR (threshold astronomically large; Section 4 needs k >= 3); interface with R257 exact | the two cited theorems on the published texts (range of k against the characteristic; range of k0) |
| 26c-34i | papers/clique_negation_limited_draft.md (ChatGPT manuscript, 156 lines, whole file) | done | 2026-12-14 | blob 1999b9235c, HEAD 3363728 | run 222: no gap found, CONDITIONAL on Stevens-de Zeeuw Corollary 14 and Blasiok-Meierhoefer Corollary 5 (NOT opened); every lemma rederived by hand; four MINOR (Lemma 2 '-T' is slack; 'r=k' undefined) | the cited theorems on the published texts; Kardes Theorem 5.2 and the Section 6 citations |
| 26c-34j | CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md (ChatGPT round 6, 70 lines) | done (Sections 1, 2, 4 in run 222; Section 3 in run 224; Section 5 has no proof) | 2026-12-14 | blob 18df3f5d48 (author text), blob 38dcf90867 with the run 222 revision, HEAD 23a437d | run 222: no gap found in Sections 1, 2, 4 (4 conditional on Stevens-de Zeeuw Corollary 14); Section 2 verified exhaustively for small cases; run 224: Section 3 no gap found, CONDITIONAL on (A1) to (A3) of row 26c-34k (statements extracted from Blasiok-Meierhoefer, not opened) with k = 16 alpha | does the extraction (A3) hold with k of order alpha (needs the paper); a stronger numerical test of the Section 1 lemma |
| 26c-34k | CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md (ChatGPT round 5, 108 lines) | done (Sections 1 to 4; Section 5 is commentary) | 2026-12-14 | blob 3b1fd48a33 before the auditor revision, commit 77793d1, HEAD 251c4cb | run 223: no gap found, CONDITIONAL on three statements extracted from Blasiok-Meierhoefer (A1 Corollary 13; A2 shape and term counts of the approximator; A3 one-sided errors at p -> 1), not opened; domination lemma, design, greedy witness, union bound, telescoping dual rederived and tested; three MINOR | open the cited paper and check A2, A3 (extracted from a proof, not quoted theorems); then Section 3 of CLIQUE_AFFINE_DIMENSION_COUNT |
| 26c-34l | CLIQUE_LP_AFFINE_WITNESSES_CHATGPT.md (ChatGPT round 4, 53 lines) | done (Sections 1 to 3; Section 4 is commentary) | 2026-12-14 | blob a17996ab1d before the auditor revision, commit 77793d1, HEAD 251c4cb | run 223: no gap found, conditional on the affine host note (row 26c-34h); minimax conversion, telescoping, support lemma rederived; one MINOR | an exact LP solve of the game of Section 1 on a toy class |
| 26c-34m | CLIQUE_GRAPHIC_RANK_DUAL_CHATGPT.md (ChatGPT round 4, 81 lines) | done (Sections 1 to 5) | 2026-12-14 | blob d584626960 before the auditor revision, commit 77793d1, HEAD b6fb0ea | run 223: no gap found; Sections 1 to 3 verified exhaustively on all graphs with m = 5 (substituted circuits H_i monotone, sum B_i = r + F_b); all counts of Section 5 reproduced; one MINOR (F_b is not a monotone function; not needed) | m = 6 with b >= 1; size bounds only checked by hand |
| 26c-34n | CLIQUE_HIDDEN_COLOR_SHARED_RANK_CHATGPT.md (ChatGPT round 9, 83 lines) | done (Sections 1 to 5; Section 6 is a status paragraph) | 2026-12-14 | blob 391adaa3ac before the auditor revision, HEAD 23a437d | run 224: no gap found; Sections 1 to 3 verified exhaustively on all graphs with m = 5 (and m = 6, one feature); formulas of Sections 4, 5 checked on grids; four MINOR (extra monotone input [C_j >= k]; b >= 36 for Delta_b >= 8; explicit form of 'large b'; recovery is asymptotic: fails in simulation at m = 120) | m = 6 with two features; a simulation in the range where the Bernstein bound is below 1 is out of reach |
| 26c-34o | CLIQUE_NOISE_SIGNED_EXCHANGEABILITY_CHATGPT.md (ChatGPT round 8, 103 lines) | done (Sections 1 to 5; Section 6 is a status paragraph) | 2026-12-14 | blob c20217fba6 before the auditor revision, HEAD 0d8f201 | run 225: no gap found; all inequalities of Sections 1, 2, 3, 5 tested in exact arithmetic on cubes of dimension 4 to 6 (violated-threshold statement in 66 cases); four MINOR (eps < 1; Omega(R^2/log R) needs alpha = Omega(log R); 'convex combination'; T nonzero); application to the classical pair conditional on Blasiok-Meierhoefer (not opened) | Section 5 with lambda > 2E on a multi-type model; a real LP optimum on a small cube |
| 26c-34p | CLIQUE_SHARP_PARAMETERS_WEIGHT_LOCALIZATION_CHATGPT.md (ChatGPT round 7, 76 lines) | done (Sections 1 to 3) | 2026-12-14 | blob a99eb9f495 before the auditor revision, HEAD 0d8f201 | run 225: no gap found; Section 1 CONDITIONAL on Blasiok-Meierhoefer Corollary 13 and Theorem 14 with absolute constants for c = Theta(L log h), gamma = h^(-1/2) (not opened), on the affine host and on R257; Lemmas A, B, D lambda <= B verified in exact arithmetic (slice simulator on random circuits with NOT gates); two MINOR (R257 loss is floor(log N), index misprint) | a human must read Theorem 14 of the paper: is the bound uniform in c and gamma; Kardes Lemma 5.1 not opened |
| 26c-34q | CLIQUE_MULTIPARTITE_BLOWUP_TRADEOFF_CHATGPT.md (ChatGPT round 10, 83 lines) | done (Sections 1 to 4; Section 5 is commentary) | 2026-12-14 | blob 6eca5d88e8 before the auditor revision, HEAD 0d8f201 | run 225: no gap found; host counting redone for R = q, M = q^2, k = floor(q/2); colour-coding lemma and padding verified exactly on small sizes; CONDITIONAL on Stevens-de Zeeuw Corollary 14 for k of order q and Blasiok-Meierhoefer Corollary 5 (not opened); two MINOR (theta < c0/2; the transfer is R258 with loss floor(log N)) | size condition of Corollary 14 at k = Theta(q); round 11 (CLIQUE_CO_MULTIPARTITE_TRADEOFF) builds on this note |
| 26c-34r | CLIQUE_CO_MULTIPARTITE_TRADEOFF_CHATGPT.md (ChatGPT round 11, 60 lines) | done (Sections 1 to 5; Section 6 is commentary) | 2026-12-14 | blob 20cc02fb55 before the auditor revision, HEAD cf734aa | run 226: no gap found; co-tripartite gadget omega(J(G)) = r + omega(G) verified exhaustively for r <= 5; embedding of Section 4 verified on nine parameter sets; case tau >= 1/2 (sketch) rederived; CONDITIONAL on Stevens-de Zeeuw Corollary 14 (k up to q/2) and Blasiok-Meierhoefer Corollary 5 (not opened); three MINOR (R258 not R257; theta < c0/2; p >= 0 for every q >= 6) | simulate the strip host of the case tau >= 1/2 at a small size; size condition of Corollary 14 |
| 26c-34s | CLIQUE_LATENT_STATE_TENSOR_BARRIERS_CHATGPT.md (ChatGPT round 12, 73 lines) | done (Sections 1 to 3; Section 4 is a programme) | 2026-12-14 | blob f4e2e0f933 before the auditor revision, HEAD 61c525d | run 226: no gap found; rank identity F = sum D_a - sum C_a (monotone h, and general h with 2l cuts) verified on 300 random overlapping systems; tensor formula (1) exact on 120 product measures; C_d bound attained (all monotone h, d <= 5); two MINOR (g_i must depend on block i only; weak duality only) | the quoted round-6 witness values in Section 2 were not rechecked; no LP was solved |
| 26c-34 | ChatGPT notes (other author): CLIQUE_NEGATION_LIMITED_CHATGPT.md (57 lines; done in row 26c-34d), CLIQUE_NESTED_CUTS_CHATGPT.md (40; done in row 26c-34c), CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md (60; done in row 26c-34f), CLIQUE_GREEDY_BLOCK_HOSTS_CHATGPT.md (66; done in row 26c-34e), CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md (84; done in row 26c-34g), papers/clique_negation_limited_draft.md (done in row 26c-34i); added by run 65 (rounds 4 to 9, 50 to 110 lines each): CLIQUE_AFFINE_BLOCK_HOSTS (done in row 26c-34h), CLIQUE_AFFINE_DIMENSION_COUNT (done in row 26c-34j, Section 3 in run 224), CLIQUE_GRAPHIC_RANK_DUAL (done in row 26c-34m), CLIQUE_HIDDEN_COLOR_SHARED_RANK (done in row 26c-34n), CLIQUE_LP_AFFINE_WITNESSES (done in row 26c-34l), CLIQUE_NOISE_SIGNED_EXCHANGEABILITY (done in row 26c-34o), CLIQUE_PROBABILISTIC_BLOCK_DUAL (done in row 26c-34k), CLIQUE_SHARP_PARAMETERS_WEIGHT_LOCALIZATION (done in row 26c-34p) (all _CHATGPT.md); found by run 224, never audited: CLIQUE_CO_MULTIPARTITE_TRADEOFF, CLIQUE_LATENT_STATE_TENSOR_BARRIERS, CLIQUE_MULTIPARTITE_BLOWUP_TRADEOFF (done in row 26c-34q) (all _CHATGPT.md); CLIQUE_CO_MULTIPARTITE_TRADEOFF (done in row 26c-34r), CLIQUE_LATENT_STATE_TENSOR_BARRIERS (done in row 26c-34s); every file of this row is now covered by a sub-row | done | 2026-12-14 | see the sub-rows | run 226: all sub-rows done | converse of the state-to-cut theorem (Fischer inverter count), greedy packing deficit 6 + eps, LP duality |
| 27 | papers/np_completeness.tex (it follows the CLIQUE route of HARD02_CLIQUE_HARDNESS.md, not R006, R007; compared with that note) | done | 2026-12-11 | blob 2e10ed4478 (commit 8739bc6) | no gap found; all 12 statements rederived; planted test of the converse of the forcing theorem with mixed parts; compiles, 6 pages; one source comment corrected | a non-aligned decomposition with large K_Y; Lemma 6 at K = 2 |
| 28 | papers/invariant_lower_bound.tex against INVARIANT_LOWER_BOUND.md | done | 2026-12-11 | blob 0df33aae9c before the auditor edits (HEAD 3461595) | no gap found (Theorems 2, 8 and all lemmas rederived; Fourier reduction and Lemma 4 tested end to end at p = 3, 5, 7 for every g; table reproduced; compiles, 6 pages); six MINOR points (missing step of Lemma 7 supplied, abstract hedge, weights wording, slope convention, missing citation of Theorem M, p >= 7 in Remark 1) | cited papers with web access (entropy or cardinality definition of SD, Lemm, Green-Ruzsa); a cheap solution of (star) for a test near equality; H_1-invariance of LB34 |
| 28b | INVARIANT_LOWER_BOUND.md (R037, R038, R039; rounds 343 to 354; one of the files of row 26c-5 never audited as a proof file) | done | 2026-12-11 | blob a58a2f5c17 (HEAD 3461595) | no gap found; all configurations and entropies reproduced; round 345 and the searches of 349, 350 contain no claim; reading note: round 351 states the cardinality form of SD, round 352 the entropy form | same as row 28 |
| 31a | MILESTONE_B_PRIME_CONSTANT_DEFICIT_EQUIVALENCE_CHATGPT.md (ChatGPT round 31, 53 lines: explicit compiler to ceil(log2 n) - c NOT gates) | done | 2026-12-14 | blob 341ff189b5 before the auditor revision, HEAD 61c525d | run 226: no gap found; strip simulation by pseudo-complements executed on circuits with NOT gates (n <= 6, all strips), nested inverter on all nested inputs up to length 255, compiler end to end for n <= 7; no MINOR | attribution to Kardes Theorem 5.2 (paper not opened); a gate-list implementation would check the size formula directly |
| 31b | HARDNESS_MAGNIFICATION_PATH_WITNESS_SHORT_SEED_CHATGPT.md (ChatGPT round 43, 57 lines, whole file: path-witness inequality (1), hash theorem (2), two magnification regimes) | done | 2026-12-14 | blob cc8f70c604 before the auditor revision, HEAD a5c2cf7 | run 227: no gap found, conditional on Chen-Li-Yang Theorems 2.8, 2.12, Lemmas 3.1, 3.5 (not opened: web fetch refused); (1) verified exactly at eta = 0 on 8 small graphs; six MINOR (p <= g at lambda = L^2/U only for astronomically large n) | the CLY parameters with the paper in hand; the round-42 schedule (VARIABLE_SHRINKAGE_GLOBAL_ENCODING, unaudited); a test of (1) with a non-uniform p-wise family |
| 31c | HARDNESS_MAGNIFICATION_EXACT_MCSP_STREAMING_STATE_THRESHOLD_CHATGPT.md (ChatGPT round 35, 69 lines: counting bound (1), periodic family, common equality embedding, state bounds, correction to round 33) | done (Sections 2 to 6; Section 1 is literature) | 2026-12-14 | blob f8b8cf8512 before the auditor revision, HEAD a5c2cf7 | run 227: no gap found, conditional on the Lupanov bound; depth-first code implemented with decoder; two MINOR | end-to-end toy run needs exact circuit complexities for 4 or 5 variables (C program); MMW and CHMY quotations of Section 1 |
| 31d | HARDNESS_MAGNIFICATION_ANTICHECKER_BATCHING_SPARSE_OBSTRUCTION_CHATGPT.md (ChatGPT round 33, 73 lines: constant-fraction elimination, batched selection with the round-35 correction, sparse NO against fixed one-sided probes) | done (Sections 2 to 4; Section 1 is literature) | 2026-12-14 | blob 8158e61c38 before the auditor revision, HEAD a501068 | run 227: no gap found, conditional on OPS and standard approximate counting (not opened); exact binomial and hypergeometric tails; two MINOR | sparse synthesis as an explicit gate list; round-32 partial-function synthesis lemma (which file?); gate accounting of Section 3 |
| 31e | HARDNESS_MAGNIFICATION_LINEAR_RECURRENCE_FINGERPRINT_TRADEOFF_CHATGPT.md (ChatGPT round 37, 73 lines: contiguous easy subspace, Krylov obstruction for time-invariant linear summaries, seed-list tradeoff, bilinear AND obstruction) | done (Sections 1 to 4) | 2026-12-14 | blob 7fbcfb5501 before the auditor revision, HEAD 151380e | run 228: no gap found, conditional on Lupanov, round 35 counting, round 36 fingerprint (round 36 never audited); bilinear criterion exhaustive for b <= 3, N <= 5; three MINOR | Lupanov with the guard as an explicit gate list; the polynomial-summary version of (1) once round 36 is audited |
| 31f | HARDNESS_MAGNIFICATION_OPTIMAL_SEED_OBSTRUCTION_EQUIVALENCE_CHATGPT.md (ChatGPT round 44, 75 lines: affine sampler with expander walk, near-2n hash with O(log n) seed, seed lower bound, equivalence of printable obstructions with E-hardness) | done (Sections 1 to 5) | 2026-12-14 | blob 7cbf677dca before the auditor revision, HEAD 151380e | run 228: no gap found, conditional on CLY, KNR, Gabber-Galil, Chen-Kabanets 4.8(1), Impagliazzo-Wigderson (none opened); sampler exact over GF(32), GF(64); four MINOR | reverse direction of Section 5 against the two papers (human); end-to-end toy hash family; MGG eigenvalue beyond Q = 16 |
| 31g | HARDNESS_MAGNIFICATION_TERMINAL_FINGERPRINT_ALGEBRAIC_FIBERS_CHATGPT.md (ChatGPT round 36, 96 lines: algebraic fiber bound (1), non-affine gate bounds (2) to (4), one-query randomized fingerprint in NP^ParityP, rank obstruction for one-sided linear fingerprints, periodic negative control) | done (Sections 2 to 6; Section 1 is literature) | 2026-12-14 | blob db0049d0ac before the auditor revision, HEAD 7c14aa7 | run 229: no gap found, conditional on the round-33 sparse synthesis lemma and round-35 counting; (1), (2), (4) simulated on random maps and oracle circuits, fingerprint exact over GF(64), Rabin test implemented; five MINOR (Section 5 hypothesis s/m -> infinity is too weak in general, fine at s = 2^sqrt(m)) | fingerprint test with true E_s for m = 3 or 4 (needs exact B2 circuit complexities); one-tape simulation of Sections 4 and 6; Section 1 quotations with the papers |
| 31h | EXTERIOR_BORDER_STRENGTH_SUMMARY_CHATGPT.md (consolidated record of ChatGPT rounds 62 to 69, 76 lines: inventory, dependency graph, R69 integral extraction clarification, literature comparison, freeze decision) | done (Section 4, arithmetic, agreement with the sources; the sources themselves NOT audited) | 2026-12-14 | blob 58f922f541 before the auditor revision, HEAD bab1344 | run 229: no gap found in the summary itself; 336 and 315 lifts enumerated, double contraction identity and integral extraction executed, 16t^4 - 2t^2 + 2t exact; four MINOR | the eight source notes of rounds 62 to 69 are unaudited: take POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING (R69, 138 lines: normal form (1) over the DVR, saturation and specialization (2)) first, then LIFT_BIRATIONALITY (R64: reconcile Lemma A with registry R003) and EXACT_TRIPLE_BORDER_GAP (R68: sigma = 3t lower bound); Section 5 with the papers |
| 31i | HARDNESS_MAGNIFICATION_POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING_CHATGPT.md (ChatGPT round 69, 138 lines: normal form (1) over K[[lambda]], Theorem A simultaneous pole localization (2), Theorem B sigma <= 16t^4 - 2t^2 + 2t, border-two necessary conditions) | done (Sections 2 to 4, bullets of Section 5; literature, common-star paragraph and the JavaScript runs of Section 6 not audited) | 2026-12-14 | blob 19d0fad23f before the auditor revision, HEAD 35e4fa7 | run 230: no gap found, conditional on the standard existence of the arc (Section 5 bullets also on the round-68 classification); Sections 2 and 3 executed end to end on 200 planted arcs with non-integral individual pole products and a hidden frame; five MINOR | the arc-existence step (human, or write it out); an arc with three or more coupled poles or over F4; then LIFT_BIRATIONALITY (R64: reconcile Lemma A with registry R003) and EXACT_TRIPLE_BORDER_GAP (R68: classification of border one, sigma = 3t lower bound) |
| 31j | HARDNESS_MAGNIFICATION_EXACT_TRIPLE_BORDER_GAP_CHATGPT.md (ChatGPT round 68, 160 lines: Lemma A kernel estimate 8r^2, Lemma B paired-anchor rank identity, Theorem C sigma = 3t with bsigma = t, Theorem D classification of border strength one, Theorem E sigma <= (k+1)t) | done (Sections 2 to 5, table of Section 7; literature, the round-66 chart paragraph of Section 3 and the runs of Section 6 not audited) | 2026-12-14 | blob e801c34f99 before the auditor revision, HEAD d59e674 | run 231: no gap found; Theorems C, E unconditional, Theorem D conditional on the standard existence of the arc; forward direction of Theorem D confirmed on 5307 arcs over F2 sampled by order-by-order linear algebra (k = 2, 3), annihilator fact by exact linear algebra; seven MINOR | the lower bound sigma >= 3t (hand check only: a human, or a miniature exhaustive instance if one can be designed); arc existence; T7 with non-adapted coordinates or k = 4; then round 66 (THREE_QUOTIENT_GENERIC_LIFT_RECONSTRUCTION, quoted by the chart paragraph), round 67 (ANCHOR_RIGIDITY) and round 64 (LIFT_BIRATIONALITY) |
| 31k | HARDNESS_MAGNIFICATION_THREE_QUOTIENT_GENERIC_LIFT_RECONSTRUCTION_CHATGPT.md (ChatGPT round 66, 140 lines: Lemma A mixed support by the (3,1) flattening, Lemma B quotient support by the (2,2) flattening, Lemma C three-quotient intersection, reference point for n >= 48t^2 + 28t, Theorem D polynomial-size rational inverse on a fixed chart, Corollaries E, F) | done (Sections 2 to 6; literature, Section 7 (conditional on round 65) and the runs of Section 8 not audited) | 2026-12-14 | blob ab857211d4 before the auditor revision, HEAD c702530 | run 232: no gap found; Theorem D and Corollaries E, F unconditional; reconstruction executed over F2 with ONE fixed chart for r = 2 (n = 76) and r = 4 (n = 248, full intersection and lift solve, untested in the note): planted lift recovered on all 36 perturbed instances lying in the chart; the note's count 913 reproduced; seven MINOR | round 65 (DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE, source of Section 7); an independently verified NO instance on the chart; then round 67 (ANCHOR_RIGIDITY) and round 64 (LIFT_BIRATIONALITY) |
| 31l | HARDNESS_MAGNIFICATION_ANCHOR_RIGIDITY_AND_BORDER_STRENGTH_CHATGPT.md (ChatGPT round 67, 156 lines: Lemma A lift-preserving anchors, Lemma B kernel of multiplication by a quadratic, Theorem C rigidity of product-compatible factor maps for n >= 7, Theorem D contraction bound for border strength, Theorem E sigma = 2t, bsigma = t and the degree-3 curve into the round 66 chart with a first-order pole) | done (Sections 2 to 5; literature and commentary not audited) | 2026-12-14 | blob 78569e147b before the auditor revision, HEAD beaa289 | run 233: no gap found; chart statement of Theorem E conditional on round 66 Theorem D (row 31k); Lemma B (N = 6, 7, 8) and the Grassmann fact (exhaustive up to GL, N = 5, 6, 7) confirmed; Theorem D and the round 63 bound tested on random decompositions; Section 7 table reproduced for t = 1, 2; remark: Theorem C is false for n = 4 (complement map), the note claims nothing for n <= 6; seven MINOR | Theorem C for n = 5, 6; a test of Theorem C at n = 7 not following the proof; points of the curve over F4 against the fixed chart; rounds 64 and 65 |
| 31m | HARDNESS_MAGNIFICATION_LIFT_BIRATIONALITY_AND_PARITY_EVALUATION_CHATGPT.md (ChatGPT round 64, 151 lines: Lemma A kernel support bound 8r^2, Lemma B uniqueness and tangent injectivity at good points, Theorem C birationality of mu on X_t, Theorem D no polynomial inverse, Theorem E local inverse jets, Lemma F witness parity and the n = 4 count, Theorems G, H, I on finite-field evaluation of ghat, fhat and formal versus functional circuits) | done (Sections 2 to 8; literature and Section 9 not audited) | 2026-12-14 | blob ff89996408 before the auditor revision, HEAD cc80bc5 | run 234: no gap found; Sections 2 to 6 unconditional; Sections 7, 8 use round 63 Theorems A, B, formula (2) and the Section 6 gadget (read and checked in this run; gadget confirmed by exhaustive counts); formal half of Theorem I conditional on VP_F2 != VNP_F2 as stated; count 651 = 315 + 336 reproduced; tangent injectivity at the reference point holds already for blocks of size 6; seven MINOR | exhaustive test of Lemma B (i) over F2 at n = 12; Theorem E on the actual chart; full audit of round 63 (Sections 2, 7, 8, Step 3 of Section 6); round 65 |
| 31n | HARDNESS_MAGNIFICATION_DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE_CHATGPT.md (ChatGPT round 65, 147 lines: identity (1) gamma_t(Q) = prod A_i B_i, inclusion (2), Lemma A and Theorem B exact annihilator at the six-dimensional block witness, Theorem C generic reconstruction and birationality for n >= 12t, Theorem D degrees and 2^{O(t)} poly(n) rational circuit, tripartite gadget and M_m, Theorems E, F coefficient hardness) | done (Sections 2 to 8; literature and Section 9 not audited) | 2026-12-14 | blob be93bcde96 before the auditor revision, HEAD 5620f55 | run 235: no gap found; Sections 2 to 5 unconditional and self-contained; Section 6 uses round 63 Section 6 Steps 1, 2 and Valiant's theorem for HC; hardness in Theorems E, F conditional on VP_F2 != VNP_F2 as stated; high-rank version of Theorem E uses round 64 Lemma B (i); Section 8 reproduced exactly (ranks 64, 272, 624; 3255); construction of Theorem C executed with one fixed chart for t = 1, 2; remark: over F2 the fixed chart catches 5 of 1500 random dense points at t = 1, n = 12 (the note claims nothing there); eight MINOR | the construction over F4 or F16; symbolic degree check of Theorem D; toy division elimination; full audit of round 63 (Sections 2, 7, 8, Step 3 of Section 6) |
| 31o | HARDNESS_MAGNIFICATION_CUBIC_DIVIDED_POWER_VNP_TRANSFER_CHATGPT.md (ChatGPT round 63, 168 lines: cubic divided powers over F2, Theorem A sigma(aT) >= h_gamma(T), Theorem B matching criterion, identity (2) degree-m part of fhat_m = PM3_m, Section 6 PM3 VNP-complete by weighted bijections from HC, Theorem C Dhat in VP iff VP = VNP over F2) | done (Sections 2 to 8; literature and Section 9 not audited) | 2026-12-14 | blob df10ee76cc before the auditor revision, HEAD 838b8ca | run 236: no gap found; Sections 2 to 5 unconditional and self-contained; VNP-hardness (Section 6, forward direction of Theorem C) rests on Valiant's theorem for HC over F2, cited and NOT read (web reader refused the Hrubes report); backward direction of Theorem C self-contained; Theorem A tested on zero relations from the full solution space (t = 2, 3) and exhaustively for t = 1 on six variables; Section 6 chain executed end to end for HC_3, HC_4; seven MINOR | Valiant's theorem in a primary source; Theorem A at t = 2, n = 9 against an exact strength computation; registry status of Theorem A |
| 31p | HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF_CHATGPT.md (ChatGPT round 40, 79 lines: circuit 2n + O(sqrt(nq) + q) + C(H_G) for the edge predicate with a proper q-colouring, fibre criterion for two-OR synopses and E2 needs n + 1 bins, error tradeoff Theta(1/b^2) for E2 in the two-OR model, calibration 2n - 2 by critical paths) | done (Sections 2 to 5; quoted statements of Chen, Li, Yang and Section 6 not audited) | 2026-12-14 | blob 0b84a7daa0 before the auditor revision, HEAD a6266b2 | run 236: no gap found; all four sections elementary and self-contained; circuit of Section 2 checked on the whole cube (60 graphs, n <= 12); Proposition of Section 3 confirmed on 400 random instances and for E2 over all pairs of partitions, n <= 5; lower bound of Section 4 confirmed on 300 synopses, upper bound exact for B <= 5; critical-path argument rederived without the source; six MINOR | the quoted CLY statements in the source; gate-level implementation of Section 2 with exact count |
| 31q | UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES_CHATGPT.md (ChatGPT round 75, 80 lines: audit of the RSV parameters of round 74 Lemma B, Theorem A residue-cylinder sampler from the LLNV generator, applications (i) to (vi)) | done (Sections 2 arithmetic, 3, 4; the three cited sources RSV, LLNV TR26-251, Santhanam NOT read; round 74 statements only) | 2026-12-15 | blob f9b967f8f8 before the auditor revision, HEAD ff45e16 | run 237: no gap found, conditional on the cited sources; Theorem A given the generator is elementary and complete (3284 exact inversion identities, 16425 cylinders against random distributions, Artin-Schreier criterion and trace bias exhaustive on small fields, 1714 certificates of random depth-3 circuits); eight MINOR | read LLNV Theorem 1.1 (composite M, Boolean inputs, meaning of eps), RSV Theorem 7.1 / Appendix C, Santhanam Theorem 21; audit round 74 Lemma B, Theorem C |
| 31r | HARDNESS_MAGNIFICATION_SPARSE_CRITICAL_PATH_ERROR_TRADEOFF_CHATGPT.md (ChatGPT round 38, 83 lines: completion of the CLY partial obstruction of size 2n + O(R^2), one-sided lower bound G >= 2n - 2 - (n^2 + 2n - 2) delta, matching circuits of size n + O(b) at error 3/(n-1) + 1/b and 1.5n + O(b) at error 3/(n-1) + 1/b^2) | done (Sections 2 to 5; quoted statements of CJW, CLY in Section 1 and Section 6 not audited) | 2026-12-15 | blob 63bad27d48 before the auditor revision, HEAD 64bf00d | run 237: no gap found; elementary and self-contained; completion checked on the cube (n <= 13, R <= 6); structural critical-path lemma confirmed on 8500 random circuits; acceptance probabilities exact over all perfect matchings for n = 6 to 10; gate-level build; five MINOR (free output negation in the normalisation) | compare (1) with CLY Corollary 4.11 in the source; search for a tight circuit family for inequality (2) (the random test S3b is weak) |
| 31s | HARDNESS_MAGNIFICATION_HIGH_GIRTH_SPARSE_DECODING_CHATGPT.md (ChatGPT round 41, 86 lines: one-sided randomized upper bound 2n + o(n/log log n) + C(H_n) for functions supported on a Hamming ball of radius t = o(log n/log log log n), syndrome decoding on a high-girth graph, guard, translated balls, E/NE implication) | done (Sections 2 to 5; imported statements of CLY in Section 1 and Section 6 not audited) | 2026-12-15 | blob 1f36fdbbc0 before the auditor revision, HEAD 2a5a52d | run 238: no gap found, conditional on the imported graph and permutation families (CLY Theorems 2.12, 2.8: not read); collision bound exhaustive on the cycle spaces of two cages; decoder against brute force (36306 light supports, 27000 heavier inputs, 9000 arbitrary syndromes, padded edges); compaction tree and its cost recurrence; guard inequality exact; eight MINOR | CLY Theorem 2.12 / Appendix A and Theorem 2.8 on the source (simple graph with exactly n' edges, definition of eta-dependence); gate-level build of the compaction tree |
| 31t | MONOTONE_FRACTIONAL_DIRECT_SUM_ADAPTIVE_FACES_CHATGPT.md (ChatGPT round 14, 86 lines: shifted-grid Lemma (1) Lambda_S(g) <= d/h, direct sum (2), (3) for OR, AND and thresholds, adaptive criterion (5), monotone circuit (6) for sparse extensions of symmetric backgrounds) | done (Sections 1 to 4; Section 5 and literature not audited) | 2026-12-15 | blob abfb94f148 before the auditor revision, HEAD 2a5a52d | run 238: no gap found; self-contained given the sampling step of round 3; mechanism of (1) checked on 8116 faces with 16 shifts, path argument of (2), threshold representation of (3), duality, iteration (4); formula of Section 4 exact on 7 vertices for D <= 3 with a positive control; seven MINOR | a non-trivial exact LP instance of (2) (at reachable sizes both sides vanish); the remark on R258; later uses of (5) with a promised subset of states |
| 31u | MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS_CHATGPT.md (ChatGPT round 20, 86 lines: BCH-type matrix with small bias, single-column critical-edge pair with random density, discrepancy (8+o(1))/r against shallow monotone circuits (1) and 144/r against monotone functions of large-group weights (2), restricted LP witness and 2^(T+1)-1 cover, strip obstruction) | done (Sections 1 to 6; Section 7 and references not audited) | 2026-12-15 | blob 5cb8a34dfa before the auditor revision, HEAD f14ea3c | run 239: no gap found, conditional on Harsha-Srinivasan Corollary 13 (for (1)) and Kardes Lemma 5.1 (strip sizes): not read; independence and Weil bias exhaustive at five parameter pairs (bound attained twice); mask independence given e; smoothing identity exact (ideal mask, and real matrix on tests of <= t-1 coordinates); group step (pmf ratio, tail, Russo by groups, hypergeometric) ; NOT cover on 400 circuits; strips; seven MINOR | Harsha-Srinivasan Corollary 13 and Kardes Lemma 5.1 on the source; MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ (unaudited, may bear on this candidate); uses of (1), (2) for composed classes |
| 31v | HARDNESS_MAGNIFICATION_INTERVAL_LOCAL_SHARED_FOLDING_CHATGPT.md (ChatGPT round 39, 87 lines: deterministic B2 upper bound 2n + o(n/log log n) + C(H_n) for interval-local functions of width k <= polylog n, calibration (3) and counting contrast, E/NE implication, E1_n: 2n-2 from low-weight labels and 2n + O(sqrt n)) | done (Sections 1 to 6; Section 7, literature and the quoted CLY threshold not audited) | 2026-12-15 | blob 82cca33c82 before the auditor revision, HEAD 7d26202 | run 239: no gap found; decoder MAIN/BOUNDARY equals f on the whole cube in 11 configurations (346624 inputs, truncated strips included); trees of Section 2 gate by gate; counting comparison holds for n = 2^e, e = 17..399; labels and grid circuit; E1_3 needs exactly 4 gates (exhaustive); six MINOR | complete netlist of the decoder at one small size against (1); CLY threshold on the source |
| 31w | HARDNESS_MAGNIFICATION_EXTERIOR_BOOLEAN_TRANSFER_CHATGPT.md (ChatGPT round 60, 90 lines: Theorem A sigma <= number of multiplications of an exterior arithmetic circuit; Theorem B exact formula for two-AND-layer top-quartic synthesis and M >= 3 sigma; Theorem C kernel indicator with O(log n) ANDs whose quartic part is S4, sigma = n/4; Theorem D support bound for ANF degree <= 4; parity-P remark) | done (Sections 2 to 6; Section 1 literature and the decision paragraph not audited) | 2026-12-15 | blob 586211a794 before the auditor revision, HEAD 2253cc9 | run 240: no gap found; ideal membership on 400 exterior circuits; both directions of B and the 3n/4 circuit for S4 (n = 8, 12); full ANF of the kernel indicator for m = 2, 3, 4; divided powers and the n/4 products up to n = 16; D on 1190 random circuits; seven MINOR (rank(A) <= 2m + 1, so 2m ANDs suffice) | value of the minimum in B on all quartics for n = 6; Hrubes and Boyar et al. on the sources |
| 31x | MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ_CHATGPT.md (ChatGPT round 22, 92 lines: probe-and-complete monotone test of polynomial size with increment Omega(1/k) on the round-20 pair, hence refutation of the polyloglog(n)/n target; LP and pivotal-excess consequences; random Toeplitz matrix of rank r/1000 with balance and r/2^20-wise independence; uniform monotone P family F_n; transfer of the restricted bounds) | done (Sections 1 to 4 except the third transfer item, which rests on the unaudited round 21; Section 5 not audited) | 2026-12-15 | blob a203b1337c before the auditor revision, HEAD 2253cc9 | run 240: no gap found, the third transfer item conditional on round 21 (not audited), the first on Harsha-Srinivasan (not read); test g built at r = 15, k = 4: monotone on the cube, exact on the slice, exact increments 0.23 to 0.44 against 1/15; Toeplitz lemma exhaustive for four shapes; F_n monotone exhaustively; seven MINOR (Step A gives about 9/r for the replacement) | round 21 (MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING: no audit; carries the third transfer item); probe test at r = 63; combination of slices for the replacement (run 241: round 21 audited, row 31y; the third transfer item holds, the condition is lifted) |
| 31y | MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING_CHATGPT.md (ChatGPT round 21, 108 lines: dominance chains, capacitated matching of outside to available inside columns, O((b+1)/r) discrepancy (2), K adaptive orders (5), negative control, width barrier for DNF approximators) | done (Sections 1 to 5; Section 6 is status) | 2026-12-15 | blob e994b8031f before the auditor revision, HEAD 4445e7e | run 241: no gap found; matching identity, (4) pointwise (r = 7, b = 1, 2, 3), derivative identity, Hoeffding and sampling constants, negative control (all orders, m = 3, 4), width barrier tested; eight MINOR (status stale after round 22; "large r" means r > 10^18 for r^2 exp(-t/200) < 1) | Monte Carlo of E[B] on a real BCH-type matrix with a list longer than t; the "linear scoring vectors" sentence has no precise statement |
| 31z | HARDNESS_MAGNIFICATION_SUBCUBE_GLUING_COMMUNICATION_CHATGPT.md (ChatGPT round 34, 93 lines: AND of K subcube tests, coverage bound, 2-bit protocol for cheap selectors, equality submatrix on a random cut, O(1) public-coin protocol by sparse repair and fingerprints) | done (Sections 1 to 5, Section 6 first paragraph) | 2026-12-15 | blob 9ae765a60f before the auditor revision, HEAD 15248e9 | run 241: no gap found, conditional on Shannon-Lupanov (Section 4) and on round 33 Section 4 for the width lower bound; parameter inequalities exact for beta = 1/100, sparse circuit gate by gate, fingerprint formula exact; seven MINOR | toy instance with exact L; a second beta; the Shannon-Lupanov constant from a source |
| 31aa | MONOTONE_NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION_CHATGPT.md (ChatGPT round 13, 93 lines: explicit monotone NP-complete family hard at log n - 2 log log n - 2 log log log n - d(n) NOT gates, fractional boundary cover B_s <= 1 + Lambda_s, random single-slice separation B_s <= 2 against Lambda_s >= 2^(n/2 - o(n)), random maximal chain fails for HALF-CLIQUE) | done (Sections 1 to 4; Section 5 is a status paragraph) | 2026-12-15 | blob aabe6c8e7a before the auditor revision, HEAD c53786d | run 242: no gap found; Section 1 conditional on CKR Theorem 2.19 (not read; fetch refused in this run) and on R258 (row 26c-27); Sections 2 to 4 self-contained; both LPs solved exactly on 3 and 4 variables, witness of Section 3 against all monotone tests on 4, 5 variables, exact law of the chain for m <= 6; seven MINOR | CKR Theorem 2.19 against the description of H_r; a small exact case with Lambda large and B = 2 for a restricted test class |
| 31ab | MONOTONE_SHARED_MATRIX_CODE_CONTRACTION_CHATGPT.md (ChatGPT round 18, 93 lines: random k x r code with distance > r/4 and dual distance > a, shared dual-rail matrix description, P/NC1 family hard at log n - 3 log log n - 4 log log log n - d(n) NOT gates, general transfer lemma, contraction/deletion lemma) | done (Sections 2 to 6 except the last paragraph of Section 4) | 2026-12-15 | blob ce62fb020b before the auditor revision, HEAD c53786d | run 242: no gap found, conditional on Theorem 4.3 of arXiv 2512.19515 (not read, used in the form quoted in round 17) and on R258; shared-description function monotone on all 2^18 inputs of a toy case; contraction lemma on 1500 brute-force instances; six MINOR; NOT audited: Lambda_s >= (1 - o(1)) N (last paragraph of Section 4), which rests on round 17 | audit round 17 (MONOTONE_MATROID_NEGATION_TRADEOFF_CHATGPT.md: no audit file) and with it this paragraph; Theorem 4.3 against the source |
| 31ac | MONOTONE_MATROID_NEGATION_TRADEOFF_CHATGPT.md (ChatGPT round 17, 123 lines: Reed-Solomon coding core with a = (L U H)^2, explicit binary matroid spanning family in P and depth O(log n) hard at log n - 3 log log n - 5 log log log n - d(n) NOT gates, global signed witness Lambda_s >= (1 - o(1)) B by minimax and telescoping) | done (Sections 1 to 4; Section 5 is a comparison with the literature) | 2026-12-15 | blob 067822a646 before the auditor revision, HEAD fd8affc | run 243: no gap found, conditional on Theorem 4.3 of arXiv 2512.19515 (not read) and on R258; code distances by brute force on ten small Reed-Solomon expansions, parameters for C = 100, telescoping witness exact on 12 instances; seven MINOR; lifts the reservation of row 31ab on the last paragraph of Section 4 of round 18 | Theorem 4.3 / Definition 4.2 against the source (side conditions on t0, d, k); arXiv identifiers of Kardes and Andrades |
| 31ad | UNIFORM_ACC_GIP_MIXED_CERTIFICATE_AND_PHASE_NORM_BARRIER_CHATGPT.md (ChatGPT round 78, 94 lines: F = GIP(X) OR GIP(Y) with r = ceil(log log n) rows as an XOR of polynomially many affine mod-3 tests, box-norm bound eta for phases of degree < r, joint residue fibers have rejection density 1/4 up to 3 eta/4, coefficient norm >= 5/(64 eta), decoder bound) | done (Sections 2 to 5; Section 6 replaced by independent tests) | 2026-12-15 | blob eba2f31563 before the auditor revision, HEAD fd8affc | run 243: no gap found; self-contained (no citation used in a proof); Lemma A against optimised u_i, inequality (1) exact on 330 mixed-modulus fibers, explicit affine-test representation on all inputs for r = 2, m = 2; six MINOR; interface with round 75 read only at lines 31 to 35 | the status claim against the full text of round 75; rounds 76, 77 |
| 31ae | HARDNESS_MAGNIFICATION_LOCALITY_AFFINE_COVER_CHATGPT.md (ChatGPT round 32, 97 lines: circuit O(q/log(q+2) + m log^2(q+2)) for any partial function on q addresses by iterated linear hashing, surjectivity scale (A), (B), projection oracle (C), order Theta(s1 log s1), affine-cover distinguisher of size O(N K log(K/delta)), trace-code negative control) | done (Sections 3 to 5; Sections 1, 2, 6 are decision, quotations, plan) | 2026-12-15 | blob 392d7abd2b before the auditor revision, HEAD 5546b65 | run 244: no gap found; uses only Shannon-Lupanov; hash construction built on address sets up to q = 20000, exact function counts against 2^D(s), (A)(B)(C) on an exact toy promise (m = 3), parity checks exact on F_2^10, trace code over GF(16), GF(32); six MINOR (malformed DOI; kernel of the trace map is about half) | OPS and Chen et al. statements against the sources; the construction as an explicit gate list; this is the 'round-32 partial-function synthesis' asked for in row 31d |
| 31af | HARDNESS_MAGNIFICATION_KT_TALLY_HIERARCHY_EXTRACTION_CHATGPT.md (ChatGPT round 49, 98 lines: tally language L with refuting lengths in every dyadic interval, Theorem A hard-query extraction CC(G_n) > 2^(gamma sqrt n) for G in E from a reduction of L to low-threshold MKTP, Theorem B logarithmic randomness, refuter formulation, Theorem C KT-hard table generator iff E hardness, P = NP implies E hardness) | done (Sections 2 to 5; Section 6 read only, NOT audited; Sections 1, 7, 8 not audited) | 2026-12-15 | blob 80370b71aa before the auditor revision, HEAD 5546b65 | run 244: no gap found, conditional on the KT / circuit-size relation (1) (Allender, not read); first-wrong-YES property on 20000 random adaptive reductions, packing and restriction, seed counting, exponent arithmetic with explicit constants; six MINOR (Theorem B holds for kappa < 2 with the same L; Section 6 is a sketch) | relation (1) and MMW Theorems 1.7, 4.2 against the sources (human); Section 6 with the MMW induction written out; round 48 (SECRET_SHARING_MASK_LEAKAGE, unaudited) |
| 31ag | UNIFORM_ACC_DENSE_IMMUNITY_AND_SHIFT_AMPLIFICATION_CHATGPT.md (ChatGPT round 77, 100 lines: Lemma A projective product closure of C_D, Theorem B dense C_1 function with one-sided immunity >= ceil(m/3) over every prime field, Lemma C and leakage, conditional density amplification by epsilon-biased shifts) | done (Sections 2 to 5; Sections 1, 6, 7 and the field construction of R74 not audited) | 2026-12-15 | blob 08bc35e6f0 before the auditor revision, HEAD 98eb4de | run 245: gap repaired in the last sentence of Section 5 (seed O(log^2 n) loses a quasi-polynomial factor of point mass, conclusion vacuous; repaired with eps <= n^-c/7, seed O(c log n), sampler depending on c); everything else no gap found, conditional on Beck-Li Theorem 5.2 (not read; confirmed in 80 small cases); five MINOR | Beck-Li Theorem 5.2 against the paper (human); Theorem B at m = 7 with degree 2; do rounds 75, 76 use the amplification at inverse-polynomial density |
| 31ah | HARDNESS_MAGNIFICATION_VARIABLE_SHRINKAGE_GLOBAL_ENCODING_CHATGPT.md (ChatGPT round 42, 102 lines: hash of size 2n + O(n/U^A) with seed L^(3+o(1)), magnification to NTIME[2^m] not in SIZE[2^(m^(1/3-eta))], explicit-obstruction version, predictor / feature upper bound (7), cost lemma (6)) | done (Sections 2 to 5; CLY paper not opened) | 2026-12-15 | blob e5b4c4e478 before the auditor revision, HEAD 98eb4de | run 245: no gap found, conditional on the quoted CLY Lemmas 3.1 to 3.3, 3.5; stage schedule with explicit constants, composition bound exact on a toy, cost lemma implemented, scheme of Section 5 exact on toys; five MINOR ('equivalent' in Section 5 holds in one direction only, counterexample; A > a suffices) | CLY Lemma 3.3 at k = (log log M)^A, r = k (log M)^2 against the paper (human); compare with row 31b (round 43) |
| 31ai | HARDNESS_MAGNIFICATION_PROOF_SEARCH_CERTIFIED_GAP_AND_OWF_CHATGPT.md (ChatGPT round 59, 103 lines: disjoint-padding lemma for Resolution, always-unsatisfiable gap family with a Cutting Planes certificate (Theorem A, A1, A2), witnessed sampler <=> OWF (Theorem B), dead-prefix Lemma C) | done (Sections 2 to 5; no paper opened) | 2026-12-15 | blob f6d5426ba2 before the auditor revision, HEAD aa6c812 | run 246: no gap found, conditional on PAP Theorems 1.6, 4.6 / Corollary 4.8, Haken, the canonical-pair equivalence, Homer-Selman, Yao; CP refutation of PHP_h checked line by line for h <= 8, subclause simulation on 400 random refutations with weakening, Lemma C on a toy system with adversarial separator; five MINOR | the PAP quotations with the paper in hand (extraction from every valid refutation, parameter v^3 of the lower bound): human with proof-complexity background |
| 31aj | MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md (ChatGPT round 15, 103 lines: monotone size 2^O(D) poly(n,u) for f OR [weight > D], two-sided Hamming-ball version, barrier for the round-14 adaptive criterion, localized signed witnesses) | done (Sections 1 to 4; Section 6 literature not audited) | 2026-12-15 | blob 66d3a4833f before the auditor revision, HEAD aa6c812 | run 246: no gap found; constructions executed as real dual-rail formulas (all 168 monotone f on 4 variables, all anchors, D+, D- <= 2; random f on 5, 6 variables); four MINOR, one a false side remark: the occupancy guards are not needed for soundness (bracketed note in place) | gate-list implementation with exact count; MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER (reuses the construction) |
| 31ak | HARDNESS_MAGNIFICATION_QUERY_LINEAR_DECODER_AND_PROJECTED_ADVERSARY_CHATGPT.md (ChatGPT round 55, 108 lines: Theorem A quadratic query lower bound for signed linear threshold decoders, Theorem B nonlinear two-stage algorithm on the same witness family, Theorem C adaptive lower bound Omega(s/(eps log n)) by projected exceptions, Theorem D solver implies PromiseBPP = PromiseP and hitting sets) | done (Sections 2 to 5; no paper opened) | 2026-12-15 | blob 3bed70a640 before the auditor revision, HEAD 6acfbd0 | run 247: no gap found (Theorem B conditional on the quoted NSS universal-set theorem); witnesses of Theorem A built and scored exactly for 240 decoders and as gate lists, Theorem B algorithm run on 1500 tables with a verified universal set, Theorem C adversary run against adaptive toy algorithms; five MINOR | NSS Theorem 6 with the paper in hand; a built circuit (not a formula count) for g_plus of Theorem C |
| 31al | HARDNESS_MAGNIFICATION_STUDENT_TEACHER_QUANTIFIERS_AND_QUERY_REDUCTION_CHATGPT.md (ChatGPT round 54, 111 lines: Theorem A Palindrome refuter under P = NP, Lemma B / Theorems C, D absolute constant-round Shannon game versus NP in P/poly, Theorem E bounded state, Lemmas F, G and Theorem H fixed-cap Promise-Majority with O(s log s / eps) nonadaptive queries under P = NP, Corollary H1) | done (Sections 2 to 5; no paper opened) | 2026-12-15 | blob f7bc571698 before the auditor revision, HEAD 6acfbd0 | run 247: no gap found; Theorem H core checked exhaustively on exact toy circuit classes (minimal good lists, every consistent hypothesis, adversarial asymmetric gap tests); Lemma B and Theorems C, D, E by reading only; five MINOR | whether the game model of Section 3 matches Carmosino-Grosser Definition 2.16 (paper in hand): human with complexity background |
| 31am | HARDNESS_MAGNIFICATION_TOTAL_SEARCH_HALVING_AND_ROUND_BARRIER_CHATGPT.md (ChatGPT round 58, 113 lines: Theorem A version-space halving for oracle-total relations, Lemma B weak-majority selector in PH, Theorem C universal solver under P = NP, C1, C2, singleton control, Theorem D two-batch lower bound on the pointer chain, Theorems E, F, G on hidden WeakPigeon, uniform variant with hitting sets) | done (Sections 2 to 7; no paper opened; trace-model extension of E not audited) | 2026-12-15 | blob 471a0176e7 before the auditor revision, HEAD 328ff50 | run 248: no gap found, conditional on the imported theorems and on round 57 Lemmas B, C (rederived, round 57 itself has no audit); Theorems A, C executed with an adversarial weak-majority selector on three total relations; exact optimum of two-batch algorithms on the pointer family for n <= 4 (13/49, 19/49 at n = 3; 29/225, 43/225 at n = 4) below the bound; four MINOR | round 57 (HARDNESS_MAGNIFICATION_WEAK_PIGEON_TWO_ROUND_CHATGPT.md), on which Theorem E, its trace extension and two remarks depend |
| 31an | MONOTONE_HYPERPLANE_MINMAX_EXPERIMENTS_AND_SLACK_CHATGPT.md (ChatGPT round 31, 114 lines: lattice min-max formulation and exact formulas for d0, d; numerical table of Section 2; Section 3 synchronization obstruction (A), (B) with the gates v_i; Section 4 certificate-slack inequalities and (C)) | done (Sections 1, 3, 4; Section 2 data NOT reproducible: rank31_reproduction.zip is not in the repository) | 2026-12-15 | blob c42973065e before the auditor revision, HEAD 24a5ce5 | run 248: no gap found in Sections 1, 3, 4; (B) conditional on the round-25 fixed-added-coordinate theorem (unaudited); d0 and d formulas equal brute force on small matrices; slack inequalities checked over all certificates (8000 cases); pointwise bound of (A) needs r > 2304, (A) itself holds numerically from r = 64; four MINOR; Section 2 unverified data | audit the round-25 file MONOTONE_SPRINKLING_APPROXIMATION_GATEWISE_OBSTRUCTIONS_CHATGPT.md and the round-30 file MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK_CHATGPT.md; ask the owner for the reproduction archive of Section 2 |
| 31ao | MONOTONE_HYPERPLANE_OUTPUT_CERTIFICATE_TRUNCATION_CHATGPT.md (ChatGPT round 28, 115 lines: gatewise short-certificate truncation g_lo, g_hi and bound (2); adaptive certified-pivot theorem (3); threshold obstruction; exact-query obstruction) | done (Sections 1 to 5; Bazzi's paper not opened) | 2026-12-15 | blob 44def2f9c4 before the auditor revision, HEAD 3a40200 | run 249: no gap found, (2) and (3) conditional on Bazzi's theorem and on the round-22/23 matrix properties; gatewise families = semantic truncations on 400 random DAGs, (1) on 384,000 edges; d0 = 2A/r and B <= 4 (quoted from the unaudited round 27) confirmed exactly; theorem of Section 3 exact (epsilon = 0) with independent masks, T = t-q-1 sharp on a 5-wise matrix; four MINOR | round 27 (MONOTONE_HYPERPLANE_CONDITIONAL_PIVOTAL_INFORMATION_CHATGPT.md) has no audit; exact statement of Bazzi's theorem |
| 31ap | MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER_CHATGPT.md (ChatGPT round 16, 115 lines: sparse-strip simulation (1) by colour recursion; fractional bound Lambda_S(g_D) <= D/w; transfer (4) -> (5); NOT count; finite check) | done (Sections 1 to 5; application to round-14 criterion (5) by reading only) | 2026-12-15 | blob 2dda6a74d3 before the auditor revision, HEAD 3a40200 | run 249: no gap found; construction 1b + 1c executed with guards and two dual-rail formulas on the whole cube (168 functions on 4 variables, random on 5), promise statement on 826,560 cases, both warnings confirmed by controls, Section 5 count 383,040 reproduced, identities of Sections 2, 4 and the arithmetic of w(n, D) checked; three MINOR | round-14 file (criterion (5)); a gate-list implementation measuring the size bound |
| 31aq | MONOTONE_HYPERPLANE_CONDITIONAL_PIVOTAL_INFORMATION_CHATGPT.md (ChatGPT round 27, 130 lines: exact size-bias identity d0 = 2A/r, B <= 4; selected-coordinate KL charge and (4), (5), (6); adaptive raw-query bound (8); edit-cost bound (10); linear-information obstruction (11); gatewise set algebra) | done (Sections 1 to 6; matrix hypotheses and round 26 not audited) | 2026-12-15 | blob 31ae7e3d32 before the auditor revision, HEAD 5e57c9d | run 250: no gap found; (1), (7), (5), (6), (8), (10) checked exactly at fixed p on small matrices, zero information of the first t-|V| adaptive queries with a control at T+1, decoder logic of Section 5, set algebra; five MINOR (B <= 3 in fact; r/16 property follows from the weight hypothesis) | round-26 interface; (8) on a matrix with t > 3; definition of the success event in rounds 22/23 |
| 31ar | MONOTONE_SPRINKLING_APPROXIMATION_GATEWISE_OBSTRUCTIONS_CHATGPT.md (ChatGPT round 25, 128 lines: fixed-added-coordinate sprinkling theorem (1); input-layer missed-pivot obstruction (2), (3); exact-representation obstruction; non-compositionality examples; contextual hybrid identity (4) to (6); common-strip identities) | done (Sections 1 to 6; (1) conditional on the matrix hypotheses and on the round-24 argument, reread for the interface) | 2026-12-15 | blob 1504c9db53 before the auditor revision, HEAD 5e57c9d | run 250: no gap found; independence given e = i with control, (2), (3), obstruction on 3000 compositions, Section 4 values exact, (4) = (5) and (6) with telescoping on random DAGs, strip identities; four MINOR | uniform-in-e success bound in rounds 22/23; Monte Carlo instance of (1) |
| 31as | HARDNESS_MAGNIFICATION_WEAK_PIGEON_TWO_ROUND_CHATGPT.md (ChatGPT round 57, 125 lines: Theorem A nonadaptive lower bound with point swap; two-batch negative control; Lemmas B, C; Theorem D and D1, D2; Theorem E trace principle; OWF characterisation via distributional inversion) | done (Sections 2 to 5; Section 1 literature and the cited theorems (PRP from OWF, Impagliazzo-Luby, BPP in PH) not read) | 2026-12-15 | blob 220d71fb1f before the auditor revision, HEAD 5e57c9d | run 250: no gap found; polynomial-time parts conditional on P = NP as stated, Section 5 on the cited theorems; Theorem A exhaustive for n = 2, negative control run at n+1 = 15, Lemma C tight, toy Theorem D, (2), (3) exact; six MINOR | exact statement of Impagliazzo-Luby and of the round-56 PRP; round-54 PH predicate; interface with round 58 (row 31am) |
| 31at | MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK_CHATGPT.md (ChatGPT round 30, 131 lines: limits of junta theorems on the mask law; sharp two-block gate that is no narrow strip; coarse gate without short certificates; coarse gate with lower bound (1) against polylog-width DNF/CNF; exact boundary identity (2); common-chain crossing ranks, identity (3), signed replacement theorem (4)) | done (Sections 1 to 5; (1) conditional on Bazzi's theorem, not read, and on the matrix hypotheses) | 2026-12-15 | blob 58278d9056 before the auditor revision, HEAD 0cdc64f | run 251: no gap found; density transfer, strip width by brute force, covariance bound, certificate sizes, DNF/CNF derivative inequalities, (2) with control, (3) and (4) chain by chain on DAGs with fan-out, all exact; five MINOR | numerical instance of (1); Bazzi for CNF and after thinning; whether E[M0+M1] is bounded anywhere in later rounds |
| 31au | HARDNESS_MAGNIFICATION_TIME_HIERARCHY_ORACLE_ELIMINATION_CHATGPT.md (ChatGPT round 47, 116 lines: Theorem I elimination of large-query oracle-independent reductions; Theorem II one subexponential-time adversarial oracle for a tally hierarchy language; Theorem III affine-query Fourier obstruction; Section 5 tally diagnostic; Theorem IV masked partial MCSP under P = NP) | done (Theorems I to IV; Section 5 as a sketch; Section 1 literature not opened) | 2026-12-15 | blob 3421c4fb35 before the auditor revision, HEAD 5c241db | run 251: no gap found; Theorem IV conditional on P = NP as stated; encoding and arity arithmetic, Fourier bound exact at M = 6, masked dyadic merge against brute force with negative control; six MINOR (M_e must be the least admissible M for A to be decidable) | oracle-gate size convention of MMW; Hirahara-Watanabe Lemma 4.1 against Theorem I; written proof of the Section 5 PH membership |
| 31av | MONOTONE_HYPERPLANE_BIDIRECTIONAL_ADAPTIVE_SPRINKLING_CHATGPT.md (ChatGPT round 29, 124 lines: density shifts (1); adaptive bidirectional certificate coverage theorem (2); crossed evaluations of a mixed circuit; signed simultaneous guard replacement (3); combination (4) with round 28; pointwise example against polyloglog two-sided repair with average discrepancy O(1/r)) | done (Sections 1 to 6; Section 5 conditional on Bazzi's theorem through round 28, not read; matrix hypotheses of rounds 22/23) | 2026-12-15 | blob 9122301655 before the auditor revision, HEAD 814bb23 | run 252: no gap found; four shifts of (1) exact, saturation steps of Sections 2 and 4 with controls, Section 3 exhaustive, Section 6 thresholds and certificates exact; round-20 proof reread for one ignored coordinate; five MINOR | exact Pr_Q0[covered critical] against 16 eta on a small matrix; simulation of d0 for the Section 6 function; uses of (3) with certificate bounds only at gap states |
| 31aw | HARDNESS_MAGNIFICATION_QUERY_TRANSCRIPT_OWF_EQUIVALENCE_CHATGPT.md (ChatGPT round 56, 120 lines: Theorem A robust transcript labeling in PromiseAM and PromisecoAM, Corollary A1; Theorem B samplable constant-advantage subquadratic-query hardness iff OWF; Corollaries B1, B2) | done (Sections 2 to 6; Theorem B and A1 conditional on HILL, GGM, Luby-Rackoff, Yao, BHZ, not read; Section 1 literature not opened) | 2026-12-15 | blob 3111f84a01 before the auditor revision, HEAD 54d9509 | run 252: no gap found; Theorem A verifier on a toy class with control, exact optimum over adaptive strategies against a random permutation, inversion predictor against an adversarial inverter over all query lists; five MINOR | exact statement of Yao's amplification and of forward-query PRP security at domain 2^(2 lambda); round-54 Lemma F against q0 |
| 31ax | MONOTONE_HYPERPLANE_PROBE_ROBUSTNESS_MINOR_COMPLETION_CHATGPT.md (ChatGPT round 23, 130 lines: fixed-probe strip theorem (1) with ordered or shallow completions; local cofactor / pivotal-family theorem (2); block-Toeplitz matrix containing a given matroid as a minor, (a) to (d); uniform P family with inherited NOT-budget bound; source of the round-22/23 matrix hypotheses of rows 31ao, 31aq, 31ar, 31av) | done (Sections 1 to 5; alternative (ii) of Section 2 conditional on the imported AC0 limited-independence theorem, not read; Section 5 conditional on round 18; Section 6 not audited) | 2026-12-15 | blob 27d0584ebb before the auditor revision, HEAD a4366ca | run 253: no gap found; strip matching inequality on 120 tests with control, Section 3 inequalities exact on a toy matrix (t = 3), Toeplitz uniformity and the three dependency cases exhaustive on toy shapes, minor identity; seven MINOR | prefix-deficit bound under a (t-m)-wise independent mask after conditioning on B (simulation); exact statement of the AC0 theorem at depth o(log r / log log r); a block-Toeplitz instance with m >= 256 |
| 31ay | MONOTONE_SPRINKLING_COMMON_AMORTIZATION_SEPARATOR_CHATGPT.md (ChatGPT round 26, 126 lines: separator bound (2) by boundary truth tables, treewidth corollary (3), negative control for O(b), envelope lemma (a), (b), mixed-direction hybrid with positive switching cost 5L/(8r)) | done (Sections 1 to 6; scalar-approximant paragraph of Section 3 read only; Section 7 not audited) | 2026-12-15 | blob aba0f43fac before the auditor revision, HEAD 61997e0 | run 253: no gap found, conditional only on the matrix hypotheses and on round 23 (2) (row 31ax); reconstruction from boundary tables implemented literally on 400 random DAGs with control; centroid bag; exact values of Section 6 recomputed without round 25; five MINOR | scalar-approximant paragraph against round 25, Section 1; end-to-end instance of (2) with explicit constants |
| 31az | HARDNESS_MAGNIFICATION_REACHABLE_STATE_DISPLACEMENT_CHATGPT.md (ChatGPT round 46, 120 lines: complete invariant (1) of a deterministic bottom-up strategy, succinct lift iff NP in P/poly (2), round-45 family cheap on reached states (4), black-box query barrier, AC0 sketch bound (5) for Hamming-gap MCSP) | done (Sections 2, 3, 4, 6; Section 5, a literature assessment, and Section 7 not audited) | 2026-12-15 | blob 852d2cad84 before the auditor revision, HEAD ee38b44 | run 254: no gap found, Section 6 conditional on Boppana and Braverman (not read); (3) rederived without round 45; toy strategies with a restriction-closed measure, query coupling, k-wise independence exhaustive over GF(16), shell counting exact, hybrid influence inequality exact; six MINOR | Section 5 against Atserias-Muller and MMW; Braverman exponent for the quasipolynomial extension |
| 31ba | HARDNESS_MAGNIFICATION_OBDD_STREAMING_JET_SKETCH_CHATGPT.md (ChatGPT round 52, 121 lines: Theorem A one-pass k-CNF recovery, Theorem B width-2 OBDD reconstruction through read-once formulas, Lemma C generic jet rank, Theorem D truncated cut ranks from jets of order <= 2w, Theorem E ROABP reconstruction from jets of order <= 2w+1, order search in 4^n poly(n) time and polynomial space) | done (Sections 2 to 6; Sections 1, 7, 8 and the round-51 family not audited) | 2026-12-15 | blob 259df79c63 before the auditor revision, HEAD ee38b44 | run 254: no gap found; Theorem B conditional on Shpilka-Volkovich 5.9 and Minahan-Volkovich 1, 2 (not read); Theorems D and E confirmed exactly over Q (2688 cuts, 8704 evaluations, controls), Lemma C also in characteristic 2, Algorithm 2 against Algorithm 1; six MINOR | the imported statements; Step 2 with a real hitting set; Theorem D with w = 3, n >= 10 |
| 31bb | HARDNESS_MAGNIFICATION_GLOBAL_LOCAL_GAP_CONSTRUCTIVE_DISJ_CHATGPT.md (ChatGPT round 50, 123 lines: Theorem A hard table by PH prefix search, Corollaries A1, A2; Theorem B counting bound (3) for random-suffix encodings; shared-witness trilemma, Theorem C; Theorems D, E succinct refuters for streaming DISJ imply P != NP / NP not in P/poly; Proposition F small-state collisions; free-transition prefix trie) | done (Sections 1 to 4, 6, 7; literature statements of HLO and CJSW not opened; Sections 5, 8 not audited) | 2026-12-15 | blob 83efcb138f before the auditor revision, HEAD f60a0a5 | run 255: no gap found; Theorems D, E conditional on the time and space of the online merge on a one-pass machine (logic of the merge checked, resources not); prefix search = first hard table, (3) exact with control, three readings of Theorem C, Proposition F with explicit circuits (<= 6r + 4n + 10 gates), prefix trie and merge stack exhaustive on toy sizes; six MINOR | HLO Definition 15 and Lemma 46; one-pass implementation within O(M b(n)) time (MMW Theorem 1.2); CJSW Theorem 1.4 against Theorem D |
| 31bc | HARDNESS_MAGNIFICATION_FULL_MERGE_CIRCULARITY_CHATGPT.md (ChatGPT round 45, 130 lines: Theorem A CAN in FP/poly iff NP in P/poly; Theorem B FEAS in P/poly iff NP in P/poly with F = H AND phi and counting advice; choice invariance lemma; union-of-reachable-states trap) | done (Sections 4, 5, 6; Sections 2, 3 literature tables not audited, no paper opened; Section 7 not audited) | 2026-12-15 | blob 24fe9cc76c before the auditor revision, HEAD f60a0a5 | run 255: no gap found; Theorem B on a toy instance for all 172 hard H and 14 formulas with control, restriction lemma exhaustive, counting constants C = 8, B = 16 explicit, choice invariance on 4 tree shapes with control, union trap for all 1796 pairs; six MINOR | Section 2 against MMW, OPS, CHMY; Section 3 against CHOPRS; Theorem A with real circuit encodings |
| 31bd | HARDNESS_MAGNIFICATION_SECRET_SHARING_MASK_LEAKAGE_CHATGPT.md (ChatGPT round 48, 135 lines: Lemma A syndrome recovery of a secret function from the linear sharing mask; Theorem B joint relative Kolmogorov and circuit lower bound for the mask; Theorem C full support implies conjunction; both constant totalizations hard; Proposition D free instance-specific mask oracle; Proposition E short seeds) | done (Sections 2 to 7; Section 1, the report on Hirahara TR22-119, not audited, no paper opened; Section 8 not audited) | 2026-12-15 | blob d642b0e92b before the auditor revision, HEAD 08d4c85 | run 256: no gap found; Theorem B conditional on the quoted parameter regime and on the quoted form of the decoder of Hirahara Lemma 8.1; Lemma A exact on 12234 toy recoveries with control, Theorem C exhaustive on 44606 small linear schemes with control, Proposition D completion built on 327 toy instances; five MINOR (the count 'm t copies' of Proposition D needs design sets shared by all formulas) | Hirahara Lemma 8.1, Lemma 8.3, Theorem 8.5 (parameters, decoder); is the NW design shared across formulas; is the published sharing linear in (b, r) |
| 31be | HARDNESS_MAGNIFICATION_CORE_AUDIT_EXACT_BOOLEAN_SYNTHESIS_CHATGPT.md (ChatGPT round 61, 136 lines: self-audit of rounds 53, 58, 60; Lemma A Boolean-grid whitebox PIT for sums of ROABPs; nonadaptive three-query control; Theorem B exact two-AND-layer synthesis formula; Theorem C family F_d = det(A diag(x) A^T) with top-symbol cost d-1 and exact AND count >= ceil(d(d+1)/4)) | done (Sections 4, 5 and the new observation of Section 3 with tests; Lemma A by reasoning only; the assessments of rounds 53, 58, 60, Sections 1 and 6 not audited) | 2026-12-15 | blob 46a4231fe0 before the auditor revision, HEAD 08d4c85 | run 256: no gap found; Theorem B = direct search for n = 3 (256 functions), identities (2), (3) for d = 2..5, no constant Boolean difference for d = 3, 4, 5 exhaustive with controls, normal form on 3000 random circuits, d = 4 data reproduced; six MINOR; the note's 'audit passed' verdicts on rounds 53, 58, 60 are not confirmed | Theorem B for n = 4 with a non-decomposable W; implement Lemma A with the audit of round 53; exact AND count of F_3 |
| 31bf | HARDNESS_MAGNIFICATION_OBDD_DETERMINISTIC_BALANCED_MERGE_CHATGPT.md (ChatGPT round 53, 136 lines: Lemma A truncated cut rank of a constant sum of ROABPs by a whitebox identity test; Lemma B good-path search in 4^k poly(n); Theorem C balanced split, reset to w^2 terms; Theorem D one-pass reconstruction in M poly(n) time and poly(n) space; Theorem E DISJ; Section 7 jet sketch; two counterexamples) | done (Sections 2 to 6, 8 with tests; Section 7 by reasoning, one identity tested; Section 1 not audited, GKST not read: fetch refused) | 2026-12-15 | blob d282c12719 before the auditor revision, HEAD da881e9 | run 257: no gap found; conditional on a whitebox identity test (GKST 3.2, not read, or round 61 Lemma A: proof checked, implementation = brute force for c <= 3); toy pipeline exact on 138 hidden-order OBDDs (n <= 8, w <= 4) with the invariants at every node; forced bad cut of Section 8 exact; controls off the promise; seven MINOR | GKST 3.2 with web access; union bound and bit lengths of Section 7; success off the promise does not certify width |
| 31bg | UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER_CHATGPT.md (ChatGPT round 74, 140 lines: Lemma A count cut rank bounds residual states; Lemma B one generator for unknown-order read-once programs of width 2^(u^(1/4)); Theorem C oblivious sampler for low cut rank plus sparsely interacting residual; Theorem D Cauchy quadratic count with full cross rank at every cut of every restriction, no decomposition) | done (Sections 2 to 5 with tests; Section 1, the JavaScript tests of Section 6 and the Decision not audited; RSV not read: fetch refused) | 2026-12-15 | blob 06e620c8e3 before the auditor revision, HEAD 345c92e | run 258: no gap found; Lemma B, Section 3 sampler and Theorem C conditional on Reingold, Steinke, Vadhan Theorem 7.1 as quoted; Lemma A, mask argument, Theorem D (i), (ii), (iii) rederived and tested over Q with controls; five MINOR (asymptotic only: with constants 1 the seed is below u from u >= 2^80, n >= 2^240) | RSV Theorem 7.1 and Appendix C with web access (seed, error notion, time); round-73 definition of live incidence; the transfer in which the sampler would be used |
| 31bh | HARDNESS_MAGNIFICATION_DISJ_QUANTIFIER_AND_FAST_FORWARD_CHATGPT.md (ChatGPT round 51, 146 lines: Lemma 1, Theorem A U_b implies NP not in QP; Theorem B fixed-k quantifier equivalence, Corollary B1; Theorem C linear Horner sketch with free decoder; Lemma 2 width-three OBDD intersection; Lemma 3 fast-forwarding; Theorem D linear W3DISJ streaming iff NP in P/poly; Theorem E PSPACE-complete state prediction) | done (Sections 2 to 6; Theorem C, Lemmas 2, 3, state computation of Theorem D with tests, the rest by reasoning; literature of Sections 1, 5 not opened; Section 7 not audited) | 2026-12-15 | blob 2b6faab2b1 before the auditor revision, HEAD 345c92e | run 258: no gap found; Lemma 3 exact on 300 instances (201 singular A) with control, Lemma 2 exact on 60 formulas, Theorem C on a toy family; Theorem B uses the round-50 definition without efficient generator; five MINOR | CJSW and MMW statements (not opened); toy end-to-end decoder of Theorem D (i) -> (ii) not run; Section 7 |
| 31bi | UNIFORM_ACC_BLOCK_MODULE_AND_QUADRATIC_ISOTROPIC_FIBERS_CHATGPT.md (ChatGPT round 72, 148 lines: Lemma A fiber-to-sampler; Theorem B block-separable modular sums with a row module of polynomial size; Theorem C global quadratic parity gates of rank <= n^alpha, alpha < 1/3, by disjoint isotropic directions; Proposition D bijective quadratic output vector) | done (Sections 2 to 5; Theorem B steps 2 to 4, Theorem C, Proposition D with tests, Lemma A and the PH bookkeeping by reasoning; Santhanam Theorems 21, 42 and round 71 not opened; Sections 1, 6, 7 not audited) | 2026-12-15 | blob 7815356d19 before the auditor revision, HEAD 5c389d9 | run 259: no gap found, conditional on Santhanam Theorems 21, 42; Theorem C exhaustive for n = 16, 18 with control; Theorem B invariance on 6 instances over Z_6 with control; six MINOR (one wording slip: 'increases by at least two' means 'doubles') | Santhanam Theorems 21, 42 exact hypotheses; the mask of round 71 Section 5 when round 71 is audited |
| 31bj | UNIFORM_ACC_GATEWISE_SPARSE_MOD_LOW_WEIGHT_SAMPLING_CHATGPT.md (ChatGPT round 76, 149 lines: Lemma A product-functional low-weight lemma; Lemma B rank-one expansion of affine modular tests including moduli divisible by the field characteristic; Theorem C low-weight witness under gatewise vertex covers and a low-degree decoder; Theorem D descriptor-oblivious sampler for gatewise sparse interaction graphs; Section 6 equivalence of universal low-weight hitting with AND lower bounds) | done (Sections 2 to 6; Lemmas A, B, Theorem C, Theorem D step 3 with tests, Section 6 by reasoning; Santhanam Theorem 21 and the literature not opened; Sections 1, 7, 8 not audited) | 2026-12-15 | blob bf3987986b before the auditor revision, HEAD 5c389d9 | run 259: no gap found; Lemmas A, B, Theorems C, D self-contained, uniform consequence conditional on Santhanam Theorem 21; Lemma A adversarially on 144 families (tight for AND over F_3), Lemma B on 156 explicit expansions for 13 pairs (q, m); six MINOR (Theorem D holds for every nonzero member; asymptotic only, n >= 2^100) | Santhanam Theorem 21; end-to-end Section 4 with q = 2, m = 6 over F_4 on a family built to vanish on low weights |
| 31bk | UNIFORM_SYM_SAMPLING_LOCAL_DIFFERENCES_AND_COUNTING_BARRIER_CHATGPT.md (ChatGPT round 73, 150 lines: Theorem A short-seed diagonalisation transfer for a full-class succinct SYM+ sampler; Proposition B exact dense SYM+ evaluation = short-witness counting, zero-switch control; identity (1) and Theorem C guess-baseline local-difference sampler; Theorem D weighted-incidence reservoir with a W-wise independent mask; all-subsets control) | done (Sections 2 to 5; Proposition B, (1), Theorem C, Theorem D step 3 with tests, Theorem A by reasoning; Santhanam, Williams, Allender and Gore not opened (fetch of Santhanam refused); Section 6 tests and the Decision not audited) | 2026-12-15 | blob ce3265c699 before the auditor revision, HEAD c28d9cd | run 260: no gap found; Proposition B, Theorems C, D self-contained; Theorem A conditional on round 71 Theorem A (row 31bl) and on the cited uniform SYM+ compilation; literal Theorem C sampler with exact output distribution on 150 instances, step 3 expectation exact with the polynomial mask over F_8 and a control of degree W - 2; seven MINOR (asymptotic only: log2 n >= 35 to 119 with constants 1) | Allender and Gore Theorem 3.1 with Williams's parameters against the model of Section 1; Santhanam Theorem 21 and Section 6; toy version of the diagonal argument |
| 31bl | UNIFORM_ACC_SAMPLING_SPARSE_HITTING_AND_SWAP_RESTRICTIONS_CHATGPT.md (ChatGPT round 71, 159 lines: Theorem A sampling = sparse PH hitting set = short-seed generator, slot allocation; advice observation; Theorem B inverse-polynomial average evaluator suffices, precision control; Section 4 bounded modular fan-in evaluator; Theorem C sampler for C(p, d, delta, beta) by signature pair swaps, k0-wise independent mask and the AC0[p] hitting generator; Corollary D; negative controls) | done (Sections 2, 3, 5, 6; Theorem A, Theorem B, steps 2, 3 and the localisation of step 4 with tests; Section 4 and Step 1 by reasoning as sketches; Santhanam's paper not opened: fetch refused; Section 7 tests not audited) | 2026-12-15 | blob 6c257ffce4 before the auditor revision, HEAD c28d9cd | run 260: no gap found; Theorems A, B self-contained; Theorem C conditional on Santhanam Theorem 42 in the form quoted (nonuniform families, all large lengths), Corollary D also on Theorem 21; slot allocation with adversarial estimates on 3484 leaves with control, swap fibers exhaustive for n <= 12 (79650 gate-fiber pairs) with control, exact k0-wise independence over F_16 with control; seven MINOR (the Section 3 control has disagreement n^(-k), not constant; above the global literal gates the circuit is pure AC0[p]; asymptotic only: log2 n >= 60 to 124) | Santhanam Theorem 42: nonuniform? almost everywhere? density threshold, time exponent independent of depth and size; if only infinitely often or uniform, Step 4 fails as written; Theorem 21 exact hypotheses; derivation of the Section 4 time bound |
| 31bm | BARRIER_ATLAS_CHATGPT.md (ChatGPT consolidation of 2026-12-06, 196 lines: Section 1 locality model Loc_c(ACC) and DNF compilation; Section 2 Williams / Murray, Williams chain link by link with arbitrary gates of fan-in (log n)^c, NQP and NEXP not in Loc_c(ACC); Section 3 route table with 33 commit anchors; Section 4 three uniform targets after Santhanam) | done (Sections 1, 2.5 rederived with tests of the compilation; Links A to D by reasoning only, papers not opened; anchors resolved through the GitHub API; Section 3 table only spot-checked: R22, R31, R44, R58, R59; Section 4 claims attributed to Santhanam unverified) | 2026-12-16 | blob 5b7b75fb32 before the auditor revision, HEAD 333c5ac | run 261: no gap found; Section 2.5 conditional on the cited Murray, Williams fixed (k, d, m) lower bound, and the auditor derives it from that black box alone (circuit-evaluation hardwiring, exponent K^2 + 1); compilation on 300 random circuits with control; all 33 anchors exist; five MINOR (Link A locality check at the wrong scale but unused; IKW with quasi-polynomial overhead asserted; LOCAL means fan-in (log n)^c only) | the papers: Murray, Williams Theorem 1.3 exact form, easy-witness exponents, PCP address length, fan-in regime of the locality barrier (Carmosino et al. A.2); Section 3 table row by row against the audit rows of the summarised notes |
| 31bn | HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION_CHATGPT.md (ChatGPT round 62, 307 lines: Lemma 1 whitebox identity test for a constant sum of constant-width ROABPs with independent orders on the Boolean grid; Lemma 2 truncated flattening rank and skeleton; Lemma 3 order search in 4^k poly(n) time and polynomial space; Theorem 4 balanced compression to w^2 terms; Theorem 5 one-pass reconstruction in N poly(n) time and poly(n) space; Corollary DISJ; JavaScript reference implementation over F_2) | done (whole file; all lemmas rederived and tested; appendix read as code and executed; related-work citations not opened) | 2026-12-18 | blob 976173cc04 before the auditor revision, HEAD 3c31a86 | run 262: no gap found; JSON reproduced byte for byte (node v22); independent Python implementation: 180 identity tests incl. 60 planted cross-order identities with controls, 320 truncated ranks, order search against all permutations for k <= 6, the 8-variable example (minimal width 3, forced cut on no valid order), stream exact on 41 hidden-order instances; six MINOR (poly(n) is n^(O(w^6)); algorithm is sound off the promise but does not decide it; 37 of the 70 stream cases of the note are constant functions; discharges the condition of row 31bf) | a field other than F_2; a worst case for the number of distinct orders in one identity test; the cited papers (novelty paragraph) |
| 31 | ChatGPT notes in proofs/ never listed in this checklist (found by run 226: the files proofs/*_CHATGPT.md whose name does not occur in this file): 62 files (1 BARRIER_*, 1 EXTERIOR_*, 38 HARDNESS_MAGNIFICATION_*, 14 MONOTONE_*, 8 UNIFORM_*); the reliable test is: no file audits/AUDIT_<name>.md exists; MONOTONE_SPARSE_HAMMING_BALL_SIMULATION and MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER (named in old run logs, no audit file) belong here too. Two or three per run, shortest first, one sub-row 31b, 31c, ... per file; run 227: 31b, 31c, 31d done, 59 files remain; run 228: 31e, 31f done, 57 files remain; run 229: 31g, 31h done, 55 files remain; run 230: 31i done, 54 files remain; run 231: 31j done, 53 files remain; run 232: 31k done, 52 files remain; run 233: 31l done, 51 files remain; run 234: 31m done, 50 files remain; run 235: 31n done, 49 files remain; run 236: 31o, 31p done, 47 files remain; run 237: 31q, 31r done, 45 files remain; run 238: 31s, 31t done, 43 files remain; run 239: 31u, 31v done, 41 files remain (by this running count; the test "no file audits/AUDIT_<name>.md" gives 43 after run 239, the difference of two was not investigated); run 240: 31w, 31x done, 39 files remain by the running count, 42 by the file test; run 241: 31y, 31z done, 37 files remain by the running count, 40 by the file test; run 242: 31aa, 31ab done, 35 files remain by the running count, 38 by the file test; run 243: 31ac, 31ad done, 33 files remain by the running count, 36 by the file test; run 244: 31ae, 31af done, 31 files remain by the running count, 34 by the file test; run 245: 31ag, 31ah done, 29 files remain by the running count, 32 by the file test ; runs 246, 247: 31ai to 31al done; run 248: 31am, 31an done, 26 files remain by the file test; run 249: 31ao, 31ap done, 24 files remain by the file test; run 250: 31aq, 31ar, 31as done, 21 files remain by the file test; run 251: 31at, 31au done, 19 files remain by the file test; run 252: 31av, 31aw done, 17 files remain by the file test; runs 253, 254: 31ax to 31ba done; run 255: 31bb, 31bc done, 11 files remain by the file test; run 256: 31bd, 31be done, 9 files remain by the file test; run 257: 31bf done, 8 files remain by the file test; run 258: 31bg, 31bh done, 6 files remain by the file test; runs 259, 260: 31bi to 31bl done; run 261: 31bm done, 1 ChatGPT note remains by the file test (HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION) | done (complete since run 262 by the file test; marked in run 288) | | | | several are status or programme notes: audit only the parts that claim a proof |
| 29 | papers/upper_bounds_Qp.tex against R034_GENERALIZATION_01.md and R034_GENERALIZATION_CLAUDE_01.md (and the other manuscripts in papers/ not listed above: every manuscript of papers/ now has its own row or audit file) | done | 2026-12-18 | blob 27847f48ee before the auditor revision (run 263) | gap repaired: Theorems 1, 3, 4, Proposition 2 (the upper bounds) no gap found, literal constructions expanded for 7 <= p <= 31 (Theorem 3 also p = 43), Theorem 4 arithmetic only; unit clauses of Theorems 10, 11 false as worded when l, resp. L, meets {x, y} (hypotheses added; row bounds true); false sentence 'Groups U, V' and uncovered full-W-set case in the proof of Theorem 9 (repair is in the notes); stale false summary sentence 'mixed case open, at most 1'; seven MINOR | rederive Theorem 8 from the manuscript alone (most compressed proof); support lemma with x not in L_X at p = 7; SAT statements of Section 3 never reproduced; PDF not rebuilt; Theorem 4 block list only through the notes (spokes are not defined in the manuscript) |

## Run log

- 2026-11-30, run 1: items 1 to 3. No GAP or ERROR. Proof files touched by
  the auditor: BASIC_IDENTITIES.md, FPT_STEP1_CLUSTERING.md (appended
  "Auditor revision" sections). Scripts: audits/scripts/audit_basic_dp.py,
  audits/scripts/audit_fpt_step1.py. Setup note: the add_repo tool was not
  available in the session; the repository was already cloned with push
  access.
- 2026-11-30, run 2: items 4, 5 and 6. No GAP or ERROR. Proof files touched by
  the auditor: FPT_STEP4_ALTERNATIVE.md, FPT_STEP5_EXTENSION.md (appended
  "Auditor revision"). Scripts: audits/scripts/audit_fpt_step3_4alt.py,
  audits/scripts/audit_fpt_step5.py. Setup note: the clone
  starts on a detached HEAD at origin/main and local main is behind; run
  'git checkout main && git merge --ff-only origin/main' first.
- 2026-11-30, run 3: items 8 and 7 (8 first, because 7 and the time bound
  of item 6 depend on it). No GAP or ERROR. Files touched by the auditor:
  proofs/FPT_STEP4_PROJECTION.md and papers/fpt_theorem.tex (appended
  "Auditor revision"). Scripts: audits/scripts/audit_fpt_step4_projection.py,
  audits/scripts/audit_fpt_paper.py. The time bound of item 6 with the
  two-stage family is no longer conditional: it follows from P3 applied
  twice. Setup note: this run started on main, up to date; compile LaTeX
  with -output-directory outside the repository.
- 2026-11-30, run 4: items 9 and 10. No GAP or ERROR. Proof file touched by
  the auditor: proofs/HALF_DIMENSION.md (appended "Auditor revision",
  annotations only). Scripts: audits/scripts/audit_half_dimension.py,
  audits/scripts/audit_rank_gap_decoding.py. Setup note: detached HEAD at
  start again; add_repo not available; push access worked as before.
  Hint for big instances: do Gaussian elimination on Python sets of
  monomials, not on million-bit integers.
- 2026-11-30, run 5: items 11, 12 and 13 (three short files). No GAP; one
  ERROR in Remark 2 of ADDITIVITY_HIGH_RANK.md (not used elsewhere),
  corrected; short entries appended to AUDIT.md, CHANGELOG.md and
  THEOREM_REGISTRY.md. Proof files touched by the auditor: LOW_RANK_REPRESENTATIVE.md,
  KERNEL_SUPPORT_RANK.md, ADDITIVITY_HIGH_RANK.md (appended "Auditor
  revision", remarks only). Scripts: audits/scripts/audit_r002_r003_r028.py
  (65 s), audits/scripts/audit_T_affine_nonsingular.c (85 s for r = 4).
  Checklist extended with items 22 to 25 (proof files present in proofs/
  that were not listed). Setup note: detached HEAD at start; add_repo not
  available; the web search tool returned links without text.
- 2026-11-30, run 6: items 14 and 15. No GAP or ERROR. Proof files touched by
  the auditor: PROBE_GADGET.md, DIRECT_SUM_2C5.md (appended "Auditor
  revision", remarks only). Scripts: audits/scripts/audit_probe_gadget.py
  (5 s), audits/scripts/audit_2c5_sec2_3.py (1 s). Setup notes: the clone
  is SHALLOW (depth 50) and local main is stale and looks "unrelated" to
  origin/main: start with 'git checkout -B main origin/main' (nothing local
  is lost in a fresh clone). Because of the shallow history, 'git log -1 --
  <file>' returns the boundary commit for old files; from this run on the
  audit files record the git blob hash of the audited file ('git
  hash-object <file>'), which is the reliable way to detect a later change
  ('git diff <audit commit> HEAD -- <file>' also works within the depth).
  New proof files have appeared since the checklist was extended
  (INVARIANT_LOWER_BOUND.md, R034_GENERALIZATION_02 to 04,
  R034_TWO_ROW_COMPATIBILITY_02.md, R034_TWO_ROW_EQUALITY_OBSTRUCTION.md,
  HARDNESS_ROUTE_NOTES.md, LOWER_BOUND_METHODS_NOTES.md, the .tex files in
  proofs/): they fall under item 26.
- 2026-11-30, run 7: item 16 only (long). No GAP or ERROR in the hand part.
  Proof file touched by the auditor: DIRECT_SUM_2C5.md (second "Auditor
  revision", clarifications only). Scripts: audits/scripts/audit_2c5_data.c
  (19 s, writes the list of killers used by the others),
  audit_2c5_sec4_9.py, audit_2c5_stab_orbits.py,
  audit_2c5_dim6_firstorder.py, audit_2c5_sec7_convention.py (run from
  experiments/a-strength). Setup: detached HEAD, 'git checkout -B main
  origin/main'; add_repo not available; fetch showed a forced update of the
  remote-tracking ref only (shallow clone). Next: item 17.
- 2026-11-30, run 8: items 17, 18 and 19 (three short notes of the
  suspended counting direction, no registry rows). No GAP or ERROR. Proof
  file touched by the auditor: COUNTING_CUT_LIFT.md (appended "Auditor
  revision": pointer only). Script: audits/scripts/audit_counting_notes.py
  (0.4 s). Setup: detached HEAD, 'git checkout -B main origin/main';
  add_repo not available. Next: item 20 (FPT_SUMMARY.md and
  FPT_REFEREE_NOTES.md against the audited steps; state the estimate
  <= f(t) + n noted under item 8).
- 2026-11-30, run 9: items 20, 21 and 22a (item 22 split into 22a, 22b,
  22c; items 27 and 28 added for the two manuscripts in papers/ not yet
  listed). No GAP or ERROR. Files touched by the auditor:
  proofs/FPT_REFEREE_NOTES.md, proofs/R006_SHARP_FORCING.md (appended
  "Auditor revision", remarks only), papers/paper_I.tex (comment after
  \end{document}). Scripts: audits/scripts/audit_fpt_summary_paper_I.py
  (2 s), audits/scripts/audit_r006_reverse_chain.py (15 s). The estimate
  noted under item 8 is already proved in FPT_STEP5_EXTENSION.md section 5.
  Setup: detached HEAD, 'git checkout -B main origin/main'; add_repo not
  available; pdflatex available. Next: item 22b (R007; long, probably one
  run by itself: gate rigidity and the relative-to-global conversion are
  the places to attack).
- 2026-11-30, run 10: items 22b and 22c. No GAP or ERROR. Proof files
  touched by the auditor: R007_LINEAR_HARDNESS.md,
  HARD02_CLIQUE_HARDNESS.md (appended "Auditor revision", reading notes
  only). Scripts: audits/scripts/audit_r007.py (1.3 s; forward direction of
  R007 Theorem 3 on the full construction with 58 and 114 variables),
  audits/scripts/audit_hard02.py (13 s). Setup: detached HEAD,
  'git checkout -B main origin/main'; add_repo not available. Next: item 23.
- 2026-12-04, run 11: item 23 (four short files). No GAP; one ERROR (a
  count in the frozen working note Q3_CASE_54.md section 2, used nowhere),
  annotated; short entries appended to AUDIT.md and CHANGELOG.md. Proof
  files touched by the auditor: GRAPH_STRENGTH_MOD_IDEAL.md,
  Q3_CASE_54.md, Q3_STRENGTH_STATUS.md (appended "Auditor revision").
  Script: audits/scripts/audit_item23.py (a few seconds of CPU). Audit
  files: AUDIT_GRAPH_STRENGTH_MOD_IDEAL.md, AUDIT_R009_DEFINITION.md,
  AUDIT_Q3_NOTES.md. Setup: detached HEAD, 'git checkout -B main
  origin/main'; add_repo not available. WARNING: the wall clock of the
  sandbox is unreliable ('time' and time.time() report seconds for jobs
  that take minutes); budget by number of tool calls, and never enumerate
  2^d with d > 16 in Python. The previous run in the log is run 10 of
  2026-11-30: no auditor commits exist between that date and this run.
  Next: item 24 (EXPLICIT_LOWER_BOUNDS_PHASE_A first: LB02 is quoted by
  R009_DEFINITION.md; then PHASE_B for Theorem M = LB05, quoted by the Q3
  notes).
- 2026-12-04, run 12: items 24a and 24b (item 24 split into 24a, 24b,
  24c). No GAP or ERROR. Proof files touched by the auditor:
  EXPLICIT_LOWER_BOUNDS_PHASE_A.md, EXPLICIT_LOWER_BOUNDS_PHASE_B.md
  (appended "Auditor revision", remarks only). Script:
  audits/scripts/audit_lb_phase_ab.py (about a minute; helper functions
  mul, gamma_series, in_span, XOR, AP can be reused for Phase C). Setup:
  detached HEAD, 'git checkout -B main origin/main'; add_repo not
  available. The author-family files *_AUDIT.md next to the Phase files
  were deliberately not read. Next: item 24c, starting with
  EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md and _C_02.md (LB12 is in C_02).
- 2026-12-04, run 13: items 24c-1 and 24c-2 (Phase C files 01 and 02;
  item 24c split). No GAP or ERROR. Proof files touched by the auditor:
  EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md, EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md
  (appended "Auditor revision", clarifications only). Script:
  audits/scripts/audit_lb_phase_c_01_02.py (flag --p7 adds LB13 at p = 7;
  helpers code, mono, lb12_13 with tagged elimination can be reused for
  C_03 onward). Setup: detached HEAD, 'git checkout -B main origin/main';
  add_repo not available. Running the repository scripts in
  experiments/exterior-lb modifies a tracked __pycache__ file: restore it
  with 'git checkout -- experiments/exterior-lb/__pycache__' before
  committing. The author-family *_AUDIT.md files were not read. Next:
  item 24c-3, starting with EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md and
  _C_04.md (LB15 to LB18; C_04 is computational: re-run phase_c4_check.py
  only if cheap).
- 2026-12-04, run 14: items 24c-3 and 24c-4 (Phase C files 03 and 04).
  No GAP or ERROR. Proof file touched by the auditor:
  EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md (appended "Auditor revision", two
  remarks); C_04 untouched. Script:
  audits/scripts/audit_lb_phase_c_03_04.py (default: p = 3, fast; --p5
  adds LB15 at p = 5 for 9 spaces and LB17 at p = 5, several minutes;
  --skip15 skips the former; class Ctx, space(), eliminate() with tags
  and reduce() can be reused for C_05 onward: U of the R034 witness is
  parsed from experiments/a-strength/r332_Q3_t4_witness.txt). Setup:
  detached HEAD, 'git checkout -B main origin/main'; add_repo not
  available. Restore experiments/exterior-lb/__pycache__ after running
  repository scripts. The author-family *_AUDIT.md files were not read.
  Next: item 24c-5, starting with EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md
  (LB19 to LB21; the registry notes that the owner checked LB19, LB20)
  and _C_06.md (LB22).
- 2026-12-04, run 15: items 24c-5 and 24c-6 (Phase C files 05 and 06;
  item 24c-5 split again). No GAP or ERROR. Proof file touched by the
  auditor: EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md (appended "Auditor
  revision", one remark); C_05 untouched. Scripts:
  audits/scripts/audit_lb_phase_c_05_06.c (gcc -O2, about 6 s; generic
  helpers: elements as parity arrays over the 4096 variable masks, mul,
  comp, elimination with 128-bit tags; reusable for C_07 onward) and
  audits/scripts/audit_lb_phase_c_05_06.py. Setup: detached HEAD and a
  stale local main: 'git checkout main && git pull --rebase origin main'
  worked (equivalently 'git checkout -B main origin/main'); add_repo not
  available. The author-family *_AUDIT.md files and the repository
  scripts phase_c5_*, phase_c6_* were not read. Next: item 24c-7,
  starting with EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md (LB25, LB26: probably
  one run by itself; attack the structural lemma, the claim 'the image of
  B_{a,j} is exactly d_{a,j}', and the (rho, r) table of LB26).
- 2026-12-04, run 16: item 24c-7 (Phase C file 07 only; item split, files
  08 to 10 are now item 24c-8). No GAP or ERROR. Proof file touched by the
  auditor: EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md (appended "Auditor
  revision", one clarification and the reproduction record). Scripts:
  audits/scripts/audit_lb_phase_c_07.c (gcc -O2; about a minute; argument
  'control' runs a planted positive control on one triple) and
  audits/scripts/audit_lb_phase_c_07.py (seconds). Setup: detached HEAD,
  'git checkout -B main origin/main'; add_repo not available. Lesson: an
  unrestricted control run hit the 10 minute tool limit; always bound a
  new run with 'timeout 100'. Next: item 24c-8, starting with
  EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md and _C_09.md (LB30 is in C_09).
- 2026-12-04, run 17: items 24c-8 and 24c-9 (Phase C files 08 and 09;
  item split, file 10 is now item 24c-10). No GAP or ERROR; one MINOR
  (LB31 quotes an identity from a "previous turn": derivation supplied).
  Proof files touched by the auditor: EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md,
  _C_09.md (appended "Auditor revision", remarks only). Scripts:
  audits/scripts/audit_lb_phase_c_08.c (gcc -O2, well under a minute),
  audit_lb_phase_c_08.py, audit_lb_phase_c_09.py (argument 'orbits' runs
  the completeness test of the alternating-pencil block family for
  n = 4, 5; functions blocks(), multisets(), assemble() can be reused).
  Setup: detached HEAD, 'git checkout -B main origin/main'; add_repo not
  available; the wall clock is still unreliable. The repository scripts
  of phase_c8 and phase_c9 were not read. Next: item 24c-10
  (EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md), then item 25.
- 2026-12-04, run 18: item 24c-10 only (a discrepancy had to be traced and
  repaired). One ERROR (the archived zero-pair test of phase_c10 examines
  3 of the 7 planes of D: five counts wrong) and one GAP (ten
  dimension-three projected spaces never tested), repaired by
  audits/scripts/audit_lb_phase_c_10_dim3.py (all 22 dimension-three
  records excluded). Files touched by the auditor:
  proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md (three inline annotations and
  "Auditor revision"), experiments/exterior-lb/phase_c10/README.md (note),
  short entries in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Scripts:
  audit_lb_phase_c_10.py (about two minutes; 'brute N' and 'dump FILE'
  options), audit_lb_phase_c_10_dim3.py (about two minutes). Lessons: (1)
  comparing counts with results.txt is what exposed the error: always
  reproduce the intermediate counts, not only the final one; (2) the
  helper reduce() of the auditor scripts tests membership only, use nf()
  for a normal form modulo a subspace. Setup: detached HEAD, 'git checkout
  -B main origin/main'; add_repo not available; g++ available. Item 25
  split into 25a and 25b. Next: item 25a (R034_GENERALIZATION_01.md,
  LB34), then the first sections of 25b.
- 2026-12-04, run 19: items 25a and 25b-1 (item 25b split: sections 1 to
  4 done, 25b-2 is the rest). No GAP or ERROR; three MINOR notes. Proof
  files touched by the auditor: R034_GENERALIZATION_01.md,
  R034_GENERALIZATION_CLAUDE_01.md (appended "Auditor revision"; the
  second one is at the END of the 3300-line file and covers sections 1 to
  4 only: later parts should append their own dated section). Scripts:
  audits/scripts/audit_r034_gen_01.py (seconds; argument 'lift' adds the
  lift symmetry test; functions AB, D, J, Qrows, mul reusable for the
  LB34-based sections 28 to 34), audits/scripts/audit_r034_claude_sec1_4.py
  (arguments KP KQ; criterion R035 with solutions lambda, mu and a full
  expansion test, reusable for every later section that uses the
  criterion). Setup: detached HEAD, 'git checkout -B main origin/main';
  add_repo not available. Compile repository C programs in a scratch
  directory (r351_gen.py writes g351/tab.h relative to the cwd). Next:
  item 25b-2, sections 5 to 7.
- 2026-12-04, run 20: item 25b-2 (sections 5 to 11 of
  R034_GENERALIZATION_CLAUDE_01.md; item split, the rest is 25b-3). No GAP
  or ERROR; one MINOR wording note. Proof file touched by the auditor:
  R034_GENERALIZATION_CLAUDE_01.md (appended "Auditor revision" for
  sections 5 to 11, at the end of the file). Scripts:
  audits/scripts/audit_r034_claude_sec5_7.c (about a minute),
  audit_r034_claude_sec5_7_three.c (seconds), audit_r034_claude_sec5_7.py
  (a minute), audit_r034_claude_sec8_11.py (about two minutes; class Code
  with orbit_sum, target, check for any lambda and p, and gadget10,
  hub_spokes, rows_by_criterion are reusable for sections 12 to 16 and 35
  to 37). Setup: detached HEAD, 'git checkout -B main origin/main';
  add_repo not available. Lesson: a naive backtracking for the three-class
  problem at p = 5 did not finish; a local search found the solution in
  seconds. Next: item 25b-3, sections 12 to 14.
- 2026-12-04, run 21: item 25b-3 (sections 12 to 14 of
  R034_GENERALIZATION_CLAUDE_01.md; item split, the rest is 25b-4). No GAP
  or ERROR; one MINOR wording note. Proof file touched by the auditor:
  R034_GENERALIZATION_CLAUDE_01.md (appended "Auditor revision" for
  sections 12 to 14, at the end of the file). Script:
  audits/scripts/audit_r034_claude_sec12_14.py (modes witness, pack,
  build, tiles; functions hub_spokes with a shift, extra_hub, corrections
  = rank factorization of an invariant residual, decomposition, and a
  witness verifier for the repository JSON format: reusable for sections
  28 to 38). New directory audits/witnesses/ with three decompositions
  found as a by-product (346, 518, 656 products at p = 29, 37, 41 for
  lambda = 3; one or two fewer than R043): the research session has not
  been told except through the "Auditor revision" and the report to the
  owner. Setup: detached HEAD, 'git checkout -B main origin/main';
  add_repo not available; wall clock still unreliable. Remove
  audits/scripts/__pycache__ before committing. Next: item 25b-4,
  sections 15 to 27.
- 2026-12-04, run 22: item 25b-4 (sections 15 to 27 of
  R034_GENERALIZATION_CLAUDE_01.md; item split, the rest is 25b-5). No
  GAP; one ERROR in a data statement (section 17: at p = 29 the closed
  form covers five rows; confirmed with the author's r364.run), annotated;
  three MINOR. Short entries appended to AUDIT.md and CHANGELOG.md. Proof
  file touched by the auditor: R034_GENERALIZATION_CLAUDE_01.md (four
  inline annotations and "Auditor revision" for sections 15 to 27 at the
  end). Script: audits/scripts/audit_r034_claude_sec15_27.py (modes
  prop15, gadget16, enum16, witness22, lines26, enum25, diag23, diag24;
  enum25 11 LAM takes about four minutes, everything else under a
  minute; class XFix is reusable). Lesson: read the control flow of an
  enumeration script, not only its header: r386.py reached the fourth
  monomial only behind a 'continue' on the first three. Setup: the
  session started in the repository on a detached HEAD, 'git checkout -B
  main origin/main'; add_repo not needed. Running repository scripts
  creates experiments/a-strength/__pycache__ (untracked): remove it
  before committing. Next: item 25b-5, sections 28 to 32.
- 2026-12-04, run 23: item 25b-5 (sections 28 to 32 of
  R034_GENERALIZATION_CLAUDE_01.md; item split, the rest is 25b-6). No
  GAP; one ERROR in a description (section 29: corrections of the stored
  48-product witness), annotated; three MINOR. Short entries appended to
  AUDIT.md and CHANGELOG.md. Proof file touched by the auditor:
  R034_GENERALIZATION_CLAUDE_01.md (four inline annotations and "Auditor
  revision" for sections 28 to 32 at the end). Script:
  audits/scripts/audit_r034_claude_sec28_32.py (modes witness, lb34,
  four; seconds; bitmask monomials, class Ctx, functions lb34, expand,
  flatten_rank, kernel_dim reusable for sections 33 to 38). Only one item
  this run (many data statements). Setup: session started in the
  repository on a detached HEAD with a stale local main; worked on
  'git checkout -B audit origin/main' and pushed with 'git push origin
  HEAD:main'. No SAT solver available (pycryptosat, pysat absent). The
  research session now works on another topic (subrank, rounds 860+);
  new proof files of that topic belong to item 26. Next: item 25b-6,
  sections 33 and 34.
- 2026-12-04, run 23 (continued): item 25b-6 (sections 33, 34, R050).
  No finding. Proof file: "Auditor revision" for sections 33, 34 appended
  at the end (no inline annotation). Script:
  audits/scripts/audit_r034_claude_sec33_34.py (imports the sec28_32
  script; sets sys.dont_write_bytecode, so no __pycache__). A rebase
  conflict in CHANGELOG.md (both sides appended a line) was resolved by
  keeping both. Next: item 25b-7, sections 35 to 39.
- 2026-12-04, run 24: item 25b-7 (sections 35 to 39 of
  R034_GENERALIZATION_CLAUDE_01.md; the rest is 25b-8). No GAP or ERROR;
  one MINOR wording note. Proof file: "Auditor revision" for sections 35
  to 39 appended at the end. Script:
  audits/scripts/audit_r034_claude_sec35_39.py (functions system,
  decomposition, tile_run reusable: hub-and-spoke systems with their
  explicit corrections for any lambda). Item 29 added (manuscripts in
  papers/ not yet listed). Setup: detached HEAD, 'git checkout -B main
  origin/main'; add_repo not needed.
- 2026-12-04, run 24 (continued): item 25b-8 (sections 40 to 43). No GAP
  or ERROR; two MINOR. Proof file: one inline annotation (section 41,
  Case S) and "Auditor revision" for sections 40 to 43 at the end.
  Script: audits/scripts/audit_r034_claude_sec40_43.py (function run(p,
  lam, full): literal row criterion on orbit classes; the inner function
  covered(m0, P) accepts any list of cross monomials, so it can be reused
  for sections 44 to 60 after generalizing P' to several monomials: add
  the generators Tr(t P') instead of grounding [t m0]). The whole battery
  takes 7 minutes; p = 31 alone about 2. Next: item 25b-9, sections 44
  to 52 (R057, R058).
- 2026-12-04, run 25: item 25b-9 (sections 44 to 52 of
  R034_GENERALIZATION_CLAUDE_01.md; the rest is 25b-10). No GAP or ERROR;
  two MINOR. Proof file: one inline annotation (section 52, Step 2, case
  (2)) and "Auditor revision" for sections 44 to 52 at the end. Script:
  audits/scripts/audit_r034_claude_sec44_52.py (functions comp, grounds,
  lit_rows; the enumeration by signature groups and the component search
  from the grounded classes are reusable for sections 53 to 60, where a
  pair does not share: the statistics for 'a pair does not share' are
  already printed). Setup: session started in the repository on main, up
  to date; add_repo not available and not needed. Next: item 25b-10,
  sections 53 to 60 (R059).
- 2026-12-04, run 26: item 25b-10 (sections 53 to 60 of
  R034_GENERALIZATION_CLAUDE_01.md, R059; the rest is 25b-11). One small
  GAP, repaired (Step 1 of section 60, partner class 3: the case of types
  SA / SB was not excluded); three MINOR. Short entries appended to
  AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Proof file: three inline
  annotations (sections 56, 59, 60) and "Auditor revision" for sections
  53 to 60 at the end. Script:
  audits/scripts/audit_r034_claude_sec53_60.py (function run(p, lam):
  rows by elimination with non-yzw classes as leading coordinates, so
  the vectors of the basis with a yzw leading class span the yzw-part of
  the span; reusable for sections 62 to 82, where the proofs compute
  such spans for a monomial or binomial P' and larger P). Lesson: every
  "a nontrivial translation needs profile (2,2,0)" must be checked for
  a variable COMMON to both quartics; without a common partner it
  fails. Setup: session started in the repository on a detached HEAD
  with a stale local main, 'git checkout -B main origin/main'; add_repo
  not available and not needed. Next: item 25b-11, section 62 (R060),
  then 63 to 65.
- 2026-12-04, run 26 (continued): item 25b-11 (sections 62 to 65 and the
  Lemma of 66; the rest is 25b-12). One ERROR in an intermediate
  statement (section 63, 'Groups U, V': false when Gamma_W = W) and the
  resulting GAP in R061(a), repaired; statements unchanged. Entries
  appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Proof file:
  two inline annotations (section 63) and "Auditor revision" for
  sections 62 to 66 at the end. Scripts:
  audits/scripts/audit_r034_claude_sec62_66.c (gcc -O2; arguments p lam
  type; exhaustive over all sums P of sharing monomials in Gray code
  order, p <= 7; a few minutes per run at p = 7; the case statistics
  already separate |Gamma_W| = 1, 2, >= 3 and full W-sets, and can be
  extended to test R063 by adding the harmonic condition) and
  audit_r034_claude_sec62_66.py. Lesson: a class with a single variable
  in one group is 'private' only among classes sharing THAT variable;
  {t, u0, w} with varying w is not. Look for the same slip wherever a
  later section says 'private' or 'pairwise distinct'. Next: item
  25b-12, sections 66 to 68 (R063).
- 2026-12-04, run 27: item 25b-12 (sections 66 data, 67, 68 of
  R034_GENERALIZATION_CLAUDE_01.md, R063; the rest is 25b-13). No GAP
  or ERROR; two MINOR (unstated facts written out). R063 does not use
  the false paragraph of section 63. Proof file: "Auditor revision"
  for sections 66 to 68 appended, no inline change. Script:
  audits/scripts/audit_r034_claude_sec67_68.c (gcc -O2; arguments
  p lam GU GV k nsamp seed; about 2 microseconds per product at
  p = 11, so 2^20 pairs (A, B) per Gamma_W are cheap; reusable for a
  binomial P' after changing the grounded set). Setup: session started
  in the repository on a detached HEAD, 'git checkout -B main
  origin/main'; add_repo not available and not needed; background
  jobs die when the shell call returns: run long jobs in the
  foreground with '&' and 'wait'. Next: item 25b-13, sections 69 to
  73 (R064), and the "private" claim of section 74.
- 2026-12-04, run 28: item 25b-13 (sections 69 to 73 of
  R034_GENERALIZATION_CLAUDE_01.md, R064; the rest is 25b-14). No GAP
  or ERROR; three MINOR (remarks only). Proof file: "Auditor revision"
  for sections 69 to 73 appended, no inline change. Script:
  audits/scripts/audit_r034_claude_sec69_73.py (tests A to D; test A
  is a complete check of R064 by the rank of the linear map
  P -> Tr(P P'), under a second per prime up to 13; functions setup,
  sig, rank, rows_of are generic for any P, P' and reusable for
  sections 74 to 82: rows_of(p, canon, P, Pp) is the literal row
  count; test D builds random normal forms). Setup: session started in
  the repository on a detached HEAD, 'git checkout main' and
  'git pull --rebase origin main'; add_repo not available and not
  needed. Next: item 25b-14, sections 74 to 77 (R065).
- 2026-12-04, run 29: item 25b-14 (sections 74 to 80 of
  R034_GENERALIZATION_CLAUDE_01.md: R065, R066; the rest is 25b-15).
  R065 and the lemmas of 74, 75, 77: no gap. R066: small GAP, repaired
  (the proof assumes x, y not in L, the statement allows sx, sy in P;
  the case of exactly one of them was supplied; statement unchanged).
  Remarks: R065 holds also for |sigma| = p - 1; for eps = 1 the bound
  of section 79 is in fact 1 when |L| != 1. Entries appended to
  AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Proof file: one inline
  annotation (section 79) and "Auditor revision" for sections 74 to 80.
  Scripts: audits/scripts/audit_r034_claude_sec74_77.py (yzw_span:
  elimination with non-yzw pivots, returns the combination of
  generators for each basis vector, per group or for all generators)
  and audit_r034_claude_sec78_80.py (function check for one (L, eps);
  exhaustive at p = 5 in 80 s per lambda). Lesson: compare the range of
  the parameters in the STATEMENT (and registry row) with the range
  assumed at the start of the proof ("other than x, y"). Setup: session
  started on a detached HEAD, 'git checkout main' and fast-forward;
  add_repo not available and not needed. Next: item 25b-15, sections
  81, 82, then R067 (section 98).
- 2026-12-04, run 29 (continued): item 25b-15 (sections 81, 82). No
  GAP; one ERROR in a data sentence (sections 80, 81: 'mixed: at most 1
  row' is false at harmonic lambda; counterexample in the audit file;
  the later R067, R071 state the right bound). Inline note in section
  80, second "Auditor revision" of run 29, entry in AUDIT.md. Script:
  audits/scripts/audit_r034_claude_sec81_82.py (function kernel: formal
  dependencies of a list of labelled vectors; use it whenever a lemma
  speaks of 'every combination with vanishing non-yzw part', because
  yzw_span drops the combinations whose yzw-part is zero). A complete
  enumeration of |sigma| <= 2, |L| <= 2 at p = 7 takes 7 minutes in
  Python. Next: item 25b-16, R067 (section 98).
- 2026-12-04, run 30: item 25b-16 (sections 83 to 98; the rest is
  25b-17). R067: no gap for l not in {x, y}; small coverage GAP repaired
  (l in {x, y}: unit clause false, row bound true, auditor remark with
  proof). Entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Proof file: "Auditor revision (run 30)" appended,
  no inline change. Scripts: audits/scripts/audit_r034_claude_sec98.py
  (asserts the hand-derived spans group by group; functions same_span,
  units reusable for R068 to R071; mode xy) and
  audit_r034_claude_sec83_97.py (function rows(p, lam, prods) for any
  list of orbit products given as monomials in y, z, w). Lessons: the
  machine has 2 cores, 13 parallel jobs cost ten minutes and a timeout;
  audits/scripts/__pycache__ is TRACKED (one .pyc): do not delete it,
  set sys.dont_write_bytecode instead. Only one item this run. Setup:
  session started on a detached HEAD, 'git checkout main' and pull;
  add_repo not available and not needed. Next: item 25b-17, sections 99
  to 106.
- 2026-12-04, run 31: item 25b-17 (sections 99 to 106; the rest is
  25b-18). R069, R070: no gap. R068: false for x in L_X (hypothesis
  missing; annotated). R071: one missing subcase and the cases x or y in
  L supplied (gap repaired; unit clause needs L != {x, y}; row bound
  unchanged). Entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Proof file: two inline notes (after the statements
  of R068, R071) and "Auditor revision (run 31)" at the end. Script:
  audits/scripts/audit_r034_claude_sec99_106.py (testT: units by a
  membership test per class, generic in L; 34 s per group at p = 7,
  2.5 min for two x positions at p = 11; testX, testS: formal kernels of
  one group). Lessons: a "finite list of types" after discarding a
  special vector must still contain the type of the special case; in a
  shell line 'A && (B) & (C) & wait' the variables set in A are lost for
  C: set them on their own line. Only one item this run. Setup: session
  started on a detached HEAD, 'git checkout -B main origin/main';
  add_repo not available and not needed. Next: item 25b-18, sections 107
  to 116.
- 2026-12-05, run 32: item 25b-18 (sections 107 to 116; R034_GENERALIZATION_CLAUDE_01.md
  is now audited to its end). R073 to R076: no gap. R072: false for x in
  L_X (hypothesis missing; annotated). Conjecture of section 109 (copied in
  OPEN_PROBLEMS.md): false as worded when x, y in L; annotated. Entries
  appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Proof file: two
  inline notes and "Auditor revision (run 32)" at the end. Script:
  audits/scripts/audit_r034_claude_sec107_116.py (modes N, C, Y, K, M, D;
  about 1 600 configurations per second at p = 7; generic in the number of
  sigma). Lesson: P + P' replaces L by L symmetric-difference {x, y}; test
  every "for all L" statement on L containing x, y first. Only one item
  this run (ten sections, five results). Setup: detached HEAD at start,
  'git checkout main' then pull; add_repo not available and not needed;
  the container clock is unreliable for timing. Next: item 26 (proof files
  added later: list them with 'ls proofs' against the audits/ directory),
  then 27 to 29.
- 2026-12-05, run 33: items 26a and 26b (item 26 split; R034_GENERALIZATION_CLAUDE_01.md
  had no section after 116 at HEAD 2d72604, item 25b-19 stays open as a watch
  item). ORDER4_SUBRANK_NP_HARD_CLAUDE.md (R119) and NU_IND_NP_HARD_CLAUDE.md
  (R136): no GAP, no ERROR; "Auditor revision" remarks appended to both.
  Nothing appended to the shared files. Scripts:
  audits/scripts/audit_order4_subrank.py (27 s), audits/scripts/audit_nu_ind.py
  (4 min). Trick: <q> is a restriction of T iff for some A_1..A_k the q
  diagonal units lie in the span of the free-factor slices, so C never has
  to be enumerated. WebSearch works in the session (Bash has no network)
  but returns only links; citations were not verified.
  Queue for item 26c (proof-type files in proofs/ with no audit yet; the
  files REVIEW_*, STATUS_*, SELFCHECK_*, *_AUDIT.md, NEXT_TARGETS,
  SUBMISSION, SURVEY_PROOFREAD, CITATION_CHECK are records, not proofs):
  SUBRANK_PARAMETERIZED_CLAUDE (R210), SEGRE_SUBRANK_CLAUDE,
  BORDER_SUBRANK_ORDER3_CLAUDE, ORDER3_CONDITIONAL_CLAUDE, MMN_N4_CLAUDE,
  LEMMA_K1_CLAUDE, LEMMA_K_ACYCLIC_CLAUDE, LEMMA_K_GADGET_CLAUDE,
  ACYCLIC_REDUCTION_CLAUDE, CLAUSE_GADGET_CLAUDE, COVER_RIGIDITY_CLAUDE,
  ADDITIVITY_VALUE_CLAUDE, LEMMA_F_V2_CLAUDE, LEMMA_F_COMPLETE_CLAUDE,
  LEMMA_F_PROOF_CLAUDE, APPENDIX_B_RESTRUCTURE_CLAUDE, the short R034 files
  (R034_GENERALIZATION_02, 03, 04, ONE_COORDINATE_COVER, RANK_TWO_COMMON_DIVISOR,
  RANK_TWO_PENCIL_EXCLUSION, TWO_ROW_COORDINATE_COVERS, ZERO_PURE_LIFT_EXCLUSION,
  BLOCK_DECOMPOSITION_COUNTEREXAMPLE), VP_VNP_TRANSFER_NOTE, the five .tex
  files in proofs/, then the long ones in slices: LOWER_BOUND_PROGRAM_CLAUDE_01
  (942 lines), STATUS_ROUTE_B_CLAUDE (1553), SLICE_STRENGTH_FQ_CLAUDE (2512).
  Then items 27 to 29.
- 2026-12-05, run 34: items 26c-1 and 26c-2 (SUBRANK_PARAMETERIZED_CLAUDE R210, SEGRE_SUBRANK_CLAUDE R190 to R192):
  no GAP, no ERROR; "Auditor revision" remarks appended to both; nothing appended to the shared files. 25b-19 checked:
  no section after 116 at HEAD 54dcacd. Scripts: audits/scripts/audit_segre_subrank.c (17 s),
  audit_segre_r210.py (seconds), audit_r192_enum.py (27 s). The author's s22 scripts need pysat, numpy, scipy and do
  not run here; write independent ones. Setup as in run 33 (repository already cloned; 'git checkout -B main
  origin/main'). Next in the queue of run 33: BORDER_SUBRANK_ORDER3_CLAUDE (50 lines), ORDER3_CONDITIONAL_CLAUDE,
  MMN_N4_CLAUDE, then the rest of that list; then items 27 to 29.
- 2026-12-05, run 35: items 26c-3 and 26c-4 (BORDER_SUBRANK_ORDER3_CLAUDE: F123, F124; ORDER3_CONDITIONAL_CLAUDE: R201
  conditional): no GAP, no ERROR; "Auditor revision" remarks appended to both; nothing appended to the shared files.
  Script: audits/scripts/audit_border_order3.py (73 s; imports the builder of audit_nu_ind.py; tight_generic of that
  file asserts independent cell equations and cannot be used on supp <2,2,2>). 25b-19 checked: no section after 116
  at HEAD 353533a. Setup as in run 34. Next: MMN_N4_CLAUDE (130 lines; R215 = round 883 is the only proof; it needs
  the setup of R211: find the file defining X, Z, beta, M(x, z) first; the author's own review is
  proofs/REVIEW_R215_AGENT.md, read it only after an independent attempt), then LEMMA_K1_CLAUDE and the rest of the
  queue of run 33; then items 27 to 29.
- 2026-12-05, run 36: items 26c-5a and 26c-5b (MMN_N4_CLAUDE: R215; LEMMA_K1_CLAUDE: R207, R208). No GAP. One ERROR:
  R208 (1), first half ("with X != 0 no group can be deleted keeping B, C"), false for |supp u| = 1 (misquote of R150,
  which has the alternative "A has a zero column"); annotated with the corrected statement; short entries appended to
  AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. "Auditor revision" appended to both proof files. 25b-19 checked: no
  section after 116 at HEAD ca23ee4. Scripts: audits/scripts/audit_mmn_n4.py (about a minute; T3 enumerates the 788035
  subspaces), audit_lemma_k1.py (seconds), audit_lemma_k1.c (seconds; vacuous for K1). Setup as in run 34
  (repository already cloned; 'git checkout -B main origin/main'; add_repo not available). The setup of R211
  (X, Z, beta, M(x, z)) is in papers/subrank_complexity.tex, Theorem thm:mmn. Next: LEMMA_K_ACYCLIC_CLAUDE,
  LEMMA_K_GADGET_CLAUDE, then the rest of the queue of run 33; then items 27 to 29. Lemma F (LEMMA_F_*_CLAUDE,
  APPENDIX_B) is the black box behind most of the route B files and should be audited early, in slices.
- 2026-12-05, run 37: items 26c-6a and 26c-6b (LEMMA_K_ACYCLIC_CLAUDE, LEMMA_K_GADGET_CLAUDE: research logs of the closed
  items 18, 19). No GAP. One ERROR in an unregistered case-level note (round 928 of the gadget file: "nu >= d - 1" at d <= 4
  holds for two-cell supports only); annotated; short entries appended to AUDIT.md and CHANGELOG.md (no registry row).
  Remark: the Hall-type test of round 929 is vacuous for two-cell supports (one-line proof), F121 stands. "Auditor revision"
  appended to both proof files. 25b-19 checked: no section after 116 at HEAD 37047e9. Scripts:
  audits/scripts/audit_lemma_k_acyclic_gadget.py (modes forest, hall, census D [min one-cell groups] [dump file]; census 4
  takes several minutes), audit_lemma_k_acyclic_q3.c (33 s; complete F_2 test of Q >= 3 for supports with first dimension 4;
  reusable for any small support). Lesson: whenever a census is quoted, compare its class (two cells per group, connected)
  with the class of the statement that uses it. Setup: repository already cloned; 'git checkout -B main origin/main'; the
  fetch showed a forced update of the remote-tracking ref only (stale local ref, as in run 7). Next: ACYCLIC_REDUCTION_CLAUDE,
  CLAUSE_GADGET_CLAUDE, COVER_RIGIDITY_CLAUDE, then the rest of the queue of run 33; Lemma F files early, in slices; new
  since run 33: SUBRANK_GAIN_CLAUDE, TERM_RANK_F2_CLAUDE (R224), ADDITIVITY_VALUE_CLAUDE; then items 27 to 29.
- 2026-12-05, run 38: items 26c-7a, 26c-7b, 26c-7c (ACYCLIC_REDUCTION_CLAUDE: R218; CLAUSE_GADGET_CLAUDE: R200; COVER_RIGIDITY_CLAUDE:
  R198, R199, R202, R203; three short files). No GAP, no ERROR; wording remarks only; "Auditor revision" appended to the three
  proof files; nothing appended to the shared files. Stale count in the registry row R218 ("215/400 cyclic") noted in the audit
  file only. Scripts: audits/scripts/audit_acyclic_cover.py (modes rule, all, gadget, r198; build_with(phi, colourer) builds
  Z(phi) for any cycle colouring and returns the tuple of audit_nu_ind.build plus the attachment map; rank_span and in_span are
  a generic mod p elimination), audits/scripts/audit_clause_gadget_x.c (exact "restricts to <3>" test for a 3 x 3 x 4 tensor
  over F_p; 0.5 s at p = 7, about 30 s at p = 11; edit the cell list to reuse). Setup as in run 37 ('git checkout -B main
  origin/main'; add_repo not available). Next: ADDITIVITY_VALUE_CLAUDE, then the Lemma F files (LEMMA_F_V2, LEMMA_F_COMPLETE,
  LEMMA_F_PROOF, APPENDIX_B_RESTRUCTURE: first decide which one is the current proof and audit it in slices against Appendix B
  of papers/subrank_complexity.tex; it is the black box behind R218 (ii), condK and most route B files), then the short R034
  files, SUBRANK_GAIN_CLAUDE, TERM_RANK_F2_CLAUDE (R224), and the rest of the queue of run 33; then items 27 to 29.
- 2026-12-05, run 39: items 26c-8a and 26c-8b (ADDITIVITY_VALUE_CLAUDE: a strategy note, no proof; TERM_RANK_F2_CLAUDE: R224 to R227,
  taken before the Lemma F files because a paper draft, papers/term_rank_char2.tex, is being built on it). No GAP, no ERROR; wording
  remarks only; "Auditor revision" appended to both proof files; nothing appended to the shared files. Script:
  audits/scripts/audit_term_rank.py (modes lemmaA, cube, q1, cb, orbit, r220; all under 15 s; contains a field-generic P_d and
  Cauchy-Binet check, a brute-force "Q = 2" test for 2 x 2 x 2 tensors over F_p and F_4, and a "Q >= 2" test for 3 x 3 x 3 over F_2:
  rows (0,0), (1,1) of the flattening independent modulo rows (0,1), (1,0)). Setup as in run 37 ('git checkout -B main origin/main';
  add_repo not available). Next: papers/term_rank_char2.tex against TERM_RANK_F2_CLAUDE.md (short), then the Lemma F files
  (LEMMA_F_V2, LEMMA_F_COMPLETE, LEMMA_F_PROOF, APPENDIX_B_RESTRUCTURE: first decide which one is the current proof and audit it in
  slices against Appendix B of papers/subrank_complexity.tex), then the short R034 files, SUBRANK_GAIN_CLAUDE, R220 (lem:Qsr), and
  the rest of the queue of run 33; then items 27 to 29.
- 2026-12-05, run 40: item 26c-9 only (papers/term_rank_char2.tex against the notes; one item because ten minutes were lost
  to a non-terminating first version of my own test). No GAP, no ERROR; tex not modified; nothing appended to the shared files.
  Audit file: audits/AUDIT_term_rank_char2.md. Script: audits/scripts/audit_term_rank_paper.py (modes cb, expand, sharp, limit;
  all under 1 s; contains a signed first hyperdeterminant over F_p and an own builder of a Z(phi)-like support with a memoised
  cycle colouring). Lesson: run every new script under 'timeout 120'. Setup as in run 37 ('git checkout -B main origin/main';
  add_repo not available). WebSearch and the web-fetch agent work for citation checks. Next: the Lemma F files (LEMMA_F_V2,
  LEMMA_F_COMPLETE, LEMMA_F_PROOF, APPENDIX_B_RESTRUCTURE: first decide which one is the current proof and audit it in slices
  against Appendix B of papers/subrank_complexity.tex), then the short R034 files, SUBRANK_GAIN_CLAUDE, R220 (lem:Qsr), new
  files of rounds 963 to 965 (item 30 graph tensors, R228), and the rest of the queue of run 33; then items 27 to 29.
- 2026-12-05, run 41: item 30a only (one item: the text is dense and the test script took two iterations). Decided which Lemma F
  file is current: Appendix B of papers/subrank_complexity.tex (lines 185 to 584; LEMMA_F_COMPLETE says it is superseded by the
  appendix; LEMMA_F_PROOF is the old assembly with gap A1; LEMMA_F_V2 and APPENDIX_B_RESTRUCTURE are plans/logs, no proofs to audit
  beyond the round 904 symmetry argument, which was read and is fine). Split into slices 30a to 30d. Slice 1: no GAP, no ERROR; one
  MINOR (missing verification of the invariant in the singleton induction of B-red) recorded as a tex comment line after the proof;
  nothing appended to the shared files. Audit file: audits/AUDIT_subrank_complexity_appendixB.md. Script:
  audits/scripts/audit_lemmaF_slice1.py (modes 'pattern D cap', 'field D [cap]'; d = 3 runs in seconds with a cap of 150 supports;
  d = 4 is too slow in Python: port pair_tuples and the join to C before slice 2). Setup as in run 37 ('git checkout -B main
  origin/main'; add_repo not available). Next: slice 30b (most valuable: Lemma F is the black box of route B), then 30c, 30d, then
  the short R034 files, SUBRANK_GAIN_CLAUDE, R220 (lem:Qsr), files of rounds 963 to 970 (R228, R229), then items 27 to 29.
- 2026-12-05, run 42: item 30b only (dense text; one item). No GAP, no ERROR; four wording MINOR recorded as one tex comment line
  before Section B.5 of papers/subrank_complexity.tex (no text changed); nothing appended to the shared files. Audit file:
  audits/AUDIT_subrank_complexity_appendixB.md (pass 2). Script: audits/scripts/audit_lemmaF_slice2.py (imports slice 1; function
  tests(cells, d, bval, cval, S, is_tight) builds owners, types, admissible cells, killer picks and an end-to-end (R1) check, so
  slices 3 and 4 can add assertions there; d = 3 with 600 supports takes about one minute; d = 4 only as a sample, 'any' as fifth argument).
  Lesson: a first assertion of mine was stronger than what the paper needs and failed; the counterexample showed the paper's
  sentence is loose but harmless. Setup as in run 37 ('git checkout -B main origin/main'; add_repo not available). Next: slice
  30c (Section B.5), then 30d (assembly: B-cons, B-killsib, B-many, scheme (i) to (vi); carry-forward points at the end of pass 2
  in the audit file), then the short R034 files, SUBRANK_GAIN_CLAUDE, R220, files of rounds 963 to 972 (R228 to R230), then
  items 27 to 29.
- 2026-12-05, run 43: item 30c (Section B.5 of Appendix B: B-jcell, B-cycles, B-G1). No GAP, no ERROR; four wording MINOR recorded
  as one tex comment line before Section B.6 of papers/subrank_complexity.tex (no text changed); nothing appended to the shared
  files. Audit file: audits/AUDIT_subrank_complexity_appendixB.md (pass 3). Script: audits/scripts/audit_lemmaF_slice3.py (own
  tests(); modes 'D n', 'D n cap', 'D n 0 rk2' = only patterns with all groups of rank 2, fast and the way to reach owner cycles:
  d = 4 with 6000 supports takes one minute, so d = 5 rk2 is probably feasible after porting nothing). Useful fact found: a rank-2
  group has an i-cell iff it has a j-cell (S1). Setup as in run 37 ('git checkout -B main origin/main'; add_repo not available).
  Next: slice 30d (assembly: B-cons, B-killsib, B-many, scheme (i) to (vi); carry-forward points (1) to (6) in the audit file;
  long, take it alone), then the short R034 files, SUBRANK_GAIN_CLAUDE, R220, files of rounds 963 to 978 (R228 to R233), then
  items 27 to 29.
- 2026-12-05, run 43 (continued): item 30d split into 30d-1 (done in this run: B-many(a), B-cons, B-killsib) and 30d-2 (open:
  B-many(b),(c), final verification, scheme). No GAP, no ERROR in 30d-1; four wording MINOR as one tex comment line before
  Lemma B-many. Script additions: audit_lemmaF_slice3.py got the assertions many_a and killer_group and the mode 'mixNN';
  audits/scripts/audit_lemmaF_w2_target.py enumerates a fixed b-pattern that forces the two-group walk (W2) (36 s; the way to
  build targeted families: fix the b-values, run all c-matchings, filter S by group). Next: 30d-2 alone.
- 2026-12-05, run 44: item 30d-2 only (dense; the whole of Appendix B from line 197 had to be re-read first). No GAP, no ERROR;
  two wording MINOR and two remarks as one tex comment line after the proof of Lemma B-many in papers/subrank_complexity.tex (no text
  changed, compiles); nothing appended to the shared files. Audit file: audits/AUDIT_subrank_complexity_appendixB.md (pass 4b). Script:
  audits/scripts/audit_lemmaF_slice4b.py (own tests(): parts beside p's edges with forced groups, picks of the rule with killers,
  rule_ex_all; modes as slice 3 plus 'w2 n cap'; d = 3 complete takes about four minutes; at d = 4 use 'mix60' with a pattern cap,
  'mix3' gives no typed pattern). Item 30 (Appendix B, Lemma F) is now complete: no gap found in any slice. Setup as in run 37
  ('git checkout main; git pull --rebase origin main' worked; add_repo not available). Next: item 26c-5 (short R034 files:
  R034_GENERALIZATION_02, 03, 04, ONE_COORDINATE_COVER, RANK_TWO_COMMON_DIVISOR, RANK_TWO_PENCIL_EXCLUSION, TWO_ROW_COORDINATE_COVERS,
  ZERO_PURE_LIFT_EXCLUSION, BLOCK_DECOMPOSITION_COUNTEREXAMPLE; then SUBRANK_GAIN_CLAUDE, R220 = lem:Qsr, files of rounds 963 to 984:
  R228 to R233, prop:fixedk of the subrank paper, bounded slice rank normal form), then items 27 to 29; when time allows, the
  targeted killer-sibling family at d = 4.
- 2026-12-05, run 45: items 26c-10a, b, c = R034_GENERALIZATION_02, 03, 04 (three short files). No GAP, no ERROR, no change to
  any proof file; nothing appended to the shared files. Audit files: audits/AUDIT_R034_GENERALIZATION_02.md, _03.md, _04.md.
  Scripts: audits/scripts/audit_r034_gen_02_03_04.py (22 s; reusable pieces: mk, mul, row, Trow, class Elim, image(p, lam, F, G)
  for the R035 criterion) and audit_r034_gen_03_fibers.py (fibers with tracked solutions). Item 25b-19: no section after 116 at
  HEAD f14e734. Not reproduced: LB38 enumeration, the 16^3 search of file 03. Setup: 'git checkout main; git reset --hard
  origin/main' (the checkout was detached and local main was stale; nothing local to lose); add_repo not available. The files
  ONE_COORDINATE_COVER etc. of the queue carry the prefix R034_ in proofs/. Next: those, then SUBRANK_GAIN_CLAUDE, R220, rounds 963 to 993, then items 27 to 29.
- 2026-12-05, run 46: items 26c-11a, b, c = R034_TWO_ROW_COMPATIBILITY_02 (LB40, LB41), R034_TWO_ROW_COORDINATE_COVERS (LB43),
  R034_ONE_COORDINATE_COVER (LB44). No GAP, no ERROR; one MINOR (two-row isotropy of LB40 written out as an auditor note in the
  proof file; no statement changed); nothing appended to the shared files. Audit files: audits/AUDIT_R034_TWO_ROW_COMPATIBILITY_02.md,
  _TWO_ROW_COORDINATE_COVERS.md, _ONE_COORDINATE_COVER.md. Scripts: audits/scripts/audit_lb40_lb43_lb44.py (class Sys: direct solver of
  T0 = sum a_i C_i, T1 = sum b_i C_i for given linear forms; modes lemma, grid, sample; 173k systems in 9 s) and audit_lb41_pairs.py.
  node is available (/opt/node22/bin/node): the .js scripts of experiments/.../two_row run in seconds. Setup: 'git checkout main;
  git reset --hard origin/main' (checkout detached; the fetch reported a forced update of origin/main, a14632e...7e18db8: the clone
  is shallow (52 commits), so git cannot see the ancestry and reports 'forced'; not evidence of a rewrite; audits/ was intact); add_repo not available. Next: LB45 (use Sys on the grid:
  343 x 343 x 168 systems for p = 3, port to C or use grid symmetries; check the translate argument and the 343-case script), LB46,
  LB47 (take LB46 alone if dense: it quotes Theorem M for the cover number and 'LB45's translate argument'), then the rest of 26c-5.
- 2026-12-05, run 47: items 26c-12a, b, c = R034_ZERO_PURE_LIFT_EXCLUSION (LB45), R034_RANK_TWO_COMMON_DIVISOR (LB46),
  R034_RANK_TWO_PENCIL_EXCLUSION (LB47). No GAP, no ERROR; one MINOR (LB47: why C D = 0, written out as an auditor note in the proof
  file; no statement changed); nothing appended to the shared files. Audit files: audits/AUDIT_R034_ZERO_PURE_LIFT_EXCLUSION.md,
  _RANK_TWO_COMMON_DIVISOR.md, _RANK_TWO_PENCIL_EXCLUSION.md. Script: audits/scripts/audit_lb45_lb46_lb47.py (modes blockq, blockq7
  (a few minutes), pairs, pencil, system; class Sys2 solves T_r = sum l_ri F_i + u G_r for given linear data). The three archived
  node scripts reproduce their JSON outputs. Setup: 'git checkout main; git pull --rebase origin main' worked (checkout detached,
  fetch reports 'forced update' because the clone is shallow); add_repo not available. Next: R034_TWO_ROW_EQUALITY_OBSTRUCTION
  (note the correction to its opening paragraph recorded at the top of R034_TWO_ROW_COMPATIBILITY_02.md),
  R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE (LB42), then SUBRANK_GAIN_CLAUDE, R220, rounds 963 to 1012, then items 27 to 29.
- 2026-12-05, run 48: items 26c-13a, 26c-13b = R034_TWO_ROW_EQUALITY_OBSTRUCTION and R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE (LB42).
  No GAP, no ERROR (the false p = 7 sentence of the first file was already retracted by the author); MINOR notes only, appended
  as "Auditor revision" to both proof files, no statement changed; nothing appended to the shared files. Audit files:
  audits/AUDIT_R034_TWO_ROW_EQUALITY_OBSTRUCTION.md, _BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md. Script:
  audits/scripts/audit_equality_obstruction_lb42.py (under two seconds; modes pairs, identity, random, lb39, lb42; reusable:
  gamma(T, k), scramble (random symplectic change of a factor list), pure_data (rho and projected lift rank), identity_rhs).
  Not run: the Z3 model of check.py (no z3 module, no SAT solver). Setup: 'git checkout -B main origin/main' (checkout detached,
  clone shallow, local main stale and unrelated; nothing local to lose); add_repo not available. The research session is in
  'minimal-mode status' rounds (1014 to 1022 touch only proofs/STATUS_ROUTE_B_CLAUDE.md). Next: SUBRANK_GAIN_CLAUDE, R220, the
  files of rounds 963 to 1022 listed in row 26c-5, then items 27 to 29.
- 2026-12-05, run 48 (continued): item 26c-14 = SUBRANK_GAIN_CLAUDE (R223) with R220 (lem:Qsr) and the computation of R138.
  No GAP, no ERROR; one MINOR wording (annotated in the proof file; one line appended to AUDIT.md because the registry row of
  R223 carries the same wording). Scripts: audits/scripts/audit_r220_r223.py (executes the proof of R220; under a second),
  audit_r220_brute.c, audit_r138_subrank.c (exhaustive decision of Q(T) >= q for 5 x 5 x 5 tensors over F2 without SAT, under
  two seconds: reusable for any small subrank claim; change main()). Compile C in the scratch directory, not in the repository.
  Next: row 26c-5 (files of rounds 963 to 1022), then items 27 to 29.
- 2026-12-05, run 49: items 26c-15a, 26c-15b = REAL_SUBRANK_HARDNESS_CLAUDE (R231, R232, R233) and PARAMETERIZED_SUBRANK_CLAUDE
  (R234). No GAP, no ERROR; two MINOR notes appended as "Auditor revision" to the proof files, no statement changed; nothing
  appended to the shared files. R232 / R233 rest on a cited theorem (Grigoriev-Pasechnik 2005) that the audit could not read:
  recorded as conditional on the citation. Audit files: audits/AUDIT_REAL_SUBRANK_HARDNESS_CLAUDE.md,
  audits/AUDIT_PARAMETERIZED_SUBRANK_CLAUDE.md. Script: audits/scripts/audit_r231_r233_r234.py (modes char, hyper, r231, r232,
  r233, r234; about a minute in all; reusable: rank_q, psd, criterion231, witness2, small_witness, hyperdet, restrict, rank_mod,
  is_unit2). Lesson: an exhaustive search over (A, B, C) triples in Python is too slow (timed out at 500 s); search (A, B) and
  test the quadratic form. Setup: 'git checkout -B main origin/main' (detached checkout, shallow clone); add_repo not available.
  The research session is still in minimal-mode status rounds (up to 1031). Row 26c-5 now lists the remaining files by name.
  Next: FPT_INFINITE_FIELDS_CLAUDE (R235) with CHARP_TERM_RANK_CLAUDE (R229, R230) and PRIVATE_VALUE_CLAUDE (R228), then the
  short files of row 26c-5, then items 27 to 29.
- 2026-12-05, run 50: items 26c-16a, b, c = FPT_INFINITE_FIELDS_CLAUDE (R235), CHARP_TERM_RANK_CLAUDE (R229, R230), PRIVATE_VALUE_CLAUDE
  (R228). No GAP, no ERROR; one MINOR (exponent of f(k, d) in R235, noted in the proof file); nothing appended to the shared files.
  Auditor datum: Q(T_{prism-v0}) >= 3 is false over F5 and F7 as well (round 965 left F5 undecided), recorded as "Auditor revision"
  in PRIVATE_VALUE_CLAUDE.md. Audit files: audits/AUDIT_FPT_INFINITE_FIELDS_CLAUDE.md, _CHARP_TERM_RANK_CLAUDE.md, _PRIVATE_VALUE_CLAUDE.md.
  Scripts: audits/scripts/audit_subrank_full_third.c (exact Q >= q over F_p for tensors n1 x n2 x q, q <= 4, n <= 8, no SAT: projective
  rows of A1, kernels, Rado; seconds for 4 x 4 x 3 up to p = 7; input on stdin, many tensors per call) and
  audit_r228_r229_r230_r235.py (modes graphs, controls (73 s), r229, r229b, nphi, r230, vdm, proj; reusable: graph_tensor, qfull,
  nu_p, rank_mod, solve_mod, contract). Setup: 'git checkout -B main origin/main' (detached checkout, shallow clone, fetch reports
  'forced update'); add_repo not available. The research session is in minimal-mode status rounds (up to 1041).
  Next: PARITY_BOUND_CLAUDE, BRANCHING_HF_CLAUDE, ALGEBRAIC_CERTIFICATES_CLAUDE, Q444_NUMERICAL_CLAUDE (short), then the long files of
  row 26c-5, then items 27 to 29.
- 2026-12-05, run 51: items 26c-17a, b, c, d = PARITY_BOUND_CLAUDE (F129), BRANCHING_HF_CLAUDE (R221, R222), ALGEBRAIC_CERTIFICATES_CLAUDE
  (F131), Q444_NUMERICAL_CLAUDE (F125). No ERROR. One GAP in scope, repaired by restriction (F131: the transfer from constant degree
  to an NP witness is proved for Nullstellensatz only, not for Positivstellensatz; one line appended to AUDIT.md). MINOR notes
  appended as "Auditor revision" to three proof files, no statement changed. Audit files: audits/AUDIT_PARITY_BOUND_CLAUDE.md,
  _BRANCHING_HF_CLAUDE.md, _ALGEBRAIC_CERTIFICATES_CLAUDE.md, _Q444_NUMERICAL_CLAUDE.md. Scripts (standard library, seconds):
  audits/scripts/audit_branching_parity.py (modes r221, dpll, conflict; it execs audit_nu_ind.py with the distinct-variable
  assertion removed, so the builder handles multiset clauses; reusable: restrict, induct, nu_exact, transversals) and
  audit_ns_graded.py (modes ns, m444; in_span_of_one(n, q, P, cubic) decides Nullstellensatz certificates of multiplier degree
  <= 5 for <n,n,n> onto <q> using the weight grading). pysat is not installed: r947_*, r958_* cannot be run; numpy and scipy are
  present. Setup: 'git checkout main; git reset --hard origin/main' (detached checkout, shallow clone, fetch reports 'forced
  update'); add_repo not available. The research session is in minimal-mode status rounds (up to 1051).
  Next: the long files of row 26c-5 in slices (start with LOWER_BOUND_PROGRAM_CLAUDE_01, 942 lines, or SLICE_STRENGTH_FQ_CLAUDE,
  2512 lines: take 300 to 400 lines per run), then items 27 to 29.
- 2026-12-05, run 52: items 26c-18a, b, c = proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 1 to 461 (R077 to R087: symmetric forcing,
  NP-hardness of quartic (2,2)-strength over all fields, restriction formula, robust forcing, characteristic two). No GAP, no ERROR;
  MINOR reading notes appended as "Auditor revision" to the proof file (one missing line in R082: str >= s + k on YES instances; the
  bias remark of round 484), no statement changed; nothing appended to the shared files. Audit file:
  audits/AUDIT_LOWER_BOUND_PROGRAM_CLAUDE_01.md (three slices). Scripts (standard library, seconds):
  audits/scripts/audit_r079_planted.py (executes the reverse argument of R079 on planted symmetric lifts over F_p; reusable: one(),
  rref, solve, matinv, Witt completion) and audit_r081_guards.py (modes crit, guards, forward; polynomials with indeterminate
  coefficients as names starting with '#'; criterion(m), forward() builds the whole relative construction from a clause list).
  sympy is absent (r465, r468, r481 cannot be run); numpy is present (r478 runs); r471 (41 s) and r486 reproduce. The cited
  matrix-space theorem (Quinlan 2011) is still unread by any audit run. Setup: 'git checkout -B main origin/main' (detached
  checkout, shallow clone, fetch reports 'forced update'); add_repo not available. The research session is in minimal-mode status
  rounds (up to 1061). Next: row 26c-18d (lines 463 to 942, computational: take rounds 487 to 499 first), then
  SLICE_STRENGTH_FQ_CLAUDE in slices of 300 to 400 lines, then the rest of row 26c-5 and items 27 to 29.
- 2026-12-05, run 53: item 26c-18d-1 = proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 463 to 678 (rounds 487 to 499: structured decision
  procedure for ADD-K2, R088, R089, R090). One file slice only (the procedure r488.py had to be read in full). No GAP, no ERROR beyond
  the two the author had already found and repaired (round 496: non-split killers; round 510: integer sum instead of XOR). New tests:
  audits/scripts/audit_killers_bf.c (brute-force list of all killers of a cubic of given dimension, gcc, milliseconds for 10 variables)
  and audit_r488_killers.py (107 s; the candidate sets of r488.decide against brute force, up to GL_3 on x,u,v, seven cases, all
  complete), audit_r490_strength2.py (s >= 2 for the two orbit representatives by first order). Hand lemma for the rank-3 slots
  appended to the proof file as "Auditor revision"; MINOR notes only (7 versus 21 slot choices; stale pre-510 figures in three
  archived output files). Trick to import the author's scripts without pysat: put a stub module 'r487' in sys.modules before
  'import r488' (see the audit scripts); r498_linear.run then works (linear algebra only). Nothing appended to the shared files.
  Setup: 'git checkout main; git pull --rebase origin main' worked; add_repo not available. The research session is in minimal-mode
  status rounds (up to 1070). Next: row 26c-18d-2 (lines 680 to 942), then SLICE_STRENGTH_FQ_CLAUDE in slices of 300 to 400
  lines, then the rest of row 26c-5 and items 27 to 29.
- 2026-12-05, run 54: item 26c-18d-2 = proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 680 to 942 (rounds 500 to 519: R091, 2 + 2
  additivity for the two strength-2 cubics in 6 variables). One slice only. No GAP, no ERROR in the hand arguments; notes appended
  as "Auditor revision" to the proof file, no statement changed; nothing appended to the shared files. Script (standard library):
  audits/scripts/audit_r500_r512_twoplustwo.py, modes table (1 s), diag, control, graph <planes> <SO sample> (2 min for 40 1512),
  rank4 (8 s). Reusable: kdata (forced quadrics and K-degree 2 part of any killer), fo, so (basis-free second-order test, fast:
  about 0.5 ms per pi), is_product (annihilator method; LIMIT_N = 10). LESSON: is_product with annihilator dimension 12 or 16
  enumerates 2^12 to 2^16 quadrics and ran into the 10 minute tool timeout with no output: always run with 'python3 -u' and
  'timeout 150', and write that enumeration in C. Not reproduced: SAT runs of rounds 494 to 506, FO5 / SO5 of rounds 510 to 512.
  NEW proof file since run 53: proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md (146 lines, rounds 1074 to 1077, F132, F133): not yet
  audited, take it FIRST next run. Setup: 'git checkout main; git pull --rebase origin main' worked; add_repo not available.
  Next: TENSOR_RANK_LOWER_BOUNDS_CLAUDE, then SLICE_STRENGTH_FQ_CLAUDE in slices of 300 to 400 lines, then the rest of row 26c-5
  and items 27 to 29.
- 2026-12-05, run 55: items 26c-19a, b = proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md (whole file) and proofs/RES_PARITY_CLAUDE.md
  (whole file up to round 1082). No ERROR. One small GAP, repaired (Section 7 of the tensor file: (3 + eps) n from Q2' without a
  conciseness assumption; one line appended to AUDIT.md). Auditor datum: N_2(6, 6) = 15 (the author's integer program had left 14
  open). Scripts: audits/scripts/audit_code_minlen.c (exhaustive [N,k,>=d] existence, basis columns fixed; seconds up to
  [15,6,6]; does NOT finish for [16,6,7] / [17,6,7] in 100 s), audit_code_climb.py (witness search), audit_r1074_r1079_tensor_rank.py
  (modes lp, planes, union), audit_r1080_r1082_pdt.py (exact DT / PDT depth for n <= 6, reusable: solver, tseitin, xorlift).
  LESSON: a command over the 2 minute default limit loses the whole output, heredocs included: create files in one command, run
  long jobs in the next, each with 'timeout 100'. Setup: 'git checkout -B main origin/main' (detached checkout; fetch reports
  'forced update'); add_repo not available. The research session is active again (item 41, Res(+), rounds 1080 to 1082+).
  Next: any rounds added to RES_PARITY_CLAUDE or new proof files first, then SLICE_STRENGTH_FQ_CLAUDE in slices of 300 to 400
  lines, then the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 56: items 26c-20a, b = proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md (whole file, rounds 1086 to 1089) and
  proofs/MATMUL_333_F2_CLAUDE.md (whole file). ERROR found: the span criterion R237 (ii) is false as stated (e_1 (x) I_3, format
  1 x 3 x 3 or padded to 2 x 3 x 3: span dimension 3, Q = 1); corrected by the hypothesis "a- and c-flattening ranks >= 2" with a
  complete proof of the missing step; the proof of R238 used R237 in the false form (gap, repaired; statement of R238 unchanged).
  Notes appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. MATMUL file: no gap found. Scripts (standard library, under 1 s):
  audits/scripts/audit_r1087_r1088_subrank2.py (modes cex, random, norm; reusable: flat_ranks, restrict, hyperdet, witness) and
  audit_r1083_r1086_matmul.py (exact orbit-reduced LP for the code bound of <3,3,3>). scipy is absent (r1083, r1085 cannot run).
  Setup: 'git checkout -B main origin/main' (detached checkout; fetch reports 'forced update'); add_repo not available.
  The research session is on item 44 (threshold-3 subrank over Q, rounds 1089+): expect new rounds in
  SUBRANK_Q_THRESHOLD2_CLAUDE or a new file. Next: those new rounds first, then SLICE_STRENGTH_FQ_CLAUDE in slices of 300 to 400
  lines, then the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 57: items 26c-20c, 26c-21a = proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md Sections 5 to 7 (new rounds 1090 to 1092:
  R239, R240) and proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1 to 140 (first slice; R092, R093). No GAP, no ERROR; MINOR notes
  appended as "Auditor revision" to both proof files, no statement changed; nothing appended to the shared files.
  Auditor datum: Q_{F_2}(Mult_{F_4 x F_4 x F_4}) = 3 (the smallest unsettled case of C1090; size 4 refuted exhaustively in 28 s).
  Scripts: audits/scripts/audit_r1090_r1092_etale.c (modes naive, nonunit R, canon R; gcc -O2; 'canon' is the fast one) and
  audit_r520_r524_slice.py (modes lemma, constr; exact slice strength S_{d-1,1} over F_p by enumerating subspaces, reusable:
  rref_spaces, phi, slice_strength, hs). 'canon 5 1,1,2,2' (F_2 x F_2 x F_4 x F_4, size 5): no answer in 250 s, not settled
  (round 1093 also timed out on it). Round 1093 (Section 8, pushed during this run) reports F_4^3 = 3 too: independent, agrees;
  its script was not read (addendum in the audit file). Item 44 is closed by the research session (F137).
  Setup: 'git checkout -B main origin/main' (detached checkout; fetch reports 'forced update'); add_repo not available.
  Next: any new proof file or round of the research session first (it moves to a new queue item after 44), then SLICE_STRENGTH_FQ_CLAUDE from line 141 in slices of 300
  to 400 lines (the file's auditor revisions are at its end: read them first), then the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 58: item 26c-22 = proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md, whole file (new since run 57: rounds 1094 to 1100,
  R241 to R246; one file only, because it carries the strongest claims of the repository so far: N^(5/2)/polylog gates and
  N^3/polylog wires for Clique in LTF o LTF). One ERROR in a remark (the "ceiling of the projection route at N^(3/2)" of
  R241, refuted by R245; annotated), one GAP repaired (R243 regular part proved for all m >= 3), MINOR: vertex count of
  Lemma 5, 2^(k^2) at k = 1, W >= s. R245, R246 re-derived: no gap found. Short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1094_r1099_clique_ltf.py (modes proj, regular, lemmaA (61 s), lemmaB;
  reusable: omega (bitmask max-clique), andreev_graph, ip_graph, pad, lemmaA_exact). Rounds 1100 and 1101 were pushed during the run
  (Sections 10, 11: R246, R247) and are included: no gap found. Setup: 'git checkout -B main origin/main' (detached checkout; fetch reports 'forced
  update'); add_repo not available.
  Second file of the run: item 26c-21b = SLICE_STRENGTH_FQ_CLAUDE.md lines 141 to 232 (R094): no gap found; script
  audits/scripts/audit_r532_r540_copy.py (0.7 s; reusable: tens_terms, ranks = exhaustive partition rank of tiny tensors).
  Next: rounds after 1101 in the same file or new files first (the research session is on queue item 45), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233 in slices of 300 to 400 lines (its auditor revisions are at its end: read them
  first), then the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 59: item 26c-22b = proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Sections 12 to 17 (new since run 58: rounds 1102
  to 1107; R248 to R251, F138, F139; one file only: strongest claims of the repository, N^(7/2)/polylog wires and depth three).
  R248 (wires), R249 (average case): no gap found. R250: GAP repaired (the count allows middle gates to read inputs, the
  displayed inequality drops the resulting term t k^2; valid in the layered model; auditor Lemma S: s >= sqrt(L)/(12(k+1)) there).
  R251: ERROR as stated (third branch missing; s = 0 with input-to-middle wires), corrected to a trichotomy. Short entries
  appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1102_r1107_clique_depth3.py (modes
  const, two (34 s), brute (35 s), eps, count, stair; reusable: exact_two = exact two-live-variable survival by weight classes).
  Setup: 'git checkout main; git pull --rebase origin main' (detached checkout; fetch reports 'forced update'); add_repo not
  available; pdflatex is available. The research session is on queue item 46 (depth three), last round 1107.
  Next: rounds after 1107 in the same file or new files first, then SLICE_STRENGTH_FQ_CLAUDE from line 233 in slices of 300 to
  400 lines (its auditor revisions are at its end: read them first), then the rest of row 26c-5 and items 27 to 29.
  Second file of run 59 (round 1108 was pushed during the run): item 26c-23 = proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md (R252).
  ERROR: "thrdeg(K-Clique_N) >= min(K-1, N/2)" is false (K = N: AND, degree 1); corrected to min(K-1, N-K+1) (universal
  vertices), proof in the file, script audits/scripts/audit_r1108_thrdeg_clique.py (5 s; reusable: omega, gadget). Round 1108
  also put R250, R251 into the paper (section 'Depth three'): tex comment added. The research session is now on item 47
  (threshold degree of Clique): expect new rounds in CLIQUE_THRESHOLD_DEGREE_CLAUDE.md; audit them first next run.
- 2026-12-06, run 60: new since run 59: rounds 1109 to 1113 (items 47 and 48 closed by the research session).
  Item 26c-23b = proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md Sections 2, 3. ERROR: "log CNF(g) <= N for a projection of g into
  Clique" is false (minimum CNF of K-Clique_N = number of maximal K-clique-free graphs; 7 > 4 at N = 4, K = 3). It comes
  from R241 Lemma 2, which run 58 had accepted: the auditor's own miss, corrected in AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md;
  R241 to R251 use the DNF half only (re-checked). Composition ceiling repaired (Lemma C). F140 weaker than stated.
  Item 26c-24 = proofs/SAT_CIRCUIT_LINEAR_CLAUDE.md: L041 as quoted contradicts the exact value at n = 6; SAT_10 needs 10 or
  11 gates. Short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md; tex comment in
  papers/clique_threshold_depth2.tex (compiles, 5 pages). Script: audits/scripts/audit_r1109_r1113_thrdeg_sat.py (modes cnf
  1 s, lp 2 s, sat 0.2 s; reusable: decode (encodeCNF), invariant-polynomial LP for threshold degree of graph properties,
  count of maximal K-clique-free graphs). numpy and scipy ARE available in this container (the LP mode uses them).
  Setup: 'git checkout -B main origin/main', then 'git fetch --unshallow origin main' works (1090 commits); add_repo not
  available. Lesson for later passes: when a lemma has two halves ("DNF and CNF", "rows and columns"), test both on the
  smallest instance before writing OK.
  Next: new rounds or files first (the research session opens item 49 next), then SLICE_STRENGTH_FQ_CLAUDE from line 233 in
  slices of 300 to 400 lines (its auditor revisions are at its end: read them first), then the rest of row 26c-5 and items
  27 to 29.
- 2026-12-06, run 61: new since run 60: rounds 1114 to 1120 (items 49 and 50 of the research queue), two new proof files.
  Item 26c-25 = proofs/CLIQUE_FORMULA_CLAUDE.md: R253, R254 no gap found; ERROR: "Nechiporuk gives O(n log n) for address
  functions" (transversals give T L, so L_B2(A) = Omega(T L) and R254 holds without log factors); F142: "DNF size of a
  disjoint AND is the product" is false (4-variable f, 24 < 25; audits/scripts/audit_r1116_dnf_product_cert.py, standard
  library) and "Pr[g|rho non-constant] <= p I(g)" is false (OR_3); both repaired (fractional covers; switching lemma),
  conclusion of F142 unchanged. Item 26c-26 = proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md: R255, Lemmas S, T no gap found;
  one MINOR. Short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md (formula file only); tex comment in
  papers/clique_threshold_depth2.tex (compiles, 6 pages). Script: audits/scripts/audit_r1114_r1120_formula_negation.py
  (modes surv, nech, halve, lemS, params: seconds; dnfprod needs scipy; reusable: pr_nonconstant = exact survival
  probability under p-random restrictions, subfunction counter, set-cover via scipy milp).
  Setup: 'git checkout main; git reset --hard origin/main' (local main was a stale shallow branch with no auditor
  commits), 'git fetch --unshallow origin main'; add_repo not available; WebSearch returns titles only.
  Round 1121 (R256, Section 6 of the negation file) was pushed during the run: not audited, row 26c-27, first item of run 62.
  Next: new rounds or files first, then SLICE_STRENGTH_FQ_CLAUDE from line 233 in slices of 300 to 400 lines (its auditor
  revisions are at its end: read them first), then the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 62: new since run 61: rounds 1121 to 1126 (items 50, 51 of the research queue closed), all in
  proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Sections 6 to 11 = item 26c-27, the only file of this run (six rounds, eleven
  statements). No gap found in R256 to R260 and their lemmas; GAP in Lemma H / F146 (Lemma G read as an equivalence; only
  one direction is proved), repaired in restricted form by Lemma H' (auditor revision in the proof file); R258 (b)
  withdrawn by its own proof and now marked; five MINOR. Short entries appended to AUDIT.md and CHANGELOG.md (not to the
  registry: F146 is not a registry row and no R-row changes). Script: audits/scripts/audit_r1121_r1126_blocks_orcomp.py
  (modes lemD, circ, famE, claimK, arith; 4 s in total; reusable: Circ = circuits with NOT gates as truth-table ints,
  run_circ = executes first-NOT elimination on a circuit, random linear families and their cross cliques).
  Setup: 'git checkout -B main origin/main', 'git fetch --unshallow origin main'; add_repo not available.
  Round 1127 (item 52, slice functions) was pushed during the run: not audited, row 26c-28, first item of run 63.
  Next: new rounds or files first, then SLICE_STRENGTH_FQ_CLAUDE from line 233 in slices of 300 to 400 lines (its auditor
  revisions are at its end: read them first), then the rest of row 26c-5 and items 27 to 29.
  Second file of run 62: item 26c-28 = proofs/SLICE_FUNCTIONS_CLAUDE.md (round 1127): no gap found; the SAT data of
  Section 2 reproduced by audits/scripts/audit_r1127_slice_min.c (gcc, 18 s; reusable: exact minimum circuit size of
  every 4-variable function up to 6 general or 7 monotone gates by plain enumeration). No shared-file entry.
  Row 26c-29 = whatever the research session adds after round 1127: first item of run 63.
- 2026-12-06, run 63: new since run 62: rounds 1128 to 1134 (items 52, 53 of the research queue closed, item 54 opened).
  Three files. Item 26c-29 = proofs/SLICE_FUNCTIONS_CLAUDE.md Sections 3 to 5: no gap found, four MINOR. Item 26c-30 =
  proofs/CLIQUE_SLICE_KW_CLAUDE.md: ERROR in Lemma EMB (R261): balancing by copies of (z_i OR NOT z_i) does nothing
  (weights 15, 17 on a two-clause example); repaired by copy variables (k = s + 2N + 1, m <= 1 + 3s + 4N); GAP in the
  range paragraph repaired (C(k,2) + N(k-4) <= e < t); Lemma SK no gap found (negated-literal leaf added); fooling sets
  of KW games are <= n. Item 26c-31 = proofs/AVG_NEGATION_CLAUDE.md: no gap found, one MINOR. Short entries appended to
  AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md (R261 only). Script: audits/scripts/audit_r1128_r1134_slices_emb.py (modes
  emb, sk, cs, fool; 2 s in total; reusable: build/graph = clause-literal clique reduction with labelled edges,
  has_clique = generic bitmask clique search, exact formula sizes (leaves) of all functions on 4, 5 variables up to 5
  leaves, turan). Setup: 'git checkout -B main origin/main', 'git fetch --unshallow origin main'; add_repo not available.
  Lesson: when a construction says "balance by adding X", compute the balance on a two-clause example before reading on.
  Next: new rounds or files first (item 54: AVG_NEGATION_CLAUDE.md will grow), then SLICE_STRENGTH_FQ_CLAUDE from line 233
  in slices of 300 to 400 lines (its auditor revisions are at its end: read them first), then the rest of row 26c-5 and
  items 27 to 29.
  Round 1135 (Section 3 of AVG_NEGATION_CLAUDE.md: Lemmas AV2, AV3, C1135) was pushed during the run: not audited, row
  26c-32, first item of run 64 (in the file it stands before the 'Auditor revision (run 63)', whose scope is Sections
  1, 2 only). Rebase conflicts in CHANGELOG.md and AVG_NEGATION_CLAUDE.md resolved by keeping both texts.
- 2026-12-06, run 64: new since run 63: rounds 1136 to 1141 (item 54 closed, item 55 = state regions opened) and five
  ChatGPT notes plus papers/clique_negation_limited_draft.md (other author). Two files. Item 26c-32 =
  proofs/AVG_NEGATION_CLAUDE.md Sections 3 to 7: no gap found. Item 26c-33 = proofs/STATE_REGIONS_CLAUDE.md (whole file):
  ERROR in Lemma CH first sentence (necessary threshold is mean eps < 1/K, not some eps_i < 1/(2K)), corrected; Lemma BB
  constant (K >= M + 1); Lemma SR no gap found and its cuts strengthened to monotone circuits of size s + T. Criterion
  (2) of the ChatGPT rank-budget note rederived on the way (no gap). Short entries appended to AUDIT.md and CHANGELOG.md.
  Scripts: audits/scripts/audit_r1135_r1141_avg_regions.py (modes av, sr, eb, ch; reusable: random circuits with NOT
  gates and their state vectors, exact ExpBias of Tribes by dictionary DP) and audit_r1140_negsave4.c (14 s).
  Setup: 'git checkout -B main origin/main'; add_repo not available; pysat not available.
  Lesson: when the author turns a sufficient condition of another note into a necessary one, test the converse with
  numbers.
  Next: new rounds first (STATE_REGIONS_CLAUDE.md after round 1141), then row 26c-34 (ChatGPT notes, two per run), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 65: new since run 64: rounds 1142 to 1147 (item 55 closed, item 56 paused, item 57 = joint milestone B
  opened), eight more ChatGPT notes (rounds 4 to 9). Two files. Item 26c-35 = proofs/STATE_REGIONS_CLAUDE.md Sections
  6, 7: Lemma MC1 OPEN GAP (shift (k-2)(1-p)^2 and sd factor sqrt(1-p); cap shown only for k = O(log m)), Lemma MC2 no
  gap found. Item 26c-36 = proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 1 to 6: ERROR in Section 6 ("Lemma OBS is not
  violated"): the Tseitin-Karp pair is on one slice and poly-time decodable, so a poly-size monotone circuit separates
  it (auditor Lemma SL = slice filter, added to the proof file); C1147 answered NO. Short entries appended to AUDIT.md
  and CHANGELOG.md (no registry row concerned). Script: audits/scripts/audit_r1142_r1147_chains_filters.py (modes mc1,
  opt, ts; reusable: planted-clique switch simulation, karp(B, c) = Tseitin-Karp graph, decode = parity from an
  unlabelled copy, random connected triangle-free cubic graphs). numpy 2.5.3 is available. Setup: 'git checkout -B main
  origin/main'; add_repo not available.
  Lesson: for every candidate pair P, N first ask (1) are they on few Hamming weights, (2) can a general polynomial
  algorithm tell them apart; if both, monotone circuits can too (ChatGPT rank-budget note, Section 3).
  Round 1148 (Section 7 of MILESTONE_B_FILTERS_CLAUDE.md) was pushed during the run: not audited, row 26c-37.
  Next: row 26c-37 and new rounds first, then row 26c-34 (ChatGPT notes, two per run), then SLICE_STRENGTH_FQ_CLAUDE
  from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 66: new since run 65: rounds 1149 to 1153 (item 57; Tseitin-Karp withdrawn as F152 after run 65;
  R262 Theorem BAND) and ChatGPT rounds 10 to 16 (7 more notes). Two files. Item 26c-37 = MILESTONE_B_FILTERS_CLAUDE.md
  Sections 7 to 12 and TENSOR_RANK_ROUTE_CLAUDE.md: no GAP, no ERROR; MINOR only (2^(g+1) twice, Lemma DC heuristic,
  size factor 1 + 1/n, script covers 27 of 28 bands). Nothing appended to the shared files (no gap, no repair).
  Script: audits/scripts/audit_r1148_r1153_bands.py (modes tw, band, nots, mass; reusable: karp(Badj, c) with labelled
  vertices, eval_mixed = circuits with negations at the inputs and two-sided slack, Berkowitz tables D_v, band tables).
  Setup: repository already cloned; 'git checkout -B main origin/main'; add_repo not available.
  Lesson: a test of a Berkowitz-type statement with DNF-only circuits is vacuous (D_v <= f everywhere); use mixed
  DNF/CNF circuits.
  Next: new rounds first (MILESTONE_B_FILTERS_CLAUDE.md after Section 12, STATUS_ROUTE_B_CLAUDE.md), then row 26c-34
  (ChatGPT notes, two per run; start with MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md and
  MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER_CHATGPT.md, which overlap R262, then the 20 older ones), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 67: new since run 66: rounds 1154 to 1161 (item 58: R263 to R266) and ChatGPT rounds 17 to 23 (7 more
  notes, none audited). One file (long, with repairs). Item 26c-38 = MILESTONE_B_FILTERS_CLAUDE.md Sections 13 to 19:
  Lemma RL gap repaired, Lemma CNT gap repaired, Lemma DEG and Theorem MSC false as stated and corrected, one wrong
  remark (triple logarithm) corrected; R263, R264, R265, PAD, DSL, SL-DEG no gap found. Short entries appended to
  AUDIT.md and CHANGELOG.md. Script: audits/scripts/audit_r1154_r1160_strips.py (modes rl, slb, cnt, cnt2, deg, snc,
  msc, dsl; reusable: glue_exists = exact criterion for a monotone combination of generators on two slices, the
  168 monotone functions of 4 variables, random symmetric-NOT skeletons, degree cells of K_4 / K_5).
  Setup: repository already cloned; 'git checkout -B main origin/main' (the local main was an old snapshot);
  add_repo not available.
  Lesson: (1) when a proof fixes adversarial off-band values, check them against EVERY slice of the band, not only the
  first; (2) "monotone map into a poset" does not make up-sets of the cube into up-sets of the poset: test with an
  injective sigma into a linear extension; (3) "adversarial subject to monotonicity" versus "sandwich": test with a
  symmetric f, where merely monotone simulators degenerate to constants.
  Round 1161 (Section 20, Lemma BR, R266) was pushed during the run: not audited, row 26c-39.
  Next: row 26c-39 and new rounds first, then row 26c-34 (ChatGPT notes, two per run; now about 34 unaudited, start
  with MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md and MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER_CHATGPT.md),
  then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 68: new since run 67: rounds 1162 to 1167 (item 58 closed, item 59 = CLIQUE-native witness) and
  ChatGPT rounds 24 to 29 (6 more notes, none audited). One file (long, with repairs). Item 26c-39 =
  MILESTONE_B_FILTERS_CLAUDE.md Sections 20 to 26: Lemma CW1 (c) ERROR in the range (p1 for p0) corrected and its
  unwritten second moment replaced by auditor Lemma EXT (greedy exposure, failure m^(-omega(1))); Lemma TR ERROR
  (C5 join K_{k-3} is a non-multipartite maxterm), F158 restated as Lemma TR'; Claim GR proved for every probe in the
  independent-label model (auditor Lemma GR-ind; exact |S| = alpha m open); R267 Consequence (d) gap repaired; BR,
  R266, WB, IMP, FI, UNB, SP, GR-dense no gap found. Short entries appended to AUDIT.md and CHANGELOG.md.
  Script: audits/scripts/audit_r1161_r1167_clique_witness.py (modes tr, cw, sp, gr, gr2, ext; reusable: sample_cw =
  balanced / giant-part witness sampler, ext_exists, exact_ratio = exact E[e(S)/(1 + cut(S))] by enumeration).
  Setup: repository already cloned; 'git checkout -B main origin/main'; add_repo not available.
  Lesson: (1) "every maxterm of CLIQUE is multipartite" is the negative-test-graph habit, not a fact: test maximal
  K_k-free graphs by brute force; (2) when a bound carries an additive "w.h.p." term, compare it with the target
  scale (1/n here), o(1) is not enough; (3) a range stated with an interval of densities must hold at the worst end.
  Next: row 26c-40 and new rounds first, then row 26c-34 (ChatGPT notes, two per run; now about 40 unaudited, start
  with MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md, on which R267 rests, then
  MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
- 2026-12-06, run 69: new since run 68: rounds 1168 to 1175 (item 59 closed, item 60 opened: R268, R269, C1174) and
  ChatGPT rounds 30 to 35 (none audited). One file (long, with a repair). Item 26c-40 = MILESTONE_B_FILTERS_CLAUDE.md
  Sections 27 to 34: Theorem CC (R268) gap repaired (auditor Lemma UE, Theorem CC'; bound sharpened to
  O(log log n / n) for any number of thresholds); Conjecture PC (C1174) false as stated (C5 join K_(k-3)); wrong
  'B-scale' sentence in Section 34 (R269 inequality itself correct); Lemma MED medium-probe sentence and Lemma COMP
  normalisation annotated; Lemma KC proved (C_r <= C_(q-1) < (1 + alpha)/alpha). Short entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1168_r1175_host_domination.py (modes kc, np, comp,
  pc, cd, cc; reusable: witness() = balanced / giant-part sampler with bitmask adjacency, cliques_in, copies_through =
  brute-force pattern embeddings through a pair, C_r).
  Setup: repository already cloned; 'git checkout main && git pull --rebase origin main' worked; add_repo not available.
  Lesson: (1) a bound "O(log L / n)" or "O(d log S / n)" is NOT the B-scale when L, S are polynomial: compare every
  logarithm with (log log n)^C; (2) "K_k-free" versus "(k-1)-colourable" again (same slip as Lemma TR in run 68): test
  C5 join K_(k-3); (3) McDiarmid over vertices for counts of K_r is void when r grows: use nested extension sets.
  Next: row 26c-41 and new rounds first, then row 26c-34 (ChatGPT notes, two per run; start with
  MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md, on which R267, R269 rest, then the rounds 25 to 29 notes used by
  the table of Section 27), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-06, run 70: new since run 69: rounds 1176 to 1182 (Sections 35 to 41, R270, R271) and ChatGPT rounds 36 to 39
  (none audited). One file (seven sections, with a new lemma). Item 26c-41: Lemma BR (R270) and Lemma UBP (R271)
  no gap found, but their consequences are wrong for k -> infinity: the P_N count test has size n^(N + k - 2), so
  R270 gives no cap on (*) at polynomial size and the 'corrected target' (*)_s is unmotivated (and too weak for
  k >= (log n)^c). Auditor Lemma LD: C_P <= 4 (1 + alpha)/(1 - alpha) when every edge has d(a) + d(b) <= q/2 + 2.
  Lemma GATE parenthesis, F163 wording, Lemmas LR, SC, HYB annotated. Short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1176_r1182_pattern_constants.py (modes br, ld, size, rc;
  reusable: weighted_colourings with small-colour symmetry, C_P exact in Fractions, bridge(N, k)).
  Setup: repository already cloned; 'git checkout -B main origin/main'; add_repo not available.
  Lesson: (1) when a note says "size n^(O(t))" for a pattern test, count the vertices of the pattern including the
  part that depends on k; (2) alpha/x = q alpha/(1 - alpha) grows with k: never treat it as a constant; (3) check
  every 'limitation' result against the regime in which the target is meaningful (k -> infinity).
  Next: row 26c-42 and new rounds first, then row 26c-34 (ChatGPT notes, two per run; start with
  MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md, then the rounds 25 to 29 notes used by the table of Section 27),
  then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
  Addendum (same run): Section 42 (round 1183, R272) arrived during the run and was audited too (row 26c-42a): the
  research session made the same regime correction of R270 independently; Lemma SPARSE repaired (SPARSE'). Script mode sp.
- 2026-12-06, run 71: new since run 70: rounds 1184 to 1190 (item 60 closed, item 61: R273 to R279; giant-part witness
  refuted by R275, new candidate SPW) and ChatGPT rounds 40 to 44 (none audited). One file (six sections, one repair
  lemma). Row 26c-42b: Lemma SF consequence GAP (weights depend on the endpoint labels; auditor Lemma SF', open for
  petal pairs inside the core); Lemma JH (b) constant wrong (e^(-Delta) -> kappa >= 1 - Delta); Lemma GRAM (b) needs mu
  on parts adjacent to a; Lemma LCT host bound off by q and simulated host influences underestimated (F165 stands);
  DOM, UNI no gap found. Short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1184_r1189_spw.py (modes jh, uni, dom, gram, sf; reusable: exact influences of small
  DNFs under product measures in Fractions, CP() = exact first-order pattern constant on SPW, rooted densities t()).
  Setup: repository already cloned; 'git checkout -B main origin/main'; add_repo not available.
  Lesson: (1) "apply the per-edge bound conditional on L" is void when the edge's endpoints are in L: check which
  labels the transfer moves and whether the 'direction-independent' weights depend on them; (2) 1 - y >= e^(-y) is
  the wrong way: every Janson-type lower bound needs y <= 1/2 or the product itself; (3) for any average host
  influence under p-mixing use Russo exactly (E_p sum = jump/Delta) instead of simulating rare critical events.
  Next: row 26c-42 (Section 49 and later rounds) first, then row 26c-34 (ChatGPT notes, two per run; start with
  MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
- 2026-12-06, run 72: new since run 71: rounds 1191 to 1197 (item 61 closed, item 62: R280 to R284) and no new
  ChatGPT note audited. One file (eight sections). Row 26c-42c: Lemma SP2 (R280) proof GAP (supremum over the point
  taken inside the p-integral), repaired by auditor Lemma PM (constant 4 instead of 2; exact grid says 1); HD, SUB2 /
  MS2 steps, LAM, GRP no gap found (four MINOR annotations); DNF-SPW read only. Short entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1190_r1197_spw.py (modes hd, sp2, sup; reusable:
  pmf_polys(h1, h2, rho) = exact pmf of Bin(h1, p) + Bin(h2, rho p) as polynomials in p, integ()).
  Setup: repository already cloned; 'git checkout -B main origin/main' (local main had unrelated history: origin/main
  was rewritten before this run, 50 commits at start); add_repo not available.
  Lesson: (1) 'the point mass of a sum is at most that of a summand' holds only conditionally on the mixing parameter;
  after integrating, use d/dp Pr[S >= k] (Russo) instead; (2) when a note says a factor is 'absorbed', check the
  direction of the inequality first.
  Next: row 26c-42 (Section 57 and later rounds) first, then row 26c-34 (ChatGPT notes, two per run; start with
  MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
- 2026-12-06, run 73: new since run 72: rounds 1198 to 1205 (item 62 closed, item 63: VTW). One file (seven sections).
  Row 26c-42d: Lemma REC (R285) OPEN GAP (the step dropping omega is false: E2 = OR of all pairs in V0, Delta = Pi = 0,
  group constant about 1.5^r); Lemma ADD (R286) ERROR (E1 = two star gates plus the pair uv, rho = 1/10: left side 1/n,
  right side exponentially small; and the Russo identity for the non-monotone pivotal count is false); F166, F167,
  C1201 no gap found; six VTW circulants recomputed exactly, all agree. Section 64 (round 1205) arrived during the run,
  not audited. Short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1198_r1204_spw.py (modes rec, add, vtw; reusable: compositions() for exact label sums
  on a small vertex set, circ / clique_number / has_clique and the margin computation for circulant hosts).
  Setup: repository already cloned; 'git checkout -B main origin/main' (history rewritten again: 50 commits at start);
  add_repo not available.
  Lesson: (1) whenever a lemma compares planted and host rates of an event that contains a DECREASING condition
  ('no sibling satisfied', D = 0), test it on the degree-gate DNF of Section 55; (2) an error term 'counted with
  multiplicity' can make a false inequality void instead of violated: vary rho before concluding; (3) Russo's
  formula as an identity needs a monotone count.
  Next: row 26c-42 (Section 64 and later rounds: VTW / cyclotomic hosts) first, then row 26c-34 (ChatGPT notes, two per
  run; start with MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233,
  the rest of row 26c-5 and items 27 to 29.

- 2026-12-06, run 74: new since run 73: rounds 1205 to 1210 (item 63: cyclotomic VTW hosts), all computations. One
  file (six sections). Row 26c-42e: every quoted host of Sections 64 to 69 recomputed from the definitions (rooted K_r
  counts r <= 4 at four primes, clique numbers and saturation for 17 + 15 + 5 prime-order hosts, square orders 25, 49,
  121): all agree; no GAP, no ERROR; five MINOR remarks in the proof file (auditor Lemma CM: codegree margin =
  max_(e != 0) (e,e) - (0,0) - 2; closed form -(d-2)(r+1)/d - 1 for F168 via uniform cyclotomy, quoted; Hoffman bound
  w(H_p) < (d-1) sqrt(p) + 1 replaces a misdirected citation; class labels depend on the primitive root). Shared files
  not touched (no GAP / ERROR / repair). Section 70 (round 1211, R287) arrived during the run, not audited.
  Scripts: audits/scripts/audit_r1205_r1210_clique.c (max clique from an adjacency matrix on stdin, time limit argv[1];
  reusable for any graph up to 400 vertices) and audit_r1205_r1210_cyclotomic.py (classes_prime, cayley_prime, rooted,
  host_report; modes rooted, single, double, p71, square, cm). Whole recomputation takes under one minute.
  Setup: repository already cloned and in sync with origin (no history rewrite this time); add_repo not available.
  Lesson: for Cayley graphs on cyclotomic classes, reduce pair statistics to cyclotomic numbers by scaling the pair to
  (0, 1) before computing: it gives exact identities (Lemma CM) that check the computations for free.
  Next: row 26c-42 (Section 70, R287 Lemma VLAM, and later rounds) first, then row 26c-34 (ChatGPT notes, two per run;
  start with MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the
  rest of row 26c-5 and items 27 to 29.
  Run 74, second part: Section 70 (Lemma VLAM, R287) audited as well (row 26c-42f): rederived, no gap found, three
  MINOR points; script audits/scripts/audit_r1211_vlam.py (patterns(v): connected graphs up to isomorphism; hom with
  two rooted vertices). Next (corrected): row 26c-42 = sections after 70, then as above.

- 2026-12-06, run 75: new since run 74: rounds 1212 to 1219 (item 63 closed, item 64: group constants on VTW). One
  file (eight sections). Row 26c-42g: Lemma SFV (R291) part (b) ERROR (the label weight of the other petals does not
  cancel under balanced labels; exact limiting counterexample on H_89, H_97, H_109), repaired by auditor Lemma SFV';
  Lemma LW (R290) part (b) gap repaired (same failure, weaker constant); VGRP, JHV, LW (a) no gap found; CT63 read for
  logic only (hidden hypothesis: R268 / R269 on VTW). Short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1215_r1219_vtw_groups.py (modes sfv, sfvc, lw, core, conc;
  reusable: host(p, d) = adjacency of Cay(F_p, F_p^* minus C_0) with the smallest primitive root, pure Python).
  Setup: repository already cloned; 'git checkout -B main origin/main'; add_repo not available.
  Lesson: (1) under BALANCED random labels, any claim 'this factor depends only on the other labels, so it cancels'
  must be tested on a DNF that puts a term on every remaining vertex: the count of compatible terms is then a
  deterministic function of the conditioned labels and the factor shifts by a constant; (2) a bound 'max over core
  labellings of a conditional ratio' is attacked by adding small families of petals that concentrate the weight on the
  worst core labelling; (3) check which Lambda a script reports (p-average or Lambda(p1) - Lambda(p0)).
  Next: row 26c-42 (Section 79 and later rounds) first, then row 26c-34 (ChatGPT notes, two per run; start with
  MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
  Run 75, second part (row 26c-42h): Section 79 (Lemma DEC, R292) audited: (c) OPEN GAP, (a), (b) no gap found. Auditor
  Proposition TT (twin transfer) added to the proof file: on a VTW blow-up the monotone function
  OR_u' (x_(u'v) AND [codeg(u, u') >= theta]) has discrepancy of order B / C(m, 2); simulation on C_17 (B = 30, 60,
  120) agrees. This makes CT63 vacuous for polylog-size hosts. Scripts: audits/scripts/audit_vtw_twin_transfer.py
  (blow-up of any circulant, exact lower bound of the discrepancy given X; reusable for other tests: replace the
  certificate), audits/scripts/audit_r1220_dec.py (brute-force Janson for up-sets).
  Lesson: (4) for every witness built from classes of interchangeable vertices, test 'transfer' functions: certify
  class membership monotonically (largest codegree) and put the literal on a class-mate of the fixed vertex.
  Next (corrected): row 26c-42 = Section 80 (R293 SPG) and later, then as above.

- 2026-12-06, run 76: new since run 75: rounds 1221 to 1226 (item 64 closed, item 65: planted-clique slice target). One
  file (six sections). Row 26c-42i: Sections 84 / 85 scale ERROR (n = number of vertices, while milestone B and the
  B-target are in the number of variables: the per-slice target is (log n)^(o(1))/C(n, 2), not /n); auditor Lemma EW
  (sum over thresholds of the edge-count advantage = E e(Y) - E e(X)) refutes C1225 at that scale (factor log^2 n) and
  removes the 'polynomial slack' of R296; R293 consequence with R288 OPEN GAP ((L, p)-dependent grouping); R293
  (a)-(c), R294, Lemma SLC no gap found; BT bearing overstated (Turan host). Computations r1222 to r1226 not rerun.
  Short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1225_r1226_slice_scale.py (modes ec, slc; reusable: tail(M, a, p) exact binomial tail,
  exact threshold advantage under a density mixture).
  Setup: repository already cloned; 'git checkout -B main origin/main'; add_repo not available.
  Lesson: (1) at every change of witness check what 'n' is (vertices m or variables C(m, 2)) before comparing with
  log2 n negations or with polyloglog/n; (2) for any pair of laws compute E e(Y) - E e(X) first: it must be
  (log n)^(o(1)) (Lemma EW); (3) a grouping lemma proved 'given (L, p)' cannot be plugged into R288.
  Next: row 26c-42 (Section 86 and later rounds) first, then row 26c-34 (ChatGPT notes, two per run; start with
  MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.

- 2026-12-06, run 77: new since run 76: rounds 1227 to 1234 (item 65 closed: density-matched planted clique, C1229,
  (SPR); item 66 opened). One file (nine sections). Row 26c-42j: DPC (R297), MM (R298), NOC (R299) (a)-(c), RDOM (R300)
  no gap found; no ERROR. Section 93 application of RDOM: GAP ((SPR) with Z independent of K false for edge thresholds;
  count-matched coupling is not G(n, .): exact tilt on 5 and 6 vertices), closed by the author's marginal form in
  Section 94 (pushed during the run), which is the best possible use of RDOM. NOC bearing overstated: R_3 is of the same
  order as the second-order term (triangle count, ratio (1 - p)/(3p)). Short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1228_r1233_matched_pair.py (modes dpc, dm, noc, tilt, edge, pred,
  deg; reusable: matched(n, k, p), exact tri_shift / cherry_shift, tail_ge, exact mean of #{deg >= theta} for the
  planted law).
  Setup: repository already cloned; 'git checkout main; git pull --rebase origin main'; add_repo not available.
  Lesson: (1) before calling a one-density statement false, compare the planted shift with the shift bought by the
  allowed extra pairs IN THE SAME UNITS (pairs): planted second-order effect / edge derivative = k^3 z / (4 sigma)
  pairs for degree tails; the auditor got this wrong once in this run and caught it with the exact computation;
  (2) expectations of counting statistics under the planted law are exact sums of binomial tails: use them instead of
  simulations; (3) pull again before writing the revision: the research session may have fixed the point meanwhile.
  Next: row 26c-42 (Section 95 and later rounds, item 66) first, then row 26c-34 (ChatGPT notes, two per run; start with
  MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
  Run 77, second part (row 26c-42k): Section 95 (Lemma SDNF, R301) audited: no gap found, two MINOR points; script
  mode sdnf. Next (corrected): row 26c-42 = Section 96 and later, then as above.

- 2026-12-06, run 78: new since run 77: rounds 1236 to 1242 (item 66: SMON, VB, SXC, RCH, STAR). One file (seven
  sections). Row 26c-42l: R302 to R305 no gap found; R306 (STAR) lemma no gap found, but the comparison clause of (c) with
  the RCH allowance is an ERROR as stated (sup over [p', q1] of phi' against phi'(p); counterexample AND of the whole star,
  magnitudes 1e-245, harmless against tau (1 + Delta I)); restricted statement written in the proof file. MINOR: VB (b)
  display, F174 constants, r1241 heuristic factor. Short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1236_r1241_star_identities.py (modes exact, deg, n6, star; reusable: full enumeration of
  (W, K) on 5 vertices with tables A[K] = E_W m(W + E(K)), exact Russo influences by edge count, SMON lines, SXC
  telescoping; exact binomial tails by lgamma up to n = 10^6).
  Setup: repository already cloned; 'git checkout -B main origin/main'; add_repo not available; numpy / scipy absent.
  Lesson: (1) whenever a bound has a sup over a density interval and is then compared with a quantity at ONE density,
  test AND-like functions (phi' varies by exp(M |q - p|)); (2) float cancellation when phi is near 1: compute complements.
  Next: row 26c-42 (Section 103 and later rounds) first, then row 26c-34 (ChatGPT notes, two per run; start with
  MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
  Run 78, second part (row 26c-34a): MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md audited: no gap found, one
  MINOR wording point; script audits/scripts/audit_multiprobe_sprinkling.py. The other ChatGPT notes (about 55 files in
  proofs/, 40 to 146 lines each; list with 'ls proofs | grep CHATGPT', audited ones have an audits/AUDIT_<name> file)
  are NOT audited; row 26c-34 lists only part of them. Suggested order after the new rounds: the MONOTONE_SPRINKLING_*
  notes (round 25 and later: the 'scalar sprinkling approximation lemma' taken as a premise in Section 93 of
  MILESTONE_B_FILTERS), then MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ (round 22 hypotheses used here).
  Run 79 (2026-12-06, about 23:20 to 23:50 UTC): row 26c-42m, MILESTONE_B_FILTERS Sections 103 to 107 (one long slice, one
  run). Script audits/scripts/audit_r1243_r1247_second_derivative.py (standard library; modes exact 6 s, exh, lv1 2 s, thr,
  tal, slice). Setup: the clone was shallow with a stale local main ('ahead 50, behind 50' is an artefact, not a force
  push): 'git fetch --unshallow origin; git checkout main; git merge --ff-only origin/main'. add_repo not available.
  Lesson: when a 'failed route' note blames a step, test that step on the motivating example (here Cauchy-Schwarz was
  tight for thresholds and the loss was elsewhere); when a later theorem is said to lose a factor against a conjecture,
  compare with how the conjecture is actually USED (the stated R307 condition already contains sqrt(log n)).
  Second part of run 79: Section 108 (R310) audited too (row 26c-42n), script audits/scripts/audit_r1248_window_regularity.py
  (decimal, 13 s). Note for conflict resolution: when the author appends a section while the auditor appends a revision
  at the end of the same file, check afterwards that bracketed annotations are still inside the section they belong to.
  Next: row 26c-42 (Sections after 108, if any), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.

- 2026-12-07, run 80: new since run 79: rounds 1249 to 1254 (item 67 closed by the author; item 68 opened). One file (six
  sections, one slice). Row 26c-42o: R311 to R315 no gap found, five MINOR points with complete arguments in the run 80 revision
  of the proof file; nothing appended to the shared files (no GAP, no ERROR). Script:
  audits/scripts/audit_r1249_r1254_vertex_layers.py (3 s; reusable: p-biased Fourier transform on the 10 pairs of 5 vertices,
  exact planted law by summing over xi, moments m(S), Mobius transform over vertex sets, exact log binomial tails, t(n, p)).
  Setup: repository already cloned (shallow, stale local main): 'git fetch --unshallow origin; git checkout -B main origin/main'.
  add_repo not available; numpy / mpmath absent (author scripts r1249 to r1253 cannot be rerun; r1254 can).
  Lesson: when a table is said to follow from a forced constraint, recompute it with exactly that constraint (here 1/n + tau/N
  against 1/N); when a proof says 'absorbed', look for the concave majorant.
  Next: row 26c-42 (Sections after 114, item 68, if any), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 81: new since run 80: rounds 1255 to 1261 (item 68: repairs; R316 to R321, F181). One file (seven sections).
  Row 26c-42p: R316 to R320 no gap found; R321 (Lemma ULR) part (b) GAP repaired (auditor Lemma ULR' in the run 81 revision of
  the proof file); F181: ERROR in the quoted repair cost, counterexample itself confirmed. Short entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1255_r1261_repairs.py (0.7 s; modes dnfh, cnfh, adh, f181,
  anc, ulr; reusable: minimal(), mobius(f, K), trunc_formula(f, K, v) = sum of Df over sets of size >= v).
  Setup: repository already cloned (stale local main, origin history looks rewritten because the clone is shallow):
  'git checkout -B main origin/main'. add_repo not available; mpmath absent (author scripts r1255 to r1258 not rerun).
  Lesson: (1) a Mobius transform of a 0/1 up-set indicator is not bounded by 1 in absolute value: test any 'count the supports'
  bound on f = 1[|U| >= 2]; (2) when an author names 'the minimal repairs' of an example, enumerate them by brute force on 7
  vertices before believing the cost.
  Second part of run 81: Section 122 (R322, Lemma ANCs) audited too (row 26c-42q): no gap found, one MINOR; script mode ancs.
  Next: row 26c-42 (Sections after 122, item 68, if any), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 82: new since run 81: rounds 1263 to 1269 (item 68 closed, item 69: R323 to R329, F182, F183). One file (six
  sections). Row 26c-42r: R323, R324, R326, R327 no gap found; R328 / R329 deduction of (H2): GAP repaired (the tail
  Pr[|K| >= 2 kappa] is only n^(-0.386 C) for kappa = C ln n; split at mu* = n^(1/8)); C1265 false as stated, one sentence of F182
  wrong (Section 123 silently replaces 'minimal repairs' by 'all V(F_t(W)) inside K'; with a common pair e0 inside K the larger
  event has probability about a^2). Short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1263_r1268_dnf_union.py (50 s; modes defs, kfd, lin, tail; reusable: events(D, W, K) returns failure,
  union of all V(F_t) inside K, union of minimal repairs inside K, on 5 vertices with pair bitmasks; logbintail).
  Setup: repository already cloned (stale local main): 'git checkout -B main origin/main'. add_repo not available.
  Lesson: (1) when a section recalls an event 'from Section X', compare the two definitions word for word and test the difference
  on a DNF whose terms share one pair; (2) when a proof says 'a binomial tail', evaluate it at the boundary of the regime;
  (3) in test scripts draw probabilities from an explicit list (a random fraction 3/2 produced a false alarm).
  Second part of run 82: Sections 129, 130 (F183, R330 Lemma KER1) audited too (row 26c-42s): no gap found; script mode ker1.
  Next: row 26c-42 (Sections after 130, item 69, if any), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first; new ChatGPT
  rounds 61 to 65 are also unaudited), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 83: new since run 82: rounds 1271 to 1276 (item 69 closed, item 70: R331 to R336, C1276). One file (six sections,
  one slice). Row 26c-42t: R331 / R332 (b) GAP repaired by auditor Lemma ENC (encoding W -> W + G with a branching reconstruction;
  gives Pr[B'_{v_0}] <= C a^(v_0) for every bounded-width DNF and, as Corollary ENC', n^(-5 + o(1)) for polynomial size and support
  n^(o(1)): this would settle C1276; it is an AI argument, flagged for a human reader); R336 GAP repaired (v_0 >= 8; tail n^(eps/3));
  ERROR in the calibration of Section 132; R333, R334 no gap found; R335 sketch. Short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1271_r1276_heavy_pairs.py (3 s; modes dec, enc, hvy, eta, exp, unif; reusable:
  valid(E, G), decode(E, k), minimal missing sets on 5 vertices).
  Setup: repository already cloned (detached HEAD, stale local main): 'git checkout -B main origin/main'. add_repo not available.
  Lesson: (1) when two lemmas are chained, compare the residual / witness definitions word for word (light residual against full
  residual); (2) for 'expected number of pivotal structures on the failure event' try the encoding W -> W + G before any Janson
  argument; (3) recompute every exponent when a split point is moved (n^(1/8) to n^(1/2) changed the admissible v_0 from 5 to 8).
  Next: row 26c-42 (Sections after 136, item 70, if any; check whether the author adopts or refutes Lemma ENC), then row 26c-34
  (ChatGPT notes: MONOTONE_SPRINKLING_* first; ChatGPT rounds 61 to 70 are also unaudited), then SLICE_STRENGTH_FQ_CLAUDE from line
  233, the rest of row 26c-5 and items 27 to 29.
  Second part of run 83: Sections 137, 138 (F185, F186, C1277, C1278) audited too (row 26c-42u): no gap in F185 / F186; one
  annotation (recursion inequality of C1278). Next: Sections after 138.
- 2026-12-07, run 84: new since run 83: rounds 1279 to 1284 (item 70 closed, item 71 opened: R337 to R341, F187, F188). One file
  (six sections, 240 lines). Row 26c-42v: R337 (SLS), R338 (ENC-m), R340 (RMI): no gap found; R341 (CT68') no gap found, conditional.
  ERROR 1: Section 141 (a) (also in the registry row of R339) and Section 143 (a): 'the edge-count threshold satisfies (**)' mixes a
  mixture-averaged left side with a pointwise right side; with one convention the threshold violates (**) / (H2') at
  kappa = Theta(log n). ERROR 2: Section 144 heuristic (target of item 71): the Moebius transform of [x in U, U - x meets S] is
  not supported on sets of size <= 2 (mu = (-1)^(|S'|+1) on every star). Two MINOR. Five annotations and an Auditor revision in
  the proof file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1279_r1284_slices_repairs.py (0.5 s; modes sls, rmi, moeb, thr; reusable: random circuits with NOT gates and
  forced negation outputs, exhaustive repair counts on 5 vertices, Moebius transform on subsets of K).
  Setup: repository already cloned (detached HEAD): 'git checkout -B main origin/main'. add_repo not available.
  Lesson: (1) when a ratio 'left side / allowance' is computed, check that both sides use the same density convention (pointwise
  in p or mixture average); (2) 'supported on small sets' claims about Moebius transforms of ORs are false by default: compute
  mu on 3 points first.
  Next: row 26c-42 (Sections after 144, item 71), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first; ChatGPT rounds 61 to
  73 are also unaudited), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 85: new since run 84: rounds 1285 to 1291 (item 71: R342 to R346, C1283 to C1288, F189). One file (seven
  sections, 240 lines). Row 26c-42w: R342 (CSV), R343 (GEO), R344 (GEO-Phi), R345 (COMP), R346 (LAT): no gap found. ERROR in data:
  two entries of the table of Section 146 (v_0 = 7, n = 1e5 and 1e6) are float noise (lgamma); exact 5.946e-10 and 4.376e-12.
  Auditor identity: sum_r w_r A(m, r, s) = sum_{j >= s} C(m, j) Delta^(j-1) w(1) for arbitrary weights (unifies CSV (b), GEO (a),
  LAT (a)); hence no separate 'non-geometric correction kappa^2 / n' (C1284 refined, part (i)), and the applications need small
  higher differences of the threshold law: ratios 1 + o(1) (C1288, local limit theorems) give first-order cancellation only
  (weights 1 + eps (-1)^r). Two MINOR (single cosets can vanish; R345 not applicable as stated to linked thresholds in Section
  151). Five annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1285_r1291_signed_tail.py (6 s; modes csv, fd, geo, phi, comp, dep, lat, rho,
  osc; reusable: polynomials in eps as dicts, tail_poly(F, subs, v0) for polynomial-valued set functions, weighted(...) for
  sums over threshold vectors, exact binomial weights binom_weights(n, d, M)).
  Setup: repository already cloned (detached HEAD): 'git checkout -B main origin/main'. add_repo not available. numpy is installed
  (author Monte Carlo scripts run in 1 to 5 s; r1289 and r1291 need arguments 'n S v0 [s]').
  Lesson: (1) when a script reports a ratio below 1e-8 computed from lgamma weights, recompute in exact rationals; (2) for any
  'sum over thresholds with weights' identity, look for the finite-difference form: it tells which smoothness is really needed;
  (3) test 'smooth law' heuristics on weights 1 + eps (-1)^r.
  Next: row 26c-42 (Sections after 151, item 71 rounds 1292, 1293 and the closing summary; check the use of C1288), then row 26c-34
  (ChatGPT notes: MONOTONE_SPRINKLING_* first; ChatGPT rounds 61 to 73 are also unaudited), then SLICE_STRENGTH_FQ_CLAUDE from line
  233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 86: new since run 85: rounds 1292 to 1299 (R347 to R352, C1289 to C1292), one file, eight sections, 265 lines;
  round 1300 arrived during the run (not audited). Row 26c-42x. R347 (a), (b), R348 (ONE), R349 (DIFF, the run 85 identity adopted
  by the author with a second proof), R350 (SPLIT), R351 (LOCPAT), R352 (REM): no gap found. ERROR: R347 (c), Pr[|A| >= j] <=
  C(k, j) (rho kappa / n)^j is false as an inequality (exact: joint activity of two distinct-vertex degree gates is 1.44 times
  the square at n = 100, kappa = 6; 52 times for two levels at one vertex; the author's own table exceeds the bound). Repaired
  for degree-threshold gates at pairwise distinct vertices (auditor Lemma ACT', complete proof, checked numerically); OPEN GAP for
  general vertex-local gates. Three MINOR (misprint in the generating function of Lemma ONE; wording of the corner term; d_g =
  r(W) only for the edge count). Four annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1292_r1299_active_split.py (about 105 s; modes act, actc, one,
  diff, split, rem; reusable: act_probs(n, a, d) exact activity probabilities of one and two degree gates, brute_act for n = 5,
  rand_monotone, exact Pr[NC] enumeration at n = 5 in mode_rem).
  Setup: repository already cloned (detached HEAD): 'git checkout main && git pull --rebase origin main' worked. add_repo not
  available. Section 160 was pushed by the research session 25 minutes into the run: pull before editing the proof file.
  Lesson: (1) any bound of the form Pr[j events] <= (single probability)^j needs an independence argument: compute the exact
  ratio for j = 2 first; (2) compare a claimed bound with the author's own table (here the table already violated it).
  Next: row 26c-42 (Sections from 160, item 72; check uses of R347 (c)), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_*
  first; ChatGPT rounds 61 to 73 are also unaudited), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and
  items 27 to 29.
- 2026-12-07, run 87: new since run 86: rounds 1300 to 1307 (Sections 160 to 167). Audited Sections 160 to 164 (R353 to R357), one
  file, row 26c-42y. R353 (DISJ), R354 (DIFF-Phi, SUB), R355 (EDGE), R357 (DEG-EDGE), F190: no gap found. R356 (BIN-DIFF): gap
  repaired, statement unchanged (step (ii): |H'| <= C (1 + |z|) / sigma is false on the window for j > sigma (1 + |z|), correct with
  sqrt(j); polygamma bound not uniform in m; Cauchy radius; step (iv) not by log-concavity). One annotation and an Auditor revision
  in the proof file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. The author adopted the run 86 findings
  in Section 162 (R347, R348 rows aligned): checked, consistent. Script: audits/scripts/audit_r1300_r1304_count_thresholds.py
  (about 205 s; reusable: tail(f, subs, v0), fdiff, pmf_ints(M, pn, pd) exact binomial numerators, modes edge / deg for exact
  conditional tails of count thresholds).
  Setup: repository already cloned (detached HEAD): 'git checkout main && git pull --rebase origin main' worked. add_repo not
  available. Bash was refused for the first minutes of the run (transient): read with Read / Grep and write the script meanwhile.
  Lesson: (1) in 'derivative bound on a window' arguments, check the bound at the far end of the window for the largest allowed j;
  (2) bounds on psi^(m) or on Taylor coefficients quoted as 'C (m - 2)! u^(-(m-1))' are usually not uniform in m: use the exact series.
  Next: row 26c-42 (Sections 165 to 167 and later, item 73: R358 CHF, R359 MESO; read the corrected Section 167), then row 26c-34
  (ChatGPT notes: MONOTONE_SPRINKLING_* first; ChatGPT rounds 61 to 76 are also unaudited), then SLICE_STRENGTH_FQ_CLAUDE from line
  233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 88: new since run 87: rounds 1308 to 1311 (Sections 168 to 171). Audited Sections 165 to 169 (R358 to R361), one
  file, row 26c-42z. R358 (CHF), R361 (PAR), Lemma MESO proper: no gap found. R359: the Fourier form of the window error is false as
  displayed (sum over integers against integral; g-hat outside [-pi, pi]); corrected with two more terms, consequence unchanged.
  R360 (DEC1): ERROR, the factor 2 theta is wrong (Q sums over u < w; counterexample n = 3); corrected form DEC1' (also allows terms
  linear in the star of v, needed under conditioning on pairs touching K) and a proved rate DEC1'' valid on all of |theta| <= pi:
  the 'gap near pi' (C1297 (b)) does not exist; only C1297 (a) and C1296 (i) remain. Six annotations and an Auditor revision in the
  proof file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1305_r1309_fourier_triangle.py (about 45 s; reusable: dec_exact(n, m, pnum, pden, coeffL, coefStar, grid)
  exact characteristic function of the perturbed triangle count and exact decoupling bounds, alt_count(m, 2r) number of alternating
  matrices over GF(2) by rank, gf2_rank on bitmask rows).
  Setup: repository already cloned (detached HEAD): 'git checkout -B main origin/main' worked. add_repo not available.
  Lesson: (1) in a decoupling / Cauchy-Schwarz step, test the displayed bound exactly at n = 3 before anything else; (2) a Monte
  Carlo mean of products misses rare events of probability 2^(-m): compute the exact value at special theta; (3) sum over integers
  against integral: always a term l sup |G''| / 2.
  Next: row 26c-42 (Sections 170 onward if lemmas appear; check whether later rounds use DEC1 with 2 theta), then row 26c-34
  (ChatGPT notes: MONOTONE_SPRINKLING_* first; ChatGPT rounds 61 to 78 are also unaudited), then SLICE_STRENGTH_FQ_CLAUDE from line
  233, the rest of row 26c-5 and items 27 to 29.
  Second file of run 88: MONOTONE_MATROID_LARGE_CONTRACTION_ROBUSTNESS_CHATGPT.md (ChatGPT round 19), row 26c-34b: no gap found in
  the elementary part; conditional on a cited theorem that could not be opened (web fetch asks for a permission nobody answers in
  a scheduled run: do not spend time on fetches; note the citation as unchecked). Script: audits/scripts/audit_matroid_large_contraction.py
  (4 s; reusable: rank_law(k, u) exact rank distribution of a uniform k x u binary matrix, echelon / reduce_mod for quotients).
  Unaudited ChatGPT MONOTONE_* notes (58 to 131 lines each): FRACTIONAL_DIRECT_SUM_ADAPTIVE_FACES, HYPERPLANE_{BIDIRECTIONAL_ADAPTIVE_SPRINKLING,
  CONDITIONAL_PIVOTAL_INFORMATION, MINMAX_EXPERIMENTS_AND_SLACK, ORDERED_PIVOT_MATCHING, OUTPUT_CERTIFICATE_TRUNCATION,
  PROBE_ROBUSTNESS_MINOR_COMPLETION, SHARP_THRESHOLD_CROSSING_RANK}, MATROID_{GLOBAL_HYPERPLANE_WITNESS, NEGATION_TRADEOFF},
  NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION, SHARED_MATRIX_CODE_CONTRACTION, SPRINKLING_{APPROXIMATION_GATEWISE_OBSTRUCTIONS,
  COMMON_AMORTIZATION_SEPARATOR}; plus about 25 HARDNESS_MAGNIFICATION_*, UNIFORM_ACC_* and CLIQUE_* ChatGPT notes.
- 2026-12-07, run 89: new since run 88: rounds 1312 to 1318 (Sections 172 to 178); round 1319 (Section 179) arrived during the run
  (not audited). One file, row 26c-42za. R362 (BAL), R364 (TAU), R365 (MDIFF), R367 (QENC, conditional on auditor ENC'): no gap
  found. R363 (CUM): gap repaired in the perturbed case (A^r = A^2 A^(r-2): a factor (log n)^2 dropped; auditor Lemma CUM':
  Y_tau = 1_tau + sum_{e in tau} a_e X_e / (m - 2) is bounded by 2 with the same dependency graph, so |theta| <= c / m holds with the
  perturbation; the C1300 window becomes c / n <= |theta| <= C sqrt(log n) / n). R366 (CTC): sketch, no gap found in the reduction;
  (J) must be conditional on the pattern. Five MINOR. Seven annotations and an Auditor revision in the proof file; short entries
  appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1312_r1318_bal_cum_mdiff_qenc.py (1.5 s;
  reusable: mobius / tail on subsets, tri_dist(m, a) exact law of the perturbed triangle count, cumulants(dist, total, rmax) exact
  cumulants from a law, continuous log of a characteristic function along a grid).
  Setup: repository already cloned (detached HEAD): 'git checkout main && git pull --rebase origin main' worked. add_repo not
  available (ToolSearch finds nothing).
  Lesson: (1) when a cumulant / moment bound is quoted with a uniform bound A on the summands, count the powers of A (A^r, not
  A^(r-2)); (2) a linear perturbation of a U-statistic can be spread over the higher-order summands, which removes it from the
  bound; (3) evaluate 'n^(o(1))' factors at explicit n: here (log log n)^5 / log n > 9 up to n = 10^1000.
  Second part of run 89: Section 179 (F192; one MINOR, sketch not audited) and a second pass on auditor Lemma ENC / Theorem ENC /
  Corollary ENC' (run 83): reread step by step and the decoder executed on 12 DNFs over 5 vertices (audits/scripts/audit_enc_decoder.py,
  0.2 s): no gap found; the count N(k, q) is far from attained (452 preimages against 1.15e18).
  Next: row 26c-42 (Section 180 onward, item 74: C1304; check whether CTC is used with the unconditional (J) and whether the
  author adopts CUM'), then row 26c-34 (ChatGPT notes:
  MONOTONE_SPRINKLING_* first; list at the end of the run 88 entry), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
- 2026-12-07, run 90: new since run 89: rounds 1320 to 1324 (Sections 180 to 184, item 74 closed); rounds 1325, 1326 (Sections 185,
  186: R368, R369) arrived during the run. One file, row 26c-42zb. No R-numbered result in scope. ERROR in the reading of a
  computation (Section 182): 'm = 10 n cancels, m = n does not' is a fluctuation of single runs on different random circuits (ten
  seeds per size and fresh-sample reruns of the two original circuits: signed tails equal within errors, about -30 / N, ratios 0.041
  (noise 0.016) and 0.023 (noise 0.012)); the test is not in the mean-field regime (at most 12.5 gates per pattern). F194 reproduced
  independently ((A) fails already at m = n). r1324 reproduced. Five annotations and an Auditor revision in the proof file; short
  entries appended to AUDIT.md and CHANGELOG.md. Scripts: audits/scripts/audit_r1320_r1324_pool_active.py (pool DIR / active),
  audits/scripts/audit_r1322_same_circuit_fresh_samples.py (the author's r1322 with the sample generator reseeded after the circuit
  is fixed: args n m S circuit_seed v0 sample_seed; 12000 samples take about 10 s for m = 40 and 15 s for m = 400).
  Setup: repository already cloned; local main was 50 behind / 50 ahead of origin (stale shallow copy with no auditor work): 'git
  checkout main && git reset --hard origin/main' used once, before any work. numpy 2.5 and scipy 1.18 are installed.
  Lesson: a Monte Carlo comparison of two configurations must use several seeds per configuration and separate the randomness of
  the object (circuit) from that of the samples; rerun the author's script on other seeds before reading any 3 se effect.
  Second part of run 90: Sections 185, 186 (row 26c-42zc). R368: ERROR in the scaling (k^3 / (Delta n) for every fixed L; exact cycle
  counts L = 3 to 6). R369 Lemma AND2: lemma no gap found; near-locked Reading: gap repaired; locked case with offset is flat.
  Script: audits/scripts/audit_r1325_r1326_walks_and2.py (cycles / and2; reusable: cycles(L), expected cycle counts with j vertices
  in a planted set; Moebius transform on subsets of K and signed tails of two-threshold gates with float binomial weights).
  Lesson: (1) 'first-order cancellation' under density matching removes only configurations with ONE planted pair: always look for
  the next configuration (two adjacent planted pairs), not the fully planted one; (2) a script with an unused offset parameter
  (c0) is a sign that the special case was the only one run: vary it; (3) when an expansion is claimed 'bounded' in a degenerate
  regime, compare with the trivial bound.
  Next: row 26c-42 (Section 187 onward, item 75), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest
  of row 26c-5 and items 27 to 29.
- 2026-12-07, run 91: new since run 90: rounds 1327 to 1329 (Sections 187 to 189). One file, row 26c-42zd. R370 (TAILF), R371 (FLIP):
  no gap found; Proposition FLIP vs SPR (R372 / F195): sketch, no gap found given the stated regularity of I_q. No GAP, no ERROR;
  ten MINOR, five annotations and an Auditor revision in the proof file; nothing appended to the shared files. Author's scripts
  r1327, r1328 reproduced exactly, r1329 on five other seeds (R between 1.11 and 1.62). Script:
  audits/scripts/audit_r1327_r1329_tailf_flip.py (0.5 s; reusable: moebius_tail (direct definition), tailf (closed form), B(k, v0),
  monotone(n) all monotone functions on n points as tuples (n <= 5), rem(n, kappa, v0) weighted binomial remainder).
  Setup: repository already cloned (detached HEAD, local main stale 50 / 50 with no auditor work): 'git checkout main && git reset
  --hard origin/main' before any work. add_repo not needed.
  Lesson: (1) when a lemma has a factor (log n)^(v_0), check at each use whether v_0 is constant (CT68') or growing (C1252);
  (2) recount 'x of y cases' claims from the script output; (3) a vanishing tail in a table is usually a Moebius-degree fact:
  compute the degree before reading it as decay.
  Next: row 26c-42 (Section 190 onward, item 75 rounds 6 to 10), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 92: new since run 91: rounds 1330 to 1336 (Sections 190 to 196). One file, row 26c-42ze. R373 (NEWTON), R375 (INC),
  R377 (NEWTON'), R378 (STAR): no gap found. R379 (VJUNTA): gap repaired in the bound (auditor Lemma VJUNTA': Delta^u a-bar(0) is
  the expected Moebius coefficient over a uniform u-set and vanishes unless the set lies in S; bound sum C(k,u) 2^(u-1) C(s,u)/C(n,u),
  sharp, no 2^s). ERROR: literature sentence of Section 192 on threshold width (edge majority). GAP: Friedgut-Kalai inference in
  Observation 196.1. Seven MINOR, nine annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1330_r1336_newton_inc_star_vjunta.py (15 s; reusable:
  newton_err(a, k, v0) exact on Fractions, beta(k, v0) TAILF weights, brute-force tail on 5 vertices, decimal max-degree Poisson
  model model(n, d, k) with exact Russo influence, replacing the author's mpmath scripts).
  Setup: repository already cloned (detached HEAD): 'git checkout -B main origin/main' before any work. mpmath and numpy are NOT
  installed in this run (the author's r13xx scripts cannot be run as they are; use decimal / fractions).
  Lesson: (1) high-order differences of an averaged profile are expected Moebius coefficients over a uniform set: use the
  pairing argument before any coefficient expansion; (2) 'rho = 1 exactly' type identities: check product measure against
  mixtures; (3) check the direction of every quoted threshold theorem with the edge-majority example.
  Next: row 26c-42 (Section 197 onward, item 76), then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 93: new since run 92: rounds 1337 to 1343 (Sections 197 to 204); round 1344 (Section 205, status table)
  arrived during the run and was read. One file, row 26c-42zf. R382 (PROJ), R383 (VSPEC, Corollary CS): no gap found. R385
  (LAYERS): ERROR in the statement for fixed epsilon > 0 (v_c <= t - 1 always, so the window has k - t + O(1) layers, of order
  epsilon log n, not O(log log n)); gap repaired by auditor Lemma LAYERS' (t - C_1(p, epsilon) <= v_c <= t - 1; uses the exact
  identity T_v = C(k, v) / sqrt(E #K_v) and log-concavity of E #K_v). GAP in the constant of C1312 (same repair). C1313 and the
  chain of Sections 203 to 205 are valid as written for k <= t + O(log log n) (k = t suffices for the route). Five MINOR. Eleven
  annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1337_r1343_proj_vspec_layers.py (7 s; reusable: exact p-biased transform on 5 vertices with
  Fractions (g(S) = E[f prod (x_e - p)]), span spectrum c_v and W_v, logE / logT / tclique / vc_of for the layer bounds,
  Newton top-window mass with Decimal).
  Setup: repository already cloned (detached HEAD): 'git checkout -B main origin/main' before any work. numpy present, mpmath absent.
  Lesson: (1) when a bound is said to hold 'up to k - O(.)' for a range of k, test the two ends of the range of k, not only
  the default k; the author's own table contained the counterexample rows; (2) rewrite Cauchy-Schwarz layer bounds as
  (combinatorial factor) / sqrt(expected count): convexity claims and thresholds become transparent; (3) lgamma differences
  at n >= 1e12 are noise: use sums of logs; (4) do not move annotations with a regex that stops at the first ']'.
  Next: row 26c-42 (Section 206 onward, item 77: approximators on the top window; check that item 77 uses the corrected window),
  then row 26c-34 (ChatGPT notes: MONOTONE_SPRINKLING_* first), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
- 2026-12-07, run 94: new since run 93: rounds 1345 to 1350 (Sections 206 to 211); round 1351 (Section 212, R394) arrived during
  the run and was read once. One file, row 26c-42zg. R387 (WERR), R389 (PROD), R393 (MU), R394 (CIDU-P, model): no gap found.
  R388 (CIDW): ERROR, already withdrawn by the author (F202); added: the n = 7 table refutes only the proof, and the displayed
  inequality itself fails for D = OR of all pairs in a 30-set at p = 0.02, n = 1e10. R390 (CROSS) and the consequence under
  R392: OPEN GAP (five points; corrected form of the reduction with v_0 = v_c + 1 in the Auditor revision). R391 (SMD): model
  only; r = 1 proved by the auditor without the model. ERROR in Section 211: '|window| <= H1 + U2' is false (three disjoint
  pairs). Eleven annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1345_r1350_werr_cross_mu.py (32 s; reusable: profile_cv(nv, k, abar)
  layer coefficients c_v of any averaged profile, dnf_stats(nv, terms, vc, p) exact window / H1 / U2 / family count of a
  clique-indicator DNF with Lemma MU asserted, tclique, vc_of, B(k, v0)).
  Setup: repository already cloned (detached HEAD): 'git checkout -B main origin/main' before any work. numpy present, mpmath absent.
  Lesson: (1) when the author withdraws a lemma on numerical evidence, check that the evidence violates the STATEMENT and not
  only the proof; (2) a 'max over conditioning patterns' in a sketch: test it on a single monomial with an adversarial pattern;
  (3) pointwise smallness never bounds a Moebius tail: multiply by the l1 norm B(k, v_0); (4) the window of any profile is the
  averaged tail of order v_c + 1: use it instead of 'Tail_5 minus middle layers' whenever the measure is not a product.
  Next: row 26c-42 (Section 213 onward, item 77 rounds 8 to 10; second reading of Section 212), then row 26c-34 (ChatGPT notes),
  then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 95: new since run 94: rounds 1352 to 1358 (Sections 213 to 219); round 1359 (Section 220, R401, F204) arrived
  during the run and was not audited. One file, row 26c-42zh. R395 (CIDU-S): gap repaired (r = 0 terms; statement unchanged).
  R396: ERROR in the petal count and table (sign). R397 (PREC), R400 (PREC1), F203, classical accounting: no gap found.
  R399: one-sided hypothesis, valid through PREC1 only. Synthesis of item 77 contradicts the OPEN GAP of run 94 (annotated).
  Ten annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1352_r1358_sunflower_prec.py (7 s; reusable: exp_tail(g, thr, D) with
  Fraction or Decimal, sunflower_exact(c, P, L, k, n, vc, p) exact E|window| and family count of a sunflower DNF).
  Setup: the clone is shallow and local main may be far behind: 'git fetch --deepen=400 origin main; git checkout main;
  git merge --ff-only origin/main' (a 'forced update' message on fetch is the shallow boundary, not a rewrite). numpy present,
  mpmath absent (use decimal).
  Lesson: (1) when a proof counts families of terms by a generating function, check which terms the generating function
  leaves out (here: terms whose missing set is the shared core's); (2) recompute every 'r needed' formula from the inequality:
  a sign in a logarithm changed two table entries from 0 to 1e29 and 1e45; (3) a one-sided advantage bound is only usable
  with a dominating law: check each use of PREC for the absolute value.
  Next: row 26c-42 (Section 220 onward, item 78 rounds 5 to 10: R401, F204; check that the dominated setting is used and
  how delta(k) is estimated), then row 26c-34 (ChatGPT notes), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29. The literature statements of Sections 216 to 218 need a run with source access.
- 2026-12-07, run 96: new since run 95: rounds 1359 to 1365 (Sections 220 to 226). One file, row 26c-42zi. R402 (HARRIS), R403
  (HARRIS-S): no gap found. R406 FLOOR: ERROR in the scaling law of the negative floor: in the author's independent-degree model
  the matched min-degree advantage is of order k^3 log n/n^2 for n >> k^2 log n (2.6e-7 at n = 1e6), not k^2 sqrt(log n)/n^(3/2);
  F207, the 1.5 log2 n cap and the necessity of C1319 are unsupported for large n. TWODIR: slice count 2^(t+1) - 1, not 2t + 1
  (conclusions unaffected). R404 (ii) false (author corrected in 224). R407 (ii): the negative advantage is a(0) - null, not the
  low planted layers; absorption by the R385 allowance is an OPEN GAP. Eleven annotations and an Auditor revision in the proof
  file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1359_r1365_harris_floor.py (25 s; reusable: adv_exact(nv, k, p, terms, S) exact advantage of an OR of
  clique indicators under N + K_k on 5 or 6 vertices; coupled Monte Carlo of min degree on true graphs; sf_table Decimal
  binomial tails and Newton layers of a(i); T6 scan of the min-degree advantage up to n = 1e6 with scipy logsf).
  Setup: clone present; 'git fetch origin main; git checkout main; git pull --rebase origin main' worked. numpy and scipy present,
  mpmath absent (author scripts of s41 cannot be run; reimplement).
  Lesson: (1) a scaling law fitted on n <= 800 with k about 2 log2 n: push the same model to n = 1e6 before believing it; here
  the planted shift b = k/2 exceeded sd/z only for small n; (2) when a law is 'matched', first-order terms cancel for EVERY
  smooth statistic: look for the second-order term; (3) for a monotone m and W + E(V) >= W, a(k) - a(0) >= 0: a negative
  advantage can only come from the comparison of W with the null; (4) check slice counts against PREC: 2^(t+1) - 1.
  Next: row 26c-42 (Section 228 onward, item 79: check whether Threads A, B use the 1.5 log2 n cap, R407 (ii) or the 5e-3 residual of R408), then row 26c-34
  (ChatGPT notes), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
  Second part of run 96: Section 227 (round 1366, R408), row 26c-42zj: law no gap found; table reading ERROR (edge count exact
  4.5e-4 at n = 200; max-over-theta estimator has a selection bias of about 2.5 standard errors). Script:
  audits/scripts/audit_r1366_degcorr_edgecount.py (reusable: exact edge-count law of a planted model with independent pair
  classes via fftconvolve; split-sample advantage estimator; independent-degree model of min and max degree).
  Lesson: (5) whenever a statistic is a sum of independent pairs given K, compute its advantage exactly before trusting a
  Monte Carlo table; (6) a max over thresholds needs a split-sample estimate.
- 2026-12-07, run 97: new since run 96: rounds 1367 to 1370 (Sections 228 to 231). One file, row 26c-42zk. R410 (QSF-ACC):
  OPEN GAP: with clique-indicator approximators the AND gate has a closure error (K_A and K_A' present, K_(A u A') absent) that
  the lemma does not charge; under Y = X + K_k it is 0.016 to 0.15 per gate of two disjoint edges at n = 2^64. Obstructions
  (OBST, OBST-V, CLQF, F209 to F211) stay valid a fortiori; C1320, C1320' lack the term. R409: two wrong null reference values
  (codeg^2: script uses p instead of p^2 inside K; triangle variance: factor 2), and sum deg^2 measured on the wrong scale
  (dispersion statistic shifted by -0.037 sd). R411 OBST-V: gap repaired (constants; l = 2 false for small S). R412 CLQF: no
  gap found; F211 boundary is (ln n)^3/(ln l)^2 = (ln n)^2.15 to 2.3 at n = 2^64 to 2^1024. Eight annotations and an Auditor
  revision in the proof file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Scripts:
  audits/scripts/audit_r1367_r1370_moments_accounting.py (5 min; reusable: exhaustive triangle variance and codegree moments on
  5, 6 vertices, PY_event exact P_Y of an edge set, clqf with exact log-binomials) and audits/scripts/audit_r1370_clqf_boundary.py
  (11 s; fast recurrence for max_b ln M_b).
  Setup: clone present but local main stale and shallow: 'git fetch origin main; git checkout -B main origin/main' (only when
  local main has no unpushed commits). numpy and scipy present, mpmath absent. Importing an author module rewrites its tracked
  __pycache__ file: set sys.dont_write_bytecode or 'git checkout' the .pyc before committing.
  Lesson: (1) in any approximation-method accounting under a law with background edges, check the closure step: AND of two
  clique indicators is not the clique on the union; (2) a 'null' computed by reusing the planted formula with inside = p: check
  every place where 'inside' stands for a product of two edges; (3) when a shift is quoted in sd units of a statistic that is
  dominated by a matched lower-order statistic (sum deg^2 by the edge count), project it out first; (4) a boundary
  'k < (ln n)^3/(ln l)^2': evaluate it at the table's n before summarising it as (ln n)^3; (5) math.sqrt(lo * hi) overflows
  for hi near 1e304.
  Next: row 26c-42 (Section 232 onward, item 79 rounds 7 to 10: check whether the closure loss is charged, and which k regime
  C1320' is used in), then row 26c-34 (ChatGPT notes), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and
  items 27 to 29.
- 2026-12-07, run 98: new since run 97: rounds 1371 to 1378 (Sections 232 to 239). One file, row 26c-42zl. C1322' (the
  refined target of item 80) is FALSE: tribes (OR of m ANDs of width w, q^w = 10/m) with relative advantage delta on half of
  the tribes give sum |phi| = delta w m/(2 (m - 1)) while max a/q = delta and sum q Inf < 1 (exact ratio 1347 at m = 20,
  w = 2560). R413 RANDF: no gap found; kernel criterion completed for every b (author scanned a subset); it also closes the
  window of term sizes left by run 97. R415 TL (ii): overstated (J q = 1 coincidence). R414, R416, R417, R418, R420: no gap
  found (brute force over all orders). Added a short lemma: W_j <= 3 for every monotone remainder (answers the open question
  of Section 237). R420 case (i) is exactly the flat OR. Seven annotations and an Auditor revision in the proof file; short
  entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1371_r1378_differential.py
  (6 s; reusable: randf_check (all kernels, log space, no mpmath), shapley_orders (brute force), tribes_phi (closed form),
  generic multilinear d1, d2, phi_exact).
  Setup: as in run 97 ('git fetch origin main; git checkout main; git pull --rebase origin main' worked; add_repo tool was
  not available, the clone already had push access configured). numpy present, mpmath absent.
  Lesson: (1) a numerical 'no cancellation' claim on equal gates: compute the first-order charge in closed form and look for
  a vanishing factor (here 1 - J q); (2) a target of the form 'max a/q times influence at the endpoint q': test tribes with
  saturated OR and signal on half of the blocks (influence at q is tiny, second derivatives along the path are not);
  (3) sum_i q_i |d_ij R~| is bounded by the path derivatives of R(x_j = 1) and R(x_j = 0): use this before searching for
  blow-ups of interaction weights; (4) sign conditions 'on the whole segment [0, q]' are very restrictive near t = 0.
  Next: row 26c-42 (Section 240 onward, item 80 rounds 5 to 10: check whether C1322' or max a/q is still used), then row
  26c-34 (ChatGPT notes), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 99: new since run 98: rounds 1379 to 1385 (Sections 240 to 246). One file, row 26c-42zm. R428 (JH): the
  displayed envelope max{e^(Delta/2-1), sqrt(Delta/e)} is exponential in Delta; refined and proved (e^(Delta/2-1) for
  Delta <= 1, sqrt(Delta/e) for Delta >= 1): gap repaired. C1322' (false since run 98) is still carried as open by the
  author, and 'holds with C = 2 on everything tested' fails on two disjoint ANDs of width 3 at q = 0.99 (ratio 2.91).
  R421, R422, R424, R425, R427: no gap found, exact tables reproduced with Decimal. Mediant bound proved for edge-disjoint
  terms. Eight annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1379_r1385_coupling_jh.py (3.5 min; reusable: rho (Decimal),
  matched-law flip table, u_table / shapley for couplings on 4 gates, exact enumeration of clique families on n = 6).
  Setup: as in run 98 (add_repo tool not available; clone had push access). numpy present, mpmath absent (author scripts
  r1379_relative_adv, r1384_matched_flip cannot run; Decimal with prec 260 replaces them).
  Lesson: (1) an envelope 'max{A, B}' derived from 'min{...}': evaluate it at large parameters before quoting its growth;
  (2) a hill climb that reports a worst ratio: test saturated tribes with signal on half of the blocks inside the same
  class; (3) the author does not read audits/: a falsified conjecture must be flagged again in the next audited section.
  Next: row 26c-42 (Section 247 onward, item 81: check which JH envelope is used and whether g(l) or rho(l) is quoted),
  then row 26c-34 (ChatGPT notes), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 100: new since run 99: rounds 1386 to 1392 (Sections 247 to 253). One file, row 26c-42zn. R429 to R435:
  no gap found in the proved statements (SM, MSF, LOD, TRI, L4, STARS, GATE rederived; L4 and GATE by exact enumeration).
  Main finding: the nested-star construction of C1326 is exact for every fixed depth (tree families, product formula;
  l = 5 computed, formula checked by enumeration on 7 vertices), so C1325 is false whenever k grows (D about
  ln(1/beta)^(l-2) for l up to about sqrt(k)). Interface: LOD and L4 use kernel robustness (Section 233); with
  disjoint-petal sunflowers (Section 230) the l = 4 bound is 2 L1^2/p^3. Section 253 Part (2) is not an application of
  GATE. Table corrections: Section 247 (Delta/mu, l = 4), Section 251 (Monte Carlo boundaries; two robust graphs listed
  as non-robust), Section 253 (second-order terms). Ten annotations and an Auditor revision in the proof file; short
  entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1386_r1392_overlap_gate.py (4 s; reusable: exact_family (exact adv of any clique family on 6
  vertices), stars (extremal d, r), P_complete / P_bip (exact kernel probabilities), GATE check).
  Setup: the clone starts shallow and stale (local main 180 rounds behind, 'diverged'); 'git checkout -B main
  origin/main' after 'git pull' fixed it (no local work was lost: nothing unpushed existed). add_repo not available.
  Run author scripts with PYTHONDONTWRITEBYTECODE=1. numpy present, mpmath absent.
  Lesson: (1) a Monte Carlo boundary at probability 1e-3 with 1500 samples: recompute exactly (binomial sums) before
  quoting maxima; (2) when the author records 'to be decided' for a construction with independent subtrees, the product
  formula usually decides it in one line: do it; (3) 'no robust sunflower' has two meanings in this file (kernel star,
  disjoint petals): check which one a lemma uses; (4) a lemma for one common kernel does not recurse through an OR of
  differently gated families.
  Second part of the same run: Sections 254, 255 (row 26c-42zo). R437 (PIV): statement repaired (pivotal sets inside a
  term; minimal pivotal sets sharper); R436 (MK) is a theorem by subadditivity. Script:
  audits/scripts/audit_r1393_r1394_pivotal.py (5 s; reusable: exact pivotal counts on 6 vertices, all / restricted /
  minimal). Lesson: (5) a union bound over an upward closed collection: count minimal elements.
  Next: row 26c-42 (Section 256 onward, item 82: check which N_a is used in every pivotal count, and whether C1325 is
  still listed as open), then row 26c-34 (ChatGPT notes), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest
  of row 26c-5 and items 27 to 29.
- 2026-12-07, run 101: new since run 100: rounds 1395 to 1401 (Sections 256 to 262). One file, row 26c-42zp. PAIR, MIX,
  PIVG, TV (i)(ii): no gap found (exact enumeration at n = 5). TV (iii) / COVER: false with on-switching sets only
  (m = e OR f, approximator e); repaired with two-sided sets (TV) and direction-matched sets (COVER). CAP / F222: OPEN GAP:
  the 'proved lower estimate' is a heuristic and the unconditional claim fails for f_1 = f_2; Efron-Stein gives the
  two-sided pair capacity >= w Var_X(D)/p. Section 260 'E|Pi_2| >= n^2/k^2' contradicted by Section 261. MIX fact (ii)
  false as equality; MIX table rows with l = k - 1 are truncation artefacts. Ten annotations and an Auditor revision in
  the proof file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1395_r1401_pivotal_cover.py (3 s; reusable: exact truth tables on 5 vertices, adv_joint (on / off
  switch probabilities under the planted coupling), min_switch_sets (on / off / both), random telescopings).
  Setup: clone was current and had push access; add_repo not available. mpmath absent (author scripts r1396, r1401 cannot
  run; log-space floats replace them).
  Lesson: (1) a 'switching set' for a non-monotone event: check both directions, and test the claimed inequality on the
  two-term example m = e OR f; (2) a table column in parentheses may be hard-coded in the script: read the script;
  (3) 'proved lower estimate' with the words 'about' inside: check the direction of Harris and whether pairs or incidences
  are counted; (4) a sum truncated at a fixed index: recompute the last term by hand for the rows at the cap.
  Next: row 26c-42 (Section 263 onward, item 82 rounds 8 to 10: check which form of COVER / CAP is used and whether F222
  is quoted as closing the per-gate route), then row 26c-34 (ChatGPT notes), then SLICE_STRENGTH_FQ_CLAUDE from line 233,
  the rest of row 26c-5 and items 27 to 29.
- 2026-12-07, run 102: new since run 101: rounds 1402 to 1408 (Sections 263 to 269); round 1409 (Section 270) arrived
  during the run. One file, row 26c-42zq. DIST (i)-(iii), DROP3, CAPS (i), TWO-OFF (i)(ii): no gap found. TWO-OFF
  (iii) last clause / (iv): false for fan-in >= 3 (path 01, 12, 23), repaired (minimal sets = unions of M(T_i) over off
  inputs, at most L^r). D2 (ii): Harris in the wrong direction (S copies of one gate), so D2 (iii), (iv) and 'C1336 for
  depth 2' are an OPEN GAP as worded; proved for pairwise edge-disjoint gates, with a Janson term in general, pair part
  by Russo. 'Both inputs off' does not imply size > l. DIST (iv) 'bounded' is false asymptotically. PROP: K4 gates
  feed nothing as wired. Eight annotations and an Auditor revision (end of file) in the proof file; short entries
  appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1402_r1408_twooff_d2.py
  (30 s; reusable: analyse(gates) = exact beta, sum P_j, small / large part, rho*, Janson Delta', E N_2 for OR of ANDs
  of clique-ORs on 6 vertices; test_twooff = minimal on-switching sets of an approximated AND gate, any fan-in).
  Setup: clone started on a detached HEAD ('git checkout main' then 'git pull --rebase origin main'); push access
  present; add_repo not available.
  Lesson: (1) 'by Harris' followed by an upper bound on a sum of probabilities: check the direction, and test with
  duplicated gates; (2) a containment 'lies in T_i u T_j': test fan-in 3; (3) a lemma 'size > l needs two off' is
  quoted later as its converse: check; (4) 'bounded' read off a table with n <= 24: evaluate the formula at n = 10^6.
  Next: row 26c-42 (Section 270 onward, R452 D3: the same Harris step, rescued only by the read-once hypothesis; check
  the induction (iv), whether 'large' is again identified with size > l, and whether later rounds quote D2 for
  overlapping gates), then row 26c-34 (ChatGPT notes), then SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5 and items 27 to 29.
- 2026-12-07, run 103: new since run 102: rounds 1409 to 1416 (Sections 270 to 277); round 1417 (Section 278) arrived
  during the run. One file, row 26c-42zr. D3 statements, GAMMA (i)-(iii), NU, INF, CON83 (i), EXP: no gap found.
  KILL (i): ERROR (the re-weighted expansion terms count t-sets of on singly-pivotal leaves, not minimal kill sets;
  AND(a,b), t = 2), repaired with a stronger bound adv <= (1 - beta)((1 + rho*)^W - 1). SHARE (iii): constant 4 not 2
  (exact counterexample, four disjoint edges, n = 8); SHARE (iv) 'nu <= 1/(1 - m)' false; output step of SHARE, LEAF,
  GAMMA (iv) OPEN GAP under sharing (Janson term depends on fan-out). D3 sharpened (no (1 - m) factors). Ten
  annotations and an Auditor revision (end of file) in the proof file; short entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1409_r1416_small_exp_kill.py (20 s; reusable:
  typ(gate, v) = small / large type of a switching gate in the three-state leaf model; kill_test = minimal jointly
  pivotal sets, on pivotal leaves, minimal kill sets, certificate size of a monotone formula).
  Setup: clone started on a detached HEAD ('git checkout main' then 'git pull --rebase origin main'); push access
  present; add_repo not available.
  Lesson: (1) a 're-weighting' identity between off-sets and on-sets: test it on AND(a,b) and OR(a,b); (2) count the
  symmetric cases behind every leading constant; (3) 'nu <= 1/(1 - m)' type bounds: test an OR of many gates;
  (4) a union bound whose events drop 'output off in X' loses exactly the factor that sharing creates.
  Next: row 26c-42 (Section 278 onward, R460 OVL: check whether KILL is quoted with kill sets, which correlation factor
  replaces negative association, and the 'factor 4 loose' bound (ii)), then row 26c-34 (ChatGPT notes), then
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5 and items 27 to 29.
- 2026-12-08, run 104: new since run 103: rounds 1417 to 1424 (Sections 278 to 285; item 84 closed, item 85 open). Audited
  Sections 278 to 280 (row 26c-42zs). R462 (iii): ERROR (the j = 2 overlap term of EXACT (ii) is n^(-2+o(1)), so small-t
  switches of exact circuits are polynomially, not superpolynomially, rare; exact terms and Monte Carlo on the cover
  detector); repaired in the polynomial form. R461 (iii): OPEN GAP (dichotomy rests on R460 (iii) outside its hypothesis
  and on C1344 (a)). C1344 (a): false with absolute C (stars through one vertex, exact gamma up to 6.6e17 at t = 6).
  R460 and the rest: no gap found. Script audits/scripts/audit_r1417_r1419_ovl_cert_exact.py. Shared files: one appended
  entry each. Lessons: (1) in first-moment sums over overlaps j, evaluate the j = 2 term before saying 'smaller';
  (2) data at n/k about 5 cannot distinguish an absolute constant from c n/k; (3) check that a quoted lemma's support
  hypothesis holds for the leaves at hand.
  Next: row 26c-42 (Sections 281 to 285: R463 FP exponent, R464 RZ, R465 PATH, R466 (a) with the corrected rate, R467),
  then row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
  Addendum, same run: Section 281 (R463 FP) read: (i) no gap found; (ii) not rederived; MINOR in (iv). Next pass starts
  at Section 282 (R464 RZ) and should rederive R463 (ii) from R437 / R439.
- 2026-12-08, run 105: new since run 104: rounds 1425 to 1431 (Sections 286 to 292, item 85 rounds 1 to 7). Audited
  Sections 282 to 285 (row 26c-42zt). 'Razborov part alone gives n^(0.44 k)' (R464 table, C1348, C1349, R467): OPEN GAP:
  the positive errors of plucking (third sum of RZ (ii)) are dropped; with P <= k petals of size k/2 one plucking step
  with a core of at most one vertex errs with probability >= 1 - 10^(-192); priced with Erdős-Rado the bound is
  n^(Theta(sqrt(k))) (n^2.8 .. n^15.8 at 64 .. 4096 bits). R464 (iii): GAP repaired (AND outputs have L^2 terms; pluck
  after AND). R464 (i), (ii), R465 (iii), R466: no gap found; two MINOR. Eleven annotations and an Auditor revision (end
  of file) in the proof file; one appended entry each in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1421_r1424_rz_path_smallc.py (20 s; reusable: truth tables over all graphs on 5 vertices,
  approximators as term sets with plucking, per-gate positive / negative errors; exact plucking error; log-space
  Razborov budget with ln n as input).
  Setup: clone started on a detached HEAD ('git checkout main' then 'git pull --rebase origin main'); push access
  present; add_repo not available; 2.0 ** 1024 overflows, work with ln n.
  Lessons: (1) an error budget with three sums and a table that prices one: evaluate the other two at the table's
  parameters; (2) a term bound 'at most L' quoted at a gate: check which gates actually reduce the term count;
  (3) 'so C~ is off' from a gate-level statement: gate approximator and output approximator are different objects.
  Next: row 26c-42 (Sections 286 to 292: R468 CHAIN1 (ii)-(iii) from scratch, R469 TREE, R470 UNC, R471 DENSE, R472
  SHAPE, R473 CORE, R474 ONE), then row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5, items 27 to 29.
- 2026-12-08, run 106: new since run 105: rounds 1432 to 1439 (Sections 293 to 300; item 85 closed with R477, which adopts the
  n^(c sqrt k) form of run 105; item 86 open). Audited Sections 286 to 288 (row 26c-42zu). R468 (i)-(iii), R469 table,
  R470 (i)-(ii) and table: no gap found, all tables reproduced by an independent evaluator. R468 (iv): false unconditionally
  (X has k-cliques with probability 1 - beta), repaired by conditioning on X clique-free + Harris. R470 OR-chain rate
  exp(-C(L2,2) p^3): ERROR (own table contradicts it); exact: P[Bin(L2,p) <= 1] * P[no full-degree vertex in G(L2,p)].
  Two MINOR (Harris direction of 'multiplies'; first moment in F231). Four annotations and an Auditor revision (end of
  file) in the proof file; one appended entry each in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1425_r1427_chain_trees_unc.py (18 s; reusable: generic AND/OR tree evaluator on edge bitmasks
  with approximators, D_g, minimal planted switching set; threshold p and overlap sums in log space).
  Setup: clone started on a detached HEAD ('git checkout main' then 'git pull --rebase origin main'); push access
  present; add_repo not available.
  Lessons: (1) a Poisson estimate over overlapping events: compare it with the section's own exact table first;
  (2) 'with probability tending to 1' at mu = 1: evaluate the j = 0 term (the null graph's own cliques);
  (3) 'independent events multiply' for increasing events: Harris gives the opposite inequality.
  Next: row 26c-42 (Sections 289 to 292: R471 DENSE, R472 SHAPE, R473 CORE, R474 ONE; then 293 to 300), then row
  26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 107: audited row 26c-42zv (Sections 289 to 292 of MILESTONE_B_FILTERS_CLAUDE.md). New since run 106: rounds 1440 to 1448
  (Sections 301 to 309; item 86 closed, item 87 open: slice / mixed certificates, R483 to R491).
  Findings: R472 general shape claim ERROR (K_(5 x k/2) has R_F >= (10p)^(k/2) - 1 and no near-clique) -> OPEN GAP for SHAPE (iv),
  C1352, core-free term of CORE (i); R473 (ii) ERROR in the second-moment display (mu^2/(mu + Delta) with dependent pairs only;
  n = 6, k = 3, p = 0.3: 0.9199 < 0.9627), repaired with 1/(1 + 1/mu + Delta/mu^2), factor 1/beta; R473 (iii) holds for
  extension-free certificates only; R474 needs an X-independent tree (author's Section 294). Three MINOR (p^(-d) numbers, mu
  column of two shape rows, non-unique core). Five annotations and an Auditor revision (end of file) in the proof file; one
  appended entry each in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1428_r1431_dense_shape_core_one.py (7 s; reusable: brute-force adv / Janson check for monotone DNFs on
  5 vertices, exact second moment on 6 vertices, exact P[small] of a first discarded union).
  Setup: clone on a detached HEAD ('git checkout -B main origin/main'); push access present; add_repo not available.
  Lessons: (1) 'max over shapes' claims backed by a table of a few shapes: try a blown-up multipartite graph;
  (2) second moment: check that the bound stays <= 1 at the section's own numbers.
  Second unit of run 107: row 26c-42zw (Sections 293 to 295). R475 (iv) / C1355 / (H5) of R477: ERROR (size bias: tree leaves are
  selected by K), OPEN GAP with replacement (H5'); R476 (i) wrong minimum of E(H), repaired; R475 (ii) repaired by Chebyshev.
  Script: audits/scripts/audit_r1432_r1434_cand_xs.py (1 s). Lesson (3): a bound 'summed over the leaves of the tree of K' with an
  expectation over K inside: check which K-dependence was averaged twice; (4) 'minimum at configuration X': brute-force it.
  Next: row 26c-42 (Sections 296 to 300: R478 LOCAL, R479 MIX0, R480 CUT, R481 CORECUT, R482 SPREAD; then 301 to 309), then row
  26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 108: audited row 26c-42zx (Sections 296 to 300 of MILESTONE_B_FILTERS_CLAUDE.md). New since run 107: rounds 1449 to 1456
  (Sections 310 to 317; item 87 closed, item 88 open: GF(2) correlation, R492 to R499).
  Findings: R480 CUT (ii) ERROR: a fan-in-2 certificate need not have a cut with unions in [s, 2s] (caterpillar; exists iff
  s-balanced); the n^(0.18 k) bound and C1359 are conditional on that, the general cut gives about n^2: OPEN GAP. R482 (ii) GAP
  repaired (Sigma <= 1/2 gives a constant, not (1 + D)/mu; Janson with Sigma <= 1/(4 ln(1/N*))); R482 (iii) min -> max (x_e).
  R478 (i): two unstated hypotheses. Universal bound D >= mu C(u,2)/(C(n,2) p) - 1. Seven annotations and an Auditor revision
  (end of file) in the proof file; one appended entry each in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1435_r1439_cut_spread.py (1 s; reusable: threshold p and N*_u in log space for n = 2^bits without
  mpmath, least R for a spread sum, exact P[no member clique] for triangle families on 6 vertices).
  Setup: clone on a detached HEAD ('git checkout main', 'git pull --rebase origin main'); push access present; add_repo not
  available. Running author scripts dirties tracked experiments/s41/__pycache__/*.pyc: 'git checkout -- experiments/s41/__pycache__'
  before pulling (or run with python3 -B). mpmath is not installed.
  Lessons: (1) 'the nodes where the union first reaches s form a cut': test on a caterpillar tree; (2) a threshold 'sum <= 1/2'
  feeding a bound that must scale like 1/mu: check the mu-dependence; (3) min over two bounds per piece: check each bound applies
  to that piece.
  Next: row 26c-42 (Sections 301 to 305: R483 PIECES, R484 ANCHOR, R485, R486 literature, R487; then 306 to 317), then row
  26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 109: audited row 26c-42zy (Sections 301 to 305 of MILESTONE_B_FILTERS_CLAUDE.md). New since run 108: rounds 1457 to 1464
  (Sections 318 to 325; item 88 closed with R507, item 89 open: C1377, rank inequality for GF(2) quadratic forms).
  Findings: R483 (ii) ERROR (the bound (1 + D_core) exp(-N p^C(c,2) q) is false: all triangles on 6 vertices, p = 0.7 to 0.9;
  n >= 175 at the section's densities), repaired with Janson: cost <= 2(1 + D) max N*_c/(e m0), D of the whole family; R484 (i)
  GAP repaired by hypothesis (windowed anchors do not survive an AND); literature of R485 / R486 corrected in scope (Rossman:
  constant k, two thresholds, k-Clique on G(n,p); planted case: Blasiok-Meierhofer CCC 2025); R487 no gap, three MINOR
  (P[detected] = 0 for slice circuits). Ten annotations and an Auditor revision (end of file) in the proof file; one appended
  entry each in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1440_r1444_pieces_anchor_slice.py
  (2 s; reusable: exact off-probability of clique families on 6 vertices by edge count, N*_c and anchor recursion in log space
  without mpmath).
  Setup: clone on a detached HEAD ('git checkout main', 'git pull --rebase origin main'); push access present; add_repo not
  available; web search and page fetch available (used for the literature check).
  Lessons: (1) a bound of the form (1 + D) exp(-mu): test it against P[empty graph] = (1-p)^C(n,2) and on all triangles of K6;
  (2) 'anchored' defined on a size window: test an OR with one large extra term; (3) literature records: read the theorem
  statement (range of k, distribution, worst or average case), not the abstract.
  Next: row 26c-42 (Sections 306 to 310: R488 onward, mixed certificates on the slice; then 311 to 325), then row 26c-34
  (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
  Second unit of run 109: row 26c-42zz (Sections 306 to 310). R488 (ii) ERROR for large nu, repaired (exponent with M - f - K2 - nu + 1);
  R488 (iv) / R489 (iv): OPEN GAP (planted/null ratio R is about 1 + N*_u; the cut cost is the excess), already conceded by the
  author in Section 310 (F237); R491 (i) and R492 (i): MINOR. Seven annotations and a second Auditor revision in the proof file;
  entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1445_r1449_mixed_slice.py
  (10 s; reusable: brute-force planted / null probabilities of mixed conjunctions on the slice, exact slice mean of the triangle
  count, exact Janson test for mixed conjunctions).
  Lessons: (4) a product of falling-factorial ratios bounded by its first factor: check the direction in i; test at nu near M;
  (5) 'ratio' against 'excess': compute R for one clique piece and compare with N*.
  Next: row 26c-42 (Sections 311 to 315: R493 to R497; then 316 to 325 and later), then row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 110: row 26c-42zzz (Sections 311 to 315). R493 (i) slice sentence: ERROR (the slice is an antichain; T_m(x_(-e)) is
  increasing with error 0), corrected to minterm width s: err >= min(p,1-p) - (1-p)s/m; gap repaired. R496 (v) / R497 (i): GAP in the
  embedding (inner edge count fixed instead of hypergeometric), repaired by count resampling, loss O(k^2/n). R497 (ii): OPEN GAP
  (exact clique size of sub-instances). Six annotations and an Auditor revision in the proof file; entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1450_r1454_slice_barriers.py (10 s; reusable: exhaustive slice
  error of monotone DNFs, exact TV of a randomized graph reduction against the slice, hypergeometric windows by ratio recurrence).
  Environment: numpy is installed, mpmath is not (author scripts r1452, r1453 fail; recompute with lgamma, but never take
  lgamma differences of huge arguments: use sums of logs).
  Lessons: (6) on the slice every Boolean function is monotone: any claim 'every increasing f ...' transferred from G(n,p) to the
  slice is suspect; (7) a reduction between slice problems must reproduce the edge-count law of every sub-block, and the exact
  planted size.
  Next: row 26c-42 (Sections 316 to 320: R498 to R502; then 321 to 333 and later), then row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
  Second unit of run 110: row 26c-42zzzz (Sections 316 to 318, R498 to R500). No GAP or ERROR; one annotation (MINOR) and a short
  Auditor revision; nothing appended to the shared files. Script: audits/scripts/audit_r1455_r1457_gf2_bias.py (1 s; reusable:
  exact Delta(S) for any edge shape on the planted slice, exhaustive n = 7 slice with Walsh transform of P_Y - P_X).
  Next: row 26c-42 (Sections 319 to 323: R501 to R505, the product-model character bound, the witness-pair bound (1 - 2p^2)^t,
  the coupling x = y AND z and C1377; then 324 to 333 and later), then row 26c-34, SLICE_STRENGTH_FQ_CLAUDE from line 233,
  the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 111: row 26c-42zzzzz (Sections 319 to 328, R501 to R510; two units in one pass). R506 (i) ERROR: P[t >= 3] <=
  (2r (k/n)^2)^3 is false (three edges of a triangle; exact 7.42e-4 against 6.4e-5 at n = 100, k = 10, r = 2); R506 (ii) GAP for
  r >= (n/k)^2; repaired with lemma SUB (a nonsingular alternating matrix has nonsingular principal submatrices of every even
  order) and a constant-order W_0. R510 (ii) ERROR in a side clause (pairs of a good matching need not satisfy (REC) with the
  Schur complement; 6-vertex counterexample), not used later. Five annotations and an Auditor revision in the proof file; entries
  appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Scripts: audits/scripts/audit_r1458_r1462_rank_bias.c (62 s; reusable:
  exhaustive f(A,q) from the (|S|, rank) histogram for all graphs on up to 7 vertices, NF and certificate tests, good pivots),
  audit_r1458_r1462_checks.py (2 s), audit_r1463_r1467_rec.py (66 s; reusable: (REC) test and good matchings on 6 vertices).
  Setup: local main was 50 commits behind on a shallow clone and 'diverged' ('git reset --hard origin/main' with no local work
  is the fix; nothing was force pushed); add_repo not available; push access present.
  Lessons: (8) events {e in E(K)} are positively correlated: any product bound P[t >= j] <= (E t)^j is suspect, test it on a
  triangle or a star; (9) an error term of the form O(r (k/n)^2) must be checked at the largest possible r (n^2/4), or r
  reduced first by monotonicity; (10) 'pivot' statements: check whether the remainder is the Schur complement or the
  principal submatrix.
  Next: row 26c-42 (Sections 329 to 333: R511 to R515; then 334 to 341 and later), then row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 112: row 26c-42zzzzzz (Sections 329 to 341, R511 to R523; two units in one pass). R520 (i): GAP in the proof
  (false kernel-extension sentence), repaired from the one-vertex rank rule. R521 (i): partial proof completed by a new lemma (bad
  S0 minus one vertex never has a_T, b_T both in col(A_T)); proves C1388 (b) for all pivots. R523 (ii): ERROR, the script's 'fill'
  counts created edges only while the lemma defines A2_ij != A_ij; with the definition the min-fill pivot (3,8) of the second
  F245 graph fails Hall. C1387, C1388 (a), C1389 false (author's own later findings, reproduced). R511 to R515, R518, R519: no
  gap found; K_7 table of R514 recomputed exactly. Five annotations and an Auditor revision in the proof file; entries appended
  to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Scripts: audits/scripts/audit_r1468_r1472_inject_canon.py (9 s; reusable:
  rank table of all principal submatrices, Hall b-matching, exact (REC) decomposition), audit_r1468_r1471_cubic_planted.py
  (17 s; reusable: exact planted advantage / flip / response on K_6, K_7 with numpy), audit_r1473_r1480_hall_structure.py
  (15 s; reusable: elimination with combination tracking for col-space membership, omega, kernel supports; two fill counts).
  Setup: the working copy was on a detached HEAD ('git checkout -B main origin/main' fixes it); add_repo not available; the
  fifteen author scripts of these sections run in parallel in about 2 minutes; /usr/bin/time does not exist.
  Lessons: (11) when a lemma defines a quantity and a script 'tests the rule', read the helper that computes the quantity
  (fill was one-sided in r1461_pivot.schur); (12) test structural criteria on ALL pivots, not only the author's rule pivots;
  (13) 'the computation shows the other case never arises' is often provable by a kernel-dimension count.
  Next: row 26c-42 (Sections 342 to 348: R524 to R530, C1390 to C1393; check the fill count in r1481_minfill.py first), then
  row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 113: row 26c-42zzzzzzz (Sections 342 to 348, R524 to R530). No GAP. One false side clause: C1390 'is (REC)
  itself' (it is sufficient, not equivalent; exact mass form of (REC) and a 7-vertex counterexample in the annotation). R524
  (i), (ii): the script's fill is one-sided with a fill-0 shortcut and ties by smallest index; with the fill pairs of R523 (i)
  the minimum-fill rule fails Hall at 7 vertices (masks [50, 77, 82, 50, 13, 73, 38], unique pivot (2,6)). R528 (i), R529 (i),
  R530 confirmed by an independent C program comparing the closed formula with coefficients computed from Schur complements
  on all graphs with at most 7 vertices (57 s); C1393 also holds on 29994 / 4000 / 300 random graphs with 8 / 9 / 10 vertices.
  Six annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Scripts: audits/scripts/audit_r1481_r1487_c1393.c (modes exh N, rand N cnt seed; reusable: all
  principal ranks, entrywise Schur complement, coefficient tables c_(j,m)), audit_r1481_r1484_rec.py (13 s; reusable:
  replay of an author sample by reproducing its random calls, Hall deficiency, exact (REC) mass decomposition).
  Setup: 'git checkout main && git pull --rebase origin main' was enough; add_repo not available; the eight author scripts
  run in parallel in about 4 minutes on 2 cores (run them from the repository root; r1487_c1393 needs the argument 7).
  Lessons: (14) replay the author's random sample by reproducing the seed and the order of random calls, then vary the
  definition; (15) a search objective that is a max over levels can be dominated by one trivial level: print which level
  attains it; (16) when a conjecture is glossed as 'this is X itself', test the equivalence on small cases.
  Second unit of run 113: row 26c-42zzzzzzzz (Sections 349 to 352, R531 to R534). R531 and R534: no gap found, verified
  exhaustively for order at most 7 (audits/scripts/audit_r1488_r1491_closed.c: 1 s for N = 6, 4 min for N = 7; reusable:
  P1, P2, N_bad, b(U), I(U), uniform load, kernel support and solutions of A y = e_v by Gauss-Jordan). 351.2: ERROR, max
  b(U) at N = 6 is 8, not 2 (the author's program prints 8; the text copied a truncated window); annotated. Four
  annotations and a second Auditor revision in the proof file; second entry in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Lesson (17): compare every number of a table with the output of the author's own program, not only with own code.
  Next: row 26c-42 (Sections 353 to 356: R535 to R537, C1397, F250 to F253; J1-FORM is a stated lemma), then row 26c-34
  (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 114: row 26c-42zzzzzzzzz (Sections 353 to 356, R535 to R537). No GAP. J1-FORM (a), (b), (c) and the star
  images (355.1) rederived and verified exhaustively against ranks for order at most 7. F250 (local Hall fails at N = 8),
  the counts of 353.4 and row 1 of 354.1 (extended Hall) confirmed with an independent implementation; the independent
  local Hall check is also exhaustive for order at most 7 (closes the open point of run 113 on R532). 353.1: ERROR in a
  descriptive sentence: the 305760 tight images at N = 7 are of two types (215040 with four P4 sets; 90720 with |Z| = 3 and
  three 5-sets with b = 2, I = 6), the author's program prints only four. Ten annotations and an Auditor revision in the
  proof file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script:
  audits/scripts/audit_r1492_r1494_j1_hall.c (modes exh N, samp N S seed [1], hallexh N, code N c, tight N, star k;
  reusable: rank table, complete-multipartite test, local and extended Hall matching, sampler of r1492_hall8.c, uniform
  load with signatures of the contributing sets).
  Setup: 'git checkout main && git pull --rebase origin main'; add_repo not available; a background job started with '&'
  dies when a later foreground command times out: start long runs with 'setsid nohup'. Seeds of the author's samples
  follow the round number (1492, 1493, 1494). networkx is importable (needed by r1495_n8codes.py).
  Lessons: (18) 'all extremal objects have shape X' read off the first few printed examples: classify all of them;
  (19) when a seed is not recorded, try the round number.
  Second unit of run 114: row 26c-42zzzzzzzzzz (Section 357, R538). No gap found. Atlas complete for 7 vertices (1044
  distinct canonical codes, orbit sizes add up to 2^21: audits/scripts/audit_r1495_atlas_complete.py, needs networkx);
  table of 357.1 reproduced with own code (modes file / exhfile of audit_r1492_r1494_j1_hall.c on the 133632 codes written
  by experiments/s41/r1495_n8codes.py). MINOR: leaf images of 357.2 = star images of R537. Three annotations and a second
  Auditor revision in the proof file; nothing appended to the shared files (no GAP or ERROR). Extra observation: 185
  local Hall failures among the 8-vertex representatives, all repaired by the extended family.
  Lesson (20): never print a per-case log of an exhaustive run to the terminal; redirect and show the summary line.
  Next: row 26c-42 (Sections 358 to 361 and later: R539 to R542; first read how the 9-vertex classes are generated in
  r1496_n9.c / r1497_n9codes.c; Section 360 girth-5 counterexamples to C1394 / C1400 are the most important item to
  confirm independently), then row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row
  26c-5, items 27 to 29.
- 2026-12-08, run 115: rows 26c-42zzzzzzzzzzz (Sections 358 to 362) and 26c-42zzzzzzzzzzzz (Section 363, R544). No GAP, no
  ERROR. R544 (MIXED-PIVOT) is a complete short proof of C1382: checked line by line, GOOD-EDGE rederived without R534,
  everything verified exhaustively for at most 7 vertices in exact arithmetic and on the two F259 graphs
  (audits/scripts/audit_r1501_mixed_pivot.c: modes exh N D, rnd N D G seed p, edges N D u-v ...; N = 7 takes 6 minutes).
  Hand lemmas of 358 to 362 (359.3, GIRTH5, EXPAND) rederived and tested (audits/scripts/audit_r1496_r1500_girth5.py,
  2 s; reusable: P1, P2, N_bad, closed form at any (j, m), girth-5 generator, Schur complement, exact edge polynomial).
  The N = 10 counterexample of 360.1 is confirmed. The exhaustive data of the superseded pure Schur route (N = 9 runs,
  LP of 361, two-step data) were deliberately not reproduced. Nine annotations and an Auditor revision in the proof
  file; nothing appended to the shared files.
  Setup: 'git checkout main && git pull --rebase origin main'; add_repo not available.
  Lesson (21): when a later section supersedes a route, audit its hand lemmas and the decisive counterexample, and spend
  the machine time on the theorem that replaces it.
  Next: row 26c-42 (Section 364 QUAD-THM: constants of the repaired R506 against the assembled theorem; 365 F262 K_6
  triangle parity; 366 CUBIC-REDUCE is a proved lemma; 368 SHIFT), then row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 116: row 26c-42zzzzzzzzzzzzz (Sections 364 to 368, R545 to R548). ERROR found: the cubic conjectures
  C1402 (revised), C1403 (all j), and with them C1406, C1407 and the bias bound (1 - s^3/2)^nu are false; counterexample
  family C_m = product of three linear forms on disjoint blocks of m variables (nu = m, rank(M_T) <= 2 always). Found by
  the exhaustive 6-variable run (3135 failing cubics, all of this kind), then proved by hand with closed formulas
  (audits/scripts/audit_r1503_product_counterexample.py). GAP in the explicit threshold of QUAD-THM repaired (missing
  log2(1/eps)). Implications CUBIC-REDUCE and 368.1 are sound. Six annotations and an Auditor revision in the proof
  file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Reusable: audits/scripts/audit_r1502_r1505_cubic.c (modes exh N, rnd N M seed, tri N, mono "abc def ..."): X_T(Q, C),
  nu, C1403 ratios, C1404 / C1405 per pivot, CUBIC-REDUCE (a).
  Setup: the clone is shallow and main is stale: 'git fetch --unshallow origin; git checkout main; git merge --ff-only
  origin/main' (the "forced update" message of the first fetch is an artefact of the shallow clone).
  Lesson (22): when a conjecture is stated in a coordinate-dependent parameter, test it first on objects that are
  simple after a linear change of variables (products of linear forms); random tests never hit them.
  Next: row 26c-42 (Sections 369 to 374: hand proofs 370, 371.1, 372.1, 373.1 first; then reproduce the maximum of
  374.1 with own code; check whether the counterexample was taken over), then row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 117: row 26c-42zzzzzzzzzzzzzz (Sections 369 to 378, R549 to R557). ERROR found: C1409 (bias form
  E_T[2^(-X_T)] <= (1 - s^3/2)^nu), which the research session adopted as live target in round 1512, is false for
  general nu by the run 116 family C_m (first failure m = 9 at s = 1/2); C1407 false from m = 16. Both true for nu <= 2:
  R554, R556, R557 reproduced with own code (audits/scripts/audit_r1511_r1514_nu2.c, 27 s, writes the 73312 profiles;
  audit_r1511_r1514_cert.py, exact Bernstein certificate, 20 s; audit_r1512_c1409_counterexample.py). Hand lemmas
  R551, R552, R553, 376.1: no gap. Eight annotations and an Auditor revision in the proof file; short entries appended
  to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Setup as in run 116 (fetch --unshallow, checkout main, pull --rebase). scipy and networkx are importable.
  Lesson (23): after refuting a conjecture, test every later reformulation of it against the same counterexample
  family first (one closed formula), before auditing its supporting computations.
  Next: row 26c-42 (Sections 379 to 381 and later: R558 JUNTA-VDC hand proof first, 379.3 heterogeneous R544, then
  R559, R560; check the use of C1409 and of 'c = 1'), then row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from
  line 233, the rest of row 26c-5, items 27 to 29.
  Second unit of run 117: row 26c-42zzzzzzzzzzzzzzz (Section 379, R558). No gap found. Script
  audits/scripts/audit_r1515_junta_vdc.py (T1, T1b, T2, T3; 2 s). Two annotations; nothing appended to the shared files.
  Next (replaces the line above): row 26c-42 from Section 380 (381.1 KRON and the arithmetic of 381.3 first, 382.1
  BLOCK), then row 26c-34, SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 118: rows 26c-42zzzzzzzzzzzzzzzz (Sections 380 to 387, R559 to R566). No GAP, no ERROR. All proved lemmas
  (LOW-RANK-CUBIC, KRON, BLOCK, VDC2, SUBSPACE, STAR, TRI-UNCOND, SUPPORT-RANK, CUBIC-BIAS, PLANT-BIAS, DECOMP,
  INDUCED-FAMILY, MULTI-STAR) rechecked by hand and by independent code. MINOR: thresholds of 383.5 (837 / 1667),
  stale R545 threshold in 380.2, x_e Q wording in 384.2, loss C(k,2) in 385.2, rate 0.00328 in 386.1. Thirteen
  annotations and an Auditor revision in the proof file; nothing appended to the shared files.
  Scripts: audits/scripts/audit_r1516_r1519_triparity.py (T1 to T10, 9 s; reusable: cherry(), kron_sum_rows(),
  charpoly over F2[x]), audits/scripts/audit_r1520_r1523_support_rank.py (U1 to U6, 1 s; reusable: sigma()).
  Setup as in run 116 (fetch --unshallow, checkout -B main origin/main).
  Next: row 26c-42 from Section 388 (390.1 DEG-D-BIAS hand proof first: the bias-1/2 coordinates after each van der
  Corput step and the degree limit; then 388 with own code if cheap), then row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 119: row 26c-42zzzzzzzzzzzzzzzzz (Sections 388 to 396, R567 to R574), three units. ERROR found and
  repaired in 391.1 (R569 DEG-D-PLANT): the factor '(1 + o(1))' is false for d >= 4 (the conditioning costs
  c_d^(-C(k,2)), c_d = prod (1 - s_j), 1.049 per element of E(K) beyond (1 - s)^(-1)); no rank loss is needed;
  counterexample P = (x_e + 1) C. GAP (not repaired, superseded by 396.4) in the conditional sketch 391.2. No gap in
  DEG-D-BIAS, STS-SIGMA, COSET-BLOCK, RM-EVENT, STS-BIAS, COUPLING-D, LOW-R3, R3-REDUCTION (conditional), SPARSE-VDC,
  TRI-GROUP; phi(5) recomputed in 40-digit arithmetic, thresholds 295 / 585, 436 / 863, 1661 / 3323 confirmed.
  22 annotations and an Auditor revision in the proof file; short entries appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. Scripts: audits/scripts/audit_r1524_r1526_degd.py (V1 to V5; reusable: exact iterated biased
  van der Corput for d = 4, M_bij), audit_r1527_r1529_sts.py (W1 to W7; reusable: rows_of() for STS cubics,
  subgroups(), cosets()), audit_r1530_r1531_sparse.py (X1 to X5; reusable: M_rows() for any degree, tri_counts(),
  exact SPARSE-VDC). All three run in a few seconds.
  Setup: the clone was already complete; 'git checkout main && git pull --rebase origin main' sufficed; add_repo not
  available. The research session pushed two rounds during the run: stash, pull --rebase, stash pop before
  appending at the end of the proof file.
  Lesson (24): a planted version obtained by conditioning the directions must list the conditioning probability of
  every direction (all d - 2 steps), and must check whether the claimed rank loss is needed at all; test the
  displayed constant on P = (x_e + 1) C, where P_K = 0.
  Next: row 26c-42 (Section 397 TRI-QUAD R575: exp(-Omega((n - k)^2)) for triangle parity is a strong claim, check
  the conditioning on shared edges and the block structure first, then own Monte Carlo against 396.3; Section 398
  R576), row 26c-43 (WRITEUP_LOWDEG_PLANTED_CLAUDE.md), then row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE
  from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 120: row 26c-42zzzzzzzzzzzzzzzzzz (Sections 397, 398, 400, 401; R575, R576, R578, R579), three units.
  No GAP and no ERROR in the proved statements (TRI-QUAD with RANDOM-RANK, DET-ENTRY, K4-STAR with PARTIAL-VDC and
  RANDOM-RANK-MASKED, K4-PLANE). ERROR in the statement of conjecture C1420 (planted functional equals 1 for
  k >= n - 1; corrected to (n - k)^2; exponent 2^(C(s,2) - 2)). MINOR: 'TRI-QUAD beats TRI-GROUP from 560' (true for
  all n - k >= 621; the formula is not monotone), threshold 3718 of 400.5 (first is 3688), s <= 2 (log2 n)^(1/2).
  21 annotations and three Auditor revision sections in the proof file; short entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md (for C1420 only).
  Scripts: audits/scripts/audit_r1532_r1533_triquad.py (Y1 to Y6, 1 s; reusable: full M_h[S', S'] of planted triangle
  parity, deriv() for multilinear polynomials as sets of frozensets, det2()), audit_r1535_k4star.py (Z1 to Z4, 2 min,
  Z4 is the slow part; reusable: cdf() binomial tails without scipy, best(nk) = author's grid for g(w), conditioned
  4-clique polynomial), audit_r1536_k4plane.py (P1 to P3, 4 s; reusable: plane(q) for prime q).
  Setup: clone complete; 'git checkout main && git pull --rebase origin main'; add_repo not available.
  Lesson (25): a bound proved with blocks of size w' holds for all larger sizes, so 'from n - k = ...' statements
  should be checked as 'first size where the bound holds', not by bisection on a non-monotone formula; and a
  conjecture stated 'null and planted' must be tested at k = n - 1 and k = n.
  Next: row 26c-42 from Section 402 (BIASED-SZ hand proof and the exponent 2^(3-s) first; then 403.1 CLIQUE-PACK:
  Janson with clique size growing, uniformity in s for KS-GROW; 404 JOIN-PATTERN), Section 399 with row 26c-43
  (WRITEUP_LOWDEG_PLANTED_CLAUDE.md, Section 7 against the audited 396, 397), then row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 121: row 26c-42zzzzzzzzzzzzzzzzzzz (Sections 402 to 411, R580 to R589), two units. GAP found and
  repaired in the reduction of 408.2 / 408.3 (R586): the 'In particular' of XOR-AMPLIFY and C1429 assume iid
  Bernoulli(rho) directions and an independent row set T, but SPLIT-PIVOT gives h uniform on S1 and T = complement
  of S1; direct argument: Psi >= eta implies E_(u in F2^(S1)) 2^(-rank M_u[T,T]) >= (eta/4) 2^(-r) for S1 of
  probability >= eta/2 (the partitioned quantity of 410.3; target C1430). Low impact (410.3, F289 and 411 already
  moved on). No GAP or ERROR in KS-STAR, BIASED-SZ, CLIQUE-PACK, KS-GROW, ROW-ESCAPE, LEADING-VARIABLE, JOIN-PATTERN,
  MM-WITNESS, RANK-DELETION, LOCAL, AVG-DELETION, SPLIT-PIVOT, BIAS-COMPARE, C1429-FULL (cited theorems), DIRECT-NULL
  (cited theorem). 28 annotations and two Auditor revision sections in the proof file; short entries appended to
  AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md (for R586 only).
  Scripts: audits/scripts/audit_r1537_r1540_star.py (A1 to A8, 5 s; reusable: images() = all copies of a pattern on a
  vertex set, det2(), exact Janson Delta/mu^2), audit_r1541_r1546_deletion.py (B1 to B5, 6 s; reusable: slices(),
  functional() = exact sparse functional with restricted directions and deleted rows for N = 10, bias() planted).
  Setup: clone complete, HEAD detached at origin/main: 'git checkout -B main origin/main'; add_repo not available.
  Lesson (26): when a lemma about random directions is applied to the output of an earlier theorem, write down the
  joint law of (directions, row set) produced by that theorem before applying it; conditional on the split, the
  directions of SPLIT-PIVOT are already uniform on their part.
  Next: row 26c-42 from Section 412 (if any), row 26c-43 (WRITEUP_LOWDEG_PLANTED_CLAUDE.md: Sections 1 to 6 first,
  then 7 against the audited 396, 397, then 8, 9 against the notes of runs 120, 121), then row 26c-34 (ChatGPT
  notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 122: row 26c-42zzzzzzzzzzzzzzzzzzzz (Sections 412 to 418, R590 to R596), one unit of seven short sections.
  No GAP in the proved lemmas (R3-CORR, PIVOT-SUM, GENERAL-PIVOT, WEIGHT-AVERAGE, PIVOT-BIAS, PIVOT-BOGOLYUBOV,
  COMPRESSION-DECOMP, PIVOT-KL-TRI, RAINBOW, U3-FIX-INVARIANCE, INVERSE-COMPARE, chain of 418.3). ERROR, repaired, in
  the Corollary of 414.2 (Jensen in the wrong direction: E lambda^(|A2(S)|) >= q for a hub pivot; repaired with a pivot
  subset having no two pivots in a common monomial). ERROR in the statements of conjectures C1433 (padded disjoint
  monomials) and C1436 (dense cubics: A2 empty with probability near 1, so the restricted rainbow sub-cubic is 0).
  New auditor lemma RAINBOW-BOX: |bias_unif P|^8 <= bias_unif(P_rainbow(chi)) for every 3-colouring, hence
  |bias_p P| >= eps gives r3((P_rainbow)_S) <= c_KL((eps/2)^8) with probability >= eps/2, no discarded pivots;
  corrected conjecture C1436'. MINOR: table of 414.3 averages only trials with A2 nonempty (5, 6, 2, 13 of 20);
  Lambda_(1/2) <= Lambda_rho <= Lambda_(1/2)^kappa supersedes BIAS-COMPARE. Ten annotations and one Auditor revision
  section in the proof file; short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1547_r1553_pivot.py (X1 to X11, 2 s; reusable: tt() truth table by subset transform,
  restricted_sums() = bias of every restriction P_S at once, subspaces(m, d), slices(), exact bias_p).
  Setup: clone shallow, HEAD detached, local main stale and 'diverged': 'git checkout -B main origin/main' (nothing
  unpushed existed); add_repo not available. numpy not needed.
  Lesson (27): 'E f(X) = f(E X)' for a random pivot count is a Jensen step: check its direction and test a hub; and a
  conjecture about a 'surviving pivot set' must be tested on dense cubics (the set is empty) and on cubics padded
  with free coordinates (N is not the right scale).
  Next: row 26c-42 from Section 419 (if any; check whether C1436 / C1437 are used with discarded pivots), row 26c-43
  (WRITEUP_LOWDEG_PLANTED_CLAUDE.md: Sections 1 to 6 first, then 7 against the audited 396, 397, then 8, 9 against
  the notes of runs 120, 121), then row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of
  row 26c-5, items 27 to 29.
- 2026-12-08, run 123: row 26c-42zzzzzzzzzzzzzzzzzzzzz (Sections 419 to 424, R597 to R602), one unit of six short sections.
  No GAP and no ERROR in the proved statements (amended PIVOT-BIAS, SPARSE-CUBIC, LOCAL-QUAD, PRIVATE-RANK,
  PRIVATE-PIVOT, INDUCED-MATCHING, identities of 422.2, THREE-EDGE, RANDOM-DENSE, TENSOR-POWER, CONV-CUBIC). MINOR:
  proof of LOCAL-QUAD (conditioning on E(K) cap W = empty changes the law of K; corrected, same bound); proof of
  RANDOM-DENSE (middle term is exp(-pN/8) + exp(-9 rho p^2 N^2/512) for pN >= 9.86/rho, not exp(-Omega(rho p^2 N^2)));
  planted loss of SPARSE-CUBIC is C(k,2) pivots; PRIVATE-PIVOT constant w/(8.96 Delta). Conjecture C1439 not well
  posed as stated (P0 + e3; the research session refuted it in round 1560). Nine annotations and one Auditor
  revision section in the proof file; nothing appended to the shared files (no GAP, ERROR or repair).
  Script: audits/scripts/audit_r1555_r1559_matching.py (W1 to W9, 7 s; reusable: truth_table() / bias() exact
  p-biased bias of a set of bitmask monomials, primal(), rank_Mc(), greedy_separated(), good_pivots(),
  is_induced() / max_induced(), counts3() = copies of the five 3-edge graphs, tsf() tricoloured sum-free test,
  max_tsf() exhaustive for r <= 3).
  Setup: clone complete, HEAD detached: 'git checkout -B main origin/main' (git reported a forced update of the
  stale local origin/main ref; nothing unpushed existed); add_repo not available.
  Lesson (28): when a proof conditions on an event about the planted clique and then quotes a bound for the
  unconditioned planted model, rewrite it as 'full model minus the bad event' and count the bad event twice; and
  a term 'E g(|Z|)' with g a probability bound must be capped at 1 before calling it small (check |Z| = 0).
  Next: row 26c-42 from Section 425 (R603 INDUCED-DELETION / CODEGREE-INDUCED, refutation of C1439 by random
  cubics, C1440), row 26c-43 (WRITEUP_LOWDEG_PLANTED_CLAUDE.md: Sections 1 to 6 first, then 7 against the audited
  396, 397, then 8, 9, 10 against the notes of runs 120 to 122), then row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
  Second unit of run 123: row 26c-42zzzzzzzzzzzzzzzzzzzzzz (Section 425, R603, F300, C1440). No gap in
  INDUCED-DELETION and its corollaries. GAP, repaired, in the refutation of C1439 (F300): it bounded arank and
  nu_ind(P) only; added arank <= 3 r3 and a first moment restricted to the 3t coordinates of the matching, valid
  for all removed parts of r3 <= B at once. GAP, open as stated: 'C1440 implies the cubic case of C1373' lacks the
  planted half (null bound exp(-k^(1 + eps)) against a planted loss 2^(Theta(k^2))); corrected branches (II'),
  (II'') in the auditor note. Three annotations and one Auditor revision section; short entries appended to
  AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1560_deletion.py (V1 to V4, 1 s;
  reusable: nu_ind() exact, conflicts() = X_2, X_3 of a matching, arank() exact for N <= 12,
  cubic_part_LQ()).
  Lesson (29): a union bound over 'all low-rank corrections' should be taken after restricting to the few
  coordinates that the event involves (2^(B t^2) corrections instead of 2^(B N^2)); and every 'X implies C1373'
  must name the planted half explicitly.
  Next (supersedes the 'Next' above): row 26c-42 from Section 426 (R604 PRIVATE-PAIR-RANK, RANK-SPAN, C1441),
  then row 26c-43, row 26c-34, SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 124: row 26c-42zzzzzzzzzzzzzzzzzzzzzzz (Sections 426 to 432, R604 to R610), one unit of seven short sections.
  No gap in PRIVATE-PAIR-RANK, RANK-SPAN, CYCLE-FLAT, LIVE-PIVOT (i)(ii), TRACE-CUBIC, CODE-CUBIC (null and
  planted). GAP (small), repaired, in FLAT-LINEAR step (i) (dependence between different c; Markov on the
  independent column counts). ERROR in two intermediate statements of FLAT-LEVEL (toggle bit is uniform only on S:
  success probability q/2, not 1/2; rank W_j >= c m fails with probability m exp(-c m), not exp(-c m^2)); Claim
  unchanged. ERROR in the statement of conjecture C1444 (fails at j = 1 with probability >= 1/3: (U,V) = (1,0));
  C1444' and C1444'' proposed. GAP, open as stated: 'C1441 implies cubic C1373' (planted half, as for C1440).
  ERROR in a remark of 427.3 (U = V = all-ones gives F = 0, not G_L x G_R). MINOR: constants in 426.4 and 432.3.
  Eight annotations and one Auditor revision section in the proof file; short entries appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1561_r1567_flat_code.py (T1 to T9, 8 s; reusable: rank2(), link_matrix(), E_h()
  exact SPARSE-VDC inner expectation of a cubic, quad_of_second_derivative() for any polynomial, cycle_flat() /
  block() / full_F() for the R605 matrix, class GF(r) with trace).
  Setup: clone complete, HEAD detached, local main stale: 'git checkout main; git pull --rebase origin main' ended
  at origin/main (nothing unpushed existed); add_repo not available.
  Lesson (30): every 'uniform bit' taken from h must be checked against the mask [edge in S] (h is uniform on S,
  so the bit is 0 off S); and a 'for all j except with probability exp(-c m^2)' that involves a Chernoff bound on
  a single set of size m can only be exp(-c m). For a toggle conjecture, test the first step with each value of
  the companion bit.
  Next: row 26c-42 from Section 433 (if any), then row 26c-43 (WRITEUP_LOWDEG_PLANTED_CLAUDE.md: Sections 1 to 6
  first, then 7 against the audited 396, 397, then 8 to 11 against the notes of runs 120 to 124), row 26c-34
  (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
  Seen while pushing run 124 (not audited): Section 433 (round 1568, R611 ROW-BLOCK) step (i) again says 'each d
  gives rank >= c m/2 with probability >= 1/2'; by the R607 correction this should be q/2 per column (the bit
  U[a,d] vanishes off S), so 2^(-g) should become (1 - q/2)^g. Start the next run there.
- 2026-12-08, run 125: row 26c-42zzzzzzzzzzzzzzzzzzzzzzzz (Sections 433 to 439, R611 to R617), one unit of seven short sections.
  No GAP in the final statements. ERROR in one intermediate statement of ROW-BLOCK (ii) ('m/2 columns d with ad in
  S' is impossible for q < 1/2; corrected to qm/4 with a complete proof, (iii) unchanged). MINOR: ROW-BLOCK (i)
  needs 'ad in S' in the count g (the 1/2 is then right: S is conditioned, so the q/2 worry of run 124 does not
  apply); 'live' in EXP-MOMENT means ad in S; the sequential form of 433.3 is false for c >= 2pq; quantifiers of
  C1448 / C1449 / C1451 made explicit. R615 (planted) verified by polynomial expansion; its private-pair loss
  C(k,2) does not close the planted half of C1440 / C1441. Seven annotations and one Auditor revision section;
  short entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1568_r1574_dual_chain.py (T1 to T9, 3 s; reusable: instance() / Fmat() / W() for
  the CYCLE-FLAT matrix with rows (a,c) and column blocks d, make_basis() / in_span_reduce() xor basis, D() =
  derivative of an F2 polynomial given as a set of frozenset monomials, planted 4-clique polynomial builder in T9).
  Setup: clone complete, HEAD detached, local main stale: 'git checkout main; git pull --rebase origin main' ended
  at origin/main; add_repo not available.
  Lesson (31): when a lemma counts 'good blocks', check that each counted block really carries a free random bit
  under the stated conditioning (here ad in S), and compare every 'at least m/2' with the density of the rarest
  mask (q < 1/2 at the planted parameters).
  Next: row 26c-42 from Section 440 (rounds from 1575, item 100), then row 26c-43 (WRITEUP_LOWDEG_PLANTED_CLAUDE.md:
  Sections 1 to 6 first, then 7 against the audited 396, 397, then 8 to 12 against the notes of runs 120 to 125),
  row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
  Second unit of run 125: row 26c-43a (WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 1 to 6). No gap in Lemma 2.1,
  GOOD-EDGE, MIXED-PIVOT, Q-BIAS, VDC2, SUBSPACE, CUBIC-BIAS, PLANT-BIAS, DECOMP, MULTI-STAR, 4.7, 4.8 (GOOD-EDGE
  and MIXED-PIVOT exhaustive on small graphs). GAP, repaired by restating, in the displayed threshold of QUAD-THM
  (the run 116 correction had not been carried into the write-up, although its header says notes are applied).
  GAP, open as stated: 'C1415 implies the cubic case of C1373' (no bound on R(t); DECOMP costs 2^(R(t))). MINOR:
  VDC2 interval. Four annotations and one Auditor revision section; new audit file
  audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md; short entries appended to the shared files.
  Script: audits/scripts/audit_writeup_lowdeg_s1_s6.py (A1 to A6, 1 s; reusable: graphs(n) all labelled graphs as
  bitmask adjacency, sub(), bias_poly() exact biased bias of a set of bitmask monomials with per-coordinate
  probabilities, sigma_h computation for cubics).
  Lesson (32): a write-up that says 'auditor notes are applied' must be compared with every auditor note of its
  sources; and 'X implies C1373 with DECOMP' must be checked against the factor 2^R.
  Next (supersedes the 'Next' above): row 26c-42 from Section 440 (rounds from 1575), then row 26c-43 Section 7
  (against 396, 397) and Sections 8 to 12 (against the notes of runs 120 to 125), row 26c-34 (ChatGPT notes),
  SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 126: row 26c-42-r126 (Sections 440 to 444, R618 to R622), one unit of five short sections.
  ERROR in a proof step of 441.4 (LIGHT-SUBSPACE): independent vectors of the light set cannot be put in echelon
  order (counterexamples {111,110,101}; weight >= 6 in F2^7); repaired by pivot columns, same bound; lemma stands
  and is superseded by 442 anyway. MINOR: 440.1 needs t <= r + 1; 442.1 (iii) lacks the factor 2^t; 442.2 says
  Bernoulli(p) for K, true only via q = 2p; 443.2 formula not displayed; 443.1 'concentrates' from 4 samples.
  The chain 396.1, 427, 434, 435, 440, 441.1-2, 442 to '4-clique parity bias exp(-c n^2), p in (0,1/2]' has no
  gap found; all links AI-audited once, none by a human. Seven annotations, one Auditor revision section.
  Scripts: audits/scripts/audit_r1575_r1577_pattern_chain.py (T1 to T4; reusable: rank() on bitmask rows,
  has_echelon_order()), audits/scripts/audit_r1578_fiveflat_mc.py (T5 to T7; reusable: cycleflat_rank(m, p, q),
  FIVE-FLAT entry formula).
  Lesson (33): 'take independent vectors of a set and order them in echelon form' is false; use pivot columns of
  the matrix they form. And check exponents of union bounds for sign (r - t + 1 < 0).
  Next (supersedes the 'Next' above): row 26c-42 from Section 445 (rounds from 1580), then row 26c-43 Section 7
  (against 396, 397) and Sections 8 to 12, row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233,
  the rest of row 26c-5, items 27 to 29.
  Second unit of run 126: row 26c-42-r126b (Sections 445, 446). No gap in R623; MINOR slips in the design table.
  Script: audits/scripts/audit_r1580_r1581_design_arank.py (T8 to T10; reusable: cubic_M(mons, N, h, S) alternating
  matrix of D_h P on S for a cubic given by monomial triples).
  Next (supersedes the 'Next' above): row 26c-42 from Section 447 (rounds from 1582: R624 DIAGONAL-EXACT), then row
  26c-43 Section 7 and Sections 8 to 12, row 26c-34 (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the
  rest of row 26c-5, items 27 to 29.
- 2026-12-08, run 127: row 26c-42-r127 (Sections 447 to 449, R624 to R626). GAP, open as stated: 'C1458 settles the
  cubic case of C1373' (447.3; again in 449.4 (3), 451.2, write-up 13.3): planted half needs arank(T) >=
  3 C(k,2) + C (new auditor lemma DROP: arank - 3|D| <= arank_S <= arank), LOW-R3 reaches only r3 = O(log n) and
  needs an uncited structure theorem; the range log n << arank << k^2 is uncovered. GAP, repaired: one-variable
  inequality of 449.2 (grid replaced by Bernoulli for q <= 0.62 plus monotone cells on [0.62, 0.70]). MINOR: N = 7
  row of 448.1 is a search artifact. New: C1459 verified for all 2^20 - 1 cubics on 6 coordinates, 13 values of q
  (equality exactly for monomials and disjoint pairs). Second unit: row 26c-42-r127b (450, 451; no gap in R628) and
  row 26c-44 (S4_CHAIN_CLAUDE.md, whole file: no gap found, conditional on R574, R575).
  Scripts: audits/scripts/audit_r1582_r1584_arank.py (A1 to A5; reusable: Qmats(mons, N), arank2(mons, N, S) exact
  2^(-arank_S), direct()), audits/scripts/audit_c1459_exhaustive_n6.c (4 s; rank table of alternating 6 x 6
  matrices by 15-bit code and subset), audits/scripts/audit_s4_chain_step3.py (C1, C2).
  Setup note: the clone is shallow and local 'main' was a stale unrelated commit; 'git checkout -B main origin/main'
  fixed it (no local work lost). add_repo was not available; push access as before.
  Lesson (34): a hill-climbing 'minimum found' must be compared with the trivial candidates (a single monomial);
  and every 'X settles C1373' needs both the planted half (cost 3 per coordinate of E(K) in analytic rank) and the
  LOW-R3 range (r3 = O(log n)) checked.
  Next: row 26c-42 from Section 452 (rounds from 1587: R629 APEX-ROW, R630, R631 ROW-SPAN 'modulo S-masks'), then
  row 26c-43 Section 7 and Sections 8 to 12 (and 13 against the notes of runs 126, 127), row 26c-34 (ChatGPT
  notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-09, run 128: row 26c-45 (S5_CHAIN_CLAUDE.md, whole file) with row 26c-42-r128 (Sections 452 to 455), and
  second unit row 26c-42-r128b (Sections 456 to 458). No GAP, no ERROR. MINOR in S5_CHAIN Section 7: exceptional
  counts m/8 in (3), (4) against |C_a| >= q m/2 (no good row left for p < 1/4; read q m/16), and a missing
  aggregation over b in (4) (per-row exp(-c m) is not enough for the union over c); both repaired by one annotation.
  The s = 5 theorem (null and planted) has no gap found, conditional on R574 in degree 6; R574 is now the common
  root of the s = 3, 4, 5 bounds and has never been audited line by line in general degree.
  Scripts: audits/scripts/audit_s5_chain.py (E1 to E6, 1 s; reusable: class Inst(m, p, q, extraL, extraR) = five
  parts, G, S, h1..h4 with masks, entry() = full FIVE-FLAT formula, F(), W(a, d), ubits(); Va_direct(I, a, y1);
  rank(), mrank()), audits/scripts/audit_r1591_r1593_six.py (S1 to S3; reusable: det2(), setup(nL, nR) full
  6-clique parity as bitmask monomials, coeff() quadratic coefficient of D_h1..D_h7 by finite differences).
  Setup note: local 'main' was again stale; 'git checkout main; git pull --rebase origin main' left it equal to
  origin/main. add_repo was not available; push access as before.
  Lesson (35): first versions of both scripts were nearly vacuous (15 nonzero coefficients of 1257; 1 nonzero toggle
  of 180) because p-random fixed graphs and masks kill almost every term at m = 2: always print the number of
  nonzero cases and raise the densities until the test bites. And compare every 'all but m/8 rows' with the
  size of the set it is taken from (here q m/2, not m).
  Next: row 26c-42 from Section 459 (rounds from 1594: R636 APEX-FACTOR, R637, R638, R639, R640; check each
  'C reduced to C' for lost factors and for the S-masks), then row 26c-43 Section 7 and Sections 8 to 14, row 26c-34
  (ChatGPT notes), SLICE_STRENGTH_FQ_CLAUDE from line 233, the rest of row 26c-5, items 27 to 29.
- 2026-12-09, run 129: row 26c-42-r129 (Sections 459 to 461, R636 to R639). ERROR found in the intermediate
  conjectures (single-apex C1465, C1466, C1467: zero-apex event Z(x0), probability >= 2^(-6m), kills T^x0); GAP in
  461.3 (a) for q < 1 repaired (restrict L_g to the S-blocks, u' = u . sigma_g). Three notes and one Auditor revision
  section in the proof file (after Section 461); entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1594_r1596_apex.py (reusable: det(), rank() on bitmask rows, inst() full apex
  instance with S-masks, K(), T(), zero_prob()).
  Setup note: local HEAD was detached; 'git checkout main; git pull --rebase origin main'. add_repo not available.
  Lesson (36): when a conjecture asks for an exp(-c m^2) tail, list every family of only O(m) bits that the object
  depends on and ask what happens when it vanishes (here the 6m bits h(x0 C)).
  Next: new row 26c-46 (S6_CHAIN_CLAUDE.md, whole file; it supersedes Sections 462 to 464 as S5_CHAIN did), together
  with Sections 462 to 464 (R640 to R642), then 465 to 469 (R643 to R646, F334, F335), row 26c-43 (write-up
  Sections 7 to 15), row 26c-34, SLICE_STRENGTH_FQ_CLAUDE from line 233, rest of row 26c-5, items 27 to 29.
- 2026-12-09, run 130: row 26c-46 (S6_CHAIN_CLAUDE.md, whole file) with row 26c-42-r130 (Sections 462 to 464). No GAP,
  no ERROR. MINOR: 'indices outside C1, D1 drop' holds only for cofactors with k = 0 (read L_g on rows (b,0));
  Section 9 constants (eps < rho/24 insufficient; rho = 1/8 against R/24: rho = c gamma/72); S-mask on h(bg) missing in
  Section 10 item 2. Three annotations and one Auditor revision section in S6_CHAIN_CLAUDE.md, one note after 464.7.
  Nothing appended to the shared files (no GAP, ERROR or repair of substance).
  Script: audits/scripts/audit_s6_chain.py (A1 to A5, 2 s; reusable: det6(rows) over F2 on 6-bit rows, rank(),
  selection_bound(n, beta, p), entropy checks of the constants).
  Setup note: local HEAD was detached and 'main' stale; 'git checkout main; git pull --rebase origin main' made it
  equal to origin/main. add_repo was not available; push access as before.
  Lesson (37): in a consolidated chain, list every constant with the inequality it must satisfy in each step and
  check the list for a common solution (here rho appeared in three steps with incompatible demands); and check
  'these indices give zero rows' for every index of the family, not only for the one used later (k = 0).
  Next: Sections 465 to 469 (R643 SHARP RANK-CODE SELECTION first, since Section 10 of S6_CHAIN rests on it; R644
  BOOTSTRAP, R645, R646, F335), then new row for SGEN_MULTIPARTITE_CLAUDE.md with Sections 470 to 476 (R647 to R653,
  F336 to F338), row 26c-43 (write-up Sections 7 to 15), row 26c-34, SLICE_STRENGTH_FQ_CLAUDE from line 233, rest of
  row 26c-5, items 27 to 29.
  Second unit of run 130: row 26c-42-r130b (Sections 465 to 469). ERROR in the constant of remark 466.3 (and
  OPEN_PROBLEMS round 1601): a(S) >= arank/2 does not follow from arank >= 6 (1 - q0) N; counterexample star form plus
  three monomials, N = 9; corrected by averaging DELETION: f_T(q0) <= 2^(-arank) (1 + 7 (1 - q0))^N. R643, R644 (i)-(iv),
  R646: no gap found. Entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1600_r1603_bootstrap.py (B1 to B4, 3 s; reusable: a2(mons, N, Smask) exact
  2^(-a(S)) of a trilinear form given by monomials (i, j, l), star(n), rank()).
  Lesson (38): after 'X settles the case arank >= C N', substitute the extreme case into the inequality just proved
  (here arank - 6 (1 - q0) N at arank = 6 (1 - q0) N is 0); and prefer averaging an exact deletion bound to a
  Chernoff cut, which hides a constant of order 1 - q0.
  Next (supersedes the 'Next' above): new row for SGEN_MULTIPARTITE_CLAUDE.md with Sections 470 to 476 (R647 to R653,
  F336 to F338), then row 26c-43 (write-up Sections 7 to 15), row 26c-34, SLICE_STRENGTH_FQ_CLAUDE from line 233,
  rest of row 26c-5, items 27 to 29.
- 2026-12-09, run 131: row 26c-47 (SGEN_MULTIPARTITE_CLAUDE.md, whole file) with row 26c-42-r131 (Sections 470, 471,
  473 to 476). OPEN GAP: the general-s theorem is not proved for s >= 7 (Section 10 (i) 'the same argument is repeated'
  and the last sentence of Section 14: for s >= 7 the J blocks depend on eta(v5 v_t), eta(v6 v_t), eta(v_t v_t1) and on
  alpha_t(p1, .), t >= 7; missing lemma stated as R4 in the Auditor revision). s = 4, 5, 6: no gap found; MINOR:
  constants of 10 (i), 10 (iv) do not close as written (H(3c) > 3c; 2^m 2^(-c m) > 1), stacked rank versus span
  (factor d0), nested typicality; all fixed in the Auditor revision (R1 to R3). Four annotations and one Auditor
  revision section in the proof file; entries appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_sgen_multipartite.py (G1 to G6, 40 s; reusable: rank(), det(rows, cols) on bitmask
  rows restricted to a column list, G6 = Monte Carlo of the s = 6 column small ball).
  Setup note: local HEAD was detached and 'main' stale and the clone shallow; 'git checkout -B main origin/main' and
  'git fetch --unshallow origin main' (20 s). add_repo was not available; push access as before.
  Lesson (39): when an induction is 'repeated', write the object of the next level explicitly and list every row
  family it depends on (here J for s = 7 picks up three new eta families and alpha7(p1, .)); and in every
  'union over sets of size >= m - x' compare H(x/m) m with the exponent, with separate letters for the two constants.
  Next: SGEN_MULTIPARTITE_CLAUDE.md again only if modified (git log); MILESTONE_B_FILTERS Sections 477 to 484 or
  later (rounds 1612 to 1620: R654 to R662, C1478 for slices: R656, R659, R661, R662; Section 472), then row 26c-43
  (write-up Sections 7 to 16), row 26c-34, SLICE_STRENGTH_FQ_CLAUDE from line 233, rest of row 26c-5, items 27 to 29.
  Second unit of run 131: row 26c-42-r131b (Sections 477 to 486). No gap in R659, R661 to R663.
  Script: audits/scripts/audit_r1617_r1621_slices.py (S1 to S4, 2 s; reusable: sub(M, S), W(Ms, x, y, n)).
  Next (supersedes the 'Next' above): SGEN_MULTIPARTITE_CLAUDE.md again only if modified; MILESTONE_B_FILTERS from
  Section 487 (rounds from 1622), Sections 472 and 478, then row 26c-43 (write-up Sections 7 to 16), row 26c-34,
  SLICE_STRENGTH_FQ_CLAUDE from line 233, rest of row 26c-5, items 27 to 29.
- 2026-12-09, run 132: row 26c-47b (SGEN_MULTIPARTITE_CLAUDE.md Sections 15 to 17: s = 7 and the nested row process,
  the author's answer to the open gap R4 of run 131) and row 26c-48 (SPARSE_VDC_CLAUDE.md, whole file). No GAP, no ERROR.
  SGEN: four MINOR repaired in a second Auditor revision (R5 general statement of NRP with frozen ancestors; R6 row
  sets '(1 - g/2) m' instead of 'm/2'; R7 S-masks of pair edges at p < 1/2; R8 nested typicality, Markov step between
  alpha_t(p1, .) and beta(p2, .)). SPARSE_VDC: one MINOR (Jensen over conditioned edges). Entries appended to AUDIT.md
  and CHANGELOG.md (repairs); registry not touched.
  Scripts: audits/scripts/audit_sgen_s7_nested.py (T1 to T4, 1 s; reusable: tuple determinants for any s on |C| columns),
  audits/scripts/audit_sparse_vdc.py (3 s; reusable: deriv(P, hs, y, E), altmatrix by polarization).
  Setup note: as in run 131 (detached HEAD, shallow clone; 'git checkout -B main origin/main', 'git fetch --unshallow').
  Lesson (40): for an induction 'on an instance of the same situation', list at each depth which rows are free, fixed,
  frozen and where each sits; the statement must be general enough to contain its own inner instance. And every
  'every set of >= m/2 rows' needs the good fraction to exceed 1/2, which fails after q-thinning.
  Next: MILESTONE_B_FILTERS Sections 487, 488 (R664, R665), 493 and later (R669), Sections 472 and 478; SGEN and
  SPARSE_VDC again only if modified by the research session; then row 26c-43 (write-up Sections 7 to 17), row 26c-34,
  SLICE_STRENGTH_FQ_CLAUDE from line 233, rest of row 26c-5, items 27 to 29.
- 2026-12-09, run 133: row 26c-49 (DET_FORM_CLAUDE.md, whole file, new in rounds 1634, 1635), row 26c-47c (SGEN Section 18,
  the author's write-out of GENERAL NRP asked for in run 132) and row 26c-42-r133 (Sections 487, 488). No GAP, no ERROR.
  DET_FORM: three MINOR clarifications (D1 to D3) in an Auditor revision. SGEN 18: three MINOR (R9 to R11) in a third
  Auditor revision. Entries appended to AUDIT.md and CHANGELOG.md (repairs); registry not touched.
  Scripts: audits/scripts/audit_det_form.py (T1 to T3, 3 s; reusable: clique_parity(adj, s, nv) by bitmask recursion,
  flat_instance with unequal parts, leftover vertices and K), audits/scripts/audit_sgen_gnrp_constants.py (1 s),
  audits/scripts/audit_r1622_r1623_i2.py (1 s; reusable: pis(Ms, n) = all pi(A) exactly).
  Setup note: add_repo was not available; the clone was present with a detached HEAD, 'git checkout main' and
  'git pull --rebase origin main' sufficed (not shallow this time).
  Lesson (41): when a failure probability is quoted with an explicit constant, recompute the exponent with every
  fraction kept (here the good fraction g dropped out); and 'charged to the vertex' is only valid after counting how
  many vertices may fail (independence across vertices, then a second exp(-c m^2) event).
  Next: MILESTONE_B_FILTERS Sections 493, 494, 496 to 498 (R669, R670, R672 to R674: C1480, slice rank, greedy witness
  lemma R673 is the one with a proof) and anything after Section 500; WRITEUP Section 18; then row 26c-43 (write-up
  Sections 7 to 18), row 26c-34, SLICE_STRENGTH_FQ_CLAUDE from line 233, rest of row 26c-5, items 27 to 29.
- 2026-12-09, run 134: row 26c-50 (C1458_PROOF_CLAUDE.md, whole file, new in round 1639, written 'for audit') and row
  26c-42-r134 (Sections 503 to 506: R679 to R682). No ERROR. One citation GAP: 'srk <= C ark (external)' over F2
  (Sections 493, 503.4, C1458_PROOF 7 (a)) is not covered by Cohen-Moshkovitz (Theorem 1: second inequality only for
  F != F2); it touches only the C1480 corollary, not R679 to R682. Two MINOR (rho_3 step; wording of the R681
  consequence). One Auditor revision in C1458_PROOF_CLAUDE.md, three notes in MILESTONE_B. Entries appended to
  AUDIT.md and CHANGELOG.md.
  Script: audits/scripts/audit_c1458_r679_r682.py (T0 to T6b, 2 s; reusable: bias(T, X, Y, Z) exact for any three
  coordinate lists, symT, pbias with coordinates fixed to 1).
  Setup note: add_repo not available; 'git checkout main' and 'git pull --rebase origin main' sufficed. The
  web-fetch agent can read arXiv abstract pages and ar5iv (first 40k characters) in an unattended run.
  Lesson (42): an 'external equivalence up to constants' must be checked for the field actually used; constants of
  the form 1 - log_q 2 vanish at q = 2. And append auditor notes by section anchor, never 'at the end of the file':
  the research session appends sections during the run.
  Next: Section 507 (round 1642, R683: C1484/C1483 by a bounded high-rank kernel, cubic case of C1373 claimed) FIRST;
  then Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 to 18 (row 26c-43), row 26c-34,
  SLICE_STRENGTH_FQ_CLAUDE from line 233, rest of row 26c-5, items 27 to 29.
- 2026-12-09, run 135: row 26c-42-r135 (MILESTONE_B Sections 507 to 513: R683 kernel argument and the cubic case
  of C1373, R684, R685 k-linear, R686, R687 planted side in every degree, R688 LINEAR-MOD, R689 integer quadratics
  mod 4) with C1458_PROOF_CLAUDE.md Section 10. No GAP, no ERROR; MINOR notes only, inserted by section anchor.
  Shared files not touched. The external theorems behind R683 / R687 were NOT opened: the web-fetch agent was
  refused (permission prompt unanswered in the unattended run), unlike run 134.
  Scripts: audits/scripts/audit_r683_r687_kernel.py (K0 to K4, 3 s; reusable: kbias(T, k, lists) for k-linear
  forms as dicts, symform, pbias with coordinates fixed to 1), audits/scripts/audit_r688_r689_nonclassical.py
  (2 s; exact laws of a linear form mod M on the edges of K_n, null and planted; third derivative of i^Q).
  Setup note: add_repo not available; 'git checkout main' and 'git pull --rebase origin main' sufficed.
  Lesson (43): when a result is 'conditional on external theorems', say in the verdict whether the auditor opened
  them; and check which convention of 'advantage' (difference or half-difference) a TV bound refers to.
  Next: Section 514 (R690) and later; Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 to 19
  (row 26c-43; Section 19 is new); row 26c-34; SLICE_STRENGTH_FQ_CLAUDE from line 233; rest of row 26c-5; items 27 to 29.
  Third unit of run 135: row 26c-42-r135b (Section 514, R690, arrived during the run). No gap. Script
  audits/scripts/audit_r690_oddgraph.py (1 s; reusable: biasL(adj, N) = E_h 2^(-rank L_h), tau, nu).
  Next (supersedes): Section 515 and later; then as above.
- 2026-12-09, run 136: row 26c-42-r136 (MILESTONE_B Sections 515 to 520: R691 to R696) and row 26c-42-r136b
  (Section 521, R697, partial). No GAP, no ERROR. MINOR: slice rank 6 (not 3) per hyperbolic piece in R691 (ii);
  order of quantifiers in R692 (iii). Notes inserted by section anchor; shared files not touched.
  Literature of 518.2 / 520.3 NOT opened: the web-fetch agent was refused again (permission prompt unanswered).
  The auditor's unverified recollection (recorded as such after Section 518): BFHHL abstract says p >= 2, and
  Tao-Ziegler has 'bias implies low rank' for non-classical polynomials in every characteristic = C1490 (b).
  Scripts: audits/scripts/audit_r1650_r1655_nonclassical.py (A to G, 5 s; reusable: class Phase(N, C, Q, Ql, L)
  with P(x) mod 8, T(h, g, k), plant(K); Lh_rows(A, h); alt_decomp(A, N) symplectic pieces; wht()),
  audits/scripts/audit_r1656_integrate.py (5 s; reusable: form(P) = third-derivative form of any value table mod 8
  as a 64-bit mask at N = 4, span_dim()).
  Setup note: local HEAD detached, 'main' stale, clone shallow (depth 50): 'git checkout main' then
  'git reset --hard origin/main' (no local work existed). add_repo not available; push access as before.
  Lesson (44): when the proofs live in the registry rows and the sections are summaries, audit the rows; and for a
  'the lemma must allow X' conclusion drawn from a search, look for the one-line reason (here x_e/8).
  Next: Section 522 and later; R697 (ii) (independent slice rank at N = 4); a human or a run with web access should
  open BFHHL and Tao-Ziegler for C1490 (b); then Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 to 20
  (row 26c-43); row 26c-34; SLICE_STRENGTH_FQ_CLAUDE from line 233; rest of row 26c-5; items 27 to 29.
- 2026-12-09, run 137: rows 26c-42-r137 (Sections 522, 525: R698, R701) and 26c-42-r137b (Sections 523.2, 526:
  R699 (ii), R702). No ERROR. R698 (integration lemma, degree 3): no gap found; (iii) conditional on Lampert's
  srk <= 5 ark + ... (not opened). R702: gap repaired: the word-proof replaced by a complete one (multilinear
  coefficients of P P2 = (2 qt + W)(2 qt2 + W2) and their 2-adic valuations, then R699 (ii)); R699 (ii) itself
  reduced to a finite check on monomial phases. Short pointers appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. NOT audited: 523.3 (R699 (iii)), 524 (R700), R697 (ii).
  Script: audits/scripts/audit_r1657_r1661.py (43 s; reusable: diff_const(P, hs, M, N) iterated difference of a
  value table; cubic_table, quartic_table; T3_units, T4_units; rand_inv; Sform(B, B2, i, j, k, l); U4_16(f, N)
  by the recursion through U2; run_integration(N, s) = the R698 procedure from a value table).
  Setup note: as in run 136 (HEAD detached: 'git checkout -B main origin/main'; add_repo not available).
  Lesson (45): for a phase e(integer polynomial / 2^k) do not track carries: reduce to the multilinear form by
  Moebius inversion and read the derivative form from the coefficients mod 2 after the scaling 2^(deg) (R699 rule).
  Next: Section 527 and later; 523.3 (coset step of the degree-4 reduction: is the restriction to a coset still
  realizable with pair pieces only; hostile small test), 524 (R700); R697 (ii); citations (Lampert, BFHHL,
  Tao-Ziegler, Milicevic, Moshkovitz-Zhu) need a human or a run with web access; then Sections 493, 494, 496 to
  498, 501, 502; write-up Sections 7 to 20 (row 26c-43); row 26c-34; items 27 to 29.
- 2026-12-09, run 138: rows 26c-42-r138 (Sections 527, 528: R703, R704, F354) and 26c-42-r138b (529.1, 532, 533:
  R705, R708 (i) (ii), R709 (i) (ii)). No ERROR in a theorem. GAP: F354 does not refute C1493b (l^4 vanishes on
  (ker l)^4 and is a legal remainder); C1493b, C1493c, C1493d are equivalent as algebraic statements; noted after
  Section 528 and by pointers in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Five auditor notes in the proof file
  (after 527, 528, 529, 532 and at the end for 533).
  Script: audits/scripts/audit_r1662_r1667.py (4 s; reusable: dconst(tab, hs, M, N); T_units(tab, M, N) all
  4-index entries; real_vec(N, B, B2) coordinates of REAL(S); sym_list(n) (rank, diagonal) of all symmetric
  matrices; part F = exhaustive C1496 test).
  Setup note: as in run 137 (HEAD detached: 'git checkout -B main origin/main'; add_repo not available).
  Lesson (46): when a 'failed approach' entry claims to refute a conjecture, test the example against EVERY clause
  of the conjecture as recorded (here the remainder clause absorbs the counterexample).
  Next: Sections 530 (R706), 531 (R707), 532.4, and 534 onward; 523.3 (coset step: now identified as the place
  where the degree-4 integration really lives), 524 (R700); R697 (ii); citations (Naslund, Lampert, BFHHL,
  Tao-Ziegler, Milicevic, Moshkovitz-Zhu) need a human or a run with web access; then Sections 493, 494, 496 to
  498, 501, 502; write-up Sections 7 to 21 (row 26c-43); row 26c-34; items 27 to 29.
- 2026-12-09, run 139: rows 26c-42-r139 (Sections 530, 531: R706, R707) and 26c-42-r139b (Sections 534 to 542:
  R710 to R717). No GAP, no ERROR. MINOR: R710 (iv) 'pivot and (iii)' does not work as worded (Schur complement
  quadratic in lambda), the weak step holds by the principal block; '573892 maps' are unordered tuples; Abel sum
  over t = 0..d. R706 (ii) sketch completed in the auditor note. Two auditor notes in the proof file (before
  Sections 532 and 543); shared files not touched.
  Scripts: audits/scripts/audit_r1669_r1676_diag.c (gcc -O2; 'prog d mode [count seed]': mode 0 exhaustive
  (d = 4: 18 s, prints the maximizers), 1 random, 2 hill climbing on |Z|, 10 + t hill climbing on N_t; reusable:
  zcount() fills NT[rank] and R1), audit_r1669_r1676_diag.py (5 s; reusable: mats_from_code / code_from_mats
  (bit k * NP + p, pairs in lexicographic order, same encoding as the C program), orbit_diag(d), Mx(S, x, d),
  explicit normal-form reduction in part C), audit_r1665_r1666_slice.py (1 s; T(tab, hs, N) from tables mod 16,
  rand_p3(N) random non-classical cubic).
  Setup note: as in run 138 (HEAD detached: 'git checkout -B main origin/main'; add_repo not available).
  Lesson (47): fixed-size index arrays in a quick C checker silently corrupt results at the next d (here pair
  arrays of 16 at d = 7 gave max |Z| = 27): size them for the largest d the usage line allows and sanity-check
  one known value (the diagonal reaches 3^d) before trusting a 'no violation' line.
  Next: Section 543 and later (R718 VC dimension); R711 (iii), R713 (iv), R714 (d = 4, 5), R715 F4/F5 counts;
  523.3, 524 (R700), 529 F355 data, 532.4; R697 (ii); citations (Naslund, Lampert, BFHHL, Tao-Ziegler, Milicevic,
  Moshkovitz-Zhu) need a human or a run with web access; then Sections 493, 494, 496 to 498, 501, 502; write-up
  Sections 7 to 22 (row 26c-43); row 26c-34; items 27 to 29.
- 2026-12-09, run 140: rows 26c-42-r140 (Sections 543, 544: R718, R719) and 26c-42-r140b (545, 546.1, 548:
  R720, R721 (i), R723 (i) (ii); R722 read as an outline). ERROR in a conjecture: C1502 (greedy basis) false at
  d = 5, t = 3 (forms F1 to F5 in the auditor note at the end of the proof file); C1501, C1500 survive. No gap in
  the proved statements. H-TZ found as Tao-Ziegler Theorem 1.20 by a web read (fetch agent; extract only).
  Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Scripts: audits/scripts/audit_r1677_r1678_vc.c (gcc -O2; 'prog d mode [count seed]': 0 exhaustive (d = 4:
  85 s), 1 random, 2 climb on sum_x (d - rank M_x); reusable: ranks(), vcdim(in, coord), greedy(desc, g),
  coords(g, coord)), audit_r1678_c1502_counterexample.py (16 s; all 83328 bases of F2^5; is_greedy(b, rk)),
  audit_r1679_r1682_u4.py (9 s; rand_quartic(N) table mod 16, diff(tab, hs, x), Tbasis, bias_T, u4_16).
  Setup note: as in run 139 (HEAD detached: 'git checkout -B main origin/main'; add_repo not available). This
  session HAD web access (WebSearch through ToolSearch, pages through the web-fetch agent): use it for the
  pending citations (Lampert, BFHHL, Naslund, Milicevic, Moshkovitz-Zhu) if it is there again.
  Lesson (48): a conjecture supported by '0 failures in 2000 random forms' needs an adversarial search before
  it is built on: climb on the statistic that makes the hypothesis bite (here the number of low-rank x); the
  failure rate under uniform sampling was 1.5e-6.
  Next: Section 549 and later; R721 (ii) (iii), R723 (iii); citations with web access; R711 (iii), R713 (iv),
  R714 (d = 4, 5), R715 F4/F5 counts; 523.3, 524 (R700), 529 F355 data, 532.4; R697 (ii); then Sections 493,
  494, 496 to 498, 501, 502; write-up Sections 7 to 23 (row 26c-43); row 26c-34; items 27 to 29.
- 2026-12-09, run 141: row 26c-42-r141 (Sections 551 to 557: R724 to R730). GAP repaired at an interface: the
  large-rank side (SPARSE-VDC 396.1, R686, R687) was classical only and is used for non-classical P in R726,
  R727, R728; extension written in the auditor note at the end of the proof file. MINOR: 554.2 arithmetic,
  555.1 choice of m. ERROR in data: 556.2 entry 113 is 999 (underflow guard). Pointers appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md.
  Scripts: audits/scripts/audit_r1686_r1688_nonclassical.py (2 s; reusable: rand_nc(N, D) table of 2^D P mod
  2^D with DENS[0] the term density, -1 for weight phases; check_A(N, D, p, forced) returns both sides of the
  SPARSE-VDC and R686 inequalities; partB Fourier over a factor; partC base bound).
  Setup note: as in run 140 (HEAD detached: 'git checkout -B main origin/main'; add_repo not available). NO web
  access this run (fetch agent: PROVENANCE_REQUIRED for arxiv.org): the citations are still pending.
  Lesson (49): when a lemma proved for classical polynomials is reused for non-classical ones, re-read its
  proof for 'alternating', '(-1)^P' and 'bias is 0 or 2^(-rank/2)'; and check every table entry near a
  numerical guard (1e-250, caps) against the closed form.
  Next: Section 558 and later; Tao-Ziegler Theorem 1.20 and the other citations with web access; R721 (ii)
  (iii), R723 (iii); R711 (iii), R713 (iv), R714 (d = 4, 5), R715 F4/F5 counts; 523.3, 524 (R700), 529 F355
  data, 532.4, 549; R697 (ii); then Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 to 23 (row
  26c-43); row 26c-34; items 27 to 29.
- 2026-12-09, run 142: row 26c-42-r142 (Sections 558 to 565: R731 to R737) and row 30 (new file
  FIXED_DEGREE_PLANTED_CLAUDE.md, R735). ERROR in a conjecture / conclusion: C1508b (growth D^(1/2)) and the
  reading of R736, R737: the square wave 1[(w + c) mod 2D >= D] of the edge count on about 0.8 D^2 matching edges
  has GF(2) degree <= D and advantage about 0.30 D rho in 0/1 units (exact: 9.541 versus 3.179 for MAJ at D = 32,
  n = 10^4, k = 16). All computed numbers of R731, R732, R734, R736 reproduced. FIXED_DEGREE: no gap found; one
  missing citation (arank <= prank), three minor additions. Pointers appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1691_r1697_single_step.py (parts A to F; C takes 2 minutes, F 45 s, the others
  under 1 s; reusable: anf(tt, m), sym_deg(f) for symmetric f given by its values, law_match(n, k, m) direct
  count, adv_sym(n, k, m, f) exact, first_order(m, f), wave(m, D, c), planted_weights(n, k, edges), rand_nc).
  Setup note: as in run 141 (HEAD detached: 'git checkout -B main origin/main'; add_repo not available). Web
  access not tried this run. Time lost: a 10-minute tool timeout on an O(m^2) degree check at m = 8000; keep
  sym_deg to m <= 700.
  Lesson (50): a 'best at degree <= D' table computed over one family (thresholds) says nothing about the class;
  before trusting a growth law, enumerate the full class at small D (here all symmetric functions of degree <= 4:
  32 functions per m) and let m run past the family's natural range.
  Next: Section 566 and later; whether the research session replaces C1508b; Tao-Ziegler Theorem 1.20, Lovett
  (arank <= prank), Milicevic, Moshkovitz-Zhu, Draisma-Karam, Lampert with web access; R733 and R737 tables;
  R721 (ii) (iii), R723 (iii); R711 (iii), R713 (iv), R714 (d = 4, 5), R715 F4/F5 counts; 523.3, 524 (R700), 529
  F355 data, 532.4, 549; R697 (ii); then Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 to 24 (row
  26c-43); row 26c-34; items 27 to 29.
- 2026-12-09, run 143: row 26c-42-r143 (Sections 566 to 573: R738 to R745). ERROR in the literature status of
  R742 (iii) / C1511: L_(1,1) <= 4d for all degree-d F2-polynomials is known (CHLT 2019, quoted in arXiv
  2107.10797); first-order constant Theta(D) for all polynomials. Auditor lemma: L_(1,2) <= 21/8 for all
  F2-quadratics (graph argument). All exact tables reproduced except those listed in the row. Pointers appended
  to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Scripts: audits/scripts/audit_r1698_r1705_levels.py (parts A to E, 3 s; reusable: gval(mask, w, D) symmetric
  tables of degree <= D by Lucas, wht, rank_f2, law_match) and audit_r1705_levels_all.c (N D; exhaustive levels
  1 and 2, N <= 6).
  Setup note: as in run 142 ('git checkout -B main origin/main'; add_repo not available). Web access WORKED this
  run: load WebSearch through ToolSearch, search the arXiv number, then give the returned URLs to the web-fetch
  agent (it reads about the first 40k characters verbatim).
  Lesson (51): before recording 'open in general' for a Fourier-growth statement, read the introduction of the
  nearest cited paper; the level-1 case was already there.
  Next: Section 574 and later; open CHLT 2019, Tao-Ziegler Theorem 1.20, Lovett (arank <= prank), Milicevic,
  Moshkovitz-Zhu, Draisma-Karam, Lampert by the same web route; R733 and R737 tables; R721 (ii) (iii), R723
  (iii); R711 (iii), R713 (iv), R714 (d = 4, 5), R715 F4/F5 counts; 523.3, 524 (R700), 529 F355 data, 532.4,
  549; R697 (ii); then Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 to 25 (row 26c-43); row
  26c-34; items 27 to 29.
- 2026-12-11, run 144: row 26c-42-r144 (Sections 574 to 578: R746 to R750; Sections 580 to 583: R752 to R755).
  No GAP, no ERROR; three MINOR annotated in the proof file after Section 583. Nothing appended to the shared
  files. No audit run is recorded between 2026-12-09 15:26 UTC (run 143) and this one; the research session
  went from Section 574 to Section 673 in that time, so the backlog is about 90 sections (584 to 673).
  Scripts: audits/scripts/audit_r1706_r1710_vertex_levels.py (4 s; reusable: graph_setup(n), phi_brute, 
  psi_from_phi (vertex Moebius), wht, phi_count(G, m), delta(seq, j), P(n, k, u), compose / lemma_coeffs) and
  audit_r1712_r1715_rank_strata.c (53 s; reusable: set_normal(code), Bxz, rank_rows, stats(): rank of every
  M_x, |Z|, I, J, dominance for every t, dependency of the families [M_x z = x], [M_x z = 0]; random sparse
  normal forms at d = 5..7).
  Setup note: as in run 143 ('git checkout main; git reset --hard origin/main' on the fresh shallow clone;
  add_repo not available; 'forced update' printed by the first pull is a shallow-clone artifact, origin was
  not rewritten). Web access not tried.
  Lesson (52): for these data-heavy sections the statements and proofs live in THEOREM_REGISTRY.md, not in the
  proof file; read the registry rows first, and compare the registry wording with what the author script
  actually computes (here 'sum' versus 'each term').
  Next: Sections 584 to 673 in order (R756 onward; 584 to 587 first), Section 579; citations with web access
  (CHLT 2019, Tao-Ziegler Theorem 1.20, Lovett, Milicevic, Moshkovitz-Zhu, Draisma-Karam, Lampert); R733 and
  R737 tables; R721 (ii) (iii), R723 (iii); R711 (iii), R713 (iv), R714 (d = 4, 5), R715; 523.3, 524, 529
  F355 data, 532.4, 549; R697 (ii); Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 onward (row
  26c-43); row 26c-34; items 27 to 29.
- 2026-12-11, run 145: row 26c-42-r145 (Sections 584 to 590: R756 to R762). No ERROR in a proof. Wrong number in
  R760 (ii) (0.3684, wrong denominator; true 1/2), two unconverged hill-climbing entries in R761 (iii), and the gap
  named in R760 (iii) (C1517) repaired for M <= n/(8k) by auditor lemma J (A5 in the auditor revision before
  Section 591 of the proof file). Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. The research
  session made no commit between run 144 and this run (last research commit 10e0184, 2026-12-10 10:27 UTC).
  Scripts: audits/scripts/audit_r1716_r1717_rado.c (modes rado / slack; reusable: build() gives R_t with the fibre
  bases V_x, dfs() Rado with pruning, greedy() explicit transversal), audit_r1718_r1720_blocks.py (reusable:
  phi_psi(n, live, f) exact Psi for any function of a few edges from the definition; planted_direct; quad_stats),
  audit_r1721_l12.c (ex / hc modes for L_(1,2), N <= 6).
  Setup note: as in run 144 ('git checkout main; git reset --hard origin/main'; add_repo not available). The whole
  run took about 25 minutes; compute is cheap (C at d = 4 exhaustive: 67 s).
  Lesson (53): when an author script prints a "ratio <= 1" check, recompute the denominator from the definition;
  and rerun every hill-climbing maximum with 10 times the budget before quoting it (two of four moved).
  Next: Sections 591 to 673 in order (R763 onward; 591 to 596 first; note R763, R764 are partly withdrawn by
  F385, read Sections 609, 610 with them), Section 579; citations with web access (CHLT 2019, Tao-Ziegler Theorem
  1.20, Lovett, Milicevic, Moshkovitz-Zhu, Draisma-Karam, Lampert); R733 and R737 tables; R721 (ii) (iii), R723
  (iii); R711 (iii), R713 (iv), R714 (d = 4, 5), R715; 523.3, 524, 529 F355 data, 532.4, 549; R697 (ii); Sections
  493, 494, 496 to 498, 501, 502; write-up Sections 7 onward (row 26c-43); row 26c-34; items 27 to 29.
- 2026-12-11, run 146: row 26c-42-r146 (Sections 591 to 596: R763 to R768). No ERROR in a proof. R763 rederived
  from the A. Markov endpoint inequality (B1). R767: the inequality dim span >= 1 + L + Q is an equality (B2:
  invariance under the common kernel), verified by truth tables on all forms at d = 3, 4; so C1519 <=> C1516b at
  t = 2. R765: hill-climbing maxima unconverged again; one sentence false (B3). Pointers appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md. The research session made no commit since 10e0184 (2026-12-10 10:27 UTC).
  Scripts: audits/scripts/audit_r1727_r1728_span.c (reusable: truth-table span of all h(M_x z) over R_2 with L, Q,
  N_2, (def, exc); change "cnt > 4" for other t, d <= 4 as written), audit_r1725_second_big.py.
  Setup note: the clone is shallow and starts on a detached HEAD with a stale local main; 'git checkout main;
  git fetch --deepen=100 origin main; git merge --ff-only origin/main' works (add_repo not available). Author d = 6
  climbs of r1727 use seed 2, d = 5 seed 1. Run took about 40 minutes.
  Lesson (54): for a maximum over polynomials of degree <= D, check monotonicity in D (inclusion) across the rows
  of the table; a row below the previous degree's value proves non-convergence without any rerun.
  Next: Sections 597 to 673 in order (R769 onward; 597 to 602 first: F379, C1519c proof R770), Section 579;
  citations with web access (CHLT 2019, Tao-Ziegler Theorem 1.20, Lovett, Milicevic, Moshkovitz-Zhu,
  Draisma-Karam, Lampert); R733 and R737 tables; R721 (ii) (iii), R723 (iii); R711 (iii), R713 (iv), R714
  (d = 4, 5), R715; 523.3, 524, 529 F355 data, 532.4, 549; R697 (ii); Sections 493, 494, 496 to 498, 501, 502;
  write-up Sections 7 onward (row 26c-43); row 26c-34; items 27 to 29.
- 2026-12-11, run 147: rows 26c-42-r147, 26c-42-r147b (Sections 597 to 607: R769 to R779). No GAP, no ERROR in a
  proof (R770, R771, R772 (i), R773, R776 (i) all hold). All exhaustive tables reproduced by one independent program.
  Findings that limit conclusions: (D3) shortest cycles of the arc graph are not only of length 3 or 4 (C_L: girth L
  at d = L; random girth-5 forms at d = 5, 6); (D4) C1522b is false at t = 2: needed modifications >= corank N = 3
  for C_3 + C_3 + C_3 (d = 9); (C3) cyclic forms at d = 6 exist by direct sum, so "none found" in R774, R779 is a
  search failure; (C1) explicit violators of C1519b at d = 5; (D1) rank-1 modifications never change the rank.
  Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. The research session made no commit since
  10e0184 (2026-12-10 10:27 UTC).
  Scripts: audits/scripts/audit_r1729_r1734_arcs.c (gcc -O2 -fopenmp; modes ex / rnd / l2 / ext / sum; d <= 6 for
  t = 2, AUD_T=3 for t = 3 at d <= 5; reusable: analyze() gives R_t, ranks, images, row spaces, L, Q, plane loads,
  arc matrix N, girth, fibres on cycles, minimal number of modified witnesses; d = 4 exhaustive takes 6 s at t = 2
  and 28 s at t = 3), audit_r1729_witness.py, audit_r1735_long_cycles.py, audit_r1739_direct_sum_corank.py (pure
  Python, any block structure, d <= 12 in under a second).
  Setup note: as in run 146 (detached HEAD and stale local main: 'git checkout main; git pull --rebase origin main'
  worked; add_repo not available). Author seeds: r1729_dichotomy_hc "5 300 1500 1" and "6 40 800 2" reproduce
  R769; r1734_modwit5 arguments for d = 5 unknown. Run took about 15 minutes of wall time.
  Lesson (55): when a search "finds no example at d = 6", build one by direct sum from a smaller dimension before
  recording the case as untested; and read any "at most two in all data" as a statement about d <= 6 until a
  direct sum of three blocks has been tried.
  Next: Section 608 (R780), then 609 to 673 in order (609, 610 withdraw parts of R762 to R764; 611 to 619 use the
  kernel-indicator rules: check them against D1, D3, D4), Section 579; citations with web access (CHLT 2019,
  Tao-Ziegler Theorem 1.20, Lovett, Milicevic, Moshkovitz-Zhu, Draisma-Karam, Lampert); R733 and R737 tables;
  R721 (ii) (iii), R723 (iii); R711 (iii), R713 (iv), R714 (d = 4, 5), R715; 523.3, 524, 529 F355 data, 532.4,
  549; R697 (ii); Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 onward (row 26c-43); row 26c-34;
  items 27 to 29.
- 2026-12-11, run 148: row 26c-42-r148 (Sections 608 to 614: R780 to R786). No GAP, no ERROR in a proof (pairing
  lemma R786 (i) and symmetry R783 (i) hold). All exhaustive tables reproduced. Finding that refutes a conjecture and
  two data generalizations: (E3) at d = 6 the direct sum C_3 + C_3 is repaired by Z/Z and not by Z/Pn or Pn/Pn, so
  the mod-3 rule (R785 (iii), C1523b), "two kernel indicators never repair" (R783 (ii)) and the type map (R786 (iii))
  hold only for d <= 5 shapes; direct-sum lemma proved (repairs decouple over blocks). (E1) Pn is the target x + p;
  (E2) v(Z) + v(Pc) + v(Pn) = 0 proved; (E4) ratio columns of 608.1 are over nonzero denominators; (E5) one
  OPEN_PROBLEMS clause (round 1740) missed by the F385 sweep. Pointers appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md. The research session made no commit since 10e0184 (2026-12-10 10:27 UTC).
  Scripts: audits/scripts/audit_r1740_r1741_levels.c (./a.out m D: exact signed level sums over all F2-polynomials of
  degree <= D, m <= 6), audit_r1743_r1746_pairs.c (gcc -O2 -fopenmp; modes ex / rnd / sum; reusable: lker() left
  kernel, all repairing pairs with location and type, pairing-lemma prediction, type map; d = 4 exhaustive in 4 s),
  audit_r1745_c3c3_counterexample.py (pure Python).
  Setup note: as in run 147 ('git checkout main; git pull --rebase origin main'; add_repo not available). Run took
  about 30 minutes.
  Lesson (56): a rule read off two-repair forms at d <= 5 must be tested on a direct sum of two cyclic blocks
  (d = 6) before it is recorded as a conjecture; direct sums decouple repairs block by block.
  Next: Sections 615 to 673 in order (615 to 619 first: cycle row sums, pendant rules; check them on C_L and on
  direct sums), Section 579; citations with web access (CHLT 2019, Tao-Ziegler Theorem 1.20, Lovett, Milicevic,
  Moshkovitz-Zhu, Draisma-Karam, Lampert); R733 and R737 tables; R721 (ii) (iii), R723 (iii); R711 (iii), R713 (iv),
  R714 (d = 4, 5), R715; 523.3, 524, 529 F355 data, 532.4, 549; R697 (ii); Sections 493, 494, 496 to 498, 501, 502;
  write-up Sections 7 onward (row 26c-43); row 26c-34; items 27 to 29.
- 2026-12-11, run 149: row 26c-42-r149 (Sections 615 to 619: R787 to R791). No GAP, no ERROR. All d = 4 tables
  reproduced by one independent program. Additions in the auditor revision before Section 620: (F1) pendants of a
  3-cycle lie off span(C), have rank 2, no arc back, B(u, pred) = 0 and B(u, succ) in {0, c} (proof); (F2) w -> w + a
  is a bijection between rejected pendants at a and pendants u at pred(a) with B(u, succ) = 0, u + succ in R_2
  (proof); (F3) native singular d = 6 forms exist at rate 10^-3 among random sparse forms; the level-1 rule fails on
  37 of 15156 3-cycles and the tree rule holds on all (depth 2 only). No pointer appended to the shared files (no
  gap, error or repair). The research session made no commit since 10e0184 (2026-12-10 10:27 UTC).
  Scripts: audits/scripts/audit_r1747_r1751_pendants.c (gcc -O2 -fopenmp; modes ex / rnd / sum; reusable: cycle()
  is called for every simple directed cycle of length 3 to 6 of every singular form with its row sum, pendant set,
  linear solve for S, level-1 rule, tree rule; rnd mode is parallel, 6 x 10^6 forms at d = 6 in 20 s on 2 cores).
  Setup note: as in run 148 ('git checkout -B main origin/main' also works; add_repo not available). Run took about
  35 minutes.
  Lesson (57): replace "hill climbing finds no singular form at d = 6" by random sparse sampling (density 0.04 to
  0.11), which gives thousands of native singular forms per minute; and count spanning only over vectors that were
  first verified to lie in the kernel (a rank test on unverified vectors can pass by accident).
  Next: Sections 620 to 673 in order (620, 621: second-order data; 622: trees on 4- and 5-cycles; 623 to 627 contain
  proofs: R795 row-sum lemma (its parts (a), (b) overlap with F1), R796 pendant lemma, R797 walk lemma, R798, R799:
  read these as a hostile referee, one proof at a time), Section 579; citations with web access (CHLT 2019,
  Tao-Ziegler Theorem 1.20, Lovett, Milicevic, Moshkovitz-Zhu, Draisma-Karam, Lampert); R733 and R737 tables;
  R721 (ii) (iii), R723 (iii); R711 (iii), R713 (iv), R714 (d = 4, 5), R715; 523.3, 524, 529 F355 data, 532.4,
  549; R697 (ii); Sections 493, 494, 496 to 498, 501, 502; write-up Sections 7 onward (row 26c-43); row 26c-34;
  items 27 to 29.
- 2026-12-11, run 149, second part: row 26c-42-r149b (Sections 622 to 625: R794 to R797). No GAP. Proofs of R795,
  R796, R797 hold (R797 (b) table rederived). ERROR in a data sentence of R795 / 623.2 (partner pendant is
  selected, not unselected): annotated in place, pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  F1, F2 of the first part turned out to duplicate R795 (b), R796 (noted in the revision). Sections 620, 621 were
  skipped (data on Walsh transforms; programs r1752_vblocks.py, r1753_dense.py) and stay open.
  Script: the same program prints a line "R795-R797" (row sum = 1_P, (a) of R797, beta, partners, cosets).
  Lesson (58): before writing an auditor lemma for a data statement, grep the registry for the next ten results;
  the author may prove it two rounds later.
  Next: Sections 626 to 673 in order (626 R798: four points claimed outside R_2 and step (iii); 627 R799; then 628
  onward), Sections 620, 621, 579; the rest of the list of the first part is unchanged.
- 2026-12-11, run 150: row 26c-42-r150 (Sections 626 to 629, 631: R798 to R801, R803). No GAP, no ERROR. Proofs of
  R798, R799, R800 (i), R803 checked line by line; two missing lines supplied in the auditor revision before
  Section 632 (H1, H2); R803 check extended to all coordinates. No pointer appended to the shared files.
  Scripts: audits/scripts/audit_r1758_r1760_level2.c (run 149 program plus the report line "R798-R800"; S1, att,
  In, A, P, sum are available inside cycle() for further per-cycle tests), audits/scripts/audit_r1761_r1763_dirsum.c
  (d = 3, 4 exhaustive, zero(r) / del(r) for every coordinate, 66 s at d = 4).
  Setup note: the clone is shallow (depth 50) and starts on a detached HEAD with a stale local main; use
  'git checkout main; git reset --keep origin/main' after the first pull. The research session made no commit since
  10e0184. Section 630 (R802) skipped: it needs the Q2 definitions of 620, 621 (read 620 first).
- 2026-12-11, run 150, second part: row 26c-42-r150b (Sections 632 to 635: R804 to R807). One GAP, repaired: R806
  (iii), rank >= 3 for sums of L - 1 cycle points (auditor revision before Section 636, K1); statement unchanged.
  R807 cycle census redone without a length bound. Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Scripts: audits/scripts/audit_r1765_r1767_cycles.py (tables for independent cycles, L = 4 to 10),
  audits/scripts/audit_r1767_cyclelens.c (all simple cycles at d = 3, 4, 6 s).
  Lesson (59): when a proof names "the vectors for j = p, q, r", check that p, q, r are distinct in the extreme
  cases (complement of one index, runs wrapping around the cycle).
  Next: Sections 636 to 673 in order, then 630 with 620, 621, then 579; the rest of the list is unchanged.
- 2026-12-11, run 151: rows 26c-42-r151 (Sections 636 to 638: R808 to R810) and 26c-42-r151b (Sections 639 to 642:
  R811 to R814). No GAP, no ERROR. All exhaustive and computer-assisted results reproduced independently; (5,5)
  pair run of R814 completed by the auditor (none consistent). MINOR: M1 (out-neighbour counts include the origin),
  N1 (n >= 6 against n = 5 in R811), N4 (a) (line for r <= m - 1). No pointer appended to the shared files. The
  research session made no commit since 10e0184 (2026-12-10 10:27 UTC).
  Scripts: audits/scripts/audit_r1768_r1769_sandwich.c (gcc -O2 -fopenmp; arg d = 1 to 4; corank over F2, all simple
  cycles, nu, tau, neighbour counts; 6 s at d = 4), audit_r1770_dirsum_corank.py (analyse(d, bee) for any normal
  form up to d = 8: R_2, corank, all cycles; from_coeffs() reads the author notation k:ij), audit_r1771_symmetric.py,
  audit_r1772_r1773_linear.py (modes selftest / control / single L ... / pair L1 L2; consistent(r, pts, arcs) is a
  reusable solver for "can these points with these arcs lie on cycles of a normal form"; pair 5 5 takes 2 minutes).
  Setup note: as in run 150 ('git checkout -B main origin/main'; add_repo not available). Run took about 15 minutes.
  Lesson (60): a pure Python solver with early exit handles 10^6 configurations per minute; when the author reports
  "run did not finish", try an independent run before leaving the case open. Pattern counts of two enumerations
  need not agree (the author counts labelled patterns with repetitions); compare configurations per pattern size
  instead (2960 = 30 + 1605 + 1225 + 99 + 1 for 7 points).
  Next: Sections 643 to 673 in order (643 R815, 644 R816: level-2 nodes; 646 to 648 contain proofs R818 to R820:
  one proof at a time; later uses of the linear method, R822, R826, can be rechecked with consistent()), then 630
  with 620, 621 (which also closes the condition on R811), then 579; the rest of the list is unchanged.
- 2026-12-11, run 152: row 26c-42-r152 (Sections 643 to 649: R815 to R821). One GAP, repaired (P1: 648.3 step 3
  circular; T(k) inside Z(k) proved from E(k) independent and selection). One false statement annotated (648.1 for
  all pendants; counterexample u, u + c). The beta defects were found by hand before reading Section 649 and
  coincide with the author's F392 / R821. Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1775_r1781_tree.c (ex d | rnd d seed n permille; literal Z(k), L(k), T(k) for every
  3-cycle, d <= 6; counters are named in the output; 3 x 10^7 forms at d = 6 in 44 s).
  Setup note: as in run 150 ('git checkout main; git reset --keep origin/main'; add_repo not needed, push access
  works through origin). The research session made no commit since 10e0184. Run took about 40 minutes (one pass of
  seven sections, because 646 to 649 form one proof chain).
  Lesson (61): in an induction "E(k) independent implies E(k+1) independent", list for every cited step which
  independence it uses (E(k) or E(k+1)); and check every use of a lemma with a free parameter (beta) at the base
  level, where the parent structure is the cycle and not the tree.
  Next: Sections 650 to 673 in order (650 R822: C1536 for L-cycles, coset lemma and row lemma by a finite check;
  651 to 654; 655 R827 onward contain proofs: one at a time; R822, R826 can be rechecked with consistent() of run
  151), then 630 with 620, 621, then 579; the rest of the list is unchanged.
- 2026-12-11, run 153: row 26c-42-r153 (Sections 650 to 655: R822 to R827). No GAP, no ERROR. Hand recomputation
  of the coset lemma, row lemma, sum, R825 lemma and theorem, R826, R827 (a); lines T1 to T7 in the auditor
  revision before Section 656. No pointer appended to the shared files.
  Script: audits/scripts/audit_r1782_r1787_lcycles.c (ex d | rnd d seed n permille; ALL simple directed cycles of
  length 3 to 8 with statistics by L: pendants, cosets, rows of selected pendants, literal Z(2), tree by the
  uniform rule, foreign cycle nodes, corank against number of cycles; 3 x 10^7 forms at d = 6 in 65 s; reusable
  for any later statement about L-cycles).
  Setup note: 'git checkout main; git pull --rebase origin main' worked directly; add_repo not available and not
  needed. The research session made no commit since 10e0184. Run took about 35 minutes.
  Lesson (62): random sparse forms at d = 6 give about 30 cycles of length >= 4 with pendants per million forms,
  but no tree of depth 2 on them; to test depth on long cycles a planted family is needed (d >= 7, Python).
  Next: Sections 656 to 673 in order (656 R828 and 655.3: computations, recheck with consistent() of run 151;
  657 R829 chord lemma, 658 R830 window lemma, 659 R831 left-kernel theorem: proofs, one at a time; 660, 661
  R832, R833), then 630 with 620, 621, then 579; the rest of the list is unchanged.
- 2026-12-11, run 153, second part: row 26c-42-r153b (Sections 657 to 659: R829 to R831, the chain the author
  asked to audit first). No GAP, no ERROR in a result. Hand recomputation of the window lemma, rotation and case
  analysis; remarks U1 to U5 in the auditor revision before Section 660 (case 3 of 659.2 is empty, not a duplicate;
  rotation needs global minimality). No pointer appended to the shared files. Section 656 (R828) skipped
  (computation, superseded by R831).
  Script: audits/scripts/audit_r1790_r1791_window.py (outside M | inside M | ek M; imports consistent() of run 151;
  inside 8 takes 16 s).
  Lesson (63): for a case analysis, enumerate the abstract solutions with the case label attached (here Z); a case
  described as "same solution" may be empty.
  Next: Sections 660 to 673 in order (660 R832 repair criterion, 661 R833 right kernel: proofs; 662 to 665 data
  and t = 2 rule R835: proof (a) on cycle nodes in spans of other cycles; 666 to 673 lemmas R838 to R845), then
  656, 630 with 620, 621, then 579; the rest of the list is unchanged.
- 2026-12-11, run 154: row 26c-42-r154 (Sections 660 to 662: R832 to R834). One GAP, repaired (V2: R833 (b),
  singularity of the restricted evaluation matrix does not pass to the principal submatrix of N on R_2 meet
  span(C)); one false identification annotated (V1: R833 (a), counterexample at d = 4, 40320 of 53760 3-cycles).
  R832: no gap. Two lemmas supplied that the author lists as missing: z_C = 1_C + 1_A (+ 1_0 by parity) and the
  odd-choice counts (V3, V4). Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_r1792_r1794_repair_rker.c (ex d | rnd d seed n permille | ds seed n; right kernel,
  all one-per-cycle repairs of three shift types, random deltas, local kernels, pairs; 7 s at d = 4; kernel() and
  newrow() are reusable for R835 to R837).
  Setup note: 'git checkout -B main origin/main' (add_repo not available, not needed). The local clone had a stale
  remote ref (cdf8bc4, 2026-12-09) that is not an ancestor of origin/main; nothing was done about it. The research
  session made no commit since 10e0184. Run took about 30 minutes.
  Lesson (64): "restricted form on a B-closed subspace W" and "N restricted to W" differ, because R_2 is defined by
  the rank on the whole space; check every later use of restriction to span(C) for 3-cycles.
  Next: Sections 663 to 673 in order (663 R835: proof of the t = 2 rule, check which kernel vector it uses and the
  off-diagonal pairings when spans meet; 664, 665 data; 666 to 673 lemmas R838 to R845, one proof at a time), then
  656, 630 with 620, 621, then 579; the rest of the list is unchanged.
- 2026-12-11, run 154, second part: row 26c-42-r154b (Sections 663 to 665: R835 to R837). No GAP, no ERROR. R835
  rederived by hand (remarks W1 to W4 in the auditor revision before Section 666); V1 of the first part does not
  reach R835. No pointer appended to the shared files.
  Script: audits/scripts/audit_r1796_r1797_t3.c (args d t; N_t on R_t for d <= 4: corank distribution, repairs
  with corank modifications, single-modification counts; 31 s for d = 4, t = 3; no cycle statistics).
  Total time of run 154: about 25 minutes.
  Next: Sections 666 to 673 in order (lemmas R838 to R845, one proof at a time; 664.2 cycle statistics at t = 3
  can be added to audit_r1796_r1797_t3.c if a later proof depends on them), then 656, 630 with 620, 621, then 579;
  R755 and R773 should be re-read once as the last links of C1500 at t = 2; the rest of the list is unchanged.
- 2026-12-11, run 155: row 26c-42-r155 (Sections 666 to 673: R838 to R845). One ERROR in a general lemma (X2:
  R845 (ii) "nothing changes" and (iii) without the hypothesis that no single change at x1 repairs), corrected
  statement added, no effect on the F396 analysis. One MINOR (X3: R839 (i) at x = 0). One auditor strengthening
  (X1: at rank <= 3 an even-in-degree-2 pushforward is zero, by Reed-Muller duality and f(x) = 0). F396 form
  rebuilt from the stored coefficient vector and confirmed (no single repair, 60 mixed double repairs, s = 24).
  Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Scripts: audits/scripts/audit_r1798_r1805_rowmod.py (lemma seed n | f396; kernel(), load_f396() reusable) and
  audits/scripts/audit_r1799_r1802_push.c (args d t; all corank-1 forms at d <= 4 with v, rho, s, p, E, Phi,
  second-moment test; 20 s at d = 4, t = 3).
  Setup note: 'git checkout -B main origin/main' (add_repo not available, not needed). The research session made
  no commit since 10e0184. Run took about 20 minutes.
  Lesson (65): when a section states lemmas without proof, the proof is in the registry row; and a lemma proved
  "for general N" but tested only on one special matrix (F396) should be tested on random matrices.
  Next: all sections up to 673 are audited except 656 (R828, computation), 630 with 620, 621 (R802), and 579;
  do these in this order, then any new section the research session adds (674 onward), then re-read R755 and
  R773 as the last links of C1500 at t = 2; the rest of the list is unchanged.
- 2026-12-11, run 156: row 26c-42-r156 (Sections 620, 621, 630: R792, R793, R802). No GAP, no ERROR. R802 (i)
  checked by hand and from the definitions (n = 5); Table 630.2 reproduced; remark Y2 in the auditor revision
  after Section 630: on a star, symmetric functions keep the ratio of C1518d at 0.56 to 0.66 for every D = 2^j,
  independent of n and k (the author's reading "decreases with n" is for functions symmetric in all edges only).
  No pointer appended to the shared files.
  Scripts: audits/scripts/audit_r1752_r1762_symq2.py (brute | table | mono; walsh(), q2_def() reusable for any
  Q2 statement at n <= 5), audits/scripts/audit_r1762_star_sym.c (arg mmax; all symmetric g on a star),
  audits/scripts/audit_r1762_star_square.py (widths).
  Setup note: 'git checkout -B main origin/main' (add_repo not available, not needed). The research session made
  no commit since 10e0184. Run took about 30 minutes.
  Lesson (66): when the author tests a conjecture on "symmetric functions", ask symmetric in which variables;
  the same family on a sub-structure (star, clique) can behave differently because the pair weights change.
  Next: 656 (R828, computation: corank-two pairs with consistent() of run 151, certificates), then 579 (R751,
  adversarial search, r1711_dom5.c), then any new section the research session adds (674 onward), then re-read
  R755 and R773 as the last links of C1500 at t = 2; the rest of the list is unchanged.
  Note for the star search (not in the audit file, heuristic, unchecked): on a star W2 = 2^-m sum_x F(x) K2(abs(x))
  with K2(w) = ((m - 2w)^2 - m)/2, so abs(W2) <= E abs(K2) which is about 0.48 m; a violation abs(W2) > D^2 needs
  m >= about 2 D^2 edges (D = 3: m >= 19), so small m cannot decide it; for D = 2 the Fourier support of
  (-1)^quadratic is a coset of dimension 2h with coefficients 2^-h, which seems to give abs(W2) <= 21/8 (attained,
  m = 7): worth writing as a lemma and checking.
- 2026-12-11, run 157: row 26c-42-r157 (Sections 656 and 579: R828, R751). No GAP. One ERROR in a registry sentence
  (Z3: exactly one dependency, the total sum of the cycle points, needs L - 1 groups, not three), no consequence.
  One MINOR scope note (Z1: the author's corank-two family misses 12, 111, 625 classes at L = 8, 9, 10). Auditor
  extension Z2: corank two excluded exhaustively at L = 9 and 10. R751: no violation. Pointers appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md.
  Scripts: audits/scripts/audit_r1788_corank.py (selftest | pairs L [n seed] | canon L c [n seed] | mincert L;
  rows(), solvable(), canon() reusable for any cycle configuration) and audits/scripts/audit_r1711_dominance.c
  (ex d | hc d restarts steps seed; stats() gives N_t and Z of a normal form at d <= 7).
  Setup note: local main was 50 stale commits off; 'git pull --rebase origin main' ended at origin/main exactly
  (add_repo not available, not needed). The research session made no commit since 10e0184.
  Lesson (67): an "exhaustive" enumeration with a fixed choice of basis positions is exhaustive only up to the
  symmetries that move the basis there; count the canonical classes independently and compare.
  Next: every section up to 673 is now audited. Then: any new section the research session adds (674 onward);
  re-read R755 and R773 as the last links of C1500 at t = 2; then the oldest audits with a new angle; open
  auditor leads: hand proof for the total-sum dependency (Z3 certificate), star form of C1518d (note of run 156).
- 2026-12-11, run 158: rows 26c-42-r158 and 1-p2. No GAP, no ERROR, no proof file changed, no pointer appended to
  the shared files. (1) R755 (i), R773 (proof part), R836 (a) rederived (notes Z1 to Z5 in the audit file; Z4: the
  predecessor target lies in im M_x because B is symmetric). New end-to-end program
  audits/scripts/audit_c1500_t2_certificate.py (all3 | rnd d n seed | seeded d L n seed | sums; check(d, bee) is
  reusable for any normal form given as a dict (i, j) -> B(e_i, e_j), 0-based, i < j). (2) First re-audit of an old
  item with a new angle: item 1, BASIC_IDENTITIES.md, audits/scripts/audit_basic_identities_pass2.py.
  Setup note: 'git checkout -B main origin/main' (add_repo not available, not needed). The research session made
  no commit since 10e0184. Run took about 25 minutes.
  Lesson (68): for a chain of lemmas that ends in a certificate (here: independent low-degree functions), a
  program that builds and verifies the final certificate tests all interfaces at once and is cheap.
  Next: any new section the research session adds (674 onward); then continue the re-audits of old items with a
  new angle in checklist order (item 2 DIVIDED_POWER_BOUND.md, then items 3, 4, ...; item 4 and item 9 ask for a
  rederivation of G4 and H4 from scratch); open auditor leads: hand proof for the total-sum dependency (Z3 of run
  157), star form of C1518d (note of run 156), injectivity of multiplication by gamma_2(A) (pass 2 of item 1).
- 2026-12-11, run 159: rows 2-p2, 3-p2, 4-p2 and item 27. No GAP, no ERROR; no pointer appended to the shared
  files. (1) Pass 2 with new angles on DIVIDED_POWER_BOUND.md (exhaustive n <= 4; shorter second proof of Lemma 3;
  gamma_j is the classical divided power mod 2 on even elements), FPT_STEP1_CLUSTERING.md (adversarial instances
  where one center serves 16 L-values; interface with step 3 and fpt_theorem.tex) and FPT_STEP3_GAUGE.md (G4
  rederived; sharpening G4': y . J(l) = 0 already forces l_j(y) = 0 for y in S_j; independent brute force to n = 6).
  (2) Item 27, papers/np_completeness.tex: no gap found; planted test of the converse of the forcing theorem.
  Process note: runs 157 and 158 dropped items 27 to 29 from their "Next" lists although they were marked "no";
  the prompt asks for unfinished items first. Items 28 and 29 are still "no".
  Scripts: audits/scripts/audit_divided_power_pass2.py, audit_fpt_step1_pass2.py (LE(), check_instance(), family()
  reusable for clustering tests at any n, t), audit_fpt_step3_pass2.py (class Alg: forms as integers; run() enumerates
  all legal solutions), audit_np_completeness_forcing.py (instance() runs the extraction of the forcing proof).
  Setup note: 'git checkout main; git pull --rebase origin main' (add_repo not available, not needed). The research
  session made no commit since 10e0184. Run took about 15 minutes of wall time.
  Lesson (69): read the last rows of the checklist table itself, not only the previous "Next" paragraph; an
  unfinished item can fall out of the handed-down list.
  Next: item 28 (papers/invariant_lower_bound.tex against INVARIANT_LOWER_BOUND.md), then item 29 (upper_bounds_Qp.tex
  and the other manuscripts of papers/ not yet audited; candidates: additivity_small_cases,
  clique_threshold_depth2, partition_rank_hardness, quartic_strength_hardness(_full), slice_strength_all_fields,
  strength_hardness_survey, subrank_complexity, term_rank_char2, and whether rows elsewhere in this table already
  cover them); then any new section the research session adds (674 onward); then the re-audits of old items in
  checklist order (item 5 FPT_STEP4_ALTERNATIVE.md next; item 9 asks for a rederivation of H4); open auditor leads:
  total-sum dependency (run 157), star form of C1518d (run 156), injectivity of multiplication by gamma_2(A)
  (run 158), usefulness of G4' in steps 4 and 5 (this run).
  Correction to the "Next" above (same run): the table still has EIGHT rows marked "no"; in table order they are
  25b-19 (conditional: only if a section was added after 116), 26c-5 (remaining long proof files), 26c-46
  (S6_CHAIN_CLAUDE.md, 108 lines), 26c-42 (remaining sections of the milestone file listed in that row), 26c-43
  (write-up Sections 7 to 12), 26c-34 (ChatGPT notes), 28, 29. The next run must start by reading these rows and
  take the first ones that are really unfinished (some may only need their "done" cell updated), before any re-audit.
- 2026-12-11, run 160: rows 28, 28b (new), 26c-43b (new), and two bookkeeping rows (25b-19: nothing to audit; the
  first 26c-46 row was a duplicate). (1) Item 28, papers/invariant_lower_bound.tex with proofs/INVARIANT_LOWER_BOUND.md
  (R037 to R039): no GAP, no ERROR; six MINOR points; the step |E_N| >= p/|E|^(N_0) of the type-class lemma had no
  proof and now has one (comment block in the .tex). (2) WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 7 to 9: GAP in 9.2 /
  9.3 (the reduction to C1429, already repaired in the source in run 121, was still printed in the write-up), repaired
  by annotation and an Auditor revision at the end of the file; pointers appended to AUDIT.md, CHANGELOG.md,
  THEOREM_REGISTRY.md.
  Scripts: audits/scripts/audit_invariant_lb_fourier.py (make_field(p) builds GF(2^ord_p(2)) with a p-th root of unity;
  run(p, forms, g) tests the whole Fourier reduction on random invariant triples; reusable for any code and any g),
  audit_invariant_lb_points.py (lemma_pts, slopes(lam, g) exact cross ratios, entropy checks),
  audit_writeup_lowdeg_s7_s9.py (phi(g) of TRI-GROUP by enumeration, TRI-QUAD bound lnquad(m, gamma)).
  Setup note: the clone is shallow and its local branch 'main' can be 50 commits behind and "diverged" from
  origin/main; 'git checkout -B main origin/main' at the start (when there is no local work) fixes it. Running
  author scripts can modify tracked __pycache__ files: 'git checkout -- experiments' before committing.
  Lesson (70): a consolidated write-up is not covered by the audit of its sources: corrections made in the source
  Sections are not propagated (three un-applied notes found in 70 lines). For the remaining Sections compare every
  restated sentence with the auditor notes of the source, starting from the notes that contain GAP or ERROR.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE in slices, STATUS_ROUTE_B_CLAUDE,
  papers/subrank_complexity.tex main body, partition_rank_hardness.tex, quartic_strength_hardness*.tex,
  slice_strength_all_fields.tex, additivity_small_cases.tex); 26c-42 (remaining Sections of the milestone file listed
  in that row, and 674 onward if the research session resumes); 26c-43 (write-up Sections 10 to 12, leads in the row);
  26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in checklist order (item 5 next).
- 2026-12-11, run 161: rows 26c-5c, 26c-5d (new; two short manuscripts taken out of row 26c-5). (1) papers/additivity_small_cases.tex
  (report on R088 to R091): hand statements no gap found; the 7-variable orbit count behind R089 (quoted from a preprint
  nobody has read; flagged in run 53) is now proved by computation: mass formula, 11 classes, sizes add up to 2^35 - 1;
  pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. The SAT-dependent parts of R088, R089, R091 remain
  unreproduced. (2) papers/slice_strength_all_fields.tex (R092, R093): no GAP, no ERROR; three MINOR in a comment block
  (the mirror formula is 0-based; read 1-based it is wrong).
  Scripts: audits/scripts/audit_additivity_small_cases_orbits.c (flood fill of 2^20 cubics; s_le_1(T) exhaustive
  a-strength <= 1 test; lambda(T)), audit_additivity_small_cases_orbits7.c (rec() counts the stabilizer of any cubic in 7
  variables by backtracking: fast below about 10^8 elements, do NOT call it on degenerate forms),
  audit_additivity_small_cases_split.py (subspaces(n), reduce_mod(T, K, n) in the square-free algebra),
  audit_slice_strength_all_fields.py (polynomial ring over F_p as dicts; in_ideal_f2; gale_le; hs(fam, k)).
  Setup note: 'git checkout main; git reset --hard origin/main' on the shallow clone (no local work); 'git fetch
  --deepen=60' shows that the "forced update" message is an artifact of the shallow clone. Do not 'rm -rf
  audits/scripts/__pycache__': one .pyc there is tracked. The research session made no commit since 10e0184.
  Lesson (71): when a result quotes an orbit count from the literature, the mass formula (stabilizer orders of the known
  representatives against the size of the space) proves completeness with a short program; look for such closed checks
  before recording "depends on an unread citation".
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE in slices from line 233, STATUS_ROUTE_B_CLAUDE,
  papers/subrank_complexity.tex main body, partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42 (remaining
  Sections of the milestone file listed in that row, and 674 onward if the research session resumes); 26c-43 (write-up
  Sections 10 to 12, leads in the row); 26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in
  checklist order (item 5 next).
- 2026-12-11, run 162: row 26c-43 (done), row 26c-43c (new). One long item: WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 10
  to 12 against source Sections 410 to 438 (all read, with the notes of runs 121 to 125). Two OPEN GAPs as stated, both in
  'conjecture implies the cubic case of C1373' sentences: 10.4 (new: null half of C1417 / C1436' / C1437 are null
  statements; planted half only for r3(P) > R + 2 C(k,2); middle regime uncovered, as the author's Remark in 395.4 says)
  and 11.4 (C1441, known from runs 123, 124, not carried). No ERROR in a proved statement. Sixteen annotations and an
  Auditor revision in the write-up; pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_writeup_lowdeg_s10_s12.py (rank_rows(list of bitmask rows), rank_mat; cycle_flat_instance
  and build_F for the CYCLE-FLAT matrix at small m; E1 to E8, under 1 s).
  Setup note: 'git fetch --unshallow origin main; git checkout main; git merge --ff-only origin/main' works; the
  "forced update" message is the shallow clone again. The research session made no commit since 10e0184.
  Lesson (72): a summary file drops the hedges of its sources. For every sentence 'X gives / implies the cubic case of
  C1373', check separately the null half and the planted half, and look for the author's own remark on the regime the
  tools do not reach (here 395.4).
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE in slices from line 233, STATUS_ROUTE_B_CLAUDE,
  papers/subrank_complexity.tex main body, partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42 (remaining
  Sections of the milestone file listed in that row); 26c-43c (write-up Sections 13 to 35); 26c-34 (ChatGPT notes); 29
  (papers/upper_bounds_Qp.tex). Then re-audits in checklist order (item 5 next).
- 2026-12-11, run 163: rows 26c-21c, 26c-21d (new; row 26c-5 resumed). proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 233 to
  402 in two slices (rounds 541 to 560: R095 to R102). No GAP. One false sentence (E1): the hypothesis of the
  constant-sum labelling lemma as summarized in round 542 (3-edge counterexample; papers/partition_rank_hardness.tex has
  the correct hypothesis; no consequence for the gadget when every source variable occurs at least twice); pointers
  appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Four MINOR notes. Three sharpenings recorded as auditor
  notes (statements unchanged): VC(G_phi) = 9n + minUnsat exactly, so R095 holds with 1 + eps/(27 B); sr_F <= str_F
  (R098) and sr_F <= S_{d-1,1} (R099) over every field F itself, by an elementary argument on {0,1}^d (no closure).
  Scripts: audits/scripts/audit_slice_strength_fq_r541_550.py (label(edges, N, M) constant-sum labelling for k = 3;
  gadget(c3, c2, n) builds G_phi; exact_vc by clause-node choice and cycle DP; rank tables of all 2x2x2x2 tensors over
  F_2 for prk and for slices + {12|34}; t4 forms vanishing on a subspace), audit_slice_strength_fq_r551_560.py
  (instance(d, nv, pe) coloured graph to hypergraph; labels on a chosen set of coordinates; t6 for d groups).
  Setup note: 'git checkout main; git pull --rebase origin main' was enough this time (clone reported "50 and 50
  different commits", rebase dropped them). The add_repo tool is not present in this session; the clone and push
  access already exist. The research session made no commit since 10e0184.
  Lesson (73): when a proof passes to the algebraic closure or to a limit only to get a graded subspace, try the
  finite version first: evaluating at the 2^d points sum s_j w^(j), s in {0,1}^d, gives the same conclusion over F_2.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from line 403 (round 561; R103 onward from
  line 449), STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body, partition_rank_hardness.tex (compare its
  labelling lemma for general k: with three or more closed M-vertices in one edge the coefficient of K leaves
  {-1, 0, 1}), quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file listed in that row);
  26c-43c (write-up Sections 13 to 35); 26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in
  checklist order (item 5 next).
- 2026-12-11, run 164: row 26c-21e (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 403 to 497
  (rounds 561 to 572) as one item (95 long lines; the first 46 are notes and conjectures). R103, R106 and the bounds of
  R104: no gap found. Two findings in the Corollary of R104 and in R105: G1 (GAP, repaired): the UG case needs
  n12 = O(VC) and assumed bounded degree, not provided by the quoted source; Nemhauser-Trotter preprocessing gives
  |V| <= 2 VC with the colouring and the gap preserved, so no degree bound is needed. G2 (OPEN GAP as stated): the
  clause 'c < 1.36' for 3-tensors (also in registry rows R104, R105) uses bounded-degree instances that are not
  3-coloured; the paper states only 100/99 and 4/3. Auditor note N6: analytic rank bounds for the order-d tensors
  (exact piece count), giving 1.36 for order d >= d0(c). Two annotations and an Auditor revision in the proof file;
  pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_slice_strength_fq_r561_572.py (instance(d, sizes, pe) and build(d, verts, edges):
  d-coloured graph to the equations m_e, f_w; brute(q, ...) point count for prime q; pieces(...) enumeration of exact
  zero sets with the count formula; mul4 / tr4 for F_4; matching() and the Koenig step for the half-integral LP).
  Setup note: 'git pull --rebase origin main' on the existing clone was enough. The add_repo tool is not present.
  The research session made no commit since 10e0184.
  Lesson (74): for every hardness corollary, check that the source instances satisfy ALL structural hypotheses of the
  reduction at once (here: colouring given AND bounded degree AND the constant); a constant imported from another
  theorem of the same file (1.36 from R102) may come with a different instance class (order d >= D + 1).
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from line 498 (round 573; R107 at line 505;
  check which constants R115 and R131 take from R104), STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body,
  partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file
  listed in that row); 26c-43c (write-up Sections 13 to 35); 26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex).
  Then re-audits in checklist order (item 5 next).
- 2026-12-11, run 164 (second item): row 26c-21f (new). Lines 498 to 538 (rounds 573 to 579). G3 (GAP in one step,
  repaired): the upper-bound recipe of R107 (reused by R109) can give an empty piece when the added coordinate lowers
  |L(c')| from 2 to 1 at another z-vertex; explicit 5-edge instance; repaired by iterating (each treated z-vertex is in
  the cover and is treated once). Statements unchanged. F038, R108, round 579: no gap found. One annotation and a second
  Auditor revision in the proof file; pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_slice_strength_fq_r573_579.py (gen(kind) random members of the matching class / class W;
  in_W(E); analyse(E) and adm(mask, Zs, by) = number of hypersurface conditions of an exact zero set or None; vc(E) for
  hypergraphs; rank_q over Q). Lesson (75): random tests with a canonical optimum (first minimum cover in lexicographic
  order) do not exercise a recipe that starts from an ARBITRARY optimum; build the adversarial optimum by hand.
  Next: unchanged from the first item of this run, with SLICE_STRENGTH_FQ_CLAUDE from line 539 (round 580: R110).
- 2026-12-12, run 165: rows 26c-21g, 26c-21h (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 539 to
  588 (rounds 580 to 583: R110, R111, R112, F039) and lines 589 to 633 (rounds 584 to 588: R113, R114). No gap found in
  R110 to R113 (R110, R111 conditional on quoted theorems). R114 step (iii) is a GAP in the original text (projection to
  {1,2,D} not an antichain), already corrected by the author in round 634 and in the paper; the corrected argument
  (GR_D <= prk <= sr) was rechecked: gap repaired. The target lemma (L) of R113 is false over F_2 by R138 (SAT-based,
  not audited): annotated. Six annotations and an Auditor revision (G1, N1 to N3) in the proof file; one-line pointers
  appended to AUDIT.md and CHANGELOG.md (registry not touched: R114 row already carries the correction).
  Scripts: audits/scripts/audit_slice_strength_fq_r580_583.py (graph_support(colour, edges); power, dsum; sc() exact slice
  covering number by components and branch and bound; max_induced_matching; hstar() exponentiated-gradient lower bound
  for max_P min_i H(P_i)), audit_slice_strength_fq_r584_588.py (minus_S2() = <r> - S2 mod p; restrict(T, A, B, C, p)
  with rows = images of the new basis vectors; hyper_rows() kernel basis of a linear form; min_cover() for any order).
  Setup note: 'git checkout main; git pull --rebase origin main' on the existing clone was enough. The add_repo tool
  is not present. The research session made no commit since 10e0184.
  Lesson (76): before judging an early round, grep the rest of the file and the registry for its result number: the
  author often corrects a proof (R114 in round 634) or refutes a target ((L) by R138) hundreds of lines later without
  annotating the original place; the audit then consists in annotating the old place and rechecking the correction.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from line 634 (round 589: F041, R115; check
  which constants R115 takes from R104 and the "VC >= c_k N" caveat), STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex
  main body, partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone
  file listed in that row); 26c-43c (write-up Sections 13 to 35); 26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex).
  Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 166: row 26c-21i (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 634 to 665
  (rounds 589 to 591: F041, R115, R116, F042, R117). One item only this run (a web lookup of the hardness sources took
  the time of the second). G1 (GAP): the Corollary of R115 (analytic rank hardness for every fixed q >= q_0) rests on
  "VC >= c_k N on the hard instances", for which the text gives no proof (the author's caveat agrees; the registry row
  is conditional and correct; the paper does not state it). Repaired in two forms: (a) gap at linear scale suffices,
  conditional on the sources (Sachdeva-Saket Section 4 looked up through a fetch agent: thresholds are fractions of
  the total weight, instances are weighted; replication argument written out; polynomial integer weights NOT
  verified); (b) unconditional with q >= 2^N as part of the input, |AR_q - VC| <= 1. R115 bound, R116, R117: no gap
  found. M1: NP factor of R116 is > 1 from k = 6. N1: psi >= 2 nu, so nu <= str(f_H) <= VC. N2: cone argument for
  the closedness in R117. Four annotations and an Auditor revision in the proof file; pointers appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_slice_strength_fq_r589_591.py (rand_hyper(k, sizes, m, rng); covers, vc, csing, psi, nu
  by brute force; polynomials over F_p as dicts with padd, pmul, pdiff, peval; f_H(N, E, p)).
  Setup note: 'git fetch origin main; git checkout -B main origin/main' on the existing clone (HEAD was detached).
  The add_repo tool is not present. The research session made no commit since 10e0184. WebSearch and the web-fetch
  agent are available in this environment and can be used to read cited theorems (keep it to one lookup per run).
  Lesson (77): a hardness transfer with an additive error proportional to the instance size does not need
  "optimum >= c * size on all instances": it needs the source theorem in gap form at linear scale. Check the form of
  the source (weighted or not) instead of inventing a regularization.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from line 666 (round 593: F043, Chow rank
  notes, then R118 at line 698, R119 at 717), STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body,
  partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file
  listed in that row); 26c-43c (write-up Sections 13 to 35); 26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex).
  Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 166 (second item; the sentence "one item only" of the first entry is superseded, there was time):
  row 26c-21j (new). Lines 666 to 716 (rounds 593 to 599). No gap found. M1: "(k = 2 is C572)" annotated. Auditor
  data: C594 (Chow = R) exhaustively on 2x2x2 over F_2; C597 exhaustively on [2]^3 with nu = 1 over F_2 through the
  round 599 reformulation. Nothing appended to the shared files.
  Script: audits/scripts/audit_slice_strength_fq_r593_599.py (prod3 and the set P of all products of three linear
  forms over F_2 in 6 variables as bitmasks over 56 cubic monomials; in_span(vecs, targets, p); tens(us);
  q_at_least(parts, E, q, p) = exhaustive test of Q(T_H) >= q by the reformulation; nu(E) for partite edge lists).
  Next: unchanged from the first item of this run, with SLICE_STRENGTH_FQ_CLAUDE from line 717 (round 600: R119
  at line 717, R120 at 734, R121 at 743).
- 2026-12-12, run 167: row 26c-21k (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 717 to 789
  (rounds 600 to 610). One slice this run (two repairs). G1 (round 608): the pinning memberships are not forced
  (cancellation in entry (i, j)); the images of y2, y3 are supported on {i, j} anyway; conclusion unchanged. G2
  (R121 (c), order >= 4): Strassen's tight formula is order 3 only (author withdrew the claim in round 942 without
  annotating round 602); repaired by a direct proof: maximal matching inside the type class of P gives
  nu(H^{(x)n}) >= min_f |T_f| / k, so lim nu(H^{(x)n})^{1/n} = 2^{max_P min_f H(P_f)} for every k. R119, R120,
  R121 (a), (b), F048, round 609, R122: no gap found. Hazan-Safra-Schwartz constants confirmed from the ECCC
  abstract. Three annotations and an Auditor revision in the proof file; pointers appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_slice_strength_fq_r600_610.py (tables(order), reach_unit(order) = all tensors with
  sides 2 over F_2 that restrict to <2>; m_free(supp, free, q); mixed_ok(supp, q) for F048; nu_hyper(E) branch and
  bound for partite hypergraphs with arbitrary vertex names; kron(E, F); nullspace over Q; tight_la, tight_brute).
  Setup note: 'git fetch origin main; git checkout main; git pull --rebase origin main' on the existing clone. The
  add_repo tool is not present. The research session made no commit since 10e0184.
  Lesson (78): when the author withdraws a claim because a quoted theorem has a narrower range (here order 3), try
  a direct proof on the special family before accepting the withdrawal: on T_H the subrank is a matching number
  (R119), and matching numbers of powers have an elementary type-class analysis.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from line 790 (round 611: R123, then R124
  at round 613, R125 at 617), STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body,
  partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file
  listed in that row); 26c-43c (write-up Sections 13 to 35); 26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex).
  Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 167 (second item; 'One slice this run' of the first entry is superseded): row 26c-21l (new). Lines
  790 to 826 (rounds 611 to 617). No gap found. M1: R123 must be read over the algebraic closure (annotated; Q(i)
  example). N1: integer weights from R122 instead of cocharacters. Explicit oblique-not-tight instance for round 614.
  Hand audit only, no script. Nothing appended to the shared files.
  Next: unchanged from the first item of this run, with SLICE_STRENGTH_FQ_CLAUDE from line 827 (round 618: F049,
  then round 619 onward; R126 at round 623, R127 at 624: check them against the round 942 withdrawals and against G2
  of this run, which may restore the order-4 statements).
- 2026-12-12, run 168: row 26c-21m (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 827 to 895
  (rounds 618 to 626). One slice this run (one repair). G1 (R128, order 4): Strassen's lower bound is order 3 only
  (author withdrew the order-4 statement in round 942); repaired: for a tight support Gamma of any order,
  sr(T^n) = tau(Gamma^n) (powers are tight by base-M labels; Sawin-Tao) and lim tau(Gamma^n)^{1/n} = 2^h by a
  type-class cover and the type-class matching of run 167. G2 (R127): same gap, covered by run 167's G2 and by the
  author's round 942 argument (rechecked). M1 (R129): t = n - 1 with isolated vertices breaks the equivalence as
  written (explicit instance); take t <= n - 2. M2: arXiv:2307.11689 (Fitzsimmons, Hemaspaandra) states 'exactly
  three' 3DM without proof. Rounds 618, 620 to 622, R126: no gap found. Five annotations and an Auditor revision in
  the proof file; pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Script: audits/scripts/audit_slice_strength_fq_r618_626.py (tau(E) hitting set by branching; nu(E, k);
  r128(col, E, t) hub hypergraph with private positions; labels(H, priv) constant-sum labels; r129_graph(n, E0, t)).
  Setup note: the clone exists at /home/claude/math-research with detached HEAD: 'git checkout main;
  git pull --rebase origin main'. The add_repo tool is not present. The research session made no commit since
  10e0184 (2026-12-10).
  Lesson (79): every 'Strassen' or 'tight formula' citation at order >= 4 in this file is the same gap; for slice
  rank it closes by Sawin-Tao on powers plus type classes (no subrank needed), for subrank of T_H by run 167's G2.
  Check each hardness reduction at the extreme parameter values (here t = n - 1, empty Y).
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from line 896 (round 627: F052),
  STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body, partition_rank_hardness.tex,
  quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file listed in that row); 26c-43c;
  26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 168 (second item): row 26c-21n (new). Lines 896 to 939 (rounds 627 to 630). No gap found. F052
  (both examples) by hand and by machine over F_2, F_3, F_5; round 628 exception re-verified over F_2. Note N1: 231
  versus 240 cases. Script: audits/scripts/audit_slice_strength_fq_r627_630.py. Nothing appended to the shared
  files, proof file not edited.
  Next: unchanged from the first item of this run, with SLICE_STRENGTH_FQ_CLAUDE from line 940 (round 631 onward).
- 2026-12-12, run 169: rows 26c-21o and 26c-21p (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md
  lines 940 to 1011 (rounds 631 to 637) and 1012 to 1075 (rounds 639 to 644). No gap found in R130 to R136, F055,
  the round 631 lemma, the round 634 correction. E1: round 643 (iv) false (K_{3,3}, prism); corrected formula
  |E| + max over all I of (|I| - e(I) - c(I)), c = all-degree-3 tree components of H - I, proved in the Auditor
  revision. One annotation in round 633 (R097 route), one at 643 (iv). Pointers appended to AUDIT.md and
  CHANGELOG.md (one line each); registry not touched (nothing registered is affected).
  Scripts: audits/scripts/audit_slice_strength_fq_r631_637.py (tau, nu by branching; choose_m_z; stratum_count
  for |Z(F_q)| of R100 graph tensors; gf_tables, expected_bias for extension fields) and
  audits/scripts/audit_slice_strength_fq_r639_644.py (random_tight; nu_ind; restrict; cell_graph; build_gadget for
  the R136 reduction; cycle_dp and gadget_opt: exact optimum by clause choices times a cycle DP; generic_labels:
  tightness by Gaussian elimination over Q).
  Setup note: unchanged (clone at /home/claude/math-research, detached HEAD: 'git checkout -B main origin/main';
  no add_repo tool). The research session made no commit since 10e0184 (2026-12-10). This run took about 15
  minutes for two slices of 70 lines each; three slices per run are feasible when no repair is needed.
  Lesson (80): 'the problem reproduces itself under subdivision' type remarks are cheap to test exhaustively on
  K4, K_{3,3} and the prism; do it. In a double subdivision the set S cap V(H) need not be independent in H.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from line 1076 (round 645: R137; then
  R138 at 648, R139 at 652, R140 at 655), STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body,
  partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file
  listed in that row); 26c-43c; 26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in
  checklist order (item 5 next).
- 2026-12-12, run 170: rows 26c-21q and 26c-21r (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md
  lines 1076 to 1130 (rounds 645 to 650) and 1131 to 1167 (rounds 652 to 655). No gap found in R137, the proved
  star-lemma cases, R138 / F056, R139, R140. M1: 'entries in {-1, 0, 1}' in R138 is false over Z (-3, -2 occur);
  annotated; pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md (the registry row repeats the phrase).
  M2: GR sentence of round 650 is heuristic; annotated. Three annotations and an Auditor revision in the proof file.
  Script: audits/scripts/audit_slice_strength_fq_r645_655.py (Qge(cells, dims, r, p): exact subrank decision by
  enumeration of RREF surjections and a rank-one-point test for equivalence to <r>; star(); cycle_support(colours);
  max_theta / minimax for support-functional entropies; rank_mod).
  Setup note: unchanged (clone at /home/claude/math-research; 'git checkout main; git pull --rebase origin main';
  no add_repo tool). The research session made no commit since 10e0184 (2026-12-10).
  Lesson (81): never run a new script without a time limit: one 10-minute time-out (40^3 was fine, 156^3 kernel
  triples over F_5 in pure Python was not) cost a quarter of the run. Estimate the Gaussian binomials first; use C
  above 10^5 triples. Lesson (82): recompute the entries of every 'explicit tensor with entries in ...' over Z.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from line 1168 (round 656; R141 at 658,
  R142 at 660, R143 at 661, R144 at 663, R145 at 665), STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body,
  partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file
  listed in that row); 26c-43c; 26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in
  checklist order (item 5 next).
- 2026-12-12, run 171: rows 26c-21s and 26c-21t (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md
  lines 1168 to 1207 (rounds 656 to 660) and 1208 to 1265 (rounds 661 to 665). No gap found in R141, R142, R143 (first
  hypothesis), R144, R145, F058, claw addendum. M1: 'equivalently max degree <= 2' in the statement of R143 is false
  (4-cycle support {(0,0,1), (0,1,1), (1,0,0), (1,1,0)}: Q = 1, alpha = 2); annotated. M2, M3: both formulas of round
  664 (F060) false as written (S must be independent in K for m = 2; nu_ind = n + #{m_e = 3} for m in {1, 3});
  annotated, corrected formula proved in the Auditor revision; conclusion of F060 unaffected. Pointers appended to
  AUDIT.md and CHANGELOG.md (one line each); registry not touched (row R143 states the hypotheses correctly).
  Script: audits/scripts/audit_slice_strength_fq_r656_665.py (imports Qge of the run 170 script; graph, centres,
  alpha, nu_ind (box definition), compress, Qexact for supports; brute(n, E, m): exact nu_ind of subdivided cubic
  graphs by enumeration of S and path states; poly_test: R141 (a) for q = 2).
  Setup note: unchanged (clone at /home/claude/math-research; 'git checkout main; git pull --rebase origin main';
  no add_repo tool). The research session made no commit since 10e0184 (2026-12-10). About 25 minutes for two slices.
  Lesson (83): every 'equivalently' between a hypothesis on values and a hypothesis on the cell graph must be tested
  on supports where two cells share two values and where three cells share one value. Lesson (84): formulas
  'max over S' on subdivided graphs: test S = V first.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 666: where
  tightness enters (F061)' (line 1269 after the annotations of this run; then rounds 667 to 672: F062, C669, claw
  lemma), STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body, partition_rank_hardness.tex,
  quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file listed in that row); 26c-43c;
  26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 172: rows 26c-21u and 26c-21v (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md
  rounds 666 to 672 (lines 1269 to 1330) and 674 to 677 (lines 1331 to 1374; numbers after this run's annotations).
  No gap found in the proved parts. M1: F061 (W8) over F3 depends on the coefficients: Q = 3 for an even number of
  -1 (in particular the 0/1 tensor), Q = 2 = nu_ind for an odd number; annotated. M2, M3: round 677 (6) needs
  c_{y2} != 0 (follows from invertibility of D), 677 (8) 'support {i, j}' should be '{j} or {i, j}'; annotated.
  Pointers appended to AUDIT.md and CHANGELOG.md (one line each); registry not touched.
  Scripts: audits/scripts/audit_slice_strength_fq_r666_672.py (tight(): rational nullspace test of tightness;
  is_wagner; mu_solver; tau; certificate() and apply(): kill certificates as matrices; t7: projection certificates)
  and audit_slice_strength_fq_r674_677.py (random_tight; normalise(): turns a Qge witness, which is only EQUIVALENT
  to <r>, into a restriction with diagonal a-slices).
  Setup note: unchanged (the clone starts on a detached HEAD: 'git checkout main; git merge --ff-only origin/main').
  The research session made no commit since 10e0184 (2026-12-10). One 10-minute loss: a test piped through 'tail'
  with a 256-pattern F3 search ran into the tool timeout with no output; run tests one by one with 'python3 -u'
  and 'timeout 100'. audits/scripts/__pycache__ is tracked: 'git checkout -- audits/scripts/__pycache__' before commit.
  Lesson (85): a counterexample 'over F_q' on a support must say for which coefficients; count the sign classes
  (cells minus rank of the value-cell incidence matrix mod 2) and test one representative of each.
  Lesson (86): Qge witnesses are equivalences, not restrictions onto <r>; normalise before testing structure claims.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 678: a pattern
  version of Lemma F fails only through characteristic-2 cancellations' (line 1375; rounds 678 to 681 are short,
  then 682 to 684: R146 2-SAT, R147 bounded deficiency, which are theorems), STATUS_ROUTE_B_CLAUDE,
  papers/subrank_complexity.tex main body, partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42
  (remaining Sections of the milestone file listed in that row); 26c-43c; 26c-34 (ChatGPT notes); 29
  (papers/upper_bounds_Qp.tex). Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 173: rows 26c-21w and 26c-21x (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md
  rounds 678 to 684 (lines 1375 to 1423) and 686 to 690 (lines 1424 to 1470; numbers before this run's
  annotations, which add 3 lines: after the run round 691 starts at line 1471). Slice 1: no gap found (R146, R147,
  index structure, row replacement, hereditary fullness); one MINOR annotated (680). Slice 2: GAP in R148 (687 (c),
  688 (d): a double edge J_p = J_q is treated as a whole component of the index multigraph; false in
  characteristic != 2, example Z = {(0,0,0),(0,1,1),(1,2,2),(1,3,3),(2,0,2),(2,4,4)} with D = [[1,1,0],[1,-1,0],
  [1,0,1]]); REPAIRED by Lemma DE (choice of sigma and covers on a double edge without shared value) and a
  rewritten selection argument, in the Auditor revision of run 173 of the proof file. The theorem R148 stands; over
  F2 the original proof was complete (no double edges of rank-2 groups). Torus degeneration (689, 690): no gap.
  Pointers appended to AUDIT.md, CHANGELOG.md and THEOREM_REGISTRY.md (note on row R148, status not changed).
  Script: audits/scripts/audit_slice_strength_fq_r678_690.py (K_edges, has_pim_K: R146 / R147; normalise() for any
  prime p; analyse(): J_p, group kinds single / rank2 / vanishing / cancellation; is_full_restriction(); t4: Lemma
  DE exhaustively over F3; t5: the counterexample). Run the tests one by one ('python3 -u ... t3').
  Setup note: unchanged (clone at /home/claude/math-research on a detached HEAD: 'git checkout main; git merge
  --ff-only origin/main'; no add_repo tool needed). The research session made no commit since 10e0184 (2026-12-10).
  Two losses of about 2 minutes each: tests piped through 'tail' (no output on timeout, lesson of run 172 ignored)
  and a random generator that loops forever when value degree 2 cannot hold k cells.
  Lesson (87): in a unicyclic 'index multigraph' argument, a cycle (loop, double edge) is never automatically a
  whole component; look for pendant edges and build the smallest example with one.
  Lesson (88): first witnesses of an RREF search are sparse and do not exercise degenerate structure (no double
  edge in 2649 restrictions); structure claims need planted or hand-built restrictions over F3 or larger.
  Lesson (89): a counterexample built with a coefficient -1 is a characteristic != 2 example; say so.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 691: status
  document; the deficiency-k lemma' (line 1471; then 692: R149, whose induction uses R148; 693 to 699),
  STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body, partition_rank_hardness.tex,
  quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file listed in that row); 26c-43c;
  26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 174: rows 26c-21y and 26c-21z (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md
  rounds 691 to 696 and 699 to 703 (after this run's three inline notes round 704 starts at line 1564). Slice 1
  (R149, corollary of 693, cancellation deletion lemma): no gap found. Slice 2: R150, Lemma K', normal form of
  R151: no gap found; ERROR in the last clause of R151 and the first sentence of round 703 (basis changes of
  (B, C) CAN produce a zero A-column; counterexample over F2 with 3 cells; criterion e_p in span(m_jj, m_kk,
  kappa) - span(m_jj, m_kk) for L = E_jk proved in the Auditor revision of the proof file). Pointers appended to
  AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md (note on row R151, status not changed).
  Scripts: audits/scripts/audit_slice_strength_fq_r691_696.py (class R = restriction with a set of live output
  indices; sample_restriction(): random B, C from the null space of the off-diagonal conditions, fast, about 45%
  non-monomial; step(): the R149 step with assertions; S_solutions()), audit_slice_strength_fq_r699_703.py
  (solve_all(), GL(), criterion test). Total run time of all tests about 5 minutes.
  Setup note: unchanged (git checkout main; git pull --rebase origin main). No research commit since 10e0184.
  Lesson (90): an equivalence '(a) iff X has a zero column or P' is easily quoted later as '(a) iff P'; when a
  later sentence says 'hence no zero column', test the forgotten alternative with the smallest instance.
  Lesson (91): sampling restrictions as (random B, null space for C) is much faster than SAT witnesses and gives
  non-monomial restrictions; reuse sample_restriction for the Lemma F rounds that follow.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 704: Lemma F for
  d = 3 by exact Groebner bases (R152)' (line 1564; then 705: R153, 706: R154, 707: R155, 708, 709; no computer
  algebra system here, so R152 can only be checked through the case-split certificates of R154 / R155),
  STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body, partition_rank_hardness.tex,
  quartic_strength_hardness*.tex); 26c-42 (remaining Sections of the milestone file listed in that row); 26c-43c;
  26c-34 (ChatGPT notes); 29 (papers/upper_bounds_Qp.tex). Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 174, third item (time allowed it): row 26c-21aa (new). Rounds 704 to 707 (R152 to R155): no gap
  found; census and field-free propagation certificate for d = 3, 4 reproduced with own code in under one minute
  (audits/scripts/audit_slice_strength_fq_r704_707.py: census(), propagate(Z, d, case), all_cases(), id_cases(),
  actual_case(), t5 = complete d = 4). No pointer in the shared files (no finding).
  Lesson (92): the census by 'pairs of partial matchings on the cells' is cheap in pure Python (d = 4: 35 s with
  canonical forms through precomputed pair tables); reuse census() and propagate() for R160 (d = 5 needs the SAT
  form: check soundness of its extra rules first).
  Next (replaces the 'Next' of the entry above): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 708:
  reading off the matching (F070, C708)' (line 1592; 709: F071 with an explicit integer restriction to verify;
  then onward), then the other files of row 26c-5 as listed above); 26c-42; 26c-43c; 26c-34; 29. Then re-audits
  in checklist order (item 5 next).
- 2026-12-12, run 175: rows 26c-21ab and 26c-21ac (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md
  rounds 708 to 713 (R156 to R159) and 714 to 729 (R160, R161, round 729): no gap found; two MINOR wording
  points annotated inline (F071 has three PIMs; all-pairs hypothesis in round 712); Auditor revision appended with
  the complete Hall argument for R157 (2) / R158 (3). No pointer in the shared files (no GAP, no ERROR).
  Scripts: audits/scripts/audit_slice_strength_fq_r708_713.py (random_support(): random all-pairs linear supports;
  construct(): all-rank-1 full restriction with prescribed types by two linear solves; check_r158(): works for
  restrictions and for 0/1 patterns), audit_slice_strength_fq_r714_729.py (solutions(): complete backtracking
  solver of the reduced C712 system for all-rank-1 cases; t2: matching and orbit counts).
  Setup note: unchanged. *.pyc files under audits/scripts/__pycache__ are tracked: run
  'git checkout -- audits/scripts/__pycache__' before committing. No SAT library (pysat) in this environment.
  Lesson (93): for 'read-off rule' lemmas construct restrictions of the prescribed shape directly (pinned vectors
  random, free vectors by linear algebra) instead of filtering random restrictions; test every valid type vector.
  Lesson (94): a pattern-level statement can be tested without SAT by a 60-line backtracking solver when the
  constraints have scope 4 (d <= 4).
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 731: one rank-2
  group (C714)' (line 1707; 733: C715, 734: F085, 735: R163 (R162 is used in F-entries: find its row), 736 to 745,
  then the proofs of rounds 747 to 756: R164 to R172), then the other files of row 26c-5 as listed in run 174);
  26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 176: row 26c-21ad (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 731 to 748.
  R162, R163: no gap found. R164, R165 (C714, one rank-2 group): gap repaired. Two false auxiliary claims: (1) round
  747, one-path Lemma: 'one-sided: b_zbar can still be left uncovered' (it is always covered); used in the free-cycle
  sub-case of R164; (2) round 748: 'a cycle through e_c contains only p and possibly q' (false with vanishing cells;
  example Z1 with 3 groups). Repairs in the Auditor revision of run 176: corrected Lemma; Lemma C (q lies on every
  cycle through e_c, a free cycle is p, q, forced groups point one way); Lemma D (cross-type cycle is p, q, no
  vanishing cell). Two inline notes. Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md (notes on rows
  R164, R165; statuses not changed).
  Script: audits/scripts/audit_slice_strength_fq_r731_748.py (solutions(Z, dims, d, case, rng, K): complete solver
  with case[g] = ('b',) | ('c',) | ('2', j), identity SDR; cases(d); holds(): rule checker; on_cycle(),
  component_edges(); t1 to t6). d = 5 runs take about 4 minutes for 2500 supports.
  Setup note: unchanged. Supports with a PIM are always tight in random_support samples (1148 of 1148).
  Lesson (95): 'sketch' paragraphs about cycles hide the vanishing-cell case: a vanishing cell with zero c-vector
  has an ARBITRARY b-vector, so support-toggling arguments break there; test 'component == {p, q}' directly.
  Lesson (96): a lemma's last sentence ('so in every case ...') is often the untested one: brute-force the small
  orientation problem (all picks of usable cells in the component) instead of trusting the summary.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 749: toward any
  number of rank-2 groups; the segment lemma (R166)'; 750: C717, R167; 751; 752; 753: R168; 754: R169, R170; 755:
  R171; 756: R172, R173; the solver must be extended to several rank-2 groups (cases with |P| >= 2, SDR no longer
  a single extra index); then the other files of row 26c-5 as listed in run 174); 26c-42; 26c-43c; 26c-34; 29.
  Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 176, second item: row 26c-21ae (new). Rounds 749, 750: R166 no gap found; R167 gap repaired
  (length-2 segments in the crossed order exist: 52 cases; both ends degenerate, proof in the Auditor revision), one
  step of the sketch still unwritten (several rank-2 edges in one component of H_c'). Pointers appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md (note on row R167, status not changed).
  Script: audits/scripts/audit_slice_strength_fq_r749_750.py (cases(d, norel): all case assignments with |P| >= 2,
  with / without owner relations; check(): degenerate cells, shared values, R166 walks, R167 rule; t1, t2). The
  solver of audit_slice_strength_fq_r731_748.py already handles any number of rank-2 groups (identity SDR).
  Lesson (97): when a lemma gives a SET ({g_1, g_2} = {q_p, q_p'}), check every order; the test counter
  'walk_len2' found the missing order at once.
  Observation for the next slices: Z = {(0,0,0), (0,1,1), (1,2,2), (1,3,3), (2,0,1), (2,1,0)} (non-tight, no PIM) has
  reduced solutions with mutual owners 0, 2 on the plane {0, 2}: use it as the negative control for R168 to R172
  (each of these must fail on it or use tightness).
  Next (replaces the 'Next' of the entry above): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 751: owner
  relations inside P'; 752; 753: R168; 754: R169, R170; 755: R171; 756: R172, R173; then 757 onward and the other
  files of row 26c-5 as listed in run 174); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5
  next).
- 2026-12-12, run 177: row 26c-21af (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 751 to 753.
  Lemma S2, F091, R168 Steps 1 to 4 (local statements): no gap found; one vanishing-cell case of q' written out.
  R168: OPEN GAP as a written proof: Steps 2 and 5 exclude only FORCED takings of the values of x; admissible picks
  surrounding x exist (1123 of 61834), a PIM avoiding it always exists in the sample; the orientation
  compatibility is the gap the research session recorded later as F109 / A1 and claims repaired in R204 / R205
  (not audited). Two inline notes in round 753, Auditor revision of run 177 appended. Pointers appended to AUDIT.md,
  CHANGELOG.md, THEOREM_REGISTRY.md (note on row R168, status not changed).
  Script: audits/scripts/audit_slice_strength_fq_r751_753.py (cases(d): all R168 cases (p, p', k, types); check():
  S2, degenerate cells, structural and operational killers, V5, surround counters, greedy control; t1, t2, t3).
  The whole battery runs in under 40 s.
  Setup note: no add_repo tool in this session; the checkout at /home/claude/math-research already had push
  access (detached HEAD: 'git checkout main' first). __pycache__ files: as before.
  Lesson (98): before auditing a 'sketch' round, grep FAILED_APPROACHES.md and the registry for LATER entries
  naming the same result (here F109 names R168): the author may already have located the gap.
  Lesson (99): 'X is safe' in these proofs means 'not forced'; always count the admissible picks that violate
  the claim literally (x_surroundable) to see whether an orientation argument is being skipped.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 754: an isolated
  mutual owner pair is decoupled from the rest (R169)'; 754 cont.: R170; 755: R171; 756: R172, R173 (use the
  non-tight support of run 176 as negative control: these must use tightness); then 757 onward and the other
  files of row 26c-5 as listed in run 174); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5
  next).
- 2026-12-12, run 177, second item: row 26c-21ag (new). Round 754: R169, R170, Corollary: no gap found; one line
  added in an Auditor revision (walks between rank-2 values with non-free interior groups). No pointer in the shared
  files (no GAP, no ERROR). Script: audits/scripts/audit_slice_strength_fq_r754.py (cases(d): P with owner map a
  fixed-point-free permutation of P; local(): PIM of a sub-support; check(): F against PIM(Z_P), restriction, cross
  contacts, crossed four-share; t0: the 35 sharing patterns; t1 N ds K; t2). Whole battery under 30 s.
  Next (replaces the 'Next' of the entry above): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE from the heading 'Round 755: owner
  cycles of length >= 3 (R171); C718 proved'; 756: R172, R173; 757 onward (LEMMA_F_PROOF_CLAUDE.md is a separate
  file: audit it together with R204 / R205 to close the R168 item); then the other files of row 26c-5 as listed in
  run 174); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 178: row 26c-21ah (new; row 26c-5 continued). proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 755, 756.
  Structure lemma, R171, Corollary (C718): no gap found; MINOR: R171 needs linearity (inline note, 6-cell example).
  R172: OPEN GAP as a written proof in this file (it is a sketch): shielding (a) and the j-cell sentence of (c) are
  false as written (A1 configuration, = F109 of the research session); RC5 itself never fails (199727 solutions on
  tight supports). R173: counts 93255, 29 confirmed by formulas; census not reproduced. Two inline notes and an
  Auditor revision of run 178 in the proof file. Pointers appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md
  (note on row R172, status not changed).
  Script: audits/scripts/audit_slice_strength_fq_r755_756.py (rand_case: any number of rank-2 groups, any owner
  map; check(): icell / jcell, owner cycles, shares with owners, shielding counters, RC5 options against F; t0
  structure lemma exhaustively; t1 non-linear example; t3 negative check). Whole battery about 2 minutes.
  Setup note: no add_repo tool; checkout at /home/claude/math-research with push access (git checkout -B main
  origin/main). The two items of this run took about 12 minutes of wall clock ('date -u'): a third short item fits.
  Lesson (100): when a theorem says 'hypothesis H is not used', look for the weaker standing hypothesis that IS
  used (here linearity, implied by tightness) and build the example without it.
  Lesson (101): the single-group pattern space is tiny (2^8): enumerate it completely instead of sampling.
- 2026-12-12, run 178, second item: row 26c-21ai (new). Rounds 757 to 768: 760 reformulation, deletion lemma, R174,
  767: no gap found. ERROR in the 'special cases' sentence of round 761 (pivot / extended pivot): the shears fill
  the positions (m, m') off row and column k; counterexample X = E_00 + E_02 + E_10; corrected iff-criterion with
  proof in the Auditor revision; no registered result affected (F094 only). Inline notes at rounds 759 and 761.
  Pointers appended to AUDIT.md, CHANGELOG.md, FAILED_APPROACHES.md is NOT edited (shared file of the research
  session; the note is in AUDIT.md). Script: audits/scripts/audit_slice_strength_fq_r757_768.py (t1, t2, t3).
  With this item the research text of SLICE_STRENGTH_FQ_CLAUDE.md is audited to its end (round 768).
  Lesson (102): when a diary sentence says 'shears clear row and column k', compute the Schur complement.
  Next (rows still "no", in table order): 26c-5 (SLICE_STRENGTH_FQ_CLAUDE is finished; next files of that row as
  listed in run 174: first LEMMA_F_PROOF_CLAUDE.md (571 lines, slice it; decide with APPENDIX_B_RESTRUCTURE which is
  the current proof; it carries R172, R204, R205, R214 and would close or confirm the open items of rows 26c-21af
  and 26c-21ah), then STATUS_ROUTE_B_CLAUDE, papers/subrank_complexity.tex main body, partition_rank_hardness.tex,
  quartic_strength_hardness*.tex); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 178, addendum (cross-reference, no new audit): the current proof of Lemma F is Appendix B of
  papers/subrank_complexity.tex, already audited in runs 41 to 44 (rows 30a to 30d-2: no gap found). The OPEN GAP
  verdicts of rows 26c-21af (R168) and 26c-21ah (R172) concern the history file only; a note was appended to
  THEOREM_REGISTRY.md and to the audit file. LEMMA_F_PROOF_CLAUDE.md (571 lines) and LEMMA_F_COMPLETE_CLAUDE.md
  (458 lines) are older assemblies of the same proof; LEMMA_F_V2_CLAUDE.md and APPENDIX_B_RESTRUCTURE_CLAUDE.md
  (50 lines each) are plans. Suggested order for row 26c-5: (1) check with 'git log -p' or by reading whether
  Appendix B (now lines 219 to 623 of the tex) changed after run 44 and re-audit only the changed lemmas, with the
  solver of audit_slice_strength_fq_r755_756.py (rand_case covers chains, cycles and killers at d = 4, 5, which the
  tests of runs 41 to 44 lacked: rows 30b, 30d-1 ask for exactly this); (2) LEMMA_F_COMPLETE_CLAUDE.md against
  Appendix B (differences only); (3) the remaining files of row 26c-5.
  Lesson (103): before writing 'claimed repair not audited', grep audits/STATUS.md for the paper appendix that
  carries the same lemma; the history files are not the current proofs.
- 2026-12-12, run 179: rows 26c-5e and 26c-5f (new; row 26c-5 continued). Step (1) of the addendum of run 178:
  Appendix B of papers/subrank_complexity.tex is unchanged since run 44 (needs 'git fetch --unshallow' first: the
  checkout is a shallow clone and 'git log -- file' is misleading before that). Then the main body of the paper:
  Sections 1 to 3 (no gap found; wording MINOR fixed in prop:thr2) and Section 4 (no gap found; misprint fixed;
  remark that Step 4 of thm:mmn is not needed). Nothing appended to the shared files (no GAP, no ERROR).
  Audit file: audits/AUDIT_subrank_complexity_main.md. Scripts: audits/scripts/audit_subrank_paper_sec3.py
  (w1, t1, t2, t3, t4; 25 s), audit_subrank_paper_sec4.py (m1 to m5; 1 s).
  Lesson (104): in a 'product of linear forms' argument, check first whether the product is squarefree: it can
  end the proof earlier and it is a cheap consistency test of the later steps.
  Lesson (105): compare the STATEMENT of a paper proposition with the note it came from word by word; the proof
  can be right while the compressed statement admits a degenerate case (here L = 0).
- 2026-12-12, run 179, third item: row 26c-5g (new). Section 5 and Appendix A of the same paper: no gap found, no
  text changed. Script: audits/scripts/audit_subrank_paper_sec5.py (build(clauses): G(phi), the colouring of
  prop:acyclic, cells; check(): c1 to c5; multisets allowed; exact nu_ind only when every cycle has <= 24 cells).
  The three items of this run took about 15 minutes of wall clock.
  Next (rows still "no", in table order): 26c-5 (papers/subrank_complexity.tex is finished except Appendix C
  (Computations): read it against the scripts it names; then LEMMA_F_COMPLETE_CLAUDE.md against Appendix B
  (differences only), STATUS_ROUTE_B_CLAUDE, partition_rank_hardness.tex, quartic_strength_hardness*.tex);
  26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 180: row 26c-5h (new; row 26c-5 continued). Appendix C of papers/subrank_complexity.tex and the
  Remark after thm:lemmaF: no gap found; three inexact statements of Appendix C corrected in the tex (MINOR, with
  an auditor comment line): the d = 5 driver is r722_chunk.py; the d = 6 census uses MiniSat (r724_sat.py); the
  tightness test of the census (tight_lp) is floating point, not exact. Nothing appended to the shared files (no
  GAP, no ERROR). The census was rebuilt with NO SAT solver (PySAT is not installed): local solutions of one
  group under (Z)(D)(O) with i_p = p, equality at shared values, arc consistency + backtracking.
  Audit file: audits/AUDIT_subrank_complexity_main.md, pass 4. Scripts: audits/scripts/audit_subrank_paper_appC.py
  (orbits, filters, dump, outputs, checksat, sample, census), audit_subrank_paper_appC_search.c (build with
  gcc -O2 -DBRMIN=1; d = 5 complete in about 15 s; d = 6 needs about 65 minutes on 2 cores (measured at the end of the run: 200932 instances in 9.5 minutes, 20
  patterns, none tight): 'dump 6' takes 82 s; sort the dump file, split it, run the pieces in the background from
  the first minute of a run and record the finished pieces in audits/; two runs are needed).
  Only one item this run (the d = 6 search was started three times: first in Python, then with a slow branching
  rule; about 15 minutes lost).
  Lesson (106): when a paper says 'checked by exact linear algebra', open the function that is called; here it
  was numpy null_space at random points.
  Lesson (107): for a long enumeration write the C version first and time 300 instances before launching.
  Lesson (108): a SAT census can be re-done without a SAT solver when the constraints are local to small
  groups: tabulate the local solutions and run arc consistency on the shared variables.
  Next (rows still "no", in table order): finish the d = 6 pattern census of row 26c-5h (two runs, in the
  background of the other items); 26c-5
  (LEMMA_F_COMPLETE_CLAUDE.md against Appendix B (differences only), STATUS_ROUTE_B_CLAUDE,
  partition_rank_hardness.tex, quartic_strength_hardness*.tex); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in
  checklist order (item 5 next).
- 2026-12-12, run 181: rows 26c-5i, 26c-5j (new; row 26c-5 continued) and row 26c-5h completed.
  (1) proofs/LEMMA_F_COMPLETE_CLAUDE.md against Appendix B of papers/subrank_complexity.tex: as a standalone proof
  OPEN GAP (two false sentences: 4.1 last clause, cycle sentences of 4.2 / 4.3, both already marked ERROR for rounds
  747, 748 in the audit of SLICE_STRENGTH_FQ and copied uncorrected; three unproved steps: mixed case of G1,
  siblings of a killer group, assembly 6.2 = G873); all five are resolved in Appendix B. Auditor revision appended;
  notes in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script audits/scripts/audit_lemma_f_complete.py (e1, e2,
  g1, s; 1 s). (2) papers/quartic_strength_hardness.tex: gap repaired (str >= s + k on satisfiable instances; one
  sentence added); everything else rederived from the paper text, no gap. (3) The d = 6 census of the Remark after
  Lemma F ran completely in the background of (1), (2): 1337124 instances, 60 patterns, none tight.
  Web: WebSearch works; the fetch agent returned the abstract of arXiv:1102.2493 (affine spaces of nonsingular
  matrices, dimension <= n(n-1)/2, fields with at least 3 elements); the Galway repository page of Quinlan's
  paper has no abstract.
  Setup note: the checkout starts on a detached HEAD at origin/main with a stale local main: 'git checkout main;
  git merge --ff-only origin/main'. add_repo is not among the tools; push works without it.
  Lesson (109): before calling an error in a consolidated file new, grep the audit of the source rounds for the
  same sentence (here both were already recorded); say 'copied uncorrected' instead.
  Lesson (110): start long enumerations in the first minute and time the first pieces: the estimate of run 180
  (65 minutes) was twice the real cost on a sorted input.
  Lesson (111): a paper that claims 'value t or t + 1' needs the lower bound on YES instances; check it in every
  reduction paper of the archive.
  Next (rows still "no", in table order): 26c-5 (papers/quartic_strength_hardness_full.tex against
  audits/AUDIT_quartic_strength_hardness_tex.md: its Step 3 defines U'_0 'without y, z', check that the y, z terms
  are treated and that the lower bound on YES instances is there; then papers/partition_rank_hardness.tex (79 KB,
  slice it; its Lemma F appendix against Appendix B of subrank_complexity.tex by diff), STATUS_ROUTE_B_CLAUDE
  (proof content only)); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 182: rows 26c-5k, 26c-5l (new; row 26c-5 continued).
  (1) papers/quartic_strength_hardness_full.tex, whole paper: gap repaired (the same missing line as in the short
  version: str >= t on satisfiable instances; plus one sentence in the proof of the forcing theorem for lifts of rank
  below rho). Everything else rederived, no gap: Step 3 does define U'_0 and treats the y, z terms (the question left
  by run 181). Scripts audits/scripts/audit_quartic_full_forward.py (exact forward identity, coefficients, k; 1 s)
  and audit_quartic_full_step4.py (guard table, exact modulo a prime, s = 3; 0.02 s).
  (2) papers/strength_hardness_survey.tex: Sections 2, 3 are verbatim copies (diff) of the full quartic paper and
  of slice_strength_all_fields.tex; the same repair applied; ERROR in a remark of Section 4 (t = Theta(m) is
  Theta(m^3)), annotated; F034 data reproduced (audits/scripts/audit_survey_f034.py, 1 s).
  Notes in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. PDFs in papers/ not rebuilt (as in run 181).
  Lesson (112): when a paper is repaired, grep papers/ for verbatim copies of the repaired paragraph (here the
  survey) and repair them in the same commit.
  Lesson (113): this run needed about 10 minutes of wall time for 313 lines of tex with two scripts; a 300-line
  paper whose notes were already audited leaves room for a second item.
  Next (rows still "no", in table order): 26c-5 (papers/partition_rank_hardness.tex (79 KB, slice it; its Lemma F
  appendix against Appendix B of subrank_complexity.tex by diff; check the lower bound on YES instances, lesson 111),
  STATUS_ROUTE_B_CLAUDE (proof content only)); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order
  (item 5 next).
  (3) (third item of run 182, time allowed it) papers/partition_rank_hardness.tex lines 1 to 111: row 26c-5m, no gap
  found, one MINOR repaired in the proof of the labelling lemma; script audits/scripts/audit_prk_paper_lab.py (2 s).
  Next for this paper: line 112 onward (replaces the 'slice it' part of the Next list above).
- 2026-12-12, run 183: row 26c-5n (new; row 26c-5 continued). papers/partition_rank_hardness.tex Sections 4 to 9
  in three passes (lines 112 to 200, 201 to 262, 263 to 328 of blob 2865321).
  GAP repaired: the UG clause (4/3) of R104 and R105 used n_12 = O(VC) 'for bounded-degree graphs', but the
  UG-hard 3-partite instances have no quoted degree bound; Nemhauser-Trotter added (same repair as G1 of run 164
  in the notes). MINOR, repaired by parentheses: K_4 components in R100; source of the bounded-degree 1.36 in
  R102; a copy cycle of length one breaks the last hypothesis of Lemma 2.1 if its 2-clause sits on adjacent nodes.
  Everything else rederived, no gap. Scripts audits/scripts/audit_prk_paper_sec4.py (15 s),
  audit_prk_paper_sec6.py (1 s), audit_prk_paper_sec7to9.py. Notes in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  The tex compiles (19 pages); PDF in papers/ not rebuilt.
  Lesson (114): a repair made in the notes is not automatically in the paper: for each paper slice, list the
  GAP findings of the earlier runs on the corresponding rounds (grep the audit file of the notes) and check that
  each one is carried.
  Lesson (115): give every new brute-force test its own timeout on the first run (a naive cover search on 49
  cells cost 6 minutes of this run).
  Next (rows still "no", in table order): 26c-5 (papers/partition_rank_hardness.tex from Section 10: R128 to
  R134, then Section 11 with the two deferred paragraphs of Section 7, then the Lemma F appendix by diff against
  Appendix B of subrank_complexity.tex; then STATUS_ROUTE_B_CLAUDE (proof content only)); 26c-42; 26c-43c; 26c-34;
  29. Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 184: rows 26c-5o, 26c-5p (new; row 26c-5 continued). papers/partition_rank_hardness.tex
  Section 10 (R128 to R134) and Section 11 up to Lemma lem:Qsr. No GAP, no ERROR. Four MINOR points repaired by
  parentheses with auditor comment lines: R129 needs t <= n - 2 (M1 of run 168 in the notes, not carried into the
  paper; explicit failing instance n = 2, no edge, t = 1); R130 (1) needs the 3-colouring; 'properly
  edge-coloured' holds only on degree-2 supports; slice case of R135. The case check that R135 leaves unwritten
  is written out in the audit file. R133 (b) = R134 stays a declared sketch (uniform degree bound unwritten).
  Scripts audits/scripts/audit_prk_paper_sec10.py (4 s), audit_prk_paper_sec11a.py (1 s). One line in
  CHANGELOG.md. The tex compiles (19 pages); PDF in papers/ not rebuilt.
  Timing: both items together took about 10 minutes of wall time (date -u at start 19:21, at the last script 19:29).
  Lesson (116): a hitting-set branch and bound on 40 cells of size 3 does not finish in 2 minutes; cap exact
  covers at about 20 cells and use the proved formula beyond (say so in the audit file).
  Next (rows still "no", in table order): 26c-5 (papers/partition_rank_hardness.tex from Proposition R138 to
  Theorem R209, the two deferred paragraphs of Section 7, Sections 12, 13, then the appendix by diff against
  Appendix B of subrank_complexity.tex; then STATUS_ROUTE_B_CLAUDE (proof content only)); 26c-42; 26c-43c; 26c-34;
  29. Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 185: rows 26c-5q, 26c-5r (new; row 26c-5 continued). (1) papers/partition_rank_hardness.tex
  Section 11 second half (R138, R145, R146 / R147, R209), the two deferred paragraphs of Section 7, Sections 12, 13
  and the appendix: no GAP, no ERROR; three MINOR annotations (L* is equivalent to Conjecture (Q) only on the class
  Z of R145; the sentence 'fullness is expected to be polynomial' is settled by Lemma F; the open-problems sentence
  misquotes R150). The paper has no Lemma F appendix (quoted from the companion), so 'appendix by diff' is void;
  the paper is now read completely (passes 1 to 7). Script audits/scripts/audit_prk_paper_sec11b.py (a few seconds).
  The tex compiles (20 pages); PDF in papers/ not rebuilt.
  (2) proofs/STATUS_ROUTE_B_CLAUDE.md header and rounds 770 to 779 (R175 to R178): no GAP, no ERROR; three MINOR
  bracketed notes and an 'Auditor revision' section at the end of the file. New audit file
  audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md; script audits/scripts/audit_routeB_r770_779.py (5 s; reads the pattern
  dumps experiments/s22/r773_dump_0.pkl, r777_dump_4_171_1.pkl, r778_dump_4_171_1.pkl; reusable: search() enumerates
  a pattern system over F_3). No entry in the shared files (MINOR only).
  Timing: both items about 10 minutes of wall time.
  Lesson (117): sympy is not installed; the repository's *_explicit.py scripts are short enough to re-implement
  with fractions, and a d = 4 pattern system (about 20 nonzero coordinates) is exhaustively searchable over F_3 in
  seconds, which tests a hand-made pattern argument much better than re-reading it.
  Lesson (118): the misquotation 'Lemma K for fixed (B, C) iff the group matrices are dependent' (R150 without
  'or A has a zero column') has now been found three times; grep for it in any new route-B text.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from round 780, line 197: R179, round 781,
  R181, R182, R183, then onward in slices of about 200 lines, proof content only); 26c-42; 26c-43c; 26c-34; 29.
  Then re-audits in checklist order (item 5 next).
- 2026-12-12, run 186: rows 26c-5s, 26c-5t (new; row 26c-5 continued). proofs/STATUS_ROUTE_B_CLAUDE.md rounds 780 to
  790 (R179 to R183) and 791 to 806 (R184 to R189).
  GAP repaired (wording): 'over every field' for R181 and R183 is not supported by the code: r783_subst.py flags any
  one-term equation without recording its integer coefficient, r790_split.py discards the integer content of
  factor_list and records no pivot coefficient; R182 is a Groebner verdict over Q. All recorded verdicts are confirmed
  over every field: my own division-free propagator over Z closes seven dumps with coefficients +-1 (and again mod 2,
  mod 3); r789_dump_4_191_1 has a four-line hand proof (written in the proof file and the audit file). Three
  bracketed notes and a second 'Auditor revision' section in the proof file. No consequence for d = 4 (R190 to R192
  supersede the CEGAR). Everything else (R179, R180, R184 to R187, method of R188, R189): no gap found.
  Scripts audits/scripts/audit_routeB_r780_790.py (3 s; --f5 adds 17 s; propagate(name, mod) is reusable on any
  dump) and audit_routeB_r791_806.py (2 s; lhs / rhs test R186 on any tuple of matrices; q3_f2 decides Q >= 3 over
  F_2 for any d = 4 support). Notes in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md.
  Timing: both items about 10 minutes of wall time (date -u 21:21 at start, 21:30 at the last script).
  Lesson (119): for every machine rule that claims 'over every field', read what the code RECORDS: integer contents,
  pivot and closing coefficients, and whether a Groebner basis was computed over Q; then rerun the rule division-free
  over Z and mod 2.
  Lesson (120): for a pattern system, fixing c and the N_p makes the equations linear in b; an exhaustive F_3 search
  is then a fraction of a second per dump and F_5 is feasible after normalising one full c-vector by the torus.
  (3) (third item, time allowed it) rounds 807 to 815: row 26c-5u, no gap found (R193, R194, R195, round 811 argument,
  deletion inequality); one MINOR note (R195 / F100: pairs exist over every field, also F_2). Script
  audits/scripts/audit_routeB_r807_815.py (5 s; Q() computes the subrank of a 3 x 3 x 3 tensor over F_2 exactly).
  Timing: three items in about 12 minutes of wall time.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from round 816 (search for 'Round 816 '):
  R198 to R200 have their own audit files, so read for proof content not covered there (R201 onward), in slices of
  about 200 lines); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- Run 187 (2026-12-12, started 22:21 UTC). One slice, 336 lines of log: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 816 to
  843 (row 26c-5v, audit pass 5). No GAP, no ERROR. The rounds are reports whose proofs (R198 to R206, R136 package,
  Lemma F repairs) are audited in their own files; checked here: logic of F104, of C_k + W_k + R199 + Lemma F (F105),
  'W_k follows from C642', the cover number formula, F106 (reproduced independently over F_2 and F_3, one
  counterexample by hand), F108 (true over every field by hand), the round 822 counts for the one-clause gadget.
  One MINOR bracketed note in FAILED_APPROACHES.md (F106 counts unordered pairs, not multisets). No entry in the
  shared files (no gap, no repair). Script audits/scripts/audit_routeB_r816_829.py (under 1 s; nu_ind() and is_ind()
  are a brute-force reference for induced matchings of small supports; t1(p) enumerates slice-rank-one
  decompositions of <2>).
  (2) rounds 844 to 855 (lines 961 to 1117) read in the same run: pointers only (Lemma F consolidation, K1 with
  R207, R208, R209), every proof audited in its own file (runs 36, 41 to 44, 181, 185); no finding, no test.
  Timing: date -u showed 22:24 after the first read and 22:25 at the second commit (start 22:21 by the trigger).
  Lesson (121): in this log, from round 816 on, a round's 'Done:' line names the file that holds the proof; grep
  audits/ for that file name and for the R numbers before reading the round closely, and spend the slot on the
  F entries and data sentences that no other audit covers.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from round 856 (search for 'Round 856 '));
  26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- Run 188 (2026-12-12, started 23:21 UTC). One slice: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 856 to 892 (row 26c-5w,
  audit pass 6). No GAP, no ERROR. The proofs named in these rounds are audited in their own files; tested here,
  independently of the author's method: Q(<2,2,2>) = 2 over F_2, F_3, F_5, F_7 by the criterion 'A_k B_k not in the
  span of the other eight products' (no use of R186; positive control with <4>); nu_ind(supp <3,3,3>) = 6;
  R213 for n = 4 (= 9, exact backtracking, 0.05 s) and the lower bound 12 for n = 5. NOT reproduced: the upper
  bound 12 for n = 5 (search did not finish in 280 s). No entry in the shared files (no gap, no repair).
  Scripts: audits/scripts/audit_routeB_r856_872_q222.c, audit_routeB_r872_im333.py, audit_r213_im_nnn.c.
  Timing: about 15 minutes were lost on two runs that hit their time limits (p = 7 full, p = 11 sym; n = 5 full).
  Lesson (122): give every exhaustive run a timeout of at most 60 s on the first try and scale up only after
  seeing the growth from the smaller cases; one tool call with several long runs can eat a third of the time box.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 893', line 1399); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- Run 189 (2026-12-13, started 00:21 UTC). Two items. (1) proofs/STATUS_ROUTE_B_CLAUDE.md rounds 893 to 956 (row
  26c-5x, audit pass 7): pointers to proofs that all have audit files, except proofs/LEMMA_K_IDEAS_CLAUDE.md.
  (2) proofs/LEMMA_K_IDEAS_CLAUDE.md (row 26c-5y, new audit file): one false side sentence in idea K-I2 (the full
  minor of a cycle of the slice pencil is not always a binomial: on tight linear supports with two cells per group
  the two matching monomials can coincide, 2 pqr on a 6-cycle, 0 on an 8-cycle); corrected by a bracketed note and an
  'Auditor revision' section; nothing depends on it. F116, F117: no gap found. Short entries appended to AUDIT.md
  and CHANGELOG.md (a repair). Script audits/scripts/audit_lemma_k_ideas.py (10 s; tools: is_tight() decides
  tightness exactly by a rational nullspace, pdet() expands minors of the slice pencil symbolically,
  cycle_support(labels) builds a cycle support from a word of group labels).
  (3) (third item) rounds 957 to 1073 of the same log (row 26c-5z, audit pass 8): pointers and minimal-mode lines;
  no finding; script audits/scripts/audit_routeB_r957_992.py (orbit of <2> in 2 x 2 x 2 over F_3, F_5 by BFS against
  Cayley's hyperdeterminant; nu_cyclic(m)).
  (4) (fourth item) rounds 1074 to 1122 (row 26c-5za, audit pass 9): pointers; no finding; script
  audits/scripts/audit_routeB_r1090_fieldmult.py (witness() tests the restriction criterion for an algebra tensor
  over F_2 with elements as bitmasks; 40 s).
  Timing: date -u showed 00:26 at the first push (items 1 and 2) and 00:29 at the fourth (start 00:21).
  Lesson (123): in a support with several cells per group, the pencil S(Phi) has repeated variables; any claim
  'distinct matchings give distinct monomials' must be checked against group repetition (and against char 2).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1123', line 2333); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- Run 190 (2026-12-13, started 01:21 UTC). Three slices of proofs/STATUS_ROUTE_B_CLAUDE.md, one bracketed
  annotation in a proof file (item 3), nothing in the shared files. (1) Rounds 1123 to 1150 (row 26c-5zb, audit pass 10): no gap found. New
  checks: the protocol of Lemma LW1 simulated (exhaustive n <= 8, random to n = 1000); exact planted-model error of
  Lemma BP1 for five small (m, k, e) against the bound of the proof; the Tseitin-Karp table of round 1147
  recomputed from the definition (identical; WL columns not recomputed); the auditor's own repair of R261 (run 63)
  re-read as a referee. (2) Rounds 1151 to 1164 (row 26c-5zc, audit pass 11): no gap found. SAND, ASM, Theorem BAND,
  SNC (a), CF (3) rederived by hand; Theorem BAND run at n = 6 with genuine Berkowitz circuits and with the minimal,
  maximal and random sandwich functions (12600 bands, 0 failures); SNC breakpoint bound on random skeletons.
  Scripts: audits/scripts/audit_routeB_r1129_r1130_lw1_bp1.py, audit_routeB_r1147_tseitin_karp.py,
  audit_routeB_r1152_r1158_band.py (4 s together).
  (3) Rounds 1165 to 1174 (row 26c-5zd, audit pass 12): no gap found; one MINOR: the Monte Carlo table of Lemma PC
  (proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 33) recomputed exactly at first order
  (audits/scripts/audit_routeB_r1174_pattern_ratios.py): 15 values within 0.022, triangle ratio 1.048 where the
  status line says 'at most 1.04'; one bracketed annotation in that section.
  Lesson (124): for a status log whose named proofs were audited before, the useful second angle is (a) to execute
  the 'for a later pass' items left in the audit files of those proofs and (b) to referee the auditor's own repairs.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1175', line 2541); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- Run 191 (2026-12-13, started 02:21 UTC). One slice of proofs/STATUS_ROUTE_B_CLAUDE.md: rounds 1175 to 1194 (row
  26c-5ze, audit pass 13). The named proofs were audited in runs 69 to 72; this pass re-did the two computations
  those runs had only read (Sections 52, 53 of proofs/MILESTONE_B_FILTERS_CLAUDE.md) and examined Conjecture DC.
  Findings: (a) MINOR: the 'exactly zero' discrepancy of the R275-type test on SPW (round 1193) is the
  codegree-branch term; the author's script drops the degree-gate flips and the raised-codegree flips; total
  n * discrepancy about 14 + 4, constant in m (first order 1/(Delta (1 - w_a) rho)); conclusion unchanged.
  (b) Conjecture DC (round 1194) is false as stated: K_(q-2) joined to a 5-cycle through u, v adjacent to all extras
  but the cycle vertex x2 opposite to u's neighbours, has planted/host ratio (1 - w_a)/w_a + 2q(eps/p)^q and
  N(u) is (q-1)-colourable (hand proof in the Auditor revision of the milestone file; brute force q = 2..6); at
  q = 2 the 4-extra search already has 132 such patterns. The search itself is reproduced exactly. Variant DC'
  (R - v not q-colourable) fits all data, unproved. Bracketed notes in both proof files, Auditor revision sections
  at their ends, entries in AUDIT.md and CHANGELOG.md. OPEN_PROBLEMS.md and JOINT_MILESTONE_B.md not edited.
  Scripts: audits/scripts/audit_routeB_r1194_dense_core.py (modes: none = exhaustive 4 extras, exact; '0 join' =
  family R_q by brute force, with a reusable brute(nv, E, q, wa, eps, p, lab_u) rooted-density evaluator; '5 wheel');
  audits/scripts/audit_routeB_r1193_full_discrepancy.py M T (numpy).
  Lesson (125): when a conjecture says 'the obstruction sits next to the root', test the smallest non-clique critical
  graph (odd cycle joined to a clique) with the root on the cycle; and when a simulation reports exactly 0, list every
  way the event can happen before believing the 0 (here the script's own 'continue' discarded one of them).
  (2) (second item) rounds 1195 to 1204 (row 26c-5zf, audit pass 14): no gap found; the exhaustive circulant search
  of round 1202 reproduced without networkx (285, 34, 12); MINOR: the VTW stress test of round 1203 has the same
  omission as r1193 (raised-codegree flips not counted): n * discrepancy about 3 to 4, constant in m, instead of
  0.52 to 0.72 decreasing; bracketed notes in both proof files, no shared-file entry for this item. Script
  audits/scripts/audit_routeB_r1202_r1203_vtw.py (modes search, stress T; circ(n, S0), omega(adj, mask), stats()).
  Timing: date -u showed 02:33 at the first push and 02:36 at the second (start 02:21).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1205', line 2661; the later
  stress simulations of local tests should be checked for the flip types they omit); 26c-42; 26c-43c; 26c-34; 29.
  Then re-audits in checklist order (item 5 next).
- Run 192 (2026-12-13, started 03:21 UTC). Two slices of proofs/STATUS_ROUTE_B_CLAUDE.md (rows 26c-5zg, 26c-5zh,
  audit passes 15, 16): rounds 1205 to 1214 and 1215 to 1224. All named lemmas were already audited on
  MILESTONE_B_FILTERS_CLAUDE.md (runs 74 to 76); this run re-ran the computations those runs had skipped.
  No GAP, no ERROR. MINOR: (1) Section 64 totals 224 / 64 are truncated by the author's 480 s limit; complete census
  271 / 73 (audits/scripts/audit_r1205_census.py). (2) Section 71 (r1212) omits raised-statistic flips; simulated total
  for the codegree test about 6, constant in m (audits/scripts/audit_r1212_codeg_flips.py). SELF-CORRECTION: the run
  191 notes missed the flip type (C') (planted pair ub inside N(v), not containing v), equal in expectation to (C);
  the VTW totals of round 1203 are about 5 (C_18) and 7 (C_13), not 3 to 4; bracketed corrections added next to the
  run 191 notes. (3) Section 73 reproduced exactly; full clique-constant profiles up to r = k for p = 61, 89, 97, 109
  (audits/scripts/audit_r1214_kr_profile.c): C <= 1.21 for r <= 0.6 k, C > 2 only for r >= k - 2. (4) Sections 82,
  83 replicated (audits/scripts/audit_r1223_r1224_random_cayley.py). No shared-file entries (no GAP / ERROR / repair).
  Lesson (126): a census printed by a script with a wall-clock limit is a prefix; look for an isomorphic family that
  is listed incompletely. And when counting flips of a local test at v, enumerate planted pairs by which statistic
  they change, not by whether they contain v.
  Second commit of run 192 (rows 26c-5zi, 26c-5zj, audit passes 17, 18): rounds 1225 to 1234 and 1235 to 1244.
  No GAP, no ERROR. Proposition DM (round 1229) checked by an exact formula for all connected F on at most 5 vertices
  (audits/scripts/audit_r1229_dm_exact.py; leading constant c_F from cherries and triangles of F). Exhaustive search
  of round 1244 reproduced (audits/scripts/audit_r1244_levels.c, audit_r1244_ratios.py); MINOR: constant of C1243'
  at least 0.6521 (AND of 17 bits); the finite maxima quoted for the ill-posed C1243 are grid artefacts.
  Timing: date -u showed 03:30 at the first push and about 03:36 at the second (start 03:21).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1245', line 2826 before the
  notes of this run; grep the heading); 26c-42; 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 193 (start 04:21 UTC): row 26c-5 continued: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1245 to 1254 (row 26c-5zk,
  audit pass 19). No gap found. Computations of rounds 1245 to 1247 re-run for the first time
  (audits/scripts/audit_r1245_r1247_levels.py): exhaustive C1243'' maxima for M <= 6 reproduced exactly; all thresholds
  up to M = 102400 stay below 1/2 (0.4996); three MINOR annotated in MILESTONE_B_FILTERS_CLAUDE.md Sections 105 to 107;
  the run 79 correction on F177 carried into round 1246.
  Second commit of run 193 (row 26c-5zl, audit pass 20): rounds 1255 to 1264. No gap found beyond the repaired gap of R321;
  carry-over note at round 1261; audits/scripts/audit_r1261_ulr_end_to_end.py (ULR' on 5 points and end to end on 4
  vertices; r1256 table in all 20 cells).
  Third commit of run 193 (row 26c-5zm, audit pass 21): rounds 1265 to 1274. No gap found beyond the repaired gaps of runs
  82, 83; two carry-over notes; auditor Lemma ENC reread and retested (audits/scripts/audit_r1271_enc_independent.py).
  Timing: date -u showed 04:26, 04:28 at the first two pushes (start 04:21).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1275'; grep the heading); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 194 (start 05:21 UTC): row 26c-5 continued: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1275 to 1284 (row 26c-5zn,
  audit pass 22). No gap found beyond the gaps repaired in runs 83, 84. Three bracketed notes in the status file (rounds
  1276, 1281, 1283), one in MILESTONE_B_FILTERS_CLAUDE.md Section 143 (F188: unwritten step, MINOR). New script
  audits/scripts/audit_r1275_r1284_pass22.py (+ _thr6.c): RMI exact (3540 tests, 0 violations), threshold against (**)
  (6 vertices exact; pointwise ratio 8.6e3 to 7.0e4 at n = 1e3 to 1e6), SLS on negation chains, #top Monte Carlo.
  Second commit of run 194 (row 26c-5zo, audit pass 23): rounds 1285 to 1294. No gap found beyond the findings of runs
  85, 86; the OPEN GAP of R347 (c) stands; three carry-over notes; auditor Lemma ACT' reread and retested
  (audits/scripts/audit_r1285_r1294_pass23.py + _act6.c).
  Timing: date -u showed 05:27 at the first push (start 05:21).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1295'; grep the heading); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 195 (start 06:21 UTC): row 26c-5 continued: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1295 to 1304 (row 26c-5zp,
  audit pass 24). No GAP, no ERROR. New angle: the two items left open by row 26c-42y. DEG-EDGE (c) tested end to end for
  the first time (exact, clique and complete bipartite S, order sigma_S^(-(ceil(v_0/2) - 1)) attained) and its 'polylog' made
  explicit (truncated mu_q bound, convergence for sigma_S >= C e L^2 (2 + abs z)); BIN-DIFF tested for all j at M = 6400, 10000:
  the effective constant is largest at j = 1, abs z = sigma / 4 and tends to 8/9. Four bracketed notes (two in each proof file).
  Script audits/scripts/audit_r1295_r1304_pass24.py (modes subc, muq, e2e, bindiff; 'bindiff big' = M = 40000 not finished).
  No shared-file entries (no GAP / ERROR / repair).
  Lesson (127): a first version of mode e2e recomputed huge binomial coefficients and one command hit the 10 minute tool limit;
  cache big binomials (lru_cache) and give every test command its own 'timeout'.
  Second commit of run 195 (row 26c-5zq, audit pass 25): rounds 1305 to 1309 only (five rounds, time box). No gap found beyond
  the findings of run 88; three carry-over notes; Lemma PAR reproduced by an independent route
  (audits/scripts/audit_r1309_par_gray.c, audit_r1309_par_rank.py).
  Timing: date -u showed 06:42 at the first push (start 06:21).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1310'; grep the heading); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 196 (start 07:21 UTC): row 26c-5 continued: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1310 to 1319 (row 26c-5zr,
  audit pass 26) and, inside it, the first audit of Sections 170, 171 of MILESTONE_B_FILTERS_CLAUDE.md (row 26c-42z2), which runs
  88, 89 had skipped as computations. ERROR in two data readings: the G2 value at n = 60, v_0 = 5 (-232.5, '5 se', '37 percent') is an
  outlier (10^6 samples: -46.5 (se 5.7), 7.1 percent; 200 batches of 8000: sd 60.5; author's script with a new seed: -58.0), and the
  signed tail at v_0 = 5 decays with n instead of 'no decay visible'. 'G2 is not a counterexample to C1282' stands. G4 table
  reproduced. Notes: three in the milestone file plus a revision section at its end, six in the status file (three carry-overs from
  run 89). Shared files: one line each in AUDIT.md and CHANGELOG.md. OPEN_PROBLEMS.md (C1298 status line) not edited.
  Scripts: audits/scripts/audit_r1310_r1311_g2_tail.c, audit_r1310_batchstat.py.
  Lesson (128): Monte Carlo rows of signed tails are heavy-tailed; a row with fewer than 10^5 samples and a 'k se' claim should be
  redone in C with 10^6 samples before it is trusted (20 lines of bitset code, minutes of CPU). Sleep at most 100 s per command.
  Second commit of run 196 (row 26c-5zs, audit pass 27): rounds 1320 to 1324, carry-over check against run 90 only (no new
  test): the ERROR of run 90 in the reading of Section 182 had not reached the status line of round 1322; five notes.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1325'; grep the heading); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 197 (start 08:21 UTC): row 26c-5 continued: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1325 to 1344 (row 26c-5zt,
  audit pass 28), carry-over check against runs 90 to 93 plus one new test. Twelve notes in the status file (ERRORs of R368,
  threshold width, LAYERS window had not been carried). NEW: false arithmetic step in the auditor's own Lemma LAYERS' (run 93)
  found on rereading it as a referee and repaired (statement unchanged; bracketed note and revision section in
  proofs/MILESTONE_B_FILTERS_CLAUDE.md). Shared files: one line each in AUDIT.md and CHANGELOG.md.
  Script: audits/scripts/audit_r1325_r1344_pass28_layers.py (9 s).
  Lesson (129): auditor lemmas are AI arguments too: when a carry-over pass meets one, reread its proof line by line and
  compare each 'which is below ...' with the exponents; lgamma(n + 1) - lgamma(n - v + 1) loses all precision for n >= 1e12,
  use sums of log(n - i) on exact integers.
  Second commit of run 197 (row 26c-5zu, audit pass 29): rounds 1345 to 1364, carry-over check against runs 94 to 96;
  fifteen notes; CIDW counterexample of run 94 confirmed by hand and by audits/scripts/audit_r1345_r1364_pass29_cidw.py (4 s).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1365'; grep the heading); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 198 (one commit; row 26c-5zv, audit pass 30): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1365 to 1384 (items 79, 80),
  carry-over check against runs 96 to 99 plus one new test. Seventeen notes in the status file. NEW: ERROR in Lemma RO (R419) (i),
  (iii) (Section 238 of proofs/MILESTONE_B_FILTERS_CLAUDE.md): the constant 1.62 and 'no loss in depth' are properties of the
  author's random signal sets; one signal leaf gives 2.20 (d = 4) to 3.44 (d = 10). No dependent result (C1322 withdrawn, F215).
  Shared files: one line each in AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Script: audits/scripts/audit_r1365_r1384_pass30_tree.py (2 s).
  Setup note: the clone was shallow with a stale local main (looked diverged 50/50); 'git fetch --unshallow' then a fast-forward fixed it.
  Lesson (130): a numerical lemma saying 'in every case' is about the author's sample; when a bound is stated as an overestimate,
  test whether it is attained (here by a single signal coordinate, where the first-order absolute sum equals the weight exactly).
  Second commit of run 198 (row 26c-5zw, audit pass 31): rounds 1385 to 1404, carry-over check against runs 99 to 102;
  sixteen notes; exact advantage of the STARS families (audits/scripts/audit_r1385_r1404_pass31_stars_exact.py, 6 s):
  confirmation of the author's table and of the run 100 estimates, no new gap; no shared file touched.
  Timing note: the two slices took about 10 minutes of clock time together (09:21 to 09:31 UTC); more would have fitted.
  Third commit of run 198 (row 26c-5zx, audit pass 32): rounds 1405 to 1424, carry-over check against runs 102 to 105;
  twenty notes; Lemma FP (R463) (ii), (iii) rederived, table recomputed (audits/scripts/audit_r1405_r1424_pass32_fp_table.py, 2 s):
  no gap found; no shared file touched.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1425'; grep the heading); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 199 (start 10:21 UTC; row 26c-5zy, audit pass 33): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1425 to 1444 (items 85, 86),
  carry-over check against runs 106 to 109 plus one new test. Twenty notes in the status file (ERRORs of R472 shape claim, R475 (iv),
  R480 cut and the literature scope of R485 / R486 had not been carried). NEW: the pricing n^(c sqrt k) of run 105 quoted by R477
  (item (e) of the run 107 note, never rederived) recomputed: figures reproduced, but they lacked the union bound over gates and
  plucking steps; n^2.1, n^4.3, n^8.2, n^15.6 (MINOR, auditor's own figures; one note and a revision section in
  proofs/MILESTONE_B_FILTERS_CLAUDE.md). No shared file touched (no GAP, ERROR or repair of an author statement).
  Script: audits/scripts/audit_r1425_r1444_pass33_pluck_price.py (1 s).
  Setup note: again a shallow clone with stale local main ('ahead 50, behind 50'); 'git fetch --unshallow origin', 'git checkout main',
  'git merge --ff-only origin/main'. Read files only AFTER that (line numbers differ on the stale branch).
  Lesson (131): 'error <= 1/e per step' is not a price: a term that enters as S * max_g P[.] needs the union bound, which
  costs a factor ln(S L^2) in the petal number and about 3 l ln k / ln n in the exponent (visible at 64 bits).
  Second commit of run 199 (row 26c-5zz, audit pass 34): rounds 1445 to 1464, carry-over check against runs 109 to 111;
  twenty notes; Lemma SMALL-Q (R507) verified with exact polynomials on all graphs with at most 5 vertices
  (audits/scripts/audit_r1445_r1464_pass34_smallq.py, 6 s; reusable: f(A) as an exact polynomial in q, GF(2) rank by bitmasks,
  matching number): no gap found; no shared file touched.
  Third commit of run 199 (row 26c-5zza, audit pass 35): rounds 1465 to 1484, carry-over check against runs 111 to 113;
  twenty notes; R508 (ii) (monotone g on 6 vertices) verified by analytic derivative, two MINOR, endpoint formula
  g'(1) = -(2r - d)/(r ln 2) proved (audits/scripts/audit_r1465_r1484_pass35_interp.py, 16 s); no shared file touched.
  Timing note: three slices took about 13 minutes of clock time (10:21 to 10:34 UTC).
  Lesson (132): when the previous slice leaves a reusable evaluator (here f(A,q) from the rank histogram), use it on the
  next section's 'not verified' item; print example rows at the author's own grid AND at the labelled value (0.25 vs 0.27).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '## Round 1485'; grep the heading); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 200 (start 11:21 UTC; row 26c-5zzb, audit pass 36): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1485 to 1504 (items 91, 92),
  carry-over check against runs 113 to 116 plus two new tests. Twenty notes in the status file. NEW (1): F259 (Section 361.3),
  never reproduced, confirmed by a level-1 reduction: F_1^e = (1 - q^2) I_(B_e) - I_A with independence polynomials, and the
  LP optimum is at most max_e F_1^e; values -9.145e-4, -9.645e-4 equal the author's (audits/scripts/audit_r1485_r1504_pass36_f259_j1.py,
  0.2 s). NEW (2): C1376 of 363.4 (ii) tested directly in exact integers for all degree-2 polynomials on <= 7 variables
  (audits/scripts/audit_r1485_r1504_pass36_c1376_direct.c, 47 s; reusable: all linear parts at once by a Walsh-Hadamard transform):
  0 violations, p <= 1/2 necessary. Two notes and a revision section in proofs/MILESTONE_B_FILTERS_CLAUDE.md. No shared file
  touched (no GAP, ERROR or repair of an author statement that was not already recorded by runs 113 to 116).
  Setup note: add_repo was not among the tools of this session; the repository was already cloned at /home/claude/math-research
  with a detached HEAD; 'git fetch origin main', 'git checkout -B main origin/main' gave a clean main with push access.
  Lesson (133): level j = 1 of any rank recursion is an independent-set statement (rank >= 2 iff not independent), so
  'no pivot distribution works' can be checked with independence polynomials on 20 vertices in a fraction of a second;
  and a status line saying 'the chain now rests on C' must be checked against the later F entries (here four such lines).
  Second commit of run 200 (row 26c-5zzc, audit pass 37): rounds 1505 to 1524, carry-over check against runs 116 to 119, 125;
  Sections 368 to 389 reread completely; twenty notes. NEW: Theorem 377.2 (R557, nu <= 2) tested directly in exact integers
  on all cubic forms with <= 6 variables (audits/scripts/audit_r1505_r1524_pass37_nu2_direct.c, 7 s) and Lemma CUBIC-BIAS (R564)
  on all polynomials of degree <= 3 with <= 5 variables and all cubic parts with 6
  (audits/scripts/audit_r1505_r1524_pass37_cubic_bias.c, 20 s; reusable: support rank sigma_h of every cubic, truth tables as
  64-bit masks): 0 violations in both; two notes and a revision section in proofs/MILESTONE_B_FILTERS_CLAUDE.md; no shared file touched.
  Timing note: the session clock ('date -u') showed 11:21 to about 11:35 for both slices; reading whole sections (about
  45 KB per slice) fits easily, so the 850-character shortcut of passes 33 to 35 is not needed.
  Lesson (134): a 'proved, conditional on pending lemmas' statement about ALL forms of low degree (377.2, 385.1) can be
  tested end to end on every form with <= 6 variables in seconds (truth table as one 64-bit word, all linear parts by one
  Walsh-Hadamard transform); do that before trusting a chain of five lemmas.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1525 (topic check)'; grep it); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 201 (start 12:21 UTC; row 26c-5zzd, audit pass 38): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1525 to 1544 (items 95, 96),
  carry-over check against runs 119 to 121, 160, 162. Sections 390 to 409 of the milestone file reread completely (137 KB).
  Twenty notes in the status file. NEW (1): SPARSE-VDC (R574; d = 3 and d = 2) and SPLIT-PIVOT (R586; q_1 = p and p/2) tested on
  ALL polynomials of degree <= 3 with <= 5 variables and all cubic parts with 6 variables
  (audits/scripts/audit_r1525_r1544_pass38_sparse_split.c, about 100 s per mode at N = 6, two modes in parallel on 2 cores;
  reusable: one loop over the 3^N states (direction / in set / out) gives integer counts by (size, rank) for any
  'principal block with directions' functional): 0 violations; SPARSE-VDC is attained with equality at p = 1/2.
  NEW (2): STS rows of the Monte Carlo table 397.6 reproduced (audits/scripts/audit_r1525_r1544_pass38_sts_mc.py, 2000 samples,
  a few seconds; reusable: M_h for the projective STS cubic as h(j xor k)). NEW (3), MINOR: the planted corollary of STS-BIAS
  (394.3) at C(k,2) = N^0.76 is vacuous for N < 2^399 (audits/scripts/audit_r1525_r1544_pass38_sts_planted_threshold.py).
  NEW (4), MINOR: C1418 as printed has no range of k (false at k = n). Five notes and a revision section in
  proofs/MILESTONE_B_FILTERS_CLAUDE.md. No shared file touched (no GAP, ERROR or repair of an author statement that was not
  already recorded by runs 119 to 121 and 162).
  Setup note: add_repo was not among the tools; the clone at /home/claude/math-research is shallow with a stale local main
  (run 163) and a detached HEAD; 'git checkout main; git reset --hard origin/main' after checking with
  'gh api repos/.../compare/<old>...main' that the old main is contained in origin (ahead 83, behind 0). Read STATUS.md only
  AFTER that (the first tail I read was the run 163 version).
  Timing note: session clock 12:21 to about 12:32 for one slice with three new computations.
  Lesson (135): a threshold found as 'first m from which the bound holds' says nothing about smaller m when the bound is
  not monotone (integer parameter r): print the list of earlier m where it holds before writing 'vacuous for every m below'.
  And an asymptotic exponent comparison (N^0.773 against N^0.76) should always be turned into the first N where it is true.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1545 (topic check)'; grep it); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 202 (start 13:21 UTC; row 26c-5zze, audit pass 39): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1545 to 1564 (items 97, 98),
  carry-over check against runs 121 to 124, 162. Sections 410 to 429 of the milestone file reread completely (117 KB).
  Twenty notes in the status file. NEW (1), literature lead: Briet and Castro-Silva, arXiv 2212.13728 (Discrete Analysis 2024),
  Theorem 1.8 (random restriction to I, other variables set to 0, keeps every natural rank of a degree <= d polynomial up to a
  constant factor with probability 1 - eps; no field hypothesis; Schmidt rank natural) appears to give the null half of C1417
  (the 'inheritance core' of rounds 1546 to 1554) qualitatively; read through a web-fetch agent on a truncated HTML copy, so
  NOT verified; the repository never cites this paper. It does not touch the planted half (OPEN GAP stands).
  NEW (2), MINOR: line of round 1556 overstated. NEW (3): table 425.3 reproduced; table 423.2 exact for m <= 5
  (audits/scripts/audit_r1545_r1564_pass39_arank_sts.py, 0.4 s; reusable: arank of a cubic by Gray code, exact nu_ind).
  No shared file touched (no GAP, ERROR or repair of an author statement not already recorded).
  Setup note: as in run 201 (no add_repo tool; 'git checkout -B main origin/main' after confirming the stale local main is an
  old audit commit). WebSearch (deferred tool, load with ToolSearch) and the web-fetch agent WORK in unattended runs: the
  postponed 'citations with web access' items can be done.
  Lesson (136): before treating a recurring open 'core' statement as new, search the literature for it by its plain name
  ('random restrictions of high-rank polynomials'); one search found a published theorem of exactly that shape.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1565 (topic check)'; grep it); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
  Addendum (same run): the author proved the inheritance statement later (C1458, R679, round 1638, audited run 134), so the
  lead closes nothing open; it is a MISSING CITATION and an independent confirmation: R679 is in substance the analytic-rank
  case of Theorem 1.4 / Corollary 1.5 of arXiv 2212.13728. A later pass with web access: read the PDF, compare with
  proofs/C1458_PROOF_CLAUDE.md, append the citation (row 26c-5zze, last column).
- 2026-12-13, run 203 (start 14:21 UTC; row 26c-5zzf, audit pass 40): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1565 to 1584 (items 99, 100),
  carry-over check against runs 124 to 127. Sections 430 to 449 of the milestone file reread completely (115 KB).
  Twenty notes and a revision section in the status file. NEW (1), MINOR: 'every fixed edge density' (rounds 1577, 1584) is
  p in (0, 1/2]; registry and S4_CHAIN are correct. NEW (2): end-to-end exact test of EXP-MOMENT with the dual count
  (audits/scripts/audit_r1565_r1584_pass40_endtoend.py, 16 s; reusable: self-contained CYCLE-FLAT instance builder with exact
  enumeration of both sides). NEW (3): repair of 449.2 (run 127) rechecked, part (a) by hand, part (b) with other cells.
  No shared file touched (no GAP, ERROR or repair of an author statement not already recorded).
  Setup note: as in runs 201, 202 (no add_repo tool; local main stale; 'git checkout main; git pull --rebase origin main'
  worked this time because the stale commits were already on origin). Read STATUS.md only after that.
  Lesson (137): in an exact small-case test of an inequality, print how many instances are non-trivial (right side < 1);
  at m = 2 with q = 2 e^-2 all 60 instances were trivial, which a bare 'no violation' would have hidden.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1585 (topic check)'; grep it); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 204 (start 15:21 UTC; row 26c-5zzg, audit pass 41): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1585 to 1604 (items 101, 102),
  carry-over check against runs 127 to 130. Sections 450 to 469 of the milestone file reread completely (lines 16618 to 17256).
  Twenty notes and a revision section in the status file. NEW (1), MINOR M1: C1460 (round 1586) is sufficient for C1458, not an
  'exact' reformulation. NEW (2), MINOR M2: wording of the open case of C1471 (round 1601). NEW (3): exact tests
  (audits/scripts/audit_r1585_r1604_pass41_selection.py, 10 s; reusable: all subset-sum ranks of a matrix family by Gray-type
  recursion, exact Bernoulli ball measures by center weight, exact a(S) table of a cubic's trilinear form): R643 ball
  inequality to n = 40 with a negative control at p > 1/2; RANK-CODE SELECTION end to end on 60 families; monomial values of
  451.2; corrected 466.3 on 35 forms; degree count of R646.
  Observation: OPEN_PROBLEMS.md contains no auditor annotation at all; rounds 1594 to 1596 and 1601 still print statements
  that runs 129, 130 found false (all superseded later). Shared file, not edited; recorded in the audit file.
  No shared file touched (no GAP, ERROR or repair of an author statement not already recorded).
  Setup note: as in runs 201 to 203 (no add_repo tool; detached HEAD; local main stale: 'git checkout -B main origin/main').
  The first 'git pull' printed STATUS.md of the stale branch: read it only after the checkout.
  Lesson (138): a status line that says 'exact reformulation' should be checked for an inequality hidden after the identity
  (identity + dropped factors = sufficient condition only); one two-line monomial computation separates the two sides.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1605 (topic check)'; grep it); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 204, second unit (row 26c-5zzh, audit pass 42): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1605 to 1624 (items 103, 104),
  carry-over check against runs 131, 133. Sections 470 to 489 of the milestone file reread completely; Sections 472 (R649)
  and 478 (R655) read for the first time by an auditor. Twenty notes and a revision section in the status file; one note
  after 472.3 of the milestone file. NEW (1), MINOR F1: the 'minimum found' 0.620 of table 472.1 is beaten by the symmetric
  form of one cubic monomial (0.6095 = -log2(1 - 21 q^3/32)/log2(64/22) at q = 0.9), found by an independent local search
  (audits/scripts/audit_r1607_pass42_search.py, 1 s per 40 restarts); the N = 5, 6 rows are search artifacts because the
  minimum is non-increasing in N. NEW (2): audits/scripts/audit_r1605_r1624_pass42_c1478.py (2 s; reusable: exact table of
  2^(-a(S)) for any trilinear form given as a list of (i, j, k), C1478 in product form, coloop facts, pencil structure lemma).
  No shared file touched (MINOR only).
  Timing note: both units of this run took well under the 40 minutes (the two slices are 115 KB and 60 KB of milestone text).
  Lesson (139): for a table of 'minimum found by search', first evaluate the obvious closed-form candidates (one monomial,
  its symmetrization, the diagonal) and pad with idle coordinates: a minimum that INCREASES with N is a search artifact.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1625 (topic check)'; grep it); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 205 (start 16:21 UTC; rows 26c-5zzi, 26c-42-r205, 26c-51; audit pass 43): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1625 to 1644
  (items 105, 106), carry-over check against runs 132 to 135, Sections 490 to 509 of the milestone file reread completely.
  FIRST AUDIT of Sections 493, 494, 496 to 498, 501, 502 (the slice-rank 'cubic program' and R677, R678), which every earlier
  run had skipped, and of proofs/AFFINE_EXP_MOMENT_CLAUDE.md (never audited, no audit file existed). No GAP, no ERROR.
  NEW MINOR G1 (data): min chat at N = 4 is at most 0.4456 (cyclic three-term form), not 0.618; G2 (wording, round 1628).
  Remark: R678 holds as exp(-q^3 im/14) without Chernoff. Script audits/scripts/audit_r1625_r1644_pass43_slicerank.py
  (5 s; reusable: all subspaces of F2^n for n <= 4, exact slice rank two ways, nw, iw, im, chat, AFFINE-EXP-MOMENT check).
  Web: one web-fetch agent call for arXiv 2404.19704 and 2303.03485 was refused (permission request unanswered); this
  contradicts lesson 135 for arXiv pages in this run; not retried. No shared file touched (MINOR only).
  Setup note: as in run 204; the clone is shallow, so 'diverged' is an artifact: 'git fetch --deepen=400 origin main' then
  'git merge --ff-only origin/main' works.
  Lesson (140): rows of the checklist that say 'Sections X not audited' inside a long 'no' row get skipped by slice-by-slice
  carry-over passes; when a carry-over slice crosses such sections, audit them in the same pass.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1645 (topic check)'; grep it); 26c-42;
  26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 206 (start 17:21 UTC; rows 26c-5zzj, 26c-42-r206; audit pass 44): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1645 to 1664
  (items 107, 108), carry-over check against runs 135 to 138, Sections 510 to 529 of the milestone file reread completely.
  FIRST AUDIT of 523.3 (R699 (iii)), Section 524 (R700) and the F355 data of 529.1 (lesson 140 applied). No GAP, no ERROR.
  523.3: reduction holds for unsymmetrized pair pieces; the coset step the author left unchecked is automatic; MINOR A1
  (false if 'pair pieces' is read as REAL(S(B, B2)): e(x_0/16)). 524: every number reproduced with exhaustive families by
  audits/scripts/audit_r1645_r1664_pass44_blocks.py (8 s; reusable: Moebius inversion mod 16 -> (D, C, Q, L) coordinates of
  any phase on F2^4, degree test, BFS); MINOR A2 (family (B) is degree <= 4 only at N = 4). F355: author scripts rerun,
  table exact; hand example. MINOR W1 (round 1646 wording), W2 (F355 wording).
  Three notes in the milestone file (after 523, 524, 529), twenty notes and a revision section in the status file.
  No shared file touched (MINOR only). No web access attempted (no citation was the object of this slice).
  Setup note: as in run 205 (no add_repo tool; 'git checkout -B main origin/main' after the first fetch).
  Lesson (141): when an author script tests 'constant in x' at a few base points or samples a family, an exhaustive exact
  rerun through Moebius coefficients is cheaper than the original (8 s against 7 minutes) and removes both caveats.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1665 (topic check)'; grep it); 26c-42
  (532.4, 579, 620, 621, 630, 643 onward; R697 (ii)); 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 207 (start 18:21 UTC; rows 26c-5zzk, 26c-42-r207; audit pass 45): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1665 to 1684
  (items 109, 110), carry-over check against runs 138 to 141, Sections 530 to 551 of the milestone file reread completely.
  FIRST AUDIT of R711 (iii), R713 (iv), R714 at d = 4, 5, R715, R723 (iii), F363 (N = 5, 6) (lesson 140 applied).
  ERROR in a conjecture, NEW: C1497 (good-coordinate step) is FALSE at d = 4: exhaustive run over 2^24 normal forms, 199 forms
  with 3 |Z_t| < |Z| for all t (A = (59, 47, 31, 1): 65 against 21, 21, 19, 21; brute-force recount). The basis-free step
  (hyperplane U, vector u) holds at d = 4. No GAP in a proved statement. R714 confirmed on the whole orbit at d = 5.
  MINOR: R715 '125' is 25; R711 (iii) wording. New data: F4 d = 3 exhaustive OK; F5 d = 3 violated; F8 sampled OK.
  Script audits/scripts/audit_r1665_r1684_pass45_diag.c (48 s; reusable: GL orbit of x o z as unordered bases, |Z| by ranks,
  F_q normal forms for q = 3, 4, 5, 8; './diag B all' lists the counterexamples) and audit_r1665_r1684_pass45_c1497.py.
  Four notes in the milestone file (after 535, 538, 540, 549), twenty notes and a revision section in the status file.
  Shared files: one line each appended to AUDIT.md, CHANGELOG.md, and a note on rows R710, R711 at the end of THEOREM_REGISTRY.md
  (refuted conjecture). OPEN_PROBLEMS.md not edited (not an auditor file): the author should mark C1497 there.
  Setup note: as in run 206; 'git fetch --unshallow origin' then 'git merge --ff-only origin/main' on main works.
  Time note: r1683_sep.py alone costs 4 minutes; do not rerun author scripts without 'timeout'.
  Lesson (142): a 'BEST rule never fails' line on a random sample of a few thousand forms says nothing about a conjecture
  when the exhaustive space (2^24) costs 15 s in C: exhaust first. Failures at rate 1e-5 sit in special orbits.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1685 (topic check)'; grep it); 26c-42
  (532.4 is a sketch, nothing to audit; 579, 620, 621, 630, 643 onward; R697 (ii)); 26c-43c; 26c-34; 29. Then re-audits in
  checklist order (item 5 next).
- 2026-12-13, run 207, second unit (rows 26c-5zzl, 26c-42-r207b; audit pass 46): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1685 to 1704
  (items 111, 112), carry-over check against runs 141 to 143 with a WEAKER scope: author text of Sections 552 to 572 read
  completely, the long auditor notes only in part (verdicts taken from this checklist). First audit of the R733 table:
  MINOR in data (values at D = 2, 3 are not maxima; MAJ3 = 1.5 rho exactly; cubic 39/128 at n = 6). No GAP, no ERROR new.
  Script audits/scripts/audit_r1685_r1704_pass46_adv.py (35 s; reusable: exact planted advantage of any GF(2) polynomial
  in the edges of K_6, K_7 from an integer truth table). One note in the milestone file (after 560), twenty notes and a
  revision section in the status file. No shared file touched (MINOR only).
  Lesson (143): before trusting a 'best found by hill climbing' table, evaluate the two or three explicit candidates the
  same file names later (here MAJ3 from 567.2): a later section often already contradicts an earlier search table.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1705 (topic check)'; grep it); 26c-42
  (579, 620, 621, 630, 643 onward; R697 (ii)); 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 208 (rows 26c-5zzm, 26c-42-r208; audit pass 47): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1705 to 1724
  (items 113, 114) against Sections 573 to 592; carry-over from runs 143 to 146, 157. No GAP, no ERROR new. Carried
  ERROR: the status sentences of rounds 1722 to 1724 repeat the withdrawn lemma R762 (i) (witness 21/8 > 2 at D = 2).
  R752, R753 rederived by hand. NEW auditor lemmas (note after Section 580 of the milestone file): N_1 = d + 1 iff B is
  in the GL_d orbit of the diagonal form (proves 580.3 item 2); N_1 = d never occurs. First audits: symmetric column of
  573.1 and deterministic rows of 576.2 (reproduced; MINOR: law entry at u = 2 is 0.0010, not 0.0005). Scripts
  audits/scripts/audit_r1705_r1724_pass47_blocks.py (5 s), audit_r1705_r1724_pass47_n1.c (62 s; reusable: N_1 and I
  histograms of normal forms, with planted rank-one directions). Twenty notes and a revision section in the status
  file, two notes in the milestone file. No shared file touched (no new GAP or ERROR; lemmas are additions).
  Housekeeping: row 26c-42 still lists Section 579 as open, but it was audited in run 157 (row 26c-42-r157).
  Lesson (144): when a file says 'equality case is data, not proved', try the two-line structural argument first
  (here: a full biorthogonal rank-one set IS a diagonalizing basis); it also gave the gap N_1 != d for free.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1725 (topic check)'; grep it); 26c-42
  (620, 621, 630, 643 onward; R697 (ii)); 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 208, second unit (rows 26c-5zzn, 26c-42-r208b; audit pass 48): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1725
  to 1744 (items 115, 116) against Sections 593 to 612; carry-over from runs 146 to 148. No GAP, no ERROR new. Four
  elementary lemmas rederived by hand (R768 row lemma, R770, R771 (ii), R772 (i)). New test: matching rows of 594.1
  (R766) confirmed with exact arithmetic and a rigorous tail bound; MINOR last digit at D = 32. Script
  audits/scripts/audit_r1725_r1744_pass48_growD.py (10 s; reusable: exact vertex-level expansion of the planted
  difference for any function of a matching count). Twenty notes and a revision section in the status file, one note
  in the milestone file (after 594). No shared file touched.
  Lesson (145): when a table shows 'first order exact to 1e-10', look for an exact symmetry before reading it as
  evidence (here F(m - w) = -F(w) kills every even level at the maximizer).
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1745 (topic check)'; grep it); 26c-42
  (620, 621, 630, 643 onward; R697 (ii)); 26c-43c; 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 209 (start 20:21 UTC; rows 26c-5zzo, 26c-42-r209; audit pass 49): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1745 to 1764
  (items 117, 118) against Sections 613 to 632; carry-over from runs 148 to 150, 156. No GAP, no ERROR new. Rederived by
  hand: R795 (a), (c), R798 (ii) for both beta (answers 649.6 item 3 for R798: no silent use of beta = 0). FIRST AUDIT of
  'trees sharing nodes' (622.1): NEW auditor lemmas (note after Section 622 of the milestone file): selected parts of the
  pendant trees of node-disjoint cycles are disjoint (from R809 (a), R825; 653.4 item 3 calls this 'not attempted');
  level-1 pendant sets of two 3-cycles are disjoint. Unselected nodes at level >= 2: data only. MINOR: 623.1 (c) needs
  'two arcs from C never occur'. Script audits/scripts/audit_r1745_r1764_pass49_share.c (12 s exhaustive d = 4 control,
  20 s per 2 million planted d = 6 forms; reusable: 3-cycles, pendants, cosets, Z_odd, trees by the literal rule of
  619.1, sharing statistics; mode 'two = 1' gives forms without pendants and is not useful for trees).
  Twenty notes and a revision section in the status file, one note in the milestone file. No shared file touched.
  Housekeeping: row 26c-42 still lists 620, 621, 630 as open; they were audited in run 156 (row 26c-42-r156).
  Setup note: as in run 208 (no add_repo tool; 'git checkout -B main origin/main' after the first fetch).
  Lesson (146): planting the structure under study (here a 3-cycle) gives 10^6 instances in seconds where random
  sparse sampling gives 10^4; and a 'not attempted' remark in a referee section is often a five-line minimal
  counterexample argument once the neighbour lemma is at hand.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1765 (topic check)'; grep it); 26c-42
  (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c; 26c-34; 29. Then re-audits in
  checklist order (item 5 next).
- 2026-12-13, run 209, second unit (rows 26c-5zzp, 26c-42-r209b; audit pass 50): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1765
  to 1784 (items 119, 120) against Sections 633 to 652; carry-over from runs 150 to 153 with a WEAKER scope (no proof
  rederived; run 153 revision not reread). No GAP, no ERROR new. Carried: K1 (R806), Q1 and P1 (R820), F392.
  NEW test (follow-up of row 26c-42-r152): tree induction of R818 to R821 at k = 2, 3 with beta free, planted d = 7
  chain, 4 million forms, 756,121 trees of depth 3, 0 failures; negative control fails as it should. Script
  audits/scripts/audit_r1765_r1784_pass50_depth3.c (7 s per million forms; reusable: 128-point masks, literal Z(k), L(k),
  T(k), F(k), (I_k), (N_k), P1 for every 3-cycle of a form). Twenty notes and a revision section in the status file, one
  note in the milestone file (before Section 650). No shared file touched.
  Lesson (147): a follow-up written in the last column of a checklist row ('a tree of depth 3 with beta free') is the
  cheapest source of a new angle; read that column for the sections of the slice before choosing the test.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1785 (topic check)'; grep it); 26c-42
  (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c; 26c-34; 29. Then re-audits in
  checklist order (item 5 next).
- 2026-12-13, run 210 (start 21:21 UTC; rows 26c-5zzq, 26c-42-r210; audit pass 51): proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1785
  to 1804 (items 121, 122) against Sections 653 to 672; carry-over from runs 153, 154, 155, 157 (weaker scope for rounds
  1785 to 1797: not reread). No new GAP. ERROR in a remark (E51, harmless): 670.3 item 2 ('supp v inside S when s = 0')
  is false at d = 5 (6321 of 15,193; witness 15 13 24 17 0 0 7 4 4 12). NEW test: 6 million RANDOM d = 5 forms at t = 3
  (not the author's hill-climbing seeds): 115 F396-type forms (all s = 0, abs(P) = 4 or 5), so F396 is not a single
  exception; C1547 holds on 173,763 corank-1, 14,928 corank-2, 5753 corank-3 forms; only corank 1 ever needs corank + 1.
  Auditor lemma: without single repair only mixed pairs can repair. Scripts audits/scripts/audit_r1785_r1804_pass51_d5.c
  (10 s per million forms; reusable: random d = 5 normal forms with a density parameter, kernels, pushforwards, repair
  search up to triples) and audit_r1785_r1804_pass51_check.py (one form, independent). Twenty notes and a revision section
  in the status file, one note in the milestone file (before Section 673). Shared file: one short entry in AUDIT.md (E51).
  One unit only in this run (time box).
  Setup note: as in runs 208, 209 (no add_repo tool; 'git checkout -B main origin/main' after the first fetch).
  Lesson (148): hill-climbed samples hide the frequency of an exceptional shape; a plain random sample with a density
  knob (sparser coefficients give larger R_3) found 115 further exceptions in a minute and falsified a 'structural fact'
  that was exact at d = 4.
  Next (rows still "no", in table order): 26c-5 (STATUS_ROUTE_B_CLAUDE from '- Round 1805 (topic check)'; grep it); 26c-42
  (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c; 26c-34; 29. Then re-audits in
  checklist order (item 5 next).
- 2026-12-13, run 210, second unit (rows 26c-5zzr, 26c-43c-r210): (a) proofs/STATUS_ROUTE_B_CLAUDE.md round 1805, the last
  round of the file: carry-over from run 155, one note; the status-file part of row 26c-5 is complete up to the present end
  of the file. (b) proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 34, 35 (first audit of these sections as a file):
  no gap found; four annotations and a revision section; MINOR: 'R_2 meets span(C) only in C' must include 0; 'exactly
  corank modifications' (35.3, 35.5) is sample-specific. Answers the question of row 26c-42-r154 (the write-up does not
  use the kernel of the restricted form). NEW test audits/scripts/audit_writeup34_35_pass1_t2.c (about 10 s per million
  forms at d = 5, 50 s at d = 6; reusable: random or planted-cycle normal forms at d <= 6, arc graph, components,
  corank, predecessor rule, z_C): 34.1 (i), (ii), (iv), 35.1, 35.2 hold in 8.4 million random and 2.28 million planted
  forms (cycles of length 3 to 6); bound of 35.2 attained. No shared file touched in this unit.
  Lesson (149): R806 (i), (ii) dictate what a form with an independent L-cycle looks like on the cycle, so a planted
  family is three lines of code (B(e_i,e_(i+1)) = e_i, zero on non-neighbours, span(e_i,e_(i-1)) towards the rest).
  Next (rows still "no", in table order): 26c-5 (no status rounds left unless new ones appear after 1805; the other
  files named in the row); 26c-42 (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c
  (Sections 13 to 33, start at 33 and go backwards, the sources of 30 to 33 were re-read in runs 209, 210); 26c-34; 29.
  Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 211 (start 22:21 UTC; row 26c-43c-r211; write-up audit pass 5): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Sections 32, 33. No GAP, no ERROR; three MINOR, six annotations and a revision section in the write-up. NEW test
  audits/scripts/audit_writeup33_pass1_tree.c (reusable: d <= 8; random or planted-cycle normal forms; all directed
  cycles of length 3 to 8; pendants, selection, levels T(k), Z(k), L(k) exactly as in 33.2; row checks; -DNEG negative
  control; 1 to 5 s per 100,000 forms): Theorem 33.3 holds on 1,725,126 cycles, with depth 2 and 3 on 4-cycles, depth 2
  on 5-cycles and depth 4 on 3-cycles (all new). audits/scripts/audit_writeup32_pass1_dsum.py: R810 on 14,900 direct
  sums (python, d up to 10). No shared file touched.
  Setup note: as in runs 208 to 210 (no add_repo tool; the clone is present, 'git checkout main; git reset --hard
  origin/main' after the first pull; the 'forced update' message of the first fetch is an effect of the shallow clone).
  Lesson (150): implementing a theorem from the SUMMARY text alone (not from the registry row) tests the summary: the
  first run fails wherever the summary is ambiguous (here: which of two pendants the walk step starts from), and each
  such failure is either a wording note or an error. The planted family of lesson 149 with products of the free basis
  vectors drawn from {0, f_a, f_b} gives deep trees at a rate of a few percent.
  Next (rows still "no", in table order): 26c-5 (no status rounds left unless new ones appear after 1805; the other
  files named in the row); 26c-42 (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c
  (Sections 13 to 31, start at 31 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 211, second unit (row 26c-43c-r211b; write-up audit pass 6): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 31. No GAP, no ERROR; four annotations and a revision section. Checks X (31.3) and Y (31.4, 33.4 (5)) added to
  audits/scripts/audit_writeup33_pass1_tree.c; audits/scripts/audit_writeup31_pass1.py (R803, c2 formula). No shared
  file touched.
  Next (rows still "no", in table order): 26c-5 (no status rounds left unless new ones appear after 1805; the other
  files named in the row); 26c-42 (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c
  (Sections 13 to 30, start at 30 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 211, third unit (row 26c-43c-r211c; write-up audit pass 7; three short units fitted in the time box, end
  about 22:45 UTC): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 30. No GAP, no ERROR; three annotations and a revision
  section. audits/scripts/audit_writeup30_pass1.py (pairing lemma, star ratios); mode 2 (exhaustive d = 4, 25 s) added to
  audits/scripts/audit_writeup33_pass1_tree.c. No shared file touched.
  Lesson (151): when a write-up section summarises rounds audited earlier, grep the audit file of the SOURCE for the
  remark labels of those runs (E3, Y2, K1, P1, ...) and check each against the summary; two of them were not carried here.
  Next (rows still "no", in table order): 26c-5 (no status rounds left unless new ones appear after 1805; the other
  files named in the row); 26c-42 (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c
  (Sections 13 to 29, start at 29 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 212 (start 23:21 UTC; row 26c-43c-r212; write-up audit pass 8): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Sections 28, 29. No GAP; no new ERROR; four carried ERRORs in summary sentences (B3 of run 146, D3, D4 of run 147, E3 of
  run 148) that the write-up had not carried: five annotations and a revision section. NEW tests
  audits/scripts/audit_writeup28_29_pass1_wit.c (reusable: exhaustive d = 3, 4, any t; girth, minimal number of modified
  witnesses, target statistics; 30 s at t = 2, 95 s at t = 3) and audits/scripts/audit_writeup28_29_pass1_span.py (degree
  lemma, span = 1 + L + Q, capacity, image-intersection, C_L and direct sums, triangle second order; 10 s). Shared file: one
  short pointer in AUDIT.md.
  Setup note: as in runs 208 to 211 (no add_repo tool; the clone is shallow and its local main is stale: 'git fetch
  --deepen=3000 origin main; git checkout main; git merge --ff-only origin/main' worked without a reset).
  Lesson (152): the write-up sections of rounds before about 1745 were written BEFORE the audit runs on their sources, so
  they repeat the uncorrected data conclusions; for each section list the auditor notes of the source rows first (grep
  '^[A-Z][0-9] (' in the milestone file near the section numbers) and check each sentence against that list.
  Next (rows still "no", in table order): 26c-5 (no status rounds left unless new ones appear after 1805; the other
  files named in the row); 26c-42 (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c
  (Sections 13 to 27, start at 27 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-13, run 212, second unit (row 26c-43c-r212b; write-up audit pass 9): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 27. No GAP; no new ERROR (27.3 is the withdrawn statement F385); three annotations and a revision section.
  NEW tests audits/scripts/audit_writeup27_pass1_levels.c (reusable: exhaustive signed level sums W_1, W_2 over all
  functions of F2-degree <= D on m <= 6 variables, Gray code) and audits/scripts/audit_writeup27_pass1_dom.py. No shared
  file touched in this unit.
  Note on time: 'date -u' inside the container advanced by only about 8 minutes during the whole run although the
  programs alone used more than 3 minutes of CPU; do not use it to decide whether a further unit fits. The run was
  stopped after two units (three sections).
  Next (rows still "no", in table order): 26c-5 (no status rounds left unless new ones appear after 1805; the other
  files named in the row); 26c-42 (643 onward only where the rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c
  (Sections 13 to 26, start at 26 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 213 (start 00:21 UTC; row 26c-43c-r213; write-up audit pass 10): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Sections 25 and 26 (one unit; the N = 8 enumeration and a web check of the citation used the rest of the time
  box). No GAP. ERROR as written in 25.2 (dropped hypothesis 'D a power of 2'; counterexample D = 3, m = 6, degree
  6; no consequence), two carried ERRORs in summary sentences of 25.3, 25.4 (already corrected by the author in
  26.1), seven bracketed notes and an 'Auditor revision' section. Auditor lemma L_(1,2) <= 21/8 for quadratics:
  exhaustive at N = 7 (2^28 quadratics, brute-force transform) and N = 8 (2^28 alternating matrices, coset count).
  New one-line lemma: L_(1,1) <= 3/2 for every F2-quadratic. 26.3 closed forms (matching, star, clique, K_(2,3))
  and the vertex Moebius identity tested exactly at n = 6. Citation: arXiv 2107.10797 Section 1.2 read on the web
  (quotes CHLT 4d verbatim; Conjecture 6 = CHLT conjecture as numbered there, Conjecture 7 = generalization by
  Blasiok et al.); the CHLT PDF itself was not reachable. Pointers appended to AUDIT.md and CHANGELOG.md.
  Scripts: audits/scripts/audit_writeup25_26_pass1_quad.c, audit_writeup25_26_pass1_misc.py.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 24,
  start at 24 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 214 (start 01:21 UTC; row 26c-43c-r214; write-up audit pass 11): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 24 (one unit). No GAP, no ERROR; three MINOR (out-of-date audit column, one wording, p = 1/2 unstated),
  four bracketed notes and an 'Auditor revision' section. First audit of R730 (run 141 had given no verdict): DIAG
  and BLOCK restricted-bias exponents reproduced by exact enumeration and by closed forms (block form = determinant
  over F2), both recursion tables reproduced; auditor lemma c_BLOCK <= q^D, so the loss q^D is necessary, its
  sufficiency is not proved. R728 (i) base: formula and bound confirmed for all edge sets at n = 5, 6. R731 and
  R732 reproduced by new code. No shared file touched (no GAP, ERROR or repair).
  Script (reusable): audits/scripts/audit_writeup24_pass1.py (Moebius / Walsh transforms on the edge cube, planted
  distribution, restricted bias of a D-linear form given by monomials; pure standard library, 4 s).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 23,
  start at 23 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 214, second unit (row 26c-43c-r214b; write-up audit pass 12): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 23. No GAP; no new ERROR; one carried ERROR annotated (23.1 presents the greedy-basis statement C1502 as
  holding in all data and 23.4 (b) builds a route on it; C1502 was refuted by run 140); four bracketed notes and a
  revision section. New test audits/scripts/audit_writeup23_pass1.py (reusable: normal forms M_x z = x o z + A(x, z),
  rank spectra, dominance, rank-one fibres; set partitions). Pointers appended to AUDIT.md and CHANGELOG.md
  (carried ERROR). Run stopped after two units.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 22,
  start at 22 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 215 (start 02:21 UTC; row 26c-43c-r215; write-up audit pass 13): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 22 (one unit; the rederivation and two new tests used the time box). No GAP; no new ERROR; one carried
  ERROR annotated (22.2, 22.5 and the table name the classical statement C1495 as the open remaining part; it was
  refuted by the author's F362 in round 1679 and replaced by C1495b); three MINOR; five bracketed notes and a
  revision section. The normal-form reduction of the diagonal lemma (R710 (ii)) was rederived from scratch in three
  steps and each step tested. New: arank(Phi T) <= 2.4094 arank(T) is unconditional for N <= 4 (all 32768
  realizable forms checked), and the constant cannot go below 2.1544 (T = l^4). Pointers appended to AUDIT.md and
  CHANGELOG.md (carried ERROR).
  Scripts (reusable): audits/scripts/audit_writeup22_pass1_halving.c (bias of a symmetric 4-linear form and of its
  halving, per-y diagonal lemma; realizable forms = entries depending only on the support of the index tuple),
  audit_writeup22_pass1_reduction.py.
  Setup note: as in runs 208 to 214 (no add_repo tool; 'git checkout main; git merge --ff-only origin/main' was
  enough this time).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 21,
  start at 21 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 215, second unit (row 26c-43c-r215b; write-up audit pass 14): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 21. No GAP; no new ERROR; one carried ERROR annotated (21.5: F354 presented as a refutation of the
  coordinate statement; withdrawn after run 138); two MINOR; four bracketed notes and a revision section. New test
  audits/scripts/audit_writeup21_pass1.py (realization conditions as a linear system). Pointers appended to AUDIT.md
  and CHANGELOG.md (carried ERROR). Run stopped after two units.
  Lesson (153): corrections that the author accepted in a LATER write-up section (here 22.1 for F354, 23.2 for
  C1495) are usually not carried back to the earlier section; when auditing section k, grep sections k + 1, k + 2
  for 'withdrawn', 'false', 'replaced' first.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 20,
  start at 20 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 216 (start 03:21 UTC; row 26c-43c-r216; write-up audit pass 15): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 20 (one unit). No GAP; no ERROR; three MINOR (constants of LINEAR-MOD; wording in 20.4); the status line
  and 20.6 are out of date (R691 to R694 audited in run 136; C1490 (b) taken from Tao-Ziegler Theorem 1.20 after
  run 140) and were annotated; four bracketed notes and a revision section. All proved statements of the section
  were rederived and tested with new code. Shared files not touched (no GAP, ERROR or repair).
  Open citation doubt (unverified): abstract of arXiv 1212.3849, p >= 2 or p > 2; the web fetch was refused
  (permission prompt unanswered in an unattended run), so do not spend time on web fetches in these runs.
  Script (reusable): audits/scripts/audit_writeup20_pass1.py (exact bias of a k-linear form on a box; exact
  characters and laws of a linear form mod M under the planted model; bias of T_Q from L_h).
  Setup note: as in runs 208 to 215 (no add_repo tool; git checkout -B main origin/main).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 19,
  start at 19 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 216, second unit (row 26c-43c-r216b; write-up audit pass 16): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 19. No GAP; no ERROR; two MINOR; out-of-date audit column and one item of 19.5 annotated; three bracketed
  notes and a revision section. New test audits/scripts/audit_writeup19_pass1.py (bias(T; S^3) for all S of a
  cubic on edge coordinates; planted chain per K). Shared files not touched. Run stopped after two units.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 18,
  start at 18 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 217 (start 04:21 UTC; row 26c-43c-r217; write-up audit pass 17): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Sections 18 and 17 (two short sections, one commit). No GAP; no new ERROR; two carried ERRORs annotated (18.2:
  'quasi-polynomially small in s' and 'c_s', corrected by run 133 R11 in SGEN but not in the write-up; 18.3:
  'constant about 0.6 to 0.7' is a sample minimum, run 205 G1); five subsections out of date; eight bracketed notes
  and a revision section. All proved statements of 17.3 and 18.3 rederived and tested with new code. New: the
  GNRP recursion with the largest admissible c_j has log2(1/x_1) >= s^2 log2 s from s = 16 (log-domain iteration
  to s = 24), so exp(-Theta(s^2 log s)) is the truth of the recursion, not an artifact of the closed bound.
  Pointers appended to AUDIT.md and CHANGELOG.md (carried ERRORs).
  Script (reusable): audits/scripts/audit_writeup17_18_pass1.py (exact bias of a trilinear form on a restriction,
  pencil average, pi(A) tables for bilinear families, exact slice rank for N <= 4 via subspace enumeration, chat,
  greedy disjoint monomials, log-domain GNRP recursion).
  Setup note: as in runs 208 to 216 (no add_repo tool; git checkout -B main origin/main).
  Lesson (154): when a write-up section summarizes a source document, read the 'Auditor revision' sections of the
  SOURCE first (here SGEN R9 to R11): corrections made there are usually not carried into the write-up.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 16,
  start at 16 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 217, second unit (row 26c-43c-r217b; write-up audit pass 18): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 16. No GAP; no ERROR; five bracketed notes and a revision section; 16.4 ('every s' had an open gap for
  s >= 7 at that state) and 16.6 out of date, annotated. New test audits/scripts/audit_writeup16_pass1.py (105 s;
  reusable: finite-difference coefficient of an s-clique parity on s parts against the determinant formula, F2
  determinant, R653 recursion). Shared files not touched. Run stopped after two units (three sections).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 to 15,
  start at 15 and go backwards); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 218 (start 05:21 UTC; row 26c-43c-r218; write-up audit pass 19): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 15. No GAP; no ERROR; three MINOR (15.2: five steps called 'four nested processes'; wording 'typical types
  fail'; the range p > 0.08 is not forced by the 31 types: Section 10 item 3 of the S6 document needs only
  1.1/31 < beta_gamma < p, so the argument as written covers p > 0.036, checked at the level of the threshold
  arithmetic only); 15.5 out of date; seven bracketed notes and a revision section. Shared files not touched (no
  GAP, ERROR or repair).
  Script (reusable): audits/scripts/audit_writeup15_pass1.py (F2 determinant on bitmask rows; exact bias table
  B(S) of a trilinear form over all coordinate restrictions, f_T(q) in exact rationals; clique parity conditioned on
  a planted set and on the edges inside the parts, as a set of cross-edge monomials; Moebius transform; 1.2 s).
  Setup note: as in runs 208 to 217 (no add_repo tool; git checkout -B main origin/main).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Sections 13 and 14,
  start at 14); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 218, second unit (row 26c-43c-r218b; write-up audit pass 20): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 14. No GAP; no new ERROR; one MINOR (14.2: planted range of the S4 document is |K| <= n/8); six bracketed
  notes and a revision section; 14.5 out of date (it carries the open gap of run 127 on 'C1458 settles the cubic
  case'). New test audits/scripts/audit_writeup14_pass1.py (0.4 s; reusable: exact 2^(-arank) of a cubic polynomial
  restricted to a variable set, biased-pair expectation of R628, finite-difference coefficient of the 6-clique
  parity against the 7 x 7 determinant formula). Shared files not touched. Run stopped after two units.
  Lesson (155): two conventions of analytic rank coexist in the cubic sections (cubic polynomial through its
  symmetric form; trilinear form with three slots on one index set); monomial constants differ (21/32 against
  1/4), so check which one a quoted constant belongs to.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-43c (Section 13 only,
  then the row can be closed); 26c-34; 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 219 (start 06:21 UTC; row 26c-43c-r219; write-up audit pass 21): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md
  Section 13, the last section without a pass. No GAP; no new ERROR; one MINOR (13.3: q = 2p and the convention of
  arank_S not stated); carried correction (13.1: the echelon step of R619 was repaired in run 126); 13.4 out of
  date; four bracketed notes and a revision section. The open gap of run 127 in 13.3 stands for that route and is
  superseded by R683 (conditional). Row 26c-43c closed. Shared files not touched.
  Script (reusable): audits/scripts/audit_writeup13_pass1.py (exact 2^(-arank_S) of a cubic for every S; exact
  p-biased and planted bias; BILINEAR-LIGHT column bound; MASKED-RANDOM-RANK (i); AFFINE-EXP-MOMENT; 0.4 s).
  Setup note: as in runs 208 to 218 (no add_repo tool; the clone is already there; git checkout main and fast-forward).
- 2026-12-14, run 219, second unit (row 26c-34c): proofs/CLIQUE_NESTED_CUTS_CHATGPT.md, whole file. No GAP; no ERROR;
  three MINOR in Section 3; Sections 1, 2 rederived and tested (audits/scripts/audit_nested_cuts_pass1.py, 0.2 s,
  reusable: random circuits with t NOT gates, monotone skeleton, lex-threshold recursion; nested decompositions of all
  functions of 3 variables). Auditor revision appended to the proof file. Shared files not touched.
  Setup note: WebSearch and the web-fetch agent WORKED in this run (arXiv abs and pdf pages opened); use them for the
  'source not opened' items (rows 26c-34b, 26c-42-r135, 26c-50, 26c-5zzi). Run stopped after two units.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-34 (CLIQUE_NEGATION_LIMITED
  next, then the others in the row); 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 220 (start 07:21 UTC; rows 26c-34d, 26c-34e): proofs/CLIQUE_NEGATION_LIMITED_CHATGPT.md and
  proofs/CLIQUE_GREEDY_BLOCK_HOSTS_CHATGPT.md, whole files. No GAP; no ERROR; five MINOR in total (the main one: both
  corollaries are asymptotic with thresholds of the order log2 log2 m = 68 or more; arXiv number of Andrades
  inconsistent). Auditor revisions appended to both proof files. Shared files not touched.
  Scripts (reusable): audits/scripts/audit_negation_limited_chatgpt_pass1.py (T3: weighted clique-partition sums Z(E)
  by first-edge recursion and by direct enumeration, any weights; about 1 s, reduce the k = 6 cases if short of
  time) and audits/scripts/audit_greedy_block_hosts_pass1.py (greedy process simulator; 1 minute).
  Setup note: as in run 219 (clone present; git checkout main; git merge --ff-only origin/main). The web-fetch agent
  did NOT work in this run (PROVENANCE_REQUIRED: permission prompt not answered, 5 minutes lost): do not wait on it,
  launch it only in parallel with other work.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-34
  (CLIQUE_NESTED_CUT_RANK_BUDGET rest, CLIQUE_FRACTIONAL_MONOTONE_DUAL, then the round 4 to 9 notes in the row); 29.
  Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 221 (start 08:21 UTC; rows 26c-34f, 26c-34g, 26c-34h; three units because the files are short):
  proofs/CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md, proofs/CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md,
  proofs/CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md, whole files. No GAP; no ERROR; ten MINOR in total (wording; Section 4
  of the affine note needs k >= 3; thresholds astronomically large). The affine note is conditional on two external
  theorems NOT opened (Stevens-de Zeeuw Corollary 14, Blasiok-Meierhoefer Corollary 5); the strip bound of the
  fractional note has an internal substitute (R262). Auditor revisions appended to the three proof files. Shared
  files not touched.
  Scripts (reusable): audits/scripts/audit_rank_budget_fractional_dual_pass1.py (10 s; contains an exact rational
  simplex solve_lp(funcs, f, N) for min sum b_g s.t. sum (a_g - b_g) g = f, returning the dual solution, and a class
  model of d_S; reuse it for the later LP notes of row 26c-34: CLIQUE_LP_AFFINE_WITNESSES, CLIQUE_GRAPHIC_RANK_DUAL,
  CLIQUE_PROBABILISTIC_BLOCK_DUAL) and audits/scripts/audit_affine_block_hosts_pass1.py (1 s; affine family over
  F_q, thinning, crossing cliques).
  Setup note: as in run 220 (clone present; git checkout main; fast-forward). The web-fetch agent was not tried.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; the other files named in the
  row); 26c-42 (643 onward only where rows 26c-42-r152 to r158 leave gaps; R697 (ii)); 26c-34
  (papers/clique_negation_limited_draft.md, 156 lines; then CLIQUE_AFFINE_DIMENSION_COUNT and the other round 5 to 9
  notes in the row); 29. Then re-audits in checklist order (item 5 next).
- 2026-12-14, run 222 (start 09:21 UTC; rows 26c-34i, 26c-34j): papers/clique_negation_limited_draft.md (whole file) and
  proofs/CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md (Sections 1, 2, 4; Section 3 union bound only). No GAP; no ERROR;
  five MINOR in total. Both are conditional on external theorems NOT opened (Stevens-de Zeeuw Corollary 14,
  Blasiok-Meierhoefer Corollary 5). Section 3 of the dimension note depends on the round 5 note and stays open.
  Auditor revisions appended to both files. Shared files not touched.
  Script (reusable): audits/scripts/audit_affine_dimension_count_pass1.py (1.3 s; F_p linear algebra helpers rref,
  nullspace, count_lines; exhaustive check of the collinearity space W(y)). Do NOT enlarge its loops carelessly: the
  first version (40 trials, p up to 5, k = 6 over F_7) ran over 6 minutes and was killed.
  Setup note: as in run 221. The web-fetch agent FAILED again (PROVENANCE_REQUIRED, 5 minutes): do not launch it.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 26c-34
  (CLIQUE_PROBABILISTIC_BLOCK_DUAL first, since Section 3 of the dimension note depends on it; then
  CLIQUE_LP_AFFINE_WITNESSES, CLIQUE_GRAPHIC_RANK_DUAL and the others in the row); 29. Then re-audits (item 5 next).
- 2026-12-14, run 223 (start 10:21 UTC; rows 26c-34k, 26c-34l, 26c-34m): proofs/CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md
  (Sections 1 to 4), proofs/CLIQUE_LP_AFFINE_WITNESSES_CHATGPT.md (Sections 1 to 3), proofs/CLIQUE_GRAPHIC_RANK_DUAL_CHATGPT.md
  (Sections 1 to 5). No GAP; no ERROR; five MINOR in total. The probabilistic note is conditional on three statements
  EXTRACTED by its author from the proof of Blasiok-Meierhoefer (A1 to A3 in the auditor revision; not opened): this is
  the item of row 26c-34 that most needs a human with the paper. The graphic-rank note is self-contained and was
  verified exhaustively for m = 5 (F_b is not monotone; not needed). Auditor revisions appended to the three files.
  Shared files not touched.
  Scripts (reusable): audits/scripts/audit_prob_block_dual_lp_witnesses_pass1.py (11 s; GF(2^e) affine design, greedy
  witness, toy chain with a filtered class of monotone tests) and audits/scripts/audit_graphic_rank_dual_pass1.py
  (20 s; all graphs on 5, 6 vertices: core, components, representatives, F_b, rank-fiber circuits H_i).
  Setup note: as in run 222 (add_repo not available; clone present; git checkout -B main origin/main). The web-fetch
  agent was not launched.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 26c-34
  (Section 3 of CLIQUE_AFFINE_DIMENSION_COUNT can now be finished: its inputs are rows 26c-34k and 26c-34g; then
  CLIQUE_HIDDEN_COLOR_SHARED_RANK, CLIQUE_NOISE_SIGNED_EXCHANGEABILITY, CLIQUE_SHARP_PARAMETERS_WEIGHT_LOCALIZATION);
  29. Then re-audits (item 5 next).
- 2026-12-14, run 224 (start 11:21 UTC; rows 26c-34j, 26c-34n): proofs/CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md Section 3
  (left open by run 222): no gap found, conditional on (A1) to (A3) of row 26c-34k with the new parameters (k = 16 alpha;
  Blasiok-Meierhoefer not opened). proofs/CLIQUE_HIDDEN_COLOR_SHARED_RANK_CHATGPT.md Sections 1 to 5: no gap found; four
  MINOR. No GAP, no ERROR; shared files not touched. Auditor revisions appended to both files.
  Script (reusable): audits/scripts/audit_hidden_color_dimcount3_pass1.py (4 s; part A: exhaustive shared-rank
  decomposition for m = 5, 6, one-edge pair of Section 3, formulas of Sections 4, 5; part B: log-domain arithmetic).
  Setup note: as in run 223 (add_repo not available; clone present; git checkout -B main origin/main). MASTER.md was
  not reread in full this run (only the checklist, the rows and the upstream notes). The web-fetch agent was not launched.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 26c-34
  (remaining: CLIQUE_NOISE_SIGNED_EXCHANGEABILITY, CLIQUE_SHARP_PARAMETERS_WEIGHT_LOCALIZATION; also not yet in any row:
  CLIQUE_CO_MULTIPARTITE_TRADEOFF, CLIQUE_LATENT_STATE_TENSOR_BARRIERS, CLIQUE_MULTIPARTITE_BLOWUP_TRADEOFF, all
  _CHATGPT.md; check with grep before starting); 29. Then re-audits (item 5 next).
- 2026-12-14, run 225 (start 12:21 UTC; rows 26c-34o, 26c-34p, 26c-34q): proofs/CLIQUE_NOISE_SIGNED_EXCHANGEABILITY_CHATGPT.md
  (Sections 1 to 5), proofs/CLIQUE_SHARP_PARAMETERS_WEIGHT_LOCALIZATION_CHATGPT.md (Sections 1 to 3),
  proofs/CLIQUE_MULTIPARTITE_BLOWUP_TRADEOFF_CHATGPT.md (Sections 1 to 4). No GAP; no ERROR; eight MINOR in total.
  Conditional parts, none opened: Blasiok-Meierhoefer Corollary 13 and Theorem 14 with absolute constants in the range
  c = Theta(L log h), gamma = h^(-1/2) (round 7, Section 1: the item of this run that most needs a human with the paper);
  Stevens-de Zeeuw Corollary 14 for k of order q (round 10); Kardes Lemma 5.1. Auditor revisions appended to the three
  files. Shared files not touched.
  Scripts (reusable): audits/scripts/audit_noise_signed_exchangeability_pass1.py (5 s; exact tests of weight-threshold
  and multi-type obstructions for signed measures), audits/scripts/audit_sharp_parameters_weight_localization_pass1.py
  (1.3 s; slice simulator of a general circuit, strip identities, paddings; floats lose precision above L = 2^50),
  audits/scripts/audit_multipartite_blowup_pass1.py (0.2 s; colour coding, padding in a q-partite block, blow-up of a
  thinned affine plane over F_5, has_clique helper).
  Setup note: as in run 224 (add_repo not available; clone present; git checkout -B main origin/main). MASTER.md read
  only up to the Phase C headings. The web-fetch agent was not launched.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 26c-34
  (remaining: CLIQUE_CO_MULTIPARTITE_TRADEOFF, which reuses the host of row 26c-34q with within-group edges fixed to 1
  and a co-tripartite gadget omega(J(G)) = r + omega(G): test the gadget exhaustively for r <= 5; then
  CLIQUE_LATENT_STATE_TENSOR_BARRIERS); then check with grep whether the MONOTONE_*, UNIFORM_*, HARDNESS_MAGNIFICATION_*
  _CHATGPT.md notes are covered by a row; 29. Then re-audits (item 5 next).
- 2026-12-14, run 226 (start 13:21 UTC; rows 26c-34r, 26c-34s, 31a; row 26c-34 closed; row 31 created):
  proofs/CLIQUE_CO_MULTIPARTITE_TRADEOFF_CHATGPT.md (Sections 1 to 5), proofs/CLIQUE_LATENT_STATE_TENSOR_BARRIERS_CHATGPT.md
  (Sections 1 to 3), proofs/MILESTONE_B_PRIME_CONSTANT_DEFICIT_EQUIVALENCE_CHATGPT.md (Sections 1 to 4). No GAP; no ERROR;
  five MINOR in total. Conditional parts, none opened: Stevens-de Zeeuw Corollary 14 (k up to q/2) and Blasiok-Meierhoefer
  Corollary 5 for round 11 (the item of this run that most needs a human with the papers); attribution of round 31 to
  Kardes Theorem 5.2 not checked. Auditor revisions appended to the three files. Shared files not touched.
  Scripts (reusable): audits/scripts/audit_co_multipartite_pass1.py (1.2 s; co-tripartite gadget, embedding in a block
  with within-group edges 1, blow-up over F_7 with negative control), audits/scripts/audit_latent_state_tensor_pass1.py
  (0.8 s; rank identity for overlapping cuts, all_monotone(d) generator, exact signed tensor expectations),
  audits/scripts/audit_bprime_constant_deficit_pass1.py (0.8 s; pseudo-complement strip simulation, nested inverter).
  Setup note: as in run 225 (add_repo not available; clone present, HEAD was detached: git checkout main and fast-forward).
  MASTER.md read only up to 'Algorithm-side research resumed'. The web-fetch agent was not launched.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (62 ChatGPT
  notes without any audit: start with the shortest, HARDNESS_MAGNIFICATION_PATH_WITNESS_SHORT_SEED (57 lines),
  HARDNESS_MAGNIFICATION_EXACT_MCSP_STREAMING_STATE_THRESHOLD (69), then the MONOTONE_* notes that R267, R269 or the
  registry quote); 29. Then re-audits (item 5 next).
- 2026-12-14, run 227 (start 14:21 UTC; rows 31b, 31c, 31d):
  Audited: proofs/HARDNESS_MAGNIFICATION_PATH_WITNESS_SHORT_SEED_CHATGPT.md (whole file) and
  proofs/HARDNESS_MAGNIFICATION_EXACT_MCSP_STREAMING_STATE_THRESHOLD_CHATGPT.md (Sections 2 to 6). No GAP; no ERROR;
  eight MINOR in total. Conditional parts, none opened: Chen-Li-Yang CCC 2022 (graph, sampler, final hash), KNR
  permutations, Lupanov. The web-fetch agent WAS launched for the CLY PDF, the ECCC page of CHMY and arXiv 2604.23958:
  all three refused (PROVENANCE_REQUIRED: a permission prompt nobody answers in a scheduled run); do not retry in
  later runs unless the owner allows web pages. Auditor revisions appended to the two files. Shared files not touched.
  Scripts: audits/scripts/audit_path_witness_pass1.py (0.2 s; cycle-space weight enumerator, trail counts, LCF graphs),
  audits/scripts/audit_streaming_state_pass1.py (5 s; depth-first circuit code with decoder, representative automaton).
  Setup note: as in run 226 (add_repo not available; HEAD detached: git checkout -B main origin/main).
  Third unit: proofs/HARDNESS_MAGNIFICATION_ANTICHECKER_BATCHING_SPARSE_OBSTRUCTION_CHATGPT.md (Sections 2 to 4):
  no GAP, no ERROR, two MINOR; script audits/scripts/audit_antichecker_batching_pass1.py (1 s).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (59 ChatGPT
  notes without any audit; shortest next: HARDNESS_MAGNIFICATION_LINEAR_RECURRENCE_FINGERPRINT_TRADEOFF (73 lines),
  HARDNESS_MAGNIFICATION_OPTIMAL_SEED_OBSTRUCTION_EQUIVALENCE (75), EXTERIOR_BORDER_STRENGTH_SUMMARY (76)); 29.
  Then re-audits (item 5 next).
- 2026-12-14, run 228 (start 15:21 UTC; rows 31e, 31f):
  Audited: proofs/HARDNESS_MAGNIFICATION_LINEAR_RECURRENCE_FINGERPRINT_TRADEOFF_CHATGPT.md (Sections 1 to 4) and
  proofs/HARDNESS_MAGNIFICATION_OPTIMAL_SEED_OBSTRUCTION_EQUIVALENCE_CHATGPT.md (Sections 1 to 5). No GAP; no ERROR;
  seven MINOR in total. Conditional parts, none opened: Lupanov; round 36 (TERMINAL_FINGERPRINT_ALGEBRAIC_FIBERS, 96
  lines, not yet audited: rounds 37 and 44 quote it, take it soon); Chen-Li-Yang, KNR, Gabber-Galil, Chen-Kabanets
  Theorem 4.8(1), Impagliazzo-Wigderson (the reverse direction of the E-hardness equivalence is the item of this run
  that most needs a human with the papers). Auditor revisions appended to the two files. Shared files not touched.
  The web-fetch agent was not launched (refused in run 227).
  Scripts: audits/scripts/audit_linear_recurrence_fingerprint_pass1.py (2 s; Krylov and periodic span tests, GF(64)
  Horner fingerprint, exhaustive bilinear criterion), audits/scripts/audit_optimal_seed_pass1.py (4 s; gfmul, exact
  affine sampler, MGG neighbours and power iteration, exact walk-in-a-set probability).
  Setup note: as in run 227 (add_repo not available; HEAD detached: git checkout main and fast-forward). The research
  session pushed nothing between 12:00 and 15:30 UTC. MASTER.md not reread this run (only the checklist and run log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (57 ChatGPT
  notes without any audit; next: HARDNESS_MAGNIFICATION_TERMINAL_FINGERPRINT_ALGEBRAIC_FIBERS (96 lines, quoted by
  31e), then the shortest: EXTERIOR_BORDER_STRENGTH_SUMMARY (76), HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF
  (79), UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80)); 29. Then re-audits (item 5 next).
- 2026-12-14, run 229 (start 16:21 UTC; rows 31g, 31h):
  Audited: proofs/HARDNESS_MAGNIFICATION_TERMINAL_FINGERPRINT_ALGEBRAIC_FIBERS_CHATGPT.md (Sections 2 to 6) and
  proofs/EXTERIOR_BORDER_STRENGTH_SUMMARY_CHATGPT.md (Section 4, arithmetic, agreement with its eight source notes).
  No GAP; no ERROR; nine MINOR in total (the only one with content: round 36 Section 5 states the hypothesis
  's/m -> infinity', which is too weak in general; correct at s = 2^sqrt(m), where it is used). Conditional parts:
  round-33 sparse synthesis and round-35 counting (both audited in run 227). The summary of rounds 62 to 69 is a record:
  its eight source notes have NO audit file; R69 (POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING, the result the owner
  accepted, bound 16t^4 - 2t^2 + 2t) is the item that most needs an audit and then a human algebraic geometer.
  Auditor revisions appended to the two files. Shared files not touched. The web-fetch agent was not launched.
  Scripts: audits/scripts/audit_terminal_fingerprint_pass1.py (5 s; ANF degree, B2 DAGs, oracle circuits with frozen
  transcripts, GF(2^k) arithmetic with Rabin test, Horner fingerprint), audits/scripts/audit_exterior_border_summary_pass1.py
  (0.2 s; exterior algebra over F2 as sets of bitmasks, contraction, truncated power series matrices).
  Setup note: as in run 228 (add_repo not available; HEAD detached: git checkout main and fast-forward). The research
  session pushed nothing since 12:00 UTC. MASTER.md read up to 'Algorithm-side research resumed'.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (55 ChatGPT
  notes without any audit; next: HARDNESS_MAGNIFICATION_POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING (138 lines, alone in
  one run, see row 31h), then the shortest: HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF (79),
  UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80)); 29. Then re-audits (item 5 next).
- 2026-12-14, run 230 (start 17:21 UTC; row 31i):
  Audited: proofs/HARDNESS_MAGNIFICATION_POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING_CHATGPT.md (ChatGPT round 69; Sections 2 to 4 and the
  bullets of Section 5), alone in this run as planned. No GAP; no ERROR; five MINOR. The normal form (1), the integral
  extraction, (3), (4), the saturated-lattice identity, (5), (2), Theorem B and the structural consequence were rederived
  by hand and Sections 2, 3 were executed end to end over F2((lambda)) on 200 planted arcs with genuine cross-pair
  cancellation (the case the note's own Section 6 did not test). Conditional parts: existence of the Laurent arc
  (standard, quoted from round 68; the item of this run that most needs a human); border-one classification of round 68
  for Section 5. Auditor revision appended to the file. Shared files not touched. The web-fetch agent was not launched.
  Script (reusable): audits/scripts/audit_pole_localization_pass1.py (2 s; truncated Laurent series over F2 as ints,
  exterior algebra over F2((lambda)), echelon saturation over the valuation ring, alternating normal form, integral
  matrix inverse, substitution into a basis adapted to a saturated sublattice).
  Setup note: as in run 229 (add_repo not available; HEAD detached: git checkout main and fast-forward). The research
  session pushed nothing since 12:00 UTC. MASTER.md read up to 'Algorithm-side research resumed'.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (54 ChatGPT
  notes without any audit; next: HARDNESS_MAGNIFICATION_EXACT_TRIPLE_BORDER_GAP (R68, quoted by rows 31h, 31i; check
  its length first and slice it if long), then the shortest: HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF
  (79), UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80)); 29. Then re-audits (item 5 next).
- 2026-12-14, run 231 (start 18:21 UTC; row 31j):
  Audited: proofs/HARDNESS_MAGNIFICATION_EXACT_TRIPLE_BORDER_GAP_CHATGPT.md (ChatGPT round 68; Sections 2 to 5 and the table), alone in
  this run (160 lines, four theorems). No GAP; no ERROR; seven MINOR. Lemmas A, B, Theorem C (both bounds), Theorem D
  (both cases) and Theorem E were rederived by hand; the divided-power facts used for the border lower bound were
  given a direct two-line proof (Gamma(lB) = 1 + u lB because B^2 = 0), replacing the note's equivariance argument.
  The forward direction of Theorem D was tested without following the proof (order-by-order linear algebra over F2,
  5307 arcs, k = 2, 3). Conditional parts: existence of the Laurent arc (standard; human); the chart paragraph of
  Section 3 on round 66 (no audit file). The lower bound sigma >= 3t has only a hand check. Auditor revision appended
  to the file. Shared files not touched. The web-fetch agent was not launched.
  Script: audits/scripts/audit_exact_triple_border_gap_pass1.py (under 1 s; reusable pieces: degree-two annihilators,
  Gamma generating function truncated in u, order-by-order arc sampler `forward`).
  Setup note: as in run 230 (add_repo not available; HEAD detached: git checkout -B main origin/main). The research
  session pushed nothing since 12:00 UTC. MASTER.md not reread this run (only the checklist and run log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (53 ChatGPT
  notes without any audit; next: the sources of rows 31h to 31j: THREE_QUOTIENT_GENERIC_LIFT_RECONSTRUCTION (R66),
  ANCHOR_RIGIDITY_AND_BORDER_STRENGTH (R67), LIFT_BIRATIONALITY_AND_PARITY_EVALUATION (R64): check lengths, one per
  run if long; otherwise the shortest: HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF (79),
  UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80)); 29. Then re-audits (item 5 next).
- 2026-12-14, run 232 (start 19:21 UTC; row 31k):
  Audited: proofs/HARDNESS_MAGNIFICATION_THREE_QUOTIENT_GENERIC_LIFT_RECONSTRUCTION_CHATGPT.md (ChatGPT round 66; Sections 2 to 6), alone in
  this run (140 lines, three lemmas, one theorem, two corollaries). No GAP; no ERROR; seven MINOR. Lemmas A, B, C, the
  reference point and the four steps of Theorem D were rederived by hand; the uniqueness chain was rewritten for an
  arbitrary lift (the note says 'the true lift' before uniqueness is proved; the logic is sound). The reconstruction was
  executed with ONE fixed chart (pivots chosen at Q0 only) for r = 2 and r = 4; the note had tested adaptive pivots only
  and no full r = 4 case. Conditional part: Section 7 on round 65 (no audit file). Auditor revision appended to the
  file. Shared files not touched. The web-fetch agent was not launched.
  Script: audits/scripts/audit_three_quotient_lift_pass1.py (7 s; reusable pieces: reference(r), reconstruct(ctx, Q,
  Xmasks, r, p, chart) with recorded pivots, kernel with tags, subspace_intersection).
  Setup note: as in run 231 (add_repo not available; HEAD detached: git checkout main and fast-forward). The research
  session pushed nothing since 12:00 UTC. MASTER.md not reread this run (only the checklist and run log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (52 ChatGPT
  notes without any audit; next: ANCHOR_RIGIDITY_AND_BORDER_STRENGTH (R67, 156 lines, alone in one run),
  LIFT_BIRATIONALITY_AND_PARITY_EVALUATION (R64, 151 lines, alone), DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE (R65,
  147 lines, alone); otherwise the shortest: HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF (79),
  UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80)); 29. Then re-audits (item 5 next).
- 2026-12-14, run 233 (start 20:21 UTC; row 31l):
  Audited: proofs/HARDNESS_MAGNIFICATION_ANCHOR_RIGIDITY_AND_BORDER_STRENGTH_CHATGPT.md (ChatGPT round 67; Sections 2 to 5), alone in
  this run (156 lines, two lemmas, three theorems). No GAP; no ERROR; seven MINOR. Lemma A, both obstructions, Lemma B,
  the Grassmann fact, Theorem C, Theorem D, the round 63 bound over K and the four claims of Theorem E were rederived
  by hand. The two vanishing facts gamma_j(lB) = gamma_j(AB) = 0 (j >= 2) were given a direct involution proof, which
  removes the equivariance argument and the integral identity. Remark found: Theorem C fails for n = 4 (complement
  map on Lambda^2 F2^4, M = id); the note claims nothing for n <= 6; n = 5, 6 not examined. Conditional part: chart
  statement of Theorem E on round 66 Theorem D (row 31k). The table of Section 7 is reproduced exactly for t = 1, 2.
  Auditor revision appended to the file. Shared files not touched. The web-fetch agent was not launched.
  Script: audits/scripts/audit_anchor_rigidity_border_pass1.py (1 s; imports the run 232 script; reusable pieces:
  gammas(terms, jmax), gam_form, contract(v, F), the Grassmann-space enumeration of T2).
  Setup note: as in run 232 (add_repo not available; HEAD detached: git checkout main, reset to origin/main with a
  clean tree). The research session pushed nothing since 12:00 UTC. MASTER.md not reread this run (only the checklist
  and run log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (51 ChatGPT
  notes without any audit; next: LIFT_BIRATIONALITY_AND_PARITY_EVALUATION (R64, 151 lines, alone),
  DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE (R65, 147 lines, alone; source of Section 7 of round 66 and quoted by
  round 67 Section 6); otherwise the shortest: HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF (79),
  UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80)); 29. Then re-audits (item 5 next).
- 2026-12-14, run 234 (start 21:21 UTC; row 31m):
  Audited: proofs/HARDNESS_MAGNIFICATION_LIFT_BIRATIONALITY_AND_PARITY_EVALUATION_CHATGPT.md (ChatGPT round 64; Sections 2 to 8), alone in
  this run (151 lines, three lemmas, seven theorems). No GAP; no ERROR; seven MINOR. Everything was rederived by hand.
  Theorem C needed three standard facts written out (differentials give a separating transcendence basis; the generic
  fibre is the set of embeddings; goodness of the generic lift over the closure of K(Y) by base change of the closed
  bad locus). The interface with round 63 (no audit file) was checked by reading its Theorems A, B, formula (2) and
  Section 6 Steps 1, 2 in this run; the gadget was confirmed by exhaustive matching counts. Numerical remark: tangent
  injectivity at the reference point holds from block size 6 on (t = 1, 2). Auditor revision appended to the file.
  Shared files not touched. The web-fetch agent was not launched (the cited VP != VNP preprints were not looked at; all
  uses are conditional in the note).
  Script: audits/scripts/audit_lift_birationality_parity_pass1.py (1 s; reusable pieces: gadget(nvars, constraints) ->
  simple 3-uniform hypergraph, count_pm, ghat over GF(2^k), gf_mul, pcompose for truncated composition over F2).
  Setup note: as in run 233 (add_repo not available; HEAD detached: git checkout -B main origin/main with a clean
  tree). The research session pushed nothing since 12:00 UTC. MASTER.md not reread this run (only the checklist and
  run log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (50 ChatGPT
  notes without any audit; next: DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE (R65, 147 lines, alone; source of Section 7
  of round 66 and quoted by round 67 Section 6), then CUBIC_DIVIDED_POWER_VNP_TRANSFER (R63, 168 lines, alone; Sections
  3 to 6 Step 2 already read in runs 233, 234, remaining: Sections 2, 7, 8 and Step 3); otherwise the shortest:
  HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF (79), UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80));
  29. Then re-audits (item 5 next).
- 2026-12-14, run 235 (start 22:21 UTC; row 31n):
  Audited: proofs/HARDNESS_MAGNIFICATION_DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE_CHATGPT.md (ChatGPT round 65; Sections 2 to 8), alone in
  this run (147 lines, one lemma, five theorems, one gadget). No GAP; no ERROR; eight MINOR. Everything was rederived
  by hand. Section 8 reproduced exactly (t = 1, 2, 3). The construction of Theorem C was executed with one fixed chart
  (t = 1, n = 12 and t = 2, n = 24): exact reconstruction at every point with Delta Theta != 0. Numerical remark: over
  F2 the fixed chart is small (5 of 1500 random dense points at t = 1), while the intrinsic annihilator statement held
  at 300 of 300 points; the note claims nothing over F2 points. Interfaces read in this run: round 63 Sections 2 and 6,
  round 64 Lemma B (i). Auditor revision appended to the file. Shared files not touched. The web-fetch agent was not
  launched (Valiant's theorem for HC and the division-elimination papers were not looked at; the note's own
  division-elimination argument was checked).
  Script: audits/scripts/audit_divided_power_annihilator_pass1.py (1 s, 5 s with --t3; reusable pieces: mul, gammas,
  rank_and_kernel with kernel combinations, witness(t, n), Kcols, solve_chart(t, n, points, label) = the whole
  construction of Section 4 over F2, transvect, Hrec = coefficient of gamma_j from the coefficients of Q).
  Setup note: as in run 234 (add_repo not available; HEAD detached: git checkout main and fast-forward with a clean
  tree). The research session pushed nothing since 12:00 UTC. MASTER.md: only the status definitions and the
  incremental-update rules were reread.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (49 ChatGPT
  notes without any audit; next: CUBIC_DIVIDED_POWER_VNP_TRANSFER (R63, 168 lines, alone; Section 6 Steps 1, 2 and
  Theorems A, B already read in runs 233 to 235, remaining: Sections 2, 7, 8 and Step 3, then a proper audit file);
  otherwise the shortest: HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF (79),
  UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80)); 29. Then re-audits (item 5 next).
- 2026-12-14, run 236 (start 23:21 UTC; rows 31o, 31p):
  Audited: proofs/HARDNESS_MAGNIFICATION_CUBIC_DIVIDED_POWER_VNP_TRANSFER_CHATGPT.md (ChatGPT round 63; Sections 2 to 8), alone in this
  run (168 lines, three theorems, two reductions). No GAP; no ERROR; seven MINOR. Everything was rederived by hand.
  Theorem A was tested on zero relations drawn from the whole solution space of sum A_i B_i = 0 (360 instances,
  t = 2, 3) and exhaustively for t = 1 on six variables (504960 pairs {A, B} with AB = 0; two disjoint edges need two
  products). The chain of Section 6 was built end to end for HC_3 and HC_4 (hypergraphs with 5529 and 16740 vertices;
  perfect matchings = Hamiltonian cycles with weights). Interface: sigma of MASTER.md (quadratic products only).
  Auditor revision appended to the file. Shared files not touched. The web-fetch agent was launched once for the
  Hrubes report (ECCC TR15-067) and returned nothing (permission request not answered): Valiant's theorem for HC over
  F2 remains cited and unread.
  Script: audits/scripts/audit_cubic_divided_power_vnp_pass1.py (30 s; reusable pieces: mul, gammas, transvect,
  nullspace over F2 with int rows, exact_covers (MRV search with labels), step1 (constraint system to labelled exact
  cover), step2 (gadget to 3-uniform hypergraph), T3 = exhaustive sigma(aT) <= 1 test on six variables).
  Setup note: as in run 235 (add_repo not available; HEAD detached: git checkout -B main origin/main with a clean
  tree). The research session pushed nothing since 12:00 UTC. MASTER.md: only the definition of sigma was reread.
  Second file of the run (row 31p): proofs/HARDNESS_MAGNIFICATION_CHROMATIC_FOLDING_TWO_OR_TRADEOFF_CHATGPT.md (ChatGPT round 40,
  79 lines; Sections 2 to 5). No GAP; no ERROR; six MINOR. All arguments rederived by hand (including the
  critical-path step of Section 5, without the source). The statements quoted from Chen, Li, Yang were not read.
  Auditor revision appended. Script: audits/scripts/audit_chromatic_folding_two_or_pass1.py (4 s; reusable pieces:
  greedy_coloring, layout (colour grids), synopsis of a two-partition OR sketch, partitions(n)).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (47 ChatGPT
  notes without any audit; the shortest: UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES (80)); 29. Then re-audits
  (item 5 next).
- 2026-12-15, run 237 (start 00:21 UTC; rows 31q, 31r):
  Audited: proofs/UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES_CHATGPT.md (ChatGPT round 75, 80 lines; Sections 2 arithmetic, 3, 4).
  No GAP; no ERROR; eight MINOR. Verdict conditional: the three cited sources (RSV Theorem 7.1 / Appendix C, LLNV ECCC
  TR26-251 Theorem 1.1, Santhanam Theorem 21) were NOT read (web-fetch agent launched once, all requests ended with an
  unanswered permission prompt; do not expect it to work in a scheduled run). The note's own part (Theorem A given the
  generator, Section 4) is complete. Round 74 (UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER, 140 lines, no
  audit file) was opened for statements only. Script: audits/scripts/audit_uniform_acc_rsv_residue_certificates_pass1.py
  (6 s; reusable pieces: rand_poly / ev over Z_M on the cube, class GF(p, j) = brute-force finite field with mul, pw,
  tr).
  Second file (row 31r): proofs/HARDNESS_MAGNIFICATION_SPARSE_CRITICAL_PATH_ERROR_TRADEOFF_CHATGPT.md (ChatGPT round 38, 83 lines;
  Sections 2 to 5). No GAP; no ERROR; five MINOR. Everything rederived by hand; the critical-path lemma was checked
  from the note's own argument and on random circuits. Script:
  audits/scripts/audit_sparse_critical_path_error_tradeoff_pass1.py (10 s; reusable pieces: matchings(items), S3c =
  critical paths of a random B2 circuit given as truth tables, S5 = gate-level matching circuit).
  Auditor revisions appended to both files. Shared files not touched.
  Setup note: as in run 236 (add_repo not available; HEAD detached: git checkout -B main origin/main with a clean
  tree). The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md: head and status definitions reread.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (45 ChatGPT
  notes without any audit; the shortest: HARDNESS_MAGNIFICATION_HIGH_GIRTH_SPARSE_DECODING (86),
  MONOTONE_FRACTIONAL_DIRECT_SUM_ADAPTIVE_FACES (86), MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS (86)); 29. Then
  re-audits (item 5 next).
- 2026-12-15, run 238 (start 01:21 UTC; rows 31s, 31t):
  Audited: proofs/HARDNESS_MAGNIFICATION_HIGH_GIRTH_SPARSE_DECODING_CHATGPT.md (ChatGPT round 41, 86 lines; Sections 2 to 5).
  No GAP; no ERROR; eight MINOR. Verdict conditional on the imported graph and permutation families (CLY Theorems
  2.12 with Appendix A and 2.8: NOT read; the web-fetch agent was not launched, see run 237). The note's own part
  (collision bound, decoder, guard, extensions) was rederived by hand. Script:
  audits/scripts/audit_high_girth_sparse_decoding_pass1.py (2 s; reusable pieces: heawood, tutte_coxeter, girth,
  cycle_space (kernel of the boundary map as edge bitmasks), class Dec = the decoder of Section 3 with padded
  edges, compaction (bounded compaction tree)).
  Second file (row 31t): proofs/MONOTONE_FRACTIONAL_DIRECT_SUM_ADAPTIVE_FACES_CHATGPT.md (ChatGPT round 14, 86 lines;
  Sections 1 to 4). No GAP; no ERROR; seven MINOR. Everything rederived by hand; interface: Section 1 of
  CLIQUE_FRACTIONAL_MONOTONE_DUAL (round 3). Script:
  audits/scripts/audit_fractional_direct_sum_adaptive_faces_pass1.py (7 s; reusable pieces: monotone_functions(n)
  as truth-table integers, lemma1 = full check of the shifted-grid construction on one face, dual, the
  colour-coding formula of Section 4 with a generator of covering families of maps).
  Auditor revisions appended to both files. Shared files not touched.
  Setup note: add_repo not available as a tool in this run either; the working copy was already on main and up to
  date. The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md: head only in this run (no
  status touched; rules taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (43 ChatGPT
  notes without any audit; the shortest: MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS (86),
  HARDNESS_MAGNIFICATION_INTERVAL_LOCAL_SHARED_FOLDING (87), HARDNESS_MAGNIFICATION_EXTERIOR_BOOLEAN_TRANSFER (90)); 29. Then
  re-audits (item 5 next).
- 2026-12-15, run 239 (start 02:21 UTC; rows 31u, 31v):
  Audited: proofs/MONOTONE_MATROID_GLOBAL_HYPERPLANE_WITNESS_CHATGPT.md (ChatGPT round 20, 86 lines; Sections 1 to 6).
  No GAP; no ERROR; seven MINOR. Verdict conditional on Harsha-Srinivasan Corollary 13 (Section 3) and Kardes
  Lemma 5.1 (strip sizes, Section 6): NOT read (no network; web-fetch agent not launched, see run 237). All other
  steps rederived by hand. One auditor test was wrong at first (it asserted that exactly w strips raise a
  critical edge; the truth is w + 2, the note only claims >= w): corrected, recorded as MINOR 7. Script:
  audits/scripts/audit_matroid_global_hyperplane_witness_pass1.py (10 s; reusable pieces: build(ell, t) = the
  BCH-type matrix over F_2^ell with a row basis, exact polynomial arithmetic in p (padd, pmul, pint),
  rand_monotone, the NOT-gate cover H5 on random circuits).
  Second file (row 31v): proofs/HARDNESS_MAGNIFICATION_INTERVAL_LOCAL_SHARED_FOLDING_CHATGPT.md (ChatGPT round 39, 87
  lines; Sections 1 to 6). No GAP; no ERROR; six MINOR. Everything rederived by hand; interfaces: round 38
  critical-path lemma, round 35 circuit code. Script: audits/scripts/audit_interval_local_shared_folding_pass1.py
  (reusable pieces: class Ckt (gate counter), exactly_one, onehot_index, the decoder of Section 3 in S2, the
  exhaustive circuit search for 3 inputs in S5).
  Auditor revisions appended to both files. Shared files not touched.
  Setup note: add_repo not available; the working copy started detached two commits behind (git checkout main,
  git pull --rebase). The sandbox clock (date -u) advanced only about ten minutes during the whole run and is
  not a reliable timer. The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md: not reread in
  this run (no status touched; rules taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit; the shortest: HARDNESS_MAGNIFICATION_EXTERIOR_BOOLEAN_TRANSFER (90),
  MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ (92, read it together with row 31u),
  HARDNESS_MAGNIFICATION_SUBCUBE_GLUING_COMMUNICATION (93)); 29. Then re-audits (item 5 next).
- 2026-12-15, run 240 (start 03:21 UTC; rows 31w, 31x):
  Audited: proofs/HARDNESS_MAGNIFICATION_EXTERIOR_BOOLEAN_TRANSFER_CHATGPT.md (ChatGPT round 60, 90 lines; Sections 2 to 6).
  No GAP; no ERROR; seven MINOR. Nothing in Theorems A to D depends on a citation (Hrubes, Boyar et al.: not read,
  quoted only). Everything rederived by hand; interfaces: MASTER (sigma = half the minimal rank of a lift), item 2
  (R010). Script: audits/scripts/audit_exterior_boolean_transfer_pass1.py (2 s; reusable pieces: emul / bmul
  (exterior and Boolean products on sets of bitmasks), in_span, symplectic (splitting of a bivector into
  disjoint-pair wedges), s4_products (the n/4 products for S4), gamma2).
  Second file (row 31x): proofs/MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ_CHATGPT.md (ChatGPT round 22, 92 lines;
  Sections 1 to 4). No GAP; no ERROR; seven MINOR. The refutation (Section 1) and the Toeplitz construction
  (Section 3) were rederived by hand and tested; the third transfer item of Section 4 rests on round 21
  (MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING), which has no audit: recorded as conditional. Script:
  audits/scripts/audit_hyperplane_probe_refutation_toeplitz_pass1.py (12 s; reusable pieces: law() = the exact
  round-20 pair law on a small matrix, build(B) = slice simulation of the rank predicates by pseudo-complements,
  g_eval, the exhaustive Toeplitz check, Fn).
  Auditor revisions appended to both files. Shared files not touched.
  Setup note: add_repo not available; the working copy started detached at origin/main (git checkout main, git
  pull --rebase). The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md: head and status
  definitions reread.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit; the shortest: HARDNESS_MAGNIFICATION_SUBCUBE_GLUING_COMMUNICATION (93),
  MONOTONE_NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION (93, round 13, interface of rows 31u and 31x),
  MONOTONE_SHARED_MATRIX_CODE_CONTRACTION (93); MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING (round 21) should be
  taken early because row 31x is conditional on it); 29. Then re-audits (item 5 next).
- 2026-12-15, run 241 (start 04:21 UTC; rows 31y, 31z):
  Audited: proofs/MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING_CHATGPT.md (ChatGPT round 21, 108 lines; Sections 1 to 5).
  No GAP; no ERROR; eight MINOR. Everything rederived by hand; nothing rests on a citation except the remark on
  simple games. Consequence: the third transfer item of round 22, Section 4 holds, so the condition of row 31x is
  lifted. The status paragraph of round 21 is stale after round 22 (noted in the auditor revision). Script:
  audits/scripts/audit_hyperplane_ordered_pivot_matching_pass1.py (27 s; reusable pieces: scan / deficit (the
  capacitated matching), dominates / is_chain / greedy_chains (desirability relation and chain partition of a
  truth table), check4 (inequality (4) on a matrix), exact polynomials in p (padd, pmul, pder, peval),
  prefix_property, binom_tail_ge).
  Second file (row 31z): proofs/HARDNESS_MAGNIFICATION_SUBCUBE_GLUING_COMMUNICATION_CHATGPT.md (ChatGPT round 34, 93
  lines; Sections 1 to 5 and Section 6 first paragraph). No GAP; no ERROR; seven MINOR. Conditional on
  Shannon-Lupanov (not read) and, for one sentence of Section 2, on round 33 Section 4 (row 31d). Script:
  audits/scripts/audit_subcube_gluing_communication_pass1.py (0.5 s; reusable pieces: params(m) = the OPS
  parameters with exact integers for beta = 1/100, Dbits (integer upper bound of the encoding length; never form
  the power (16(m+a+2)^2)^a for a = s, the first version of the script did and hung for five minutes),
  sparse_circuit (gate count and evaluation of the sparse indicator)).
  Auditor revisions appended to both files. Shared files not touched.
  Setup note: add_repo not available; the working copy started detached at origin/main (git checkout main, git
  pull --rebase). The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md: not reread in this
  run (no status touched; rules taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit; the shortest: MONOTONE_NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION (93, round 13,
  interface of rows 31u, 31x, 31y), MONOTONE_SHARED_MATRIX_CODE_CONTRACTION (93),
  UNIFORM_ACC_GIP_MIXED_CERTIFICATE_AND_PHASE_NORM_BARRIER (94)); 29. Then re-audits (item 5 next).
- 2026-12-15, run 242 (start 05:21 UTC; rows 31aa, 31ab):
  Audited: proofs/MONOTONE_NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION_CHATGPT.md (ChatGPT round 13, 93 lines; Sections 1 to 4).
  No GAP; no ERROR; seven MINOR. Section 1 conditional on CKR Theorem 2.19 (not read) and R258; Sections 2 to 4
  rederived by hand and self-contained. Script: audits/scripts/audit_np_sharp_bound_boundary_dual_pass1.py (33 s;
  reusable pieces: simplex (exact LP min c.x, Ax = b, x >= 0, redundant rows allowed), Lambda / Bprimal / Bdual
  (the round-3 LP and the boundary-cover LP for an arbitrary finite test class), crit_edges, the exact law of
  the random maximal chain by subsets).
  Second file (row 31ab): proofs/MONOTONE_SHARED_MATRIX_CODE_CONTRACTION_CHATGPT.md (ChatGPT round 18, 93 lines;
  Sections 2 to 6). No GAP; no ERROR; six MINOR. Conditional on Theorem 4.3 of arXiv 2512.19515 (not read) and
  R258. NOT audited: the last paragraph of Section 4 (Lambda_s >= (1 - o(1)) N), which rests on round 17
  (MONOTONE_MATROID_NEGATION_TRADEOFF, 123 lines, no audit file). Script:
  audits/scripts/audit_shared_matrix_code_contraction_pass1.py (12 s; reusable pieces: rank / code_dist /
  dual_dist on columns as bitmasks, the quotient projection modulo span(S), the dual-rail function F).
  Auditor revisions appended to both files. Shared files not touched.
  Setup note: add_repo not available; the working copy started detached at origin/main (git checkout main).
  The research session pushed nothing since 2026-12-14 12:00 UTC. A fetch of the cited arXiv pages through the
  web-fetch agent was refused (permission prompt unanswered in an unattended run): do not spend time on it.
  MASTER.md: not reread in this run (no status touched).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit; take MONOTONE_MATROID_NEGATION_TRADEOFF (round 17) first because rows 31ab,
  26c-34b lean on it; then the shortest: UNIFORM_ACC_GIP_MIXED_CERTIFICATE_AND_PHASE_NORM_BARRIER (94)); 29.
  Then re-audits (item 5 next).
- 2026-12-15, run 243 (start 06:21 UTC; rows 31ac, 31ad):
  Audited: proofs/MONOTONE_MATROID_NEGATION_TRADEOFF_CHATGPT.md (ChatGPT round 17, 123 lines; Sections 1 to 4).
  No GAP; no ERROR; seven MINOR. Conditional on Theorem 4.3 of arXiv 2512.19515 (not read) and R258; the code
  distances (Corollary 4.15) were checked directly, Section 4 (minimax, telescoping, correction, dualisation)
  rederived and matched with the LP dual of round 3. This lifts the reservation of row 31ab (last paragraph of
  Section 4 of round 18). Script: audits/scripts/audit_matroid_negation_tradeoff_pass1.py (1 s; reusable pieces:
  gmul / rs_binary (binary expansion of a Reed-Solomon code over GF(4), GF(8), GF(16)), rank on bitmasks,
  up_closure (random monotone truth tables), the telescoping measure nu0 with exact rationals; do the parameter
  arithmetic with integers and Fractions, floats lose everything beyond L = 2^53).
  Second file (row 31ad): proofs/UNIFORM_ACC_GIP_MIXED_CERTIFICATE_AND_PHASE_NORM_BARRIER_CHATGPT.md (ChatGPT round 78,
  94 lines; Sections 2 to 5). No GAP; no ERROR; six MINOR. Self-contained; interface with round 75 read at lines
  31 to 35 only. Script: audits/scripts/audit_gip_mixed_certificate_phase_norm_pass1.py (4 s; reusable pieces:
  proj_points (projective points of F_3^r), the alternating maximisation of a multiparty correlation over the
  cylinder factors u_i, rand_poly / ev (polynomials on bitmask inputs), exact fiber counting).
  Auditor revisions appended to both files. Shared files not touched.
  Setup note: add_repo not available; the working copy started detached at an old commit (git checkout main, git
  pull --rebase). The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md: not reread in this
  run (no status touched; rules taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n);
  29. Then re-audits (item 5 next).
- 2026-12-15, run 244 (start 07:21 UTC; rows 31ae, 31af):
  Audited: proofs/HARDNESS_MAGNIFICATION_LOCALITY_AFFINE_COVER_CHATGPT.md (ChatGPT round 32, 97 lines; Sections 3 to 5).
  No GAP; no ERROR; six MINOR. Self-contained except for the Shannon-Lupanov upper bound. Section 3 of this file is
  the "round-32 partial-function synthesis lemma" that row 31d could not locate. Script:
  audits/scripts/audit_locality_affine_cover_pass1.py (5 s; reusable pieces: build / evaluate (iterated linear
  hashing of a partial function), funcs_upto (all functions with at most s gates over B2, m <= 3; gives exact toy
  YES / NO sets), gf / tr (GF(2^m) multiplication and trace), a perp basis by elimination on bitmasks. Warning:
  never form (16 (m+s+2)^2)^s as an integer for large s, use logarithms: the first version of the script hung
  for six minutes on that).
  Second file (row 31af): proofs/HARDNESS_MAGNIFICATION_KT_TALLY_HIERARCHY_EXTRACTION_CHATGPT.md (ChatGPT round 49,
  98 lines; Sections 2 to 5). No GAP; no ERROR; six MINOR. Conditional on relation (1) (KT against circuit size,
  Allender; not read). Section 6 is a sketch and was NOT audited. Script:
  audits/scripts/audit_kt_tally_hierarchy_extraction_pass1.py (2 s; reusable piece: S2, random adaptive oracle
  reductions as seeded functions of the answer history).
  Auditor revisions appended to both files. Shared files not touched.
  Setup note: add_repo not available; the working copy started detached (git checkout -B main origin/main).
  The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md: not reread in this run (no status
  touched; rules taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  next are UNIFORM_ACC_DENSE_IMMUNITY_AND_SHIFT_AMPLIFICATION (100 lines) and
  HARDNESS_MAGNIFICATION_VARIABLE_SHRINKAGE_GLOBAL_ENCODING (102 lines, round 42, wanted by row 31b)); 29.
  Then re-audits (item 5 next).
- 2026-12-15, run 245 (start 08:21 UTC; rows 31ag, 31ah):
  Audited: proofs/UNIFORM_ACC_DENSE_IMMUNITY_AND_SHIFT_AMPLIFICATION_CHATGPT.md (ChatGPT round 77, 100 lines;
  Sections 2 to 5). One GAP, repaired: the last sentence of Section 5 (extension to inverse-polynomial density
  for unrestricted ACC with a seed of O(log^2 n) bits) loses a factor 2^(-Theta(log^2 n)) of point mass and is
  vacuous; correct with eps <= n^-c / 7 and seed O(c log n) (sampler depends on c). Bracketed note in place,
  Auditor revision, entries appended to AUDIT.md and CHANGELOG.md. No ERROR; five MINOR. Conditional on Beck-Li
  Theorem 5.2 (not read). Script: audits/scripts/audit_dense_immunity_shift_amplification_pass1.py (22 s;
  reusable pieces: rank_mod (rank over F_p of 0/1 evaluation rows), monos / evrow / slice_pts (monomial
  evaluation matrices on residue slices), gf_mul and the exact distribution of the AGHP generator Tr(a b^i)).
  Second file (row 31ah): proofs/HARDNESS_MAGNIFICATION_VARIABLE_SHRINKAGE_GLOBAL_ENCODING_CHATGPT.md (ChatGPT
  round 42, 102 lines; Sections 2 to 5). No GAP; no ERROR; five MINOR. Conditional on the quoted CLY lemmas
  (paper not opened). Script: audits/scripts/audit_variable_shrinkage_global_encoding_pass1.py (6 s; reusable
  pieces: block_circuit (the four-Russians circuit for a b x d matrix with a gate count), schedule. Warning:
  n = 2^(2^10) does not convert to float, use Fractions; do not go beyond log2 n = 2^17 with exact integers).
  Auditor revisions appended to both files.
  Setup note: add_repo not available; the working copy started detached (git checkout -B main origin/main).
  The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md: headings only reread in this run
  (no status touched; rules taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  next are HARDNESS_MAGNIFICATION_PROOF_SEARCH_CERTIFIED_GAP_AND_OWF (103 lines) and
  MONOTONE_SPARSE_HAMMING_BALL_SIMULATION (103 lines)); 29.
  Then re-audits (item 5 next).
- 2026-12-15, run 246 (start 09:21 UTC; rows 31ai, 31aj):
  Audited: proofs/HARDNESS_MAGNIFICATION_PROOF_SEARCH_CERTIFIED_GAP_AND_OWF_CHATGPT.md (ChatGPT round 59, 103
  lines; Sections 2 to 5). No GAP; no ERROR; five MINOR. Conditional on imported theorems (PAP 1.6, 4.6 / 4.8,
  Haken, canonical pair, Homer-Selman, Yao; no paper opened). Script:
  audits/scripts/audit_proof_search_certified_gap_pass1.py (1 s; reusable pieces: cp_php (Cutting Planes
  derivation with a rule checker), random_refutation (DPLL-tree Resolution refutations with weakening),
  simulate (subclause simulation), check_refutation, unit_refutable).
  Second file (row 31aj): proofs/MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md (ChatGPT round 15, 103
  lines; Sections 1 to 4). No GAP; no ERROR in a theorem; four MINOR, of which one false side remark (the
  occupancy guards are not needed: (0,0) <= (0,1)); bracketed note in place. Script:
  audits/scripts/audit_sparse_hamming_ball_simulation_pass1.py (19 s; reusable pieces: monotone_functions(4)
  (168 truth tables), make_dual (dual-rail minterm / maxterm formulas evaluated on arbitrary literal pairs),
  sec1, sec2 (the two constructions with free rails), perfect_subfamily).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair of a
  statement).
  Setup note: add_repo not available; the working copy started detached (git checkout main; fast-forward).
  The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run (rules
  taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  next are HARDNESS_MAGNIFICATION_QUERY_LINEAR_DECODER_AND_PROJECTED_ADVERSARY (108 lines) and
  HARDNESS_MAGNIFICATION_STUDENT_TEACHER_QUANTIFIERS_AND_QUERY_REDUCTION (111 lines)); 29.
  Then re-audits (item 5 next).
- 2026-12-15, run 247 (start 10:21 UTC; rows 31ak, 31al):
  Audited: proofs/HARDNESS_MAGNIFICATION_QUERY_LINEAR_DECODER_AND_PROJECTED_ADVERSARY_CHATGPT.md (ChatGPT round 55, 108
  lines; Sections 2 to 5). No GAP; no ERROR; five MINOR. Theorem B conditional on the quoted NSS universal-set
  theorem (not read). Script: audits/scripts/audit_query_linear_decoder_projected_adversary_pass1.py (5 s;
  reusable pieces: thmA_witness (Fourier witness against a weighted query list, exact), run_gates (AND/OR/NOT
  gate-list evaluator), centers (pairwise independent centres z.v_i), thmC (projected-exception adversary
  against any deterministic query algorithm given as a Python function of an oracle)).
  Second file (row 31al): proofs/HARDNESS_MAGNIFICATION_STUDENT_TEACHER_QUANTIFIERS_AND_QUERY_REDUCTION_CHATGPT.md (ChatGPT
  round 54, 111 lines; Sections 2 to 5). No GAP; no ERROR; five MINOR. Script:
  audits/scripts/audit_student_teacher_quantifiers_query_reduction_pass1.py (5 s; reusable pieces:
  circuit_class(n, s) (exact set of truth tables of AND/OR/NOT circuits with at most s gates, with sizes; fast
  for (8,2), (5,3), (4,4)), S3 (inclusion-minimal separating lists by deletion from the full cube)).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair of a
  statement).
  Setup note: add_repo not available; the working copy started detached (git checkout main; fast-forward).
  The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run (rules
  taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  next are HARDNESS_MAGNIFICATION_TOTAL_SEARCH_HALVING_AND_ROUND_BARRIER (113 lines) and
  MONOTONE_HYPERPLANE_MINMAX_EXPERIMENTS_AND_SLACK (114 lines)); 29.
  Then re-audits (item 5 next).
- 2026-12-15, run 248 (start 11:21 UTC; rows 31am, 31an):
  Audited: proofs/HARDNESS_MAGNIFICATION_TOTAL_SEARCH_HALVING_AND_ROUND_BARRIER_CHATGPT.md (ChatGPT round 58, 113
  lines; Sections 2 to 7). No GAP; no ERROR; four MINOR. Conditional on imported theorems (Stockmeyer, relativized
  SGL, PH in P/poly under NP in P/poly; no paper opened) and on round 57 Lemmas B, C (rederived; round 57 has no
  audit file). Script: audits/scripts/audit_total_search_halving_round_barrier_pass1.py (15 s; reusable pieces:
  solve (version-space algorithm with exact or adversarial weak majority on any relation given as
  (addresses, values, witnesses, verifier, r)), chain_relation, pigeon_relation, tree_relation, T3 (exact
  optimum of two-batch algorithms on the pointer family, exhaustive)).
  Second file (row 31an): proofs/MONOTONE_HYPERPLANE_MINMAX_EXPERIMENTS_AND_SLACK_CHATGPT.md (ChatGPT round 31,
  114 lines; Sections 1, 3, 4). No GAP; no ERROR; four MINOR. (B) conditional on the round-25 theorem
  (unaudited). Section 2 (numerical table) is NOT reproducible from the repository: the archive
  rank31_reproduction.zip named by the note is absent; internal consistency only. Script:
  audits/scripts/audit_minmax_experiments_slack_pass1.py (10 s; reusable pieces: random_dag / eval_bool /
  eval_rank (monotone DAGs and their min-max lattice evaluation), pi and Cdf (exact weights of W for p uniform
  on [1/4, 1/2]), S3 (brute-force law Q0 / Q on a small matrix), S6 (E0, E1 over all certificates)).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair of a
  statement).
  Setup note: add_repo not available; the working copy started detached (git checkout main; fast-forward).
  The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run (rules
  taken from this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  26 remain; next are MONOTONE_HYPERPLANE_OUTPUT_CERTIFICATE_TRUNCATION (115 lines, round 28) and
  MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER (115 lines); the unaudited rounds 25, 30 (monotone) and 57
  (WEAK_PIGEON_TWO_ROUND) are prerequisites of files already audited and deserve priority when their turn is
  near); 29. Then re-audits (item 5 next).

- Run 249 (2026-12-15, about 12:25 to 13:05 UTC): rows 31ao (MONOTONE_HYPERPLANE_OUTPUT_CERTIFICATE_TRUNCATION,
  round 28) and 31ap (MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER, round 16). Both: second AI audit: no gap found;
  four and three MINOR; no GAP, no ERROR. Round 28 is conditional on Bazzi's theorem (paper not opened) and on
  the round-22/23 matrix properties; its two imported identities from the unaudited round 27 were rederived
  and tested exactly. Round 16: the whole construction executed on small cubes, Section 5 reproduced.
  Scripts: audits/scripts/audit_output_certificate_truncation_pass1.py (2 s),
  audits/scripts/audit_sparse_strip_efficiency_barrier_pass1.py (5 s). Auditor revisions appended to both
  files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair of a statement).
  Setup note: add_repo not available; the working copy started detached (git checkout -B main origin/main).
  The research session pushed nothing since 2026-12-14 12:00 UTC. Only the status definitions of MASTER.md
  were reread.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  24 remain; next by length are HARDNESS_MAGNIFICATION_TIME_HIERARCHY_ORACLE_ELIMINATION (116 lines) and
  HARDNESS_MAGNIFICATION_QUERY_TRANSCRIPT_OWF_EQUIVALENCE (120 lines); the unaudited prerequisites of files
  already audited deserve priority and are now close in length: round 27
  MONOTONE_HYPERPLANE_CONDITIONAL_PIVOTAL_INFORMATION (130 lines), round 57
  HARDNESS_MAGNIFICATION_WEAK_PIGEON_TWO_ROUND (125 lines), round 25
  MONOTONE_SPRINKLING_APPROXIMATION_GATEWISE_OBSTRUCTIONS (128 lines), round 30
  MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK (131 lines): take these four first); 29. Then re-audits
  (item 5 next).

- Run 250 (2026-12-15, start 13:21 UTC): rows 31aq (MONOTONE_HYPERPLANE_CONDITIONAL_PIVOTAL_INFORMATION, round 27),
  31ar (MONOTONE_SPRINKLING_APPROXIMATION_GATEWISE_OBSTRUCTIONS, round 25), 31as
  (HARDNESS_MAGNIFICATION_WEAK_PIGEON_TWO_ROUND, round 57): three of the four unaudited prerequisites named by
  run 249. All three: second AI audit: no gap found; five, four and six MINOR; no GAP, no ERROR. Rounds 25
  and 27 are conditional only on the round-22/23 matrix hypotheses (round 25 also on the round-24 sprinkling
  argument, audited in run 78 and reread for the interface); round 57 is conditional on P = NP where it says
  so and on cited cryptographic theorems (not read) in Section 5.
  Scripts: audits/scripts/audit_conditional_pivotal_information_pass1.py (12 s; reusable pieces: law_R(cols, k, p)
  = exact auxiliary law, cmi(joint) = conditional mutual information from a dict, ODD = 8 columns in F_2^4 with
  every 3 independent, max_t), audits/scripts/audit_sprinkling_gatewise_obstructions_pass1.py (2 s; law_Q0 with
  success flag, hybrid replacement on DAGs with fan-out), audits/scripts/audit_weak_pigeon_two_round_pass1.py
  (3 s; A_v, two-batch star algorithm, matching(f), exact posterior experiment of Section 5).
  Auditor revisions appended to the three files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair
  of a statement).
  Setup note: add_repo not available; the working copy started detached (git checkout main; fast-forward).
  The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run (rules from
  this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  21 remain; the last unaudited prerequisite is round 30 MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK
  (131 lines): take it first, then HARDNESS_MAGNIFICATION_TIME_HIERARCHY_ORACLE_ELIMINATION (116 lines) and
  HARDNESS_MAGNIFICATION_QUERY_TRANSCRIPT_OWF_EQUIVALENCE (120 lines)); 29. Then re-audits (item 5 next).

- Run 251 (2026-12-15, start 14:21 UTC): rows 31at (MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK, round 30:
  the last unaudited prerequisite named by run 250) and 31au (HARDNESS_MAGNIFICATION_TIME_HIERARCHY_ORACLE_ELIMINATION,
  round 47). Both: second AI audit: no gap found; five and six MINOR; no GAP, no ERROR. Round 30: (1) is
  conditional on Bazzi's theorem (not read); the chain inequality behind (4) holds chain by chain. Round 47:
  Theorems I and II rest on the reading of the proofs (only the encoding arithmetic is testable); Theorem IV
  conditional on P = NP as stated.
  Scripts: audits/scripts/audit_sharp_threshold_crossing_rank_pass1.py (6 s; reusable pieces: I(a,b) = exact
  integral of p^a (1-p)^b on [1/4,1/2], law_Q0, d0_direct, rand_dag / eval_dag with cuts, crossing ranks),
  audits/scripts/audit_time_hierarchy_oracle_elimination_pass1.py (under 1 s; formula classes by leaf count
  on n = 4, masked dyadic merge with a binary-counter stack).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair of a
  statement).
  Setup note: add_repo not available; the working copy started detached (git checkout -B main origin/main).
  The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run (rules from
  this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  19 remain; next are HARDNESS_MAGNIFICATION_QUERY_TRANSCRIPT_OWF_EQUIVALENCE (120 lines) and
  HARDNESS_MAGNIFICATION_REACHABLE_STATE_DISPLACEMENT (120 lines); note that
  MONOTONE_HYPERPLANE_BIDIRECTIONAL_ADAPTIVE_SPRINKLING (round 29, 124 lines) is now a prerequisite of the
  audited round 30 (definition of a strip probe) and deserves priority); 29. Then re-audits (item 5 next).

- Run 252 (2026-12-15, start 15:21 UTC): rows 31av (MONOTONE_HYPERPLANE_BIDIRECTIONAL_ADAPTIVE_SPRINKLING, round 29:
  the prerequisite of round 30 named by run 251) and 31aw (HARDNESS_MAGNIFICATION_QUERY_TRANSCRIPT_OWF_EQUIVALENCE,
  round 56). Both: second AI audit: no gap found; five MINOR each; no GAP, no ERROR. Round 29: Sections 1 to 4
  and 6 conditional only on the round-22/23 matrix hypotheses, Section 5 also on Bazzi through round 28; the
  round-20 group-weight theorem is stated for partitions of [r], Section 6 needs it with one ignored coordinate
  (proof reread, covers it). Round 56: Theorem A unconditional; Theorem B conditional on imported cryptographic
  theorems (not read).
  Scripts: audits/scripts/audit_bidirectional_adaptive_sprinkling_pass1.py (6 s; reusable pieces: polynomial
  arithmetic in p for exact shifted-density integrals, make_probe = round-24 strip probe with random monotone
  interior, make_outer / neg_certs for mixed monotone DNF, G_groups for the Section 6 outer function),
  audits/scripts/audit_query_transcript_owf_equivalence_pass1.py (under 1 s; best_adaptive_full = exact optimum
  over adaptive query strategies against a threshold of a random permutation; do not call best_adaptive with
  large H: exact binomials of that size made the first version run for minutes).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair of a
  statement).
  Setup note: add_repo not available; the working copy started detached (git checkout main; fast-forward).
  The research session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run (rules from
  this file's header and the run logs).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: list them with
  for f in proofs/*_CHATGPT.md; do b=$(basename $f .md); [ -f audits/AUDIT_$b.md ] || wc -l $f; done | sort -n;
  17 remain; next are HARDNESS_MAGNIFICATION_REACHABLE_STATE_DISPLACEMENT (120 lines) and
  HARDNESS_MAGNIFICATION_OBDD_STREAMING_JET_SKETCH (121 lines); MONOTONE_SPRINKLING_COMMON_AMORTIZATION_SEPARATOR
  (round 26, 126 lines) and MONOTONE_HYPERPLANE_PROBE_ROBUSTNESS_MINOR_COMPLETION (round 23, 130 lines: source of
  the matrix hypotheses used by rounds 24 to 30) are prerequisites of audited files and deserve priority); 29.
  Then re-audits (item 5 next).

- Run 253 (2026-12-15, start 16:21 UTC): rows 31ax (MONOTONE_HYPERPLANE_PROBE_ROBUSTNESS_MINOR_COMPLETION, round 23:
  source of the round-22/23 matrix hypotheses and of the local cofactor theorem) and 31ay
  (MONOTONE_SPRINKLING_COMMON_AMORTIZATION_SEPARATOR, round 26). Both: second AI audit: no gap found; seven and
  five MINOR; no GAP, no ERROR. Round 23: Sections 1, 3, 4 and Section 2 with ordered completions are
  self-contained given the round-21 lemma; shallow completions conditional on the imported AC0 theorem (not
  read); Section 5 conditional on round 18. Consequence: the block-Toeplitz matrix of round 23, Section 4
  satisfies the matrix hypotheses on which rows 31ao, 31aq, 31ar, 31av are conditional (second AI audit only).
  Round 26: conditional only on those hypotheses and on round 23 (2).
  Scripts: audits/scripts/audit_probe_robustness_minor_completion_pass1.py (150 s, most of it T5b, the
  exhaustive seed enumeration; reusable: toy matrix (1, x) with t = 3, polynomial arithmetic in p, toeplitz,
  block_matrix), audits/scripts/audit_common_amortization_separator_pass1.py (3 s; reusable: random_dag,
  evaluate with cut vertices, components, expect = exact unconditioned expectation on the toy matrix with p
  integrated).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair).
  Setup note: add_repo not available; working copy started detached (git checkout main). The research session
  pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: same listing command as in run 252; 15 remain; next are
  HARDNESS_MAGNIFICATION_REACHABLE_STATE_DISPLACEMENT (120 lines), HARDNESS_MAGNIFICATION_OBDD_STREAMING_JET_SKETCH
  (121 lines), HARDNESS_MAGNIFICATION_GLOBAL_LOCAL_GAP_CONSTRUCTIVE_DISJ (123 lines)); 29. Then re-audits (item 5
  next).
- Run 254 (2026-12-15, start 17:21 UTC): rows 31az (HARDNESS_MAGNIFICATION_REACHABLE_STATE_DISPLACEMENT, round 46)
  and 31ba (HARDNESS_MAGNIFICATION_OBDD_STREAMING_JET_SKETCH, round 52). Both: second AI audit: no gap found;
  six MINOR each; no GAP, no ERROR. Round 46: Sections 2 to 4 self-contained ((3) rederived without round 45);
  Section 6 conditional on Boppana and Braverman (not read); Section 5 (literature assessment) not audited.
  Round 52: Theorems A, D, E, Lemma C, Section 6 self-contained and confirmed exactly over Q; Theorem B
  conditional on Shpilka-Volkovich 5.9 and Minahan-Volkovich 1, 2 (not read). Lemma C does not need
  characteristic zero.
  Scripts: audits/scripts/audit_reachable_state_displacement_pass1.py (4 s; reusable: toy measure ANF degree
  with hash-keyed representatives, exact hybrid influence), audits/scripts/audit_obdd_streaming_jet_sketch_pass1.py
  (6 s; reusable: random_obdd, coeffs, Jets, cut_rank, H_matrix, reconstruct (Theorem E), algorithm1, rank_q).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair).
  Setup note: add_repo not available; working copy started detached (git checkout main, pull). The research
  session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: same listing command as in run 252; 13 remain; next is
  HARDNESS_MAGNIFICATION_GLOBAL_LOCAL_GAP_CONSTRUCTIVE_DISJ (123 lines)); 29. Then re-audits (item 5 next).
- Run 255 (2026-12-15, start 18:21 UTC): rows 31bb (HARDNESS_MAGNIFICATION_GLOBAL_LOCAL_GAP_CONSTRUCTIVE_DISJ, round 50)
  and 31bc (HARDNESS_MAGNIFICATION_FULL_MERGE_CIRCULARITY, round 45). Both: second AI audit: no gap found;
  six MINOR each; no GAP, no ERROR. Round 50: Theorems A, B, C, Proposition F and the prefix trie are
  self-contained; Theorems D, E are conditional on the resource bounds (time M poly(n,s), space poly(n,s))
  of the online merge on a one-pass machine, not rechecked; literature statements (HLO, CJSW) not opened.
  Round 45: Theorems A, B, choice invariance and the union trap self-contained; Sections 2, 3 (literature
  tables) not audited.
  Scripts: audits/scripts/audit_toy_circuits.py (reusable: easy_by_size(nv, s) = all functions of circuit
  size <= s over {AND, OR, NOT} by exhaustive DAG enumeration, fine up to nv = 5, s = 3),
  audits/scripts/audit_global_local_gap_pass1.py (0.5 s), audits/scripts/audit_full_merge_circularity_pass1.py
  (1.3 s; reusable: build_tree, run (merge tree with arbitrary valid representatives)).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair).
  Setup note: add_repo not available; working copy started detached (git checkout main, pull). The research
  session pushed nothing since 2026-12-14 12:00 UTC. MASTER.md not reread in this run.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: same listing command as in run 252; 11 remain; next are
  HARDNESS_MAGNIFICATION_SECRET_SHARING_MASK_LEAKAGE (135 lines),
  HARDNESS_MAGNIFICATION_CORE_AUDIT_EXACT_BOOLEAN_SYNTHESIS (136 lines)); 29. Then re-audits (item 5 next).

- Run 256 (2026-12-15, start 19:21 UTC): rows 31bd (HARDNESS_MAGNIFICATION_SECRET_SHARING_MASK_LEAKAGE, round 48)
  and 31be (HARDNESS_MAGNIFICATION_CORE_AUDIT_EXACT_BOOLEAN_SYNTHESIS, round 61). Both: second AI audit: no gap
  found; five and six MINOR; no GAP, no ERROR. Round 48: Lemma A, Theorem C, Section 5, Propositions D, E are
  self-contained inside the abstraction of Section 2; Theorem B is conditional on the parameter regime and on
  the form of the decoder of Hirahara TR22-119 Lemma 8.1, both taken as quoted (no paper opened); Proposition D
  needs design sets shared by all formulas (with per-formula designs the count is nu t and the cost is not
  o(lambda / log lambda)). Round 61: Theorems B, C and the nonadaptive control checked; Lemma A (PIT) by
  reasoning only; the note's assessments of rounds 53, 58, 60 not audited.
  Scripts: audits/scripts/audit_secret_sharing_mask_leakage_pass1.py (12 s; reusable: recover = syndrome decoder
  from a membership oracle, set_partitions), audits/scripts/audit_core_audit_exact_boolean_synthesis_pass1.py
  (17 s; reusable: family(d) = matrix A and forms y_i of Theorem C, mobius, matchings, v3 = formula (1) by
  enumeration of bivectors for n = 3; n = 4 needs a smarter enumeration).
  Auditor revisions appended to both files. No entry in AUDIT.md / CHANGELOG.md (no GAP, ERROR or repair).
  Setup note: add_repo not available; working copy started detached (git checkout main, fast-forward). All
  53 commits visible in this shallow clone (since 2026-12-14 18:27 UTC) are auditor commits, so the research
  session pushed nothing in that window (earlier dates not checked in this run). MASTER.md not reread in this run.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (ChatGPT notes without any audit, shortest first: same listing command as in run 252; 9 remain; next is
  HARDNESS_MAGNIFICATION_OBDD_DETERMINISTIC_BALANCED_MERGE (round 53, 136 lines; long proofs: take it alone
  and implement Lemma A of round 61 with it), then UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER
  (140 lines)); 29. Then re-audits (item 5 next).
- Run 257 (2026-12-15, start 20:21 UTC): row 31bf (HARDNESS_MAGNIFICATION_OBDD_DETERMINISTIC_BALANCED_MERGE,
  round 53), taken alone as planned. No gap found, seven MINOR; the deterministic theorem is conditional on a
  whitebox identity test for constant sums of ROABPs (GKST 3.2 not read: fetch refused, PROVENANCE_REQUIRED;
  or round 61 Lemma A, proof checked and implemented, needs padding to a common variable set). Scripts:
  audits/scripts/audit_obdd_deterministic_balanced_merge_pass1.py (11 s; reusable: Term = ROABP with Boolean
  layer values, restrict, concat, lemma_a, lemma_b, theorem_c, theorem_d, random_obdd, cut_rank, min_width by
  subset DP), audits/scripts/audit_obdd_deterministic_balanced_merge_pit.py (1 s; reusable: pit = round-61
  identity test, dsum, in_order). This also settles the round-53 assessment left open in row 31be (points 1 to 6
  of round 61 Section 2 agree with this pass). Auditor revision appended. No entry in AUDIT.md / CHANGELOG.md.
  Setup note: add_repo not available; the working copy was already on main and up to date. No research commit
  since run 256. MASTER.md: status definitions and update rules reread only.
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (8 remain by the file test; next UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER (140 lines), then
  HARDNESS_MAGNIFICATION_DISJ_QUANTIFIER_AND_FAST_FORWARD (146 lines)); 29. Then re-audits (item 5 next).
- Run 258 (2026-12-15, start 21:21 UTC): rows 31bg (UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER,
  round 74) and 31bh (HARDNESS_MAGNIFICATION_DISJ_QUANTIFIER_AND_FAST_FORWARD, round 51). No gap found in
  either, five MINOR each. Round 74: Lemma B and Theorem C conditional on Reingold, Steinke, Vadhan Theorem
  7.1 (arXiv:1306.3004 not read: fetch refused again, PROVENANCE_REQUIRED, do not spend time retrying);
  the sampler is asymptotic only (n >= 2^240 with constants 1). Round 51: Lemma 1, Theorems A, B, E by
  reasoning only. Scripts: audits/scripts/audit_uniform_sym_count_cut_rank_cauchy_pass1.py (1.5 s; reusable:
  rank over Q, evalmat for cut matrices with fixed bits, mobius, cauchy(n), GF(2^m) mul and trace),
  audits/scripts/audit_disj_quantifier_fast_forward_pass1.py (0.3 s; reusable: bitmask F_2 matrices,
  layered OBDDs with arbitrary order, P_X fast-forwarding, cnf_obdds = Lemma 2 reduction). Auditor
  revisions appended to both notes. No entry in AUDIT.md / CHANGELOG.md. Setup note: add_repo not needed;
  the working copy started on a detached HEAD equal to origin/main, checked out main. No research commit
  since run 257. MASTER.md not reread this run (rules taken from the run-257 log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (6 remain by the file test; next UNIFORM_ACC_BLOCK_MODULE_AND_QUADRATIC_ISOTROPIC_FIBERS (148 lines), then
  UNIFORM_ACC_GATEWISE_SPARSE_MOD_LOW_WEIGHT_SAMPLING (149 lines)); 29. Then re-audits (item 5 next).
- Run 259 (2026-12-15, start 22:21 UTC): rows 31bi (UNIFORM_ACC_BLOCK_MODULE_AND_QUADRATIC_ISOTROPIC_FIBERS,
  round 72) and 31bj (UNIFORM_ACC_GATEWISE_SPARSE_MOD_LOW_WEIGHT_SAMPLING, round 76). No gap found in either,
  six MINOR each; no GAP, no ERROR. Round 72: conditional on Santhanam Theorems 21, 42 (not opened); Theorem C
  confirmed exhaustively for n = 16, 18 with a control showing that the second-stage space must depend on the
  coset; Theorem B invariance over Z_6 with control; one wording slip ('increases cardinality by at least two'
  means 'doubles'). Round 76: Lemmas A, B, Theorems C, D self-contained; only the uniform consequence rests on
  Santhanam Theorem 21; Theorem D in fact covers every nonzero member of the class and is asymptotic only
  (n >= 2^100 with constants 1). Scripts: audits/scripts/audit_uniform_acc_block_module_quadratic_fibers_pass1.py
  (6 s; reusable: nullvec over F_2 with bitmasks, two-stage isotropic partition u2, block signature pairing),
  audits/scripts/audit_uniform_acc_gatewise_sparse_low_weight_pass1.py (2 s; reusable: GF(p^k) with tables,
  rank_profile and max_min_weight = largest t such that a nonzero function of a span vanishes below weight t,
  explicit Lemma B expansion). Auditor revisions appended to both notes. No entry in AUDIT.md / CHANGELOG.md.
  Setup note: add_repo not available; the working copy started on a detached HEAD equal to origin/main, checked
  out main. No research commit since run 258. MASTER.md not reread this run (rules taken from the run log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31
  (4 remain by the file test; next UNIFORM_SYM_SAMPLING_LOCAL_DIFFERENCES_AND_COUNTING_BARRIER (150 lines), then
  UNIFORM_ACC_SAMPLING_SPARSE_HITTING_AND_SWAP_RESTRICTIONS (round 71, 159 lines; rows 31bi and earlier lean on
  its Section 5 mask), then BARRIER_ATLAS (196), HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION
  (307, take it alone)); 29. Then re-audits (item 5 next).
- 2026-12-15, run 260: item 31, rows 31bk (UNIFORM_SYM_SAMPLING_LOCAL_DIFFERENCES_AND_COUNTING_BARRIER, round 73)
  and 31bl (UNIFORM_ACC_SAMPLING_SPARSE_HITTING_AND_SWAP_RESTRICTIONS, round 71). No GAP or ERROR; seven MINOR
  each (remarks only, no statement changed). Round 73: Proposition B, Theorems C, D self-contained; Theorem A
  conditional on round 71 Theorem A and on the cited uniform SYM+ compilation. Round 71: Theorems A, B
  self-contained; Theorem C conditional on Santhanam Theorem 42 exactly in the form quoted by the note
  (nonuniform families, all sufficiently large lengths), Corollary D also on Theorem 21. A fetch of Santhanam's
  paper (Dagstuhl PDF, ECCC TR23-028) was attempted through the web-fetch agent and refused (permission request
  unanswered in an unattended run): do not retry in unattended runs; this is the main item for a human or for
  a session with web access, since rows 31bi, 31bj, 31bk, 31bl and round 75/76 rows all lean on Theorems 21, 42.
  Scripts: audits/scripts/audit_uniform_sym_local_differences_pass1.py (5 s; reusable: literal local-difference
  sampler with exact output distribution, GF(8) polynomial mask), audits/scripts/audit_uniform_acc_sparse_hitting_swap_pass1.py
  (2 s; reusable: adversarial slot allocation `alloc`, signature fibers, GF(16) mask). Auditor revisions appended
  to both notes. No entry in AUDIT.md / CHANGELOG.md. Setup note: add_repo not available; detached HEAD at
  origin/main, checked out main and pulled. No research commit since run 259. MASTER.md not reread this run
  (rules taken from the run log). Next (rows still "no", in table order): 26c-5 (only if rounds after 1805
  exist); 26c-42 (as before); 31 (2 ChatGPT notes remain by the file test: BARRIER_ATLAS (196 lines), then
  HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION (307, take it alone)); 29. Then re-audits
  (item 5 next).
- 2026-12-16, run 261 (start 00:21 UTC): item 31, row 31bm (BARRIER_ATLAS_CHATGPT, 196 lines). ONE file this run: the
  next one (HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION, 307 lines) is marked "take it alone".
  No GAP, no ERROR, five MINOR (remarks only). The note's only argument (Sections 1, 2: Williams-type lower bounds
  survive arbitrary gates of fan-in (log n)^c) holds; the final statement is conditional on the cited Murray, Williams
  lower bound, and the audit file gives a black-box derivation from its fixed (k, d, m) form (MINOR 4), so the
  link-by-link reconstruction (checked by reasoning only, papers not opened) is not load-bearing. Section 3 anchors:
  the working copy is a SHALLOW clone (50 commits), `git cat-file` reports old hashes as missing; resolve them with
  `gh api repos/JihuiTanUchicago/math-research/commits/<hash>` (all 33 exist). Script:
  audits/scripts/audit_barrier_atlas_pass1.py (0.3 s; reusable: random constant-depth circuits with MOD_m and
  arbitrary local gates, DNF compilation to a flat gate list with depth map). Auditor revision appended to the note.
  No entry in AUDIT.md / CHANGELOG.md. Setup note: add_repo not available; detached HEAD at origin/main, checked out
  main and pulled. No research commit since run 260. MASTER.md not reread this run (rules taken from the run log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 31 (last
  ChatGPT note by the file test: HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION, 307 lines, alone);
  29. Then re-audits (item 5 next).
- 2026-12-18, run 262 (start 03:21 UTC): item 31, row 31bn (HARDNESS_MAGNIFICATION_STREAMING_ROABP_MANUSCRIPT_IMPLEMENTATION_CHATGPT,
  round 62, 307 lines, alone as planned). No GAP, no ERROR, six MINOR (remarks and test coverage, no statement changed).
  All of Lemmas 1 to 3, Theorems 4, 5 rederived; the appendix runs under node (/opt/node22/bin/node is present in the
  container) and reproduces the JSON byte for byte. Script: audits/scripts/audit_streaming_roabp_manuscript_pass1.py
  (20 s; reusable: `LB` incremental F_2 basis with combination masks, `nisan` minimal ROABP of a function in a given
  order, cross-order identity test `pit`, `halving` order search, full stream pipeline). Auditor revision appended to
  the note. No entry in AUDIT.md / CHANGELOG.md. This note supplies, with proof and implementation, the whitebox
  identity test on which row 31bf (round 53) was conditional. Setup note: add_repo not available; detached HEAD at
  origin/main, checked out main and pulled. No research commit since run 261 (last research activity predates
  2026-12-15). MASTER.md audit rules reread by grep only.
  ITEM 31 IS NOW COMPLETE by the file test (every proofs/*_CHATGPT.md has an audits/AUDIT_<name>.md).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist); 26c-42 (as before); 29
  (papers/upper_bounds_Qp.tex against the R034 generalization notes). Then re-audits (item 5 next).
- 2026-12-18, run 263 (start 04:21 UTC): item 29, papers/upper_bounds_Qp.tex (465 lines, whole manuscript, ONE item this run). Verdict: gap
  repaired. Upper bounds (Theorems 1, 3, 4, Proposition 2): no gap found; LB34, the saving of Theorem 1 and the five-row
  gadget totals built literally from the text and expanded. Section 5: the findings of runs 26, 30, 31 on the notes had NOT
  been carried into the manuscript: Theorem 10 (thm:mixed) unit clause false for l in {x, y}; Theorem 11 (thm:mixed2) 'exactly
  four families' false for L = {x, y}; proof of Theorem 9 (thm:mono) has the false 'Groups U, V' sentence; final summary
  sentence 'mixed case open (computations: at most 1)' stale and false for harmonic lambda. All row bounds are true. Six
  bracketed auditor notes in the .tex (each preceded by a comment line) and a comment block after \end{document}; PDF not
  rebuilt. Script: audits/scripts/audit_upper_bounds_Qp_tex_pass1.py (A, B, C under 1 s; S 3 min; reusable: `Alg` bitmask
  exterior algebra with `residual` = x-degree-two residual against Q_p, `Cls` orbit classes of cubic monomials with class
  vectors E(t, quad), `analyse` = covered rows and unit classes of one orbit product). Entries appended to AUDIT.md and
  CHANGELOG.md (gap repaired). Setup note: add_repo not available; detached HEAD at origin/main, checked out main and pulled.
  No research commit since run 262. MASTER.md not reread this run (rules taken from the run log).
  Next (rows still "no", in table order): 26c-5 (only if rounds after 1805 exist; its remaining listed pieces: SLICE_STRENGTH_FQ
  from line 940 if not covered by later rows, check before starting); 26c-42 (as before). ITEM 29 IS DONE. Then re-audits:
  (a) files modified after their audited commit, (b) oldest audit with a new angle (item 5, FPT_STEP4_ALTERNATIVE, next).
- 2026-12-18, run 264 (start 05:21 UTC): re-audits, rule (b) (no research commit since run 263; rule (a) gives nothing).
  Item 5 (FPT_STEP4_ALTERNATIVE, 125 lines) pass 2 with a new angle: tests that never use P_T, two rounds actually
  executed with explicit coordinates, negative controls. No GAP, no ERROR, one MINOR (remark 3 in the note: a second
  round of the recursion is performed only when log2 n > 80 + 84 D, so in practice there is no round or exactly one).
  Item 6 (FPT_STEP5_EXTENSION, 165 lines) SHORT pass 2: whole file reread, formula (1), X2, X3, soundness and
  completeness rederived by hand; the only new test is the counting bound of Section 5 (exact counts of alternating
  forms by rank). No finding; proof file not modified. Scripts: audits/scripts/audit_fpt_step4alt_pass2.py (1 min;
  reusable: `GF` small binary fields, `round_images` = the three-point map in monomial coordinates, `wedge3_image`,
  `good`), audits/scripts/audit_fpt_step5_pass2.py (10 s; closed formula for alternating matrices of given rank).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md. Setup note: add_repo not available; detached HEAD at
  origin/main, checked out main and reset to origin/main. MASTER.md not reread this run (rules taken from the run log).
  Lesson (run 264): write the expected value of a negative control from the mathematics before running it (first
  draft expected 20 of 20 failures where the truth is (7/8)^3).
  Next: rows still "no" as before (26c-5 only if rounds after 1805 exist; 26c-42 as before). Re-audits, rule (b):
  item 7 (papers/fpt_theorem.tex) next. Suggested angle that is still missing for R008 as a whole: an end-to-end toy
  run of steps 1 to 5 (t = 1, small n, planted product, real greedy centers); reserve one whole run for it.
  The file test of row 31 also lists non-ChatGPT files without an audits/AUDIT_<name>.md (REVIEW_*, STATUS_*,
  SUBMISSION_* are records; INVARIANT_LOWER_BOUND, LEMMA_F_PROOF_CLAUDE, Q3_CASE_54, JOINT_MILESTONE_B,
  papers/clique_threshold_depth2.tex are covered by audit files with other names: check the rows before starting one).
- 2026-12-18, run 265 (start 06:21 UTC): re-audits, rule (b) (no research commit since run 264; rule (a) gives nothing).
  Item 7 (papers/fpt_theorem.tex, 463 lines) pass 2: whole file reread; new angle = independent planted implementation of
  Sections 4, 6 and of step 2 (a) to (c) with a NON-injective projection and a non-coordinate complement X; the proof of
  Prop. 10 run as an algorithm (129 gauge steps); 324 of 324 good instances rebuild the planted tuple; controls (wrong e_1:
  320 of 320 rejected; pi killing a support vector: 100 of 100 rejected). No finding; paper not modified; compiles.
  Item 8 (FPT_STEP4_PROJECTION.md, 179 lines) pass 2: whole file reread, P0 to P3 rederived; formal test in the regime
  N >= n + 1 with collisions in R (362 targets, N' up to 7), claim (ii) on all triples of R. No finding; file not modified.
  Scripts: audits/scripts/audit_fpt_paper_pass2.py (21 s; reusable: `algorithm_step2` = steps (a) to (c) in adapted
  coordinates, `gauge_reduce`, `adapted_basis` + `inv_images` + `apply_map` for an honest change of basis, `Jcols`),
  audits/scripts/audit_fpt_step4_projection_pass2.py (2 s; F2[alpha] as Python ints, `clmul`, `det` by permutations).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md. Setup note: add_repo not available; detached HEAD at
  origin/main, checked out main at origin/main. MASTER.md status rules reread by grep only. Shallow clone (50 commits):
  old audited hashes are not reachable, compare blobs instead.
  Lesson (run 265, same as 264, repeated because it happened again): a negative control "B <= n breaks omega" was written
  without computing omega first; it did not fail (B > n is sufficient, not necessary). Derive the control by hand first.
  Next: rows still "no" as before (26c-5 only if rounds after 1805 exist; 26c-42 as before). Re-audits, rule (b):
  item 9 (HALF_DIMENSION.md, R004: rederive H4 from scratch; non-Lagrangian configuration r = 2, n = 10), then item 10.
  Still missing for R008: a true end-to-end toy run (greedy centers with scaled thresholds + enumeration); the pieces exist
  (audit_fpt_step1_pass2.py, audit_fpt_paper_pass2.py); reserve one whole run.
- 2026-12-18, run 266 (start 07:21 UTC): re-audits, rule (b) (no research commit since run 265; rule (a) gives nothing).
  Item 9 (HALF_DIMENSION.md, 175 lines) pass 2: whole file reread, H1 to H4 and the theorem rederived; new tests: the
  logical core of H4 (ii) to (iv) without rank threshold on all r-dimensional U'' of the support (n = 6, 65 000
  subspaces, r <= 3), and the non-Lagrangian configuration r = 2 via "c3 c4 = Q implies c3 Q = 0": kernel of c -> cQ is
  exactly <c1, c2> on 22 high-rank pencils (n = 10 to 12). No finding; file not modified.
  Item 10 (RANK_GAP_DECODING.md, 113 lines) pass 2: whole file reread, Claims 1 to 4 rederived; t = 1 instances with
  rank exactly R + 2 (n = 28, 30) decoded by the pass-1 implementation. No finding; file not modified.
  Scripts: audits/scripts/audit_half_dimension_pass2.py (7 s; reusable: `kernel` with combination tags, `partB` =
  kernel of multiplication by a quartic on Lambda^2 V), audits/scripts/audit_rank_gap_decoding_pass2.py (2 s; loads the
  pass-1 script by exec without its runs; `low_rank_form` = alternating form of prescribed rank).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md. Setup note: add_repo not available; detached HEAD at
  origin/main, checked out main and pulled. MASTER.md not reread (rules from the run log).
  Next: rows still "no" as before (26c-5 only if rounds after 1805 exist; 26c-42 as before). Re-audits, rule (b):
  item 11 (LOW_RANK_REPRESENTATIVE.md), then item 12 (KERNEL_SUPPORT_RANK.md). Still missing for R008: end-to-end toy run.
- 2026-12-18, run 267 (start 08:21 UTC): re-audits, rule (b) (no research commit since run 266; rule (a) gives nothing).
  Item 11 (LOW_RANK_REPRESENTATIVE.md, 86 lines) pass 2: whole file reread, proof rederived; new angle = independent second
  implementation of the exhaustive search for (T), r = 4 (other echelon convention, other membership test): 0 subspaces of
  dimension 7, 7805 of dimension 6 by both implementations, planted control found. No finding; file not modified. The cited
  papers could not be fetched (permission not answered in an unattended run): do not spend time on this again, it needs a human.
  Item 12 (KERNEL_SUPPORT_RANK.md, 85 lines) pass 2: whole file reread, chain rederived from the explicit R001; s = 2 kernel
  elements from the null space of mu at n = 5 and from an explicit family at n = 8. No finding; file not modified.
  Scripts: audits/scripts/audit_T_affine_nonsingular_pass2.c (about 2 min per r = 4 run; third argument 1 = planted control),
  audits/scripts/audit_kernel_support_rank_pass2.py (5 s; reusable: `contract`, `ev`, `symplectic` = decomposition of a form
  into x ^ y terms, `brank`, normal form of an alternating tensor on a 4-dimensional U, family A2 = xy, B1 = xc+yd,
  A1 = xa+yb+cd, B2 = ad+bc+xe+yf).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md. Setup note: add_repo not available; detached HEAD at
  origin/main, checked out main and pulled. MASTER.md not reread (rules from the run log).
  Next: rows still "no" as before (26c-5 only if rounds after 1805 exist; 26c-42 as before). Re-audits, rule (b):
  item 13 (ADDITIVITY_HIGH_RANK.md), then item 14 (PROBE_GADGET.md). Still missing for R008: end-to-end toy run.
- 2026-12-18, run 268 (start 09:21 UTC): re-audits, rule (b) (no research commit since run 267; rule (a) gives nothing).
  Item 13 (ADDITIVITY_HIGH_RANK.md, 131 lines) pass 2: whole file reread; theorem obtained a second way from R029 with
  A_i = 0 (so R >= 8(t_X+2s)^2 suffices); route through R004 / H4 tried, gives no linear threshold (recorded, not a defect);
  Remark 3 compared with R006_SHARP_FORCING.md Section 3: one stale sentence annotated (MINOR). Auditor revision, pass 2,
  appended to the proof file. Item 14 (PROBE_GADGET.md, 173 lines) pass 2: whole file reread, item 2 rederived, Steps 3 and 4
  executed as an algorithm on non-minimal lifts, Step 1 at rank 4 to 12, four quoting files compared. No finding; file not
  modified. Script: audits/scripts/audit_probe_gadget_additivity_pass2.py (5 s; reusable: class `Alg` (2-forms as bitmasks
  over pairs, alternating tensors on Lambda^2 V as F2 matrices, `wedge`, `mu`, `rank2`), `kernel_elements` (three families
  in ker mu), `coords` = change of basis of an alternating tensor, GF(2) `inverse` / `matmul`).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup note: add_repo not
  available; detached HEAD at origin/main, checked out main and pulled. MASTER.md not reread (rules from the run log).
  Next: rows still "no" as before (26c-5 only if rounds after 1805 exist; 26c-42 as before). Re-audits, rule (b):
  item 15 (DIRECT_SUM_2C5.md sections 2 to 3), then item 16. Still missing for R008: end-to-end toy run.

- 2026-12-18, run 269 (start 10:21 UTC): re-audits, rule (b) (no research commit since run 268; rule (a) gives nothing).
  Items 15 and 16 (DIRECT_SUM_2C5.md, 291 lines, whole file reread), pass 3, one new angle for both: Lemmas 3.2 (r = 7, 8),
  3.4, 3.5 implemented as existence tests from the statements (audits/scripts/audit_2c5_p3_*.py, no author code), validated
  on planted decompositions (Pluecker type and monomial-swap type) with controls, then run on 2 C5. Reproduced: row (2,2,3)
  (168 killers x 127 directions, 0 admissible); row (3,4,0) completely (5 representatives x 7,291 killers x 127 directions:
  cover 1,791 pairs with 180,788 admissible (u, B), each non-cover representative 5 pairs with 21,504 each; all 610,868
  fail Lemma 3.5); section 7: on each of the 45 pairs all nondegenerate first-order solutions enumerated (3,072 / 286,720 /
  by classes for the pair with dim ker P = 24) and the number passing Lemma 3.4 equals the author's (total 1,196).
  No GAP, no ERROR. Two MINOR, clarified in an auditor revision of the proof file (Lemma 3.5 is vacuous when C(u) = 0,
  which does not occur for (3,4,0); the count 266,804 uses one four-vertex killer per non-cover representative).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup note: add_repo not
  available; detached HEAD at origin/main, checked out main. MASTER.md not reread (rules from the run log). The author's
  r274c.py was executed once only to print the generators of the nine killers of section 7 and the cubic T0.
  Reusable: audit_2c5_p3_lib.py (`adapt` = change of variables making given forms variables, `graded` = forced quadrics
  and tau, `second_order_r8`), audit_2c5_p3_fo223.py (`first_order_r7`), audit_2c5_p3_so340.py (`second_order_r7`).
  Next: rows still "no" as before (26c-5 only if rounds after 1805 exist; 26c-42 as before). Re-audits, rule (b): the
  oldest single-pass rows are 1 to 4 (2026-11-30): item 1 (BASIC_IDENTITIES.md), item 2 (DIVIDED_POWER_BOUND.md), then
  3 and 4; then rows 17 onward. For R025 the most useful remaining work is the exact instances (see row 16).

- 2026-12-18, run 270 (start 11:21 UTC): re-audits, rule (b) (no research commit since run 269; rule (a) gives nothing).
  Correction of the "Next" line of run 269: rows 1 to 4 are NOT single-pass (rows 1-p2 to 4-p2, runs 158 and 159). The
  oldest single-pass rows are 17 to 22c (2026-11-30). This run: items 17, 18, 19 (COUNTING_CUT_LIFT.md 73 lines,
  CNF_CUT_OVERLAP.md 67 lines, CONDITIONED_CONTRACTION.md 73 lines; each reread completely), pass 2, new angles.
  Item 17: the open question of pass 1 answered with a proof (truncation modulo 2^p is sharp on the inner-product matrix:
  conjugation by the unimodular subset-incidence matrix and an odd determinant), confirmed by the Smith normal form for
  r <= 5 and an exhaustive search modulo 4 at r = 2; proposition appended to the proof file. Item 18: tightness of the
  first-moment bound, rank against the number of indexed terms; file not modified. Item 19: conditioning algorithm
  reimplemented, selector search, exact treewidth (q + 1), comparison of the quoted exponents with
  ETH_CONTRACTION_NOTE.md; two clarifications appended to the proof file.
  No GAP, no ERROR. Two MINOR in item 19 (annotated). Script: audits/scripts/audit_counting_notes_pass2.py (1.7 s;
  reusable: `smith_diag` (Smith normal form over Z), `treewidth` (exact, subset recurrence, n <= 17),
  `conditioned_count`, `indep_sets`, `cut_matrix`).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair of a proof step; the three
  notes have no registry row). Setup note: add_repo not available; detached HEAD at origin/main, checked out main and
  fast-forwarded. MASTER.md not reread (rules from the run log).
  Next: rows still "no" as before (26c-5 only if rounds after 1805 exist; 26c-42 as before). Re-audits, rule (b):
  item 20 (FPT_SUMMARY.md and FPT_REFEREE_NOTES.md), item 21 (papers/paper_I.tex), then 22a, 22b, 22c; then the
  2026-12-04 single-pass rows (23, 24a onward).

- 2026-12-18, run 271 (start 12:21 UTC): re-audits, rule (b) (no research commit since run 270; rule (a) gives nothing).
  Items 20 and 21 (FPT_SUMMARY.md 44 lines, FPT_REFEREE_NOTES.md 50 lines, papers/paper_I.tex 63 lines; each reread
  completely; step files 1, 3, 5 reread, step 4 files and the tex fragments of paper_I not reread), pass 2, new angles.
  Item 20: first scaled end-to-end run of the R008 chain (greedy centers at the true threshold 8t, residual problem,
  gauge reduction, extension systems of step 5, rebuilding and final test), t = 1 at n = 32 and t = 2 at n = 60; the
  skeleton comes from the planted decomposition, the projection is a coordinate projection of a generic instance, the
  enumeration of (e_j) is replaced by the true tuple and perturbed controls. All cases accept and rebuild the planted
  E_j; the gauge move is never needed on generic instances and was exercised on 400 small ones (33 with a kernel).
  Item 21: R019 executed exactly at d = n = 6, t = 1; every element of Lambda^4 F_2^6 has sigma <= 1 (also by hand).
  No GAP, no ERROR, no MINOR; no proof file modified. Scripts: audits/scripts/audit_fpt_end_to_end_scaled.py (3.5 s;
  argument t2: 7 s; reusable: 2-forms as lists of row bitmasks, `elim` / `solve` with combinations, `prod22`, `prod21`,
  `lam2`, `gauge_reduce`, `step5`), audits/scripts/audit_paper_I_pass2.c (gcc -O2, 0.9 s).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md. Setup note: add_repo not available; detached HEAD at
  origin/main, checked out main. MASTER.md not reread (rules from the run log).
  Next: rows still "no" as before (26c-5 only if rounds after 1805 exist; 26c-42 as before). Re-audits, rule (b):
  22a, 22b, 22c; then the 2026-12-04 single-pass rows (23, 24a onward).
- 2026-12-18, run 272: re-audit rule (b), rows 22a and 22b, pass 2 with new angles. proofs/R006_SHARP_FORCING.md:
  sections 1 to 7 rederived; smallest case t = 1, s = 0, r = 1 by hand; section 2 at a = 1 exhaustive in dimension 6 to 8
  (bound attained); arithmetic of sections 6, 7 for t <= 400. proofs/R007_LINEAR_HARDNESS.md: sections 1 to 5 rederived;
  I_4(U) computed exactly for s = 2 on two one-clause formulas; reduced model of reverse steps 4, 5. No GAP or ERROR.
  No proof file touched. Scripts: audits/scripts/audit_r006_pass2.py (100 s), audits/scripts/audit_r007_pass2.py (1 s).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md. Setup note: add_repo not available; detached HEAD at
  origin/main, checked out main. MASTER.md not reread (rules from the run log). No research-session commit among the
  last 50 commits, so rule (a) gave nothing.
  Next: rows still "no" as before (26c-5, 26c-42, 31 as before). Re-audits, rule (b): 22c (HARD02_CLIQUE_HARDNESS.md,
  pass 2: section 4 with K = 2, planted test of section 6); then the 2026-12-04 single-pass rows (23, 24a onward).
- 2026-12-18, run 273 (start 14:21 UTC): re-audits, rule (b) (no research-session commit among the last 60 commits, so
  rule (a) gave nothing). Row 22c, proofs/HARD02_CLIQUE_HARDNESS.md (111 lines, reread completely), pass 2, the two
  angles left by pass 1: section 4 decided exactly at K = 2, L = 5 (TSC decider = two enumerated subspaces and a rank;
  1,320 tensors of formats 2x5x5, 3x5x5 and permutations, 91 NO instances; control with L = 4 fails on its 12 NO
  instances); section 6 reverse chain run on 690 planted decompositions that contain kernel pairs with mixed parts and
  are scrambled by symplectic transvections, probes of section 7 at l = 4t^2 + tp + 1 (t <= 6, n <= 370); kernel bound
  exhaustive at a = 1, dimension 6 to 8. No GAP, no ERROR, no MINOR; proof file not modified.
  Row 23, first file only: proofs/GRAPH_STRENGTH_MOD_IDEAL.md (132 lines, reread completely), pass 2. R031, corollary,
  Lemma C rederived: no gap. MINOR: the sentence "the same outcome for C_7 plus one chord" is true for the chord 0-3
  (reproduced: no product) and false for the chord 0-2 (complement 3-colourable, mr = 2, product exists); annotated in
  the proof file with an "Auditor revision, pass 2". Claim X (open): exact search on the complement of the Moser
  spindle and 15 relatives (7 vertices, K4-free non-3-colourable complements): no product in any, no counterexample.
  Scripts: audits/scripts/audit_hard02_pass2_tsc.c (gcc -O2, 7.5 min; reusable: `tsc` exact decider for budgets <= 2,
  `pad` = section 4 construction for any K, L), audits/scripts/audit_hard02_pass2.py (37 s; reusable: `solve` over F_2
  with int rows, `run` = planted forcing chain), audits/scripts/audit_item23_pass2_export.py + audit_item23_pass2_search.c
  (product table of the annihilator, Gray-code search, 2^25 elements in about 2 min), audit_item23_pass2_family.py.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair of a proof step; the registry
  does not repeat the chord sentence). Setup note: add_repo not available; detached HEAD at origin/main, checked out
  main and fast-forwarded. MASTER.md not reread (rules from the run log). Checklist row 31: the file test now finds an
  audit file for every *_CHATGPT.md note (not rechecked beyond the ROABP file).
  Next: rows still "no" as before (26c-5, 26c-42 as before). Re-audits, rule (b): the other three files of row 23
  (R009_DEFINITION.md 58 lines, Q3_CASE_54.md 150, Q3_STRENGTH_STATUS.md 156; SAT data of the Q3 notes never re-run),
  then 24a onward (2026-12-04 single-pass rows).
- 2026-12-18, run 274 (start 15:21 UTC): re-audits, rule (b), the three remaining files of row 23 (no research-session
  commit in the visible history, so rule (a) gives nothing). proofs/R009_DEFINITION.md pass 2: no gap found; new angle:
  exact decision of "sigma <= 1" for n <= 8 (both factors of a product lie in the annihilator of Q). Result: every
  quartic in n <= 6 variables is a single product; for n = 7, 127 of 300 random quartics are not (witness re-decided
  without the shortcut); so n_min(1) = 7, d(1) >= 7, and the bound n_min(t) <= 4t + 4 is not sharp at t = 1 (MINOR,
  auditor note appended to the proof file, with a hand proof that sigma(x1x2x3x4 + x5x6x7x8) = 2, which makes
  n_min(1) <= 8 independent of R011). proofs/Q3_CASE_54.md and proofs/Q3_STRENGTH_STATUS.md pass 2: no gap found, files
  unchanged; Theorem M step of section 2 tested on 1000 random kernel lifts (0 of 4000 against 190 of 400 in the
  control); four inhomogeneous equations reconfirmed; sections 4, 5 rederived; fact 1 tested as a decision procedure
  at t = 1, n = 7 (24 of 24); D_t values and the rank-count formula checked. Solver data of both notes still not re-run.
  Scripts: audits/scripts/audit_item23_pass2b_nmin.c (1.5 s; reusable: `sigma_le1` exact single-product decider for
  n <= 8), audit_item23_pass2b_q3.py (0.2 s; reusable: `kernel_GG` = all (G, G') with FG + F'G' = 0, `gamma3_top`),
  audit_item23_pass2b_fact1.c (20 s). No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no
  repair). Setup note: add_repo not available; detached HEAD at origin/main, checked out main and fast-forwarded.
  MASTER.md not reread (rules from the run log).
  Second commit of run 274: proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md (row 24a) pass 2: no gap found, file unchanged;
  LB01 induction rederived; LB02 count and upper construction, LB03 six-term projection and both flattening limits,
  LB04 identity with explicit rank(C)/2 products, XOR colour structure, partition parities (1, 7, 1505 and 1, 9, 305)
  and the high-bit recursion all executed (audits/scripts/audit_lb_phase_a_pass2.py, 0.4 s). Wording corrected in
  audits/AUDIT_R009_DEFINITION.md: n_min(t) <= 4t + 4 depends only on the first statement of R011 (audited, item 1).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 24b onward (2026-12-04 single-pass rows;
  24b suggestion of pass 1: exhaustive sigma(zT) >= 2 in dim W = 6, the decider `sigma_le1` of
  audit_item23_pass2b_nmin.c does this directly for n = 7).
- 2026-12-18, run 275 (start 16:21 UTC): re-audits, rule (b) (last research commit ef94e26 of 2026-12-15, so rule (a)
  gives nothing). Row 24b, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md (103 lines, reread completely), pass 2: no gap
  found, file unchanged. New angles: LB05 on decompositions taken from the full kernel of (G_i) -> sum F_i G_i with
  low-rank F_i (t = 2, dim W = 9: 300 of 300; t = 3, dim W = 12: 60 of 60; controls 139 of 296 and 33 of 60); LB06
  with t = 2 and h_gamma(Q_0) = 2 in dim W = 14 (both ideals proper, 6 of 6, controls outside 6 of 6); LB07 by plain
  elimination through n = 23; the pass 1 item "sigma(zT) >= 2 in dim W = 6" is a two-line identity
  (gamma_2(aG + bF) = ab FG = 0) and was also confirmed with the exact decider on 3000 cubics (1572 with
  gamma_2 != 0, none a product; 1428 with gamma_2 = 0, all products: observation, converse not claimed).
  Row 24c-1, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md (90 lines, reread completely), pass 2: no gap found, file
  unchanged. New: lift chain of LB11 on random invariant lifts (p = 3, 5, 7; block rank sum >= p^2, each block rank
  <= rank(H)); LB10 exact counts of perfect matchings for p <= 17; LB08 ranks at m = 18, 24.
  Scripts: audits/scripts/audit_lb_phase_b_pass2.py (3 s; reusable: `gammas` = gamma_j from the definition by a
  layer recursion, `kernel`, `in_span`), audit_lb_phase_b_pass2_t1.c (21 s; shows how to reuse the run 274 decider
  through `#define main` + `#include`), audit_lb_phase_c_01_pass2.py (0.5 s; reusable: `act`, `orbit_sum`, `blocks`,
  `rankH` for lifts in Lambda^2(Lambda^2 V) as sets of pairs of pairs), audit_lb_phase_c_01_pass2.c (18 s).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup note: add_repo not
  available; detached HEAD at origin/main, checked out main and fast-forwarded. MASTER.md not reread (rules from the
  run log). Lessons: do not pipe a long C run through `tail` without `stdbuf -oL` (four minutes lost on p = 19, which
  does not finish in that time); a "control" must itself satisfy the hypotheses it is not testing (a draft control
  for LB11 was not a lift and was removed).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 24c-2 onward (2026-12-04 single-pass rows;
  24c-2 suggestions of pass 1: LB13 over Z/9, Fourier-charge inequality with non-invariant components).
- 2026-12-18, run 276 (start 17:21 UTC): re-audits, rule (b) (last research commit ef94e26 of 2026-12-15, so rule (a)
  gives nothing). Row 24c-2, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md (90 lines, reread completely), pass 2: no gap
  found, file unchanged. LB12, LB13, LB14 rederived by hand. New angles: LB13 outside its hypothesis (Z/9 and F_9
  at N = 81, p = 5, 7 with every fourth form a + mb): kernel dimension 2, the stated kernel and four lifts of rank
  N + 1 in all ten cases, although the printed proof needs p prime (remark only, statement unchanged). LB14: every
  inequality of the chain on 4000 binary decompositions at p = 3 (R = 8 < N occurs), Fourier-charge inequality over
  F_4 on 9000 decompositions with non-invariant components (minimum of sum s_i r_i is 9 = N, tight).
  Row 24c-3, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md (75 lines, reread completely), pass 2: no gap found, file
  unchanged. LB15 steps 1 to 3 and LB16 rederived. New: complete kernel of mu on Lambda^2 S with combination masks,
  proof structure tested on a kernel basis (W-W block in span(J), selected block zero): p = 3 and 5 all 33 spaces,
  p = 7 all 18 spaces with |P| = 2; controls |P| = 3, 4 fail as expected; LB16 ranks for odd p up to 21 including
  composites.
  Scripts: audits/scripts/audit_lb_phase_c_02_pass2.py (2 s; reusable: `run(name, elems, code)` = LB12 identity,
  kernel of mu on Lambda^2 S and lift ranks for any four-column orthogonal array), audit_lb_phase_c_02_pass2_lb14.py
  (1 s; reusable: `rank4` = rank over F_4, `flat`, `charge`), audit_lb_phase_c_03_pass2.py (47 s with argument 7;
  reusable: `lb15(p, part, P, m)` = complete kernel with combination masks and block extraction, `lb16(p)`).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup note: add_repo not
  available; detached HEAD at origin/main, checked out main and fast-forwarded. MASTER.md not reread (rules from the
  run log).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 24c-4 onward (2026-12-04 single-pass rows;
  24c-4 note of pass 1: Z3 runs and walks are not evidence and were not re-run).
- 2026-12-18, run 277 (start 18:21 UTC): re-audits, rule (b) (no research commit since ef94e26 of 2026-12-15, so rule (a)
  gives nothing). Row 24c-4, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md (39 lines, reread completely), pass 2: no gap
  found, file unchanged. New angles: LB17 from the complete kernel of mu on Lambda^2(S0 + E) for all 511 E and the
  three placements (distributions equal to the file); LB18 by direct elimination on H + A^B (exactly 30 kernel elements
  A^B with A in U, all of rank 8 after addition; 3000 samples with D cap U = 0, rank 10).
  Row 24c-5, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md (65 lines, reread completely), pass 2: no gap found, file
  unchanged. The two items pass 1 left open are done: uniqueness step of LB20 exhaustive over 2^28 bivectors (C, 2 s),
  planted / negative controls for the relative one-product solver of LB21. Finite data of pass 1 not recomputed.
  Scripts: audits/scripts/audit_lb_phase_c_04_pass2.py (3 s; reusable: `lb17(P)` = incremental complete kernel for
  S0 + E, `wedge_matrix`, `kernel`), audit_lb_phase_c_05_pass2.c (2 s; Gray-code gamma_2 over all bivectors of F_2^n,
  n <= 8), audit_lb_phase_c_05_pass2.py (1 min; reusable: `solver(n, P, C)` = K_C(P) and the test P in FE + CE,
  `Red.full` canonical remainder).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup note: add_repo not
  available; detached HEAD at origin/main, checked out main and fast-forwarded. MASTER.md not reread (rules from the
  run log). Lessons: a remainder modulo a subspace is linear only after FULL reduction (clear every pivot), a
  leading-bit reduction gave K_C(P) = 0 on planted instances; never enumerate classes of a space before printing its
  dimension (17 minutes lost on 2^22 classes).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 24c-6 onward (2026-12-04 single-pass rows).
- 2026-12-18, run 278 (start 19:21 UTC): re-audits, rule (b) (no research commit since ef94e26 of 2026-12-15, so rule (a)
  gives nothing). Row 24c-6, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md (90 lines, reread completely), pass 2: no gap
  found, file unchanged. New angles: positive control for LB22 and the K_J test (planted rank-six lifts with gamma_2 = 0,
  n = 12; generic lifts and outside planes as negative controls); sigma(Q'') >= 2 of the exceptional plane without
  Theorem M (complete kernel of F -> F Q'', 65,535 quadrics); rank loss under a quotient by a line sampled.
  Row 24c-7, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md (60 lines, reread completely), pass 2: no gap found, file
  unchanged. New angle: the hand step "B inside P_a and the image of B_j is d_j" checked by exact linear algebra on the
  complete solution space of T_a = sum l_j B_j for all 1029 pairs (a, L_a); LB26 first paragraph on the rank-eight
  witness and on 60 random lifts with a control. Enumerations of pass 1 not recomputed.
  Scripts: audits/scripts/audit_lb_phase_c_06_pass2.py (7 s; reusable: `K_J(n, Q, A, B)`, `Q_in_mu`, `planted(family)`,
  `kernel` with combination masks), audit_lb_phase_c_07_pass2.py (1 s; reusable: `quotient_map(L)` = image in the
  exterior algebra of W / L, `solve(cols, target)` = particular solution and kernel).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup note: add_repo not
  available; detached HEAD at origin/main, checked out main and reset to origin/main. MASTER.md not reread (rules from
  the run log). Lesson: a planted control can be vacuous (family 2 of the C_06 script has Q A B = 0 for every plane);
  print the dimension histogram of the tested object so that this is visible.
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 24c-8 onward (2026-12-04 single-pass rows;
  24c-8 note of pass 1: positive control for the Step 3 test).
- 2026-12-18, run 279 (start 20:21 UTC): re-audits, rule (b) (no research commit since ef94e26 of 2026-12-15, so rule (a)
  gives nothing). Row 24c-8, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md (72 lines, reread completely), pass 2: no gap
  found, file unchanged. LB27 rederived without quoting Theorem M (gamma_3 of the x0-coefficient vanishes term by
  term). The two items pass 1 left open are done: positive control for the Step 3 membership routine (planted
  l F0' + m G0', 100800 of 100800; the lowest-bit reduction used there is a correct membership test, pivot matrix
  unitriangular) and the unused count 3624250608 (two XOR convolutions). New angle: Step 3 decided a second time in
  Lambda^3 W without quotients for 7782 records x 7 slices, all verdicts equal to the C program.
  Row 24c-9, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md (84 lines, reread completely), pass 2: no gap found, file
  unchanged. Hand steps of LB29 (three subcases, exceptional pencil), LB30, LB31 rederived. New: LB29 on pencils not
  taken from the block family (complete solution spaces, sampled when large): 455,848 independent quadruples, support
  at most 8 (attained), always an element of rank at most 4; LB30 proof identity exact on random lifts with Q != 0.
  LB29 case 2 remains conditional on the cited classification (sources still unread).
  Scripts: audits/scripts/audit_lb_phase_c_08_pass2.c (71 s; copy of the pass 1 program with REC dump, convolution
  count and planted controls), audit_lb_phase_c_08_pass2.py (1.4 s; reusable: `add` / `member` highest-bit basis,
  quotient-free membership in Lambda^3 of 9 variables), audit_lb_phase_c_09_pass2.py (1 min; reusable:
  `study(F, D, tag)` = complete syzygies FG + DE = 0 of a pencil in 9 variables modulo trivial ones with rank /
  support checks, `kernel` with combination masks, `gam(Q, L)` layer recursion, LB30 shape loop).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup note: add_repo not
  available; detached HEAD at origin/main, checked out main and reset to origin/main. MASTER.md not reread (rules from
  the run log).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 24c-10 onward (2026-12-04 single-pass rows;
  24c-10 notes of pass 1: graph stage for the 8707 records and the 7616 final systems not reproduced (needs C),
  positive control for the final system; the file had a repaired gap, so reread the auditor revision first).
- 2026-12-18, run 280 (start 21:21 UTC): re-audits, rule (b) (no research commit since ef94e26 of 2026-12-15, so rule (a)
  gives nothing). Three rows.
  Row 24c-10, proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md (103 lines, reread completely), pass 2: no gap found, file
  unchanged. The two items pass 1 left open are done: the graph stage of LB33 for the four-dimensional projected spaces
  reproduced by an independent script on ALL 30085 records without the joint prefilter (280 jointly compatible triples
  in 52 (space, h) records, 6 orbits / 270 pairs, 952 graph lifts, 7616 final systems all inconsistent; restricted to
  the 8707 prefilter records: 12786 + 4, 1362944 + 8192, 47096, as in the archive once the dimension-three record is
  added), with assertions in W coordinates on every lift and 120 planted positive controls of the final solver.
  Row 25a, proofs/R034_GENERALIZATION_01.md (reread completely), pass 2: no gap found, file unchanged. Second
  implementation; identity (1) and two-row variant for every odd modulus 3..33, all r, s; identity (1) fails for even
  modulus exactly through J (two-row variant holds there); decomposition and count for odd n up to 61 and n = 101;
  lift half-rank reproduced (p = 5..31).
  Row 25b-1, proofs/R034_GENERALIZATION_CLAUDE_01.md sections 1 to 4 (reread completely), pass 2: no gap found, file
  unchanged. All three rows of the section 4 table reproduced by an independent C program (30 s per row); rows 1 and 3
  also by re-running r351.c (pass 1 had re-run row 2 only).
  Scripts: audits/scripts/audit_lb_phase_c_10_pass2.py (13 s on 2 cores; reusable: `work` = graph stage per orbit
  representative, `final_setup` / `final_consistent` = embedding K -> L in W and the degree-one system; optional
  argument = cover-survivors.txt of cover.cpp, input made from `audit_lb_phase_c_10.py dump F` by inserting the
  column 7 after the orbit size and dropping the last three columns), audit_r034_gen_01_pass2.py (4 s; bitmask
  implementation of the LB34 gadget, `decomposition(n)`, `halfrank`), audit_r034_claude_sec4_pass2.c (criterion R035
  at p = 5, `./sec4 KP KQ`).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup notes: add_repo not
  available; detached HEAD at origin/main, checked out main and reset to origin/main; the clone is shallow, so
  `git log -1 -- <file>` names the graft commit: record blob ids. MASTER.md not reread (rules from the run log).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 25b-2 onward (2026-12-04 single-pass rows of
  R034_GENERALIZATION_CLAUDE_01.md; read the "A later pass should look at" column of each row first).

- 2026-12-18, run 281 (start 22:21 UTC): re-audit, rule (b), ONE item (the test script of part 3 took 5 minutes):
  25b-2 (R034_GENERALIZATION_CLAUDE_01.md sections 5 to 11) pass 2: no gap found. New: Proposition A in the audit
  file (dimensions (1,2) impossible for all p >= 7, by hand; the author had SAT data at p = 7, 11), exhaustive test of
  the hypothesis of R041, enumeration claim of section 9, second implementation of section 10. Proof file unchanged.
  Scripts: audits/scripts/audit_r034_claude_sec6_pass2.c (0.03 s; DFS over the V_j with bitsets of possible u_i),
  audit_r034_claude_sec8_11_pass2.py (5 min; reusable: class Code, gadget10, hub_spokes, check, criterion_rows; to
  shorten, drop p = 13 in part 3).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup as in run 280
  (detached HEAD, shallow clone, blob ids). No research commit seen since run 280 (git log: auditor commits only).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 25b-3 onward (sections 12 to 14: read the
  "A later pass should look at" column first: correction ranks 15, 53, 71 of r376; tiles for N = 47 to 65).

- 2026-12-18, run 282 (start 23:21 UTC): re-audit, rule (b), TWO items.
  25b-3 (R034_GENERALIZATION_CLAUDE_01.md sections 12 to 14) pass 2: no gap found. Both pass 1 leftovers closed
  (r376 correction ranks 15, 53, 71 reproduced with the author's representatives; tiles decided by an exhaustive
  exact-cover search without a solver). By-product: two NEW tiles for lambda = 3, N = 80 and N = 122, so R044 gives
  41/122 p^2 + O(p) (0.33607) instead of 23/68 (0.33824); recorded in the audit file and in a dated auditor note at
  the end of the proof file; registry, CHANGELOG and manuscript NOT edited (no GAP, no ERROR, no repair: the
  research session should decide whether to register it).
  25b-4 (sections 15 to 27) pass 2: no gap found; scope limited to sections 15, 26, 27 (rederived; lemmas tested
  for every linear form at p = 5) and the section 24 lines pass 1 had skipped. Proof file not edited for this item.
  Scripts: audits/scripts/audit_r034_claude_sec14_pass2.c (tiles; N <= 127; N = 116 is the slow one),
  audit_r034_claude_sec12_14_pass2.py (0.8 s; reusable: hub_spokes, mechanism, literal),
  audit_r034_claude_sec26_27_pass2.py (8 min for the five parameter sets; reusable: invariant, predicted, direct).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md. Setup as in run 281 (detached HEAD, local main
  behind: 'git checkout main && git merge --ff-only origin/main'). No research commit seen since run 281.
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 25b-5 onward (sections 28 to 32: every
  UNSAT line is unreproduced, no SAT solver; p = 5, r = 1 exhaustively in C is the suggested angle).

- 2026-12-19, run 283 (start 00:21 UTC): re-audit, rule (b), ONE item (new C search written and validated).
  25b-5 (R034_GENERALIZATION_CLAUDE_01.md sections 28 to 32) pass 2: no gap found. Pass 1 leftover (UNSAT lines, no
  SAT solver) partly closed without a solver: 'p = 5, r = 1 UNSAT' confirmed exhaustively (bilinear model of the
  kernel freedom, 2^24 pairs (c0, c1) then linear systems; 0 solutions; solver checked against brute force, search
  checked on three planted instances); 'p = 7: no single row' confirmed by one linear system per row (also p = 11,
  13); p = 7 pairs: {0,1} and {3,5} work, ten pairs impossible, nine undecided. Proof file not edited.
  Scripts: audits/scripts/audit_r034_claude_sec30_pass2.py (tables.h on stdout, checks on stderr; 0.4 s at p = 5,
  2 s at p = 7; reusable: tables BB, BK, KK of the bilinear model for any p), audit_r034_claude_sec30_pass2.c (7.6 s).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair). Setup as in run 282
  (detached HEAD, local main behind: 'git checkout main && git merge --ff-only origin/main'). No research commit
  seen since run 282.
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 25b-6 onward (sections 33, 34: leftover
  'six or fewer UNSAT at p = 11'; the bilinear tables of audit_r034_claude_sec30_pass2.py at p = 11 may help;
  otherwise rederive both proofs without reading them).
- 2026-12-19, run 284 (start 01:21 UTC): re-audit, rule (b), ONE item (two new scripts; one search of 4 minutes).
  No research commit since ef94e26 of 2026-12-15, so rule (a) gives nothing. Setup as in runs 282, 283.
  25b-6 (R034_GENERALIZATION_CLAUDE_01.md sections 33, 34, R050) pass 2: no gap found. New angles: (1) both
  theorems re-proved by a computation on classes of monomials with formal indices modulo the translation, valid
  for every odd n prime to 3 at once (LB34 triple, two-row triple and monomial row included; two-row triple read
  from the owner's construct.py); (2) expansion for all 51 odd n prime to 3 with 7 <= n <= 160; (3) pass 1
  leftover partly closed: 'three is UNSAT at p = 7' (section 32) confirmed by exhaustive enumeration over the
  joint kernel K with every row free (562 800 configurations; also p = 13: 17.7 million; p = 11: 169 257), with
  positive controls. By-product (remark in the proof file, new 'Auditor revision' section at its end): the
  section 34 construction also gives Q_5 with 12 products. 'Six or fewer UNSAT at p = 11' still open beyond three.
  Scripts: audits/scripts/audit_r034_claude_sec33_34_pass2.py, audit_r034_claude_sec32_delta_pass2.py.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 25b-7 onward (sections 35 to 39: SAT
  reports of 37 to 39 are the pass 1 leftover; the enumeration of audit_r034_claude_sec32_delta_pass2.py takes
  lambda = 2 only, generalise g for lambda = 3 if it is reused).
- 2026-12-19, run 285 (start 02:21 UTC): re-audit, rule (b), ONE item. No research commit since ef94e26, so rule
  (a) gives nothing. Setup as in runs 282 to 284 (add_repo not available; detached HEAD, 'git checkout main &&
  git merge --ff-only origin/main').
  25b-7 (R034_GENERALIZATION_CLAUDE_01.md sections 35 to 39, R051, R052) pass 2: no gap found. New angles: (1)
  block list of section 37 typed a second time from the text and compared as a formal sum with the residual of
  the run 282 implementation (hub_spokes, mechanism), eleven tiles, three primes each, negative control; (2) R052
  on tiles never used with it (N = 32, 44, 59 and the auditor's N = 80, 122): per copy / shared 23/18, 31/26,
  49/28, 56/49, 91/70; explicit bound for N = 122: 41/122 p^2 + 236 p + 161 for p > 354; literal expansion at
  p = 263 (N = 80), p = 359 (N = 122); (3) flattening rank of the residual = number of distinct classes in all 33
  runs. One MINOR reading note: R052 values exceed (p^2+1)/2 for small p (N = 68 up to p = 907; N = 122 up to
  1327), N = 122 beats N = 68 at every prime only beyond 58913. Auditor note appended to the proof file.
  Script: audits/scripts/audit_r034_claude_sec35_39_pass2.py (14 s in all; reusable: blocks37, analyse, tile).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 25b-8 onward (sections 40 to 43: pass 1
  leftovers are the graph criterion (Lemma 1), never machine-tested separately, and a symbolic proof of the
  counts 18(p-1), 24(p-1)).
- 2026-12-19, run 286 (start 03:21 UTC): re-audit, rule (b), ONE item. No research commit since ef94e26, so rule
  (a) gives nothing. Setup as in runs 282 to 285 (add_repo not available; 'git checkout main' on origin/main).
  25b-8 (R034_GENERALIZATION_CLAUDE_01.md sections 40 to 43, R053 to R056) pass 2: no gap found. New angles: (1)
  Lemma 1 (graph criterion) tested on its own, union-find against F2 elimination, every valid P with |P| <= 2:
  0 disagreements; (2) every case of sections 41, 43 rewritten as an exact row set and asserted on every
  configuration (all lambda at p = 5, 7, 11; selected at p = 13, 17); (3) both pass 1 leftovers closed: the
  counts 12(p-1), 18(p-1), 24(p-1) (text: twice these) and the harmonic ones are proved for all p >= 5
  (Propositions C, D of the audit file); by-product: heredity R055 (c) holds for share3 products. Two reading
  notes (alternative 'r1 = G1' of D(ii) cannot occur; quantifier on v in case (1,0)). Auditor note appended to
  the proof file. Script: audits/scripts/audit_r034_claude_sec40_43_pass2.py (p = 11 all lambda: 40 s).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42). Re-audits, rule (b): 25b-9 onward (sections 44 to 52: pass 1
  leftovers are the hill-climbing data of 46, 47, |P| >= 4 and p >= 23; try exact row sets as in this run).
- 2026-12-19, run 287 (start 04:21 UTC): re-audit, rule (b), ONE item. No research commit since ef94e26, so rule
  (a) gives nothing. Setup as in runs 282 to 286 (add_repo not available; 'git checkout main && git pull --rebase').
  25b-9 (R034_GENERALIZATION_CLAUDE_01.md sections 44 to 52, R057 data, R058) pass 2: no gap found. All three
  pass 1 leftovers addressed with a new C program (no shared code): (1) R057, (C1), (C2) on all configurations at
  p = 23, 29, 31, 37 (two-row count 6(p-1) with three representatives; configuration counts 615654, 749718 = half
  of the text's); (2) section 46 counts reproduced (335790 at p = 11, k = 4; 690690 at p = 7, k = 6, max 1 row);
  (3) hill climbing of sections 46, 47 replaced by exhaustive enumeration: P' = m0 with every valid P, |P| <= 8 at
  p = 7 (all lambda), <= 5 at p = 11, <= 4 at p = 13; |P'| = 2 with every valid |P| = 3 at p = 5, 7, 11, 13: max 2
  rows non-harmonic, 3 harmonic. R058 hand proof re-read only, not rederived. One reading note (section 46,
  'k = 6: one row only' is about the all-sharing family). Auditor note appended to the proof file.
  Script: audits/scripts/audit_r034_claude_sec44_52_pass2.c (modes A, B, C; every run under 15 s; limit p <= 37).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42; row 31: one ChatGPT note left). Re-audits, rule (b): 25b-10
  onward (sections 53 to 60, R059: pass 1 leftover p >= 19; mode B of the run 287 program gives the censuses of
  sections 54, 57 cheaply if the class counts are added).
- 2026-12-19, run 288 (start 05:21 UTC): re-audit, rule (b), ONE item. No research commit since ef94e26, so rule
  (a) gives nothing. Setup as in runs 282 to 287 (add_repo not available; 'git checkout main' on origin/main).
  25b-10 (R034_GENERALIZATION_CLAUDE_01.md sections 53 to 60, R059) pass 2: no gap found. Angles: (1) Lemma Z,
  weak Lemma E, Lemma M, Step 1, Steps 2, 3 rederived on paper before reading the text; the pass 1 gap (Step 1,
  class 3, types SA / SB) was found again independently and its repair is right; (2) new program asserting
  the EXACT yzw-part of the span of Steps 2, 3 (not only row counts), Lemmas Z, E (strong), M and Step 1 on
  every configuration in both roles: 0 violations for p = 5, 7, 11, 13, 17, 19, 23, 29, 31 (p = 37 not finished) (pass 1
  leftover p >= 19 closed in this range) and at p = 3; totals agree with the run 287 C program and with pass 1.
  One reading note (Step 2: distinctness of the points of h' is an 'f0 against -f0, p odd' argument). Remark:
  Steps 1 to 3 do not use p >= 5. Auditor note appended to the proof file. Housekeeping: row 31 marked done
  (file test: every proofs/*_CHATGPT.md has an audits/AUDIT_<name>.md; complete since run 262).
  Script: audits/scripts/audit_r034_claude_sec53_60_pass2.py (pure Python; p = 23: 54 s, p = 31: 3 min; reusable:
  `graph` = exact span of weight <= 2 generators as components with ground, `yzw_structure`, `qkey`).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42: umbrella rows). Re-audits, rule (b): 25b-11 onward (sections 62
  to 65 and the Lemma of 66, R060 to R062; the run 287 program mode A already tests R062 / R063 exhaustively in
  small ranges, so use a hand rederivation of R060 and of the reduction of section 63 as the new angle).
- 2026-12-19, run 289 (start 06:21 UTC): re-audit, rule (b), ONE item. No research commit since ef94e26, so rule
  (a) gives nothing. Setup as in runs 282 to 288 (add_repo not available; 'git checkout -B main origin/main').
  25b-11 (R034_GENERALIZATION_CLAUDE_01.md sections 62 to 65 and the Lemma of 66; R060, R061, R062) pass 2: no gap
  found. Angles: (1) all of sections 62 to 64 and the Lemma of 66 rederived on paper from a profile table before
  reading the proofs; the run 26 correction of 'Groups U, V' and the repair of R061(a) were obtained again and are
  right; (2) R060 sharpened to an exact count (1 + [one line besides l(m0) and sigma a unit of F2[x]/(x^p-1)])
  and tested as an equality (895083 sums at p = 11); (3) pass 1 leftovers: section 66 data (r426) reproduced: 10
  per kind for m0 = y0 z0, the text's 20 is the sum over six representatives; section 65 content reproduced
  (never above 3, 3 only at lambda = 2); exhaustive |P| <= 4 at p = 11, <= 3 at p = 13, 17, random large P for
  p <= 23 with full W-sets; U / V criterion tested as a dimension count. Three reading notes (m0 itself in P;
  doubled counts; R061(b) with a grounded row). Auditor note appended to the proof file.
  Script: audits/scripts/audit_r034_claude_sec62_66_pass2.py (modes A, B, C, D; every run under 15 s; reusable:
  rows_of, check, setting).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42: umbrella rows). Re-audits, rule (b): 25b-12 onward (sections 66
  data, 67, 68, R063: pass 1 leftovers are p >= 13 and the unproved 'one row for |Gamma_W| = 2'; mode C of the
  run 289 program gives the row counts for free; angle: rederive R063 by hand, try to prove the |Gamma_W| = 2
  observation).
- 2026-12-19, run 290 (start 07:21 UTC): re-audit, rule (b), ONE item. No research commit touching proofs/ or
  papers/ in the last two days, so rule (a) is empty. Item 25b-12 pass 2 (sections 66 data, 67, 68 of
  proofs/R034_GENERALIZATION_CLAUDE_01.md, R063), blob 66b3cbb89a. No GAP, no ERROR. R063 rederived before reading
  the proof, in coordinates where g is a translation on each group (yzw classes = Z_p^2, rows = an affine line
  of slope mu). New, proved by hand and appended to the proof file as "Auditor note (run 290)": for Gamma
  nonempty, Delta empty the covered rows are exactly d(m0) when |Gamma_W| >= 2 (parity argument), and an explicit
  list when |Gamma_W| = 1; three rows iff B = {b}, A inside {b} and mu = 1/2. This proves the pass 1 observation
  "one row for |Gamma_W| = 2" and makes the bounds of section 64, of the Lemma of 66 and of section 67 for
  |Gamma_W| >= 2 non-sharp but correct. Script: audits/scripts/audit_r034_claude_sec67_68_pass2.py (modes X, S, R;
  compares the set of covered rows with the Proposition; 0 mismatches on about 23 million products, p = 3 to 31).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42: umbrella rows). Re-audits, rule (b): 25b-13 onward (sections 69
  to 73, R064: pass 1 leftovers are section 69 hill-climbing data and the same-type binomial; angle: use the
  translation coordinates of run 290 to get exact row sets for small P, or replace the hill climbing of section
  69 by an exhaustive enumeration as run 287 did for sections 46, 47).
- 2026-12-19, run 291 (start 08:21 UTC): re-audit, rule (b), ONE item. No research commit touching proofs/ or
  papers/ since run 290 (HEAD f53a50d is the auditor's own commit), so rule (a) is empty. Item 25b-13
  (R034_GENERALIZATION_CLAUDE_01.md sections 69 to 73, R064), pass 2: no gap found. R064 and the lemmas of 72, 73
  rederived by hand (every use of the single-variable rule is with the same variable; valid for p = 3). Section 69
  (hill climbing) replaced by exhaustive enumeration over ALL binomials P' up to translation and all valid P,
  |P| <= 4 at p = 5, 7 and |P| <= 3 at p = 11, lambda = 2, 3: modulo P -> P + P' no product with |P| >= 2 exceeds
  2 rows. MINOR: P and P + P' are both valid with the same rows, so literally P = m + P' (|P| = 3) has 3 rows for
  harmonic lambda; sentence of section 69 annotated. New, proved by hand in the "Auditor note (run 291)" of the
  proof file: normal form of P for the ONE-type sharing binomial P' = s(x + x') (kernel dimension (9p-3)/2),
  confirmed as an equality of spaces for p = 3 to 13 together with R064 (mode E). Script:
  audits/scripts/audit_r034_claude_sec69_73_pass2.py (modes E, F; controls against brute force and against the
  pass 1 functions). No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  SECOND item of run 291 (time allowed it): 25b-14 (sections 74 to 80: lemmas of 74, 75, 77, R065, R066), pass 2:
  no gap found, no finding. Hand rederivation of the lemmas and of R065, R066 (eps = 0, both parts nonempty; the
  "private class" point of run 27 rechecked); new script audits/scripts/audit_r034_claude_sec74_80_pass2.py
  (modes G, H; yzw-span as an exact intersection; histograms equal to those of the pass 1 script). Proof file
  not touched for this item.
  Next: rows still "no" as before (26c-5, 26c-42: umbrella rows). Re-audits, rule (b): 25b-15 onward (sections 81
  onward: mixed normal form, R067 of section 98; angle: mode F of audit_r034_claude_sec69_73_pass2.py lists every
  valid P of small size for every binomial P' with its exact row count, and the class Model + prep/yzw_span of
  audit_r034_claude_sec74_80_pass2.py give exact yzw-spans; test the mixed-case statements as equalities and
  rederive by hand the R066 cases left untouched here if they are used later).
- 2026-12-19, run 292 (start 09:21 UTC): re-audit, rule (b), TWO items. No research commit touching proofs/ or
  papers/ since run 291 (HEAD e23f74e is the auditor's own commit), so rule (a) is empty.
  Item 25b-15 (R034_GENERALIZATION_CLAUDE_01.md sections 81, 82), pass 2: no gap found. Matches of B_c(t) and the
  Lemma of 82 rederived; Lemma tested on the exact beta-support of the whole solution space (all C, all L_Y, y
  allowed, at p = 5, 7; sampled with forced coupling at p = 11, 13, 17). New, proved in the "Auditor note (run
  292)" of the proof file: beta = all ones is a solution iff L_Y minus y equals g^{-C} y or its complement; so in
  the fully coupled case the support is all of Y in that family (the text's "need not be finite" does happen);
  outside it the support was at most |C| + |L_Y| + 1 in all fully coupled configurations (data only). Script:
  audits/scripts/audit_r034_claude_sec81_82_pass2.py (mode S).
  Item 25b-16, section 98 only (R067), pass 2: no gap found, no finding. All cases rederived by hand; theorem and
  run 30 remark tested as one exact statement (unit set and dimension of the joint yzw-span, rows by the line map)
  for every l in X u Y: exhaustive p = 5, 7, 11, 13, sampled p = 17, 19, 23. Script:
  audits/scripts/audit_r034_claude_sec98_pass2.py (mode U). Sections 83 to 97 (searches) not re-run.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42: umbrella rows). Re-audits, rule (b): 25b-17 (sections 99 to 106:
  R068 to R071; angle: extend mode U of audit_r034_claude_sec98_pass2.py to |L| = 2 and test R071 with the run 31
  hypotheses as an exact unit-set statement, p = 5, 7 exhaustive; rederive R068 / R070 with the star argument of
  the run 292 note), then 25b-18 (sections 107 to 116).
- 2026-12-19, run 293 (start 10:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 292 (HEAD 838eb76 is the auditor's own commit), so rule (a) is empty.
  Item 25b-17 (R034_GENERALIZATION_CLAUDE_01.md sections 99 to 106: R068 to R071), pass 2: no gap found. All proofs
  rederived by hand, including the nine "no chain" types of the (1,1) case of R071 (left to r452.py in the file).
  R071 with the run 31 hypotheses tested as one exact statement (unit set of the joint yzw-span, rows by the line
  map) for every 2-subset L of X u Y: exhaustive p = 5, 7 (all lambda classes), p = 11 (lambda = 2, 3), sampled
  with planted family members p = 13, 17. R068 (run 31 form) and R070 on the exact one-group solution spaces
  (p = 5, 7, 11 exhaustive for |L_X| <= 3; p = 13, 17 sampled). Two MINOR additions in the "Auditor note (run
  293)" of the proof file: sharper support set for R070 (b) (proved), and V_X = V_Y, U_X = U_Y with a dimension
  formula in R071. Script: audits/scripts/audit_r034_claude_sec99_106_pass2.py (modes U2, K8, K0).
  Item 25b-18 (sections 107 to 116: data of 108, 109, 111, 112; R072 to R076), pass 2: no gap found. Proofs of
  109 (first paragraph), 113 to 116 rederived. R074 / R076 tested as exact unit-set statements on the joint span
  for all C with 2 <= |C| <= p-2 (p = 5, 7; sampled p = 11, 13). New, proved in the "Auditor note (run 293)" of the
  proof file: for k = p-1 (excluded from R076) and L a nonempty proper subset of one group, K_0 is still the only
  unit (line / row-count argument after P -> P + P'); tested for all L at p = 5, 7. Data of section 108 confirmed
  as an exact unit-set statement for every 3-subset L, x, y allowed (p = 5, 7 exhaustive); new two-unit family
  with exactly one of x, y in L: eps = 0, L = {a, g^d x, g^d y} (second unit [sigma x y], never two rows; not
  proved). Table of section 112, p = 7, |L| = 2 reproduced (582 120 configurations, 1 764 with two units).
  Script: audits/scripts/audit_r034_claude_sec107_116_pass2.py (modes U3, R6, R7, S2).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  Next: rows still "no" as before (26c-5, 26c-42: umbrella rows). Re-audits, rule (b): with 25b-18 the pass 2 of
  R034_GENERALIZATION_CLAUDE_01.md is complete (row 25b-19 is empty: no section after 116). The next run must pick,
  among the rows without a pass 2, the one with the oldest audit date (check the rows after 25b-19 in table order
  first), and say in the run log which row it chose.
- 2026-12-19, run 294 (start 11:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 293, so rule (a) is empty. Rows chosen: the first rows after 25b-19 in table order without a pass 2, which also
  have the oldest audit date (2026-12-05) among such rows: 26a and 26b.
  Row 26a (ORDER4_SUBRANK_NP_HARD_CLAUDE.md, R119), pass 2: no gap found. Theorems A, B rederived; exact order-3 test
  over F_2 with each factor free (audits/scripts/audit_order4_subrank_pass2.py); constants of Hazan-Safra-Schwartz
  and Lee-Svensson-Thiery confirmed through a web reader; 95/94, 48/47 (Chlebik-Chlebikova) NOT verified. One MINOR
  note appended to the proof file (k is a fixed constant in Theorem C (2)).
  Row 26b (NU_IND_NP_HARD_CLAUDE.md, R136), pass 2: no gap found. Exact nu_ind on 15 unsatisfiable formulas
  (audits/scripts/audit_nu_ind_pass2.py): always t - 1. Proof file not changed.
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26b: 26c-1
  (SUBRANK_PARAMETERIZED_CLAUDE.md), 26c-2 (SEGRE_SUBRANK_CLAUDE.md), and say in the run log which rows it chose.
- 2026-12-19, run 295 (start 12:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 294, so rule (a) is empty. Rows chosen as announced by run 294: 26c-1 and 26c-2 (first rows after 26b without a
  pass 2, audit date 2026-12-05).
  Row 26c-1 (SUBRANK_PARAMETERIZED_CLAUDE.md, R210), pass 2: no gap found, no finding. R210 rederived; Theorem A
  reread for unbounded order; exact Q(T_G) = alpha(G) over F_2 by complete search without Theorem A on 44 small
  graphs (audits/scripts/audit_r210_pass2.c, 5 min 40 s). Literature of Rounds 857 to 859 NOT verified (the web
  reader was refused for arxiv.org in this run). Proof file not changed.
  Row 26c-2 (SEGRE_SUBRANK_CLAUDE.md, R190, R191), pass 2: no gap found, no finding. All equations recomputed by
  hand; Q < 3 for the polarized Segre tensor and for <2,2,2> by complete search over F_4 and F_5
  (audits/scripts/audit_segre_subrank_pass2.c, 34 s; controls <4> and the pass 1 counts). R192 not redone. Proof file
  not changed.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-2: 26c-3
  (BORDER_SUBRANK_ORDER3_CLAUDE.md), 26c-4 (ORDER3_CONDITIONAL_CLAUDE.md), and say in the run log which rows it chose.
- 2026-12-19, run 296 (start 13:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 295, so rule (a) is empty. Rows chosen as announced by run 295: 26c-3 and 26c-4.
  Row 26c-3 (BORDER_SUBRANK_ORDER3_CLAUDE.md, F123, F124), pass 2: no gap found, no finding. The two values cited in
  pass 1 are now checked: GR(W) = 2 (hand + point counts), border Q(<2,2,2>) = 3 (lower bound by an explicit
  combinatorial degeneration, upper bound GR = 3 by hand; KMZ and BCS97 15.30 still cited). Second route to border
  Q(W) = 1 by orbit dimensions (8 against 7). Proof file not changed.
  Row 26c-4 (ORDER3_CONDITIONAL_CLAUDE.md, R201), pass 2: no gap found; one MINOR wording note appended to the proof
  file (the 8-clause unsatisfiable formula is not unique). Slice-deletion inequality tested with exact subrank over
  F_2 (audits/scripts/audit_slice_deletion_pass2.c, 75 s). (H_F) open.
  Script: audits/scripts/audit_order3_border_cond_pass2.py (10 s).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-4 (26c-5 is an
  umbrella row: skip to the first real row without a pass 2), and say in the run log which rows it chose.
- 2026-12-19, run 297 (start 14:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 296, so rule (a) is empty. Rows chosen as announced by run 296: the first real rows without a pass 2 after
  26c-4 in table order, 26c-5a and 26c-5b (audit date 2026-12-05).
  Row 26c-5a (MMN_N4_CLAUDE.md, R215), pass 2: no gap found, no finding. R215 rederived by a third, shorter route
  (appended to the proof file as "Auditor note (run 297)"); round 887 observation (off-diagonal span of rank 7)
  reproduced; the values of round 892 rederived as a geometric rank; KMZ and Dieudonne still cited, not read.
  Script: audits/scripts/audit_mmn_n4_pass2.py (1 s).
  Row 26c-5b (LEMMA_K1_CLAUDE.md, R207, R208), pass 2: no gap found, no new finding (the ERROR of pass 1 in R208 (1)
  stays corrected). New exact test of the open statement K1 at d = 4 over F_2: 2500 of 2500, 200 controls
  (audits/scripts/audit_lemma_k1_pass2_gen.py, audit_lemma_k1_pass2.c, 7 min). Note appended to the proof file.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-5b: 26c-6a
  (LEMMA_K_ACYCLIC_CLAUDE.md), 26c-6b (LEMMA_K_GADGET_CLAUDE.md), and say in the run log which rows it chose.
- 2026-12-19, run 298 (start 15:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 297, so rule (a) is empty. Rows chosen as announced by run 297: 26c-6a and 26c-6b (audit date 2026-12-05).
  Row 26c-6a (LEMMA_K_ACYCLIC_CLAUDE.md, item 18 log), pass 2: no gap found, no new finding. Proof file not changed.
  Row 26c-6b (LEMMA_K_GADGET_CLAUDE.md, item 19 log), pass 2: no gap found, no new finding; the item left by pass 1
  is partly closed: the 144 exceptional acyclic d = 4 supports have Q < 3 over F_2, F_3, F_4, F_5, F_7
  (audits/scripts/audit_lemma_k_pass2_fq.c, new method, validated against the pass 1 enumeration; 96 s for q = 7);
  7 isomorphism classes; 48 supports (two classes with n2 = n3 = 3) settled over every field by a hand argument;
  96 supports (five classes) OPEN over other fields. The term-rank condition in three directions refutes none
  (audits/scripts/audit_lemma_k_pass2_classes.py). Note appended to the proof file. SAT data not reproduced.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-6b: 26c-7a
  (ACYCLIC_REDUCTION_CLAUDE.md), 26c-7b (CLAUSE_GADGET_CLAUDE.md), and say in the run log which rows it chose.
- 2026-12-19, run 299 (start 16:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 298, so rule (a) is empty. Rows chosen as announced by run 298: 26c-7a and 26c-7b (audit date 2026-12-05).
  Row 26c-7a (ACYCLIC_REDUCTION_CLAUDE.md, R218), pass 2: no gap found, no new finding. Item of pass 1 closed: the
  unsatisfiable direction tested on the acyclic supports themselves, nu_ind from the definition (new branch and
  bound, audits/scripts/audit_acyclic_pass2_unsat.py, 5 min for the 9 fixed formulas; its random part was stopped
  unfinished and is not claimed). Note appended to the proof file.
  Row 26c-7b (CLAUSE_GADGET_CLAUDE.md, R200), pass 2: no gap found in R200; second proof of Step 3 by factorising
  det M = alpha gamma (beta p + gamma q); complete search over ten fields including GF(4), GF(8), GF(9), GF(16)
  (audits/scripts/audit_clause_gadget_pass2.py, 2 min). ERROR in a remark of the closing section (not used):
  "slice cover number = (sum of cycle halves) + m" is false when a variable occurs with both signs
  (audits/scripts/audit_clause_gadget_pass2_cover.py); bracket and note added to the proof file; short entries in
  AUDIT.md and CHANGELOG.md. No registry entry (the registry row R200 does not quote the sentence).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-7b: 26c-7c
  (COVER_RIGIDITY_CLAUDE.md) if it has no pass 2, then 26c-8a, 26c-8b, and say in the run log which rows it chose.
- 2026-12-19, run 300 (start 17:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 299, so rule (a) is empty. Rows chosen as announced by run 299: 26c-7c, 26c-8a, 26c-8b (audit date
  2026-12-05; three rows because 26c-8a is a 27-line note).
  Row 26c-7c (COVER_RIGIDITY_CLAUDE.md, R198, R199, R202, R203), pass 2: no gap found, no new finding. R198 put in
  dual form (Hadamard product of the annihilators) and confirmed exhaustively over seven fields
  (audits/scripts/audit_cover_rigidity_pass2.py; item of pass 1 closed); R202, R203 tested on full solution spaces;
  interface with Lemma F checked (sub-supports of tight supports are tight). Note appended to the proof file.
  Row 26c-8a (ADDITIVITY_VALUE_CLAUDE.md), pass 2: no gap found; one MINOR remark in the audit file only.
  Row 26c-8b (TERM_RANK_F2_CLAUDE.md, R224 to R227), pass 2: no gap found, no new finding. Cauchy-Binet lemma
  verified as a polynomial identity (audits/scripts/audit_term_rank_pass2.py). Literature check attempted by web
  fetch, not permitted; still unverified. Note appended to the proof file.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-8b: 26c-9
  (papers/term_rank_char2.tex) if it has no pass 2, then 26c-10a, 26c-10b, and say in the run log which rows it chose.
- 2026-12-19, run 301 (start 18:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 300, so rule (a) is empty. Rows chosen as announced by run 300: 26c-9, 26c-10a, 26c-10b (audit date
  2026-12-05; three rows because 26c-10a has 16 lines and 26c-10b 55).
  Row 26c-9 (papers/term_rank_char2.tex), pass 2: no gap found. The paper had grown by 32 lines since pass 1
  (Section 5: thm:charp, prop:groupalg); these were rederived and tested (audits/scripts/audit_term_rank_paper_pass2.py:
  the identity of thm:charp over Z and mod p with controls; prop:groupalg for 18 pairs (p, m); thm:nu1 exhaustive
  over six fields). One misprint corrected in the tex (annotated in a TeX comment); the PDF was not rebuilt.
  Row 26c-10a (R034_GENERALIZATION_02.md), pass 2: no gap found; support condition tested on random pure seeds.
  Row 26c-10b (R034_GENERALIZATION_03.md), pass 2: no gap found; the 16^3 search of Section 2 reproduced, the x-line
  projection sentence settled by reasoning (audits/scripts/audit_r034_gen_02_03_pass2.py). Proof files not changed.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR; the only repair is a one-letter
  misprint).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-10b: 26c-10c
  (R034_GENERALIZATION_04.md), 26c-11a (R034_TWO_ROW_COMPATIBILITY_02.md), and say in the run log which rows it chose.
- 2026-12-19, run 302 (start 19:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 301, so rule (a) is empty. Rows chosen as announced by run 301: 26c-10c and 26c-11a (audit date 2026-12-05).
  Row 26c-10c (R034_GENERALIZATION_04.md, LB38, LB39), pass 2: no gap found. Item of pass 1 closed: the 1163067
  records of LB38 enumerated with independent code (audits/scripts/audit_lb38_pass2_enum.c, 3 s): no record covers
  three rows; same result with F = y0 w0 and F = z0 w0 directly in the lambda = 3 code; control at harmonic
  lambda = 2 (140 three-row records); p = 5 counts of the file reproduced. Proof file not changed.
  Row 26c-11a (R034_TWO_ROW_COMPATIBILITY_02.md, LB40, LB41), pass 2: no gap found, no new finding
  (audits/scripts/audit_two_row_compat_pass2.py). Proof file not changed.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-11a: 26c-11b
  (R034_TWO_ROW_COORDINATE_COVERS.md), 26c-11c (R034_ONE_COORDINATE_COVER.md), and say in the run log which rows it chose.
- 2026-12-19, run 303 (start 20:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 302, so rule (a) is empty. Rows chosen as announced by run 302: 26c-11b and 26c-11c (audit date 2026-12-05).
  Row 26c-11b (R034_TWO_ROW_COORDINATE_COVERS.md, LB43), pass 2: no gap found, no new finding. Proof rederived.
  Row 26c-11c (R034_ONE_COORDINATE_COVER.md, LB44), pass 2: no gap found, no new finding. Proof rederived.
  New solver audits/scripts/audit_lb43_lb44_pass2.c (affine solution space of the first equation, then elimination
  for every line cover and basis; planted and naive-solver controls): LB44 exhaustive at p = 4 for four pairs
  (configuration, first cover), 48 404 160 systems each, none solvable; LB43 exhaustive on one p = 4 configuration
  (132 269 760 systems); grid for all 27 first covers. Control: with one shared pair the system IS solvable
  (p = 2, 3), so the hypothesis is necessary. Proof files not changed.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-11c: 26c-12a
  (R034_ZERO_PURE_LIFT_EXCLUSION.md), 26c-12b (R034_RANK_TWO_COMMON_DIVISOR.md), and say in the run log which rows it chose.
- 2026-12-19, run 304 (start 21:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 303, so rule (a) is empty. Rows chosen as announced by run 303: 26c-12a and 26c-12b (audit date 2026-12-05).
  Row 26c-12a (R034_ZERO_PURE_LIFT_EXCLUSION.md, LB45), pass 2: no gap found, no new finding. Proof rederived.
  Item of pass 1 closed: the system of pure dimension p solved directly at p = 3 for all 343 x 343 pairs of line
  covers and all 168 bases (19 765 032 systems, two row pairs), none solvable; this does not use LB44. Samples at
  p = 5, 7, none solvable.
  Row 26c-12b (R034_RANK_TWO_COMMON_DIVISOR.md, LB46), pass 2: no gap found, no new finding. Proof rederived.
  Item of pass 1 closed: all 20160 matchings, all pairs of common coordinate transversals with t >= 1, all u in
  the intersection, p = 5, lambda = 2, 3 (15 785 280 systems each), none solvable.
  Script: audits/scripts/audit_lb45_lb46_pass2.c (modes A, B, C). Proof files not changed.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-12b: 26c-12c
  (R034_RANK_TWO_PENCIL_EXCLUSION.md), 26c-13a (R034_TWO_ROW_EQUALITY_OBSTRUCTION.md), and say in the run log which rows it chose.
- 2026-12-19, run 305 (start 22:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 304, so rule (a) is empty. Rows chosen as announced by run 304: 26c-12c and 26c-13a, plus 26c-13b (three rows
  because the first two have 21 and 25 lines; audit date 2026-12-05).
  Row 26c-12c (R034_RANK_TWO_PENCIL_EXCLUSION.md, LB47), pass 2: no gap found, no new finding. Both halves
  rederived. Matching lemma tested as an abstract statement with all invertible M (m = 1, 2, 3 exhaustive, 324
  matrices at m = 4): solvable exactly when M = I and matched triples share two coordinates. Pencil classification
  confirmed for every C in dimensions 5, 6 and by rank representatives in dimensions 7, 8
  (audits/scripts/audit_lb47_pass2.py). Proof file not changed.
  Row 26c-13a (R034_TWO_ROW_EQUALITY_OBSTRUCTION.md), pass 2: no gap found. Item of pass 1 closed: the upper bound
  p + 1 is Section 2 of R034_GENERALIZATION_03.md, rederived by hand and verified for any two distinct rows
  (audits/scripts/audit_equality_obstruction_pass2.py). Proof file not changed.
  Row 26c-13b (R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md, LB42), pass 2: no gap found; one clarification appended
  to the proof file (the automorphisms of xT are block permutations, maps inside blocks and shears, so the
  obstruction is canonical; audits/scripts/audit_lb42_pass2.py). Z3 model still not run.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR; the only change to a proof file is
  a clarification note).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-13b, and say in
  the run log which rows it chose.
- 2026-12-19, run 306 (start 23:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 305, so rule (a) is empty. Rows chosen, the next in table order after 26c-13b without a pass 2: 26c-14 and
  26c-15a (audit date 2026-12-05).
  Row 26c-14 (SUBRANK_GAIN_CLAUDE.md, R223, with R220): pass 2: no gap found, no new finding. Items of pass 1 closed:
  R220 executed over F_3 and F_5; sr_F2(<5> - S) = 5 exhaustive (audits/scripts/audit_r220_pass2_fp.py).
  Row 26c-15a (REAL_SUBRANK_HARDNESS_CLAUDE.md, R231 to R233): pass 2: no gap found. Item of pass 1 closed: the
  Grigoriev-Pasechnik statements (Theorem 1.2, Corollary 1.6, bit-size clause) read in the arXiv version and found
  as quoted. New tests in audits/scripts/audit_r231_pass2.py.
  Proof files: one auditor note appended to each (no statement changed).
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-15a: 26c-15b
  (PARAMETERIZED_SUBRANK_CLAUDE.md), 26c-16a (FPT_INFINITE_FIELDS_CLAUDE.md), and say in the run log which rows it chose.
- 2026-12-20, run 307 (start 00:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 306, so rule (a) is empty. Rows chosen, the next in table order after 26c-15a without a pass 2: 26c-15b and
  26c-16a (audit date 2026-12-05).
  Row 26c-15b (PARAMETERIZED_SUBRANK_CLAUDE.md, R234): pass 2: no gap found. One MINOR closed: the deterministic
  bound depended on small-bias constructions cited but never read; a self-contained family with proof is appended to
  the proof file and tested (audits/scripts/audit_r234_pass2.py). prop:fpt of papers/subrank_complexity.tex agrees.
  Row 26c-16a (FPT_INFINITE_FIELDS_CLAUDE.md, R235): pass 2: no gap found (still conditional on Renegar's theorem,
  not read). lem:proj and thm:fptR of the manuscript agree with the file. New tests at k = 3 and at d = 4
  (audits/scripts/audit_r235_pass2.py). Proof file not changed.
  Web fetches of arXiv:2506.16132 and arXiv:2405.11699 failed (approval not available unattended): citations not checked.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-16a: 26c-16b
  (CHARP_TERM_RANK_CLAUDE.md) and the row after it, and say in the run log which rows it chose.
- 2026-12-20, run 308 (start 01:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 307, so rule (a) is empty. Rows chosen, the next in table order after 26c-16a without a pass 2: 26c-16b and
  26c-16c (audit date 2026-12-05).
  Row 26c-16b (CHARP_TERM_RANK_CLAUDE.md, R229, R230): pass 2: no gap found. Item of pass 1 closed: thm:charp and
  prop:groupalg of papers/term_rank_char2.tex agree with the file. Second item settled differently: a support-level
  discriminating example at p = 3, q = 3 cannot exist (auditor Lemma M, proof in the audit file, unreviewed); an
  integer tensor that discriminates is given (audits/scripts/audit_r229_pass2.py, audit_r229_pass2_search.py).
  One auditor note appended to the proof file (no statement changed).
  Row 26c-16c (PRIVATE_VALUE_CLAUDE.md, R228): pass 2: no gap found; R228 rederived. Auditor datum: Q = nu = 3 over
  F_3 for one 7-vertex factor-critical graph (audits/scripts/audit_private_value_pass2.py). Proof file not changed.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-16c: 26c-17a
  (PARITY_BOUND_CLAUDE.md, 15 lines), 26c-17b (BRANCHING_HF_CLAUDE.md), and say in the run log which rows it chose.
- 2026-12-20, run 309 (start 02:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 308, so rule (a) is empty. Rows chosen, the next in table order after 26c-16c without a pass 2: 26c-17a and
  26c-17b (audit date 2026-12-05).
  Row 26c-17a (PARITY_BOUND_CLAUDE.md, F129): pass 2: no gap found. Item of pass 1 closed: prop:limit of
  papers/term_rank_char2.tex rederived. Auditor datum: pq = nu(supp) = t + 1 on the three gadgets. One auditor note
  appended to the proof file (no statement changed).
  Row 26c-17b (BRANCHING_HF_CLAUDE.md, R221, R222): pass 2: no gap found in R221, R222; item of pass 1 closed
  (Appendix A of papers/subrank_complexity.tex agrees with the multiset wording). FINDING on the open hypotheses of
  C947: (U) and (B) are incompatible with Q = nu_ind on tight supports of degree two (phi_B: 104 cells,
  nu_ind = 47 > 46; phi_U: 65 cells, nu_ind = 29 > 28; both force Q(T_conf (+) T_conf) >= 23 = nu_ind + 1). Weaker
  hypotheses (U*), (B*) that suffice for R222 recorded in an "Auditor revision" of the proof file (no original text
  changed). Script for both rows: audits/scripts/audit_branching_parity_pass2.py (modes build, pq, hyp).
  Entries appended to AUDIT.md, CHANGELOG.md and THEOREM_REGISTRY.md (auditor note on R222) for this finding.
  No web fetch attempted this run.
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-17b, and say in
  the run log which rows it chose.
- 2026-12-20, run 310 (start 03:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 309, so rule (a) is empty. Rows chosen, the next in table order after 26c-17b without a pass 2: 26c-17c and
  26c-17d (audit date 2026-12-05).
  Row 26c-17c (ALGEBRAIC_CERTIFICATES_CLAUDE.md, F131): pass 2: GAP repaired, in the response of round 1054 (written
  after pass 1): polynomial time of degree-d PC refutability is shown only over a fixed finite field; over Q the
  reduced basis of the cited algorithm has entries of 2^(n-1) bits on the family x_1 - 2, x_{i+1} - x_i^2. Repair:
  Lemma P and a witness prime (proof in an "Auditor revision, pass 2" of the proof file; no original text changed).
  Conclusion NP = coNP unchanged; "UNSAT in P" holds only for a fixed finite field. Script
  audits/scripts/audit_pc_bitsize_pass2.py (modes squaring, primes). Entries appended to AUDIT.md and CHANGELOG.md.
  Row 26c-17d (Q444_NUMERICAL_CLAUDE.md, F125): pass 2: no gap found; the LM script run on four proved small cases
  (first execution by an auditor); one MINOR. Proof file not changed.
  One web search and one fetch (arXiv 2105.07525, abstract and introduction) succeeded this run.
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-17d (26c-18a,
  26c-18b: LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 1 to 249), and say in the run log which rows it chose.
- 2026-12-20, run 311 (start 04:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 310, so rule (a) is empty. Rows chosen, the next in table order after 26c-17d without a pass 2: 26c-18a and
  26c-18b (LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 1 to 249, audit date 2026-12-05).
  Row 26c-18a (R077 to R080): pass 2: no gap found. New data on the cited matrix-space theorem (the input of
  R077 over general fields, hence of R083): exhaustive search over F_3 (h <= 3) and F_5 (h = 2) confirms the bound
  h(h-1)/2 (audits/scripts/audit_quinlan_f3_pass2.c); the abstract of arXiv:1102.2493 states it for every field
  with at least three elements (one web search and one fetch succeeded; body not read).
  Row 26c-18b (R081 to R083): pass 2: no gap found; Lemma 2 in the polynomial ring tested
  (audits/scripts/audit_lemma2_commutative_pass2.py). Proof file not changed; no entry in the shared files.
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-18b (26c-18c,
  26c-18d-1: LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 251 to 678), and say in the run log which rows it chose.
- 2026-12-20, run 312 (start 05:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 311, so rule (a) is empty. Rows chosen as announced by run 311: 26c-18c and 26c-18d-1
  (LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 251 to 678, audit date 2026-12-05).
  Row 26c-18c (R084 to R087): pass 2: no gap found. Item of pass 1 closed in the feasible form: R004 for t = 1
  and the linear form of H4 for r = 2 hold over F_4 on 90 random pencils with all F_4-combinations of rank > 8
  (audits/scripts/audit_r087_f4_pass2.py; controls with one low-rank combination have larger kernels).
  Row 26c-18d-1 (rounds 487 to 499, R088 to R090): pass 2: no gap found. Item of pass 1 closed: the first-order
  and second-order tests derived by hand (general pairing matrix pi, no gauge) and implemented independently on
  all killers from the brute-force enumerator (audits/scripts/audit_r498_so_pass2.py): no survivor for R090,
  orbit 166656 and classes 3, 6, 9, 10; 833 = 7 x 119 survivors for class 7, in agreement with round 498.
  Class 7 and the s <= 1 rows still rest on SAT runs nobody has reproduced.
  Proof file not changed; no entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  No web fetch attempted this run.
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-18d-1
  (26c-18d-2: LOWER_BOUND_PROGRAM_CLAUDE_01.md lines 680 to 942, then the next row in the table), and say in the
  run log which rows it chose.
- 2026-12-20, run 313 (start 06:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 312, so rule (a) is empty. Row chosen as announced by run 312: 26c-18d-2 (LOWER_BOUND_PROGRAM_CLAUDE_01.md
  lines 680 to 942, rounds 500 to 519, R091; audit date 2026-12-05). One row only (long slice, two programs written).
  Pass 2: no gap found. Both solver-free items of pass 1 closed: (1) rank 5: FO5 / SO5 rederived basis-free and
  implemented independently (audits/scripts/audit_r511_rank5_pass2.py): no surviving (hyperplane, pi) class on the
  259 / 260 / 429 rank-5 killers of A+A, A+B, B+B; totals identical to the sums of the author's per-killer lines;
  (2) rank 4 with symplectic kernel decided exactly for all data (audits/scripts/audit_r509_symp_pass2.py, .c).
  One MINOR: the FO5 / SO5 figures quoted in rounds 511 and 512 are totals of partial runs; auditor note appended
  to the proof file (no statement changed). R091 still rests on unreproduced SAT runs for the split rank-6
  killers and case (i). No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  No web fetch attempted this run.
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-18d-2 (26c-19a:
  TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md, then 26c-19b), and say in the run log which rows it chose.
- 2026-12-20, run 314 (start 07:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 313, so rule (a) is empty. Rows chosen as announced by run 313: 26c-19a (TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md)
  and 26c-19b (RES_PARITY_CLAUDE.md), audit date 2026-12-05.
  Row 26c-19a: pass 2: no gap found. Both items of pass 1 closed or advanced: (1) uniqueness of the [8, 4, 4] code
  enumerated; R236 (mu_2(4) >= 9) confirmed by a direct test over all 8! bijections that does not use the
  tight-support lemma (audits/scripts/audit_r1078_direct_pass2.py, modes uniq, mult); (2) citations: Ballet-Le
  Brigand Theorem 21 confirmed verbatim, Bshouty-Kaminski 3n - o(n) and m_2 >= 3.52 confirmed in the survey
  arXiv 1906.07456; the mu_2 table of Section 6 only seen through a machine summary (one unverified MINOR on the
  attribution of mu_2(4) = 9).
  Row 26c-19b: pass 2: no gap found. XOR-lift lemma rederived; new C solver
  (audits/scripts/audit_r1082_pdt_pass2.c) reproduces the table and decides the row the author could not finish:
  XOR-lifted Tseitin on C4, n = 8: DT 6, PDT 5 (lemma bound 3 + 2 attained).
  Proof files not changed; no entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  One web search and two fetches succeeded this run.
  The next run must pick, among the rows without a pass 2, the next ones in table order after 26c-19b, and say in
  the run log which rows it chose.
- 2026-12-20, run 315 (start 08:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 314, so rule (a) is empty. Rows chosen as announced by run 314: 26c-20a (SUBRANK_Q_THRESHOLD2_CLAUDE.md
  Sections 1 to 4) and 26c-20b (MATMUL_333_F2_CLAUDE.md), audit date 2026-12-06.
  Row 26c-20a: pass 2: no gap found. Lemmas 1, 2, corrected R237 (ii)' and R238 rederived; new finite-field probe
  with the truth decided from the definition (audits/scripts/audit_r238_finite_pass2.c): the R238 criterion holds
  without exception over F_2, F_3, F_5, F_7 in all formats tested (exhaustive up to 2 x 3 x 3 over F_2 and
  2 x 3 x 2 over F_3; samples up to 3 x 3 x 3).
  Row 26c-20b: pass 2: no gap found. Both items of pass 1 closed: feasible 18 of round 1083 reproduced with a
  certificate (audits/scripts/audit_r1083_code18_pass2.c; nothing found at 17, 16: no information); LP optimum 0
  of round 1085 follows from the uniform fractional point.
  Proof files not changed; no entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  One web fetch attempted (arXiv 2603.07280, 2503.17273): refused; citations remain unread.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-20b
  (26c-20c: SUBRANK_Q_THRESHOLD2_CLAUDE.md Sections 5 to 7, with Section 8, then 26c-21a), and say in the run log
  which rows it chose.
- 2026-12-20, run 316 (start 09:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 315, so rule (a) is empty. Rows chosen as announced by run 315: 26c-20c (SUBRANK_Q_THRESHOLD2_CLAUDE.md
  Sections 5 to 8) and 26c-21a (SLICE_STRENGTH_FQ_CLAUDE.md lines 1 to 140), audit date 2026-12-06.
  Row 26c-20c: pass 2: no gap found. New program for any prime p (audits/scripts/audit_r1090_r1093_fp_pass2.c):
  R239 (i), unit lemma, R240 and the norm-form values hold exhaustively over F_3, F_5 on small algebras; two new
  m = 3 cases agree with C1090; F_9^3 (size 4) and F_3^3 x F_9 (size 5) not decided in 300 s. r1093_f4cube.py read.
  Row 26c-21a: pass 2: no gap found. New test of the R093 / round 524 constructions
  (audits/scripts/audit_r523_r524_kslice_pass2.py): 266 cases, no failure, two controls.
  Two web fetches succeeded (Chen-Ye arXiv 2409.04034v4 Section 3; Brand-Kaski-Wang ESA 2026): both read through
  a fetch agent only. Result: lower bound of R239 (ii) is Chen-Ye Prop. 3.1; lemma numbers of the ESA version
  differ (10, 11, 12, 14). Short auditor revisions (notes only, no statement changed) appended to both proof files.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21a
  (26c-21b: SLICE_STRENGTH_FQ_CLAUDE.md lines 141 to 232, then the following row), and say in the run log which
  rows it chose.
- 2026-12-20, run 317 (start 10:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 316, so rule (a) is empty. Rows chosen as announced by run 316: 26c-21b (SLICE_STRENGTH_FQ_CLAUDE.md lines 141
  to 232, R094) and the following row 26c-21c (lines 233 to 336, R095 to R098; audit date 2026-12-11).
  Row 26c-21b: pass 2: no gap found. New C program (audits/scripts/audit_r538_copy_sr3_pass2.c) with an exact
  decision of partition rank <= 2 in format 3^4 over F_2: R094 (k = 1) holds on 6000 tensors, 3266 of slice rank 3.
  Row 26c-21c: pass 2: no gap found (R096, R097 rederived; R095, R098 reread only). Same program: R097 at d = 4,
  n = 3 on 6000 supports (708 with cover 3), sharpness control reproduced.
  One web fetch succeeded (arXiv:1911.02534, introduction and end only, through a fetch agent): numbering of the
  arXiv version is Section 8.1, Lemmas 8.1 to 8.3; no field hypothesis in the problem statement. Short auditor
  revision (note only, no statement changed) appended to the proof file.
  No entry in AUDIT.md / CHANGELOG.md / THEOREM_REGISTRY.md (no GAP, no ERROR, no repair).
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21c
  (26c-21d: SLICE_STRENGTH_FQ_CLAUDE.md lines 337 to 402, then 26c-21e), and say in the run log which rows it chose.
- 2026-12-20, run 318 (start 11:21 UTC): re-audit, rule (b). No research commit touching proofs/ or papers/ since
  run 317, so rule (a) is empty. Rows chosen as announced by run 317: 26c-21d (SLICE_STRENGTH_FQ_CLAUDE.md lines 337
  to 402, R099 to R102) and 26c-21e (lines 403 to 497, R103 to R106).
  Row 26c-21d: pass 2: no gap found in the theorems. ERROR in a remark of R101 (E318: '53/52 < 100/99' is false;
  the NP constant for d >= 4 is 53/52); annotated, Auditor revision of run 318 in the proof file; entries appended
  to AUDIT.md and CHANGELOG.md; registry and paper not edited (their statement 100/99 is true, weaker).
  New test (audits/scripts/audit_slice_strength_fq_r551_572_pass2.py): exact sr over F_2 = VC on 62 graph tensors.
  Row 26c-21e: pass 2: no gap found; N6 of run 164 got its first second reading (no gap); G2 still OPEN GAP.
  Same script: R104 / N6 bounds on brute-force counts over F_2, F_3, F_4, F_5.
  Web fetch of arXiv:1612.00156 and arXiv:1502.03316 (fetch agent) was refused (permission not answered): the
  cited vertex-cover hardness statements remain unread by any auditor run.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21e
  (26c-21f: SLICE_STRENGTH_FQ_CLAUDE.md rounds 573 to 579, then 26c-21g), and say in the run log which rows it chose.
- Run 319 (2026-12-20). Start: HEAD bcccbc2 (auditor commit of run 318); no proof file changed by the research
  session since run 318, so rule (a) is empty. Rows chosen as announced by run 318: 26c-21f
  (SLICE_STRENGTH_FQ_CLAUDE.md lines 498 to 538, R107 to R109) and 26c-21g (lines 539 to 588, R110 to R112).
  Row 26c-21f: pass 2: nothing beyond G3 of run 164. New test (audits/scripts/audit_slice_strength_fq_r573_583_pass2.py):
  the piece analysis as an exact point count of Z(F_q), against counts from the definition, 120 instances.
  Row 26c-21g: pass 2: no gap found; one MINOR (M1: h*(G) depends on the 3-colouring), annotated in round 580,
  Auditor revision of run 319 in the proof file. No GAP or ERROR, so no entry in AUDIT.md, CHANGELOG.md, registry.
  No web fetch attempted; the citations behind R110 (i), R111 remain unread.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21g
  (26c-21h: SLICE_STRENGTH_FQ_CLAUDE.md rounds 584 to 588, then 26c-21i), and say in the run log which rows it chose.
- Run 320 (2026-12-20, start 13:21 UTC). Start: HEAD 52a8dba (auditor commit of run 319); no proof file changed by
  the research session since run 319, so rule (a) is empty. Rows chosen as announced by run 319: 26c-21h
  (SLICE_STRENGTH_FQ_CLAUDE.md lines 589 to 634, rounds 584 to 588) and 26c-21i (lines 635 to 665, rounds 589 to 591).
  Row 26c-21h: pass 2: no gap found. New C program (audits/scripts/audit_r585_r648_subrank_exact_pass2.c), an
  exhaustive SAT-free decision of Q >= r - 1 over F_2: R113 (c) at r = 3 (512) and r = 4 (all 245 760 cases);
  Q_F2 of the R138 tensor is exactly 3, so the target lemma (L) is false over F_2 (was: SAT-based, unaudited).
  Row 26c-21i: pass 2: no gap found; R116 point counts with psi < 2 VC (audits/scripts/audit_r590_psi_lt_2vc_pass2.py);
  paper Theorems R116, R117 read. Corollary of R115: unchanged, OPEN GAP in its original form.
  Auditor revision of run 320 (notes P1, P2, no statement changed) appended to the proof file. No GAP, no ERROR, no
  repair, so no entry in AUDIT.md, CHANGELOG.md, registry. One web fetch (arXiv:1105.4175) refused.
  The r = 5 census of R113 (c) cost 11 minutes without result: do not repeat it inside a run.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21i
  (26c-21j: SLICE_STRENGTH_FQ_CLAUDE.md rounds 593 to 599, then 26c-21k), and say in the run log which rows it chose.
- Run 321 (2026-12-20, start 14:21 UTC). Start: HEAD 8c9dd81 (auditor commit of run 320); no proof file changed by
  the research session since run 320, so rule (a) is empty. Rows chosen as announced by run 320: 26c-21j
  (SLICE_STRENGTH_FQ_CLAUDE.md lines 666 to 716, rounds 593 to 599) and 26c-21k (lines 717 to 789, rounds 600 to 610).
  Row 26c-21j: pass 2: no gap found. New C program (audits/scripts/audit_r594_chow_2x2x3_pass2.c, 30 s): C594
  holds on all 4095 nonzero 2 x 2 x 3 tensors over F_2 (no tensor of rank 4 in this format).
  Row 26c-21k: pass 2: no gap found; G2 of run 167 got its second reading (no gap). New script
  (audits/scripts/audit_r596_r610_pass2.py, 5 s): Det expansion of R119, F048, R121 (b) power formula, G2
  inequalities, Q_F3 = 1 on intersecting supports of [2]^3, 8-edge example nu = 3, min m_f = 4.
  Auditor revision of run 321 (notes P1 to P3, N2, no statement changed) appended to the proof file. No GAP, no
  ERROR, no repair, so no entry in AUDIT.md, CHANGELOG.md, registry. No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21k
  (26c-21l: SLICE_STRENGTH_FQ_CLAUDE.md rounds 611 to 617, then the following row), and say in the run log which
  rows it chose.
- Run 322 (2026-12-20, start 15:21 UTC). Start: HEAD 52cbb1c (auditor commit of run 321); no proof file changed by
  the research session since run 321, so rule (a) is empty. Rows chosen as announced by run 321: 26c-21l
  (SLICE_STRENGTH_FQ_CLAUDE.md lines 790 to 826, rounds 611 to 617) and the following row 26c-21m (lines 827 to
  895, rounds 618 to 626).
  Row 26c-21l: pass 2: no gap found. New script (audits/scripts/audit_r613_oblique_pass2.py, 2 s): the R124
  reduction built from the text; antichain-orderable iff NAE-satisfiable on 90 formulas (11 unsatisfiable), the
  solver validated against brute force on 150 supports in [3]^3; completeness ordering verified on 79 formulas.
  Row 26c-21m: pass 2: no gap found. New script (audits/scripts/audit_r611_r626_pass2.py, 8 s): Q(i) example of
  R123 / M1 by exact linear algebra; tau = n on exactly-3-regular 3-partite hypergraphs; exact marginal entropies
  of the distributions of rounds 625 and 626; VC(G'') = N0 iff VC(G0) > t with t <= n - 2.
  Proof file not edited (no finding). No GAP, no ERROR, no repair, so no entry in AUDIT.md, CHANGELOG.md, registry.
  No web fetch attempted: Chlebik-Chlebikova, CGLV, the 'exactly three' 3DM source remain unread.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21m
  (26c-21n: SLICE_STRENGTH_FQ_CLAUDE.md lines 896 to 939, rounds 627 to 630, then 26c-21o), and say in the run log
  which rows it chose.
- Run 323 (2026-12-20, start 16:21 UTC). Start: HEAD aa5c117 (auditor commit of run 322); no proof file changed by
  the research session since run 322, so rule (a) is empty. Rows chosen as announced by run 322: 26c-21n
  (SLICE_STRENGTH_FQ_CLAUDE.md lines 896 to 939, rounds 627 to 630) and 26c-21o (lines 940 to 1011, rounds 631 to 637).
  Row 26c-21n: pass 2: hand statements no gap found; ERROR in data sentences of unregistered rounds 628, 629, 630
  (E323: counts 54 / 25 are 53 / 24 because the round 628 exception is in the sample; one sentence of round 630
  fails on that support; round 628 counts do not match the stored outputs), annotated in the proof file, no
  consequence. New programs: audits/scripts/audit_r627_r630_pass2.py (34 s),
  audits/scripts/audit_r630_pointcount_pass2.c (compiled and run by the former).
  Row 26c-21o: pass 2: no gap found. New script audits/scripts/audit_r631_r637_pass2.py (2 s): first machine
  test of R134 (toy size), tau(H^2) = 11 at tau = nu = 3, exact counts for R130 (a), R131 (a).
  Auditor revision of run 323 appended to the proof file (E323, P1 to P4). Because of E323: one entry each in
  AUDIT.md and CHANGELOG.md; nothing in the registry (rounds 627 to 630 are unregistered). No web fetch attempted:
  the Cauchy-Davenport sources of R133 remain unread.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21o
  (26c-21p: SLICE_STRENGTH_FQ_CLAUDE.md lines 1012 to 1075, rounds 639 to 644, then the following row), and say in
  the run log which rows it chose.
- Run 324 (2026-12-20, start 17:21 UTC). Start: HEAD f5aee96 (auditor commit of run 323); no proof file changed by
  the research session since run 323, so rule (a) is empty. Rows chosen as announced by run 323: 26c-21p
  (SLICE_STRENGTH_FQ_CLAUDE.md lines 1012 to 1075, rounds 639 to 644) and the following row 26c-21q (lines 1076 to
  1130, rounds 645 to 650).
  Row 26c-21p: pass 2: no gap found. New script audits/scripts/audit_r639_r644_pass2.py (90 s): Lemma A of R135
  exhaustive on (T1),(T2) supports of [3]^3 and [3]x[3]x[4]; Lemma B universal in 2x2x2 over F_2, F_3; F055 and the
  degree-3 example of 642 exact; reformulations of 642, 643 on 400 graphs; R136 with an exact solver on 75 formulas
  (19 unsatisfiable).
  Row 26c-21q: pass 2: no gap found. New programs audits/scripts/audit_r648_q_fp_pass2.c (26 s) and
  audits/scripts/audit_r645_r650_pass2.py (1 s). NEW DATUM (not an error): the R138 tensor has Q = 4 over F_3
  (explicit witness verified), so its superadditivity with W is specific to F_2; round 649 left this undecided.
  Auditor revision of run 324 (notes P1 to P4, one annotation at round 649, no statement changed) appended to the
  proof file. No GAP, no ERROR, no repair, so no entry in AUDIT.md, CHANGELOG.md, registry. No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after 26c-21q
  (26c-21r: SLICE_STRENGTH_FQ_CLAUDE.md lines 1131 to 1167, rounds 652 to 655, then 26c-21s), and say in the run
  log which rows it chose.
- Run 325 (2026-12-20): pass 2 of rows 26c-21r (SLICE_STRENGTH_FQ_CLAUDE.md lines 1131 to 1167, rounds 652 to 655:
  R139, R140) and 26c-21s (lines 1168 to 1207, rounds 656 to 660: R141, R142), blob 0eaf6d58d1. No file under
  proofs/ or papers/ was modified by the research session since run 324 (git log: only audit commits).
  Both rows: pass 2: no gap found; no GAP, no ERROR, no MINOR; proof file not changed.
  New programs: audits/scripts/audit_r655_r660_pencils_f2_pass2.c (0.7 s), audit_r655_pencils_fp_pass2.c
  (20 s for q = 7), audit_r652_r660_pass2.py (3 s). New facts by machine: Q(W (+) W) = 2 exhaustively over F_5
  and F_7 (before: F_2, F_3); Q(W^(+)3) = 3 over F_2 by a search independent of the author's SAT run (item left
  by run 170, now closed). Not done: author programs not read; C9 (3,3,3) not decided by machine (covered by
  R143); Chen-Ye citations of rounds 659, 660 not opened. No entry in AUDIT.md, CHANGELOG.md, registry.
  No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after
  26c-21s (26c-21t: lines 1208 to 1265, rounds 661 to 665, R143 to R145, then 26c-21u), and say in the run log
  which rows it chose.
- Run 326 (2026-12-20): pass 2 of rows 26c-21t (SLICE_STRENGTH_FQ_CLAUDE.md lines 1208 to 1265, rounds 661 to 665:
  R143, F059, R144, F060, R145) and 26c-21u (lines 1269 to 1330, rounds 666 to 672), blob 0eaf6d58d1. No file
  under proofs/ or papers/ was modified by the research session since run 325 (git log: only audit commits).
  Row 26c-21t: no gap found in R143, R144, R145, claw addendum. ERROR E326 in a remark of round 662 (F059):
  'mu equals sum 2k_x for every formula' is false, mu = alpha(Gamma) >= sum 2k_x + 1 (one-clause gadget: 7 vs 6);
  conclusion of F059 unaffected; annotated. MINOR M326 (round 664: 'three non-centre neighbours' needs linearity).
  Row 26c-21u: no gap found; no new finding.
  New programs: audits/scripts/audit_r661_r672_qf2_pass2.c (exact Q >= r over F_2 from the definition, enumerates
  the first two maps, limit r (na + nb) <= 30) and audit_r661_r672_pass2.py (tests T1 to T6; second argument
  selects tests). Auditor revision of run 326 appended to the proof file (E326, M326, P1, P2); two annotations
  (the line numbers of later rounds shift by 2: rounds 666 to 672 now start at line 1271). One-line pointers
  appended to AUDIT.md and CHANGELOG.md (because of E326); registry not touched.
  Time lesson: the brute-force nu_ind in T3 (python enumeration of independent sets) does not finish on a
  39-cell gadget; 8 minutes lost on a timeout. Use at most 26 cells or a C / ILP routine.
  Not done: author programs not read; data lines not reproduced; W8 over F_5, F_7; claw lemma r = 5.
  No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after
  26c-21u (26c-21v: rounds 674 to 677, value-deletion rule, steps (1) to (8) toward Lemma F, now about lines
  1333 to 1376; then 26c-21w), and say in the run log which rows it chose.
- Run 327 (2026-12-20, start 20:21 UTC): pass 2 of rows 26c-21v (SLICE_STRENGTH_FQ_CLAUDE.md lines 1333 to 1376, rounds
  674 to 677) and 26c-21w (lines 1377 to 1426, rounds 678 to 684; after this run's two annotations the later
  lines shift by 2), blob before 8c93c82205, after 96b0a35365. No file under proofs/ or papers/ was modified by the
  research session since run 326 (git log: only audit commits), so rule (a) is empty.
  Row 26c-21v: no gap found in steps (1) to (8), format reduction, structure of the full case. MINOR M327
  (round 676 padding obstruction: d >= T + 1 is right, the stated reason is not; d_c = T + (U_c + m)/2).
  Row 26c-21w: no gap found in R146, R147, index structure, 681, 682. ERROR E327 in a remark of round 679: the
  dichotomy 'Hall type (k groups meet fewer than k b- or c-values) or surround type' is false; Z0 =
  (0,0,0),(0,2,2),(1,0,1),(1,1,0),(2,2,3),(2,3,2) is tight, has no system with distinct b- and c-values, Hall
  holds, covering number 3 = d; not full over F_2. Annotated; no registered consequence.
  New programs: audits/scripts/audit_r674_r684_full_pass2.c (ALL full restrictions over F_2; limit d <= 4,
  d nb <= 24, nc <= 10; d = 4 with nb = 5 costs about 6 ms per support in decision mode) and
  audit_r674_r684_pass2.py (tests 1 to 7; the test selection changes the random stream). Auditor revision of
  run 327 appended to the proof file. One-line pointers appended to AUDIT.md and CHANGELOG.md (because of E327);
  registry not touched.
  Not done: author programs not read; data lines not reproduced; nothing over F_3. No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after
  26c-21w (26c-21x: rounds 686 to 690, R148 and the repair of run 173 (Lemma DE), now about lines 1429 to 1475;
  then 26c-21y), and say in the run log which rows it chose.
- Run 328 (2026-12-20, start 21:21 UTC): pass 2 of rows 26c-21x (SLICE_STRENGTH_FQ_CLAUDE.md lines 1429 to 1474, rounds
  686 to 690: R148, repair of run 173 (Lemma DE), torus degeneration) and 26c-21y (lines 1475 to 1520, rounds 691 to
  696: R149, corollary of 693, components, cancellation deletion lemma, example), blob before 96b0a35365. No file
  under proofs/ or papers/ was modified by the research session since run 327 (git log: only audit commits), so
  rule (a) is empty.
  Row 26c-21x: no gap found in Lemma DE and in the repaired proof of R148 (rederived). Items of run 173 closed:
  the original steps fail over GF(4) too (explicit example); Lemma DE exhaustive over GF(3), GF(4), GF(5), GF(7),
  GF(8), GF(9); planted double-edge-with-pendant test over F_3, F_5, F_7 (repaired 94869 of 94869; original recipe
  fails 146 times); no later file quotes the double-edge step.
  Row 26c-21y: no gap found in R149 and the other hand statements. S(Z, X) tested as a statement on ALL full
  restrictions over F_2 of 443 full supports (d = 3, 4). MINOR M328 (round 694: '212 further non-tight ones' is a
  labelled count; 4 classes), annotated; census 19 reproduced independently.
  New programs: audits/scripts/audit_r687_lemma_de_pass2.c (1 min for all fields), audit_r686_r696_pass2.py
  (45 s; needs /tmp/full_f2 built from audit_r674_r684_full_pass2.c). Auditor revision of run 328 appended to the
  proof file; one annotation after the census line of round 694 (later lines shift by 1: round 699 now starts at
  line 1523). No entry in AUDIT.md, CHANGELOG.md, registry (no GAP, no ERROR, no repair). No web fetch attempted.
  Not done: data lines other than the census; author programs not read except r694_d3.py; S(Z, X) at d = 5.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after
  26c-21y (26c-21z: rounds 699 to 703, Lemma K', R150, R151 and the corrected criterion of run 174, now lines
  1523 to about 1568; then the row after it), and say in the run log which rows it chose.
- Run 329 (2026-12-20, start 22:21 UTC): pass 2 of rows 26c-21z (SLICE_STRENGTH_FQ_CLAUDE.md lines 1523 to 1567, rounds
  699 to 703: Lemma K', R150, R151, first sentence of 703, and the corrected criterion of run 174) and 26c-21aa
  (lines 1569 to 1595, rounds 704 to 707: R152 to R155), blob e8004e3798. No file under proofs/ or papers/ was
  modified by the research session since run 328 (git log: only audit commits), so rule (a) is empty.
  Row 26c-21z: no gap found; R150 / Lemma K' tested on restrictions of actual supports (13500, 4746 in the hard
  direction; pass 1 had 287 on images); the run-174 criterion rederived without reading its proof and confirmed
  by brute force over GL_r x GL_r on 535 single-entry hard cases on supports; the ERROR of run 174 stands, no
  later file uses the false clause (grep).
  Row 26c-21aa: no gap found; census supports not full by exhaustion over B: d = 3 over F_2, F_3, F_5, F_7
  (all 19), F_11, F_13 (11); d = 4 over F_2 (all 312), F_3 (132).
  New programs: audits/scripts/audit_r704_r707_fullp_pass2.c (full restrictions over a prime field, d <= 4,
  nb, nc <= 8; cost about C(n, d) with n = (p^nb - 1)/(p - 1): d = 4, p = 3, nb = 5 is 3.5 s per support; feed
  it the support with the smaller of nb, nc as b) and audit_r699_r707_pass2.py (tests a1, a2, b1 to b6).
  No new finding, so no entry in AUDIT.md, CHANGELOG.md, registry; no annotation inside the proof text (line
  numbers unchanged); a short Auditor revision of run 329 appended at the end of the proof file.
  Time lessons: uniform rejection sampling of (B, C) with D_r in span{M_p} accepts 1 in 10^4 for r = 3 (plant
  unit columns instead); for general (G, H) the pair (G B, H C) has no valid A at all (do not assert it);
  background jobs must be started with nohup ... & on their own line, a foreground job in the same command
  eats the 2 minute tool limit.
  Not done: author data lines and programs; Groebner runs; C707 data; d = 4 over F_3 for 180 supports.
  No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after
  26c-21aa (26c-21ab: rounds 708 to 713, F070, F071, R156 to R159, F072, lines 1597 to about 1632; pass 1 asked
  for a sampler of all-rank-1 restrictions at d = 4, 5: audit_r674_r684_full_pass2.c mode 1 lists ALL full
  restrictions over F_2 and can serve; then the row after it), and say in the run log which rows it chose.
- Run 330 (2026-12-20, start 23:21 UTC): pass 2 of rows 26c-21ab (SLICE_STRENGTH_FQ_CLAUDE.md lines 1597 to 1631, rounds
  708 to 713: R156 to R159) and 26c-21ac (lines 1633 to 1710, rounds 714 to 729), blob 630f6b1748. No file under
  proofs/ or papers/ was modified by the research session since run 329 (git log: only audit commits), so rule
  (a) is empty. Rows chosen as announced by run 329.
  Row 26c-21ab: no gap found. New angle: no sampler; R157 / R158 evaluated on every all-rank-1 full restriction
  over F_2 of every all-pairs support of d = 3 (1151868 restrictions) and of d = 4 with nb <= 5 (529416), and
  on 60 sampled supports with nb = nc = 6 (419280); R159 on all 2600916 full restrictions of d = 3; the
  existence of a type for a rank-1 group is proved in the Auditor revision (MINOR, implicit before).
  Row 26c-21ac: ERROR E330 in the second sentence of the round 729 remark (false 'only if'; counterexample
  Z = {(0,0,0),(1,1,1),(2,0,1)}, B = C = I_2; corrected statement in the note; no consequence). Census input
  counts of rounds 721 / 722 reproduced (3321 / 1745 and 64341 / 43095). R160 SAT side still not reproduced.
  New programs: audits/scripts/audit_r708_r713_rank1_pass2.c (run-327 lister + mode 2: only all-rank-1),
  audit_r708_r713_pass2.py (t3, t4, t4s, t159, tbasis), audit_r721_r722_counts_pass2.py, audit_r729_pass2.py.
  One annotation inserted in round 729 (later lines shift by 1: round 731 now starts at line 1713); Auditor
  revision of run 330 appended. One-line pointers appended to AUDIT.md and CHANGELOG.md (because of E330);
  registry not touched.
  Time lessons: the d = 3 sweep takes 1 min, a d = 4 orbit with nb = 5 takes 2 to 4 min (Python checking
  dominates, not the C lister); run the orbits as separate nohup jobs.
  Not done: d = 5; other fields; R156, R161 not retested; all author data lines; author programs not read.
  No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after
  26c-21ac (26c-21ad: rounds 731 to 748, R162 to R165 with the auditor Lemmas C, D of run 176, which pass 1
  asked to reread cold, now lines 1713 to about 1790; then 26c-21ae), and say in the run log which rows it chose.
- Run 331 (2026-12-21, start 00:21 UTC): pass 2 of rows 26c-21ad (SLICE_STRENGTH_FQ_CLAUDE.md lines 1713 to 1902, rounds
  731 to 748: R162 to R165 with the auditor Lemmas C, D of run 176) and 26c-21ae (lines 1904 to 1998, rounds 749,
  750: R166, R167), blob 487646f8fb. No file under proofs/ or papers/ was modified by the research session since
  run 330 (git log: only audit commits), so rule (a) is empty. Rows chosen as announced by run 330.
  Row 26c-21ad: no gap found. Lemmas C, D reread cold, every step rederived; new angle: exhaustive enumeration of
  the abstract cycle system (rules of the cycle groups and of p only; a relaxation), k <= 6: Lemma C (1), (2),
  (3) and Lemma D hold on all solutions, control without pairing fails. Sharpening of Lemma C (q adjacent to p;
  with a forced group q takes a b-value of p), proof in the Auditor revision of run 331.
  Row 26c-21ae: R166 and steps (1), (2) of R167: no gap found (exhaustive on abstract segments). R167 step (3):
  OPEN GAP as a written proof, stated precisely (item 4 of the Auditor revision of run 331); the sentence of run
  176 that the simultaneous orientation 'follows from R158's two-forced-ends argument' is withdrawn. The
  statement R167 itself is not contradicted by anything (tests of run 176).
  New programs: audits/scripts/audit_r747_r748_lemmasCD_pass2.c (modes C, D; -DNOPAIR control),
  audit_r749_r750_segments_pass2.py. Both run in under a second.
  No annotation inside the proof text (line numbers unchanged); Auditor revision of run 331 appended. One-line
  pointer appended to AUDIT.md (because of the open gap of R167); CHANGELOG.md and registry not touched (the
  registry note of run 176 on R167 already says that the step is not written).
  Time lesson: lemmas that use only the rules of the groups on a cycle or segment can be tested exhaustively as
  abstract constraint systems in milliseconds; this is stronger than sampling supports and should be tried first
  for the next rows (R168 Steps 1 to 4, structure lemma of round 755).
  Not done: t1 / t4 of run 176 at d = 6; all author data and programs; the case analysis for R167 step (3).
  No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after
  26c-21ae (26c-21af: rounds 751 to 753, Lemma S2, V3 / V4, F091, R168, lines 2000 to about 2130; then
  26c-21ag), and say in the run log which rows it chose.
- Run 332 (2026-12-21, start 01:21 UTC): pass 2 of rows 26c-21af (SLICE_STRENGTH_FQ_CLAUDE.md lines 2000 to 2148, rounds
  751 to 753: Lemma S2, V3 / V4, R168) and 26c-21ag (lines 2150 to 2211, round 754: R169, R170, Corollary), blob
  8bd0d79806. No file under proofs/ or papers/ was modified by the research session since run 331 (git log: only
  audit commits), so rule (a) is empty. Rows chosen as announced by run 331.
  Row 26c-21af: local statements no gap found; new angle: the abstract triple p, p', q' with ALL sharing patterns
  (3854) and all support patterns, D = 4 and 5; control without pairing fails. R168 as a written proof: OPEN GAP of
  run 177 unchanged (no new information; not a local statement).
  Row 26c-21ag: no gap found. The decoupling sketch is completed by D1 to D3 (Auditor revision of run 332); the
  growth lemma D2 proves from the rules alone that two forced groups never face each other through free groups
  (question left by pass 1). MINOR: one sentence of R170 (1) false for same-side contact, corrected, no consequence.
  New programs: audits/scripts/audit_r751_r753_ownerpair_pass2.py, audit_r754_mutualpair_pass2.py,
  audit_r754_forced_runs_pass2.py (all under 3 s).
  No annotation inside the proof text (line numbers unchanged); Auditor revision of run 332 appended. No entry in
  AUDIT.md, CHANGELOG.md or the registry (no new GAP or ERROR; the open gap of R168 is already recorded there).
  Time lesson: confirmed, abstract local models take seconds; the reading and the write-up take the time. The
  growth lemma D2 may shorten the reading of round 755 / 756 (owner cycles, RC5).
  Not done: author data and programs of rounds 751 to 754; R204 / R205; R170 (2) and Corollary retest.
  No web fetch attempted.
  The next run must pick, among the rows without a pass 2 of their own, the next ones in table order after
  26c-21ag (26c-21ah: rounds 755, 756, structure lemma S1 to S3, R171, C718, RC5 / R172, R173, lines 2213 to about
  2330; it is long: one row may be enough), and say in the run log which rows it chose.
