# Changelog

## v0.1 — 2026-11-28

- Established the English research archive and assigned identifiers
  R001–R021.
- Preserved the latest available results from both paused automations.
- Recorded conflicting audit assessments for R007 and R008.
- Saved five-step FPT evidence and Paper I as editable LaTeX.
- Paused both research automations and recorded the source recovery and
  originality work still outstanding.

## Exact counting research checkpoint

- Resumed on the algorithm side with the two ETH preprints as working
  assumptions.
- Proved the sharp binary-to-exact cut-rank bound and the local
  precision and bounded-overlap truncations in
  [the proof note](proofs/COUNTING_CUT_LIFT.md).
- Recorded an exact arithmetic sanity check for ranks one through five.

- Tested the cut-rank approach on raw CNF crossing clauses. Proved
  the independent-set expansion, its fixed-width exponential term
  floor, and an exact rank example for an unfavorable split.
  [Proof](proofs/CNF_CUT_OVERLAP.md)

- Proved an end-to-end exact counting bound for conditioning before
  contraction, and gave a connected guarded grid family with
  \(2^{O(\sqrt n)}\) time up to polynomial factors.
  [Proof and benchmark](proofs/CONDITIONED_CONTRACTION.md)

## a-strength of graph cubics (Claude session, rounds 1–301) — 2026-11-29

- Imported the Claude research session: working log, summaries, all scripts
  and C sources into [sources/claude-session](sources/claude-session/) and
  [experiments/a-strength](experiments/a-strength/).
- Registered R022–R026. Main result R025: \(s(T_{C_5}\oplus T_{C_5})\ge5\),
  with a [self-contained proof](proofs/DIRECT_SUM_2C5.md).
- Recorded additivity of \(s\), ADD-K2 and the flattening conjecture as open
  problems, and two weak approaches as F007–F008.
- No existing entry was modified. All new entries are PENDING AUDIT.

## Round 302 — 2026-11-30

- Registered R027 (5 products, 6-dimensional killers, radical 2 needs a
  vertex cover side at first order). With R026, pairs of two non-cover
  killers survive only in the radical-0 arrangement.
- Added `r302.py` and its result files; session log updated to §6kp.

## Round 303 — 2026-11-30

- No new registry entry. For 5 products, 6-dimensional killers, radical 2
  and a vertex cover side, the first-order test leaves 2,337 certified
  survivors and 16,603 undecided cases on 5 representative pairs
  (NOTES §6kq; `r303.py`, `r303_factor_*.json` list the certified ones
  without the undecided cases).
- Recorded F009.

## Round 304 — 2026-11-30

- No new registry entry. Radical 0 at 5 products on 6-dimensional killers:
  no linear first-order obstruction found; explicit first-order solutions
  exist for every pair with a vertex cover side (`r304.py`, NOTES §6kr).
  The case of two non-cover killers is open. R001 is noted as the only
  available general tool (contractions), too weak here.

## Round 305 — 2026-11-30

- Read R001–R021 against the a-strength block. Recorded in NOTES §6ks that
  all a-strength instances lie in the low-rank regime outside the
  hypotheses of R004–R006, and that R010 gives only \(h_\gamma=1\) there.
- Added second-party recomputations of R021, R001 and one identity of R011
  to the audit record (`r305.py`). No status change.
- The definition of \(d(t)\) (R009) is absent from the archive; still an
  evidence gap.

## Round 306 — 2026-11-30

- Second-party small-case checks of R011 and R010 added to the audit
  record (`r306.py`). Rank 8 confirmed without R010; ranks 12 and 16
  consistent, conditional on R010. No status change.

## Round 307 — 2026-11-30

- Added a complete second-party proof of R010
  ([proofs/DIVIDED_POWER_BOUND.md](proofs/DIVIDED_POWER_BOUND.md)) and
  linked it from the registry row. Status unchanged (PENDING AUDIT).

## Round 308 — 2026-11-30

- Added complete second-party proofs of R001 and of the first statement of
  R011 ([proofs/BASIC_IDENTITIES.md](proofs/BASIC_IDENTITIES.md)); linked
  from the registry. Added a basis-dependence remark to the R010 proof.
  Statuses unchanged.

## Round 309 — 2026-11-30

- R002 tested for \(n=6\) without counterexample; literature entry added;
  a stronger conjectural bound recorded in the open problems. No proof,
  no status change.
- Same round, follow-up: conditional second-party proof of R002 added
  ([proofs/LOW_RANK_REPRESENTATIVE.md](proofs/LOW_RANK_REPRESENTATIVE.md)),
  with an exhaustive check of the cited theorem for \(r\le3\) (`r309c.py`).

## Round 310 — 2026-11-30

- Complete second-party proof of the upper bound in R003
  ([proofs/KERNEL_SUPPORT_RANK.md](proofs/KERNEL_SUPPORT_RANK.md)), with an
  exhaustive test for \(s=1\), \(n=6\). Status unchanged.

## Round 311 — 2026-11-30

- Partial second-party reconstruction of the half-dimension lemma and of
  R004 ([proofs/HALF_DIMENSION.md](proofs/HALF_DIMENSION.md)). One boundary
  configuration remains unproved; recorded in the audit and the open
  problems. Status unchanged.

## Round 312 — 2026-11-30

- R004: boundary case closed; complete second-party proof (half-dimension
  lemma H4) in [proofs/HALF_DIMENSION.md](proofs/HALF_DIMENSION.md),
  depending on R001 only. Open-problem item marked resolved. Status
  unchanged (PENDING AUDIT).

## Round 313 — 2026-11-30

- R005: reconstructed algorithm with complete proof
  ([proofs/RANK_GAP_DECODING.md](proofs/RANK_GAP_DECODING.md)) and a
  planted test (`r313.py`). Status unchanged.

## Round 314 — 2026-11-30

- R008: second-party proof of steps 1 and 2
  ([proofs/FPT_STEP1_CLUSTERING.md](proofs/FPT_STEP1_CLUSTERING.md)) and a
  precise statement of the residual problem. Steps 3 to 5 read, not
  audited.

## Round 315 — 2026-11-30

- R008: second-party proof of step 3
  ([proofs/FPT_STEP3_GAUGE.md](proofs/FPT_STEP3_GAUGE.md)) with a numerical
  check of the gauge identity (`r315.py`).

## Round 316 — 2026-11-30

- R008 step 4: existence proof and explicit universal projection family
  ([proofs/FPT_STEP4_PROJECTION.md](proofs/FPT_STEP4_PROJECTION.md));
  dimension \(O(t^2\log t)\) instead of the reported \(O(t^2)\). Literature
  pointer added.

## Round 317 — 2026-11-30

- R008: step 5 proved; five-step second-party proof complete with running
  time \(2^{O(t^4\log t)}\operatorname{poly}(n)\)
  ([proofs/FPT_SUMMARY.md](proofs/FPT_SUMMARY.md)). Status unchanged
  (PENDING AUDIT, no independent review).
- Same day: alternative step 4 from the originating conversation
  preserved (`sources/chatgpt-r008-step4-alternative.md`) and audited
  ([proofs/FPT_STEP4_ALTERNATIVE.md](proofs/FPT_STEP4_ALTERNATIVE.md));
  R008 running time \(2^{O(t^4)}\operatorname{poly}(n)\) follows. Earlier
  construction kept.

## Round 318 — 2026-11-30

- Numerical self-audit of R008 steps 4 and 5 (`r318a.py`, `r318b.py`): all
  tests pass; recorded with scope in the audit record.

## Round 319 — 2026-11-30

- Adversarial re-read of the R008 chain
  ([proofs/FPT_REFEREE_NOTES.md](proofs/FPT_REFEREE_NOTES.md)): no gap,
  three clarifications.

## Round 320 — 2026-11-30

- Added [papers/fpt_theorem.tex](papers/fpt_theorem.tex): self-contained
  manuscript of the R008 proof (six pages, compiles with pdflatex), with
  the three clarifications of the referee notes built in. No status change.

## Round 321 — 2026-11-30

- Registered R028 (additivity of strength with a high-rank block; the
  \(A_i=0\) case of R006) with a complete second-party proof
  ([proofs/ADDITIVITY_HIGH_RANK.md](proofs/ADDITIVITY_HIGH_RANK.md)).
  Dependency graph and R006 row updated.

## Round 322 — 2026-11-30

- Registered R029: reconstruction of the probe gadget R006 with explicit
  definitions and a complete proof
  ([proofs/PROBE_GADGET.md](proofs/PROBE_GADGET.md)); quadratic threshold.
  R006 row, dependency graph and audit record updated.

## Round 323 — 2026-11-30

- Probes lemma added to [proofs/PROBE_GADGET.md](proofs/PROBE_GADGET.md)
  (constant-rank family; polynomial gadget size).
- Registered R030 (divided-power bound modulo an ideal). Exploratory notes
  on a hardness route, with a refuted guess recorded as F010
  ([proofs/HARDNESS_ROUTE_NOTES.md](proofs/HARDNESS_ROUTE_NOTES.md)).

## Round 324 — 2026-11-30

- Registered R031 (graph instances of strength modulo an ideal: bounds by
  the independence number and by an alternating minimum rank; rank two iff
  the complement is 3-colourable; \(\sigma_{\rm mod}(Q_{C_7})=2\)), with
  [proofs/GRAPH_STRENGTH_MOD_IDEAL.md](proofs/GRAPH_STRENGTH_MOD_IDEAL.md).
  A reduction from 3-colourability is stated conditionally on Claim X
  (open problem added). No hardness claim.


## Originating-conversation proof recovery (2026-11-29)

- Archive [R006 sharp forcing](proofs/R006_SHARP_FORCING.md), restoring the O(t^{3/2}) probe threshold.
- Archive [R007 linear hardness](proofs/R007_LINEAR_HARDNESS.md): t≤86m, n=O(m^{3/2}); main Paper I hardness proof.
- Archive [HARD02 CLIQUE hardness](proofs/HARD02_CLIQUE_HARDNESS.md): independent alternative.
- Identify the arbitrary-field theorem of Quinlan (2011) for R002 and downstream proofs.
- Update MASTER, registry, dependency graph, open problems, audit and literature. Historical proofs and statuses are preserved; no new tests or external audit.

## Round 325 — 2026-11-30

- Cross-check of the owner's proofs/R006_SHARP_FORCING.md recorded in
  [proofs/R006_SHARP_FORCING_AUDIT.md](proofs/R006_SHARP_FORCING_AUDIT.md):
  no gap; conditional on the cited eigenvalue theorem. R007_LINEAR_HARDNESS
  and HARD02_CLIQUE_HARDNESS queued for the same treatment.

## Round 326 — 2026-11-30

- Cross-check of the owner's proofs/HARD02_CLIQUE_HARDNESS.md recorded in
  [proofs/HARD02_CLIQUE_HARDNESS_AUDIT.md](proofs/HARD02_CLIQUE_HARDNESS_AUDIT.md):
  no gap. Numerical check of its Section 5 (`r326.py`). Claim X of round
  324 is no longer needed for hardness.

## Explicit lower bounds: Phase A and initial Phase B

- Added [literature comparison, proofs LB01–LB04 and exact pilot results](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md).
- Archived executed scripts under experiments/exterior-lb: pilot.py, extra.py, color_collision.py. No claim of exact two-product exclusions from sampled search failures.
- Proved an O(n) upper bound for the XOR-plane family via pair-color compression, removing it from asymptotic candidates. S4 remains the saturation control. Cyclic AP remains under study.
- Updated active scope to the user's exterior-only lower-bound direction, preserving all earlier work and pending-audit statuses.

## Round 327 — 2026-11-30

- Cross-check of the owner's proofs/R007_LINEAR_HARDNESS.md recorded in
  [proofs/R007_LINEAR_HARDNESS_AUDIT.md](proofs/R007_LINEAR_HARDNESS_AUDIT.md):
  no gap; hand check only.

## Round 328 — 2026-11-30

- Added [papers/np_completeness.tex](papers/np_completeness.tex) and its
  PDF (6 pages): self-contained English manuscript of the HARD02 proof
  (CLIQUE to QPD). Author field empty; provenance and review status in its
  Section 9. No new mathematical claim; no status changed.

## Explicit lower bounds: Phase B second batch

- Added [residual divided-power and AP compression note](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md). LB05 is recovered historical Theorem M (not new); LB06 and LB07 await audit.
- New exact results XOR8, XOR9, AP8 have σ=2. Tightened certified intervals for XOR10, AP9 and AP10. Added finite Boolean-equation solver and linear lifting scripts plus actual output; timeouts are unknown.
- Checked 120 planted ideal-membership instances and 8 exact pair-sum representation instances. Added common-factor family calibration.
- Read Karam's 2023 paper §1.2–1.3; its two-partition rank question cannot be identified with our all-three-balanced-partitions rank. No current comprehensive priority claim.

## Round 329 — 2026-11-30

- Cross-check of the owner's EXPLICIT_LOWER_BOUNDS_PHASE_A.md (no gap).
- R032: σ = 2 for the XOR and cyclic AP quartics at n = 8 (SAT witnesses,
  verified). Scripts r329.py, r329b.py, results r329_results.txt.

## Round 330 — 2026-11-30

- Recorded the owner-supplied reconstructed definition of \(d(t)\) (R009)
  in [proofs/R009_DEFINITION.md](proofs/R009_DEFINITION.md), with the
  elementary facts checked (\(d(0)=4\), trivial lower bound). No status
  changed.

## Exterior lower bounds: initial Phase C batch

- Added [LB08–LB11](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md): strength-two full-flattening counterexample, four-partite code candidate, divided-power deficit, invariant quadratic lower bounds and orbit tradeoff.
- Added executed scripts and output under experiments/exterior-lb/phase_c_*. Rechecked four prior certificates; nine pivot-normalized solver branches returned unknown, no exact values newly established for AP9/AP10/XOR10.
- Updated literature with the November 2026 Lean-reported lower bounds for Naslund's two-partition crossing problem; no transfer to the three-partition model claimed.
- Preserved concurrent Phase A audit, R032 and R009 reconstruction.

- Round 330 (continued): [proofs/LOWER_BOUND_METHODS_NOTES.md](proofs/LOWER_BOUND_METHODS_NOTES.md): caps of the available lower-bound methods (R033, F011).

## Round 331 — 2026-11-30

- Cross-check of the owner's EXPLICIT_LOWER_BOUNDS_PHASE_B.md (no gap);
  witnesses re-verified (r331.py); ceiling of residual divided powers
  recorded in LOWER_BOUND_METHODS_NOTES.md.

## Exterior lower bounds: Phase C second batch

- Added [LB12–LB14](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md): improved upper bound, exact canonical-space rigidity and cancellation/charge tradeoffs.
- Executed and archived p=3,5,7 exact restricted lift enumeration, 1200 sparse matrix checks, fixed-factor and balanced witness searches. No exclusion from failed searches.
- Incorporated R033/F011 method-cap note and preserved concurrent R008 audits and AP9/XOR10 unknown results.

## Exterior lower bounds: Phase C third batch

- Added [LB15–LB16](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md): exact restricted strength on eighteen half-dimensional factor spaces, and exact rank amplification of rectangle residuals.
- Archived actual projected-system checks for p=3,5,7 and rank checks for ten odd primes through 31. No new unrestricted lower bound or Phase B exclusion.

## Round 332 — 2026-11-30

- Cross-check of EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md (no gap).
- R034: \(3\le\sigma(Q_3)\le4\), \(R_{2,2}(Q_3)=5\); scripts r332*.py and witnesses in experiments/a-strength/.

## Exterior lower bounds: Phase C fourth batch

- Added [LB17–LB18](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md), exhaustive projected-fiber enumeration for 1533 single-direction/placement combinations at p=3, six direct checks at p=3,5, and local minimality computation for R034's four-product witness.
- Independently verified concurrent R034 four-product witness and measured its outside dimensions; unrestricted Q3 interval now [3,4]. No t=3 decision; solver unknown and heuristic search not exclusions.
- Preserved concurrent R034 and LB08–LB11 audit. Corrected misleading factor-space dimension progress metric in accordance with user feedback.

## Round 333 — 2026-11-30

- Cross-check of EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md (partial for LB13).
- Searches for \(Q_5\) decompositions (unrestricted t = 12, three-pairing (4,4,4), orbit ansatz r333.py): all UNKNOWN; recorded in experiments/a-strength/r333_results.txt.

## Exterior lower bounds: Phase C fifth batch

- Added [LB19–LB21](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md): exact line/plane/triple multiplication intersections for R034 support, higher multiplication kernel, and exclusion of every rank-six lift sharing at least three support dimensions with R034.
- Archived exact finite computations and 43 complete relative one-product decisions, plus three new t=3 UNKNOWN solver runs. All original proof and experiment records retained, including concurrent round 333.

## Round 334 — 2026-11-30

- Cross-check of Phase C_03 and C_04 (partial; see the audit note).
- python-sat available; \(\sigma(Q_3)\le3\) undecided at 570 s with CaDiCaL and Glucose and the normalization of r335.py; plan for a graded elimination recorded.

## Exterior lower bounds: Phase C sixth batch

- Added [LB22–LB24](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md): global trilinear annihilation, complete exclusion of shared planes for Q3, and sixteen injective group-projection constraints.
- Archived all 10795 exact plane checks, analytical exclusion of the final exceptional plane, and 28 slice checks. No solver timeouts or global exclusion in this batch.

## Phase C seventh batch

- Added [LB25–LB26](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md) and complete finite slice-cover enumeration, independently checked surviving first-slice records, and a five-dimensional cover certificate. Concurrent FPT audits preserved without changing active scope.

## Phase C eighth batch

- Added [LB27–LB28](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md), complete slice compatibility and shared pure pair elimination; preserved runnable computation scripts and actual output. No global rank-six exclusion.

## Round 335 — 2026-11-30

- [proofs/Q3_STRENGTH_STATUS.md](proofs/Q3_STRENGTH_STATUS.md): status of \(\sigma(Q_3)\in\{3,4\}\): linear one-variable extension principle, \(\sigma(Q_3|_{x_2=0})\le3\), relaxation data, and why \(n=12\), \(t=3\) is the first instance beyond all known caps. Scripts r336 to r339 (CryptoMiniSat). No decision.

## Round 336 — 2026-11-30

- Q3_STRENGTH_STATUS.md: counting argument corrected (lift variety dimension \(t(2N-2t-1)\); first dimension beyond the caps is 11); division of work and the pure-data interface recorded; r340.py (case (5,4) relaxations).

- Round 336 (continued): r341.py pure-data pipeline (tested on t = 4 witnesses and two t = 3 candidates).

## Exterior lower bounds: Phase C ninth batch

- Added [LB29–LB31](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md), exact pencil-based kernel support classification, graded multiplication cap and joint contraction constraints. Preserved concurrent round 336 pure-data pipeline.

## Round 337 — 2026-11-30

- [proofs/Q3_CASE_54.md](proofs/Q3_CASE_54.md): case (5,4) working notes: two vacuous filters (negative), identity \(\gamma_3(T(c))=\ell(c)C_0\gamma_2(T(c))\), independent sampling evidence for the support bound LB29, gauge normalization \(C_0=B(c)+\ell(c)w\). Scripts r342 to r344b.

## Exterior lower bounds: Phase C tenth batch

- Added [LB32–LB33](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md), complete b=0 dimension-three contraction exclusion, 108 target symmetries, graph recovery and 7616 inconsistent full degree-one systems. Reproduction scripts and actual output archived; 12 unresolved dimension-two orbits listed.
- Preserved concurrent round 337's case (5,4) working notes and failed filters.

## Round 338 — 2026-11-30

- Q3_CASE_54.md sections 5 to 7: branch \(b\ne0\) inside the hyperplane, sizes of the completion problems, location of the degree-two obstruction; r341.py gained options to impose subsets of the degree-two equations; r345 to r347.

## Owner redirection: R034 generalization, batch 1

- Froze Q3 decision, preserved all prior records, recorded user's verification feedback, attributed LB33 graph-lift to R008 step 5.
- Added [LB34: translated three-row R034 gadget](proofs/R034_GENERALIZATION_01.md) and explicit general upper bound p²/3+O(p), with exact multiply-back checks for p=5,7 and larger primes.
- Concurrent round 338 and audits preserved. No continued Q3 decision or optional auxiliary work.

## Round 339 — 2026-11-30

- Scope change respected (MASTER.md, owner): Q_3 decision frozen; no further work by this session on case (5,4) branch \(b\ne0\) or case (6,6). Notes kept in proofs/Q3_CASE_54.md.
- Archived the second solver-produced 4-product witness for \(Q_3\) requested in R034_GENERALIZATION_01.md: experiments/a-strength/r341_Q3_t4_second_witness.txt (verified) and the raw model.
- r349.py: SAT search for orbit gadgets with a free \(x\)-degree-2 residual. A second, sparser three-row gadget at p = 5 (3 + 5 terms); four and five rows per orbit undecided at 260 s. r348.py: unrestricted \(\sigma(Q_5)\le12\), \(\le14\) undecided.

## Round 340 — 2026-11-30

- R035: linear criterion for orbit gadgets and bound on the corrections; evidence (random search by the criterion, SAT) that one product per orbit covers at most three rows. proofs/R034_GENERALIZATION_CLAUDE_01.md; scripts r350*.py.

## Audit session, run 5 (2026-11-30)

- Second AI audit of R002, R003, R028. Correction of Remark 2 in proofs/ADDITIVITY_HIGH_RANK.md (hypothesis U' cap B = 0 added; theorem unaffected). (T) checked exhaustively over F2 for size 4 (audits/scripts/audit_T_affine_nonsingular.c). See audits/.

## Round 341 — 2026-11-30

- R034_GENERALIZATION_CLAUDE_01.md sections 4 and 5: exhaustive check at p = 5 (about \(7.8\cdot10^9\) pairs, no gadget with four rows); the \(H\)-invariant model reduces the barrier question to a subspace-labelling problem (\(\star\)) on \(\mathbb Z_p^2\). Code r351_gen.py, r351.c.

- [R034 step 3 code variants](proofs/R034_GENERALIZATION_03.md): analytic normalized-template classification, exact offset tests, p=5 improved 12-product construction, exact divided-power heights and LB22 extension. Archived scripts and observed results. No unrestricted constant row cap or stronger lower bound.

## Round 342 — 2026-11-30

- R036: problem (\(\star\)): small cases (minimum \(2p\) at p = 3, cost \(3p\) at p = 5), a linear lower bound for the two-class version, counting heuristic predicting \(\approx0.55p^2\). Section 6 of R034_GENERALIZATION_CLAUDE_01.md; r352.py, r353.py.

## Round 343 — 2026-11-30

- R037: superlinear lower bound \(\sigma^H(Q_p)\ge p^{1+\log_72}/12\) for lifts invariant under a translation subgroup of order \(p\) fixing a variable group; proofs/INVARIANT_LOWER_BOUND.md; r354.py.

- [LB38–LB39](proofs/R034_GENERALIZATION_04.md): owner promotes nonharmonic candidate; wider trace-zero pure seed enumeration, exact zero-correction harmonic two-row construction and strength p, verified for seven primes. p5/7 four-row upper now 10/14. Full three-row strength remains unknown. Concurrent R037 preserved.

## Round 344 — 2026-11-30

- R037 self-check (no error; numerical end-to-end test r355.py) and improved exponent \(1+\log_62\approx1.387\) (addendum to proofs/INVARIANT_LOWER_BOUND.md).

- [Two-row compatibility](proofs/R034_TWO_ROW_COMPATIBILITY_02.md): owner verified LB39; all pure projection ranks realized, zero-rank equality classification, and exact non-equivariant local monomial-pair harmonic criterion. Reproduced p5 lambda3 strength 5; restricted tests at p7,11,13 fail for lambda3. [VP/VNP transfer note](proofs/VP_VNP_TRANSFER_NOTE.md) records the characteristic and degree distinctions and uniform spectral pricing ceiling. No unrestricted nonharmonic exclusion.

## Round 345 — 2026-11-30

- proofs/INVARIANT_LOWER_BOUND.md: reduction for subgroups fixing no variable group (problem \(\star\star\)); the method of R037 gives only a linear bound there (recorded as a negative result); limit of symmetrization stated. r356.py (inconclusive search).

## Round 346 — 2026-11-30

- R038: the invariant-lift lower bound holds for all codes with pairwise independent forms (including \(\lambda=3\)) and all four subgroups fixing a variable group, exponent \(2-\log_32\). r357.py.

## Round 347 — 2026-11-30

- papers/invariant_lower_bound.tex and PDF: self-contained manuscript of R037/R038 (all formulas re-derived while writing; no change to the statements). Author field empty; provenance in its Section 7.

## Round 348 — 2026-11-30

- Better configurations for the point-set step (r358.py): exponents 1.398 (\(\lambda=2\)) and 1.435 (\(\lambda=3\)) for the subgroup fixing the x-group.

## Round 349 — 2026-11-30

- Upper side of problem (star): LB34 induces cost \(p^2-O(p)\) (r359.py); direct solution of cost 30 at \(p=7\); precise transfer statements (descent factor \(\operatorname{ord}_p(2)\)). No new registry entry.

## Round 350 — 2026-11-30

- F015: direct SAT search for cheap invariant balanced decompositions of Q_5 inconclusive (all UNKNOWN).

## Round 351 — 2026-11-30

- R039: the point-set step of R037/R038 is the sums-differences problem; exponent 1.4378 for \(\lambda=2\) (Lemm), ceiling 1.4545 (Katz–Tao); \(\lambda=3\): 1.4354 (own configuration).

## Round 352 — 2026-11-30

- R039 extended to all four subgroups; \(\lambda\ge3\): exponent 1.4563 from a weighted seven-point configuration (entropy form); r360.py.

## Round 353 — 2026-11-30

- R039 exponents improved: 1.4596 (\(\lambda=3\)), 1.4680 (\(\lambda=4\)), 1.4717 (\(\lambda=5\)); r361.py, r361b.py.

## Round 354 — 2026-11-30

- Manuscript papers/invariant_lower_bound.tex/pdf updated (Section 6: sums-differences connection, R039, table); type-class lemma making the \(\lambda\ge3\) exponents independent of the quoted entropy/cardinality equivalence.

## Round 355 — 2026-11-30

- R035 criterion applied to \(\lambda=3\) (r362.py): no three-row orbit product among 82 876 valid sparse pairs at p = 7 and 23 533 at p = 11 (control \(\lambda=2\): 61 of 25 393). Evidence only.

## Round 356 — 2026-11-30

- R040: five-row two-product orbit gadget for \(\lambda=3\); \(\sigma\le\tfrac25p^2+O(p)\) for primes \(7\le p\le199\) (verified), general \(p\) open; r363.py to r366.py.

## Round 357 — 2026-11-30

- R040 proved by hand for all primes and generalized to every \(\lambda\) (closed-form gadget, rows \(\{0,\gamma,\lambda-1,\lambda,\lambda+1\}\)); r367.py.

## Round 358 — 2026-11-30

- R041: hub-and-spokes construction, \(1+m\) products per orbit for \(2+3m\) rows, every \(\lambda\); r368.py to r370.py. Packing question open.

## Round 359 — 2026-11-30

- R042: full verified decompositions for \(\lambda=3\): 57 products at \(p=11\) (previous best 61), 121 at \(p=17\), ..., 736 at \(p=43\); witnesses and independent verifier r372.py.

## Round 360 — 2026-11-30

- R043: \(\lambda=3\) records improved (77 at p = 13, 152 at p = 19, ..., 691 at p = 43); \(\lambda=2\): hub-and-spokes does not beat LB34 (more corrections).

## Round 361 — 2026-11-30

- R044: tiling theorem; \(\sigma(Q_p^{(\lambda=3)})\le\frac{23}{68}p^2+O(p)\) for all primes (tiles up to N = 68); r374.py to r376.py.

## Round 362 — 2026-11-30

- Proposition rows \(\le\) pure monomials; exhaustive search for four-row spokes at p = 11 (none); three-rows conjecture recorded in OPEN_PROBLEMS.md.

## Round 363 — 2026-11-30

- No proof of the three-rows conjecture. New: joint-cancellation two-product gadget covering six rows for \(\lambda=3\) (ratio exactly 3; verified at p = 7, 11, 13; closed form and tiling pending); r378.py to r380.py.

## Round 364 — 2026-11-30

- Correction: the six-row joint gadget of round 363 is sporadic (p = 7, 11, 13 only); F016. R044 remains the best general bound for \(\lambda=3\).

## Nonharmonic two-row checkpoint: block localization refuted

- [LB42](proofs/R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md) gives explicit minimal single-row counterexamples at every pure projection dimension. Exhaustively checked two correction families at p=3 and p=5.
- Ran the full p=7, lambda=3, seven-product Boolean instance in Z3. Result UNKNOWN (timeout). Archived the script and actual output in `experiments/exterior-lb/r034_generalization/block_decomposition/`. Strength remains in [7,8].

## Two-row joint cover obstruction

LB43 excludes the coordinate-coordinate zero-pure-lift case analytically. Exhaustive checks covered p=5 and p=7, lambda=3. [Proof](proofs/R034_TWO_ROW_COORDINATE_COVERS.md)

## Single coordinate cover excluded

LB44 uses the symmetry of the first row's correction coefficients. Projected cover pairs at p5 and p7: 36 and 48, zero survivors. [Proof](proofs/R034_ONE_COORDINATE_COVER.md)

## LB45: zero pure lift excluded for two distinct code rows

Analytic for p>=5, with a finite extension at p=3. All 823543 first covers tested at p7 lambda3; 24 give zero projected second row, all coordinate and excluded by LB44. [Proof](proofs/R034_ZERO_PURE_LIFT_EXCLUSION.md)

## LB46: common-divisor localization in the rank-two branch

Proved the exact one-coordinate intersection and enumerated ordered cover pairs at p5 and p7. [Proof](proofs/R034_RANK_TWO_COMMON_DIVISOR.md)

## LB47: all 168 common-divisor cover pairs excluded

Puncturing the common coordinate forces incompatible matchings. Recorded the unique residual pure pencil type, proof, script and observed outputs. [Proof](proofs/R034_RANK_TWO_PENCIL_EXCLUSION.md)

## Round 365 — 2026-11-30

- F017: SAT search for 10-product decompositions of Q_5 invariant under a translation fixing no group (and, for comparison, the x-fixing one): both UNKNOWN, encoding not yet calibrated; r381.py.

## Round 366 — 2026-11-30

- F018: exact SAT encoding fails calibration (known 13-product instance UNKNOWN); F017 results void of information.

## Round 367 — 2026-11-30

- r382.py restricted exact encoding: calibrated (finds sigma(Q_5) <= 12 in 21 s); Q_5 = three orbits of the translation (1,1) fixing no group (15 products, no corrections); 10 to 13 for that shift UNKNOWN.

## Round 368 — 2026-11-30

- F019: p = 7 pure orbit decompositions for the shift (1,1) not found (21 and even 28 products UNKNOWN).

## Round 369 — 2026-11-30

- Sparsest three-orbit decomposition of Q_5 (shift (1,1)): 11 monomials; chain mechanism, 5 diagonals for 3 orbit products (ratio 5/3); r383.py.

## Round 370 — 2026-11-30

- F020: library method for the shift (1,1): two-monomial factors cover at most two diagonals; r384.py.

## Round 371 — 2026-11-30

- F021: designed 3+3 products for the shift (1,1) give no gain; the no-fixed-group direction is closed for now; r385.py.

## Round 372 — 2026-11-30

- Exhaustive data (r386.py, p = 7, 11): one orbit product with P' a monomial and connected P of <= 4 monomials covers <= 3 rows (lambda = 2) and <= 2 rows (lambda = 3). No proof.

## Round 373 — 2026-11-30

- Line picture (section 26): the row criterion for one orbit product becomes an incidence problem for three line families (slopes 0, infinity, lambda) and the diagonal; harmonic slopes iff lambda in {-1, 2, 1/2}. Bound not yet proved; r387.py check.

## Round 374 — 2026-11-30

- Star lemma (section 27): the six non-yzw constraints of the single-product criterion are XORs of stars on F_p; support bound for singly occupied lines; r388.py check. Bound still not proved.

## Round 375 — 2026-11-30

- R045: sigma(Q_11) <= 48 (lambda = 2; was 49), by re-choosing LB34's linear parts in the criterion kernel to lower the correction rank (r390.py, r391.py); no improvement at p = 7, 13, 17, 23. LB34 corrections are rank-optimal for its own linear parts.

## Round 376 — 2026-11-30

- R046: sigma(Q_11) <= 56 for lambda = 3 (was 57) by kernel optimization (r392.py). lambda = 2: longer multi-row searches at p = 13, 17 give no gain; analysis of the p = 11 saving (end of LB34's correction chain removed).

## Round 377 — 2026-11-30

- R047: exact SAT for the correction rank (r393.py): sigma(Q_7) <= 24 for lambda = 2 and 3, sigma(Q_13) <= 70 for lambda = 2; within fixed pure parts 12 (p=5) and 48 (p=11) are optimal (UNSAT one below), 24 optimal for lambda = 3 at p = 7.

## Round 378 — 2026-11-30

- R048: sigma(Q_17) <= 108 (lambda 2), sigma(Q_13) <= 76 (lambda 3). Row-restricted SAT locates the saving: rows {0,1} at p = 7, 13; rows {0,3,9} at p = 11.

## Direct p7 two-row decision checkpoint

[Solver, coverage justification and outputs](experiments/exterior-lb/r034_generalization/decision_p7/README.md). Both unrestricted exact-rank encodings returned UNKNOWN for lambda=3 at rho=8 through 14. LB39's lambda=2 certificate recovered and independently multiplied back at rho=14. Recovered the previously unpublished workspace frontier, added translation-canonical pairing words and processed an unrestricted rho=9 leaf. Continue from frontier.json; no new branch theorem or exact nonharmonic decision.

## Round 379 — 2026-11-30

- R049: LB34 minus one verified for every prime 7 <= p <= 43 (new records at p = 19..43) and sigma(Q_17^(3)) <= 120; minimal four-monomial form of the saving for p = 1 mod 3.

## Round 380 — 2026-11-30

- R050: LB34 minus one proved for all primes p = 1 mod 3 (closed form, four monomials, hand proof); closed form for p = 2 mod 3 verified up to 59; sigma(Q_19^(3)) <= 151. r394.py.

## Round 381 — 2026-11-30

- R050 completed: LB34 minus one proved for p = 2 mod 3 (hand proof, explicit corrections); hence for all primes p >= 5. LB34 minus two: restricted searches UNSAT, unrestricted UNKNOWN.

## Round 382 — 2026-11-30

- R051: explicit corrections for the lambda = 3 five-row gadget (4 floor(p/5) + 1 instead of (9p-3)/2). New manuscript papers/upper_bounds_Qp.tex/pdf (Theorem A = R050 with proofs, Theorem B = R051, records).

## Round 383 — 2026-11-30

- R052: explicit correction count for hub-and-spoke tiles; sigma(Q_p^(3)) <= (23/68) p^2 + 320 p + 39 for p > 228. LB34 minus two at p = 7: no result this round. r396.py.

## Direct p7 search: affine parity words

[Computational checkpoint](experiments/exterior-lb/r034_generalization/decision_p7/README.md). The lambda-three action has 42 coordinate maps and 6,394,144 complete parity-word orbits. The relabelled LB39 control passed independent expansion and rank verification. All-threes unrestricted leaves at rho 8 through 14 and rho-ten and rho-eleven zero prefixes timed out. No certified global exclusion or nonharmonic witness. Verified disjoint frontier coverage at each rank, with 26 pending leaves. Continue via resume.py.

## Round 384 — 2026-11-30

- Verified lambda = 3 decompositions for p = 47, 53, 59, 61, 67 (850, 1065, 1253, 1350, 1597); table of best explicit bounds (section 38). LB34 minus two: local row sets at the second chain end UNSAT at p = 13.

## Round 385 — 2026-11-30

- F022: richer-class exact SAT at p = 5 fails calibration (cannot recover 12); r397.py.

## Round 386 — 2026-11-30

- R053: complete enumeration of single products with P' a monomial and |P| <= 3 (all configurations): lambda = 3 at most 2 rows, lambda = 2 at most 3 rows, for the listed primes; r398.py, r399.py.

## Round 387 — 2026-11-30

- R054: proof for all primes that one orbit product with P' a monomial and |P| <= 2 covers at most 3 rows, at most 2 unless lambda in {2, 1/2, -1}; lambda = 3 bound 2 for all p >= 7. Graph criterion (r400.py) checked against linear algebra. Manuscript papers/upper_bounds_Qp.tex: R052 (Theorem 4), R054 (Theorem 5), table to p = 67.

## Round 388 — 2026-11-30

- R055: single product with |P| = 3: share1+pair case proved for all lambda, p (at most 2 rows); share3 at most 2 rows for lambda = 3 up to p = 23 (r402.py); heredity conjecture checked at p = 11, 13 (r403.py).

## Round 389 — 2026-11-30

- R056: proof of the share3 case by peeling and a case analysis on the gamma/delta counts; with R054, R055(a): one product with P' a monomial and |P| <= 3 covers at most 2 rows for non-harmonic lambda, all primes. r404.py maxima by kind. Manuscript Theorem 5 extended.

## Round 390 — 2026-11-30

- R057: one product with |P'| = |P| = 2 covers at most 2 rows for lambda = 2, 3, p <= 29 (r405.py, calibrated); 12(p-1) two-row configurations. Manuscript: self-contained Section 5 with full proofs of R054-R056 (6 pages).

## Round 391 — 2026-11-30

- R057 extended to p = 31; Lemma A (a sharing pair grounds one class) and reduction of R057 to two component statements, both verified at p = 13, 17, 19 (r406.py, r407.py). Remark: the three-rows conjecture is trivial for small pure parts.

## Round 392 — 2026-12-01

- Three-rows conjecture, single product with larger pure parts: exhaustive |P| = 4 (p = 11), 5, 6 (p = 7) over sharing monomials and hill climbing |P| <= 6 (p = 11): max 2 rows for lambda = 3, 3 for lambda = 2; never above the conjectured bound (r408.py, r409.py). No new registry entry (evidence only).

## Round 393 — 2026-12-01

- Hill climbing with general P' (<= 3) and P (<= 4) at p = 11: max 2 rows (lambda = 3), 3 (lambda = 2) (r410.py). R057 structure: no mixing of the two pairs' grounds (r411.py). C1, C2 proofs open.

## Round 394 — 2026-12-01

- R057: K0 has no pi0-edge (proved); components of K0 have 1 or 3 classes (path K0-pi1-v-pi0-w) at p = 11, 13 (r412.py). Manuscript Section 6 updated with the three-rows evidence and R057.

## Round 395 — 2026-12-01

- R057 structure: component of K0 is {K0} or a path K0-v-K1 (r413.py); C2 configurations with a row are P = P' or all-sharing (r414.py). Proofs still open.

## Round 396 — 2026-12-01

- R057 partial proofs: C2 for P = P' (at most one row), structure of the all-sharing case (P + P' = product of two binomials when both pairs are disjoint), joining mechanism for the component of K0 (r415.py confirms it is the only one at p = 11).

## Round 397 — 2026-12-01

- R057: classification of pi1-edges at K0 (only the joining mechanism occurs, p = 11, 13; r416.py); e = 0 sub-case of the excluded cases proved.

## Round 398 — 2026-12-01

- R058: R057 proved for all primes when both pairs share a variable (component of K0 is {K0} or K0-v-K1; exclusion of other edges by the trace condition).

## Round 399 — 2026-12-01

- Manuscript: Proposition (two binomials) with R058 and C2 for P = P' (proofs). Classification of valid partners of a non-sharing pair (section 53).

## Round 400 — 2026-12-01

- R057: Lemma Z proved (if both pairs consist of equal-type monomials, no row is covered; parity functional on yzw-classes); class counts for a disjoint pair (r417.py, r418.py).

## Round 401 — 2026-12-01

- R057: Lemma M (parity certificate for one equal-type and one different-type pair), section 55.

## Round 402 — 2026-12-01

- R057: Lemma E proved (disjoint equal-type pair forces equal-type partner; with Lemma Z no row); data: in the remaining configurations every covered row is itself grounded (r419.py).

## Round 403 — 2026-12-01

- R057: in the remaining configurations every grounded class is isolated (r420.py, p = 11); isolation lemma would finish R057 for all primes (section 57).

## Round 404 — 2026-12-01

- Correction: section 57 claimed grounded classes are isolated; r421.py shows edges between grounded classes exist. Corrected statement: components of grounded classes contain no other class (section 58). No new result.

## Round 405 — 2026-12-01

- R057: remaining configurations reduced to two all-sharing families (A) perfect matching, (B) partner sharing a variable (r422.py; reduction of classes 2-4 and self-cancelling proved).

## Round 406 — 2026-12-01

- R059: R057 proved for all primes (|P'| = |P| = 2: at most 2 rows), via partner classification of a disjoint pair of different types and profile-separated peeling in the two all-sharing families.

## Round 407 — 2026-12-01

- R059 audit: family (A)/(B) spans checked by r423.py at p = 11, 13 (no failure). Manuscript: Theorem 8 (R059) with condensed proof.

## Round 408 — 2026-12-01

- R060: monomial P' and P of the same type (any number of monomials): at most 2 rows, via the polynomial algebra F_2[x]/(x^p-1) on each line (r424.py).

## Round 409 — 2026-12-01

- R061: monomial P' with arbitrary P: reduction to monomials sharing a variable with m0; at most 2 rows when both other types occur, and when P has one type different from m0.

## Round 410 — 2026-12-01

- R062: one product with a monomial P' covers at most 3 rows for every P (three-rows conjecture for k = 1 with monomial P').

## Round 411 — 2026-12-01

- R062 audit with random large P (r425.py): never above 3 rows, 3 only for harmonic lambda. Manuscript Theorem 9 (monomial P', any P).

## Round 412 — 2026-12-01

- R062 sharpening: at most 2 rows when the gamma part has at least three W-indices (proved); three-row products at lambda = 2 all contain an R054 pair (r426.py).

## Round 413 — 2026-12-01

- R063: one product with a monomial P' covers at most 2 rows for every P when lambda is not harmonic (in particular lambda = 3).

## Round 414 — 2026-12-01

- R063 targeted audit (r427.py): no violation; manuscript Theorem 9 extended with the non-harmonic bound 2.

## Round 415 — 2026-12-01

- Data for binomial P' with larger P (r410.py, r428.py at p = 11): lambda = 3 at most 2 rows; lambda = 2 at most 3, only with a monomial on one side. No new result.

## Round 416 — 2026-12-01

- Data: sharing binomial P' with |P| = 3 (p = 7, exhaustive, r429.py): lambda = 3 at most 1 row, lambda = 2 at most 2. No new result.

## Round 417 — 2026-12-01

- Data on the signature structure of valid P for a sharing binomial P' (r430.py): no monomial disjoint from both; type constraints when P' has two types. No new result.

## Round 418 — 2026-12-01

- Partial reduction for a sharing binomial P' of two types: monomials sharing with one side have that side's type; monomials disjoint from both are translates of a or b (section 72).

## Round 419 — 2026-12-01

- R064: normal form P = sigma(x+y) + sL + eps xy for P' = s(x+y) of two types (translates come in whole copies and are deleted).

## Round 420 — 2026-12-01

- R064 normal forms: random check (all valid, at most 2 rows for all lambda tested, r431.py); lemma for eps = 1 (X- and Y-groups contribute at most one vector each).

## Round 421 — 2026-12-01

- Partial: support lemma for the Y-group in the normal form with eps = 0, L = 0 (|T| <= |C|+1). No new result.

## Round 422 — 2026-12-01

- Map of the single-product theory (section 76). No new result.

## Round 423 — 2026-12-01

- R065: normal form P = sigma(x+y) (2 <= |sigma| <= p-2): at most one row; usable yzw span is <K0, E_{y0}> (r432.py confirms dimension 2).

## Round 424 — 2026-12-01

- Data on the group spans of the full normal form (r433.py); sigma empty (all monomials contain s) is the special sub-case. No new result.

## Round 425 — 2026-12-01

- R066: normal form with sigma empty (P = sL + eps xy): at most 2 rows.

## Round 426 — 2026-12-01

- Audit of R065, R066 (r434.py, no violation); mixed case data at most 1 row.

## Round 427 — 2026-12-01

- Mixed normal form: matching equations written; targeted instances with the coupling (r435.py) never exceed 1 row. No new result.

## Round 428 — 2026-12-01

- Mixed normal form: finite-support lemma when one shift is uncoupled (partial). Direction change: next rounds test k = 2.


### R034 direct decision checkpoint: incidence graph normalization

The full coordinate group has order 336 at lambda three, giving 804,460 formal parity-word orbits. A replayable coordinate map sends every 01 prefix to 00, skipping seven duplicate leaves across the seven ranks. The harmonic template returned SAT and independent multiplication recovered the target at pure rank 14. The unrestricted prefix 0 timed out at ranks 12, 13 and 14. The frontier audit verifies 28 pending leaves and zero unrestricted UNSAT records awaiting certification. The nonharmonic strength remains in {7,8}. See [proof, reproduction and scope](experiments/exterior-lb/r034_generalization/decision_p7/INCIDENCE_NORMALIZATION.md).
## Round 429 — 2026-12-01

- k = 2 search (r436.py, calibrated on R040): lambda = 3 best 5 rows (the five-row gadget), lambda = 2 best 6 (= 3k); no counterexample to the three-rows conjecture.

## Round 430 — 2026-12-01

- Searches with k = 2 (binomial P' allowed, |P| <= 6) and k = 3 at lambda = 3: best 5 and 8 rows (r437.py) = 3k - 1, matching hub-and-spokes; refined conjecture recorded in OPEN_PROBLEMS.

## Round 431 — 2026-12-01

- k = 4 at lambda = 3: 11 rows; k = 3 at lambda = 2: 9 rows (r437.py). F023: the 3k - 1 refinement fails at p = 13 (two products, 6 rows, lambda = 3, 5, 8; r438.py independent check); restated for large p.


### R034 direct decision: coefficient simplification

At pure rank eight the existing LB47 equations imply all 5,985 pure quartet equations. Compiling this identity and explicit zero coefficients leaves 2,870 quartic equations with 71,400 bilinear term occurrences. Unrestricted leaves 00 and 02 at rank eight timed out. The audited frontier contains 32 pending leaves across ranks 8 through 14; the next leaf is 03 at rank eight. The LB39 control passed independent multiplication at rank fourteen. The matching nonharmonic support has a replayable forced off-target coefficient. Unrestricted nonharmonic strength is still in {7,8}. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COEFFICIENT_SIMPLIFICATION.md).

## Round 432 — 2026-12-01

- F024: six-row pairs at p = 13 used for a full decomposition: 82 products (verified), worse than 76. New tool r439/r440 (decomposition from pure parts, witness for r372).

## Round 433 — 2026-12-01

- The 4-product 11-row system at p = 11 gives 65 products (verified), worse than 56; SAT on the kernel UNKNOWN. No new result.

## Round 434 — 2026-12-01

- Manuscript Section 6: k-product evidence, special primes, single-product summary.

## Round 435 — 2026-12-01

- Two-product data: p = 7 is also special for lambda = 3 (six-row pair, lambda^2-lambda+1 = 7), p = 13 second six-row pair; p = 11, 19 give 5. No new result.

## Round 436 — 2026-12-01

- Six-row pairs analysed: each product alone covers 1 or 2 rows, three rows come from cross-product cancellation. No new result.


### R034 direct decision: exact fixed-pure completion

Both calibrated pure lists have cubic rank 259, leaving 35 kernel variables per row. Unrestricted mixed completion on the harmonic list recovers a verified rank-14 seven-product solution. The corresponding nonharmonic list has seven forced off-target terms, replayed independently from singleton triples. The varying-pure search now drops redundant double-row coefficients. Rank-eight 03 and rank-nine 00 timed out; 36 pending leaves cover ranks 8 through 14 with the recorded symmetry skips. The strength remains in {7,8}. [Derivation, scope and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/FIXED_PURE_COMPLETION.md).

## Round 437 — 2026-12-01

- Exhaustive family scan (r442.py): six-row pairs exist at p = 11 for lambda = 3 (verified by r438.py). Corrections to sections 84, 85, 89; F026 (hill-climbing maxima are not upper-bound evidence).

## Round 438 — 2026-12-01

- Exhaustive family scan: no six-row pair at p = 17 (554 880 configurations), none in half of p = 19 (r442c.py).

## Round 439 — 2026-12-01

- Family scan at p = 19 99 percent complete, no six-row pair; six-row pairs appear only at p = 11, 13 (small-prime coincidences).

## Round 440 — 2026-12-01

- Manuscript Section 6 corrected (six-row pairs at small primes; hill-climbing maxima unreliable).

## Round 441 — 2026-12-01

- Mixed normal form data (r443.py): yzw span of dimension <= 4 with at most 2 unit vectors. No new result.


### R034 direct decision: projection tests on varying pure factors

The unrestricted encoder now includes all 2,660 odd-target boxes with two singleton axes; the tests use only pure coefficients. An independently generated table matches exactly. Rank-nine leaves 02 (266 probes) and 03 (full probes) timed out; the replayed partition has 38 pending leaves over ranks 8 through 14. The rank-14 harmonic control passed independent expansion; the negative template control retains its forced-coefficient certificate. The unrestricted decision is open. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/PURE_PROJECTION_CUTS.md).
## Round 442 — 2026-12-01

- Mixed normal form: K0 is always a unit (trivial lemma). Exhaustive check (|sigma|,|L|)=(1,1) at p=7,11: at most 2 yzw units; unit rows <= 2 (lambda=2), <= 1 (lambda=3). Scripts r444, r444b, r444c. No registry change.

## Round 443 — 2026-12-01

- (|sigma|,|L|)=(1,1) exhaustive at p=13 (r444c split by permutation). Second unit only for eps=0 and l in {g^d x, g^d y, g^-2d x, g^-2d y} where sigma=g^d s (r445). No registry change.


### R034 direct decision: partition of the all-threes word

The all-threes leaf requires 42 nonzero pure columns, subsuming all 2660 box probes. Split by first nonzero active-row indices; replayed cover has 54 pending leaves. Rank-nine parent and first child timed out at 120 and 15 seconds. The rank-14 harmonic control passed witness multiplication on its measured word. The nonharmonic decision remains open. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COLUMN_OWNERS.md).
## Round 444 — 2026-12-01

- New: R067 (PENDING AUDIT), the mixed case |sigma|=|L|=1: explicit yzw span; second unit only for eps=0, l in g^d{x,y} or g^-2d{x,y}; rows <= 1 (non-harmonic), <= 2 (harmonic). Section 98; spans verified by r446.py at p=7,11,13.

## Round 445 — 2026-12-01

- Manuscript: R067 added to Section 5 (Theorem thm:mixed). Exhaustive (|sigma|,|L|)=(1,2) at p=7 (all) and p=11 (one permutation): R067 bound persists. r447.py.

## Round 446 — 2026-12-01

- (|sigma|,|L|)=(1,2): the two-unit configurations are exactly four explicit families (r448.py, p=7 and 11). Section 100. No registry change.

## Round 447 — 2026-12-01

- New: R068 (PENDING AUDIT), support lemma for one group of the mixed form with any L (eps=0). Section 101; r449.py verification at p=7,11.

## Round 448 — 2026-12-01

- (1,2) mixed case: eps=0 second unit proved to be (x-2e,y-c) (same as R067 family B); p=13 exhaustive (lambda=3, one permutation): at most 1 row. Section 102. No registry change.

## Round 449 — 2026-12-01

- New: R069 (PENDING AUDIT), S-group lemma for eps=1 explaining the (1,2) families L={g^d x,g^d y} and {g^-d/2 x,g^-d/2 y}; never two rows. Section 103; r450.py.

## Round 450 — 2026-12-01

- Manuscript Section 5: R068 and R069 added (paragraph "Two further monomials sl"). Section 104: plan for the uniqueness step. No registry change.

## Round 451 — 2026-12-01

- New: R070 (PENDING AUDIT), S-group support lemma for eps=1 and any L. Section 105; r451.py.

## Round 452 — 2026-12-01

- New: R071 (PENDING AUDIT), mixed case |sigma|=1, |L|=2: rows <= 1 non-harmonic, <= 2 harmonic; exact list of second units. Section 106; r452.py (symbolic), r452b.py (span check p=7,11).

## Round 453 — 2026-12-01

- Manuscript Section 5: R070 and Theorem thm:mixed2 (R071). OPEN_PROBLEMS.md: single-product status under the three-rows conjecture. Section 107. No registry change.

## Round 454 — 2026-12-01

- |sigma|=1, |L|=3 exhaustive at p=7: at most 1 unit row for lambda=2 and 3; two second-unit families (eps=0). Section 108; r453.py, r453b.py. No registry change.

## Round 455 — 2026-12-01

- |L|=3 second unit explained ([sigma x y], never two rows); |L|=4 at p=7: at most 1 row, one eps=1 family. Conjecture: |sigma|=1, |L|>=3 gives at most 1 row. Section 109; r455.py. No registry change.

## Round 456 — 2026-12-01

- New: R072 (PENDING AUDIT), singleton solutions of one group of the mixed form. Section 110; r456.py.

## Round 457 — 2026-12-01

- |L|=3 exhaustive at p=11 (two assignments, x fixed by the row shift): at most 1 row for lambda=2 and 3. Conjecture recorded in OPEN_PROBLEMS.md. Section 111; r457.py. No registry change.

## Round 458 — 2026-12-01

- |sigma|=2, |L|=1,2 exhaustive at p=7 (all) and p=11 (one assignment, x fixed): at most 1 row for lambda=2 and 3; |L|=1 gives only K0. Section 112; r458.py. No registry change.

## Round 459 — 2026-12-01

- New: R073 (PENDING AUDIT), group lemmas for |sigma|=2, |L|=1. Section 113; r459.py.

## Round 460 — 2026-12-01

- New: R074 (PENDING AUDIT), |sigma|=2 with L in one group: only unit K0 (eps=0; eps=1 with |L|=1); |sigma|=2, |L|=1 gives at most one row. Section 114 (also corrects an over-claim in the first checker version); r460.py.

## Round 461 — 2026-12-01

- New: R075 (PENDING AUDIT), Y-group structure for |sigma|=k>=2 with L in X, and a conditional unit result. Section 115; r461.py data (k=2..4, p=7,11,13).

## Round 462 — 2026-12-01

- New: R076 (PENDING AUDIT): |sigma|=k (2<=k<=p-2), L in one group, eps=0: only unit K0, at most one row. Section 116; r462.py.

## Round 463 — 2026-12-01

- Direction change: single-product upper-bound programme closed at R076. New plan in proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md (R007/R008 positioning; explicit lower bounds). LITERATURE.md: Brand–Kaski–Wang 2026 does not cover S_{2,2}, exterior algebra, char 2, or FPT. No registry change.

## Round 464 — 2026-12-01

- R007 transfer analysis to ordinary quartic strength S_{2,2}: gadgets transfer in char != 2; the forcing step (R006/R029) is the obstacle; plan for a symmetric R006. proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md. No registry change.

## Round 465 — 2026-12-01

- New: R077, R078 (PENDING AUDIT), symmetric dual-representative and kernel-bound lemmas (alg. closed, char != 2), first half of a symmetric R006 toward NP-hardness of quartic strength S_{2,2}. experiments/s22/r465.py.

## Round 466 — 2026-12-01

- New: R079 (PENDING AUDIT), symmetric high-rank forcing; exact one-product gap survives. Remaining for S_{2,2} hardness: symmetric anchor theorem and commutative relative construction.

## Round 467 — 2026-12-01

- New: R080 (PENDING AUDIT), symmetric anchor with lift uniqueness (disjoint blocks). Remaining for quartic-strength hardness: commutative relative construction.

## Round 468 — 2026-12-01

- New: R081 (commutative relative construction, Boolean blocks, local squares in U), R082 (NP-hardness of quartic strength S_{2,2} over C), both PENDING AUDIT. Forward direction computer-checked (experiments/s22/r468.py, with negative control).

## Round 469 — 2026-12-01

- Adversarial self-audit of R077-R082: no gap; factor-1/2 convention for lifts of products made explicit. No status change.

## Round 470 — 2026-12-01

- New manuscript papers/quartic_strength_hardness.tex (3 pages, compiled without errors): NP-hardness of quartic strength over C (R077-R082). No registry change.

## Round 471 — 2026-12-01

- New: R083 (PENDING AUDIT): quartic strength hardness over every field of char != 2; NP-complete over F_q (q odd). Calibration r471.py.

## Round 472 — 2026-12-01

- Manuscript quartic_strength_hardness.tex updated to all fields of char != 2 (4 pages). F027: kernel-bound rigidity gives no explicit lower bound beyond n^{2/3}. No registry change.

## Round 473 — 2026-12-01

- Scope correction: R082/R083 concern the (2,2)-strength S_{2,2}, not full Schmidt rank; manuscript and registry wording fixed; open problem recorded.

## Round 474 — 2026-12-01

- R084 (PENDING AUDIT, likely folklore): restriction formula for full strength; full-strength hardness reduced to a robustness statement; repairs listed, not done.

## Round 475 — 2026-12-01

- New: R085 (PENDING AUDIT), robust forcing under codim-a restrictions; full-strength hardness reduced to relative robustness of the R081 gadget (open; thick-gadget repair planned).

## Round 476 — 2026-12-01

- Thick-gadget analysis for full strength: per-block steps survive, global accounting fails (F028). Full strength stays open. Next: detailed manuscript of R082/R083.

## Round 477 — 2026-12-01

- Detailed manuscript papers/quartic_strength_hardness_full.tex (7 pages): full gadget, ideal criterion, guard table with source uniqueness, explicit parameters (n=O(m^6), t=O(m^3) general fields), coefficient check, appendix of computer checks. No registry change.

## Round 478 — 2026-12-01

- Verification pass on R081 steps 3-5 (no gap); numerical null-space check of step 4 (r478.py, s=2,3). Detailed manuscript appendix updated.

## Round 479 — 2026-12-01

- Direction: FPT algorithm for S_{2,2} over F_q (transfer of R008); transfer table written; obstacle: gauge normalization (y^2 terms). Options (a) higher degree and (b) summary paper set aside (reasons recorded).

## Round 480 — 2026-12-01

- New: R086 (PENDING AUDIT): S_{2,2} NP-complete over F_2[x] via the exterior result R007 (disjoint-block anchor). F029: R008 gauge step does not transfer directly to F_q; FPT for S_{2,2} open.

## Round 481 — 2026-12-01

- R086 verified: forward decomposition uses disjoint factor pairs; computer check in F_2[x] (r481.py, with controls). Detailed manuscript: section on characteristic two.

## Round 482 — 2026-12-01

- New: R087 (PENDING AUDIT): exterior strength and S_{2,2} NP-complete over every F_{2^k}; with R083, S_{2,2} NP-complete over every finite field.


### R034 frozen-frontier measurement

Submitted 54 leaves plus one overlapping diagnostic parent to a local four-worker pool. Both hour-budget priority tasks started. No unrestricted result at launch. The independently verified harmonic control took 0.242 s with Z3 and 11.419 s with the native-XOR backend including translation. Queue remains 54; automatic splitting disabled. See [measurement](experiments/exterior-lb/r034_generalization/decision_p7/LONG_MEASUREMENT.md).

## Round 483 — 2026-12-01

- Manuscript updated to all finite fields; rigidity survey note (item 2): unconditional explicit bounds are rigidity-hard and Q_p is of the non-rigid structured type; conditional route recorded as an idea. LITERATURE entries.

## Round 484 — 2026-12-01

- Conditional explicit-lower-bound route examined (Bjorklund-Kaski/Pratt mechanism): negative for strength with current results (F030).

## Round 485 — 2026-12-01

- Consolidated status file proofs/STATUS_CLAUDE_2026-12-01.md (new results, evidence, closed routes, impact, ranked directions). Additivity of strength on direct sums checked in literature: only Waring-rank (symmetric Strassen) results found; treated as hard.

## Round 486 — 2026-12-01

- FPT over F_q: per-direction kernel freedom explained; options (i), (ii) do not close the gap; data r486 shows nonzero kernels occur. F029 stands.

## Round 487 — 2026-12-01

- Additivity sweep (a-strength, F2, fresh SAT encoder r487): 1+1 additivity on 68 random direct sums, no counterexample; 2+1 cases UNKNOWN under budget.


### R034 long-budget recovery

The four local jobs lost their processes before emitting terminal status. Four partial logs are archived as interrupted. No verified closure; 54 leaves remain. A read-only Actions matrix is defined for the frozen frontier plus the overlapping diagnostic parent. Workflow publication alone is not evidence of execution.
## Round 488 — 2026-12-01

- ADD-K2 structured procedure r488 (SPLIT killers + Lemma FO + Sp(4)-gauge fixed-form SAT); controls pass; no instance decided within batch limits.

## Round 489 — 2026-12-01

- ADD-K2 [comp]: s(T+xuv)=3 for 14/14 random 6-variable T with s(T)=2 (GL3 symmetry + FO3 filter; controls 5/5).


### R034 persistent runner checkpoint

GitHub Actions run 46620607065 on commit 733c29f produced 38 checked timeout artifacts, including the overlapping one-hour rank-nine diagnostic parent and 37 distinct half-hour leaves. The rank-ten 00 priority leaf was still in progress at this snapshot. Each artifact was matched to its command, native solver status and timeout reason. No closed leaf or split; 54 pending. Retrieve the remaining 17 artifacts before evaluating final batch performance. Raw logs and provenance are in decision_p7/run46620607065.

## Round 490 — 2026-12-01

- R088 [comp]: ADD-K2 holds for every cubic in <= 6 variables over F2 (all 6 GL6-orbits of Lambda^3 F2^6, exhaustive over 2^20); rank-3 path positive control added.

## Round 491 — 2026-12-01

- R089 [comp + literature]: ADD-K2 for every cubic in <= 7 variables over F2 (11 orbits; strengths <= 2). r488 graph-shape V2 offset bug fixed (did not affect 9-variable runs).

## Round 492 — 2026-12-01

- 2+2 additivity (orbits 166656, 357120 of R088): stabilizer orders confirmed, killer orbit reps, FO-SPLIT and direct FO; FO weak (34 of 37 rep killers pass). Not decided.


### R034 completed frozen-frontier measurement

All 54 mutually exclusive leaves and the overlapping rank-nine diagnostic parent returned UNKNOWN (timeout). The 53 half-hour leaves, the one-hour rank-ten 00 leaf and the one-hour parent used 28.5 hours of configured solver budgets in total. Rank-ten 00 logged 3600.92 s; the parent logged 3604.08 s. No leaf closed, no split and no unrestricted certificate. Every leaf has exactly one matching batch artifact. The final paired template control reproduced the harmonic witness, independently multiplied at rank 14; the nonharmonic template contradiction was replayed. Stop re-running this frozen batch with the same settings. The unrestricted strength remains in {7,8}.
## Round 493 — 2026-12-01

- 2+2: SO filter (bug caught by control and fixed) + fixed-form SAT; controls pass; partial runs, no SAT so far; not decided.

## Round 494 — 2026-12-01

- 2+2: A+A split dim-6 killers all excluded (swap symmetry covers shape (4,2)); A+B (2,4),(3,3) excluded, (4,2) hard instances (UNKNOWN at 1e5 conflicts).

## Round 495 — 2026-12-01

- 2+2: all split rank-6 cases excluded for A+A, A+B, B+B (symmetry for hard instances); remaining cases listed in OPEN_PROBLEMS.

## Round 496 — 2026-12-01

- Gap in r488 (non-split killers with zero reductions) found and closed; R088, R089 re-verified with the corrected procedure (all s=2 cases UNSAT). 2+2 remaining cases updated.

## Round 497 — 2026-12-01

- Positive control for non-split killer path (6/6). Plain-SAT cross-check of s(3 disjoint xuv)=3 did not finish.

## Round 498 — 2026-12-01

- R090: s(3 disjoint xuv)=3 by linear algebra only (FO+SO+FO3); SO (d=4) positively controlled; most R088/R089 cases solver-free too.

## Round 499 — 2026-12-01

- SO3 (rank-3 second-order test) with control (732/732); clears class 7 rank-3 slots; residual SAT-dependent cases listed.

## Round 500 — 2026-12-01

- Consolidated status proofs/STATUS_CLAUDE_2026-12-01b.md. 2+2 case (i) shapes (2,3)/(3,2): A+A excluded by FO/SO; 138 survivors elsewhere await SAT.

## R034 decision checkpoint: quotient gauge on mixed ranks

On unrestricted, owner-free leaves of ranks 9 through 13 the radical partners can be cleared on the symplectic pivot columns. This implies the exact rank check. The rank-ten 00 pilot returned UNKNOWN (90 s). The rank-fourteen harmonic control passed independent multiplication. A separate partial-input certificate fixes 36 of 210 labeled pure columns at lambda three. No leaf was closed or split; the queue contains 54 leaves. [Proof, code and replay](experiments/exterior-lb/r034_generalization/decision_p7/QUOTIENT_GAUGE.md).
## Round 501 — 2026-12-01

- 2+2 case (i) (2,3)/(3,2): A+A, A+B both orientations excluded; B+B 48/87 survivors UNSAT, rest pending.

## Round 502 — 2026-12-01

- 2+2 case (i): (2,2) generator made complete; B+B (2,3) nearly done; A+A (2,2) in progress; no SAT found.

## R034 coordinate-support cut and running comparisons

At p=7 and lambda=3 the rank-fourteen encoder now requires at least fifteen active pure coordinate columns. A replayable certificate checks all 228486 marked records for the fourteen-column case. The harmonic calibration retains LB39. Unrestricted timed runs are in progress at ranks 10 and 14 with prefix 00. No frontier leaf is closed. [Derivation and replay](experiments/exterior-lb/r034_generalization/decision_p7/COORDINATE_SPAN_CHECK.md).
## Round 503 — 2026-12-01

- 2+2 case (i) (2,3)/(3,2) finished for all pairs (excluded). A+A (2,2) ~2.5k/10.5k processed; 5 candidates with budget-outs to retry swapped.

## R034 persistent measurement of the two changed models

The local rank-10 and rank-14 prefix-00 attempts lost their execution environment before any solver status was logged. Their partial outputs are archived as interrupted, with zero closed leaves. A two-job workflow repeats only these changed models on persistent runners (3600 and 1800 seconds respectively). Each job checks the certificate and tests the literal harmonic LB39 witness up to coordinate and pair permutations. The coverage remains 54 pending leaves. See `.github/workflows/r034-support-measurement.yml` and `interrupted-support/` in the decision directory.
## Round 504 — 2026-12-01

- 2+2 case (i) (2,2): stabilizer reduction (10,795 -> 8/26/32 reps); A+A, A+B excluded; B+B 12/32 reps excluded.

## Round 505 — 2026-12-01

- B+B (2,2): 14 of 20 remaining reps settled; 3 open (budget-outs / slow); no SAT.

## Round 506 — 2026-12-01

- 2+2 case (i) complete for A+A, A+B, B+B (all excluded). Remaining: graph shapes (ii), rank <= 5 (iii).

## Round 507 — 2026-12-01

- 2+2 case (ii): possible graph shapes classified by a deficiency table; diagonal killers excluded by FO; remaining shapes (1,1) B+B and (2,1)/(1,2) structured as G_theta + extra.

## Round 508 — 2026-12-01

- 2+2 case (ii) graph killers complete, all excluded by FO/SO (no SAT). All rank-6 decompositions excluded; remaining: forms of rank <= 5.

## Round 509 — 2026-12-01

- 2+2 case (iii) rank 4 excluded (isotropic kernel: linear test; symplectic kernel: W not a product of two quadrics); controls 5/5. Remaining: rank 5.

## Round 510 — 2026-12-01

- BUG: integer sum instead of XOR in forms_for_rank, r508 killers, r509 planes; fixed; all affected results re-run, conclusions unchanged (R088 orbit 166656 rank-3 now fully linear).

## Round 511 — 2026-12-01

- Rank-5 SO5 test; A+A rank 5 fully excluded (FO5+SO5, no SAT); B+B ~110/429; A+B pending.

## Round 512 — 2026-12-01

- Rank 5 finished (B+B, A+B by FO5/SO5, no SAT); SO5 control certified; R091: s(T1+T2)=4 for T1,T2 in {A,B} [comp].

## Round 513 — 2026-12-01

- Write-up papers/additivity_small_cases.tex of R088-R091 (method, errors, controls, scope).

## Round 514 — 2026-12-01

- FQI statistics on xuv, A, B, det_3; FQI-based general lemma cannot apply to small n (F032).

## Round 515 — 2026-12-01

- FQI in planted sparse family (n=10,12): planted killer FQI, most other killers not; F032 extended; general-lemma search stopped.

## Round 516 — 2026-12-01

- 2+2 with 7-variable summand, split rank-6 layer: class 9 + A fully excluded by FO/SO; class 10 + A leaves 37 killers for SAT.

## Round 517 — 2026-12-01

- Direction review: additivity does not amplify gaps and is not what full-strength hardness needs; pivot to R085 robustness (proofs/ADDITIVITY_VALUE_CLAUDE.md).

## Round 518 — 2026-12-01

- G1 target stated precisely; exact exterior S22/full-strength SAT solver with calibration; R084 checked numerically on small forms; direct instance tests infeasible (F033).

## Round 519 — 2026-12-01

- G1 obstacle identified as global (per-block lemmas cannot suffice); G1 paused. New direction: slice strength hardness over finite fields (extend arXiv:2607.02241 beyond characteristic 0).

## Round 520 — 2026-12-01

- R092: slice and two-slice strength NP-hard over every field (characteristic-free lower bound by substitution); F2 check 12/12.

## Round 521 — 2026-12-01

- R092 self-audit: antichain proofs for Lemmas 9, 10 and fresh-variable padding; F2 checks of S_{2,1,1} (5/5) and a negative control.

## Round 522 — 2026-12-01

- Short note papers/slice_strength_all_fields.tex (R092).

## Round 523 — 2026-12-01

- R093: k-slice strength NP-hard over every field for d >= 2k+1 (copy construction); checks pass.

## Round 524 — 2026-12-01

- R093 extended to d = 2k (mirror construction), padding layout proved; checks pass; k+1 <= d <= 2k-1 open.

## Round 525 — 2026-12-01

- Chow rank: literature check (noncommutative NP-hard; commutative not found); copy method fails for d = 3 (explained); open.

## Round 526 — 2026-12-01

- slice_strength_all_fields.tex extended with R093 and the open range; status file STATUS_CLAUDE_2026-12-01c.md.

## R034: completed durable measurements and dual projection probes

Reconciled both verified ZIP archives from run 46680280469. The unrestricted prefix-00 leaves timed out at rank ten (3600.71 s) and rank fourteen (1807.32 s). An equivalent optional row-span encoding reduced the rank-ten 02 probe assertions from 2534 to 282. The 90-second test also timed out. All 54 leaves remain pending. The harmonic control independently reproduces LB39. [Derivation, measurements and replay](experiments/exterior-lb/r034_generalization/decision_p7/DUAL_PROBES.md).
## Round 527 — 2026-12-01

- Chow rank vs tensor rank over F2: equal on all 255 nonzero 2x2x2 tensors; 3x3x3 infeasible; hitting-set idea (b) not viable for d=3.

## Round 528 — 2026-12-01

- Chow rank route reduced to pr(T) >= tr(T) (Comon-type, open); F034; switch to consolidation manuscript.

## Round 529 — 2026-12-01

- Consolidation manuscript papers/strength_hardness_survey.tex: skeleton, open problems/obstacles and audit checklist written; sections 1-2 to be condensed next.

## Round 530 — 2026-12-01

- Survey consolidated (10 pages): section I imports the detailed S22 manuscript, section II the slice-type note. Fixed a LaTeX double-subscript bug (\\str_F) in quartic_strength_hardness_full.tex (typesetting only).

## Round 531 — 2026-12-01

- Survey proofread (proofs/SURVEY_PROOFREAD_CLAUDE.md): one scope fix in the abstract (characteristic 2 conditional); no inconsistency with the registry. Next direction: search for pr(T) < tr(T) on 3x3x3 tensors over F2 (Comon-type question of F034).

## Round 532 — 2026-12-01

- pr = tr for all 2x2x3 tensors over F2 (4095) and on sampled 2x3x3 tensors; no counterexample (F034 question).

## Round 533 — 2026-12-01

- pr >= tr: flattening gives only tr-type bounds /3; substitution has no single-pivot analogue; pencils not closed. Route stays paused (F034).

## Round 534 — 2026-12-01

- Next-target assessment proofs/NEXT_TARGETS_CLAUDE.md: chosen target partition rank of 4-tensors over finite fields; first step defined.

## Round 535 (2026-12-01)
- Partition rank of set-multilinear 4-tensors over F2 by exact SAT (r535_prk.py). Random antichain supports: no gap with slice cover. Structured antichain instance has partition rank 1 but slice cover n: the Sawin-Tao antichain bound fails for partition rank (F035). Literature: no NP-hardness of partition rank for d >= 4 found.

## Round 536 (2026-12-01)
- Partition rank on antichain supports over F2 (r536_*.py): rectangle-free lemma false (J+I example), flattening ranks insufficient, mixed bound U1 matches prk on 580 random instances but fails on two-block instances (F036).

## R034 incremental coefficient checks

The rank-fourteen all-threes unrestricted leaf rejected eight relaxed assignments across two time-limited runs. Both ended UNKNOWN. The reusable seed has 4071 original off-target equations. The harmonic template was verified against LB39; the queue remains at 54 pending leaves. [Exactness and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COEFFICIENT_REFINEMENT.md).
## Round 537 (2026-12-01)
- Partition rank: pair-injective antichain supports give prk = slice cover (100 SAT instances). Copy construction C(T3) = sum T_abc x_a y_b z_c w_c: proved prk(C(T3)) <= sr(T3) and a partial lower bound; equality on 320 SAT instances; conjecture C537 would give NP-hardness of partition rank for d = 4 from slice rank hardness.

## Round 538 (2026-12-01)
- R094 (PENDING AUDIT): prk(C_k(T3)) = sr(T3) over every field; partition rank of d-tensors (d >= 4) NP-hard wherever 3-tensor slice rank is (Blaeser et al. 2021), NP-complete over finite fields. Proves C537. Checks r538_check.py (d = 4, 5, adversarial shapes).

## Round 539 (2026-12-01)
- R094 made unconditional over every field (Blaeser et al. slice rank hardness is field independent); induction self-audited; note papers/partition_rank_hardness.tex.

## Round 540 (2026-12-01)
- Polynomial version of R094: proved str(F_T) <= sr(T) <= 6 str(F_T); conjecture C540 str = sr supported by 123 exact F2 instances (r540_str.py). Approximation transfer via R094 noted; no slice rank inapproximability in literature.

## Round 541 (2026-12-01)
- R095 (PENDING AUDIT): slice rank (3-tensors) and partition rank (d >= 4) NP-hard to approximate within 1 + eps/(81B) over every field; new gap lemma for the Blaeser et al. gadget; checks r541_gap.py (36 instances).

## Round 542 (2026-12-01)
- R095 self-contained: constant-sum antichain labelling lemma and re-partitioned gadget replace BILPS Lemma 5.3; checks r542_label.py, r542_two.py (minUnsat up to 2); note papers/partition_rank_hardness.tex extended.

## Round 543 (2026-12-01)
- Audit of Tao-Sawin hypothesis for R095 (antichain support, any field; Karam Prop 1.3); SAT check r543_ts.py (260 plane-supported tensors). Link of F035/F036/pair-injective evidence to Karam Question 5.2.
- Round 543b: C543 (pair-injective antichain supports, prk = slice cover) supported by Reed-Solomon type tests r543_rs.py.

## Round 544 (2026-12-01)
- C543: proof attempt via Sawin-Tao pivots, obstruction identified (pair-grid box pivots, mixed splits); adversarial search r544_adv.py on maximal antichains of two codes mod 5, no counterexample (177 instances total).

## Round 545 (2026-12-01)
- R096 (PENDING AUDIT): one-split case of C543 (slice terms + (2,2) terms of split {1,2}|{3,4}) under lex-antichain and (1,2)-injective support, any field; SAT checks r545_one.py (220 supports, hypotheses possibly removable).

## Round 546 (2026-12-01)
- R096 strengthened (injectivity hypothesis removed; sharp by F035 tensor); conjecture C546 for two splits (130 SAT supports); paper section "Toward Karam's question".

## Round 547 (2026-12-01)
- R097 (PENDING AUDIT): prk = slice covering number for d-tensors whose support has an injective antichain 3-coordinate projection (any field, any d >= 3); checks r547_proj.py, r547_d5.py; (A3) evidence r547_a3.py.

## Round 548 (2026-12-01)
- R097 audited step by step; sharpness: injectivity needed (11/120 SAT gaps without it), equivalent form "Z and pi(Z) antichains", F035 shows the 3-projection antichain is needed, three coordinates essential for d = 5; R097 alone reproves partition-rank hardness/inapproximability for {0,1} tensors. OPEN_PROBLEMS C543/C546 updated.

## Round 549 (2026-12-01)
- R098 (PENDING AUDIT): sr_K(f) <= str_F(f) for trilinear forms (torus degeneration); antichain support gives str = sr = cover; cubic strength NP-hard to approximate within 1 + eps/(81B) over every field. C549 (quartic analogue) with SAT evidence.

## Round 550 (2026-12-01)
- R098 audited; literature: str = sr for trilinear forms is stated in AKZ (arXiv:2102.03659, Remark 1.2), registry row updated (new content: inapproximability corollary). C549: degeneration works when every product has a linear factor; (2,2) products reduce to a sharp strength-vs-partition-rank statement for multicones; 8 more SAT instances.

## Round 551 (2026-12-01)
- Linked C540/C549 to Question 6.1 of arXiv:2607.21015 (str = prk for multilinear forms?). F2 counterexample search r551_q61.py: 800 tensors n = 2 and 8 tensors n = 3 (prk 3), str = prk in all. Degeneration obstruction for (2,2) products recorded.

## Round 552 (2026-12-01)
- R099 (PENDING AUDIT): S_{d-1,1}(f) >= sr_K(f) for set-multilinear d-forms; slice strength inapproximable within 1 + eps/(81B) over every field. (2,2)-product obstruction recorded. Structured Question 6.1 search r552_struct.py (n = 3): no counterexample.

## Round 553 (2026-12-01)
- Paper: R099 section and rewritten abstract listing R094-R099 with attributions (5 pages). R099 consequence chain audited. Factor-2 lemma str(f_T) >= prk(T)/2 on R097-type supports (not registered; no hardness transfer).

## Round 554 (2026-12-01)
- Factor-2 closing attempts recorded (adaptive group, torus degeneration of decompositions: obstruction via non-closed strength loci). 8 more F2 instances for Question 6.1 (n = 3, prk 3): str = prk. No new theorem.

## Round 555 (2026-12-01)
- R100 (PENDING AUDIT): inapproximability constants 100/99 (NP) and 4/3 - eps (UGC) for slice rank, partition rank, cubic strength, slice strength via 3-coloured graphs with private vertices; check r555_graph.py. Status file proofs/STATUS_CLAUDE_2026-12-01d.md.

## Round 556 (2026-12-01)
- R100 audited (100/99 - eps per arXiv:1612.00156 Lemma 3.5; UG 4/3 with partition given; Brooks constructive; value-preserving transfers). Obstruction for using hypergraph VC (UG 3/2) recorded. Paper section "Better constants".

## Round 557 (2026-12-01)
- R101 (PENDING AUDIT): UG-hardness within 2(d-1)/d - eps (tending to 2) for slice rank and partition rank of d-tensors and slice strength S_{d-1,1}; NP 100/99 - eps for all d. Check r557_dcol.py. Paper updated.

## Round 558 (2026-12-01)
- R101 audited (labels, covers, UG source). Tightness: R101 tight on the graph-derived class under UGC (Hochbaum 2 - 2/k); antichain class has d/2 LP algorithm. NP constants beyond 100/99 need VC hardness on bounded-chromatic graphs (open literature check).

## Round 559 (2026-12-01)
- R102 (PENDING AUDIT): NP-hardness within 1.36 - eps for slice rank, partition rank, slice strength of d-tensors/forms for d >= d0(eps), via bounded-degree VC (arXiv:1502.03316 Cor. 15). Hypergraph route not pursued (round 556 obstruction).

## Round 560 (2026-12-01)
- R102 audited (arXiv:1502.03316 Cor. 15, Dinur-Safra bounded degree); sqrt(2) not available for bounded degree. New direction: Question 6.1 for strength 2 via weight degeneration and regular sequences (plan recorded).

## Round 561 (2026-12-01)
- Question 6.1 at strength 2, d = 4: linear-factor case done (R099), common-factor case trivial, conditional weight-degeneration lemma (regular sequence of leading forms) with the precise remaining gap; SAT sampling r561_str2.py: 240 strength-<=2 forms, all prk <= 2.

## Round 562 (2026-12-01)
- Chamber claim false (examples x1y1+x2z1 / x1y2+x2z2 and a random one from r562_chamber.py); in both failures span(G1,G2) lies in an ideal of two linear forms, which again gives prk <= 2 via R099. Refined lemma recorded as the remaining step.

## Round 563 (2026-12-01)
- Lemma C563 evidence: 17/17 failing coprime pairs (800 sampled, r563_fail.py) lie in (h, h) for the two chamber common factors. Proof idea recorded.

## Round 564 (2026-12-01)
- C563 time-boxed attempt: geometric reformulation (flat limits of V(G1,G2) under the 4-group torus; bad chambers produce a linear component plus a degree-3 determinantal component); multihomogeneous special case proved; general case open. Sub-question paused.
- Round 564b: paper: labelling lemma stated for k-partite k-uniform hypergraphs (used by R101), references section added.

## Round 565 (2026-12-01)
- Literature on strength vs partition rank constants recorded (no bound better than multidegree bound 6 for d = 4 found); direction not pursued. Next: geometric rank on antichain supports.
- Round 565b: new conjecture C565 (GR = slice cover on antichain supports), point-count evidence r565_gr.py (25 instances).

## Round 566 (2026-12-01)
- C565: 16 more instances (n = 4, graph instances), rounded GR = cover in all (41 total); three proof routes analysed, none completed.

## Round 567 (2026-12-01)
- R103 (PENDING AUDIT): geometric rank of the R100 graph tensors equals VC(G) (stratification); geometric rank NP-hard, 100/99 - eps NP-inapproximable, UG 4/3 - eps. C565 proved for these instances. Paper section added.

## Round 568 (2026-12-01)
- R103 audited by exact counting (r568_count.py, 20 graphs, q = 2, 3, formula = brute force). R104 (PENDING AUDIT): analytic rank of graph tensors = VC +- O(n/log q); constant-factor NP-hardness of approximating analytic rank over F_q for q >= q0(c).

## Round 569 (2026-12-01)
- R105 (PENDING AUDIT): constant-factor NP-hardness of approximating analytic rank over every fixed finite field via restriction of scalars (AR_q(Tr o T) = m AR_{q^m}(T); check r569_ext.py). Status file proofs/STATUS_CLAUDE_2026-12-01e.md.

## Round 570 (2026-12-01)
- R104-R105 audited (bias normalization, isolated vertices, polynomial reduction). R106 (PENDING AUDIT): geometric rank of order-d graph tensors = VC(G). Literature: survey states hardness of non-traditional ranks open.

## Round 571 (2026-12-01)
- R106 proof completed (strata by exact zero sets, single surviving term empties the piece, charging argument). Paper: R106 section, results table, new title.

## Round 572 (2026-12-01)
- Subrank: literature shows complexity unexplored; proved nu(G) <= Q(T_G) <= VC(G); F_2 SAT gives Q = nu on 5 graphs (C572). No subrank hardness from this family; direction paused.

## Round 573 (2026-12-01)
- Subrank via unit-plus-edge-cells families fails (F037): Q = n for paths/cycles; direction paused.

## Round 574 (2026-12-02)
- Paper reorganized into a preprint (introduction with results table and related work, preliminaries with labelling lemma, partition rank, covering formulas, inapproximability via vertex cover with R095 as a subsection, strength, geometric/analytic rank with R104 proof, open problems, computational appendix); compiles cleanly (8 pages). Registry statements R094-R106 cross-checked against the paper: no discrepancies found.

## Round 575 (2026-12-02)
- R107 (PENDING AUDIT): GR(T_H) = VC(H) for the private-vertex/matching class (generalizes R103, proves C565 there); check r575_class.py (25 instances). Paper updated.

## Round 576 (2026-12-02)
- R107 audited (edge cases). F038: C565 false (Levi-Civita tensor: antichain support, sr = sc = 3, GR = 2); refined conjecture C576 (generic coefficients). Hardness results unaffected. Paper open-problems item updated.

## Round 577 (2026-12-02)
- R108 (PENDING AUDIT): generic GR >= max VC of class sub-supports (semicontinuity + R107); covers about 90 percent of random antichain supports; point counts support C576 on the rest.

## Round 578 (2026-12-02)
- R109 (PENDING AUDIT): GR = VC on class W (condition (P)); R108 coverage improved to 199/200 (n=3), 57/60 (n=4); plane gap support has generic GR = sc numerically.

## Round 579 (2026-12-02)
- C576: plane {a+b+c=2} settled exactly (GR = 3 = sc); remaining n=4 gap supports agree numerically. Paper: R108, R109, Levi-Civita remark. Status file STATUS_CLAUDE_2026-12-02a.md.

## Round 580 (2026-12-02)
- Direction (a), asymptotic spectrum. R110: graph tensors are tight, so Q~ = asymptotic slice rank = 2^{max_P min H(P_i)} is polynomial-time computable (exceeds VC by about 25 percent); explicit 4-term tensor with GR = sr = 2 and Q(T(x)T) >= 6, so GR(T(x)T) > GR(T)^2. C580 added. Experiments r580_*.

## Round 581 (2026-12-02)
- R111: asymptotic GR = asymptotic SR = Q~ for tight tensors (squeeze); C580 settled; exact GR of path-tensor powers 2, 6, 14; cycle pattern Q~(C_3k) = k 2^{h(1/3)}. Paper: new section 'Asymptotic versions' (R110, R111).

## Round 582 (2026-12-02)
- R112: exact hardness of SR and GR of fixed tensor powers (padding + digit extraction), limits easy (R111); cycle formula h*(C_3k) proved; C582 (approximation for fixed powers) added. Experiments r582_*.

## Round 583 (2026-12-02)
- Product lower bound SR(A(x)B) >= SR(A) Q(B) (and for GR); 36-pair check; F039 (padding cannot preserve approximation gaps for squares). Paper: R112 and the cycle formula added to 'Asymptotic versions'.

## Round 584 (2026-12-02)
- Subrank direction: C572 evidence (9 graphs over F2), Q_F2(3W) = 3, hypergraph tensors have Q strictly above induced matching in 9/25 cases; C584 added. Experiments r584_*.

## Round 585 (2026-12-02)
- R113: W-additivity lemma reduced to the disjoint-support case (two cases proved, remaining case verified over F2 for r <= 4); SAT checks of Q(A(+)W) <= Q(A)+1 on 5 tensors.

## Round 586 (2026-12-02)
- Disjoint-support case of R113: proved for r = 3 (singleton supports, every field); F040 records why the hyperplane route fails for r >= 4; SAT witnesses saved (r586_wit*.txt).

## Round 587 (2026-12-02)
- R113 disjoint case, r = 4 with one outside index: 30/30 F3 instances satisfy Q >= 3 (z3); explicit restriction when q_2 = s_1 = 0 and a quadratic in lambda has a nonzero root; possible field dependence noted.

## Round 588 (2026-12-02)
- (L): 40 F3 no-root instances all satisfy Q >= 3 (no field dependence); direction switched. R114: hardness factors for slice rank, partition rank, slice strength and order-D geometric rank grow linearly in the order (k/2 - 1 + 1/(2k) NP, k/2 UG) via k-partite hypergraph vertex cover.

## Round 589 (2026-12-02)
- F041 (order 3 without private index fails; GR point counts r589_gr.txt). R115: analytic-rank version of R114.

## Round 590 (2026-12-02)
- R116: strength of degree-D forms hard within factors linear in D (VC/2 <= str <= VC on the R114 forms via codim of the singular locus); stratification verified exactly over F7.

## Round 591 (2026-12-02)
- F042 (factor 2 in R116 tied to Question 6.1). R117: border slice rank, border partition rank and border strength inherit the hardness factors (GR_D lower bound, closed conditions).

## Round 592 (2026-12-02)
- Literature check (Brand-Kaski-Wang 2026, Blaser et al. 2021, Swernofsky 2018); STATUS_CLAUDE_2026-12-02b.md; paper abstract and results table updated with R110-R117 and prior work.

## Round 593 (2026-12-02)
- Chow rank of cubics: sandwich R/6 <= Chow <= R recorded (F043), C593 added.

## Round 594 (2026-12-02)
- Chow rank equals tensor rank on all small F2 cases and on W over F3 (SAT/z3); conjecture C594 (block Comon, degree 3) would transfer Hastad to Chow rank.

## Round 595 (2026-12-02)
- Hastad's proof analysed (F044); C594 evidence now 20 F2 cases plus W over F3, no counterexample.

## Round 596 (2026-12-02)
- Chow rank: Jordan pencils Chow = R over F2; permanent characterization; R <= 4 Chow (char != 2, Glynn's formula).

## Round 597 (2026-12-02)
- C594: derivative bound Chow(f_T) >= (n1+n2+n3)/3 (classical), so Chow(f_<n>) = n; pencils not reached; C594 parked.
- Subrank of order-4 hypergraph tensors: Q_F2 = nu on 16 cases; C597 (subrank hardness via k-dimensional matching) added.

## Round 598 (2026-12-02)
- R118: Q(T_H) <= max_mu Q(S_mu); C597 reduced to C598 (subrank <= matching number of support), 100 F2 checks, no violation.
- C598 false in char != 2 (F045, group algebra of Z/2); C597 survives on that instance over F2, F3.

## Round 599 (2026-12-02)
- C598 over F2: 341 checks, no violation; C597 over F3 on the parity configuration holds; exact span reformulation of Q(T_H).

## Round 600 (2026-12-02)
- R119: free-factor matching bound Q(T) <= m(T) (hyperdeterminant-type expansion, any field); C597 proved; first NP-hardness and inapproximability of subrank (order >= 4).

## Round 601 (2026-12-02)
- Order 3: R119 bound not tight for graph tensors (270/300), C572 survives (Q_F2 = nu on the smallest gap example); R120: sr/Q on hypergraph tensors equals the Ryser ratio tau/nu.

## Round 602 (2026-12-02)
- R121: border subrank bound and hardness; Q of powers of hypergraph tensors = matching number of Kronecker powers (fixed powers NP-hard, limit 2^{max_P min H(P_f)} polynomial-time). Paper subrank section extended (R120, R121).

## Round 603 (2026-12-02)
- Literature check for R119-R121 (no prior subrank hardness found); STATUS_CLAUDE_2026-12-02c.md. Next target chosen: border rank of graph-glued W tensors.

## Round 604 (2026-12-02)
- Border rank: literature (still open), GR lower bound strategy, F046 partial (rank-one slice route), C604.

## Round 605 (2026-12-02)
- F047: structural obstruction for C604 via GR and slice decompositions; C604 needs new tools.

## Round 606 (2026-12-02)
- Mixed free-factor bound B(T) (generalizes R119 at order 3) proved but not tight for C572 (F048).

## Round 607 (2026-12-02)
- Paper consolidated: new title and abstract covering all measures, R116 moved to Strength, new Border versions section, refreshed open problems and references.

## Round 608 (2026-12-02)
- C572: 8-edge gap example proved Q = nu = 3 over every field (rank-one private slices pin coordinates); SAT over F3/F5 timed out.

## Round 609 (2026-12-02)
- C572: decomposition form of restrictions, lemma Q(S+R) <= Q(S) + sr(R), Gallai-Edmonds reduction (needs additivity and the factor-critical case); open.

## Round 610 (2026-12-02)
- Step-back assessment (NEXT_TARGETS); R122: support tightness in polynomial time; C610 (tensor-level tightness) added.

## Round 611 (2026-12-02)
- R123: tightness of a tensor decidable in randomized polynomial time (annihilator Lie algebra + discriminants); checks on 7 tensors.

## Round 612 (2026-12-02)
- Oblique/free definitions recorded; support-level obliqueness chosen as next target; paper remark on R122/R123.

## Round 613 (2026-12-02)
- R124: support-level obliqueness NP-complete (NAE-3SAT), verified on 200 formulas; contrast with R122.

## Round 614 (2026-12-02)
- R124 consequences (certificates; oblique-not-tight supports); C614; paper remark.

## Round 615 (2026-12-02)
- R124 tensors have only torus symmetry (12 instances); C614 parked; STATUS_CLAUDE_2026-12-02d.md.

## Round 616 (2026-12-02)
- Paper: new Discussion section (consequences for lower-bound methods, relation to natural-proof barriers and the laser method, what is not implied).

## Round 617 (2026-12-02)
- R125: explicit inapproximability constants for subrank (95/94 order 4, 48/47 order 5); order-3 split bound recorded (15/120 equal nu).

## Round 618 (2026-12-02)
- F049: order-3 3DM encoding gives bipartite projection matching (14/14).

## Round 619 (2026-12-02)
- Self-check of R114-R125 (proofs/SELFCHECK_CLAUDE_2026-12-02.md): no mathematical error; R123 wording corrected (tightness over C for rational input); R119 F3 check.

## Round 620 (2026-12-02)
- Symmetric subrank: char-2/3 degeneracy, nu <= Q_s(S_H) <= psi(H); C620 added.

### R034 seven-product decision checkpoint

The rank-14 all-threes restart rejected 102 additional models in 40 seconds. The 116-coordinate restart seed blocks all archived rejections. The unrestricted verdict remains UNKNOWN, with 54 pending leaves. [Proof, measurements and replay](experiments/exterior-lb/r034_generalization/decision_p7/PACKED_QUARTETS.md).
## Round 621 (2026-12-02)
- C620 refuted over algebraically closed fields (F050); symmetric subrank route parked.

## Round 622 (2026-12-02)
- F051: Kronecker squares of hypergraphs do not preserve the 3DM gap (perfect H^2 with nu(H) = 2 < 3).

## Round 623 (2026-12-02)
- R126: deciding Q = GR (= sr) is NP-hard on order-4 {0,1} tensors (3-regular 3DM, tau = n).

## Round 624 (2026-12-02)
- R127: deciding Q = Q~ NP-hard on order-4 tight tensors; Q(T^2) = Q(T)^2 not registered (F051).

## Round 625 (2026-12-02)
- R128: deciding sr = asymptotic sr is coNP-hard on order-4 tight tensors (hub plus star construction); experiments/s22/r625_srasym.py 30/30.

## Round 626 (2026-12-02)
- R129: order-3 version of R128, also for geometric rank (join with independent set, double subdivision, R100 graph tensor, star padding); experiments/s22/r626_order3.py 16/16.

## Round 627 (2026-12-02)
- F052: Q = nu fails at order 3 on tight supports (e000+e111+e222+e102, every field); C627 (triangular matching formula) recorded; experiments/s22/r627_tight.py, r627_min.py.

## Round 628 (2026-12-02)
- C627 exception explained (pendant-cell merge); Q = nu_ind on 177 further random tight supports (239/240 total); experiments/s22/r628_exc.py, r628_a.txt, r628_b.txt.

## Round 629 (2026-12-02)
- F053: standard upper bounds cannot certify order-3 subrank on 25 of 231 tight supports; non-local absorption examples; experiments/s22/r629_gap.py.

## Round 630 (2026-12-02)
- F053 extended: GR (via exact F_p point counts) equals sr, not nu_ind, on the 25 order-3 test supports; experiments/s22/r630_gr.py.

## Round 631 (2026-12-02)
- C582: sr of tensor squares equals tau of the Kronecker square; lower bound tau(HxH') >= max(tau nu', nu tau'); F054 (naive squaring does not pin tau(H^2)); experiments/s22/r631_sq.py.

## Round 632 (2026-12-02)
- R130: near-maximal slice rank (>= (1-eps) n) is large but coNP-hard to decide on {0,1} tensors (also GR, partition rank); natural-proofs interpretation added to the paper; experiments/s22/r632_thresh.py 180/180.

## Round 633 (2026-12-02)
- R131: analytic rank version of R130 (largeness over every F_q by Markov; coNP-hardness of near-maximal thresholds over F_{2^s}); experiments/s22/r633_ar.py.

## Round 634 (2026-12-02)
- R132: near-maximal partition rank (order >= 4) large and coNP-hard. Proof correction for R114/R120: prk = VC(H) via GR_D <= prk (R097 projection to {1,2,D} need not be an antichain); paper corrected; experiments/s22/r634_prk.py.

## Round 635 (2026-12-02)
- Self-check of R097/labelling-lemma uses (proofs/SELFCHECK_CLAUDE_2026-12-02b.md, experiments/s22/r635_selfcheck.py): only gap is the R114/R120 prk route (fixed in round 634); citation fixes in R130 (R107) and R131 (R104).

## Round 636 (2026-12-02)
- R133: E[bias over F_{q^j}] <= (2+16j^2) q^{-jn} for random tensors over F_q (j prime <= n), via linear Cauchy-Davenport; GR largeness over fixed F_q remains open (C636); experiments/s22/r636_ext.py.

## Round 637 (2026-12-02)
- R134: GR >= (1-eps) n - 1 with probability >= 1 - D(n,eps)/q (large fields), via a slice-space avoidance criterion; C636 updated with the fixed-q obstruction.

## Round 638 (2026-12-02)
- Paper consolidated: new Section 'One-shot versus asymptotic values, and natural proofs' (R128-R134 as theorems), abstract item (iv), results table rows, open problems (C627, C636, C582); 14 pages.

## Round 639 (2026-12-02)
- C627 refined: Q = nu_ind fails mostly on non-tight (wrap-around) supports; data from bipartite-sum tensors; experiments/s22/r639_bip.py, r639_tightchk.py.

## Round 640 (2026-12-02)
- R135: Q >= 2 iff induced 2-matching, for tight 3-tensors (structure lemma: slice or star); experiments/s22/r640_star.py.

## Round 641 (2026-12-02)
- F055: C627 refuted at r = 3 over every field (minimal 5-cell tight support with nu_ind = 2, Q = 3 via cancelling extra cells); experiments/s22/r641_min.py, r641_cancel.py.

### R034 projected dual decision checkpoint

Three coefficient functionals yield exact bilinear constraints of ranks 20, 58, 58. Independent expansion checked all three. Nine unrestricted attempts covering ranks 8 through 14 ended UNKNOWN. All 54 leaves remain pending. [Proof, solver and replay](experiments/exterior-lb/r034_generalization/decision_p7/PROJECTED_DECISION.md).

### R034 matched rank-14 dual measurements

The same 116-coordinate seed and 120-second budget yielded UNKNOWN with and without the three duals. Exact elementary basis changes reduced input occurrences from 28847 to 22876. Four measurements closed no leaf. The restart union has 133 coordinates, with 54 leaves pending. [Proof and actual comparisons](experiments/exterior-lb/r034_generalization/decision_p7/PAIRED_DUALS.md).
## Round 642 (2026-12-02)
- C642: Q = nu_ind on 1090/1090 degree-2 tight supports (fails at degree 3); graph reformulation (non-surrounding independent sets); experiments/s22/r642_deg.py.

## Round 643 (2026-12-02)
- C642 complexity side: reformulation as a degree-restricted total vertex cover; claw-free case polynomial; subdivision reductions reproduce the problem; hardness open.

## Round 644 (2026-12-02)
- R136: nu_ind NP-hard on degree-2 tight supports (3-SAT gadget, 80/80 checks); order-3 subrank hardness reduces to C642; experiments/s22/r644_sat.py, r644_q.py.

## Round 645 (2026-12-02)
- R137: C642 for bipartite degree-<=2 cell graphs; C642 implies Q(W^{(+)k}) = k (C584); odd-cycle SAT data; experiments/s22/r645_cyc.py.

## Round 646 (2026-12-02)
- F3 data: Q(W+W) = 2, Q(C5) = 2; analysis of why slice-type bounds stop at sr for odd cycles; experiments/s22/r646_w.py.

## Round 647 (2026-12-02)
- C584 reduced to a star lemma (C647: Q(<r> - S) >= r - 1 for star tensors S); proved except the pairwise-disjoint-support case; data; experiments/s22/r647_star.py, r647_disj.py.

## Round 648 (2026-12-02)
- R138: explicit superadditivity Q(W + A) = Q(W) + Q(A) + 1 over F2 for a 5x5x5 A; star lemma C647 refuted (F056); experiments/s22/r648_cons.py, r648_cex.py, r648_wa.py.

## Round 649 (2026-12-02)
- R138 data: F3 decision inconclusive (SAT timeout), no r = 4 failures in 600 random stars over F2; experiments/s22/r649_f3.py.

## Round 650 (2026-12-02)
- R138 is characteristic-2 specific as far as GR can tell (AR_p of A rises to 4.13 at p = 17); GR-certified search found no char-0 example; C650 recorded; experiments/s22/r650_gr.py, r650_search.py.

## Round 651 (2026-12-02)
- Paper: new Section 11 'Toward NP-hardness of order-3 subrank' (R135-R138, F055, conditional corollary from C642), abstract item (v), two table rows, open problems shortened; 16 pages.

## Round 652 (2026-12-02)
- R139: Q = k for odd-cycle tensors with colour counts (1,k,k) via support functionals; F057 (Det and support functional bounds insufficient elsewhere); experiments/s22/r652_qt.py, r652_bal.py, r652_sat.py.

## Round 653 (2026-12-02)
- One-shot reformulation (patterned decompositions) for odd cycles and W sums; flattening bound useless (c_f <= k); outline of a slice-space case analysis for Q(W + W) = 2 over all fields; no theorem.

## Round 654 (2026-12-02)
- Q(W + W) = 2 over every field: bilinear-form reformulation and Step 1 (each M_i has t1 t2 = 0); Step 2 open.

## Round 655 (2026-12-02)
- R140: Q(W + W) = 2 over every field (case analysis on the slice space; first one-shot case of C584).

## Round 656 (2026-12-02)
- Q(W^3) = 3 over F2 (SAT, experiments/s22/r656_w3.py); isotropic-subspace splitting lemma toward C584 for k >= 3.

## Round 657 (2026-12-02)
- F058: the isotropic-subspace bound Q <= n - d for symmetric slice spaces is false (random F2 counterexamples); C584 for k >= 3 needs the block structure.

## Round 658 (2026-12-02)
- R141: Q(T) >= r decidable in n^{O(q r^3)} over fixed F_q; Q >= 2 in P over algebraically closed fields (char != 2) via the hyperdeterminant; C658 (FPT vs W[1]).

## Round 659 (2026-12-02)
- C658 assessment: Chen-Ye quadratic GR-vs-Q bound does not yield an FPT algorithm (GR NP-hard); known hard families are FPT in r; no theorem.

## Round 660 (2026-12-02)
- R142: Q(W^k) = k over every field (C584 solved) by a substitution argument on star decompositions; R138 relation to Chen-Ye recorded.

## Round 661 (2026-12-02)
- R143: Q = alpha(cell graph) for supports whose cell graph has maximum degree 2 (any field), by substitution; C642 reduced to the degree-3 (claw) case.

## Round 662 (2026-12-02)
- F059: substitution cannot handle claws (certified invariant max over sub-supports of nu_ind is useless on the R136 gadgets); claw centre term = product of neighbours' shared factors recorded as the needed ingredient.

## Round 663 (2026-12-02)
- R144: on supports with value degree <= 2 and pairwise non-adjacent centres, C642 is equivalent to the local claw-deletion lemma Q(Z) <= max_{y in N(z)} Q(Z - y) (C663). F2 checks: 35/35 claws satisfy it. Non-tight supports with Q > nu_ind found (tightness is needed in C642). The R136 gadgets have adjacent centres (attachment cells), so a gadget with non-adjacent centres is needed.

## Round 664 (2026-12-02)
- F060: with non-adjacent centres the cell graph is a subdivided cubic multigraph; uniform subdivisions give no hard instances (m = 2: nu_ind = |E| + P(K) with P(K) = n/4 on 120/120 random cubic graphs; m = 1, 3: 2-factor problems). The R136 hardness lives on centre-centre edges. C663 note added.

### R034 rank-14 relaxation certificate

303 multiplied assignments cover every one of the 37,910,278 two-coordinate augmentations of the 133-equation seed on the all-threes leaf. A tested three-coordinate augmentation also has an explicit relaxation witness. Five unrestricted attempts returned UNKNOWN. All 54 leaves remain pending. The restart seed has 196 coordinates. [English proof and replay](experiments/exterior-lb/r034_generalization/decision_p7/CORE_PAIR_COVER.md).

## Round 665 (2026-12-02)
- R145: C642 on tight degree-2 supports whose cell-graph components each contain a non-centre (includes all R136 instances) is equivalent to the local lemma L* (delete a non-centre neighbour, or a centre neighbour together with z). This removes the need for an NP-hard family with non-adjacent centres (F060): order-3 subrank hardness now reduces to L* alone (C665). F2: 61/61 tight cases. Paper: Proposition R145 in Section 11 (PDF 17 pages).

## Round 666 (2026-12-02)
- F061: linear (two cells share <= 1 value) but non-tight Wagner-graph support with nu_ind = 2 and Q = 3 over F2 and F3: linearity cannot replace tightness when a component has only centres. Inside the R145 class no linear counterexample (249 random supports, 151 centres checked for L*). C665 refined.

## Round 667 (2026-12-02)
- Substitution with free choice of the covering cell on R136 gadgets: all non-clause cells are good (nu_ind drops by 1 for some kill pair), clause cells are bad in 68/87 cases and then lose exactly 0. New route C667 (clause-covering lemma), bypassing L*.

## Round 668 (2026-12-02)
- F062: exact certified substitution invariant mu (r668_mu.py) exceeds nu_ind on a claw (3 vs 2) and on the one-clause R136 gadget (7 vs 6); isolatable claws make this structural, so C667 is closed as a pure substitution route. L* (C665) remains the single missing step.
- Wagner example made explicit: its F2 restriction to <3> merges two a-values and two b-values, producing doubled pairs; so value merging is the mechanism a proof of L* must rule out (r668_wagner.py).

## Round 669 (2026-12-02)
- Rigorous hybrid bound (substitution + slice covering + split rule + Q(claw) = 2, r669_hybrid.py): equals nu_ind on claw and W (+) W, but 5 vs 4 on claw (+) claw and 7 vs 6 on the one-clause gadget. New subproblem C669 (Q(claw (+) X) <= Q(X) + 2), proved when the claw centre covers a diagonal index (pivot lemma).

### R034 shared cubic functionals

One cubic functional excludes the pure spans of four archived assignments for every mixed lift. The combined image of five spans has full dimension 1330. Two unrestricted transfer attempts were UNKNOWN. Rank-14 and rank-10 coordinate restarts have 203 and 202 equations. All 54 leaves remain pending. [Proof, checks and replay](experiments/exterior-lb/r034_generalization/decision_p7/SHARED_CUBIC.md).
## Round 670 (2026-12-02)
- C669 reformulated as the claw lemma Q(<r> - C) >= r - 2 for claw-patterned C (claw analogue of the false star lemma C647); proved under cost-2 kill certificates; F2: no counterexample in about 165000 random images (r = 4, 5) and 1580 certificate-free sparse images (r = 5, 6).

## Round 671 (2026-12-02)
- Claw lemma: general projection certificates (two pivots, 2-dimensional kernels) cover only about 78% of the hard sparse F2 cases (r671_cert.py); an explicit uncovered case is solved by merging coordinates so that the centre cell and a leaf cell cancel (r671_ex.py). A proof needs projection plus merge-cancellation certificates.

## Round 672 (2026-12-02)
- Claw lemma: killing the centre with one leaf (cost 1) leaves a two-leaf problem that succeeds on 1635/1679 hard sparse F2 cases (r672_two.py); the failures are double diagonal cancellations. Vanishing-on-hyperplanes approach only gives r - 3. Proof plan (A) intersecting kill triple, (B) two-leaf lemma, (C) double cancellation.

## Round 673 (2026-12-02)
- F063: assuming the claw additivity rule, the hybrid bound is still 7 > 6 on the one-clause gadget; minimal excess piece is a 4-cycle plus pendant (Q = 2 = nu_ind over F2, F3). Two-leaf lemma data recorded (cheap certificates plus absorption; 18 residual m = 3 cases need a hyperdeterminant condition).

## Round 674 (2026-12-02)
- Literature check: no known NP-hardness of order-3 subrank; recorded in LITERATURE.md. Value-deletion (leaf) rule is the slice-rank bound and does not help. Meta-observation: no polynomial-time upper bound can match nu_ind on the gadgets unless P = NP. Paper open problems updated with the strategic map (PDF 17 pages).

## Round 675 (2026-12-02)
- Format SAT (smallest dimension = target): Q_F2 = nu_ind verified on 12 genuine R136 gadgets (10 one-clause, 2 two-clause; up to 26 cells, format 13x15x20), the first such verification of C642 on the hardness instances (r675_gadget.py, r675_many.py).

### R034 joint projected image checkpoint

Six projected coordinates detect an archived pure span passing all separate tests. Fresh models fill the six- and seven-dimensional projections. Three unrestricted runs were UNKNOWN; 54 leaves remain pending. Rank-14 and rank-10 restart unions have 217 and 203 coordinates. [Proof and actual checks](experiments/exterior-lb/r034_generalization/decision_p7/JOINT_IMAGE.md).
## Round 676 (2026-12-02)
- C676 (Lemma F): full-factor case of C642 (Q = smallest dimension d implies nu_ind = d), 204351/204351 tight F2 cases; structure: all a-group matrices diagonal with invertible D; Cauchy-Binet selection argument nearly works (fails in 50/433000 F2 cases). R136 realisations have d >= T + 1, so this route needs a new gadget with d = T.

## Round 677 (2026-12-02)
- Lemma F (C676): induction through a private-a cell x; proved that its neighbours' a-groups have two cells, that Z - {x, y, w} and Z - x are full with d - 1 a-values, and that the induction hypothesis leaves only the surround of y or w to exclude; F2 data: every private-a cell lies in a size-d induced matching (279860/279860).

## Round 678 (2026-12-02)
- Lemma F: pattern version (induced matching plus a permutation of covered output indices) holds in 204513/204535 F2 full restrictions; failures come from characteristic-2 cancellation (2 = 0) inside an a-group. 26% of full supports have no private-a cell, so the round 677 induction needs an all-pairs case.

## Round 679 (2026-12-02)
- F3 format solver: Lemma F holds on 42017/42017 full F3 supports; the pattern version fails in every characteristic (explicit cancellation (e0 - e2) e0^T + e2 e0^T = E00 inside a 2-cell group). Lemma F reformulated as: Hall obstruction (handled by slice covering) or surround obstruction (needs the global slice-space argument).

## Round 680 (2026-12-02)
- Lemma F: 130852 surround obstructions, all non-full (F2); smallest are the claw and 6-cell all-centre hexagons. Proved: in the full case the diagonal supports J_p of the a-group matrices form a unicyclic multigraph on the output indices; rank-2 groups have all vectors inside J_p; rank-1 groups may cancel.

## Round 681 (2026-12-02)
- Lemma F recast as sparsification: minimum-weight full restrictions are monomial (= induced matchings using all a-values); on test supports all minimum-weight restrictions are clean, but 2-flip local descent gets stuck (36/840), so structured moves are needed (r681_enum.py).

## Round 682 (2026-12-02)
- Row-replacement sparsification move analysed (needs column conditions that fail in general). P2 reformulated: Lemma F gives hardness iff 'perfect induced matching' (PIM: induced matching using all a-values) is NP-hard on tight supports; PIM is SAT with one binary choice per a-group, 2-clauses for shared values and 3-clauses (y or not u or not v) for surround; first hand-designed gadgets fail.

## Round 683 (2026-12-02)
- R146: perfect induced matching (all a-values used) on linear value-degree-2 supports is 2-SAT (surround + shared-value clauses at a cell = at-most-one of three cells, pairwise); verified against brute force on 1326071 random supports. F064: the full-factor route (Lemma F + PIM) cannot give NP-hardness; C682 answered.

## Round 684 (2026-12-02)
- R147: nu_ind >= d - k decidable in O(d^k poly) via R146 (drop k a-groups, then 2-SAT); hardness requires unbounded deficiency. Fullness is hereditary to a-subsets, so Lemma F = all minimal PIM obstructions are non-full; 366 obstruction classes found, all tested ones non-full.

## Round 685 (2026-12-02)
- Paper: Section 11 gets Proposition R146/R147 ('polynomial cases': perfect induced matchings are 2-SAT; bounded deficiency polynomial; hardness needs unbounded deficiency) (PDF 17 pages). C685: FPT status of nu_ind by deficiency; witness clauses block a direct reduction to Almost 2-SAT (Razgon-O'Sullivan, added to LITERATURE).

## Round 686 (2026-12-02)
- C685 analysed: the deficiency problem is Almost 2-SAT with bounded-size clause bundles (witness constraints are inherently ternary in the deletion setting); XP known, FPT plausible, unresolved.

## Round 687 (2026-12-02)
- Hitting (deficiency) vs packing of PIM obstructions: differ in about 1.9% of random tight supports (r687_pack.py), so C642 cannot be obtained from Lemma F plus disjoint obstructions; global counting (L*) is necessary.

- R148: Lemma F holds whenever some full restriction has no rank-1 two-cell a-group (covering-index selection along the unicyclic index structure; double-edge components handled by the d = 2 case). Remaining: cancellation groups.

## Round 688 (2026-12-02)
- R148 strengthened: Lemma F holds whenever a clean full restriction exists (two-cell groups rank 2 or containing a vanishing cell); clean full restrictions exist in 173185/173185 random full tight F2 supports, while rank-2-only restrictions are missing in a third of them. Lemma F <=> existence of clean full restrictions.

## Round 689 (2026-12-02)
- Zero-column moves never repair cancellation groups (0/10288, r689_moves.py); minimum-weight full restrictions are monomial in 176157/176157 cases. New proof strategy for Lemma F: torus degeneration using the constant-sum labelling; the limit is a full restriction with smaller support iff the exponent E(L) = sum_p (K - L_p) - sum_i (m_i + n_i) vanishes (det D'(t) = t^E det D); Lemma F reduces to a polyhedral feasibility question.

## Round 690 (2026-12-02)
- Torus-degeneration shrink step tested (r690_lp.py): valid over every field (polynomial identities in t); from SAT restrictions it reaches a monomial restriction in 216899 cases and gets stuck in 14667; other restrictions rescue 588/600 stuck supports. Lemma F still open; the strategy needs a good choice of initial restriction.

## Round 691 (2026-12-02)
- Status document proofs/STATUS_SUBRANK_ORDER3_CLAUDE.md (reduction R136 + R145 + L*, proved results R135-R148, closed routes F059-F064, open C665, C676, C669, C685, evidence). Deficiency-k lemma analysed: immediate when ker A is a coordinate subspace; otherwise needs an a-factor torus degeneration (same obstruction as round 690).
- F065: on stuck supports only monomial full restrictions degenerate (e.g. 600 non-monomial of 624 full restrictions never shrink), so the torus-degeneration route to Lemma F is closed.

## Round 692 (2026-12-02)
- R149: Lemma F reduces to minimal counterexamples in which all a-groups have two cells and every full restriction has no vanishing cell and contains a genuine cancellation group (induction S(Z, X) through singleton cells, with value deletions for vanishing cells).

## Round 693 (2026-12-02)
- R149 verified as an algorithm (r693_s.py): 367960 runs on random full tight F2 supports, all outputs perfect induced matchings, no assertion failure; fallback needed only for about 2% (all-pairs remainders with cancellation). Lemma F <=> every full all-pairs support has a full restriction with a vanishing cell.

## Round 694 (2026-12-02)
- Hard core of Lemma F: local repair to a vanishing cell works in 4089/4101 cases with the neighbourhood of the cancellation group and always globally (r694_repair.py); hard-core components have d <= 5 in the data; 19 tight all-pairs d = 3 obstructions, of which the hybrid bound certifies only 3 as non-full.

## Round 695 (2026-12-02)
- Cancellation deletion lemma: a genuine cancellation group has parallel pure vectors e_i; deleting the e_i-values leaves a full support with d - 1 a-values. Extension by a cell of the group works in 4284/4309 hard-core remainders, fails in 25 (r695_canc*.py). No CAS available for the planned Groebner check.

## Round 696 (2026-12-02)
- Cancellation-extension failures classified (r696_why.py): always 'partner picked' for x and 'partner surrounded' for x'; the cancellation step deletes pure-e_i cells of other groups that a perfect induced matching may need (explicit 6-cell example). A virtual-singleton formulation is suggested.

## Round 697 (2026-12-02)
- Index-i rules tested (r697_rule.py, r697_rule2.py): every perfect induced matching picks a cell of the cancellation group, but 1 to 2.5% also pick another pure-e_i cell; deleting only the cancellation group leaves a full support whose matchings extend only in a way equivalent to Lemma F. F066 summarises the Lemma F attempts; Lemma F deprioritised (it cannot give hardness).

## Round 698 (2026-12-02)
- F067: pure-cell substitution does not certify C642 in non-full restrictions (22% bad). New C698 (Lemma K: if Q < d then deleting some value of that coordinate keeps Q), 357/357 F2 checks; Lemma K + Lemma F => C642 for all tight value-degree-2 supports => NP-hardness of order-3 subrank (alternative to L*).

## Round 699 (2026-12-02)
- Lemma K analysis: with B, C fixed, a zero A-column is reachable iff some kernel vector of Psi (x -> sum x_p M_p) has a nonzero coordinate; Lemma K' proved (if all a-group matrices of an optimal restriction are diagonal, a group can be deleted). Data: zero column already present in 95% of first SAT solutions; diagonal restrictions exist in all full but only 81% of non-full cases.

## Round 700 (2026-12-02)
- Milestone: status document updated with the two routes (L*; Lemma K + Lemma F) and proved pieces; paper open problems updated (route B with Lemma K' and R148/R149), PDF recompiled.
- Lemma K: 11795 further F2 checks, no failure (r700_K.py).

### R034. Adaptive full cubic-image checks for p=7

A common two-dimensional projection separates three sampled unrestricted pure spans, with concatenated image rank 714. Seven unrestricted solver runs returned UNKNOWN on two leaves. The harmonic control matches LB39 under independent multiplication. The cover has 54 pending leaves. [Proof, replay instructions and checks](experiments/exterior-lb/r034_generalization/decision_p7/LEARN_IMAGE.md).
## Round 701 (2026-12-02)
- R150 (PENDING AUDIT): with (B, C) fixed, a zero A-column is reachable iff the M_p = B T_p C^T are linearly dependent (the (B, C)-image is not 1-concise), iff the off-diagonal patterns do not span ker A; corollaries: Lemma K for d > r^2 and when a whole a-group vanishes; Lemma K' is the diagonal case.
- F068: one-sided modification (B fixed or C fixed) fails for Lemma K in 36% of the hard F2 cases (r701_fix.py); both-fixed failed in all 6864, as R150 predicts.

## Round 702 (2026-12-02)
- R151 (PENDING AUDIT): codimension-one normal form for the hard case of Lemma K: the (B, C)-image is <r> + e_0 (x) L with L off-diagonal, |supp kappa| >= 2; basis changes of B, C cannot help.
- Data: 4536 codimension-one hard F2 cases (L mostly a single entry); in 490 SAT checks Lemma K held, a deletable group lies in supp kappa in 487 (r702_*.py).

## Round 703 (2026-12-02)
- F069: single-entry case of Lemma K (L = E_jk): freeing row j of B and row k of C gives a zero-column restriction in 98.8% of 4834 F2 cases, freeing rows j, k of both B and C fixes 58 of 59 remaining failures; no bounded local move works always (r703_*.py).

## Round 704 (2026-12-02)
- R152 (PENDING AUDIT): Lemma F for d = 3 in characteristic 0 (and F2, and all but finitely many p): the 19 d = 3 obstructions all have Groebner basis [1] for the fullness ideal (exact, sympy; r704_gb.py).
- LITERATURE: pequalnp.com / open-goat/pequalnp-proofs surveyed to avoid duplication (no subrank, slice-rank or partition-rank hardness work there).

## Round 705 (2026-12-02)
- R153 (PENDING AUDIT): d = 4 census of Lemma F obstructions (312 connected tight all-pairs supports without perfect induced matching, enumeration validated by reproducing the 19 of d = 3); none full over F2, so Lemma F holds over F2 for d <= 4. d = 3 fullness ideals have Groebner basis [1] over GF(2), GF(3) (18/19), GF(5) (15/16 run), GF(7) (3/3 run); instance 14 times out.

## Round 706 (2026-12-02)
- R154 (PENDING AUDIT): case-split certificate (two-cell group lemma: rank-2 groups live in a coordinate plane, rank-1 groups have both b- or both c-vectors along e_i) makes the Groebner test 100x faster; Lemma F holds for d <= 4 in characteristic 0 (all 312 d = 4 and 19 d = 3 obstructions), and for d = 3 in characteristics 2, 3, 5, 7, 11, 13; positive control passes.

## Round 707 (2026-12-02)
- R155 (PENDING AUDIT): field-free zero/nonzero propagation kills every case of all 19 d = 3 and 312 d = 4 obstructions; Lemma F holds for d <= 4 over every field.
- C707 (new): a propagation-consistent case assignment exists iff a perfect induced matching exists; exact agreement on 22,359 random supports with d = 3..6; its hard direction implies Lemma F in general.

## Round 708 (2026-12-02)
- F070: a perfect induced matching cannot always be read off a single consistent case or full restriction; read-off works in all data with at most one rank-2 group, fails with two or more.
- C708 (new): plan for C707 = read-off lemma (<= 1 rank-2 group) + rank reduction.

## Round 709 (2026-12-02)
- F071: explicit counterexample (over every field) to the carrier read-off for all-rank-1 full restrictions (d = 2, two type-c groups sharing a b-value; the perfect induced matching uses the non-carriers); C708(a) restated at the propagation level.

## Round 710 (2026-12-02)
- R156 (PENDING AUDIT): conflict lemma for all-rank-1 consistent cases (no surround conflicts among possible cells; shares only inside type-c groups via b-values or type-b groups via c-values); C708(a) reduced to alternating cycles.
- Data: propagation-level rank reduction holds on 54,485 random supports (consistent <=> consistent all-rank-1 <=> PIM).

## Round 711 (2026-12-02)
- R157 (PENDING AUDIT): Lemma F for full restrictions whose group matrices all have rank one and the same type (any field): orientation of the b-value path/cycle graph, with nonzero coordinates propagating through vanishing off-diagonal entries.

## Round 712 (2026-12-02)
- R158 (PENDING AUDIT): Lemma F for every full restriction whose group matrices all have rank one (mixed types), via 'bad' cells and joint orientation of the b-value and c-value graphs. Remaining for Lemma F: rank-2 groups.

## Round 713 (2026-12-02)
- R159 (PENDING AUDIT): Laplace deletion: a full support stays full after deleting a suitable a-group, for every output index.
- F072: Laplace induction with an arbitrary matching of the rest fails (not every PIM extends); needs a vector-tied hypothesis.
- LITERATURE: pequalnp recheck (no overlap).

## Round 714 (2026-12-02)
- F073: four admissibility rules for rank-2 groups tested on F2 data; R2 (SDR-carrying cell) allows surrounds (63/1428), R3 (strict badness) never surrounds but sometimes leaves no choice (650/1372); the correct rule lies in between and must use the vectors.

## Round 715 (2026-12-02)
- F074: vector-pinned badness R4 reduces read-off failures for rank-2 restrictions to 12/1463 (d = 3) and 0/11 (d = 4); remaining failures are index swaps between a rank-2 and a rank-1 group; free index choice for rank-2 groups (R5) is worse.

## Round 716 (2026-12-02)
- F075 + C710: joint index/cell read-off rules R6-R8; R8 is perfect on all d = 3 data (10,393 F2 restrictions) and fails once among 5 d = 4 restrictions with rank-2 groups (a bad cell occupying two indices).

## Round 717 (2026-12-02)
- F076: R8 passes 404 of 405 rank-2-biased d = 4 F2 restrictions (new SAT generator r717_bias.py); the failure is two bad cells swapping their groups' indices.
- LITERATURE: pequalnp recheck (no overlap).

## Round 718 (2026-12-02)
- F077: R9 (bad cells carry only rank-2-support indices) passes 14,956 restrictions but not the F076 double swap; rule hunting R0-R9 paused in favour of a structural Laplace-reduction argument (notes round 718).

## Round 719 (2026-12-02)
- F078: Laplace reduction of rank-2 groups with vector-tied re-insertion fails in about 5% of cases (row-j cell) and about 1% (any cell); the rank-2 case of Lemma F stays open.

## Round 720 (2026-12-02)
- Milestone: status document section 6 (rounds 701-719: R150-R159, F068-F078, open C698, C676 rank-2 case, C707, C710); paper: new paragraph "Lemma F in small dimension and in the rank-one case" with Lemma R154, Theorem R155 (d <= 4, every field) and Theorem R157/R158 (rank-one case) with proofs, open-problems item updated; PDF recompiled (19 pages).

### R034. Projected quotient rank for the two-row seven-product decision

Two sampled pure spans admit checked quotient-rank-three cuts. On 1395 rank-ten observations the frozen cut rejected only four occurrences of the same starting assignment. Nine interrupted trajectories and two completed UNKNOWN continuations closed no leaf. The harmonic control independently reproduces LB39. All 54 leaves remain pending. [Derivation, counts and replay](experiments/exterior-lb/r034_generalization/decision_p7/PROJECTED_EXTENSION.md).

## Round 721 (2026-12-02)
- d = 5 census for Lemma F started (r721_d5.py, symmetry-reduced: 16 b-orbits); d = 4 reproduction finds one non-tight support with a consistent case but no PIM (not full): C707 needs tightness (OPEN_PROBLEMS update).
- LITERATURE: pequalnp recheck (no overlap).

## Round 722 (2026-12-02)
- R160 (PENDING AUDIT): Lemma F for d <= 5 over every field, via a SAT zero-pattern certificate (r722_sat.py, controls pass) on the complete symmetry-reduced d = 5 census (43095 connected linear supports without PIM; only 6 admit a pattern, all non-tight).

## Round 723 (2026-12-02)
- C711 (new): pattern-level Lemma F; random evidence for d = 6, 7, 8 (no disagreement), exhaustive for d <= 5 (R160).
- d = 6 census set-up: 29 b-orbits, 2.7 million pairs; r723_chunk.py with fast 2-SAT r723_fast.py (verified); throughput too low for one round, optimisation next.

## Round 724 (2026-12-02)
- C712 (new): Lemma F certificate needs only case zeroing, diagonal carrier, SDR and off-diagonal pairing (all d <= 4 obstructions and 600 random d = 5 no-PIM supports stay infeasible without the other families; r724_fam.py).
- Faster pattern encoder r724_sat.py (verified against r722_sat); full d = 6 census postponed (tens of CPU hours).

### R034. Simultaneous mixed-row completion

Joint elimination now tests both target rows against the same pure unknowns. A calibrated translation family at lambda three has two row-compatible 117-dimensional affine spaces, both ruled out by checked pure-quartic parity certificates. Releasing the pure translation constraint gives dimension 819 and explicit counterexamples to transfer of both certificates. Two unrestricted leaf runs returned UNKNOWN; 54 leaves remain pending. [English proof, solver and checks](experiments/exterior-lb/r034_generalization/decision_p7/JOINT_MIXED.md).

## Round 725 (2026-12-02)
- R161 (PENDING AUDIT): pattern-level rank-one Lemma F (the R157/R158 proof uses only the C712 rule families); Lemma F reduces to pattern-level rank reduction.
- F079: one-group-at-a-time rank reduction with other cases frozen fails in about 0.5% of solutions.
- LITERATURE: pequalnp recheck (no overlap).

## Round 726 (2026-12-03)
- C713 (new): local exchange lemma (radius 1, strict decrease of rank-2 groups) for pattern-level rank reduction; holds on all 69,091 sampled solutions of the strict-decrease test and 71,050 of the plain radius test (d = 5, 6), radius 2 never needed; C713 + R161 would give Lemma F in general.

## Round 727 (2026-12-03)
- F080: pure coordinate deletion (only p's own vectors change) realises the rank reduction in about 96% of solutions; failures break only neighbours' diagonal carrier or off-diagonal pairing (r727_move.py, r727_diag.py).

## Round 728 (2026-12-03)
- F081: carrier read-off from reduced solutions fails (even with no rank-2 group).
- F082: index-k move (all rank-2 groups using k as a non-SDR index drop k) works in about 97% of solutions; radius-1 exchanges are pairs of pure-pair rank-2 groups sharing a pure value at an index owned by a rank-1 group.

## Round 729 (2026-12-03)
- Lemma K revisited: equivalent to block-fullness (notes); 147 further d = 5 F2 checks (deficiency 1), no failure; d = 6 SAT too slow. Plan: pattern-level analogue of R150.
- LITERATURE: pequalnp recheck (no overlap).

## Round 730 (2026-12-03)
- F083: zero-pattern relaxation of general (non-full) restrictions never certifies Q <= nu_ind (0 of about 760,000 random tight supports; W itself is pattern-feasible at r = 2); the pattern method is specific to the full case.

## Round 731 (2026-12-03)
- C714 (new): one rank-2 group can always be made rank one with all other cases fixed (35,821 solutions, d = 5, 6); plain deletion fails in about 2.7%, re-solving p's own vector statuses fixes most of those.

## Round 732 (2026-12-03)
- R162 (PENDING AUDIT): pattern-level Laplace deletion (delete an index and its SDR owner; the reduced system survives).
- F084: re-insertion after R162 using read-off PIMs fails for about 1% of solutions.
- LITERATURE: pequalnp recheck (no overlap).

## Round 733 (2026-12-03)
- C715 (new): the reduced-system contradiction for supports without PIM is local: the rules of the groups on a shortest 2-SAT contradiction cycle and their neighbours suffice (all d <= 4 obstructions; 6257 d = 6 and 2354 d = 7 random cases, including 2654 where this is a proper subset); no C712 counterexample.

## Round 734 (2026-12-03)
- F085: minimal unsatisfiable cores of the reduced system are large (mean 60 rule instances at d = 3, 118 at d = 4), dominated by the case split; pairing is used little. Next: characterise the pairing-free subsystem combinatorially.

## Round 735 (2026-12-03)
- R163 (PENDING AUDIT): pairing-free subsystem described combinatorially; its all-rank-1 part is a 2-SAT type problem; strictly weaker than PIM (pairing carries most of the contradiction).

## Round 736 (2026-12-03)
- Anatomy of rank-2 groups in reduced solutions: about 98% are 'split' (one cell carries each index); the owner of the other index is a neighbour in about 93-94% (r736_owner.py).
- LITERATURE: pequalnp recheck (no overlap).

## Round 737 (2026-12-03)
- d = 6 census for Lemma F started (r723_chunk.py with the faster encoder, resumable driver r737_drive.py): 106 of 696 chunks done, 60766 supports without PIM checked, no feasible zero pattern found.

## Round 738 (2026-12-03)
- d = 6 census for Lemma F: 157 of 696 chunks, 123214 supports without PIM checked, no feasible pattern so far.

## Round 739 (2026-12-03)
- d = 6 census: 181 of 696 chunks, 166042 supports without PIM checked; 20 admit a zero pattern, all non-tight.
- F086: class-wise moves (F080 / F082 per sign class of split rank-2 groups) do not cover all cases.

## Round 740 (2026-12-03)
- Milestone: status document section 7 (rounds 720-739); paper: Theorem R160 (Lemma F for d <= 5 over every field, proof sketch with the SAT zero-pattern certificate and the symmetry-reduced census) and a remark on C712, C713, C715; open-problems item updated; PDF recompiled (19 pages, no undefined references).
- d = 6 census: 198 of 696 chunks, 197034 supports without PIM; 24 admit a zero pattern, all non-tight.
- LITERATURE: pequalnp recheck (no overlap).

## Round 741 (2026-12-03)
- F087: Lemma K absorption in codimension one: freeing the values of the supp-kappa groups gives a zero A-column in about 97% of cases, adding neighbour groups in 5710 of 5711.
- d = 6 census: 229 of 696 chunks, 266577 supports without PIM; 24 admit a zero pattern, all non-tight.

## Round 742 (2026-12-03)
- C716 (new): bounded-radius absorption for Lemma K in codimension one (radius <= 2 in all 6021 r <= 4 cases; radius 2 once; partial r <= 5 data radius <= 1).
- d = 6 census: 250 of 696 chunks, 306159 supports without PIM; 24 admit a zero pattern, all non-tight.

## Round 743 (2026-12-03)
- C716 data: codimension two radius <= 1 (1440 cases), codimension one with r <= 5 radius <= 1 (749 cases).
- d = 6 census: 270 of 696 chunks, 339562 supports without PIM; 24 admit a zero pattern, all non-tight.
- LITERATURE: pequalnp recheck (no overlap).

## Round 744 (2026-12-03)
- F088: private values in supp-kappa groups do not guarantee radius-0 absorption for Lemma K (6 radius-1 cases even with a fully private cell).
- d = 6 census: 289 of 696 chunks, 385892 supports without PIM; 24 admit a zero pattern, all non-tight.


### R034 unrestricted p=7 decision checkpoint: unfolded parity

Two calibrated 819-dimensional pure fibers share an independently checked 78-quartet contradiction. Seven translated necessary equations rejected all 59 archived candidates on rank ten, prefix 02. New unrestricted runs remain UNKNOWN. All 54 leaves remain pending. [Proof, scope and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/UNFOLDED_PARITY.md).

## Round 745 (2026-12-03)
- Synthesis note of route B after rounds 700-744 (proved R150-R163; combinatorial core C712-C716; certificates; failed shortcuts F070-F088) and next proof target: C714 (one rank-2 group) via finitely many local configuration types (notes round 745).
- d = 6 census: 336 of 696 chunks, 495434 supports without PIM; 40 admit a zero pattern, all non-tight.

## Round 746 (2026-12-03)
- F089: C714 replacements are not determined by the local configuration of the rank-2 group (171 types; 99.3% local replacements; every type with a non-local outcome also occurs locally).
- d = 6 census: 353 of 696 chunks, 537076 supports without PIM; 40 admit a zero pattern, all non-tight.
- LITERATURE: pequalnp recheck (no overlap).

## Round 747 (2026-12-03)
- R164 (PENDING AUDIT): C714 holds when q has no cross-type contact with p and p's H_c, H_b edges are not both on cycles; global orientation argument (all non-R158 interactions go through q; q has one type).
- Data: the direct selection rule finds a PIM in all 92645 (d = 5) and 22719 (d = 6) sampled one-rank-2 solutions; in all 31352 cross-type cases (d = 5) p can take its unique contact-free cell.
- d = 6 census: 400 of 696 chunks, 630707 supports without PIM; 40 admit a zero pattern, all non-tight.

## Round 748 (2026-12-03)
- R165 (PENDING AUDIT): C714 proved: a reduced C712 solution with exactly one rank-2 group gives a PIM, so Lemma F holds over every field for full restrictions with at most one rank-2 group matrix. Cross-type case via Lemma S (b_x in <e_j>, c_y in <e_i>; exactly one contact cell) and a carrier/pairing chain argument; cycle and vanishing-cell steps sketched.
- Data: selection rule succeeds in 74623 (d = 5) and 14121 (d = 6) one-rank-2 solutions; with two rank-2 groups in 503 of 503 (d = 5) and 287 of 287 (d = 6).
- Paper: Theorem R164/R165 added (papers/partition_rank_hardness.tex, 19 pages).
- d = 6 census: 447 of 696 chunks, 727720 supports without PIM; 53 admit a zero pattern, all non-tight.

## Round 749 (2026-12-03)
- R166 (PENDING AUDIT): segment lemma. Between two rank-2 edges of H_c' (or H_b') a walk through free typed groups has all interior groups among the two owners (length <= 2). Consequences: cycles through one rank-2 group without forced groups contain only it and its owner; the choices of rank-2 groups form a local 2-SAT instance. Data: 1056 walks (d = 5) and 350 (d = 6), all consistent.
- Data: with two rank-2 groups, a shared owner is the typical configuration (231 of 284 at d = 5, 55 of 108 at d = 6).
- F090: the greedy rule "each rank-2 group takes its non-degenerate cell" fails with interacting rank-2 groups (4 of 37 at d = 5 with three, 1 of 155 at d = 6 with two).
- Plain selection rule with two or three rank-2 groups: 594 of 594 (d = 5), 175 of 175 (d = 6).
- d = 6 census: 490 of 696 chunks, 832057 supports without PIM; 54 admit a zero pattern, all non-tight.
- LITERATURE: pequalnp recheck (layout changed to lean/PEqualNP/Outside; no overlap).

## Round 750 (2026-12-03)
- C717 (new conjecture): rank-2 groups interact only along owner relations; a rank-2 group with typed owner takes its non-degenerate cell; owner chains/cycles inside P are coupled by equalities/disequalities.
- Data: feasible set of rank-2 choices nonempty and 2-SAT definable in all 599 (d = 5) and 169 (d = 6) samples; |F| = 1 in 595 of 609 and 143 of 151; all interacting pairs owner-related; the combined rule succeeds in 582 of 582 (d = 5) and 175 of 175 (d = 6).
- R167 (PENDING AUDIT): Lemma F for full restrictions in which no rank-2 group owns another; rank-2 groups then never constrain each other (shared values and R166 segments are degenerate at both ends). Data: 436 (d = 5) and 97 (d = 6), all succeed.
- Paper: Theorem R166/R167 added (20 pages).
- d = 6 census: 522 of 696 chunks, 908269 supports without PIM; 54 admit a zero pattern, all non-tight.


### R034: exact row completion across the unrestricted frontier

All 54 leaves reached a reproducible eight-model checkpoint. Independently verified 432 obstructions and 1728 newly activated coordinates. All 432 also fail the cubic-only test. The new staged mode reserves full row completion for cubic passes. No leaf closed. [Proof, measurements and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/ROW_COMPLETION.md).
## Round 751 (2026-12-03)
- Lemma S2 (owner pair p' = q_p): shared values lie on <e_{j_p}>, degenerate for p, non-degenerate for p'.
- C717 refined: rule V3 (non-degenerate cell unless on an owner cycle) succeeds in 513 of 513 (d = 5) and 139 of 139 (d = 6) solutions; owner-pair signatures recorded (r751_pair.py: 66 and 37 solutions, F nonempty in all).
- F091: V3 refuted by an explicit tight d = 3 support (owner p' must take its degenerate cell). C717 restated with rule V4 (non-degenerate cell only for rank-2 groups owning no rank-2 group): 549 of 549 (d = 5), 154 of 154 (d = 6).
- d = 6 census: 560 of 696 chunks, 1001677 supports without PIM; 54 admit a zero pattern, all non-tight.

## Round 752 (2026-12-03)
- LITERATURE: pequalnp recheck (no overlap).
- All-model robustness check (r752_enumlib.py, r752_all.py): enumerating all reduced solutions (capped) on 972, 1176, 2304, 2038 supports at d = 3, 4, 5, 6: the R165 rule (1531022 models), the R167 rule (452493) and V4 (593180) never fail; greedy all-non-degenerate rule fails 5351 times at d = 3 (test is not vacuous). Uncapped at d = 3: all 2499840 solutions of the 972 supports, no failure. d = 4 (cap 30000): 5442072 solutions on 923 supports, no failure.
- d = 6 census: 588 of 696 chunks, 1073077 supports without PIM; 60 admit a zero pattern, all non-tight.


### R034: first staged long-budget artifact audit

Nineteen distinct leaf jobs returned UNKNOWN after 9.5 aggregate solver-budget hours. Independently checked all 3696 joint cubic obstructions. On a fixed 147-assignment sample the tripartite projection detects 20 and the union of three one-color tests detects 93. A tripartite preload continuation of rank ten prefix 03 timed out without returning a model. The 54-leaf cover remains open. [Proof, evidence and restart instructions](experiments/exterior-lb/r034_generalization/decision_p7/STAGED_LONG_AUDIT.md).

R034 staged batch, second artifact wave: 38 disjoint leaves and the rank-nine parent returned UNKNOWN in 20 aggregate solver-budget hours. All 6135 cubic obstructions verified. All 54 leaves remain open. [Cumulative audit](experiments/exterior-lb/r034_generalization/decision_p7/STAGED_LONG_AUDIT.md).
## Round 753 (2026-12-03)
- R168 (PENDING AUDIT): V4 for one owner pair p -> p' -> typed q'. Killer analysis: the degenerate cell of p can lose both values only to one cell of p' (one value directly on <e_j>, the other through q'); then p' takes its other cell (vectors {j, k} and <e_k>, the F091 shape). All-model checks: 537163 pair models at d = 3..6, no failure; 681 killer cases of the predicted shape.
- Owner-forest shapes (r753_shape.py): owner cycles in 81031 of 197440 (d = 4) and 29141 of 86207 (d = 5) owner-relation solutions; cycles are the main remaining case of C717.
- d = 6 census: 611 of 696 chunks, 1130435 supports without PIM; 60 admit a zero pattern, all non-tight.

## Round 754 (2026-12-03)
- R169 (PENDING AUDIT): isolated mutual owner pair: the pair is decoupled from the typed groups, its feasible choices are exactly the pair-local ones, and these are nonempty on tight supports (the only empty case is the crossed four-share, a non-tight parity support). All-model check: F equals the pair-local set in 60972 (d = 3) and 53103 (d = 4) models.
- R170 (PENDING AUDIT): owner cycles decouple from typed groups; the cycle case reduces to C718 (new: all-rank-2 solutions, which on connected supports have a single owner d-cycle). Data: 144701 models d = 3..6, feasible choices = PIMs of Z_P in all.
- d = 6 census: 650 of 696 chunks, 1222504 supports without PIM; 60 admit a zero pattern, all non-tight.

## Round 755 (2026-12-03)
- R171 (PENDING AUDIT): owner cycles of length >= 3: each group takes its non-i-cell; structure lemma (no mixed cells, at most one i-cell and one j-cell). With R169, R170: C718 proved and Lemma F holds whenever all rank-2 groups lie on owner cycles. Data: 13108 cycles d = 3..6, no failure; non-vacuity check passed.
- Negative check: the combinatorial skeleton alone (values shared only between cyclically adjacent groups) is often tight without PIM (r755_cyc_comb.py); the pattern rules are essential.
- LITERATURE: pequalnp recheck (no overlap).
- Coverage of proved cases over all reduced solutions: uncovered 59152 of 1311672 (d = 4), 46565 of 744800 (d = 5); remaining: chains of length >= 3, chains into cycles, pairs plus further rank-2 groups.
- d = 6 census: 679 of 696 chunks, 1294733 supports without PIM; 60 admit a zero pattern, all non-tight.

## Round 756 (2026-12-03)
- R172 (PENDING AUDIT, sketch): Lemma F in general via the uniform rule RC5 (shielding of groups with rank-2 owners, structure lemma, killers are i-cells, R168/R169/R171 for typed owners and cycles). Data: RC5 meets the feasible set in all 151537 (d = 4) and 104742 (d = 5) models of the previously uncovered class; RC2 (all off-cycle groups non-degenerate) fails in 1567 and 361 (non-vacuity).
- R173 (PENDING AUDIT): d = 6 census complete (696 of 696 chunks): 1711989 connected linear supports, 1337124 without PIM, 60 with a feasible zero pattern, none tight. Lemma F certified for d <= 6 over every field.
- Paper: Theorem R173 (d = 6) and Theorem R168-R171 (owner cycles, single owner pair) added.

## Round 757 (2026-12-03)
- proofs/LEMMA_F_PROOF_CLAUDE.md: assembled proof of Lemma F (R172) as a sequence of lemmas with three explicit gaps (G1 2-cycles with attached children, G2 vanishing typed cells, G3 several children with cross contact).
- Checks: rule RC5 meets the feasible set in all 4221758 (d = 5) and 3092170 (d = 6) reduced solutions with rank-2 groups; structure lemma holds for all 6370996 and 5295903 rank-2 groups; G1 data: a protecting pair-local choice exists in all 17670 critical cases (d = 4).

## Round 758 (2026-12-03)
- Lemma F proof: G1 closed (2-cycles with attached children: finite check of 53 abstract configurations, the 2 without a protecting choice contain a non-tight 6-cell sub-support), G3 closed (all killers are the i-cell; w-bar shares nothing with children and has no cross contact). Remaining gap G2 (vanishing typed cells, bookkeeping).
- Data for G3: 8098 (d = 5) and 8870 (d = 6) typed-owner groups with >= 2 children, none with a killer.
- LITERATURE: pequalnp recheck (no overlap).
- G2 closed (vanishing cells: their zero value is never taken; forced groups end segments; R158 bookkeeping carries over). Proof of Lemma F (R172) complete as written in proofs/LEMMA_F_PROOF_CLAUDE.md, PENDING AUDIT. Route B depends only on Lemma K.
- Paper: Theorem R172 (Lemma F over every field, proof outline) added; route B depends only on Lemma K.
- d = 7 check: RC5 meets the feasible set in all 827074 sampled reduced solutions (16653 supports).

## Round 759 (2026-12-03)
- Switch to Lemma K. F092: generic zero-pattern relaxation of (A,B,C).T = <r> is vacuous (satisfiable on all sampled tight supports with nu_ind < r, also with A normalized, even for r = d). Codimension-one normal form M_{p_k} + N_k M_q = E_kk recorded as the starting point for a Lemma K structure lemma.
- Codimension-one F2 data: deletable group lies in {q} u supp N in 864 of 868 hard cases; |K| = 1 in 1421 of 2270 (r759_codim1*.py).

## Round 760 (2026-12-03)
- Lemma K, codimension one: with Lemma F it is equivalent to C642 for d = r + 1. F093: merging p_k and q fails (4-cell group; Lemma F needs degree 2 in the a-coordinate too: tight F2 examples without PIM). Codimension-one pattern system with R154 cases: unsatisfiable in 2258 of 4480 tight d = 4 supports with nu_ind = 2 (half). Deletable group always in {q} u supp N in 826 further cases.

## Round 761 (2026-12-03)
- F094: image-level deletion in codimension one (Q(<r-1> + e_k (x) M) = r for M = M_{p_k} or M_q) covers only about 40% of hard |K| = 1 cases over F2 (495 of 1245, 463 of 1181); pivot special cases 17% and 36%. Lemma K needs changes of B, C beyond the restricted image.
- LITERATURE: pequalnp recheck (no overlap).
- Spurious codimension-one pattern solutions violate the two-term rank-one algebra inside the merged pair (example recorded); plan: CEGAR with exact local algebraic checks.

## Round 762 (2026-12-03)
- CEGAR for codimension-one Lemma K (r762_cegar.py): pattern system + exact local algebraic check of the merged pair (Groebner over Q and GF(2), GF(3), GF(5), GF(7)) + blocking. In all systems processed, refinement led to unsatisfiability and no locally feasible pattern was found; but about 3 s per Groebner call makes the full d = 4 run infeasible as written. Next: precomputed local verdict table up to symmetry, normalization, and the |K| >= 2 case.

## Round 763 (2026-12-03)
- Codimension-one Lemma K, |K| = 1: CEGAR (r763_cegar.py) certifies all 6912 sampled tight connected d = 4 supports with nu_ind = 2 (every normal form choice unsatisfiable after refinement); the 72 blocked local patterns of the merged pair are infeasible over Q and GF(2), GF(3), GF(5), GF(7) (r763_primes.py). |K| >= 2 prototype (r763_kgen.py): caps and timeouts, no feasible pattern.

## Round 764 (2026-12-03)
- |K| >= 2 attempt (r764_kgen.py): per-pair blocking with infeasibility cores (r764_core.py, greedy relaxation under Groebner over Q); cores have 6-7 of 24 literals, but core computation (40-70 s) still stalls the |K| = 2 systems. Next: turn cores into explicit local rules.
- LITERATURE: pequalnp recheck (no overlap).


### R034: completed 55-job long batch and first-row quotient tests

All 54 unrestricted leaves and the overlapping rank-nine parent returned UNKNOWN in 29 aggregate solver-budget hours. All 6960 candidates already fail the first row. Four quotient-coordinate tests rejected 2784 of 3384 held-out assignments. The eight-model paired pilot took 58.19 seconds with the tests and 12.74 seconds without them. No leaf closed. [English proof, controls and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/FIRST_ROW_QUOTIENT.md).
## Round 765 (2026-12-03)
- Speed experiments: single Rabinowitsch variable 10x faster for exact checks; cores still slow (relaxed trials time out); |K| >= 2 systems do not finish in 7 minutes. Conclusion: Groebner-in-the-loop not viable for |K| >= 2; explicit merged-pair rules needed. Fixed a SIGALRM handler clash between modules.

## Round 766 (2026-12-03)
- R174 (PENDING AUDIT): Sylvester rule for a merged pair (b-vectors or c-vectors parallel outside coordinate k). With R154 it makes the |K| = 1 codimension-one case pattern-unsatisfiable on all 4216 sampled d = 4 and 522 sampled d = 5 supports with nu_ind = d - 2, over every field (without it, 2596 of 5216 satisfiable). |K| >= 2 still satisfiable on all d = 4 samples; at d = 5 |K| = 2 unsatisfiable on 71 of 522.
- F095: virtual-pair and shared-plane pattern rules do not settle |K| >= 2 at d = 4 (3438 of 3438 sampled supports still satisfiable).

## Round 767 (2026-12-03)
- |K| = 2 (d = 4): exact checks (r767_circ.py) show the circuit subsystem (groups q, p_l, p_m) alone is infeasible in 10 of 12 sampled pattern solutions (2 timeouts); the obstruction is local to the circuit. Weighted Sylvester on the circuit adds nothing at r = 3; next: case analysis by sides of the two pairs.
- F096 (ERROR CORRECTION): the codimension-one normal form A = [I | N] of rounds 759-766 is not WLOG (targets are independent diagonal matrices D_p, not E_pp). Withdrawn: the |K| = 1 certifications (round 763 CEGAR, round 766 R174 consequence), F094's image-level analysis, F093's merging claim. Kept: the Sylvester lemma itself, the reformulation of codimension-one Lemma K, the F2 statistics from actual restrictions.

## Round 768 (2026-12-03)
- F096 confirmed on F2 data: D_p = M_p + N_p M_q diagonal and independent in all hard codimension-one cases; single units only in about a third.
- Corrected codimension-one pattern system (r768_sys.py): K empty never satisfiable on sampled d = 4 supports with nu_ind = 2 (consistent with Lemma F), |K| = 1 satisfiable on about half, |K| >= 2 on all; exact structure needed.
- LITERATURE: pequalnp recheck (no overlap).
- Sylvester rule for single-support circuit targets does not reduce |K| = 1 (solver uses two-element supports). Reformulated |K| = 1 as Lemma F for merged groups with relaxed inducedness (one cell per merged group, inducedness only within original groups).

### R034: exact row-deletion lifting at p=7

Seven factors of pure rank 13 multiply to the full first row and second-row indices 4,5,6 at slope 3. The unrestricted rank-14 prefix 02 continuation timed out; 54 leaves remain pending. [Proof, certificate and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/ROW_DELETION_LIFT.md).
- F2 data on merged groups (|K| = 1): target support size 1, 2 or 3; usually one carrier cell per index (r768_merge.py).

## Round 769 (2026-12-03)
- F097: "Lemma F with merged groups and relaxed inducedness" is false: over F2 at d = 4, merging p, q gives a full support while neither Z - G_p nor Z - G_q has a PIM in 76 of 27516 and 128 of 37285 cases; the deletable groups are then outside the pair (adjacent to it); nu_ind stays d - 1 (no counterexample to C642).

## Round 770 (2026-12-03)
- proofs/STATUS_ROUTE_B_CLAUDE.md: status of route B (Lemma F proved as written, Lemma K the only gap, failed approaches F067-F097 in one line each, route A re-evaluated: it needs the same missing deletion lemma; decision: push route B, first a d = 4 certificate of C642 over every field).
- Data: hard codimension-one F2 cases: an a-group is deletable in all 365, a b-value in 199, a c-value in 316 (r770_anycoord.py); nu_ind >= 2 on all 266930 sampled tight connected d = 4 supports.
- Corrected codimension-one CEGAR prototype (r770_cegar.py) too slow (no d = 4 support finished in 9 minutes); next: per-pair checks with cores.
- Per-pair cores (r771_cegar.py): |K| = 1 systems become unsatisfiable (one support needed 36 cores); |K| = 2 passes pair checks and the joint check times out; next: virtual-pair checks (q eliminated).
- Round 772: virtual-pair checks rarely block; joint circuit Groebner (|K| = 2) still times out at 90 s; sympy is the bottleneck.
- LITERATURE: pequalnp recheck (no overlap).
- Round 773: dumped the |K| = 2 joint systems that time out and probed them numerically (r773_num*.py): one degenerates (suggesting infeasible), one inconclusive; exact decision pending.
- Round 774: the two timed-out |K| = 2 systems decided exactly: dump 1 circuit-infeasible (184 s); dump 0 circuit-FEASIBLE (explicit rational point, r774_explicit.py) but infeasible with the remaining group (149 s): the obstruction is radius 1, not circuit-local.
- Round 775: R175 circuit propagation (ratio transfer + rank-one neighbour): a five-line proof of the round 774 radius-1 obstruction; pattern rule r775_rule.py fires on dump 0 (agrees with the 149 s Groebner verdict) and not on dump 1. CEGAR r775_cegar.py = rule + circuit check (300 s) + full exact check (300 s); on seeds 141, 151 no |K| = 2 system finished within 14 minutes (all |K| <= 1 systems unsat as before); per-check logging needed next. pequalnp recheck: no overlap.
- Round 776: R176 (chained ratio transfer with parallel classes and column sets; single-class rank-one rule for every diagonal list, circuit groups included; forced zero SDR entry), r776_rule.py, checked on dump 0 (fires), dump 1 (does not), circuit-only dump 0 (does not; feasible point exists). CEGAR with per-check logging (r776_cegar.py, seeds 161, 171): R175 rule fired 12 times, Groebner reached twice, all 2 circuit and 2 full checks timed out at 120 s.
- Round 777: R176 applied before pair checks (|K| = 1 system on seed 161: 725.6 s -> 185.5 s); dumps of timeout patterns. R177: hand proof that dump r777_dump_4_171_1 forces D_1, D_2 dependent. F098: the full exact check lacked independence of the diagonals; the relaxation of that dump has an explicit point (r777_explicit.py), with independence it is infeasible (306 s, r777_indep.py); fixed in r778_cegar.py.
- Round 778: R176 with sound cores (r778_rule.py; dump 0 core 10 of 24 literals, 3000 random completions fire); CEGAR with cores and the F098 independence determinant: the round 777 timeout pattern now decided infeasible in 291.9 s inside the CEGAR; a second pattern of that support timed out (r778_dump_4_171_1.pkl). Fixed a dump file name clash (r777 dump restored from git).
- Round 779: R178 (partial ratio transfer with remainder, block rank-one collapse) decides both timeout dumps of one d = 4 support by hand: the r778 dump is infeasible outright, the r777 dump reduces to R177. The exact independence check of the r778 dump timed out at 300 s (limit override bug noted). CEGAR seeds 161, 181 running. pequalnp recheck: no overlap. Seed 161: |K| = (1, 2) system UNSAT in 577.9 s with no Groebner call; seed 181 timeout dumped (r778_dump_4_181_1.pkl).
- Round 780: R179 binomial lattice rule (r780_binom.py): decides r773_dump_0 and the round 779 timeout r778_dump_4_181_1 (hand proof: D1[2,2] forced zero), silent on the two patterns with exact feasible points (soundness checks). Time-limit override fixed (r780_cegar.py); CEGAR with R179 (r781_cegar.py) started on seeds 181, 191.
- Round 781: soundness test r781_sound.py: on 215 genuinely feasible random instances neither R176 nor R179 fires (the first variant with all groups kept produced 0 feasible instances, recorded as vacuous). R179 cores via provenance (r781_binom.py). CEGAR seeds 181, 191: one |K| = 1 system closed in 110.8 s (50 R176 + 6 R179 firings); |K| = 2 pair checks are now the bottleneck. r782_cegar.py (R179 cores) started.
- Round 782: pair pre-check with R179 (r783_cegar.py): seed 181 |K| = 1 system 110.8 s -> 43.4 s; pair_core Groebner calls (5 to 20 s each) are now the main cost. New timeout dump r783_dump_4_191_1 (no rule fires); R180: hand proof of its infeasibility via rank-one collapse of merged terms.
- Round 783: R181 linear substitution propagator (r783_subst.py) decides all five infeasible timeout dumps automatically, silent on the two exact-feasible patterns and on 215 random feasible instances. CEGAR r784_cegar.py: seed 181 |K| = 1 system 0.6 s (from 43.4 s). pequalnp recheck: no overlap.
- Round 784: R181 cores (r785_subst.py); r785_cegar.py without pair/circuit Groebner: several |K| = 2 systems now close in 3 to 71 s (seed 191 (1, 2): 498 s timeout -> 22.6 s); two new timeout dumps (r785_dump_4_191_1, |K| = (1, 3); r785_dump_4_181_1, |K| = (1, 2, 3)) on which R181 stalls.
- Round 785: R182 reduced exact check (r785_reduce.py): the two stalled dumps decided in 1.9 s and 20.2 s (one infeasible only with independence). CEGAR r786_cegar.py with reduced checks: all q = 0 systems with |K| <= 2 UNSAT on seeds 181, 191; full checks now sub-second; |K| = 3 system is the current cost.

### R034: certified two-sided repair tests

Any full repair of the recorded rank-13 ten-term witness must change monomials involving at least three of the ten coordinates outside the four missing quartets. Forty local spaces have direct coefficient certificates and five have independently replayed clause proofs. The unrestricted rank-13 prefix 03 timed out after strengthening. All 54 leaves remain open. [Proof, traces and full scope](experiments/exterior-lb/r034_generalization/decision_p7/TWO_SIDED_PATCH.md).
- Round 786: |K| = 3 systems skip the pair stage (r787_cegar.py); found and fixed an unguarded expansion in the reduced check and an unguarded R181 call that stalled both workers (r787_reduce.py); r785_dump_4_191_1: independence determinant vanishes identically after substitution. Workers restarted; no whole support finished yet.
- Round 787: located the |K| = 3 stall inside R181 (expression swell, alarm not delivered); size cap and cheaper zero test in r788_subst.py, BaseException timeouts and fully guarded reduced check in r788_reduce.py; same verdicts on all six dumps; workers restarted. pequalnp recheck: no overlap.
- README: literature comparison table (checked 2026-12-03) and table of new results; paper PDFs now tracked (papers/*.pdf); main paper gains a paragraph on Lemma K progress (R174-R182), 21 pages.
- README: paper table (11 PDFs, all recompiled), 5 proof-note PDFs (proofs/*.pdf, compiled with a minimal wrapper), and complete auto-generated tables of all 182 R results, 46 LB results and 88 failed approaches.
- Round 788: hard-killed subprocess for R181 and reduced checks (r789_hard.py); both workers past the q = 0, |K| = 3 system; two |K| = 3 timeout dumps.
- Round 789: r789_dump_4_191_1 (|K| = 3) infeasible via its relaxation (137.8 s); r789_dump_4_181_1 still open (long run started); scripts/make_readme_tables.py regenerates the README tables.
- Round 790: R183 factor-and-split propagator (r790_split.py): decides the remaining |K| = 3 timeout dump in 3.1 s; all recorded timeout dumps now decided; sound on 215 feasible instances; CEGAR r791 with R183.
- Round 791: R183 cores (r792_split.py; near-full on |K| = 3 patterns); pair stage restored for |K| = 3 with cheap rules only (r792_cegar.py); pequalnp recheck: no overlap.
- Round 792: R184 anchor symmetry (each circuit tested once) and R185 anchor pair constraints for full circuits; r793/r794 CEGAR.
- Round 793: R185 identified with the pair/virtual-pair conditions; anchor checks first, iteration logging (r795_cegar.py).
- Round 793: first d = 4 support completed up to one |K| = 3 timeout pattern, which R183 decides offline (5.2 s); the CEGAR must continue past undecided patterns.
- Round 794: CEGAR continues past undecided patterns (r796_cegar.py) with offline dump decider (r796_dumps.py); certification criterion fixed; no support certified yet.
- Round 795: R186 uniform form (offdiag(M_g) = u_g X, one determinant); check on the round 777 point; first uniform CEGAR too slow per pattern; pequalnp recheck: no overlap.
- Round 796: uniform R186 engine with X eliminated decides all uniform dumps (1.1 to 2.8 s); uniform CEGAR r796_uniform.py running (51 models, all infeasible).
- Round 797: uniform CEGAR with short pre-checks (r797_uniform.py); dense full-circuit patterns remain hard; R187 geometric form (affinely independent points on det(X + diag e) = 0).
- Round 798: dense full-circuit case: workers stalled and stopped; numerical exploration inconclusive (F099); pequalnp recheck: no overlap.
- Round 799: R188 exact F_p certificate method (linear in (c, X) via R186): seed-191 support Q < 3 over F_2 and F_3; 30 nu_ind = 2 supports Q < 3 over F_2; F_3 batch running.
- Round 800: F_p exact checker for p >= 5 with symmetry reduction and polynomial-identity test (r800_ffp.py); F_5 run on the seed-191 support started; F_3 support 1 certified; paper updated with R186-R188.
- Round 801: F_5 run resumed after an environment restart (no restriction in the first 501 representatives per part); independent verifier r801_verify.py.

### R034: three-coordinate repair checkpoint

Of 120 choices, 104 now have checked local refutations and 16 remain pending. Eleven prior proofs transfer by affine image inclusion. The unrestricted rank-12 prefix 02 remains UNKNOWN and all 54 global leaves remain open. [English proof and reproducible audit](experiments/exterior-lb/r034_generalization/decision_p7/TRIPLE_CORE_TRANSFER.md).
- Round 802: seed-191 support has Q < 3 over F_5 (exact, R188); F_3 batch restarted; pequalnp recheck: no overlap.
- Round 803: R189 (hard support = polarized Segre map, compact criterion, GR = 3); paper updated with F_5 and R189.
- Round 804: R190 Q(polarized Segre tensor) = 2 over every field (split-determinant argument): the hard d = 4 support satisfies C642 over every field; paper updated; F_3 batch support 2 certified.
- Round 805: R191 Q(<2,2,2>) = 2 over every field; R192 C642 at d = 4 on the two-cell-group class over every field (exhaustive classification: Segre and <2,2,2>); paper and OPEN_PROBLEMS updated.
- Round 806: README highlights for R186-R192; literature: subrank of <m,m,m> stated open by KMZ; d = 5 sampling: 10 isomorphism types with nu_ind = 3; gcd of slice-pencil minors is 1 for all, so the d = 4 mechanism needs extension; pequalnp recheck: no overlap.
- Round 807: general-d exact F_2 checker (r807_ffd.py), validated at d = 4; d = 5 F_2 runs on the 10 sampled types started (type 1 about one third done, no restriction); d = 5 structure: deleting any group leaves a perfect induced matching.
- Round 808: d = 5 type 1 has Q < 4 over F_2 (exact); type 2 running; no d = 5 structural description yet.
- Round 809: R193 (single-anchor codimension-one case is deletable), R194 (rank <= 2 restricted single-value slices); d = 5 F_2 type 2 running.

### R034: checked 83-equation triple core

The extra coordinates 8,14,21 admit no full repair of the rank-13 reference. The reduced core has a replayed 2610-derived-clause refutation. There are 105 checked and 15 open triple choices. The unrestricted rank-11 prefix 00 timed out; 54 global leaves remain pending. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/REDUCED_TRIPLE_CORE.md).
- Round 810: d = 5 type 2 has Q < 4 over F_2 (exact, both parts complete after resume); resumable coordinator r810_coord.py; R195 and F100 on R194 slices; pequalnp recheck, no overlap.
- Round 811: fast exact F_2 checker r811_ffd.py (validated against r807); R196: d = 5 sampled types 1-4 have Q < 4 over F_2; F101 (geometric rank 4, heuristic); types 5-10 running.
- Round 812: R197 exhaustive d = 5 classification (10 types, equal to the sampled ones); F_2 type 5 needs resume from 23451, type 6 running.
- Round 812 (protocol): RESEARCH_PROTOCOL.md adopted; R191 and R190 proofs made computer-free (block lemma); R191 literature check; paper recompiled.

- R034: mixed block-line separation for the unrestricted two-row solver. A rank-one block column must be independent of all outside columns. The filter rejects 219 of 6960 archived relaxation models and retains every valid two-block subspace in an exhaustive check. The LB39 control multiplies back. Rank 11 prefix 00 timed out at 120 s after one mixed cut and four quartet refinements. All 54 unrestricted leaves remain open. [Proof, code and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/BLOCK_LINE_FILTER.md).

- Auditor (2026-12-04): item 23 audited; count in proofs/Q3_CASE_54.md section 2 corrected by annotation (four inhomogeneous equations); remarks appended to Q3_STRENGTH_STATUS.md and GRAPH_STRENGTH_MOD_IDEAL.md; see audits/STATUS.md.
- Round 813: R119 self-contained proof note (ORDER4_SUBRANK_NP_HARD_CLAUDE.md) and expanded paper proof; R191 normalisation written out; protocol cadence changed to hourly.
- Round 814: R119 literature (Cayley first hyperdeterminant lineage; Lee-Svensson-Thiery k/(12+eps)); F102 essential-deletion route fails on smallest R136 gadget; pequalnp recheck, no overlap.
- Round 815: F103 (slice-level deletion search fails; exact characteristic-2 GR algorithm for degree-2 supports; GR = 7 > Q = 6 on the one-clause R136 gadget).
- Round 816: R198 (rigidity of q-term slice decompositions of <q>, any field), R199 (cover-tight restrictions split into full leg parts); literature (Karam 2024, Chen-Ye 2025); pequalnp recheck, no overlap.
- Round 817: R200 (one-clause R136 gadget has Q = nu_ind = 6 over every field, via R199 and a 5-cell rank-one argument); paper paragraph R198-R200.
- Round 818: R200 Step 3 checked exactly over F_2, F_3, F_5 (r818_x5.py, with positive control); analysis of the multi-clause case (deficiency version of R199 needed); pequalnp recheck, no overlap.
- Round 819: F104 (leg-split subadditivity false in general by Derksen-Makam-Zuiddam non-additivity; leg-split bound not tight on multi-clause instances by local search).
- Round 820: R201 (order-3 subrank NP-hard over F if (H_F): Q_F(T_phi) <= t(phi) - 1 for unsatisfiable phi); OPEN_PROBLEMS (H_F); paper paragraph; literature (no subrank results on rank-one perturbations); pequalnp recheck, no overlap.
- Round 821: conjecture W_k (wasted parts of slice decompositions; F_2 tests k = 1, 2 without failure) and its implication for (H_F), OPEN_PROBLEMS.
- Round 822: queue item 3 closed after 10 rounds (F105; R198-R201 proved/conditional); combinatorial condition C_k tested (r822_cond.py); README rows 21-23; paper; protocol item 5 = wasted-parts lemma W_k; pequalnp recheck, no overlap.

- R034: a deficient three-column block forces a rank drop after its deletion. The filter is exact for a two-volume cubic over F2 and rejects 3208/6960 archived seven-block relaxation models. The LB39 control was multiplied back. Unrestricted rank 11 prefix 00 remains UNKNOWN with 54 global leaves open. [English proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/BLOCK_PLANE_FILTER.md).
- Round 823: F106 (image version of the wasted-parts lemma false, r823_img.py), F107 (per-leg conditions too weak for the unsatisfiable 8-clause instance, r823_ck.py); OPEN_PROBLEMS W_k update.

- R034: contraction of a vanishing quotient cubic forces the span of k active planes to have dimension at most k. Coordinate probes reject all 6960 archived relaxed assignments across the two rows. A fresh unrestricted rank-ten prefix 00 candidate has rank 4 at k=2 and an explicit odd determinant certificate. One mixed cut and four quartets were learned before timeout. All 54 leaves remain open. [Proof and reproducible outputs](experiments/exterior-lb/r034_generalization/decision_p7/CONTRACTED_PLANE_RANK.md).
- Round 824: R196 completed (all 10 d = 5 types certified over F_2; whole d = 5 class with nu_ind = 3 has Q = 3 over F_2 by R197); R202 cross-block vanishing; Karam 2024 read; item 5 re-scoped to mixed Lemma F; pequalnp recheck, no overlap.
- Round 825: F107 confirmed exhaustively (52488 decompositions, max minimum removal 8 < 9); mixed Lemma F recorded in OPEN_PROBLEMS with F_2 test (25 cases, no failure).

- R034: the rank-ten 00 continuation with 14 replayed mixed-row probes produced a model admitting both separate cubic completions. Three shared coefficient equations give 0=1 on that model. The fixed probes missed all 6960 historical assignments; a weight-two kernel test added 1872 historical rejections to the block filter offline. After 120 s the leaf is UNKNOWN; all 54 leaves remain pending. [Proof and reproducible outputs](experiments/exterior-lb/r034_generalization/decision_p7/MIXED_ORBIT_REPLAY.md).
- Round 826: mixed Lemma F and read-off gluing tested with exact tightness filter (r826_glue.py, no failure); read-off conjecture recorded; pequalnp recheck, no overlap.
- Round 827: R203 (carriers with distinct indices in each leg block, any field), first half of the read-off conjecture.
- Round 828: partial write-up of mixed Lemma F (COVER_RIGIDITY note, paper paragraph); protocol queue item 6 (audit-support packages for R136 and Lemma F, from round 833); pequalnp recheck, no overlap.
- Round 829: F108 (R200 obstruction needs a closed 4-cycle; open path version is full); queue item 5 closed early with its partial result; item 6 (audit-support packages for R136 and Lemma F) starts in round 830.
- Round 830: queue item 6 started: self-contained audit package for R136 (proofs/NU_IND_NP_HARD_CLAUDE.md: colouring existence, explicit tightness labels, full counting bound); pequalnp recheck, no overlap.
- Round 831: R136 audit package complete (Lemmas 1-2 machine-checked on 500 formulas, r831_labels.py; literature context); Lemma F inventory (existing assembled proof, gaps G1-G3 closed in round 758; R149 and pattern rules to be written out).
- Round 832: Lemma F audit package, Section 0 and R149 written out in full (LEMMA_F_PROOF_CLAUDE.md), no gap; pequalnp recheck, no overlap.
- Round 833: Lemma F audit package, Sections 1-2 re-derived in full (structure lemma, sharing lemma), no gap.

- R034: two shared coefficients give a minimum-size cubic contradiction on the individually feasible rank-ten assignment. Exact elimination at a fixed edge agrees with direct elimination in 168 checks and rejects 217 archived assignments. The 336-member three-slot orbit misses all archived models; the matched rank-ten prefix 00 run timed out without a model. All 54 leaves remain open. [English proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/SHARED_EDGE_ELIMINATION.md).
- Round 834: Lemma F audit, Section 3 re-derived; finding A1 (Lemma 3.3 (iii) not proved for target r = q_p), OPEN_PROBLEMS; pequalnp recheck, no overlap.
- Round 835: finding A1 settled as a gap in the written proof of Lemma F (F109): the configuration occurs (27876 / 25610 models at d = 5 / 6) and RC5 still works there; README row 15 status updated (computer-verified d <= 6, written proof gap for d >= 7).
- Round 836: gap A1 refined (free g: 1120 models at d = 5, uncontrolled sub-case in 103; r836_a1b.py), repair target stated; F109 updated; pequalnp recheck, no overlap.
- Round 837: candidate repair Rule A1-R for gap A1 of Lemma F tested (all 64 dangerous models at d = 5 compatible, r837_rule.py); proof pending.
- Round 838: Lemma F audit Section 4: A1 located in the first sentence of Lemma 4.2 (R168); repair = extended killer rule, one surround check remaining; d = 6 test running; pequalnp recheck, no overlap.
- Round 839: queue item 6 closed (R136 package no gap; Lemma F audit: Sections 0-4 re-derived, gap A1 partly repaired, remaining step = H_b/H_c orientation compatibility); audit summaries; README row 15; item 7 = orientation compatibility lemma (rounds 840-849).
- Round 840: F110 (Rule A1-R fails in 1 of 65 dangerous models; extended killer rule fails in 491 of 2175 A1 models at d = 5, r840_ext.py); surviving candidate A1-R' (opposite-type group avoids the j-cell's partner); pequalnp recheck, no overlap.
- Audit run 18 (second AI audit): Phase C file 10 (LB32, LB33): counting error in the archived zero-pair test, ten untested dimension-three records; gap repaired by a supplementary run, conclusion unchanged; see audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md.
- Round 841: Lemma A1' (R204) proved: in the A1 configuration the opposite-type group's H_b walk can be oriented away from the j-cell's value; gap A1 (F109) of the Lemma F proof closed in writing; joint test d = 5: 69 of 69 dangerous models (r841_rp.py); d = 6 running.
- Round 842: walk lemma and j-cell protection (R205); Section 5 of Lemma F re-derived with A1 closed; d = 6 rerun of the A1-R' joint test (53 of 53); open item G4 (two typed-owner rank-2 groups joined by a typed segment); pequalnp recheck, no overlap.
- Round 843: G4 proved (R206); queue item 7 complete; Lemma F proof complete as written after the self-audit of rounds 832-843 (A1 closed by R204, R205; G4 by R206), ready for independent audit; G4 census d = 5, 6 (r843_g4.py).
- Round 844: queue item 8 opened (self-contained Lemma F proof and paper appendix); proofs/LEMMA_F_COMPLETE_CLAUDE.md with Sections 0-3 (walk lemma as 3.4); pequalnp recheck, no overlap.
- Round 845: consolidated Lemma F proof: Sections 0-3 cleaned, Section 4 written in full (R164, R165, R168 via walk lemma, G3, G4).
- Round 846: consolidated Lemma F proof: 4.4' (killer partner with other rank-2 groups present) and Section 5 in full (j-cell protection, cycles R169-R171, G1); pequalnp recheck, no overlap.
- Round 847: consolidated Lemma F proof complete in one file (Sections 0-6; G1 as a human-readable lemma with the non-tight certificate; Section 6 with the explicit reduction from one rank-2 group to many).

- R034: online edge elimination learned a two-equation shared obstruction before the unrestricted rank-ten prefix 00 timed out at 240 seconds. Simultaneous contraction has obstruction rank ten on the reference model and positive rank on all 88411 arrays within mixed-bit distance two. All 54 leaves remain open. [English proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/ADAPTIVE_EDGE_CONTRACTION.md).

- R034: eleven odd cubic identities certify 1320 of 1330 triple-coordinate deletions of the rank-ten reference are inconsistent. The remaining ten projected completions multiplied back. One of 30 first-coordinate lifts of chosen representatives succeeded. Rank-ten 00 remained UNKNOWN after another mixed cut and four refinements; 54 global leaves pending. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COORDINATE_REPAIR_COVER.md).
- Round 848: Lemma F appendix started in papers/partition_rank_hardness.tex (B.1-B.3 in full: reduction, single-group and sharing lemmas, propagation, segment and walk lemmas); 6.2 one-sided combination and 6.4 cross-contact sentence added to LEMMA_F_COMPLETE; PDF recompiled; pequalnp recheck, no overlap.
- Round 849: queue item 8 complete: Appendix B 'Proof of Lemma F' of papers/partition_rank_hardness.tex self-contained (B.1-B.6), PDF recompiled (28 pages); item 9 (order-3 subrank hardness: W_k or (H_F)) opens in round 850.
- Round 850: queue item 9 opened (K1, Lemma K in codimension one); R207 merged diagonal form; K1 reduced to (F4) when |supp u| = 2; proofs/LEMMA_K1_CLAUDE.md; pequalnp recheck, no overlap.
- Round 851: K1 work: exact weak-PIM notion for merged groups; F_2 d = 4 data (r851_supp.py): all 508 supports with Q = 3 admit a restriction with |supp u| = 1; no counterexample; literature check, nothing.
- Round 852: R208 (with X != 0 no deletion keeps B, C; K1 iff some codimension-one restriction has |supp u| <= 1; merged-group pattern rules Z4, D4, O4); F_3 exhaustive check at d = 4 infeasible; pequalnp recheck, no overlap.
- Round 853: K1: converse of R208 (1); merged-group zero-pattern system satisfiable on all 6912 sampled tight d = 4 supports with nu_ind = 2 (r853_merged.py); F111.

### R034. Unrestricted p7 decision, mixed-column restoration

The complete affine-kernel restoration scan and a rank-based cross-check rule out seven of ten three-coordinate repair neighborhoods of the stored rank-ten mixed reference. Three neighborhoods survive these tests. The guarded solver adds 49 translated clauses. Two unrestricted rank-ten `00` continuations reported UNKNOWN (180 s and 120 s). No leaf was closed or split. The disjoint frontier has 54 pending leaves over ranks 8 through 14. The harmonic control reproduced LB39, checked by independent multiplication. See [proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COLUMN_EXTENSION_SPACE.md) and [frontier audit](experiments/exterior-lb/r034_generalization/decision_p7/column-cut-cover.log).
- Round 854: K1 exchange sub-claim E2 refuted on F_2 d = 4 data (9 of 1315 realised supp-u pairs, r854_e2.py), F112; decision: close item 9 next round with the conditional theorem; pequalnp recheck, no overlap.
- Round 855: queue item 9 closed early (6 of 10 rounds): conditional theorem R209 (Lemma K implies C642 and NP-hardness of order-3 subrank; Lemma F proved) in papers/partition_rank_hardness.tex; R207 overlap with R193 noted; PDF recompiled; item 10 opens in round 856.
- Round 856: queue item 10 opened (parameterized complexity of subrank, C658); R210: W[1]-hardness and ETH lower bound for sparse 0/1 tensors of unbounded order (Q(T_G) = alpha(G)); pequalnp recheck, no overlap.
- Round 857: parameterized subrank: literature check (AVZ, CGZ, KMZ, Chen-Ye 2025, Yang 2024), R210 not found published; observation that all known exact-value families are FPT at fixed order; FPT route via Chen-Ye outlined.
- Round 858: parameterized subrank: Chen-Ye bounds recorded; bounded slice rank is an XP case; FPT of nu_ind for bounded value degree; pequalnp recheck, no overlap.
- Round 859: queue item 10 closed early (4 of 10 rounds): F113 (copy construction gives Q = rank); R210 and the fixed-order remarks written into papers/partition_rank_hardness.tex (Proposition prop:r210); PDF recompiled; item 11 opens in round 860.
- Round 860: queue item 11 opened: short paper papers/subrank_complexity.tex (sections 1-3: determinantal bound, order-4 NP-hardness and inapproximability, parameterized hardness); pequalnp recheck, no overlap.
- Round 861: short subrank paper: Section 4 (Q(<2,2,2>) = 2, self-contained) and references; intro citations fixed; overly strong novelty claim removed; compiled (4 pages).
- Round 862: short subrank paper: Section 5 (order three: R136 sketch, Lemma F outline with pointer, conditional theorem), explicit <2,2,2> identification, verified references; compiled (6 pages); pequalnp recheck, no overlap.
- Round 863: short subrank paper made self-contained: Appendix A (nu_ind NP-hardness) and Appendix B (Lemma F) added; approximation factors verified; 13 pages.
- Round 864: short subrank paper polished: archive identifiers removed, reduction lemma written in full in Appendix B.1, read end to end; 13 pages; pequalnp recheck, no overlap.
- Round 865: queue item 11 done: short paper papers/subrank_complexity.pdf (13 pages, self-contained) after a referee pass (notation, two over-claims fixed); README Highlights point to it; item 12 opens in round 866.
- Audit run 22 (second AI audit, 2026-12-04): R034_GENERALIZATION_CLAUDE_01.md sections 15 to 27: one false data statement in section 17 (p = 29) and three minor points annotated in place; "Auditor revision" appended; see audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 4.
- Round 866: queue item 12 opened (independent referee pass on papers/subrank_complexity.pdf by a separate session); border subrank defined in the paper; pequalnp recheck, no overlap.
- Round 867: item 12: referee session still running; no review yet.
- Round 868: independent F_2 check of Q(<2,2,2>) = 2 (r868_q222_f2.py, 38700 (B, u) pairs, none; positive control passes); referee session still running; pequalnp recheck, no overlap.
- Round 869: own F_3 check of Q(<2,2,2>) = 2 (r869_q222_f3.py: 78 orbit representatives x 40 u, none; control passes); referee report still pending.
- Round 870: referee session still running (active); no relaunch; pequalnp recheck, no overlap.
- Round 871: R211: Q(<n,n,n>) <= n^2 - n for n >= 3 over every field, so Q(<3,3,3>) <= 6 < 7 (border subrank); Theorem thm:mmn in papers/subrank_complexity.tex (14 pages).
- Round 872: R212: Q(<3,3,3>) = 6 over every field (lower bound by an explicit induced matching of size 6; upper bound R211); Dieudonne equality case source confirmed; minor-divisibility spot check; paper updated; pequalnp recheck, no overlap.
- Audit run 23 (recurring audit session): sections 28 to 32 of proofs/R034_GENERALIZATION_CLAUDE_01.md, second AI audit: no gap found; one inaccurate description (section 29) and three minor points annotated; see audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md, pass 5.
- Round 873: independent review of papers/subrank_complexity.pdf processed (proofs/REVIEW_SUBRANK_RESPONSE_CLAUDE.md): 23 issues confirmed, none disputed, all but one fixed (Segre remark, A = D^{-1}, walk lemma, onepath, nocross, jcell, G1, Lemma A2, intro, abstract); written gap G873 in Lemma F (several rank-2 groups) recorded; Lemma F now complete except G873; thm:condK conditional on Lemma F and Lemma K; review scripts in experiments/s22/review866/; both papers recompiled (15 and 29 pages).
- Round 873 (scheduled part): narrow referee for thm:mmn launched (report pending); R213: nu_ind(supp <n,n,n>) = 2, 6, 9, 12 for n = 2..5 (SAT), so the support method does not reach ceil(3n^2/4) for n = 4, 5; literature: arXiv:2604.19872 (border subrank only), no overlap; paper sentence added (15 pages).
- Round 874: mmn review processed (no false step in R211/R212; Dieudonne citation fixed to Theoreme 1 / arXiv:2409.19631; border subrank citations added); G873 closed in writing by R214 (Lemma B-cons, consistency lemma, both papers, 16 and 30 pages), independent review launched; pequalnp recheck, no overlap.
- Round 875: queue item 12 closed (issue 6.4 fixed: AVZ Section 1.4.1); Lemma B-cons(c) made explicit (exceptional walks end at rank-2 values); item 14 (Q(<4,4,4>), 9 <= Q <= 12) queued after item 13; cons review still running.
- Round 876: Lemma B-cons(b) one-sided case extended (forcing group behind free groups, via propagation), both papers; rule test r876_rule.py: 0 failures (d = 3 exhaustive, d = 4 sample); pequalnp recheck, no overlap.
- Round 877: rule test with killer exception (r877_rule.py, r877_pat.py): 0 failures (d = 3: 6200 patterns; d = 4 sample: 8045 patterns); cons review alive.
- Round 878: rule test at d = 5 (254 supports, 762 patterns, 0 failures, no killer configurations); literature arXiv:2503.22633 (border bound n^2-n+1 over C) cited; pequalnp recheck, no overlap.
- Round 879: killer made structural in Lemma B-killer(b) (both papers); forced-killer rule test: 0 failures (d = 3: 2208 patterns, 45 killers; d = 4 sample: 1653, 46; d = 5 sample: 260, 6); an earlier choice-dependent test definition produced 12 spurious failures (analysed).
- Round 880: structural killer equivalence proved (LEMMA_F_COMPLETE, round 879-880 additions); d = 5 forced-killer sample 0 failures; pequalnp recheck, no overlap.
- Round 881: Lemma B-cons review processed (proofs/REVIEW_CONS_AGENT.md): one fixable gap (killer pick vs sibling j-cell; at most one killer per owner) closed by new Lemma B-killsib (both papers, 16 and 30 pages); walk-uniqueness citation and typo fixed; reviewer scripts in experiments/s22/review874_cons/; narrow review of B-killsib launched.
- Round 881 (scheduled part): structural killer: o automatically free (u_1 vanishing or bad impossible), LEMMA_F_COMPLETE and Lemma B-killer (both papers); queue item 14 setup proofs/MMN_N4_CLAUDE.md (R211 steps fail at n = 4, r = 12).
- Round 882: R211 Step 1 fails at n = 4, r = 12 (r882_div.py, 20/20; controls as predicted); route-B orbit count >= 2,250,862; pequalnp recheck, no overlap.
- Round 883: queue item 13 closed (budget end; B-killsib review pending); item 14 opened; R215: in a restriction of <n,n,n> to <n^2-n> the space V is not singular (n >= 3, any field); corollary Q(<n,n,n-1>) <= n(n-1)-1.
- Round 883 (later): Lemma B-killsib review processed (no false claim; three wording fixes; B-cross pointer); G873 closed and reviewed; reviewer scripts in experiments/s22/review881_killsib/.
- Round 884: item 14: rank-drop and rank-(n-1) characterisation of det R on V (MMN_N4_CLAUDE.md); pequalnp recheck, no overlap.
- Round 885: item 14: route A stalled (n = 3 example has irreducible det|_V); route C local search r885_search.py started (weak: n = 4 best 5 of 10).
- Round 886: item 14 route C annealing r886_anneal.py (q = 9 sanity found; q = 10 best gap 8); route A recorded as F114.
- Round 887: item 14 route C: 9-matching not extendable (off-diagonal span full); exact SAT encoding r887_sat.py (sanity n = 3 q = 6, n = 4 q = 9 found; q = 10 unfinished); pequalnp recheck, no overlap.
- Round 888: item 14 route C: SAT with symmetry breaking still unresolved (n = 3 q = 7 in 240 s; n = 4 q = 10 in 490 s).
- Audit run 26 (second AI audit): R034_GENERALIZATION_CLAUDE_01.md sections 53 to 60 (R059): one missing case in Step 1 of section 60 repaired, three inline annotations and an "Auditor revision" appended; see audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.
- Round 889: item 14: R213/R215 remark in subrank paper (17 pages), R215 review launched, route C recorded F115; literature (2503.17273, 2603.07280); item 15 (submission readiness) planned; pequalnp recheck, no overlap.
- Audit run 26, continued (second AI audit): R034_GENERALIZATION_CLAUDE_01.md sections 62 to 66 (R060 to R062): false intermediate statement of section 63 (U-group when Gamma_W = W) annotated with a counterexample, proof of R061(a) repaired, "Auditor revision" appended; see audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.
- Round 890: queue item 14 closed (R213, R215; F114, F115); README row 18 corrected (unverified KMZ claim removed, R215 added); item 15 opened: full referee session launched, citation table started.
- Round 891: item 15: approximation-factor citations verified (CC, HSS); README consistent with the paper; pequalnp recheck, no overlap.
- Round 892: item 15: BILPS location, order mapping check, notation pass on Section 4 (M(x,z)); paper recompiled.
- Round 892 (later): R215 review processed: correct but not new (equivalent to Q(<n,n,n-1>) < n(n-1), superseded by KMZ Thm 6.1); paper remark replaced by the reviewer's short proof with KMZ citation; registry, README, MMN notes corrected.
- Round 893: item 15 citations (Strassen via KMZ/BCLNWZ, absence claim for Q(<2,2,2>)); pequalnp recheck, no overlap.
- Round 893 (later): full referee report processed (major revision: Appendix B restructure planned; quick fixes: drafting language removed, Lemma F status unified, abstract d<=4 claim removed, BCLNWZ and HSS attributions, border subrank field); ECCC TR25-131 overlap check pending.
- Round 894: novelty checks: ECCC TR25-131 is about the geometric hyperdeterminant (no overlap); Amanov-Yeliussizov cited as related to Theorem 1; no prior statements found for the other new claims.
- Round 895: Appendix B restructure started: B.0 definitions and the rule (R1)-(R3) in both papers; duplicate rule statements removed; toggling lemma plan (proofs/APPENDIX_B_RESTRUCTURE_CLAUDE.md); pequalnp recheck, no overlap.
- Round 896: toggling test (r896_toggle.py): the paper's toggling claim fails on cycles with forced groups (229/6200 at d = 3), holds in all tests for free cycles; strict-growth proof for free typed cycles; uses in B-nocross/B-cross/B-killsib to be rechecked.
- Round 897: R216 (Lemma B-toggle, free cycles) replaces the false toggling sentence of B-nocross; B-nocross, B-cross, B-killsib rewritten in both papers; partition paper q/q clash fixed; d = 5 free-cycle test 0 violations; pequalnp recheck, no overlap.
- Round 898: R216 side claim corrected (forced groups pointing away exist); new written gap G898 (both-cycles case of B-nocross) marked in both papers; tests: both-cycles never occurs (d = 3 exhaustive, d = 4 sample); independent attack launched.
- Round 899: queue item 15 closed (budget end); item 16 opened (systematic verification of Appendix B; plan proofs/LEMMA_F_V2_CLAUDE.md); pequalnp recheck, no overlap.
- Round 900: G898 closed (cycle lemma from proofs/REVIEW_TOGGLE_AGENT.md); B-toggle, B-nocross, B-cross cycle case, B-killsib(c), B-cons(b) replaced in both papers; tests r899_cycledir.py 0 violations.
- Round 901: many-rank-2 lemma delegated to an independent session (proofs/REVIEW_MANYR2_AGENT.md pending); fallback text for Lemma F d <= 6 drafted; pequalnp recheck, no overlap.
- Round 902: own line-by-line check of Lemma B-toggle (rank-2-owner case added); 'order of the arguments' paragraph in B.0 (three forward uses, non-circular); both papers recompiled.
- Round 903: B-cross <-> B-killsib dependency check (well-founded); pequalnp recheck, no overlap.
- Round 904: symmetry-reduction justification for the d = 5, 6 Lemma F censuses (fallback) in proofs/LEMMA_F_V2_CLAUDE.md.
- Round 905: Lemma B-many (R217, many-rank-2 lemma, from proofs/REVIEW_MANYR2_AGENT.md) pasted into both papers (21, 35 pages); old paragraph's killer-route claim corrected; all known steps of Lemma F written.
- Round 905: remark after Lemma F in the subrank paper: computer verification for d <= 6 over every field (R160, R173; symmetry S_2 wr S_d); pequalnp recheck, no overlap.
- Round 906: R160 orbit 13 reproduced with an independent encoder (identical counts); partition paper Appendix B replaced by a pointer to the subrank paper (23 pages).
- Round 907: R160 orbit 7 reproduced (identical); README rows for the partition paper; item 17 planned (submission packaging + Lemma K idea thread); pequalnp recheck, no overlap.
- Round 908: final Appendix B review processed (complete up to fixable gaps); R-1..R-7 applied to papers/subrank_complexity.tex (22 pages, recompiled); R216 note; fix-check review launched.
- Round 908 (cont.): fix-check review (all fixes correct); E1-E4 applied; papers/subrank_complexity.pdf recompiled; item 16 closed.
- Round 909: item 17 started (submission packaging): Appendix C (computations) in papers/subrank_complexity.tex, recompiled; checklist proofs/SUBMISSION_SUBRANK_CLAUDE.md; pequalnp recheck 5171dc9, no overlap.
- Round 910: item 17 steps 3-4: abstract/introduction claims checked and corrected; appendix notation fixes; papers/subrank_complexity.pdf recompiled.
- Round 911: Lemma K idea thread: K-O1 (<2,2,2> is a tight degree-two support with border subrank 3 > nu_ind 2; closed relaxations cannot prove C642, F116), idea K-I1 with test plan in proofs/LEMMA_K_IDEAS_CLAUDE.md; pequalnp recheck.
- Round 912: item 17 step 4 (main-text notation), K-O1 remark in the paper's order-3 section; papers/subrank_complexity.pdf recompiled.
- Round 913: renaming proofread (gKh fix); literature pass 2025-2026, no overlap (LITERATURE.md); pequalnp recheck e20392d, no overlap.
- Round 914: Lemma K thread: K-I1 is C642 restated (F117); idea K-I2 (Cauchy-Binet on the degree-two pencil) with test plan.
- Audit run 29 (second AI audit, 2026-12-04): R034_GENERALIZATION_CLAUDE_01.md sections 74 to 80; R065 no gap found; R066 gap repaired (missing case \(sx\) or \(sy\) in \(P\); statement unchanged); see audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.
- Round 915: final referee pass on the subrank paper launched; arXiv build check (date, display split, LaTeX error from round 908 fixed, 0 errors); pequalnp recheck 60b8588, no overlap.
- Round 916: K-I2 acyclic-case census (d = 5: 37462 of 43095 supports without PIM have an acyclic (b,c) graph), experiments/s22/r916_acyclic.py; final referee pending.
- Round 917: final referee of the subrank paper processed (minor fixes applied; 23 pages, 0 errors); item 17 closed; hard Lemma K cases mostly acyclic (r917_hardacyc.txt); item 18 (Lemma K, acyclic case) opened.
- Round 918: item 18 started (Lemma K for acyclic supports): statement, forest rank = term rank, plan in proofs/LEMMA_K_ACYCLIC_CLAUDE.md; new bibliography entries verified; pequalnp recheck 36538cd, no overlap.
- Round 919: item 18: leaf conjecture false (F118; r919_leaf.txt, r919_inner.txt).
- Audit run 30 (second AI audit, 2026-12-04): R034_GENERALIZATION_CLAUDE_01.md sections 83 to 98; R067 no gap found for \(l\notin\{x,y\}\); gap repaired for \(l\in\{x,y\}\) (auditor remark with proof; statement of section 98 unchanged); see audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.
- Round 920: item 18: two-cell acyclic hard cases (35, all with a deletable group in supp kappa; r920_twocell.txt); pequalnp recheck.
- Round 921: item 18: 36 two-cell acyclic hard cases stored (r921_cases.pkl); feature analysis (r921_feat.txt): R151 form and rank bound confirmed, no separating feature; next: leaf-cell column freedom.
- Round 922: item 18: leaf-column freedom explains only 6 of 36 two-cell hard cases (r922_leafcol.txt); pequalnp recheck d9210d8, no overlap.
- Round 923: item 18: multi-column move tests (r923_groupmove, r923_v1, r923_v3): radius-1 local moves give a deletion in 34/36 two-cell hard cases, radius 2 in 36/36; candidate 'local exchange'.
- Audit run 31 (second AI audit, 2026-12-04): R034_GENERALIZATION_CLAUDE_01.md sections 99 to 106; R069, R070 no gap found; R068 needs \(x\notin L_X\) (false otherwise, annotated); R071 gap repaired (missing subcase; \(x\) or \(y\) in \(L\); unit clause needs \(L\ne\{x,y\}\); row bound unchanged); see audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.
- Round 924: item 18: d = 6 acyclic hard cases (28, r924_cases6.pkl); local exchange not supported (r924_moves6.txt); pequalnp recheck.
- Round 925: item 18 closed: F119 (direct attempts), new R218 (order-3 NP-hardness needs Lemma K only on acyclic supports; recoloured Appendix A gadget; r925_acycgadget.py); item 19 planned (Lemma K on the gadget class).
- Round 926: R218 review processed (correct), fixes applied, Proposition prop:acyclic in papers/subrank_complexity.tex (23 pages); item 19 started (proofs/LEMMA_K_GADGET_CLAUDE.md); pequalnp recheck f44f15a.
- Round 927: prop:acyclic proof completed in the paper; gadget data (r927_gadgetK.txt): exact F2 subrank beyond nu out of reach; Lemma K on gadgets equals C642 there; next: k-deletion form.
- Round 928: item 19: k-deletion form is a reformulation; F120 (zero-pattern route fails on acyclic supports too); decision to try a Cauchy-Binet certificate for d - nu = 2; pequalnp recheck.
- Second AI audit, run 32 (2026-12-05): R034_GENERALIZATION_CLAUDE_01.md sections 107 to 116 audited; R073 to R076 no gap found; R072 needs \(x\notin L_X\) (false otherwise); conjecture of section 109 needs \(x,y\notin L\) (false otherwise); notes in the proof file, record in audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md.
- Round 929: F121 (rank-only certificates cannot refute near-full subrank on acyclic supports; r929_rankcert.py); item 19 closed; item 20 opened (combined pattern + rank test).
- Round 930: item 20 closed (F122, r930_combined.py); item 21 opened (constant-factor bound Q <= C nu_ind, gap question); pequalnp recheck.
- Round 931: item 21 closed (constant factor trivial, gap route impossible); R219 NP-hardness of border subrank at order >= 4 (paper Corollary cor:hard, abstract); README status sentence; item 22 opened (border subrank at order 3).
- Round 932: literature check for R219 (no prior hardness of border subrank); item 22 plan and C932 (border subrank of graph tensors = VC?); pequalnp recheck.
- Round 933: C932 false (triangle graph tensor = W, border subrank 1 < VC 2), F123.
- Round 934: item 22 closed (F124: no order-3 class for border subrank hardness); item 23 opened (numerical search for Q(<4,4,4>) >= 10); pequalnp recheck.
- Round 935: item 23: numerical LM search (r935_numsub.py); calibration n = 3 ok, n = 4 q = 9 stalls (proofs/Q444_NUMERICAL_CLAUDE.md).
- Round 936: item 23: calibration fixed (n = 4 q = 9 exact found); q = 10: 4 starts, no bounded solution (r936_*.txt); pequalnp recheck.
- Round 937: item 23: near-9 starts (r937_near9.py): no bounded q = 10 solution; cumulative 0/6.
- Round 938: item 23 closed (F125, numerical evidence only); item 24 opened (packaging of papers/partition_rank_hardness.tex); pequalnp recheck 217a9b3.
- Round 939: item 24 started (partition paper build check, checklist); final referee launched; R219 found to duplicate R121(a) (registry and LITERATURE corrected).
- Round 940: item 24: partition paper overfull boxes 7 -> 1, abstract (v) and Lemma K paragraph updated (Lemma F, R218); recompiled; pequalnp recheck.
- Round 941: item 24: literature pass (LITERATURE.md), Brand-Kaski-Wang cited as ESA 2026; partition paper recompiled.
- Round 942: item 24: partition paper final referee processed, G1-G4 fixed (labelling lemma, R114 range, order >= 4 asymptotic claims withdrawn/reproved, 3DM citation); registry notes; pequalnp recheck.
- Round 943: item 24: partition paper overlap with the companion removed (23 -> 18 pages), border strength factors corrected, abstract (i) and Discussion rephrased; 0 errors.
- Round 944: item 24: partition paper bibliography (29 entries, all inline citations converted to \cite, arXiv titles checked), 19 pages, 0 errors, 0 undefined citations; README pointer to Appendix B corrected; pequalnp recheck 315a097 (no overlap).
- Round 945: item 24 CLOSED: partition paper archive labels removed (E12), Lemma lem:Qsr / R220 (Q(X+Y) <= Q(X)+sr(Y)) proved for R138 (E8), E6, E9, E15-E18 done; GSS cited; 19 pages, 0 errors; registry R220, DEPENDENCY_GRAPH, RESEARCH_PROTOCOL, LITERATURE updated.
- Round 946: R220 independently reviewed (correct; wording fixes in the partition paper); F126 certificate barrier; queue item 25 opened (branching lemma for (H_F)); pequalnp recheck 3cf9869 (no overlap).
- Round 947: item 25: R221 (multiset R136 family, closed under restriction), R222 (conditional: (U), (B), (C) imply (H_F)), C947; proofs/BRANCHING_HF_CLAUDE.md; experiments r947_*.
- Round 948: item 25 CLOSED (F127); R221 independently reviewed (proofs/REVIEW_R221_AGENT.md); smallest open (H_F) instance 26 cells; r948_symsat.py; pequalnp recheck aeae676 (no overlap).
- Round 949: queue item 26 opened (subrank gain g); R223; G1-G4 in OPEN_PROBLEMS; proofs/SUBRANK_GAIN_CLAUDE.md; experiments/s23/r949_gain.py.
- Round 950: item 26: G1 identified with C650/C647 (not new); G2 random test on 2x2x2 inconclusive (r950_g222.py); pequalnp recheck 89f016f (no overlap).
- Round 951: item 26: slice-rank certificates fail (R138 tensor has sr_F2 = 5, Q = 3; r951_srcert.py); <2,2,2> gain probe (r951_mm.py) inconclusive.
- Round 952: item 26 CLOSED (F128); R138 note (sr_F2 = 5); item 27 opened (C598 over F2), threshold-2 data on 45866 intersecting supports (r952_c598.py); proofs/TERM_RANK_F2_CLAUDE.md; pequalnp recheck 89f016f.
- Round 953: item 27: R224 (intersecting support implies Q <= 1 over F2; classification of intersecting families in [m]^3), C952 settled; r953_classify.py.
- Round 954: R224 independently reviewed (correct, sharpened to all fields of characteristic 2); nu = 2 search over F2 (4401 supports, no counterexample; r954_nu2.py); pequalnp recheck e0891ae.
- Round 955: item 27: R225 (minimal counterexamples to Q <= nu are vertex-critical); 4916 vertex-critical nu = 2 supports over F2 with Q <= 2 (r955_crit.py).
- Round 956: item 27 CLOSED: R226 (Q <= nu(supp T) in characteristic 2, char-2 Cauchy-Binet for Cayley's first hyperdeterminant); r956_cb.py, r956_full.py; pequalnp recheck 8164ec0.
- Round 957: R227 (order-d version of R226; C572 and C584 hold in characteristic 2).
- Round 957: R226 independently reviewed (correct; proofs/REVIEW_R226_AGENT.md); R227(iv) border subrank <= pq <= nu; LITERATURE full-text check; queue item 28 opened (parity bound pq on R136 gadgets).
- Round 958: item 28 CLOSED (F129: pq >= t on the unsatisfiable conflict gadget; r958_pq.py, r958_detail.py); item 29 opened (paper on the char-2 term-rank inequality); proofs/PARITY_BOUND_CLAUDE.md; pequalnp recheck cf604a7.
- Round 959: item 29: first draft papers/term_rank_char2.tex/.pdf (5 pages, 0 errors); README paper table updated; R227 sent to independent review.
- Round 960: item 29: R227 independently reviewed (correct; proofs/REVIEW_R227_AGENT.md), fixes applied to the paper, registry, notes, README and OPEN_PROBLEMS (C584 already settled by R142); bibliography extended; full-paper referee launched; pequalnp recheck cf604a7.
- Round 961: item 29 CLOSED: papers/term_rank_char2 revised after the full referee pass (even d over every field, comparison with Q <= m(T), general limitation proposition, bibliography fixed); proofs/REVIEW_TERMRANK_PAPER_AGENT.md, proofs/REVIEW_TERMRANK_RESPONSE_CLAUDE.md; 7 pages, 0 errors.
- Round 962: confirmation review of papers/term_rank_char2 (accept; proofs/REVIEW_TERMRANK_PAPER_AGENT2.md), polish and Glynn 1998 citation; queue item 30 opened (C962 private-value supports); pequalnp recheck 8467877.
- Round 963: item 30: exact decomposition SAT model r963_gfp.py (experiments/s24); small cases Q = nu over F3, prism Q = 3 over F2, prism over F3 undecided; proofs/PRIVATE_VALUE_CLAUDE.md; citation data verified.
- Round 964: item 30: numerical evidence Q_R(prism graph tensor) = 3 = nu (r964_lm.py, 150 starts); pequalnp recheck ede8eb3.
- Round 965: item 30: R228 (C572 reduces to disjoint unions of factor-critical graphs); prism graph tensor Q = 3 = nu over F3 (exact).
- Round 966: item 30 CLOSED (F130); r966_fc.py data (Q = nu on all decided factor-critical graphs, limit 6 vertices); pequalnp recheck 7a6d7c1.
- Round 967: item 31 opened (packaging papers/subrank_complexity); new subsection sec:barriers (prop:cert, characteristic-2 matchings, multiset family, 26-cell instance), 24 pages, 0 errors; R228 sent to independent review.
- Round 968 (part): subrank paper: prop:cert cites Even-Selman-Yacobi 1984 (data verified), multiset remark made self-contained; pequalnp recheck 9d31c9a (112454 paths, 0 matches).
- Round 968: R228 independently reviewed (correct; proofs/REVIEW_R228_AGENT.md), fixes applied to the registry, notes and r963_gfp.py; reviewer scripts in experiments/s24/review_r228; subrank paper: graph-tensor paragraph added (24 pages, 0 errors); full referee pass launched.
- Round 969: item 31 CLOSED: subrank paper revised after the full referee pass (proofs/REVIEW_SUBRANK_PAPER_AGENT3.md, proofs/REVIEW_SUBRANK_RESPONSE3_CLAUDE.md); BILPS corrected to SODA 2022 in all three papers; reviewer scripts in experiments/s24/review_subrank3.
- Round 970: queue item 32 opened (characteristic-p term-rank bounds); R229; proofs/CHARP_TERM_RANK_CLAUDE.md; experiments/s25/r970_charp.py; pequalnp recheck 9b41cb0.
- Round 971: R229 independently reviewed (correct; proofs/REVIEW_R229_AGENT.md; reviewer scripts experiments/s25/review_r229); R230 sharpness family (F_p[Z/m], m even, m | p-1).
- Round 972: R230 verified numerically (experiments/s25/r972_r230.py; nu = m - 1); Section 5 of papers/term_rank_char2.tex (Theorem 5.1 = R229, Proposition 5.2 = R230), paper retitled "Subrank and term rank in positive characteristic"; TR2 bibitem updated in subrank_complexity.tex; pequalnp recheck e171560 (113970 paths, no overlap).
- Round 972 (cont.): independent review of R230 and Section 5 (proofs/REVIEW_R230_AGENT.md): correct; attribution corrected (Maillet 1894, Paige 1947, Hall-Paige 1955; Euler dropped); registry row states nu = m - 1 and all f.
- Round 973: F129 barrier extended to every characteristic (term-rank paper remark after Proposition prop:limit; FAILED_APPROACHES F129); one sentence on the char-p bound in the barrier subsection of subrank_complexity.tex; experiments/s25/r973_hqp.py (hq^{(p)} rarely equals Q); queue item 32 CLOSED.
- Round 974: queue item 33 opened (real subrank, proofs/REAL_SUBRANK_HARDNESS_CLAUDE.md; OPEN_PROBLEMS C974; LITERATURE); pequalnp recheck e171560 unchanged.
- Round 975: R231 (real subrank at threshold 2 is linear algebra; C974 answered negatively); experiments/s25/r975_q2.py; LITERATURE (CGZ Theorem 1.10, Seigal-Sturmfels, de Silva-Lim).
- Round 975 (cont.): independent review of R231 (proofs/REVIEW_R231_AGENT.md): correct; editorial fixes P1-P3 applied (self-contained orbit argument, Cauchy-Binet spanning, Zariski density).
- Round 976: R232 (real fixed threshold with one fixed dimension is polynomial, via Grigoriev-Pasechnik); OPEN_PROBLEMS C974 update; LITERATURE (Grigoriev-Pasechnik, Barvinok); pequalnp recheck e171560 unchanged.
- Round 976 (cont.): independent review of R232 (proofs/REVIEW_R232_AGENT.md): theorem correct, proof corrected (no infinitesimals; GP Theorem 1.2 for D = Z and Corollary 1.6; polynomial bit complexity).
- Round 977: finite-field analogue of R231 proved as a remark (unregistered); numerical (H_R) test on the 26-cell gadget inconclusive (experiments/s25/r977_lm26.py; control q = 11 did not converge).
- Round 978: R233 (every fixed threshold polynomial over R for all formats; coordinate-projection lemma over every field); OPEN_PROBLEMS C974 update; pequalnp recheck f615fce (115970 paths, no overlap).
- Round 979: R233 independently reviewed (proofs/REVIEW_R233_AGENT.md; stronger three-factor form recorded); Proposition prop:fixedk (R231-R233) added to papers/subrank_complexity.tex (BPR, BDE, GP cited); warm-start (H_R) experiment experiments/s25/r979_warm.py; queue item 33 CLOSED.
- Round 980: queue item 34 opened (algebraic refutations of restriction systems; proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md; OPEN_PROBLEMS C980); pequalnp recheck b0b53f5 (118993 paths, no overlap).
- Round 981: F126 scope for item 34 (constant-degree refutations over Q excluded unless NP = coNP); experiments/s26/r981_ns.py: no Nullstellensatz certificate of multiplier degree <= 4 for <2,2,2> onto <3> over F_32003.
- Round 982: F131 (polynomial-size algebraic refutations fall under F126); queue item 34 CLOSED; referee fixes R1-R8 to Proposition prop:fixedk applied in papers/subrank_complexity.tex (Renegar added; PDF 26 pages); pequalnp recheck 85bedc4 (120993 paths, no overlap).
- Round 983: queue item 35 opened (parameterized complexity of order-3 subrank; proofs/PARAMETERIZED_SUBRANK_CLAUDE.md; OPEN_PROBLEMS C658 update); R141 row notes that prop:fixedk supersedes its bound.
- Round 984: item 35 notes: normal form for bounded slice rank; FPT reduction of the single-special-factor case to the matrix-space problem KMW; pequalnp recheck 86df80a (122993 paths, no overlap).
- Round 985: R234 (subrank over F_q is FPT at every fixed order, q^{O(d k^d)} poly(n)); experiments/s26/r985_kmw.py, r985_fpt.py; OPEN_PROBLEMS C658 update.
- Round 985 (cont.): independent review of R234 (proofs/REVIEW_R234_AGENT.md): correct; corrections applied (eps-bias over F_q, citations, running time (kn)^{O(d)}, codimension bound).
- Round 986: R234 added to papers/subrank_complexity.tex as Proposition prop:fpt (abstract updated; AGHP, AMN, Yang cited); queue item 35 CLOSED; pequalnp recheck 40b8f72 (123993 paths, no overlap).
- Round 987: queue item 36 opened; R235 (FPT over R and C at fixed order via generic projection); (H_F) note on growing thresholds; LITERATURE (Gabizon-Raz).
- Round 987 (cont.): independent review of R235 (proofs/REVIEW_R235_AGENT.md): correct with minor corrections; corrections applied (sequential lemma, N = 2dm, explicit Vandermonde-type family with proof, bit sizes, Renegar citation).
- Round 988: R235 merged into Proposition prop:fixedk of papers/subrank_complexity.tex (generic projection, FPT over R and C; abstract updated; Gabizon-Raz cited); queue item 36 CLOSED; pequalnp recheck dcdcd6b (125752 paths, no overlap).
- Round 989: queue item 37 opened (submission state of the subrank paper after rounds 969-988; full referee pass launched; subrank over Q at threshold 2).
- Round 990: fourth referee pass of the subrank paper incorporated (proofs/REVIEW_SUBRANK_PAPER_AGENT4.md, response proofs/REVIEW_SUBRANK_RESPONSE4_CLAUDE.md): Section 3 rewritten (lem:proj, thm:fptR at every fixed order, prop:thr2), notation unified, gaps C1-C3 and D1 closed, introduction updated, GP and BPR removed.
- Round 991: R8 fixed in the subrank paper (biadjacency-rank argument); OPEN_PROBLEMS C991 (subrank over Q at threshold 2: hyperbolic-plane criterion, Q(sqrt 2) example; dropped from item 37); order-d check of thm:fptR launched.
- Round 992: order-d check of thm:fptR incorporated (proofs/REVIEW_FPTR_ORDERD_AGENT.md; two wording changes); C991 wording; queue item 37 CLOSED (subrank paper final apart from owner decisions); pequalnp recheck 817d0c9 (127129 paths, no overlap).
- Round 993: queue item 38 opened (term-rank paper submission state, full referee pass launched; then C572 with R229 and R228).
- Round 994: referee pass 3 of papers/term_rank_char2.tex incorporated (response proofs/REVIEW_TERMRANK_RESPONSE2_CLAUDE.md; prop:limit over every field; hq^{(p)} defined; sharpness caveat; 9 pages); OPEN_PROBLEMS: C572 update (R229 gives only a b-matching bound) and (H_F) status note.
- Round 995: queue item 38 CLOSED (term-rank paper final apart from owner decisions; no new idea for C572 outside characteristic 2; prop:limit sign checked).
- Round 996: queue item 39 opened (registry and paper consistency); R141, R229, R230 rows and README updated to the final paper labels; pequalnp recheck 394afbe (128160 paths, no overlap).
- Round 997: stale prop:fixedk references updated (DEPENDENCY_GRAPH, OPEN_PROBLEMS, PARAMETERIZED notes); queue item 39 CLOSED; loop switches to minimal mode.
- 2026-12-05, second AI audit (run 36): MMN_N4_CLAUDE (R215): no gap found. LEMMA_K1_CLAUDE: wording ERROR in R208 (1) first half annotated and corrected (deletion with fixed B, C is possible for X != 0 exactly when |supp u| = 1); audits/AUDIT_LEMMA_K1_CLAUDE.md.
- 2026-12-05, second AI audit (run 37): LEMMA_K_ACYCLIC_CLAUDE: no gap found. LEMMA_K_GADGET_CLAUDE: closing note of round 928 annotated (the d <= 4 base case is justified only for two-cell supports; 212 acyclic tight d = 4 supports with one-cell groups have nu_ind = 2); remark that the Hall condition of F121 is automatic; audits/AUDIT_LEMMA_K_GADGET_CLAUDE.md.
- Round 1054: after second AI audit run 51 (scope gap in ALGEBRAIC_CERTIFICATES_CLAUDE), F131 and C980 restricted: covered are Nullstellensatz, polynomial calculus (Clegg-Edmonds-Impagliazzo 1996, degree-d refutability in time n^{O(d)}) and bit-size-counted proof systems; constant-degree Positivstellensatz over R is not covered (affects only real subrank). Response appended to proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md; LITERATURE entry. Papers unaffected (no paper states F131).
- Round 1074: queue item 40 opened (explicit tensor rank beyond 3n; minimal mode ended on the user's instruction). proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md (literature map; the F_2 field-multiplication tensor already has rank >= 3.52n - o(n) by the code argument, so the open (3+eps)n problem is the field-independent one; code-bound fixed points for q = 2, 3, 4 computed in experiments/s27/r1074_lp.py); OPEN_PROBLEMS C1074; LITERATURE entries.
- Round 1075: F132 (slice-code amplification gains at most g_q = rho_q(1) per order, g_2 = 4.4035, by Gilbert-Varshamov; so it reaches only n^{1+o(1)} in the Raz regime); field multiplication excluded for Q2 over large fields (mu_q(n) <= 3(1 + 4/(q-3)) n for q = 2^r >= 16); experiments/s27/r1075_gv.py; C1074 update.
- Round 1076: exact N_2(n, n) for n <= 5 by integer programming (1, 3, 6, 8, 13; n = 6: 15 found, dual bound 14), compared with mu_2(n): at n = 4 the code bound 8 is not tight (mu_2(4) = 9), so the joint B/C structure matters in small cases; Q2 calibration (rank > 3n needs n >= 9 for generic tensors). experiments/s27/r1076_codes.py.
- Round 1077: F133 (substitution with a dimension-bounded final step is capped at 3n; inside the scheme a field-independent (3 + eps) n needs Q2', restriction-robust rank of n x t x t restrictions, t = O(sqrt n), true for random tensors by a counting argument); C1074 update.
- Round 1078: R236 (tight-support lemma: in a decomposition of a direction-A nonsingular n x n x n tensor, every weight-n support of the A-code is an information set of the B- and C-codes; with uniqueness of the [8,4,4] code and an exhaustive S_8 check this gives a short proof of mu_2(4) >= 9); item 40 pivots to Q1 (Q2' not testable at small sizes). experiments/s27/r1078_tight.py.
- Round 1079: N_2(5,6) = 14 and N_2(6,7) = 17 (integer programming), so R236 applies at r = 13 for n = 5; scaling analysis: tight-support arguments can only push the code bound to about N_q(n, n+1), i.e. additive O(1) gains unless the weak spanning condition is restrictive. experiments/s27/r1079_n5.py.
- Round 1080: queue item 40 CLOSED (F134: joint-support gains are additive O(1); with F132, F133, R236 no route to a linear gain); queue item 41 opened (lower bounds for resolution over parities, Res(+)); proofs/RES_PARITY_CLAUDE.md (literature map, first target); exact parity-decision-tree depth solver experiments/s28/r1080_pdt.py (small dense instances: no parity advantage); OPEN_PROBLEMS C1080; LITERATURE entries.
- Round 1081: depth-N^2 ceiling of the random-walk-with-restarts framework recorded from accessible sources (proofs/RES_PARITY_CLAUDE.md Section 4); full-text fetches of arXiv/ECCC PDFs blocked pending approval.
- Round 1082: DT vs PDT depth for small Tseitin formulas (K4, K_{2,3}: 5 vs 4) and the XOR-lift calibration lemma (PDT(F o XOR) <= PDT(F) + w; triangle data 3 -> 5 match); experiments/s28/r1082_tseitin.py.
- Round 1083: queue item 41 CLOSED early (resumable; full texts blocked, solver too small for inner-product lifts); queue item 42 opened: R(<3,3,3>) >= 21 over F_2; slice-rank-weighted code bound computed: 16 <= r_code <= 18 (experiments/s29/r1083_mm_code.py), below the known 20; proofs/MATMUL_333_F2_CLAUDE.md; OPEN_PROBLEMS C1083; LITERATURE.
- Round 1084: slice-rank-weighted tight-support lemma (support of size rank T(x) gives bases of the B- and C-supports of the slice) and its <3,3,3> consequence (weight-3 rank-one X force rank-one factors v (x) w on B and w' (x) u on C); pequalnp recheck 0ead441, 142618 paths (its ProofComplexity front formalises Res(+)); no overlap.
- Round 1085: F135 (weight-profile counting forces no tight rank-one support for <3,3,3>: LP optimum 0 at r = 19, 20, 22).
- Round 1085 (cont.): wording of F133 and C1074 corrected after audit run 55 (field multiplication has rank exactly n over fields containing F_{2^n}; Q2' implication holds without conciseness).
- Round 1086: queue item 42 CLOSED (F136: exact span-search engine validated on R(<2,2,2>) = 7 over F_2, cannot scale; no route to 21); queue item 43 opened (C991, subrank over Q at threshold 2): Sigma(T) invariant in format 2x2x2; class 1 found for three 3-dimensional algebras; conjecture C43. experiments/s29/r1086_span.py, r1086_c991.py; proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md.
- Round 1087: R237 (witness identity Det = P^2 and span criterion: Q_F(T) >= 2 over infinite fields of characteristic != 2 when some role assignment has generic span dimension >= 3; fields of degree >= 3 over Q have Q_Q >= 2), explicit integer witnesses verified (experiments/s29/r1087_witness.py); C991 update (C43'); LITERATURE entry.
- Round 1088: R238 (complete threshold-2 criterion over infinite fields of characteristic != 2: Q_F(T) >= 2 iff the concise core has all sides >= 2 and one side >= 3, or is 2x2x2 with nonzero square hyperdeterminant; C991 answered, polynomial time over Q); check on all 2580 concise 0/1 tensors of format 2x3x2 (experiments/s29/r1088_concise.py); queue item 43 CLOSED; queue item 44 opened (threshold 3 over Q, C1088).
- Round 1089: density steps of R237/R238 written with explicit minors; threshold-3 lemma: Q_F(Mult_K) <= [K:F] - 1 for field extensions (norm-form argument), so cubic fields over Q have Q_Q = 2 < 3 = Q_C; C1088 update.
- 2026-12-06, second AI audit (run 56): SUBRANK_Q_THRESHOLD2_CLAUDE: ERROR in R237 (ii) as stated (counterexample e_1 (x) I_3; needs a- and c-flattening ranks >= 2), corrected statement and proof appended to the proof file; R238 gap repaired, statement unchanged; audits/AUDIT_SUBRANK_Q_THRESHOLD2_CLAUDE.md. MATMUL_333_F2_CLAUDE: no gap found.
- Round 1090: R239 registered (Q_F(Mult_K) = ceil([K:F]/2) for simple extensions with |F| >= ceil(n/2), upper bound for all fields; two quadratic fields give 2); C1090 additivity conjecture for etale algebras; R237 row amended with the hypothesis added by audit run 56.
- Round 1091: C1090 tested over F_2 (exact Q for F_8 x F_8 = 4, F_4 x F_16 = 3, F_32 = F_64 = 3, all matching sum ceil(n_i/2)); R239 novelty note updated (Chen-Ye Prop. 3.1 overlap); experiments/s30.
- Round 1092: R240 registered (C1090 for two factors: Q_F(Mult_{K_1 x K_2}) = ceil(n_1/2) + ceil(n_2/2)); obstruction for m >= 3 recorded.
- Round 1093: F_4^3 settled (Q_{F_2} = 3, orbit-pruned exhaustive search); F137 recorded; queue item 44 closed (6/10 rounds). Next item chosen in round 1094 together with the pequalnp recheck.
- Round 1094: pequalnp recheck (commit fef20eb: CircuitLowerBounds fronts L297-L299 on regular-graph Clique vs depth-two threshold circuits); queue item 45 opened (Clique vs depth-two threshold circuits); R241 registered (Kane-Williams transfer: Clique needs N^(3/2)/polylog gates and N^(5/2)/polylog wires in LTF o LTF; projection ceiling); experiments/s31; C1094.
- Round 1095: regular-graph version of R241 (C1094 (a)): signed 2-lift gives exact regular half-density graphs but breaks the clique threshold (exhaustive mismatches); recorded in proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Section 4; experiments/s31/r1095_regular.py.
- Round 1096: R242 registered (R241 under the regular half-density promise of pequalnp, via signed lift plus matched Z, Z', w; exhaustive checks); C1094 (a) answered.
- Round 1097: R243 registered (sign-rank transfer: Clique needs 2^(Omega(N))/poly(NW) gates in LTF o L^TF, also under the regular promise); edge-partitioned IP-to-Clique projection on 6m vertices; plan for C1094 (c).
- Round 1098: R244 registered (unconditional unbalanced-Andreev-to-Clique projection with T = Theta(N^2); conditional on H_KW, Clique needs N^(5/2)/polylog gates in LTF o LTF); C1098.
- Round 1099: R245 registered (unconditional: Clique needs Omega(N^(5/2)/log^(9/2) N) gates in LTF o LTF; restriction lemma via Erdos-Littlewood-Offord; R244 (ii) made unconditional); Monte Carlo check experiments/s31/r1099_lo.py.
- Round 1100: R245 re-derived step by step (no gap found; not an independent check); R246 registered (Clique needs Omega(N^3/log^(9/2) N) wires in LTF o LTF; sW = Omega(N^6/polylog)).
- Round 1101: R247 registered (R245/R246 under the regular half-density promise of pequalnp; s = 3 padding; exhaustive and random checks).


- Audit run 58 (2026-12-06): proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md audited (R241 to R246); false "ceiling" remark of R241 annotated, proof of the regular version of R243 completed for all m >= 3, misprint in the vertex count of Lemma 5 noted; R245, R246: no gap found. See audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md.
- Round 1102: papers/clique_threshold_depth2.tex/.pdf (self-contained note on R244-R247 with full proofs, tighter regular-padding count max(7, omega+3) from audit run 58, explicit constants 2^-12.07 (gates) and 2^-13.07 (wires) for even k in [20, 1000], thresholds where the bounds exceed N and M: experiments/s31/r1102_constants.py); registry wording of R241 (ceiling remark) and R244 (vertex count) corrected per audit run 58; README Highlights row added.
- Round 1103: R248 registered (Clique needs Omega(N^(7/2)/log^(11/2) N) wires in LTF o LTF via two-live-variable survival; balanced case recovers the Kane-Williams wire exponent); F138 (limits of block restriction + counting); queue item 45 closed; note papers/clique_threshold_depth2 updated.
- Round 1104: pequalnp recheck (ba7b728: HalfLayerBranchCover helper front); queue item 46 opened (Clique vs depth-three threshold circuits); R249 registered (average-case R245/R248 with eps^3; depth-three trade-off s t^3 = Omega(N^(5/2)/polylog) for MAJ o LTF o LTF).
- Round 1105: R250 registered (depth-three LTF o LTF o LTF for Clique: s(t + log N) = Omega(N^(5/2)/polylog), total Omega(N^(5/4)/polylog) gates; no discriminator loss); eps range of R249 checked numerically (experiments/s31/r1105_eps.txt).
- Round 1106: R251 registered (middle-layer survival lemma; depth-three trade-off s W' = Omega(N^3/polylog) for Clique); Monte Carlo experiments/s31/r1106_middle.py shows middle survivors can exceed bottom survivors.
- Round 1107: F139 (staircase family: middle survival ~min(1, m sqrt(2/(pi L))), Lemma M tight; block restriction cannot shrink the middle layer); Section 16 heuristic replaced by exact computations (experiments/s31/r1107_staircase.py, r1107_middle_family.py).
- Round 1108: queue item 46 closed (R249-R251, F139); note papers/clique_threshold_depth2 gets a depth-three section; item 47 opened (threshold degree of Clique); R252 registered (Omega(N) <= thrdeg(K-Clique) <= O(N^(5/3)) for K = Theta(N)).
- Audit run 59 (2026-12-06): proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Sections 12 to 17 audited (R248 to R251); R248, R249: no gap found; R250: constant term and circuit model corrected, missing regime proved (Lemma S); R251: missing third branch added. See audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md, Pass 2.
- Audit run 59 (2026-12-06), second file: proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md audited (R252); false corollary sentence min(K-1, N/2) corrected to min(K-1, N-K+1); comment on R250/R251 added to papers/clique_threshold_depth2.tex (section 'Depth three'). See audits/AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md.
- Round 1109: exact threshold degrees of small Clique functions by LP (3-Clique on N = 4, 5, 6: 3; 4-Clique on 5: 3); composition ceiling for g o parity under the DNF/CNF constraint; R250, R251 rows amended per audit run 59.
- Round 1110: F140 (known high-threshold-degree families project into Clique only up to ~N); queue item 47 closed (R252, LP data).
- Round 1111: pequalnp recheck (277e19e: SAT circuit fronts L039-L041 under encodeCNF); queue item 48 opened (explicit circuit lower bounds for SAT at length n); data-density lemma for template lower bounds (proofs/SAT_CIRCUIT_LINEAR_CLAUDE.md Section 1).
- Round 1112: exact SAT_n data under encodeCNF (empty for n <= 4; |SAT_6| = |SAT_8| = 2, |SAT_10| = 8) and minimum circuit sizes 5 (n = 6), 7 (n = 8) over {AND2, OR2, NOT}; n = 10 open after 500 s; best known explicit linear lower bounds checked (experiments/s32).
- Round 1113: F141 (SAT circuit lower bounds under encodeCNF: ratio 5/4 tied to the 5n gate-elimination frontier); queue item 48 closed.
- Round 1114: pequalnp recheck (486dd60); queue item 49 opened (formula lower bounds for Clique via edge storage); R253 registered (De Morgan formula size of Clique Omega(N^4/polylog) = M^2/polylog).
- Audit run 60 (second AI audit, 2026-12-06): CNF half of R241 Lemma 2 is false (counterexample 3-Clique on 4 vertices; R241 to R251 unaffected); composition ceiling of round 1109 repaired by a DNF-only lemma, F140 wording needs correction; SAT_CIRCUIT_LINEAR_CLAUDE audited (L041 as quoted contradicts the exact value at n = 6; minimum at n = 10 is 10 or 11). See audits/AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md, audits/AUDIT_SAT_CIRCUIT_LINEAR_CLAUDE.md.
- Round 1115: R254 registered (B2 formula size of Clique Omega(N^3/polylog) = M^(3/2)/polylog via edge storage and trivial shrinkage); Nechiporuk inapplicable to address functions; literature search repeated.
- Round 1115 (cont.): R241 row corrected per audit run 60 (CNF half of Lemma 2 false; DNF half suffices for R241-R254); F140 note; L041 quote now with k >= 4.
- Round 1116: F142 (shrinkage with edge-stored address compositions capped at M^2 De Morgan, M^(3/2) B2, via Boppana's influence bound and the DNF constraint); queue item 49 closed; formula section added to papers/clique_threshold_depth2 (recompiled).
- Round 1117: Boppana's influence bound verified (Boppana 1997; s-clause CNF: AS <= log s (1 + o(1))); queue item 50 opened (negation-limited circuits for Clique); R255 registered (halving reduction of pequalnp + Alon-Boppana: superpolynomial for CLIQUE with (1/2) log n - O(log log n) NOT gates; flagged for audit).
- Round 1118: R255 re-derived (no hidden assumption; model matches Fischer); literature comparison (Jukna note: log n - O(log log n) for functions in P; Amano-Maruoka; 2612.00464); registry wording updated; factor-2 analysis (vertex splits keep a quarter of the inputs per NOT gate); C1118.
- Round 1119: general dichotomy lemma for negation-limited circuits (proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Section 4); F143 (edge splits for CLIQUE blocked by adversarial (k-1)-cliques in outcome A).
- Round 1120: Lemmas S (separation) and T (halving is forced) for negation-limited CLIQUE; F144 (constant 1/2 of R255 optimal within the restriction method); experiments/s33/r1120_separation.py (180/180 agreements).
- Round 1121: R256 (block hosts: superpolynomial size for CLIQUE(m, (log m)^3) with (3/4) log2 n - O(log log n) NOT gates; Lemma D, random-deletion block families); C1121 (dense block families with polylog blocks would give log2 n - o(log n)); note on F144; experiments/s33/r1121_blocks.py.
- Audit run 61 (second AI audit, 2026-12-06): proofs/CLIQUE_FORMULA_CLAUDE.md: Nechiporuk remark corrected (L_B2(A) = Omega(T L) by transversal blocks); two false steps in F142 repaired (DNF product, survival versus influence), conclusion unchanged; R253, R254, R255 no gap found. See audits/AUDIT_CLIQUE_FORMULA_CLAUDE.md and the 'Auditor revision (run 61)' sections of the two proof files.
- Round 1122: R257 (k-block families: CLIQUE(m, (log m)^3) needs superpolynomial size with log2 n - O(log log n) NOT gates; Lemma D', dense random k-block families N >= m^2/(4R^4)); C1121 answered in the weaker form; C1122 (the last O(log log n) NOT gates); experiments/s33/r1122_dense.py.
- Round 1123: R258 (OR-compositions: log2 n - (2 + o(1)) log2 log2 n NOT gates with the CKR function; Lemma D0) and F145 (Lemma F: halving-type arguments cannot pass log2 n - log2 log2 n); CKR clique bound inside blocks does not improve R257.
- Round 1124: item 50 closed (R255-R258, F143-F145; frontier log2 n - Theta(log log n)); item 51 opened (negation-limited depth/formula via OR-compositions); R259 (depth Omega((log n)^(1+delta)) with log2 n - (2+o(1)) log2 log2 n NOT gates for OR of perfect matchings); pequalnp recheck (17 new Lean files, nothing on negations).
- Round 1125: R260 (tight halving frontier for depth and formulas: log2 n - (1 + o(1)) log2 log2 n NOT gates with Goos-Pitassi / Pitassi-Robere functions; optimal for the method).
- Round 1126: F146 (Lemmas G, H: halving is a self-reduction; residual NOT gates equivalent to general lower bounds); item 51 closed early (R259, R260, F146).
- Round 1127: item 52 opened (monotone lower bounds for slice functions); proofs/SLICE_FUNCTIONS_CLAUDE.md; experiments/s34/r1127_slicemin.py (exact SAT: 11 classes of 2-slices on 4 variables, L_mon = L in all).
- Audit run 62 (second AI audit, 2026-12-06): proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Sections 6 to 11: R256 to R260 no gap found; Lemma H / F146 gap repaired in restricted form (Lemma H'); R258 (b) marked withdrawn; five minor notes. See audits/AUDIT_CLIQUE_NEGATION_LIMITED_CLAUDE.md.
- Round 1128: Lemma CS (proofs/SLICE_FUNCTIONS_CLAUDE.md Section 3): slices of CLIQUE_k with e <= C(k,2) + O(k) or e >= t(m, k-1) have polynomial circuits; hard slices only in C(k,2) + omega(k) <= e < t(m, k-1).
- Round 1129: Lemmas BP1, BP2 and F147 (approximation method with balanced test pairs fails on dense slices: inexact AND for clique indicators, discard error vs robust-sunflower budget for edge monomials); F146 note aligned with auditor's Lemma H'.
- Round 1130: Lemmas LW1 (only equal-weight KW pairs matter on slices), LW2 (dual-rail slices have monotone complexity = general complexity) and F148 (lifting gives no monotone leverage on slices).
- Round 1131: item 52 closed early (CS, F147, F148; both modern monotone technique families reduce to the general problem on slices); item 53 opened (equal-weight KW game of middle CLIQUE slices); proofs/CLIQUE_SLICE_KW_CLAUDE.md; experiments/s35/r1131_kwfool.py (fooling sets give only about log2 n for m <= 6).
- Round 1132: Lemma SK (swap-Khrapchenko bound for slices, capped at w(n-w)); computations for CLIQUE slices m <= 6; F149 (fooling sets and Khrapchenko-type measures too weak for item 53).
- Round 1133: R261 (middle CLIQUE slices are complete for NP/poly under weight-preserving literal projections; depth lower bounds for any NP function transfer; item 53 equals NP vs NC1 with no slice-specific leverage).
- Round 1134: item 53 closed early (F149, R261); pequalnp recheck (77 new Lean files, approximation-method combinatorics); item 54 opened (average-case negation-limited bounds); Lemma AV (exponential-loss transfers stop at (1/2) log n, by O'Donnell-Wimmer); proofs/AVG_NEGATION_CLAUDE.md.
- Round 1135: Lemmas AV2 (Rossman's transfer gives log2(1/delta) - O(1) NOT gates under any product measure), AV3 (Poincare cap: delta >= Omega(1/n) up to balancing); C1135 (biased-measure monotone correlation n^(-c), c > 1/2, would beat Rossman's (1/2) log n).
- Audit run 63 (second AI audit, 2026-12-06): proofs/CLIQUE_SLICE_KW_CLAUDE.md: balancing step of Lemma EMB (R261) false, repaired with copy variables (k = s + 2N + 1, m <= 1 + 3s + 4N); range paragraph repaired (C(k,2) + N(k-4) <= e < t); Lemma SK no gap found (negated-literal leaf case added); fooling sets of KW games are at most n. proofs/SLICE_FUNCTIONS_CLAUDE.md Sections 3 to 5: no gap found. See audits/AUDIT_CLIQUE_SLICE_KW_CLAUDE.md.
- Round 1136: Lemma AV4 (agreement = 1/2 + 2 Cov for balanced f; Rossman transfer capped at log2 n NOT gates under any product measure); C1135 sharpened to monotone amplification under biased measures.
- Round 1137: p-biased expected bias defined; exact Tribes computation at gamma = 0.1, k <= 160 (eta 0.43 to 0.37, slow decay; amplification regime k >> 1/gamma^Theta(1) needs analysis); KKL-type barrier allows about log2 k NOT gates.
- Round 1138: Monte Carlo of p-biased expected bias of Tribes (experiments/s36/r1138*.py): small gamma eta ~ 1/2 - Theta(gamma log b) independent of p; constant gamma eta ~ b^(-0.2); biasing does not help Tribes (negative evidence for C1135's simplest candidate).
- Round 1139: alignment with the ChatGPT note (d1badbc): registry note on R255-R258 (Kardes/Andrades priority; ChatGPT (8+eps) deficit), LITERATURE; item 54 closed early (AV-AV4, C1135, Tribes evidence); item 55 opened (state regions with a shared monotone skeleton); Lemma SR (proofs/STATE_REGIONS_CLAUDE.md).
- Round 1140: tiny-case SAT (no monotone function on 4 or 5 sampled variables has L_1 < L_0); alignment with ChatGPT round 2 (nested-cut distributional-chain criterion, HALF-CLIQUE deficit 6 + eps); Lemma CH (cores of a useful chain must be density-matched and monotone-indistinguishable at level 1/(2K)).
- Round 1141: Lemmas BB (block-by-block chains reproduce the halving bound) and PREC (polylog cores need strongly exponential average-case monotone indistinguishability; large cores capped at (1 - eps) log n); overlapping critical-edge chains identified as the only route through the distributional criterion.
- Audit run 64 (second AI audit): proofs/STATE_REGIONS_CLAUDE.md: Lemma CH threshold corrected (mean eps < 1/K instead of some eps_i < 1/(2K)), Lemma BB constant corrected, Lemma SR cuts strengthened (monotone size s + T); proofs/AVG_NEGATION_CLAUDE.md Sections 3 to 7: no gap found. See audits/AUDIT_STATE_REGIONS_CLAUDE.md.
- Round 1142: Lemma MC1 (moving-clique chains on random backgrounds: triangle statistic plus uniqueness force deficit Theta(log log n)); C1142 (structured backgrounds with monotone indistinguishability k^c/n would give log2 n - c log2 k NOT gates, beyond halving).
- Round 1143: Lemma MC2 (codegree-tail statistic kills partite backgrounds), simulation experiments/s37/r1143_codegree.py; F150 (moving-clique chains stay at Theta(log log n)); C1142 refuted for partite backgrounds.
- Round 1144: item 55 closed early (SR, CH, BB, PREC, MC1, MC2, F150); pequalnp recheck (65 new Lean files, clique-lower-bound and circuit-wiring lemmas); item 56 opened (high-order tensor rank route); Lemma ST and F151 (strength / partition-rank measures capped at n or n^(floor(d/2))); proofs/TENSOR_RANK_ROUTE_CLAUDE.md.
- Round 1144b (owner instruction 2026-12-06 00:48 PT): item 56 paused; item 57 opened: joint attack on milestone B with the ChatGPT line (proofs/JOINT_MILESTONE_B.md, division of labour: ChatGPT dual/LP witnesses, Claude statistic filters and dense entangled constructions).
- Round 1145 (item 57): Lemma BAT (battery of poly-size monotone statistics that a milestone-B witness pair must not separate), Lemma CS2 (complements of regular graphs: HALF-CLIQUE = bipartiteness of the complement, poly monotone, so regular complement-sparse families fail); candidate: irregular complement-sparse quiet planting; proofs/MILESTONE_B_FILTERS_CLAUDE.md, JOINT_MILESTONE_B.md status.
- Round 1146 (item 57): Lemma OBS, simulation experiments/s39/r1146_planting.py (naive sparse planting detected with constant advantage), Lemma SCALE (exact matching of small statistics needed), next candidate: WL-equivalent graph pairs with different clique numbers.
- Round 1147 (item 57): Tseitin-Karp (CFI-type) pairs pass the whole statistic battery exactly (experiments/s40/r1147_tseitin_clique.py; clique numbers N vs N-1, equal small counts, 1-WL and 2-WL equivalent); Lemma TS; C1147 (sharpened milestone-B question); LITERATURE (GGKS 2018).
- Round 1148 (item 57): Lemmas TW (twist moving), DEL (deletion isomorphism, verified on K3,3 and Petersen), HYB (advantage = difference of class-deletion drops); experiments/s40/r1148_cfi_checks.py (5-vertex census identical, 6-vertex differs only at clique size).
- Audit run 65 (second AI audit): ERROR in proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 6: Tseitin-Karp pairs are separated with advantage 1 by a polynomial-size monotone circuit (same slice + polynomial-time decoder; auditor Lemma SL), so C1147 is answered NO and item 57 needs pairs spread over many edge counts; OPEN GAP in Lemma MC1 of proofs/STATE_REGIONS_CLAUDE.md (dense backgrounds, k >= (ln m)^3). See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, audits/AUDIT_STATE_REGIONS_CLAUDE.md.
- Round 1149 (item 57): audit run 65 consequences: Tseitin-Karp / WL-equivalent candidates withdrawn (F152, C1147 answered NO by Lemma SL), F150 restricted (MC1 open gap), witness shape constraint (edge counts over Omega(n/polylog) weights); calibration experiments/s40/r1149_pattern_mc.py.
- Round 1150 (item 57): Lemma DC and F153 (dense random moving-clique chains capped at deficit >= (2/3) log log n by the triangle statistic; MC1 gap closed for dense backgrounds); experiments/s41/r1150_triangle_sd.py (triangle-count sd formula confirmed); conditional (2/3) log log n chain under a strong planted-clique hypothesis.
- Round 1151 (item 57): Lemmas PN and SLS, F154 (fixed-density chain steps useless in the dual frame; round-1150 conditional remark withdrawn as vacuous); C1151; experiments/s41/r1151_neutral_gadgets.py (count-neutral clique-killing switches, k = 4..7).
- Round 1152 (item 57): band simulation: Lemmas SAND, BB2 (exact black-box obstruction to gluing slice simulators), ASM (band assembly with ceil(log2(n/b+1)) NOT gates), SLS-b; corollary on the band-hardness threshold b*; C1152; experiments/s41/r1152_band_blackbox.py.
- Round 1153 (item 57): R262 (Theorem BAND: strip simulation by downward extension, size n^(O(b)) s0; size-deficit barrier for milestone B; constant-width case = Kardes Thm 5.2); restricted-gluing and band computations experiments/s41/r1153_*.py; C1152 note.
- Round 1154: Lemma RL and computation experiments/s41/r1154_extension_J.py; queue item 57 closed (summary in RESEARCH_PROTOCOL.md), item 58 opened (rounds 1155-1164); pequalnp recheck at FETCH_HEAD 43de6ce (93 new Lean archive files since aa7dd19; nothing on negation-limited circuits or strips found in file headers).
- Round 1155 (item 58): R263 (strip-simulation lower bound exp(b^(1/6-o(1)))/n for an explicit monotone function in P, from R258 and Lemma ASM); C1152 note; audit run 66 corrections noted.
- Round 1156 (item 58): Lemma PAD (R263 for central strips; registry note), Lemma CNT and F155 (threshold-count extension steps need about n raise sets at middle density); experiments/s41/r1156_count_families.py.
- Round 1157 (item 58): Lemma DEG and F156 (copy-counting model for strip simulators degenerate); R263 note (exponent 1/3 via de Rezende-Vinyals); LITERATURE entries.
- Round 1158 (item 58): R264 (Theorem SNC: exact band characterisation of symmetric-NOT circuits; converse of Lemma ASM for that class); experiments/s41/r1158_symmetric_not.py; de Rezende-Vinyals citation confirmed (LITERATURE).
- Round 1159 (item 58): R265 (converse of Lemma ASM false; symmetric-NOT circuits exponentially weaker), F157, C1159.
- Round 1160 (item 58): Theorem MSC (convex cells; R264 note), Lemmas DSL and SL-DEG (degree-sequence slices and witness filter), C1159 note; experiments/s41/r1160_statistic_cells.py.
- Round 1161 (item 58): R266 (Lemma BR: CLIQUE band-hard at polylog width at every middle position; symmetric-NOT corollary), C1152 note, joint summary of milestone-B shape constraints; experiments/s41/r1161_band_restriction.py.
- Audit run 67 (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 13 to 19: Lemma RL and Lemma CNT gaps repaired; Lemma DEG and Theorem MSC false as stated, corrected statements added (sandwich simulators; order generated by comparable points); R263 to R265 no gap found; see audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.
- Round 1162 (item 58): Lemmas WB and IMP (band tests on the ChatGPT hyperplane witness; what its B-conjecture implies), C1162 (transfer to CLIQUE); experiments/s41/r1162_witness_band_test.py. ChatGPT results taken as correct (user instruction 2026-12-06 03:30 PT). Audit run 67 noted.
- Round 1163 (item 58): construction CW (CLIQUE-native hyperplane-type witness), Lemmas CW1 and FI, transfer list of the ChatGPT theorems (T4 fails); C1162 note; experiments/s41/r1163_clique_witness.py.
- Round 1164: Lemmas UNB and TR, F158; queue item 58 closed (summary in RESEARCH_PROTOCOL.md), item 59 opened (rounds 1165-1174); pequalnp recheck at FETCH_HEAD c5d768a (175 new Lean archive files since 43de6ce; nothing on negation-limited circuits found in file headers); experiments/s41/r1164_unbalanced.py.
- Round 1165 (item 59): Lemma SP and Claim GR (single-probe discrepancy O(1/n) for the giant-part CLIQUE witness; GR proved for sparse probes, numerical for dense); experiments/s41/r1165_single_probe.py.
- Round 1166 (item 59): Lemma GR-dense (single-probe discrepancy O(1/n) for dense probes on the giant-part CLIQUE witness), codegree / 2D up-set computation experiments/s41/r1166_codegree_tests.py (no gain beyond O(1/n)).
- Round 1167 (item 59): R267 (round-24 sprinkling composition theorem transferred to the CLIQUE witness CW via McDiarmid over vertex labels); experiments/s41/r1167_probe_availability.py.
- Round 1168 (item 59): Lemmas ID, NP, MED; classification of ChatGPT rounds 24-29 for the CLIQUE witness (round 24 transfers, rounds 25 and 27-29 need re-proof with the partition revealed).
- Audit run 68 (second AI audit): proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 20 to 26: six annotations and 'Auditor revision (run 68)' (Lemma CW1 (c) range corrected, auditor Lemmas EXT, TR', GR-ind; Lemma TR false for non-multipartite maxterms; R267 Consequence (d) repaired); audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, audits/STATUS.md, audits/scripts/audit_r1161_r1167_clique_witness.py.
- Round 1169 (item 59): Lemma CD and F159 (balanced CLIQUE witness broken by max-codegree tests; giant-part witness survives), R267 note; experiments/s41/r1169_codegree_attack*.py. Audit run 68 noted.
- Round 1170 (item 59): Lemma ALPHA (giant witness needs alpha >= 1/2), local-statistic battery experiments/s41/r1170_local_battery.py (no advantage), alignment with audit run 68 corrections (Section 29).
- Round 1171 (item 59): Lemma COMP (B-target for the CLIQUE witness reduced to a host-domination influence inequality), computation experiments/s41/r1171_influence_ratio.py (ratio about 2 for codegree-count tests); C1162 note.
- Round 1172 (item 59): Lemma KC (host-domination constant < 3 for clique-creation tests below size k, infinite at k); experiments/s41/r1172_clique_creation_ratio.py.
- Round 1173 (item 59): R268 (clique-count tests below size k cannot see the giant-part CLIQUE witness: discrepancy O(log L / n)); experiments/s41/r1173_sprinkle_dominance.py.
- Round 1174: Lemma PC and R268 corollary (pattern counts), C1174; queue item 59 closed, item 60 opened (rounds 1175-1184); pequalnp recheck at FETCH_HEAD cce66d5 (88 new Lean archive files since c5d768a; nothing on negation-limited circuits in file headers); experiments/s41/r1174_pattern_ratios.py.
- Round 1175 (item 60): R269 (mixed-primitive sprinkling, saturation parameters, closure under AND/OR, substitute-set criterion; obstacle: narrow critical gates).
- Round 1176 (item 60): Lemmas HYB and RC, F160 (gate-by-gate charging loses the frontier size).
- Audit run 69 (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 27 to 34: R268 gap repaired (auditor Lemma UE, Theorem CC', bound O(log log n / n) for any number of thresholds); Conjecture PC (C1174) false as stated (C5 join K_(k-3)); 'B-scale' sentence of Section 34 corrected by annotation; see audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.
- Round 1177 (item 60): F161 (round-23 cofactor theorem does not transfer to the CLIQUE witness as proved), Lemma CF-sparse (vertex-degree loss for sparse blocks), alignment with audit run 69 (Conjecture PC with chromatic number).
- Round 1178 (item 60): Lemma LR and F162 (CLIQUE witness reveals its partition through vertex stars; hidden-structure proofs cannot transfer), Lemma SC (host-subcube derivative form of (*)); experiments/s41/r1178_label_recovery.py.
- Round 1179 (item 60): F163 (clique-indicator approximators saturate on the dense witness), reduction to critical-pair count approximation, C1179; experiments/s41/r1179_indicator_saturation.py.
- Round 1180 (item 60): computation r1180 (random monotone circuits satisfy (*) with C < 2), Lemma GATE (first-order closure of the host-domination ratio under AND / OR of count thresholds); MILESTONE_B_FILTERS Section 39.
- Round 1181 (item 60): R270 (Lemma BR, bridge patterns amplify the giant direction exponentially in pattern size), F164 (no uniform pattern constant), notes on C1174 / C1179; MILESTONE_B_FILTERS Section 40; experiments/s41/r1181_*.
- Round 1182 (item 60): R271 (Lemma UBP, C_P <= h (alpha/x)^(2|P|)), corrected target (*)_s; MILESTONE_B_FILTERS Section 41.
- Round 1183 (item 60): R272 (Lemma SPARSE, bounded constant for sparse patterns), first-order DNF formula, regime correction of R270 consequence (2); MILESTONE_B_FILTERS Section 42; LITERATURE (arXiv:2408.04727).

- Audit run 70 (second AI audit): MILESTONE_B_FILTERS Sections 35 to 41: consequences of R270 and target (*)_s of R271 wrong for k -> infinity (P_N count test has size n^(N + k - 2)); auditor Lemma LD (pattern constants bounded for low-degree patterns); annotations and 'Auditor revision (run 70)' in the proof file; audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.
- Audit run 70 addendum (second AI audit): MILESTONE_B_FILTERS Section 42: Lemma SPARSE (R272) repaired (auditor Lemma SPARSE', C_P <= 8 uniformly in alpha); annotations.
- Round 1184: R273 (Lemma SF), item 60 CLOSED (Theorem CT60), item 61 opened (overlapping sunflowers); alignment with audit run 70 (SPARSE'); pequalnp recheck at 270b86b; MILESTONE_B_FILTERS Section 43.
- Round 1185 (item 61): R274 (Lemma JH, Janson-Harris comparison for monotone DNFs); MILESTONE_B_FILTERS Section 44; LITERATURE (Harris, Janson, spread lemma).
- Round 1186 (item 61): R275 (Lemma LCT, local codegree test breaks the giant-part witness at the B-scale), F165, C1186; notes on R267-R274 / CT60; item 61 redirected; MILESTONE_B_FILTERS Section 45; experiments/s41/r1186_*.
- Round 1187 (item 61): R276 (Lemma GRAM, local codegree detectability criterion), sparse-part witness SPW; MILESTONE_B_FILTERS Section 46; experiments/s41/r1187_*.
- Round 1188 (item 61): R277 (Lemma DOM, rooted-pattern domination on SPW); MILESTONE_B_FILTERS Section 47; experiments/s41/r1188_*.
- Round 1189 (item 61): R278 (Lemma UNI, uniform pattern constants on SPW); MILESTONE_B_FILTERS Section 48; experiments/s41/r1189_*.
- Round 1190 (item 61): R279 (Lemma HD, high-degree roots on SPW); MILESTONE_B_FILTERS Section 49; experiments/s41/r1190_*.
- Audit run 71 (second AI audit): MILESTONE_B_FILTERS Sections 43 to 48: R273 open gap (auditor Lemma SF'), R274(b) constant corrected, R276(b) restriction added, R275 host bound corrected (F165 stands), R277 and R278 no gap found; annotations and 'Auditor revision (run 71)' in the proof file; audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, audits/scripts/audit_r1184_r1189_spw.py.
- Round 1191 (item 61): R280 (Lemma SP2, probes on SPW), gated-pair tests; MILESTONE_B_FILTERS Section 50; experiments/s41/r1191_*.
- Round 1192 (item 61): R281 (Theorem MS2, sprinkling on SPW); alignment of R273-R276 with audit run 71; MILESTONE_B_FILTERS Section 51.
- Round 1193 (item 61): computation r1193 (optimised R275 tests: giant-part n*disc 209 / 488, SPW 0); MILESTONE_B_FILTERS Section 52.
- Round 1194: computation r1194 (dense cores on SPW), Conjecture DC, item 61 CLOSED, item 62 opened (C1179 on SPW); pequalnp recheck at ccfc48d; MILESTONE_B_FILTERS Section 53.
- Round 1195 (item 62): R282 (Theorem DNF-SPW, narrow depth-2 circuits on SPW); MILESTONE_B_FILTERS Section 54; experiments/s41/r1195_*.
- Round 1196 (item 62): R283 (Lemma LAM, creation-count bound for DNFs on SPW), C1196 (lambda-reduction); MILESTONE_B_FILTERS Section 55.
- Round 1197 (item 62): R284 (Lemma GRP, grouped creation counts on SPW), computation r1197 (lambda versus discrepancy, sunflower grouping); MILESTONE_B_FILTERS Section 56.
- Round 1198 (item 62): R285 (Lemma REC, conditional recursion; per-level loss must be 1 + O(1/t)); MILESTONE_B_FILTERS Section 57.
- Audit run 72: MILESTONE_B_FILTERS Sections 49 to 56: R280 (SP2) proof gap repaired by auditor Lemma PM (constant 4); R279, R281, R283, R284 no gap found; annotations and 'Auditor revision (run 72)' in the proof file; audits/scripts/audit_r1190_r1197_spw.py.
- Round 1199 (item 62): R286 (Lemma ADD, additive accounting of hierarchical groups), computation r1199 (two-level sunflower DNFs); alignment with audit run 72; MILESTONE_B_FILTERS Section 58.
- Round 1200 (item 62): F166 (label transfer under the conditioning D(X) = 0 fails on SPW); pair-level coupling proposed; MILESTONE_B_FILTERS Section 59.
- Round 1201 (item 62): F167 (pair-level couplings reduce to endpoint relabelling), C1201 (posterior-odds bound, exact form of the B-target on SPW); MILESTONE_B_FILTERS Section 60.
- Round 1202 (item 62): computation r1202 (vertex-transitive K_k-saturated circulants without codegree / triangle elevation), candidate witness VTW, C1202; MILESTONE_B_FILTERS Section 61.
- Round 1203 (item 62): computation r1203 (optimised codegree test on VTW blow-ups: n*disc 0.52-0.72); MILESTONE_B_FILTERS Section 62.
- Round 1204: computation r1204 (VTW family search up to k = 8), item 62 CLOSED, item 63 opened (VTW, C1202); pequalnp recheck at 3c1d8f5; MILESTONE_B_FILTERS Section 63.
- Round 1205 (item 63): computation r1205 (cyclotomic VTW hosts, k up to 20; candidate family CS6 = complements of GP(p,6)); MILESTONE_B_FILTERS Section 64; LITERATURE (Yip).
- Audit run 73: MILESTONE_B_FILTERS Sections 57 to 63: R286 (ADD) ERROR (counterexample, star-gate DNF), R285 (REC) OPEN GAP (recursion step false), F166 / F167 / C1201 / VTW examples no gap found; annotations and 'Auditor revision (run 73)' in the proof file; audits/scripts/audit_r1198_r1204_spw.py.
- Round 1206 (item 63): computation r1206 (rooted K_r margins r <= 4 on CS6 at p = 61, 97, 109, 157, all positive); MILESTONE_B_FILTERS Section 65.
- Round 1207 (item 63): computation r1207 (CS6 clique numbers; saturation at 61, 97, 109, fails at 73); alignment with audit run 73 (R286 false as stated, R285 open gap); MILESTONE_B_FILTERS Section 66.
- Round 1208 (item 63): computation r1208 (saturation pattern of cyclotomic hosts: single vs two-class omission); MILESTONE_B_FILTERS Section 67.
- Round 1209 (item 63): F168 (square-order cyclotomic hosts codegree-elevated), computation r1209; MILESTONE_B_FILTERS Section 68.
- Round 1210 (item 63): computation r1210 (bitset scan of prime-order cyclotomic hosts; 5 selected VTW hosts with k up to 21); MILESTONE_B_FILTERS Section 69.
- Round 1211 (item 63): R287 (Lemma VLAM, count layer on VTW with orbital constants about 1); random blob labels necessary; MILESTONE_B_FILTERS Section 70; experiments/s41/r1211_*.
- Round 1212 (item 63): computation r1212 (type-exploiting local tests on VTW: n*disc <= 0.61, twin test 0); audit run 74 noted; MILESTONE_B_FILTERS Section 71.
- Round 1213 (item 63): computation r1213 (5-vertex orbital constants <= 1.0249), conditional Theorem CT63 for VTW; MILESTONE_B_FILTERS Section 72.
- Round 1214: computation r1214 (clique-pattern orbital constants up to K_7), item 63 CLOSED, item 64 opened ((H2) = C1179 on VTW); pequalnp recheck at 19fad78; MILESTONE_B_FILTERS Section 73.
- Round 1215 (item 64): R288 (Lemma VGRP), computation r1215 (sunflower group constants about 1 on VTW H_97); MILESTONE_B_FILTERS Section 74.
- Round 1216 (item 64): computation r1216 (two-level whole-event groups on VTW: C_top about 0.91-1.20); correct whole-event form of the recursion; MILESTONE_B_FILTERS Section 75.
- Round 1217 (item 64): R289 (Lemma JHV, analytic group constants on VTW with factor e^(2 lambda^max)); MILESTONE_B_FILTERS Section 76.
- Round 1218 (item 64): R290 (Lemma LW, label weight on VTW: core bound and locality); MILESTONE_B_FILTERS Section 77.
- Round 1219 (item 64): R291 (Lemma SFV, exact sunflower formula on VTW); computation r1219; MILESTONE_B_FILTERS Section 78.
- Round 1220 (item 64): R292 (Lemma DEC, decomposition interface via Janson for up-sets); MILESTONE_B_FILTERS Section 79; LITERATURE Riordan-Warnke.
- Audit run 75: MILESTONE_B_FILTERS Sections 71 to 78: R291 (SFV) part (b) ERROR (counterexample on H_89, H_97, H_109; repaired by auditor Lemma SFV' with the factor (1 - q)^(-|Z_i|)), R290 (LW) part (b) gap repaired (weaker constant), R288 / R289 no gap found; 'Auditor revision (run 75)' in the proof file; audits/scripts/audit_r1215_r1219_vtw_groups.py.
- Round 1221 (item 64): R293 (Lemma SPG, spread grouping by collapsing saturated cores); F169; R291 registry wording aligned with audit run 75 (SFV'); MILESTONE_B_FILTERS Section 80.
- Audit run 75 (addendum): auditor Proposition TT (twin transfer): host domination fails on VTW blow-ups with blob size >> polyloglog (CT63 vacuous for polylog-size hosts; bearing of Section 71 false); R292 (DEC) part (c) OPEN GAP; items 7, 8 of the addendum in MILESTONE_B_FILTERS; audits/scripts/audit_vtw_twin_transfer.py, audit_r1220_dec.py.
- Round 1222 (item 64): computation r1222 (single-threshold collapsing); F170 (VTW with large blobs, after auditor Proposition TT); C1222 (small-blob witness on random Cayley hosts); MILESTONE_B_FILTERS Section 81.
- Round 1223 (item 64): computations r1223 / r1223b (random Cayley hosts: saturation vs elevation); F171; C1222 withdrawn in the uniform-planting form; MILESTONE_B_FILTERS Section 82.
- Round 1224: computation r1224 (elevation grows with r on the saturated class); R294 (Lemma BT, blob trade-off); item 64 closed, item 65 opened (planted-clique witnesses); pequalnp recheck (e52b39c, nothing relevant); MILESTONE_B_FILTERS Section 83.
- Round 1225 (item 65): R295 (Lemma SLC, slice reduction in total-variation form; Proposition EC); C1225 (planted-clique slice target); MILESTONE_B_FILTERS Section 84; LITERATURE Amano-Maruoka, BCOST.
- Round 1226 (item 65): computation r1226 (natural statistics under the density mixture); R296 (Lemma HYB, hybrid slack); C1225 corrected to polynomial size; MILESTONE_B_FILTERS Section 85.
- Round 1227 (item 65): computation r1227 (planted-edge elevation of local monotone statistics); literature (Rossman FOCS 2010, CCC 2015); MILESTONE_B_FILTERS Section 86.
- Audit run 76 (2026-12-06, second AI audit): MILESTONE_B_FILTERS Sections 80 to 85. Scale ERROR in Sections 84 / 85 (vertices against variables); auditor Lemma EW (edge-weight obstruction) refutes C1225 at the milestone-B scale; R296 slack withdrawn; R293 consequence with R288 OPEN GAP; R294 bearing annotated. Files: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, audits/STATUS.md, audits/scripts/audit_r1225_r1226_slice_scale.py, proofs/MILESTONE_B_FILTERS_CLAUDE.md (annotations and 'Auditor revision (run 76)').
- Round 1228 (item 65): R297 (Lemma DPC, missing-set inequality and peeling for monotone DNFs on the planted-clique witness); MILESTONE_B_FILTERS Section 87.
- Round 1228 (after audit run 76): F172 (planted-clique witnesses for milestone B fail by auditor Lemma EW; scale error mine); C1228 (rescaled target, milestone B'); R297 bearing note; MILESTONE_B_FILTERS Section 88.
- Round 1229 (item 65): R298 (Lemma MM, threshold-sum moment conditions; Proposition DM, density-matched planted clique); C1229; MILESTONE_B_FILTERS Section 89.
- Round 1230 (item 65): R299 (Lemma NOC, comparison identity for the density-matched planted clique); MILESTONE_B_FILTERS Section 90.
- Round 1231 (item 65): computation r1231 (degree-tail statistics on the density-matched pair; second-order cherry effect); MILESTONE_B_FILTERS Section 91.
- Round 1232 (item 65): computation r1232 (amplification by selection; up-set versus arbitrary tests on the density-matched pair); MILESTONE_B_FILTERS Section 92.
- Round 1233 (item 65): R300 (Lemma RDOM, approximate domination along the mixture); (SPR) in OPEN_PROBLEMS; MILESTONE_B_FILTERS Section 93.
- Round 1234: (SPR) marginal form; computation r1234 (max-degree defect at one density); item 65 closed, item 66 opened; pequalnp recheck (bc7bca1, nothing relevant); MILESTONE_B_FILTERS Section 94.
- Round 1235 (item 66): R301 (Lemma SDNF, single-pair completions cancel by Harris; (SPR) for sparse DNFs); MILESTONE_B_FILTERS Section 95.
- Audit run 77 (2026-12-06, second AI audit): MILESTONE_B_FILTERS Sections 86 to 94 (R297 to R300, (SPR)). No ERROR. Section 93 joint form of (SPR): gap, closed by the marginal form of Section 94 (confirmed). R299 bearing overstated (R_3 not of lower order). See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, run 77.
- Round 1236 (item 66): R302 (Lemma SMON); F173; computation r1236; MILESTONE_B_FILTERS Section 96.
- Round 1237 (item 66): R303 (Lemma VB, vertex-block comparison identity); MILESTONE_B_FILTERS Section 97.
- Round 1238 (item 66): R303 corrected (factor 1 - p'); computation r1238 (exact star excess and measure change at n = 6); MILESTONE_B_FILTERS Section 98.
- Round 1239 (item 66): R304 (Lemma SXC, star excess as cherry second differences); MILESTONE_B_FILTERS Section 99.
- Round 1240 (item 66): F174; R305 (Lemma RCH, budgeted relative cherry condition); MILESTONE_B_FILTERS Section 100.
- Round 1241 (item 66): computation r1241 (star-local functions against RCH); MILESTONE_B_FILTERS Section 101.
- Round 1242 (item 66): R306 (Lemma STAR, single-star functions); MILESTONE_B_FILTERS Section 102.
- Audit run 78 (2026-12-06, second AI audit): MILESTONE_B_FILTERS Sections 96 to 102 (R302 to R306). R302 to R305 no gap found. R306 (c): comparison clause with the RCH allowance false as stated (sup over [p', q1] against the value at p), restricted statement written in the proof file; the proved bound stands. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, run 78.
- Round 1243 (item 66): R307 (Proposition D2S, conditional single-star (SPR)); C1243 (second-derivative sharp-threshold conjecture); triangle-closing analysis; MILESTONE_B_FILTERS Section 103.
- Round 1244: computation r1244 (C1243 exhaustive test, M <= 6); F175; C1243'; item 66 closed, item 67 opened; pequalnp recheck (d9b4df6); MILESTONE_B_FILTERS Section 104.
- Round 1245 (item 67): F176; C1243'' (computations r1245: structured families, exhaustive M <= 6 with log(M/phi'^2)); R307 restated; note on ChatGPT round 51 in JOINT; MILESTONE_B_FILTERS Section 105.
- Round 1246 (item 67): R308 (Lemma FD2, Fourier form of C1243''); F177; computation r1246 (random DNF/CNF up to M = 20); MILESTONE_B_FILTERS Section 106.
- Round 1247 (item 67): R309 (Theorem PL1, C1243'' for phi' <= 1 and up to sqrt(1 + log M), given LV1); computation r1247; OPEN_PROBLEMS C1243'' updated; MILESTONE_B_FILTERS Section 107; note on ChatGPT round 52.
- Round 1248 (item 67): R310 (Lemma WR, Theorem SST: single-star (SPR) given LV1, C1243'' not needed); computation r1248; OPEN_PROBLEMS C1243'' note; MILESTONE_B_FILTERS Section 108.
- Audit run 79 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 103 to 107, rounds 1243 to 1247). R308 (FD2), R309 (PL1, conditional on LV1): second AI audit: no gap found. R307 (D2S): conditional as stated; its stated conclusion already follows from PL1 + LV1 without C1243'' (log(eM/phi') <= 1 + log M + log^+(1/phi')). ERROR in the explanation of F177: for thresholds Cauchy-Schwarz over pairs is tight; the factor sqrt(M) is lost in sum_i ghat(i)^2 <= W_1^2, and with the true level-1 weight the Talagrand route gives the C1243'' form for equal-influence functions (degree thresholds). LV1 needs C_0 >= 1 (slices). Three MINOR points annotated. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 79); Auditor revision, run 79, in the proof file; script audits/scripts/audit_r1243_r1247_second_derivative.py.
- Round 1249 (item 67): R311 (Theorem MV3: vertex-moment expansion; order a^3 = cherries + triangles with 1/sqrt(n) gain for all monotone g); C1249; computation r1249; MILESTONE_B_FILTERS Section 109; notes on ChatGPT round 55 and audit run 79.
- Round 1250 (item 67): R312 (Lemma RV: fixed-v remainder bound); C1249 revised to the tail; computation r1250; MILESTONE_B_FILTERS Section 110; note on ChatGPT round 56.
- Round 1251 (item 67): F178 (tail of C1249 false for arbitrary monotone g; high layers need circuit size); computation r1251; OPEN_PROBLEMS C1249 status; MILESTONE_B_FILTERS Section 111.
- Round 1252 (item 67): R313 (Lemma MONL); F179; C1252; MILESTONE_B_FILTERS Section 112.
- Round 1253 (item 67): R314 (Lemma CID: high missing sets of polynomial-size clique-indicator DNFs negligible); computation r1253; MILESTONE_B_FILTERS Section 113; note on ChatGPT round 57.
- Round 1254 (item 67 closed): R315 (Lemma PLK); F180; computation r1254; pequalnp recheck (4db4bf9, no bearing); item 68 opened (C1252); MILESTONE_B_FILTERS Section 114.
- Round 1255 (item 68): R316 (Lemma DNFH: high missing sets of all polynomial-size monotone DNFs); computation r1255; MILESTONE_B_FILTERS Section 115.
- Round 1256 (item 68): R317 (Lemma CNFH: CNFs and OR-of-CNFs); computation r1256; MILESTONE_B_FILTERS Section 116; note on audit run 80.
- Round 1257 (item 68): R318 (Lemma ADH: AND-of-DNFs, sparse terms); C1257; MILESTONE_B_FILTERS Section 117.
- Round 1258 (item 68): F181 (C1257 false); C1258; computation r1258; MILESTONE_B_FILTERS Section 118.
- Round 1259 (item 68): R319 (Lemma ANC); C1259 replaces C1258; MILESTONE_B_FILTERS Section 119.
- Round 1260 (item 68): R320 (Lemma SQR); correction to R319 (iii); MILESTONE_B_FILTERS Section 120; note on ChatGPT round 60.
- Round 1261 (item 68): R321 (Lemma ULR); C1261; MILESTONE_B_FILTERS Section 121.
- Round 1262 (item 68): R322 (Lemma ANCs); C1261 note; MILESTONE_B_FILTERS Section 122.
- Audit run 81 (2026-12-07, second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 115 to 121, rounds 1255 to 1261). R316 (DNFH), R317 (CNFH), R318 (ADH), R319 (ANC), R320 (SQR): second AI audit: no gap found. R321 (ULR) part (b): second AI audit: gap repaired: the middle inequality is false (n = 3, g = 'has an edge', v_0 = 3: ratio 2) and the pointwise bound 2^|K| is false from |K| = 28; auditor Lemma ULR' gives |sum_{v >= v_0} L_v| <= min((6 max(1, kappa))^(v_0), e^(4 kappa)) Pr[B']^(1/2), so the stated display holds when (6 max(1, kappa))^(v_0) <= e^(3 kappa/2), and (*) is replaced by (*') with the factor (6 max(1, kappa))^(-2 v_0). F181: counterexample to C1257 confirmed; ERROR in its side claim: the minimal repairs are {w} + non-neighbours of w in U0, expected weight about 4.8e-11 (p' = 0.5, n = 1e6), not n a^(m+1) = 1.39e-130 (also quoted in FAILED_APPROACHES.md). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 81; revision at the end of the proof file.
- Round 1263 (item 68): R323 (Lemma KFD); C1263; MILESTONE_B_FILTERS Section 123.
- Round 1263 (continued): registry R321 and C1261 aligned with audit run 81 (auditor Lemma ULR', condition (*')).
- Round 1264 (item 68 closed): R324 (Lemma LOC), R325 (Theorem CT68, conditional); pequalnp unchanged; item 69 opened; MILESTONE_B_FILTERS Section 124.
- Round 1265 (item 69): F182 (R323 too lossy); R326 (Lemma KFD'); C1265; MILESTONE_B_FILTERS Section 125.
- Round 1266 (item 69): R327 (Lemma LIN); C1266; MILESTONE_B_FILTERS Section 126.
- Round 1267 (item 69): R328 (Theorem LINB: (H2) for linear bounded-support DNFs, any size); C1266 proved for bounded support; C1267; MILESTONE_B_FILTERS Section 127.
- Round 1268 (item 69): R329 (Theorem PDB: (H2) for bounded-support bounded-pair-degree DNFs); C1268; MILESTONE_B_FILTERS Section 128.
- Round 1269 (item 69): F183 (heavy/light split insufficient); C1269 (kernel iteration); MILESTONE_B_FILTERS Section 129.
- Round 1270 (item 69): R330 (Lemma KER1); C1270; MILESTONE_B_FILTERS Section 130.
- 2026-12-07, audit run 82: second AI audit of MILESTONE_B_FILTERS Sections 123 to 128: R328 / R329 deduction of (H2) gap repaired (split at n^(1/8)); C1265 false as stated (Section 123 event is not the minimal-repair event); R323, R324, R326, R327 no gap found. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 82).
- Round 1271 (item 69): R331 (Lemma HVY); C1270 resolved up to a BK step; MILESTONE_B_FILTERS Section 131.
- Round 1271 (continued): correction to R331 after audit run 82 (minimal-repair event; multi-heavy gap C1271); F184; registry R328/R329 aligned with audit run 82 (split at n^(1/8)).
- Round 1272 (item 69): R332 (Lemma MH); C1272; MILESTONE_B_FILTERS Section 132.
- Round 1273 (item 69): R333 (Lemma CLU; completes R331); MILESTONE_B_FILTERS Section 133.
- Round 1274 (item 69 closed): R334 (Lemma TRUNC); pequalnp unchanged; item 70 opened; MILESTONE_B_FILTERS Section 134.
- Round 1275 (item 70): R335 (Theorem PDB'); C1274 resolved for pair-degree n^(o(1)); MILESTONE_B_FILTERS Section 135.
- Round 1276 (item 70): R336 (Theorem PDB''); C1276; MILESTONE_B_FILTERS Section 136.
- Round 1277 (item 70): F185; C1277; MILESTONE_B_FILTERS Section 137.
- Round 1278 (item 70): F186 (C1277 false); C1278; MILESTONE_B_FILTERS Section 138.
- 2026-12-07, audit run 83: second AI audit of MILESTONE_B_FILTERS Sections 131 to 136: R331 / R332 (b) gap repaired (auditor Lemma ENC: Pr[B'_{v_0}] <= C a^(v_0) for every bounded-width DNF; Corollary ENC' would give C1276, needs an independent reader); R336 gap repaired (v_0 >= 8, tail n^(eps/3)); calibration of Section 132 false; R333, R334 no gap found. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 83).

- Round 1279 (Claude, item 70 round 5/10): Lemma SLS (R337): the Markov slices of a circuit of size s with t negations are monotone circuits of size (2t+1)s + O(t^2) (lexicographic rank of the negation outputs), so hypothesis (S) of R295 holds; computation r1279_slice_sizes.py. [Section 139](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1280 (Claude, item 70 round 6/10): registry wording of R331, R332, R336 aligned with audit run 83; C1278 superseded by auditor Corollary ENC'; Lemma ENC-m (R338): the encoding bound holds for any monotone function with minterms of at most q pairs, independent of the number of minterms; (*') for short-minterm functions reduces to the large-repair event C1279. [Section 140](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1281 (Claude, item 70 round 7/10): F187: condition (*') fails for the edge-count threshold (Pr[B'] ~ 1/(Delta N) against an allowance O(kappa^(-2 v_0) tau^2 Delta^2 / n^2)), so (H2) as stated and C1279 are false; Lemma FM (R339): the first-moment form (**) (before the Cauchy-Schwarz step of ULR') suffices for (SPR), holds asymptotically for the threshold and for DNFs at v_0 >= 3; new target C1280. [Section 141](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1282 (Claude, item 70 round 8/10): Theorem CT68' (R341): (SPR) from (H1) and the first-moment condition (H2'); Lemma RMI (R340): repair mass of size u is at most (1-p')(1+1/p')^(C(u,2)-1) C(n-2,u-2) I(g), equality at u = 2, so under the mixture single repairs are within a polylog factor of the (H2') allowance for every monotone g; computation r1282_repair_influence.py. [Section 142](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1283 (Claude, item 70 round 9/10): F188: for g = [max degree >= d] minimal 3-repairs have mass Theta(n) I(g) (Monte Carlo r1283_maxdeg_minimal.py: ratio/n about 0.1), so C1281 is false, and (H2') of CT68' fails at kappa = Theta(log n) by a factor kappa^(v_0+1)/(tau Delta) while (SPR) holds for this g; the tail must be bounded with signs (C1282). Allowance clarified as pointwise. [Section 143](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1284 (Claude, item 70 closed): computation r1284_maxdeg_tail.py: for the max-degree threshold at v_0 = 5 the signed tail of the U-expansion is consistent with 0 (N E[tail] = -56 +- 56) while the absolute tail is 798/N; heuristic mechanism via critical vertices; pequalnp unchanged (4db4bf9); item 70 closed, item 71 (signed tail C1282, kappa = O(1) planting) opened. [Section 144](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Audit run 84 (second AI audit): R337 (Lemma SLS), R338 (Lemma ENC-m), R340 (Lemma RMI): second AI audit: no gap found (independent tests: 400 random circuits; exhaustive repair counts on 5 vertices). R341 (CT68'): no gap found, conditional; its hypothesis (H2') is false at kappa = Theta(log n). R339 (Lemma FM): implication no gap found; remark (a) 'the edge-count threshold satisfies (**) asymptotically' is an ERROR: it compares a left side averaged over the density mixture with a right side at the central density; with one convention on both sides the ratio is >= 2c(2 kappa)^(v_0)/(v_0! tau Delta), so the threshold of F187 already violates (**) / (H2') at kappa = Theta(log n) (same for Section 143, Consequence (a), second half). Section 144, heuristic mechanism for C1282 (unregistered): ERROR: the Moebius transform of f(U) = [x in U, U - x meets S] is (-1)^(|S'|+1) on every star x + S', not supported on sets of size <= 2; the lemma 'mu_f(U) = 0 for |U| > 1 + sum r_x' is false (mu_f({x,y,z}) = -1); the signed tail of one critical vertex of deficit 1 is (-1)^(v_0) C(|S|-1, v_0-2). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 84), run 84 revision in the proof file, audits/scripts/audit_r1279_r1284_slices_repairs.py.
- Round 1285 (Claude, item 71 round 1/10): Lemma CSV (R342): for a single critical vertex the U-expansion tail is A(m, r, v_0 - 1), alternating in the threshold r with sum_r A = 0, so the signed tail is a discrete derivative of the threshold law; C1283's support claim corrected; computation r1285_single_critical.py. [Section 145](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1286 (Claude, item 71 round 2/10): Lemma GEO (R343): geometric threshold weights turn the single-critical tail into sum_j C(m,j)(lambda-1)^(j-1) = O(|lambda-1|^(v_0-2)); k critical vertices give O(|lambda-1|^(v_0-2k)) and an exact zero at lambda = 1, v_0 > 2k; exact max-degree cancellation factor 1.4e-3 (n = 1e3) to 3.7e-7 (n = 1e6) at v_0 = 5. [Section 146](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1287 (Claude, item 71 round 3/10): Lemma GEO-Phi (R344): thresholds of polynomial count statistics with monomials of size <= t have weighted tails O(|lambda-1|^(ceil(v_0/t)-1)) (exponent attained numerically); the triangle-count threshold shows the same signed-tail cancellation as max degree (n = 40). [Section 147](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1288 (Claude, item 71 round 4/10): Lemma COMP (R345): Boolean combinations of k smooth count thresholds have weighted tails O(eps^(ceil(v_0/t)-k)) (one order lost per threshold, attained numerically); maxdeg AND/OR triangle thresholds cancel at n = 40; obstruction for polynomial-size circuits recorded as C1286. [Section 148](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1289 (Claude, item 71 round 5/10): counterexample search for C1282: the clique indicator is out of scope; the count-of-high-degree threshold (non-smooth outer law) still cancels (n = 100, v_0 = 5: signed tails -60 +- 48 and 36 +- 61 against absolute 777 and 1025 / N); last-crossing principle and the lattice test C1287. [Section 149](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1290 (Claude, item 71 round 6/10): Lemma LAT (R346): coset-supported threshold weights do not cancel (roots-of-unity formula; ratios 0.90 to 1.60), but exact lattices are removable by rescaling, so arithmetic counterexamples to C1282 need a statistic without a local limit theorem. [Section 150](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1291 (Claude, item 71 round 7/10): explicit approximate lattice g = [2E + X >= theta] cancels (n = 100, v_0 = 5: signed tail 250 +- 516 against absolute 4877 / N), explained by R345 through its smooth constituents; kappa = O(1) planting set aside (no amplification to a Theta(log n) clique); rounds 1292-1293 go to C1286 via first crossings. [Section 151](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1292 (Claude, item 71 round 8/10): Lemma ACT (R347): only active gates cost an order in the composition bound; for vertex-local gates the number of active gates is O(1) in expectation when k rho kappa / n = O(1); threshold-of-k degree gates (k up to 40) cancel. C1286 restricted to simultaneously active global gates. [Section 152](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Audit run 85 (second AI audit, 2026-12-07): MILESTONE_B_FILTERS Sections 145 to 151 (R342 to R346): no gap found in the lemmas; two wrong values in the table of Section 146 (float noise); finite-difference identity for arbitrary threshold weights; the applications need small higher differences of the threshold law, not only ratios 1 + o(1). [audit](audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1293 (Claude, item 71 round 9/10): Lemma ONE (R348): many thresholds of one statistic lose no order; exact rational computation: d = 2 base statistics lose d or d + 1 orders, independent of the number of gates k <= 6; C1289 (loss per independent active statistic) replaces C1286. [Section 153](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1294 (Claude, item 71 closed): Lemma DIFF (R349): sum_r w_r A(m,r,s) = sum_{j>=s-1} (Delta^j w)_1 C(m,j+1) exactly; the d + 1 losses of Section 153 are window artifacts; C1290 (finite-difference smoothness of active gate thresholds) replaces C1289; pequalnp unchanged (4db4bf9); item 71 closed, item 72 opened. [Section 154](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1295 (Claude, item 72 round 1/10): count representation of a general gate at (W, K) (DNF form with deterministic threshold vs count form with random threshold); computation r1295_local_dnf.py: the distance law decides the cancellation (smooth: factor 8 to 20; non-smooth: 1.3 to 1.9); local/global dichotomy C1291 (Friedgut 1999 as context). [Section 155](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1296 (Claude, item 72 round 2/10): Lemma SPLIT (R350): local OR global gate: tail = [g_loc(W)=0] x global tail + remainder supported on local repairs inside K; computation at n = 100 (remainder 90 times smaller than the global part). [Section 156](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1297 (Claude, item 72 round 3/10): Lemma LOCPAT (R351): any Boolean combination of local and global parts reduces to conditioned global tails over local patterns plus a local-repair remainder; K4-count threshold computation at n = 40 (signed tails within 1.1 se of 0; weak test). [Section 157](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1298 (Claude, item 72 round 4/10): Lemma REM (R352): the LOCPAT remainder over local parts is bounded by their total influence (via RMI) times max(1,kappa)^(v_0+j_0)/n^2, admissible when local influence is a polylog fraction of the allowance's Delta I(g); influence cut C1292 makes the dichotomy precise. [Section 158](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1299 (Claude, item 72 round 5/10): influence cut on six random monotone circuits (n = 9): influence decreases along 34 to 53 percent of wires (cut by top-down expansion), at most one active local leaf, five of six outputs local (trivial cut); in the nontrivial circuit the remainder is 13 percent of the absolute tail. Mostly uninformative at n = 9. [Section 159](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1300 (Claude, item 72 round 6/10): Lemma DISJ (R353): exact reverse union bound for disjoint supports; F190: the top-down influence cut (C1292) fails for global gates built from local inputs (sorting network for the edge threshold: Theta(kappa^2) active local leaves); C1293: cut at count-threshold gates. [Section 160](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- 2026-12-07, audit run 86 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 152 to 159, rounds 1292 to 1299). R347 (Lemma ACT) parts (a), (b), R348 (Lemma ONE), R349 (Lemma DIFF), R350 (Lemma SPLIT), R351 (Lemma LOCPAT), R352 (Lemma REM): second AI audit: no gap found. ERROR in R347 (c): the bound Pr[|A| >= j] <= C(k, j) (rho kappa / n)^j is not an inequality (exact, n = 100, kappa = 6, d = 50: two degree gates at distinct vertices are both active with probability 1.44 times the square of the single-gate probability; two levels at the same vertex: 52 times; the table of Section 152 itself exceeds the bound at k = 5). Second AI audit: gap repaired for degree-threshold gates at pairwise distinct vertices (auditor Lemma ACT': Pr[j given gates all active] <= (2 kappa (kappa + j) m* / n)^j with m* = max_k Pr[Bin(n - j, p') = k]); second AI audit: OPEN GAP for general vertex-local gates (a joint anti-concentration statement is needed). MINOR: misprint in the generating function of Lemma ONE; wording of the corner term in Section 154; d_g = r(W) only for the edge count in Section 155. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 86), run 86 revision in the proof file, audits/scripts/audit_r1292_r1299_active_split.py.
- Round 1301 (Claude, item 72 round 7/10): Lemma DIFF-Phi (R354): exact finite-difference identity for thresholds of any count statistic (generalizes R344, R349); Lemma SUB: subset-count (sorting-network) gates have weighted tails O(sigma_S^(-(ceil(v_0/2)-1))); computation r1301_subset_count.py. [Section 161](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1302 (Claude, item 72 round 8/10): R347 and R348 aligned with audit run 86 (product bound false; auditor Lemma ACT'); Proposition EDGE (R355): the signed-tail requirement C1282 holds for every edge-count threshold at fixed p' (conditional on a uniform derivative local limit theorem), the family where the repair-event condition fails (F187). [Section 162](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1303 (Claude, item 72 round 9/10): Lemma BIN-DIFF (R356): derivative bounds for binomial probabilities with explicit (1+|z|+sqrt(j))/sigma rate; replaces C1294, so Proposition EDGE (R355) holds without the LLT hypothesis; computation r1303_bin_diff.py (200-digit arithmetic). [Section 163](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1304 (Claude, item 72 closed): Proposition DEG-EDGE (R357): signed-tail requirement C1282 for all edge-count, degree and large subset-count thresholds at the milestone-B scale, with the large-|K| reduction; pequalnp unchanged (4db4bf9); item 72 closed, item 73 opened (subgraph-count thresholds; structure of general gates). [Section 164](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1305 (Claude, item 73 round 1/10): F191 (conditioning on a matching makes the triangle count a sparse comb at unit scale); Lemma CHF (R358): finite differences from characteristic-function bounds; conditioning on pairs touching K reduces C1290 for subgraph counts to characteristic-function decay (C1295). [Section 165](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1306 (Claude, item 73 round 2/10): Monte Carlo characteristic function of the triangle count (n = 20, 30, 40; 200000 samples, with and without conditioning on pairs touching K): no lattice peaks above the 2e-3 floor; C1295's quantitative content cannot be tested by sampling. [Section 166](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1307 (Claude, item 73 round 3/10): bookkeeping shows unit-scale differences would need exp(-kappa^2 n) decay for triangle counts (steps of order n); Lemma MESO (R359): mesoscopic reduction to window probabilities, needing only polynomial Fourier bounds (C1296 replaces C1295). [Section 167](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1308 (Claude, item 73 round 4/10): Lemma DEC1 (R360): single-vertex decoupling for the triangle count with a linear perturbation; superpolynomial decay exp(-0.2 n) away from 0 and pi (computation n = 30, 60, 120); gaps near 0 (theta < n^(-1+delta)) and near pi (frequency doubling) recorded as C1297. [Section 168](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- 2026-12-07, audit run 87 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 160 to 164, rounds 1300 to 1304). R353 (Lemma DISJ), R354 (Lemma DIFF-Phi, Lemma SUB), R355 (Proposition EDGE), R357 (Proposition DEG-EDGE), F190: second AI audit: no gap found. R356 (Lemma BIN-DIFF): second AI audit: gap repaired; the statement is unchanged, four proof steps corrected: |H'| <= C (1 + |z|) / sigma on the window is false for j > sigma (1 + |z|) (correct: C (1 + |z| + sqrt(j)) / sigma, same conclusion); the polygamma bound is not uniform in m (harmless extra term); Cauchy radius constant; step (iv) holds by |H'| = O(1), not by log-concavity. Exact test of BIN-DIFF for every j <= sigma^2 / 4, |z| <= sigma / 4, p' = 1/2, 1/3, 1/10, 9/10, M <= 1600: effective constant below 0.64. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 87), run 87 revision in the proof file, audits/scripts/audit_r1300_r1304_count_thresholds.py.
- Round 1309 (Claude, item 73 round 5/10): Lemma PAR (R361): the parity of the (conditioned) triangle count has bias at most about 1.7 2^(-m/2) (GF(2) Gauss sum and alternating-matrix rank); exact values for n <= 8; the near-pi gap of C1297 narrows to a window of width n^(-1+delta). [Section 169](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1310 (Claude, item 73 round 6/10): two-level gates (computation, n = 60): G3 = [>= 3 vertices with deg >= d and tri >= t] cancels; G2 = [some vertex with deg >= d and tri >= t] has signed tail -232.5 +- 46.5 (5 se) against absolute 631.7 (units 1/N): first non-cancelling candidate; scaling test C1298. [Section 170](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1311 (Claude, item 73 round 7/10): G2 scaling (n = 40, 60, 80 at v_0 = 5: signed tail negative, 12 to 37 percent of absolute, no visible decay; n = 60 at v_0 = 7: consistent with 0): explained by the composition order loss (R345); C1299 (required v_0 grows with the number of simultaneously active independent thresholds). [Section 171](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- 2026-12-07, audit run 88 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 165 to 169, rounds 1305 to 1309). R358 (Lemma CHF), R361 (Lemma PAR; exact constant 1.6460) and the two displayed bounds of R359 (Lemma MESO): second AI audit: no gap found. R359, Fourier form of the window error: second AI audit: gap repaired; the display is false as stated (Bin(400, 1/2) against its Gaussian, X = 5: left side 5.97e-3, right side 1.25e-4), corrected by adding (X/2) int |theta| |g-hat| + 2 int_{|theta| > pi} |g-hat| / |theta|; the consequence (C1296) is unchanged. R360 (Lemma DEC1): second AI audit: gap repaired; ERROR in the stated bound: the factor is theta, not 2 theta (counterexample n = 3, p' = 1/2, theta = pi/2: |phi|^2 = 0.78125 > D = 0.75); corrected by auditor Lemma DEC1' (D' = E prod |q + p' e^(i theta a_u)|, terms linear in the star of v allowed) and Lemma DEC1'' (proved rate D' <= exp(-p'q m/4) + exp(-p'q |B| (1 - exp(-2 (p'q)^2 m theta^2 / pi^2))) for |theta| <= pi). Consequences: the bound is not vacuous at theta = pi, C1296 (ii) holds on all of [n^(-1+delta), pi], C1297 (b) is void (only C1297 (a) and C1296 (i) remain); the column theta = pi/2 of the Section 168 table is a Monte Carlo artefact. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 88), 'Auditor revision (run 88)' at the end of the proof file, audits/scripts/audit_r1305_r1309_fourier_triangle.py.
- Round 1312 (Claude, item 73 round 8/10): G4 (degree, triangles, 4-cycles at one vertex; n = 40): signed tail 2.1 se at v_0 = 5, consistent with 0 at v_0 = 7 and 9; effective rank smaller than the number of statistics; probability-weighted accounting (activity probability balances the lost order); C1299 refined. [Section 172](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1313 (Claude, item 73 round 9/10): R358-R361 aligned with audit run 88 (R360 factor corrected, auditor DEC1'/DEC1'' remove the near-pi gap); Lemma BAL (R362): ANDs of independent degree-type thresholds at one vertex lose no order (activity probability balances lost order exactly); synthesis of item 73 begun. [Section 173](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1314 (Claude, item 73 closed): Lemma CUM (R363): cumulant control of the triangle-count characteristic function for |theta| <= c/(n log n) (Feray-Meliot-Nikeghbali bound); remaining window of logarithmic width around 1/n (C1300); pequalnp unchanged (4db4bf9); item 73 closed, item 74 opened (structure of general gates). [Section 174](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1315 (Claude, item 74 round 1/10): Lemma TAU (R364): polylog tau gives milestone B' (the planted-clique route's limit), so polylog losses are harmless; Lemma MDIFF (R365): multivariate finite-difference identity (exact on 12 instances); Theorem CTC (R366): count-threshold circuits satisfy C1282 under joint smoothness (J) and bounded activity (A). [Section 175](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1316 (Claude, item 74 round 2/10): classification of natural gates restricted to subsets of K (approximators local; global polynomial-time properties constant; count thresholds covered); the 'neither' class is the deterministic-threshold clique-like detector, so C1293's core is fine-precision average-case monotone hardness of planted clique (C1302; Rossman 2014 gives constant-advantage bounds). [Section 176](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1317 (Claude, item 74 round 3/10): precision estimate for the approximation method: inverse-polynomial per-gate error is affordable with robust-sunflower approximators of (C w log n)^w terms; the gap is in showing the (quasi-polynomial, local) approximators nearly indistinguishable at precision polylog/N (C1303, quasi-polynomial ENC'). [Section 177](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1318 (Claude, item 74 round 4/10): Lemma QENC (R367): ENC' extends to DNFs with log L = o(log n (log n/log s)^(1/4)) terms, covering n^(C log log n)-term approximators; the CLIQUE_k DNF breaks both factors; crux moves to the term count of fine-precision approximators (C1304). [Section 178](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1319 (Claude, item 74 round 5/10): F192: a vertex-based encoding count (sketch, exp(O(v_0 j_0 s + v_0^2 j_0^2))) is better than R367 only for small supports and worse at s = Theta(log n); QENC's range stands; C1304 must keep log L <= (log n)^(5/4 - eps). [Section 179](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- 2026-12-07, audit run 89 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 172 to 178, rounds 1312 to 1318). R363 (Lemma CUM), perturbed case: second AI audit: gap repaired (the proof drops a factor (log n)^2, A^r = A^2 A^(r-2), and as written needs |theta| <= c / (m (log n)^3); repaired and strengthened by auditor Lemma CUM': redistribute the linear term over the triples, Y_tau = 1_tau + sum_{e in tau} a_e X_e / (m - 2), bounded by 2, same dependency graph, so the bound holds for |theta| <= c / m with or without perturbation; the window of C1300 becomes c / n <= |theta| <= C sqrt(log n) / n, still open). R362 (BAL), R364 (TAU, slice count only), R365 (MDIFF), R367 (QENC, conditional on auditor ENC'): second AI audit: no gap found; R366 (CTC, conditional, sketch): no gap found in the reduction, hypothesis (J) must be read conditionally on the local pattern and on the inactive leaves. MINOR: BAL identity needs r_i >= 1 (else terms with V_i empty); QENC's (**) is n^(-3 + o(1)), not polylog / n^3, at v_0 = 3, and R367 is vacuous for every n <= 10^1000 in the cases computed (asymptotic only); Hamiltonicity is not polynomial-time (Section 176). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 89), 'Auditor revision (run 89)' at the end of the proof file, audits/scripts/audit_r1312_r1318_bal_cum_mdiff_qenc.py.
- Round 1320 (Claude, item 74 round 6/10): approximation-method parameters: term count fits QENC easily (log L = O(c log log n)), but at density 1/2 clique-indicator approximators have constant per-gate error (small cliques everywhere) (F193); the approximation step needs count-threshold approximators (C1305). [Section 180](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1321 (Claude, item 74 round 7/10): F194: condition (A) of R366 fails for majorities of polynomially many subset-edge-count majorities (mean active gates proportional to m; computation n = 60..240); mean-field collapse (many gates on few statistics through empirical distribution functions) gives C1306. [Section 181](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1322 (Claude, item 74 round 8/10): majority-of-subset-majorities test (n = 40): m = 400 gates cancel (0.4 se, 3 percent of the absolute tail), m = 40 gates do not (3.0 se, 16 percent): mean-field mechanism supported; intermediate regime identified as hardest for C1306. [Section 182](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1323 (Claude, item 74 round 9/10): synthesis of item 74 and the conditional chain milestone B' <= (H1) + C1282 + R295 + R337, C1282 <= R366 + R367 + count-threshold results + C1306; honest assessment: C1306 (fine-precision mean-field approximation at constant density) is the real difficulty; m = n at v_0 = 7 does not clearly cancel (1.8 se, ratio 0.206). [Section 183](proofs/MILESTONE_B_FILTERS_CLAUDE.md)
- Round 1324 (Claude, item 74 closed): consistency check of C1306: edge count, triangle count (first-order cancellation under density matching), max degree (computation: N |adv| = 1570, 1396, 1088 at n = 1e3, 4e3, 1.6e4, of order C(k,2)/Delta) and codegree tests all stay at polylog/N; pequalnp unchanged; item 74 closed, item 75 opened. [Section 184](proofs/MILESTONE_B_FILTERS_CLAUDE.md)

- Round 1325 (Claude, item 75 round 1/10): closed-walk monotone tests tr(A^L) stay at polylog/N and decrease in L (exact means: N adv for tr(A^3) = 69, 27, 10, 4 at n = 200, 1e3, 5e3, 2e4); R368; no refutation of C1306. Section 185.

- Round 1326 (Claude, item 75 round 2/10): Lemma AND2 (R369): AND/OR of two edge-count thresholds satisfies C1282 at the milestone-B' scale in every overlap regime; near-locked thresholds (edge sets differing in few pairs) give a bounded, non-decaying ratio (exact computation, |K| = 8, v_0 = 5, 7). Section 186.
- 2026-12-07, audit run 90 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 180 to 184, rounds 1320 to 1324; no R-numbered result). ERROR in the reading of a computation (Section 182, echoed in Section 183 and in the status lines of C1306): the contrast 'm = 10 n inner gates cancel (ratio 0.029), m = n do not (3.0 se, ratio 0.163)' rests on one run per size on different random circuits. Ten seeds per size give pooled ratios 0.018 (noise 0.020) and 0.019 (noise 0.022); the two original circuits on fresh samples (168000 and 384000 samples) give N E[tail] = -28.7 (se 11.4) and -31.2 (se 16.4), ratios 0.041 (noise 0.016) and 0.023 (noise 0.012): no significant difference, and the test does not reach the mean-field regime (at most 12.5 gates per pattern). The 'numerical support for the mean-field mechanism' and 'intermediate regime is the hardest' are not supported by the data; C1306 stays a conjecture with no numerical evidence either way. F194 reproduced independently and strengthened ((A) fails already at m = n: E 4^|S| = 1.9e5 at n = 60). r1324 reproduced. MINOR: F193 shows that the classical error analysis fails, not a lower bound on the error. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 90), 'Auditor revision (run 90)' in the proof file, audits/scripts/audit_r1320_r1324_pool_active.py, audits/scripts/audit_r1322_same_circuit_fresh_samples.py.

- Round 1327 (Claude, item 75 round 3/10): min-of-counts inputs (outputs of AND2) have nonzero low-order tails, so two-level gates lose all decay in sigma; Lemma TAILF (R370) gives a closed formula for Tail_{v_0} and bounds the loss by k^(v_0) = polylog (milestone-B' scale kept at constant depth); C1307 (depth accumulation) opened. Section 187.
- 2026-12-07, audit run 90, second part (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 185, 186, rounds 1325, 1326). R368 (Observation 185.1): ERROR in the stated scaling: the mean-shift proxy of closed walks of length L is Theta(k^3 / (Delta n)) for every fixed L >= 3 (walks through two adjacent planted pairs, order k^3 n^(L-3), are not cancelled by density matching), not O(k^L n^(3-L) / Delta), which is false for L >= 5 (exact cycle counts: L = 6, n = 20000: 3.05 against 9e-4); no geometric decrease in L; the conclusion for fixed L (below the edge-count scale) stands, L = log n is open. R369 (Lemma AND2): lemma: second AI audit: no gap found; its Reading in the near-locked regime and the phrase 'times polylog': second AI audit: gap repaired (the MDIFF expansion has polylog constants only for s >= C (log n)^2; for small s the truncated Moebius bound gives polylog / max(s_A, s_C) directly); case s_A = 0 < s_B supplied; the table's 'locked: decays' is an artefact of offset 0 (offset 1: signed x s_C -> 13.9 = Tail_5 / sqrt(2 pi)). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 90, second part), 'Auditor revision (run 90, second part)' in the proof file, audits/scripts/audit_r1325_r1326_walks_and2.py.

- Round 1328 (Claude, item 75 round 4/10): Lemma FLIP (R371): by TAILF the signed tail of any monotone circuit is at most (2|K|)^(v_0) Pr[K flips g], depth-free; at the milestone-B' scale C1282 reduces to the flip bound C1308 (fine-precision unmatched planted advantage); C1307 not needed for B'; C1306 superseded at the B' scale. Section 188.

- Round 1329 (Claude, item 75 round 5/10): stress test of C1308. Planted-clique edges are 1 to 2 times as effective as random edges for degree-count, codegree, triangle and two-level thresholds at n = 100..800 (no refutation). Proposition FLIP-SPR (R372): FLIP is equivalent to (SPR) up to polylog, so the round-1328 chain is circular (F195). C1306 and C1307 restored as the non-circular route. Section 189.

- Round 1330 (Claude, item 75 round 6/10): Lemma NEWTON (R373): the W-averaged signed tail equals a(|K|) minus the degree-(v_0 - 1) Newton extrapolation of the clique-size profile a(i); C1282 is equivalent to profile smoothness C1309 (non-circular, depth-free). Computation: signed tails consistent with 0 at n = 100..400. Section 190.

- Round 1331 (Claude, item 75 round 7/10): K_s-count and K_s-detection circuits (s = 4, 5, 6) against profile smoothness C1309. Smooth profiles with Newton error far below the allowance at constant density (R374). Detection jumps occur only at sparse density or near the clique number, both excluded, so the constant-density mixture is essential. No F-entry. Section 191.

- Round 1332 (Claude, item 75 round 8/10): Lemma INC (R375): the Newton error is linear in the profile increments with coefficient 1 above v_0 and polylog alternating coefficients below. Monotonicity reduces C1309 only to FLIP, so it is circular (F196). The non-circular remainder is the scale condition C1310 on the clique-size profile. Section 192.

- Round 1333 (Claude, item 75 round 9/10): profile-scale tests (R376). Max degree has an exact Newton error far below the allowance for v_0 >= 5 at n up to 1e6. Majority-of-subset-majorities circuits have edge-type profile curvature proportional to 1/n. No F-entry against C1310. Synthesis of item 75: milestone B' <= (H1) + C1282 + R295 + R337 + R364, with C1282 <=> C1309 <= C1310 + constant-clique bound. Section 193.

- Round 1334 (Claude, item 75 closed): Lemma NEWTON' (R377) corrects R373: the profile must be averaged over uniform i-sets, since the R337 slices are not vertex-symmetric; with that change NEWTON holds for every m and every |K|. Random-|K| form stated. pequalnp unchanged (4db4bf9). Closing summary of item 75; item 76 (C1310 by threshold-width methods) opened. Section 194.

- Round 1335 (Claude, item 76 round 1/10): Lemma STAR (R378): along the clique path the profile increments are (i-1)(1-p)(I/N) rho_m(i) with rho_m(2) = 1 exact. Threshold-width theorems give influence lower bounds, the wrong direction for C1310 (F197). Max-degree calibration: rho(i) = exp((i-2)/s), s of about sqrt(n/log n). Section 195.

- Round 1336 (Claude, item 76 round 2/10): Lemma VJUNTA (R379): exact vertex-juntas have polynomial clique-size profiles and negligible Newton error. Junta approximation fails at precision 1/N (F198). Deep-tail thresholds are harmless by absolute size (exact computation n = 200..5000). The open low-influence case is constant-probability non-local functions. Section 196.

- Round 1337 (Claude, item 76 round 3/10): ORs of many rare steep degree-tail events at constant probability do not violate C1309 (R380): N\|err\|/(1+I) <= 5.2 (v_0 = 5), decaying at v_0 = 7, n up to 5000, M up to n^2. Mechanism: hitting probability t/n against tail steepness of order t^(-1/2). Section 197.
- 2026-12-07, audit run 92 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 190 to 196, rounds 1330 to 1336). R379 (Lemma VJUNTA): second AI audit: gap repaired (steps 2, 3 of the proof do not justify the coefficient bound; auditor Lemma VJUNTA' gives the complete and sharper bound |err| <= sum_(u = v_0)^(min(s,k)) C(k,u) 2^(u-1) C(s,u) / C(n,u) <= (2sk/n)^(v_0) e^(2sk/n) / (2 v_0!), without 2^s, so juntas on n^epsilon vertices are covered). ERROR (Section 192, literature paragraph, no downstream use): 'polynomial-size monotone properties have threshold width at least about 1 / log n' is false (edge majority, width Theta(1/n)); Friedgut-Kalai is an upper bound. GAP (Observation 196.1, heuristic): Friedgut-Kalai exclude symmetry only for I = o(log n), not for I <= polylog. R373, R375, R377, R378: second AI audit: no gap found (R378: rho_m(2) = 1 holds for fixed p', not under the mixture with mean normalisation). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 92), 'Auditor revision (run 92)' in the proof file, audits/scripts/audit_r1330_r1336_newton_inc_star_vjunta.py.

- Round 1338 (Claude, item 76 round 4/10): ORs of subset clique events keep the Newton ratio small (R381); steepness 2^(C(j,2)) is paid by the multi-hit probability (kt/n)^j. Conjecture C1311 (locality-or-spread dichotomy) as a mechanism for C1310. Section 198.

- Round 1339 (Claude, item 76 round 5/10): Lemma PROJ (R382): the edge-density projection forces Var(C) >= p(1-p)(mu')^2/N for every count C, so thresholds of global counts of local events have smooth clique-size profiles. Newton ratio <= 0.68 with the projection variance against up to 41 in the unattainable independent model. Section 199.

- Round 1340 (Claude, item 76 round 6/10): Lemma VSPEC (R383): the averaged signed tail equals sum_(v >= v_0) c_v [k]_v/[n]_v over the vertex-span Fourier spectrum (exhaustive check n = 7). Cauchy-Schwarz proves the tail bound for every Boolean function below the clique number, where the route is vacuous (F199). C1282 is equivalent to C1312 (small signed high-span spectrum of polynomial-size monotone circuits at spans >= omega), which supersedes C1306-C1311. Section 200.

- Round 1341 (Claude, item 76 round 7/10): R295 requires constant-advantage f, so the route lives above the clique number, where C1282 <=> C1312 (F199 confirmed). Separation computation (R384): count circuits satisfy the C1312 bound above omega, CLIQUE_s violates it by about N/polylog. Final form of C1312: polylog/N-precise extrapolation of the clique-size profile from sizes below omega. Section 201.

- Round 1342 (Claude, item 76 round 8/10): alignment: VSPEC (R383) is the K-averaged U-expansion of Section 111 (round 1251), and R384's regime restates F178. New: Lemma LAYERS (R385). For a fixed planted size at the clique threshold, Corollary CS controls every layer 5..k - O(log log n) for every Boolean function, shrinking round 1251's gap to a top window of 5 to 16 layers. C1313 (top-window form of C1312). Section 202.

- Round 1343 (Claude, item 76 round 9/10): C1313 <=> C1252 at the B' scale and fixed planted size, given LAYERS; CID (R314) covers polynomial-size DNFs of clique indicators in the top window. Computation R386: DNF window mass 1e-46 to 1e-158 versus CLIQUE_s 0.63 to 1.0. Synthesis of item 76: the core is unchanged since round 1252, now localized to the top O(log log n) layers. Sections 203-204.

- Round 1344 (Claude, item 76 closed): pequalnp unchanged (4db4bf9). Status table of R368-R386 (Section 205): eleven kept, two rediscoveries of Section 111, two corrected or superseded, four consistency checks. Item 76 closed; item 77 (C1313 by approximation-method counting, extending CID) opened.
- 2026-12-07, audit run 93 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 197 to 204, rounds 1337 to 1343). R385 (Lemma LAYERS): ERROR in the statement for fixed epsilon > 0: v_c >= k - C log log n is false, since v_c <= t - 1 for every k >= t (T_t >= sqrt(n)); the top window has k - t + O(1) layers (16 and 19 in the author's own k = 1.1 t rows; 71 at n = 1e96). Second AI audit: gap repaired by auditor Lemma LAYERS' (complete proof): t - C_1(p, epsilon) <= v_c <= t - 1, via T_v = C(k, v) / sqrt(E #K_v) and log-concavity of E #K_v. GAP of the same kind in C1312 (the constant C must depend on k / t). C1313, the equivalence with C1252 (Section 203) and the chain for milestone B' (Sections 204, 205) are valid as written for t <= k <= t + O(log log n); for larger k the window must start at t - C_1. R382 (PROJ), R383 (VSPEC, Corollary CS): second AI audit: no gap found (exact tests on 5 vertices). R380, R381, R384, R386: model tables not recomputed. Five MINOR. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 93); Auditor revision of run 93 in the proof file; script audits/scripts/audit_r1337_r1343_proj_vspec_layers.py.

- Round 1345 (Claude, item 77 round 1/10): Lemma WERR (R387): the window mass of m - A is bounded by the planted-law error at size k plus O(k^4) times the null error, at precision polylog/N. The window form does not relax Section 112's approximation requirement (F200); naive window interpolation would amplify errors by N to 1e4 N. Next: CID with quasi-polynomially many terms. Section 206.

- Round 1346 (Claude, item 77 round 2/10): Lemma CIDW (R388): on the top window, CID tolerates ORs of up to about n^(0.9 t) clique indicators, above robust-sunflower term counts and below CLIQUE_t's C(n,t). The obstruction to C1313 via approximators is constant per-gate error at constant density (F193) and counting gates, not term count (F201). Conjecture C1314: hybrid approximation at precision 1/N. Section 207.

- Round 1347 (Claude, item 77 round 3/10): Lemma PROD (R389): the tail of D AND G splits into D's tail under the G-tilted measure plus a cross term; OR reduces to AND. The cross term's trivial bound O(k^(v_0+2)/sqrt(N)) is too weak by a factor of about n, so cancellation is needed (C1315). Exhaustive n = 7 check. Section 208.

- Round 1348 (Claude, item 77 round 4/10): Lemma CROSS (R390, proof sketch): the cross term of PROD factorises into (local density x shift) of G's statistic times a link window of D shifted by O(1) levels, giving C1315 for edge-count thresholds (and degree/subset-count with their densities) modulo (LL), (SM) and slice CIDW. Section 209.

- Round 1349 (Claude, item 77 round 5/10): Lemma SMD (R391): (SM) holds at the relative scale N/polylog for clique-indicator DNFs, not sqrt N (computation n = 1e3..1e5). Lemma CIDW' (R392): slice and link versions of CIDW. Consequence: the first composition layer of hybrid approximators (one DNF with one count threshold) satisfies the top-window bound; open are iterated composition and the precision-1/N approximation itself. Section 210.

- Round 1350 (Claude, item 77 round 6/10): Lemma MU (R393): exact Moebius formula of clique-indicator DNFs via unions of missing vertex sets. The Section 113 regrouping fails: window mass up to 4.4 with no large single missing set (n = 7, exhaustive; F202). CIDW (R388), CIDW' (R392) and the DNF part of C1315 are now conditional on the union version C1316 (CIDU). Section 211.

- Round 1351 (Claude, item 77 round 7/10): Lemma CIDU-P (R394): a deterministic family bound on the window of a clique-indicator DNF plus an exponential generating function in the Poisson model. C1316 holds in the model for DNFs of up to n^4 terms (bounds below 1e-42), and for n^(0.8t) terms only at n >= 1e9. Remaining gap: correlations between overlapping terms (Janson/FKG-type). Section 212.

- Round 1352 (Claude, item 77 round 8/10): Lemma CIDU-S (R395): sunflower-structured DNFs (shared core, disjoint petals) have window bounds 1e9 to 1e30 above the independent model but 58 to 717 orders of magnitude below the allowance; core correlation does not blow up the window. The D-part of the hybrid route is essentially settled for polynomial-size approximators; the open parts of C1314 are the precision-1/N approximation and multi-layer composition. Section 213.

- 2026-12-07, audit run 94 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 206 to 212, rounds 1345 to 1351). R390 (Lemma CROSS) and the consequence registered under R392: second AI audit: OPEN GAP (max over the pattern L instead of the expectation makes the bound of order k^2 rho for a single clique indicator; (SM) is pointwise and does not bound tails; with v_0 = 5 the terms r >= 1 are low-order link tails covered by neither CIDW nor Corollary CS; Corollary CS is not available under conditioning; corrected form of the reduction, with v_0 = v_c + 1 and three explicit requirements, in the Auditor revision of run 94). R388 (Lemma CIDW): ERROR confirmed (the author's F202); in addition the displayed inequality itself fails at finite parameters (all pairs inside 30 vertices, p = 0.02, n = 1e10: factor 40), while the n = 7 table of Section 211 refutes only the proof. Section 211: ERROR in the reading '|window| <= H1 + U2' (three disjoint pairs on 6 vertices: 0 against 1/8); the first display of C1316 is a theorem (CIDU-P (a)). R391 (SMD): proved in the Poisson model and, by the auditor, for r = 1 without the model; r >= 2 open. R387 (WERR), R389 (PROD), R393 (MU), R394 (CIDU-P, model): second AI audit: no gap found. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 94); Auditor revision of run 94 in the proof file; script audits/scripts/audit_r1345_r1350_werr_cross_mu.py.

- Round 1353 (Claude, item 77 round 9/10): R396: sunflower plucking at p = 1/2 has error p^(C(c,2))(1 - 2^(-e))^r (0.469 exact at n = 7). Precision 1/N needs 2^e ln N petals, incompatible with l >= C log n: F193 quantified. Synthesis of item 77: the D-parts of hybrid approximators are safe on the top window; the precision-1/N approximation step at constant density (round 1252's obstacle) is unchanged. Section 214.

- Round 1354 (Claude, item 77 closed): pequalnp unchanged (4db4bf9). Consistency check of item 77: cross-references consistent; registry note added for R388/R392 (single-set form false, union version via R394/R395). Item 77 closed: the clique-indicator parts of hybrid approximators are safe on the top window, and the precision-1/N approximation step (round 1252's obstacle) is unchanged. Item 78 opened: reconsider the planted distribution. Section 215.

- Round 1355 (Claude, item 78 round 1/10): Lemma PREC (R397): explicit precision/negation trade-off of the slice-lemma route. The B' target (precision 1/N) is the hardest point; precision (log n)^(-C) at superpolynomial size would beat Amano-Maruoka's (1/6) log log n negations for CLIQUE. Rossman's average-case theorem gives only o(1) at constant k. Conjecture C1317 (intermediate target: quantitative Rossman with k growing). Section 216.

- Round 1356 (Claude, item 78 round 2/10): literature check (R398). PREC is the TV/slice form of Rossman's negation lemma (CCC 2015). Known negation-limited bounds: Amano-Maruoka (1/6) log log n (general circuits), Rossman 2015 (1/2 - eps) log n (NC^1), Jukna log n - 16 log log n (multi-output), Guo-Komargodski (formulas). C1317 would be new for general circuits computing CLIQUE. Section 217.

- Round 1357 (Claude, item 78 round 3/10): Observation R399: C1317 reduces to the k-dependence of the error term delta(k) in approximation-method bounds 'advantage <= delta(k) + size eps_gate(k)' (eps_gate = n^(-Omega(k)) by Cavalar-Kumar-Rossman). The quoted (e/k)^k is CLIQUE's own error, not the circuit's; full texts were not available, so delta(k) is undetermined. Caution recorded: Amano-Maruoka's constant 1/6 has stood since 2005. Section 218.

- Round 1358 (Claude, item 78 round 4/10): explicit Alon-Boppana accounting (delta = C(l,2)/(k-1)); the naive combination with the slice lemma would give (1-eps) log2 n negations, but is invalid because the bound is one-sided and the negatives are denser than the positives (F203). Lemma PREC1 (R400): with a dominated planted law (Y = X + K_k), one-sided bounds suffice. C1317 must use Rossman-type dominated laws. Section 219.

- Round 1359 (Claude, item 78 round 5/10): approximation method in the dominated threshold-density setting (R401): single terms have tiny advantages, but the union bound over sunflower-sized approximators explodes exactly where per-gate errors become superpolynomially small (l >> sqrt(k)) (F204). C1317 needs Rossman-type trimming to control approximator advantages at precision (log n)^(-C). Section 220.

- 2026-12-07, audit run 95 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 213 to 219, rounds 1352 to 1358). R395 (Lemma CIDU-S): second AI audit: gap repaired (the generating function of step 5 omits terms whose missing set is the core missing set C_Y, r = 0; with them the family count of step 1 exceeds the stated right side, factor 328 for triangles on a common pair, L = 40, n = 1e6, k = 20, v_c = 3, p = 1/2; the statement stands: such a term makes mu_W the point mass at C_Y, and the window sum is at most [q > v_c], the z^0 coefficient of the stated tail). R396: ERROR in the number of petals needed for plucking error 1/N (the core term enters with a minus sign: r >= (ln N - C(c,2) ln 2)^+ 2^e; two table entries are 0, not 1.8e29 and 2.2e45; the necessity claim fails for cores with C(c,2) >= log2 N); the conclusion for classical plucking with uncontrolled cores is unaffected. R399: its hypothesis is one-sided, so it is valid only through PREC1 (R400) with Y = N + K_k; condition (ii) is not available from the quoted Cavalar-Kumar-Rossman theorem. Synthesis of item 77 (Sections 214, 215): statuses of R390 to R392 and 'one composition layer is harmless' ignore the OPEN GAP of audit run 94. R397 (PREC), R400 (PREC1), F203, classical accounting of Section 219: second AI audit: no gap found. R398 (literature): not checked. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 95); Auditor revision of run 95 in the proof file; script audits/scripts/audit_r1352_r1358_sunflower_prec.py.

- Round 1360 (Claude, item 78 round 6/10): Lemma HARRIS (R402): conditioning on A(N) = 0 via Harris's inequality removes the term count from the approximator advantage; independent terms give adv <= max g/e (1e-7..1e-15), versus the union bound's 1e6..1e41 (F204). A sanity check shows that if correlations were harmless the argument would give far too many negations, so the correlation (sunflower) structure of approximators is the true obstruction. Section 221.

- Round 1361 (Claude, item 78 round 7/10): sanity check corrected (Fischer does not contradict n^(omega(1)) bounds for growing k). The real limit is the edge-count floor k^2/n of dominated laws, giving at most about half of Fischer's negation count (matching Rossman's NC^1 'half'). Lemma HARRIS-S (R403): core conditioning fixes the sunflower case (882 -> 2.5e-8). F205: classical plucking at threshold density needs 1e10..1e55 petals; quasi-sunflowers needed. Section 222.

- Round 1362 (Claude, item 78 round 8/10): Lemma COMP (R404): dominated planted laws give one-sided bounds with negation ceiling about log2 n - 2 log2 k (edge-count floor); density-matched laws give ceiling log2 N - O(log log N) but need two-sided bounds; hybrids pay for every extra negation with two-sided precision (F206). Section 223.
- Round 1363 (Claude, item 78 round 9/10): item 78 synthesis (Section 224: regime map, results, literature placement, assessment). Lemma SIGN (R405): under hybrid laws all first-order monotone advantages are >= 0; negative advantages are second order (min-degree -2.3e-3 at n = 800, about k^2 sqrt(log n)/n^(3/2)), much weaker than the dominated floor k^2/n. Corrects Section 223 self-critique 1, refines F206, new C1318. Script experiments/s41/r1363_hybrid_signs.py. PENDING AUDIT.
- Round 1364 (Claude, item 78 closing round): pequalnp unchanged (4db4bf9). Lemma TWODIR (R406): PREC needs both advantage directions unless the law is dominated, so C1318's premise is false. Lemma FLOOR (R406): every planted-clique law G(n,p-d)+K_k has a monotone floor at least about k^2 sqrt(log n)/n^(3/2) (min degree on the negative side, edge count on the positive side), capping the slice route at about 1.5 log2 n negations. F207: COMP's matched ceiling log2 N is false. New C1319 (degree-corrected planting). Item 78 CLOSED; item 79 ACTIVE 1365-1374. Script experiments/s41/r1364_two_direction.py. PENDING AUDIT.
- Round 1365 (Claude, item 79 round 1/10, Thread C): Lemma MDW (R407): the min-degree statistic's top-window U-tail is below polylog/N from n = 400 (times N: 0.89 to -0.088 for a 6-layer window, 0.018 to -7e-4 for 4 layers, n = 400, 800); its negative advantage sits in layers <= 4. C1313 is not violated by it; F207 constrains PREC only. Script experiments/s41/r1365_mindeg_window.py. PENDING AUDIT.
- Round 1366 (Claude, item 79 round 2/10, Thread B): Lemma DC1 (R408): a degree-corrected planted law (cross deletions plus outside additions) matches degree and edge means, keeps CLIQUE_k separation, and lowers all tested monotone advantages from 0.08-0.20 to about 5e-3 (n = 200, 60000 coupled samples), a factor 7-11 below the planted-clique floor; residuals are dispersion and triangle effects. Script experiments/s41/r1366_degcorr.py. PENDING AUDIT.
- Round 1367 (Claude, item 79 round 3/10, Thread B): Lemma MOM (R409): exact means under Yc, global second-order shifts <= 0.015 null sd; null control calibrates the threshold-max noise at 1.5e-3 to 4e-3, leaving only extreme-value residuals (about 6e-3 at n = 200). F208: a triangle correction by codegree-tilted additions removes the triangle shift but nearly doubles the extreme-value advantages (degree-profile compression). C1319 refined to star-law matching (C1319'). Scripts experiments/s41/r1367_*.py. PENDING AUDIT.
- Round 1368 (Claude, item 79 round 4/10, Thread A): Lemma QSF-ACC (R410): explicit one-sided robust-sunflower accounting at threshold density; Corollary OBST: in edge coordinates the (1/p)^(c C(l,2)) spread factor squared at AND gates beats the clique-discard gain, so no superconstant circuit size is reachable for any k (ln S_max <= 2.2 in all tested regimes). F209. Next: vertex-level clique-sunflowers (Cavalar-Kumar-Rossman). Script experiments/s41/r1368_qsf_accounting.py. PENDING AUDIT.
- Round 1369 (Claude, item 79 round 5/10, Thread A): Proposition OBST-V (R411): every robust-sunflower plucking bound is at least ln(1/beta)/p^C(l,2) (disjoint families), so union-bound accounting fails at threshold density for l <= about sqrt(k) whatever the sunflower lemma; Erdos-Rado vertex plucking fails throughout (ln S_max <= -35). Lemma HARRIS-AND: AND-gate charge multiplied by P[approximator = 0]. F210; new target C1320 (vertex-spread robust clique-sunflower, constant c < 1/2). Script experiments/s41/r1369_vertex_accounting.py. PENDING AUDIT.
- Round 1370 (Claude, item 79 round 6/10, Thread A): Proposition CLQF (R412): all l-subsets of a set just below the l-clique threshold form a family with no robust clique-sunflower and plucking exponent constant c = 1 - o(1), refuting C1320 for k below about (ln n)^3 (F211); with OBST-V this closes union-bound approximation accounting at threshold density for all term sizes in that range. C1320' (k >= (ln n)^3) and gate-level Harris charging remain. Scripts experiments/s41/r1370_*.py. PENDING AUDIT.
- Round 1371 (Claude, item 79 round 7/10, Thread A): Proposition RANDF (R413): random families of (1/2) ln(1/beta) p^(-C(l,2)) l-sets have no robust clique-sunflower (Harris criterion), so the plucking exponent constant is >= 1 in every regime including the near-complete one (C1320' false, F212). One-sided per-gate accounting at threshold density, with union bounds or Harris charging, is closed; the AND of two spread ORs has constant one-sided error. New target C1321: charge errors by their advantage. Script experiments/s41/r1371_random_family.py. PENDING AUDIT.
- Round 1372 (Claude, item 79 round 8/10, Thread A): Lemma DIFF (R414): exact differential telescoping; on an AND of two spread ORs at threshold density the one-sided error stays constant (0.27 to 0.50) while the differential charge tracks the input advantages (0.25 to 0.017, n = 24 to 120) and shrinks further through an absorbing OR. Per-gate sums still fail at size n^(ln n); new C1321' (influence-weighted global budget). Script experiments/s41/r1372_differential.py. PENDING AUDIT.
- Round 1373 (Claude, item 79 round 9/10): item 79 synthesis (Section 234: Threads A, B, C, map, assessment). Lemma TL (R415): on an OR of four AND gates the differential charges include the remainder's advantage with opposite sign and their absolute sum equals the total within 4% (context-free charges overcount 2.5x). Script experiments/s41/r1373_two_level.py. PENDING AUDIT.
- Round 1374 (Claude, item 79 closing round): pequalnp unchanged (4db4bf9); registry consistency checked. Lemma SHAP (R416): order-averaged (Shapley) differential charges are order-independent, sum exactly to the total, and on an unequal OR-of-ANDs instance are all nonnegative (absolute sum = total) where fixed orders give negative charges. Item 79 CLOSED; item 80 (C1321' in Shapley form) ACTIVE 1375-1384. Script experiments/s41/r1374_shapley.py. PENDING AUDIT.
- Round 1375 (Claude, item 80 round 1/10): Lemma SHF (R417): Shapley charges on OR/AND remainders in closed form, phi_i = (E_Y - E_X)[g_i/(1 + N_(-i))] and its dual; first-order sign criterion and the bound sum |phi| <= 2 sum a_i I_i; F213: low-advantage, high-probability gates steal credit, so sum |phi| can exceed the total by an unbounded factor. Script experiments/s41/r1375_shapley_formula.py. PENDING AUDIT.
- Round 1376 (Claude, item 80 round 2/10): Lemma OWEN (R418): Shapley charges for any monotone remainder via the multilinear extension, exact formula for independent gates and a first-order bound sum |phi| <= sum a_j W_j with an interaction term. F214: the bound without the interaction term fails for AND remainders (0.0784 > 0.0604). Depth-3 computation at n = 60 (MAJ/OR/AND of three blocks). Script experiments/s41/r1376_owen.py. PENDING AUDIT.
- Round 1377 (Claude, item 80 round 3/10): Lemma RO (R419): exact computation on balanced alternating AND/OR trees of depth 2-10: absolute Shapley sums stay within 1.62 times the influence-weighted input advantage (no depth loss), while the R418 weight bound loses a factor linear in depth. New C1322 (read-once remainders). Script experiments/s41/r1377_tree.py. PENDING AUDIT.
- Round 1378 (Claude, item 80 round 4/10): Lemma PIS (R420): sum_j q_j Ibar_j = R~(q) - R~(0); hence substitute remainders give sum |phi| <= 2 max a/q regardless of size, complement remainders give no cancellation. F215: C1322 false (flat OR with one signal leaf, ratio up to 8191 at J = 16). Fan-out OR-of-edges: sum |phi| within 1.23 of the total. New C1322'. Script experiments/s41/r1378_fanout.py. PENDING AUDIT.
- Round 1379 (Claude, item 80 round 5/10): Lemma RA (R421): relative advantage of an x-clique gate at threshold density is about C(x,2)(k/n)^2/p (e.g. 1e-34 at n = 2^64) up to x = 3k/4, so substitute remainders have absolute Shapley sums of that size; C1322' search on random mixed DNFs: worst ratio 1.294. New C1323 (influence bound). Scripts experiments/s41/r1379_*.py. PENDING AUDIT.
- Round 1380 (Claude, item 80 round 6/10): F216: duplicated gates make gate-input influence grow like sqrt(copies) while true charges stay at adv(g); the independent-gate framework and C1323 as stated are invalid there. Lemma GROUP (R422): the quotient (Owen coalitional) game over distinct gate functions is efficient, copy-independent and gives zero to dummy classes, unlike individual Shapley charges. New C1323'. Script experiments/s41/r1380_duplicates.py. PENDING AUDIT.
- Round 1381 (Claude, item 80 round 7/10): Lemma CORR (R423): on correlated graph gates (n = 60) all quotient Shapley charges are nonnegative under OR/AND/MAJ/OR-of-AND remainders, while independent-gate predictions are off by factors up to 52. Lemma COUP (R424): sum |phi'| <= 2 P[g(X) != g(Y)] for every joint law under the dominated coupling. Script experiments/s41/r1381_correlated.py. PENDING AUDIT.
- Round 1382 (Claude, item 80 round 8/10): Lemma WCOUP (R425): absolute Shapley sum <= total + 2 x (share lost by active gates when others switch on under the planted coupling); exact for AND remainders, factor 1.3-2.6 on OR/MAJ at n = 60. Single-gate flip probability equals the gate advantage, about rho(l) times a constant. Script experiments/s41/r1382_wcoup.py. PENDING AUDIT.
- Round 1383 (Claude, item 80 round 9/10): item 80 synthesis (Section 244). Lemma SUBS (R426): the WCOUP substitution loss grows roughly with the union of gate advantages (0.006 to 0.11 for D = 2 to 16 gates) while the true absolute Shapley sum equals the total and has no negative charges, so WCOUP is loose by up to 11x for saturated OR remainders. Script experiments/s41/r1383_subst_scaling.py. PENDING AUDIT.
- Round 1384 (Claude, item 80 closing round): pequalnp unchanged (4db4bf9); registry consistency checked. Lemma GCOUP (R427): the coupling bound holds for every coupling, but under the matched law a single clique gate's advantage cancels to second order while its flip probability stays first order (ratio up to 3.9e16), so coupling tools do not transfer to C1313/C1314. Item 80 CLOSED; item 81 ACTIVE 1385-1394. Script experiments/s41/r1384_matched_flip.py. PENDING AUDIT.
- Round 1385 (Claude, item 81 round 1/10): Lemma JH (R428): the Harris bound of R402 holds for every family; with Janson's inequality the advantage of an OR of clique indicators is at most g(l) e^(Delta/2) (or g(l) sqrt(Delta)), uniformly in the number of terms; verified at n = 60 with forced overlap. Script experiments/s41/r1385_janson_harris.py. PENDING AUDIT.
- Round 1386 (Claude, item 81 round 2/10): Janson constants confirmed. Lemma SM (R429): adv <= g(l)(1 + Delta/mu), independent of family size. Lemma CF: for clique families of a u-set (heavy overlap) the true advantage stays below g(l)/e and vanishes at saturation while JH and g sqrt(Delta) grow. Script experiments/s41/r1386_clique_family_adv.py. PENDING AUDIT.
- Round 1387 (Claude, item 81 round 3/10): Lemma MSF (R430): non-robust sunflowers have conditional petal mean below ln(1/beta), so unions of them have local overlap degree at most s_max ln(1/beta) plus cross overlap, and adv <= g(l)(1 + that), uniformly in the number of terms; Monte Carlo with up to 64 sunflowers confirms bounded overlap and adv <= JH. Script experiments/s41/r1387_sunflowers.py. PENDING AUDIT.
- Round 1388 (Claude, item 81 round 4/10): Lemma LOD (R431): for a non-robust kernel B, Janson gives mu_B < max(2 ln(1/beta), sqrt(2 Delta_B ln(1/beta))); recursing over kernel sizes loses exp(l) (F218), but extremal non-robust families have polylog local overlap (at most 1.2e5 at n = 2^64). New C1325. Script experiments/s41/r1388_local_overlap.py. PENDING AUDIT.
- Round 1389 (Claude, item 81 round 5/10): Lemma TRI (R432): plucked triangle families have local overlap below 3 ln(1/beta), so adv <= g(3)(1 + 3 ln(1/beta)) for them; for any l the top kernel level is controlled. Greedy plucking at n = 60 is degenerate (no intermediate plucks). Script experiments/s41/r1389_greedy_pluck.py. PENDING AUDIT.
- Round 1390 (Claude, item 81 round 6/10): Lemma L4 (R433): plucked 4-clique families have local overlap below 24 ln(1/beta)^2 + 4 ln(1/beta); for fixed l the bound is C_l ln(1/beta)^(l-2). A search over structured petal graphs finds edge-kernel masses only about 3.3 ln(1/beta), suggesting a linear bound (C1325'). Script experiments/s41/r1390_l4_kernels.py. PENDING AUDIT.
- Round 1391 (Claude, item 81 round 7/10): Proposition STARS (R434): a union of disjoint stars as petal graph gives a non-robust edge kernel with mass (1 - o(1)) ln(1/beta)^2 (exact), so the quadratic bound of L4 is tight and the linear conjecture C1325' is false (F219). New C1326: nested stars may give ln(1/beta)^(Theta(sqrt k)). Script experiments/s41/r1391_star_union.py. PENDING AUDIT.
- Round 1392 (Claude, item 81 round 8/10): Lemma GATE (R435): for families with a common kernel the advantage is at most the kernel's own lift plus the conditional advantage of the petals; the STARS family, with maximal local overlap, has advantage only about 0.01-0.035 g(4), so local overlap is the wrong quantity for C1324. New C1327. Script experiments/s41/r1392_stars_adv.py. PENDING AUDIT.
- Round 1393 (Claude, item 81 round 9/10): item 81 synthesis (Section 254). Lemma MK (R436): families with up to three distinct kernels have true advantage within the additive GATE sum, which is 20-60 times below g(4)/e. Script experiments/s41/r1393_multikernel.py. PENDING AUDIT.
- Round 1394 (Claude, item 81 closing round): pequalnp unchanged (4db4bf9); registry consistency checked. Lemma PIV (R437): the advantage of a monotone family is at most the weighted expected number of pivotal vertex sets, within 2x of the truth on triangle clique families and tighter than JH. Item 81 CLOSED; item 82 ACTIVE 1395-1404. Script experiments/s41/r1394_pivotal.py. PENDING AUDIT.
- Round 1395 (Claude, item 82 round 1/10): Lemma PAIR (R438): by Russo's formula the expected number of pivotal pairs of any OR of l-cliques is (1-p) dP/dp <= C(l,2)(1-p)P[A]/p, so the pair part of the PIV bound is at most the a = 2 term of g(l) for every family; STARS unions saturate as the number of kernels grows. Script experiments/s41/r1395_pivotal_pairs.py. PENDING AUDIT.
- Round 1396 (Claude, item 82 round 2/10): Lemma MIX (R439): the approximator advantage is the pivotal-pair term (no overlap factor) plus (1 + Delta/mu) times a part smaller by factors l(k/n)/p^2; at threshold density any local overlap up to about n^(1 - O(1/k)) is harmless. New C1329 (sub-polynomial overlap of plucked families), with vertex-budget support. Script experiments/s41/r1396_mix.py. PENDING AUDIT.
- Round 1397 (Claude, item 82 round 3/10): Proposition NS2 (R440): depth-2 nested stars attain the recursion cap ln(1/beta)^3 exactly but their overlap is only V^0.22..0.46 in the vertices they use, supporting C1329. F221: kernel-recursion and extension-counting caps separately cannot prove C1329. Script experiments/s41/r1397_nested_stars.py. PENDING AUDIT.
- Round 1398 (Claude, item 82 round 4/10): Lemma PIVG (R441): pivotal counting extends to non-monotone error events through minimal switching sets, and PAIR to ORs of monomials with at most m edges; on the R414 gate the propagated error has half the pivotal pairs of the gate, with pair part of the size of its differential charge. Script experiments/s41/r1398_gate_pivots.py. PENDING AUDIT.
- Round 1399 (Claude, item 82 round 5/10): Lemma TV (R442): under the planted coupling the telescoping charges satisfy sum |Delta_i| <= E[switches of a 0/1 sequence], at most 2 for one-directional replacements; the global budget becomes P[the clique switches some step], bounded by the distinct switching sets of all gate errors (C1331). Tested on OR-of-AND circuits (never more than 2 switches). Script experiments/s41/r1399_switches.py. PENDING AUDIT.
- Round 1400 (Claude, item 82 round 6/10): Lemma COVER (R443): under the planted coupling the approximation method is a covering argument, S >= (1 - 2eta - adv(A~))/kappa with kappa the per-gate covering capacity from PIVG; on a clique-detecting OR of chains (n = 16) the advantage equals the covered fraction of 4-sets. Script experiments/s41/r1400_cover.py. PENDING AUDIT.
- Round 1401 (Claude, item 82 round 7/10): Lemma CAP (R444): an approximated AND gate with constant input probabilities has covering capacity at least about [k]_2/[n]_2 (1-p)/p = n^(-2+o(1)) at threshold density, so the per-gate covering bound gives at most S of order n^2 (F222); superpolynomial bounds need cross-gate overlap of switching sets (C1331). Script experiments/s41/r1401_capacity.py. PENDING AUDIT.
- Round 1402 (Claude, item 82 round 8/10): Lemma DIST (R445): distinct switching-set mass of size a is at most C(k,a) for any circuit, and cubic-size triangle layers already reach about C(k,2)(1-p); measured overlap multiplicities are bounded (2.5 to 5.3 for pairs). F223: naive cross-gate covering (C1331) fails; new C1332 (propagation-weighted covering). Script experiments/s41/r1402_shared_switch.py. PENDING AUDIT.
- Round 1403 (Claude, item 82 round 9/10): Lemma PROP (R446): two-sided output-pivotal weighting in the exact shared-subclique circuit keeps a constant fraction 0.24 to 0.41 of the switching mass, flat in a and n. F224: propagation alone gives no decay; C1333 refines C1332. Notes audit run 101 (R443 two-sided repair, R444 OPEN GAP). Script experiments/s41/r1403_propagation.py. PENDING AUDIT.
- Round 1404 (Claude, item 82 closing round): pequalnp unchanged (4db4bf9). Lemma CON82 (R447): consistency record against audit run 101; F222 downgraded to heuristic (rests on R444 OPEN GAP); everything else independent of R444. Item 82 CLOSED (Section 265); item 83 ACTIVE (C1333 on small approximated circuits, Efron-Stein replacement for CAP). PENDING AUDIT.
- Round 1405 (Claude, item 83 round 1/10): Lemma DROP3 (R448): in the shared drop-three circuit only (l+1)-gates err, the responsible switching size concentrates at l+1, and the small-set channel decays like p^(j l - C(j,2)); measured exponents match (1.25/2.13/1.64 vs 1.5/2.0/1.6). C1334 refines C1333. Scripts experiments/s41/r1405_small_circuit.py, r1405b_conditioned.py. PENDING AUDIT.
- Round 1406 (Claude, item 83 round 2/10): Lemma CAPS (R449): in the CAP setting (inputs on with constant probability) the small switching sets do not decay (P[a <= l | switch] = 0.48 to 0.71, n = 16..40); F225; C1335 (dichotomy by input probability) replaces C1334. Script experiments/s41/r1406_cap_setting.py. PENDING AUDIT.
- Round 1407 (Claude, item 83 round 3/10): Lemma TWO-OFF (R450): switches of minimal size > l need two inputs off and have per-gate capacity at most C(d,2) L^2 4^l (k/n)^(l+1); the split is by switching size, not by gate type. C1336 (large-size share >= adv n^(-o(log n))) would give S >= n^(Omega(log n)) via COVER. PENDING AUDIT.
- Round 1408 (Claude, item 83 round 4/10): Lemma D2 (R451): depth-2 circuits with edge-disjoint inputs pay at most 2 rho* ln(1/beta) by small switches, independent of S, so C1336 holds for this class; failure point beyond depth 2 located (internal gates not tied to beta); C1337. Script experiments/s41/r1408_depth2.py. PENDING AUDIT.
- Round 1409 (Claude, item 83 round 5/10): Lemma D3 (R452): small-only output switches in read-once formulas cost a factor d_i per AND level; C1336 holds for read-once formulas up to depth about 4 log_2 n (fan-in 2); the obstruction for circuits is sharing (path multiplicity). Script experiments/s41/r1409_depth3.py. PENDING AUDIT.
- Round 1410 (Claude, item 83 round 6/10): Lemma SHARE (R453): with canonical charging, sharing above the leaves costs only the conditional witness count nu (outer fan-out free); data with fan-out up to 8 stay at ratio <= 0.56; remaining break: leaf sharing; C1338. Script experiments/s41/r1410_sharing.py. PENDING AUDIT.
- Round 1411 (Claude, item 83 round 7/10): Lemma LEAF (R454): leaf sharing costs only the shared-witness count nu_sh; double switches through one leaf are small (labeling of Sections 270-271 corrected); data ratio <= 0.58 with nu, nu_sh measured; remaining: overlapping supports (C1339). Script experiments/s41/r1411_leafshare.py. PENDING AUDIT.
- Round 1412 (Claude, item 83 round 8/10): Lemma GAMMA (R455): overlapping leaf supports cost gamma <= nu_g + Delta_fg/(P[f] P[g sw]); measured gamma 0.70-1.21, overlap decorrelates; hypothesis (L') of R454 removed; C1340. Script experiments/s41/r1412_gamma.py. PENDING AUDIT.
- Round 1413 (Claude, item 83 round 9/10): Lemma NU (nu <= 1 + mu + Delta/mu) and Lemma INF (small <= rho* gamma E[# on output-pivotal leaves], depth-free) (R456); F226: the product-of-levels ceiling grows geometrically with depth while the small part is flat; C1341 replaces C1340. Script experiments/s41/r1413_deep.py. PENDING AUDIT.
- Round 1414 (Claude, item 83 closing round): pequalnp unchanged (4db4bf9). Lemma CON83 (R457): records audit run 102; corrects the output step of R451-R455 (Janson: sum_j P[AND_j(X)] <= ln(1/beta) + Delta_W/2); R456 (INF) unaffected. Item 83 CLOSED (Section 275); item 84 ACTIVE (C1341). PENDING AUDIT.
- Round 1415 (Claude, item 84 round 1/10): Lemma EXP (R458): exact leaf-level pivotal expansion of adv, product form under vertex-disjoint supports via negative association; layered-circuit data: terms decay 8-15x per step in t; C1342. Script experiments/s41/r1415_expansion.py. PENDING AUDIT.
- Round 1416 (Claude, item 84 round 2/10): Lemma KILL (R459): expansion terms are rho*^t times minimal kill sets, at most W^t (1 - beta); the (S d)^t form is refuted by threshold circuits; F227: vertex-disjoint supports are vacuous for detection; C1343 replaces C1342; growth ratio N_2/N_1 about S^0.37 in data. Script experiments/s41/r1416_growth.py. PENDING AUDIT.
- Round 1417 (Claude, item 84 round 3/10): Lemma OVL (R460): overlapping-support KILL for edge-disjoint supports, gamma_A <= prod nu max R with R <= (n/(k - t l))^(overlap); measured gamma 0.2-0.4 / 1.1-1.5 / 3-4 for 0/1/2 shared vertices; C1344 (split at t = k/2). Script experiments/s41/r1417_gammaA.py. PENDING AUDIT.
- Round 1418 (Claude, item 84 round 4/10): Lemma CERT (R461): the trivial detector has W = C(k,l), needs at least C(k-2,l-2) switching leaves per switch, so its small-t part is exactly 0; approximators have W <= 1; C1345 (forced-overlap Razborov counting). Script experiments/s41/r1418_cert.py. PENDING AUDIT.
- Round 1419 (Claude, item 84 round 5/10): Lemma EXACT (R462): the cover detector refutes the generality of R461 (ii) (t = 1 switches); but for exact circuits small-t switches need a near-clique of X inside K (superpolynomially rare for k = ln n), and for erring circuits they are local false positives; C1346 unifies the two channels with the two halves of C1317. Script experiments/s41/r1419_exact.py. PENDING AUDIT.
- Round 1420 (Claude, item 84 round 6/10): Lemma FP (R463): the small-t channel is bounded by the approximator advantage by monotonicity (no loss), and that is (1 + Delta/mu) mu n^(-1.65..-1.97) at threshold density; C1346 (a) reduces to C1329; C1347 consolidates: C1341 <= C1329 + C1345. Script experiments/s41/r1420_falsepos.py. PENDING AUDIT.
- Round 1421 (Claude, item 84 round 7/10): Lemma RZ (R464): negative errors only at AND gates, split into X-side, small-switch and Razborov parts; the Razborov part with Erdős-Rado plucking gives S >= n^(0.44 k) at k = ln n; F228: the other parts cannot be charged per gate; C1348 (canonical-path statement). Script experiments/s41/r1421_razborov.py. PENDING AUDIT.
- Round 1422 (Claude, item 84 round 8/10): Lemma PATH (R465): small negative errors are losses, not false positives of C~; path restriction fails under conditioning; layered-circuit data: all missed switches paid by small/X-side errors; F229 (these switches are small-t, outside C1348); premise of C1348 made explicit. Script experiments/s41/r1422_path.py. PENDING AUDIT.
- Round 1423 (Claude, item 84 round 9/10): near-exact detectors: only 28-77 percent of missed forced-overlap switches carry a Razborov-size error on the canonical tree (F230: C1348 false as stated); C1349 (constant share suffices); Lemma SMALLC (R466): true-circuit small-t switches = near-cliques + local false positives. Script experiments/s41/r1423_nearexact.py. PENDING AUDIT.
- Round 1424 (Claude, item 84 closing round): pequalnp unchanged (4db4bf9). Lemma CON84 (R467): records audit run 103 and propagates the KILL repair to R460 (iii) and R461 (iii). Item 84 CLOSED (Section 285); item 85 ACTIVE (C1349). PENDING AUDIT.
- Round 1425 (Claude, item 85 round 1/10): Lemma CHAIN1 (R468): in the chain detector the single error on the tree of K is of Razborov size with probability 1 - p^2 + O(p^3) -> 0.98 at k = ln n; Monte Carlo with unique clique matches; F230 was caused by extra k-cliques at small n. Script experiments/s41/r1425_chain_first.py. PENDING AUDIT.
- Round 1426 (Claude, item 85 round 2/10): audit run 104 recorded and propagated (R462 (iii) polynomial; R466 (a), R468 (iv) restated; C1343, C1344 withdrawn); Lemma TREE (R469): exact enumeration over X-patterns inside K, Razborov-size error on the tree with probability 0.61-1.00, branching trees above the chain. Script experiments/s41/r1426_trees.py. PENDING AUDIT.
- Round 1427 (Claude, item 85 round 3/10): Lemma UNC (R470): uncovered-vertex bound for first discarded unions; adversarial OR-chain lowers the Razborov share (0.24-0.90, tending to 0) but is positive on almost every null graph; F231; C1350 (share under the null-side hypotheses) replaces C1349. Script experiments/s41/r1427_adversarial.py. PENDING AUDIT.
- Round 1428 (Claude, item 85 round 4/10): Lemma DENSE (R471): per-k-set detectors whose certificates omit d edges are present about p^(-d) times in a null graph; all r-window OR-chains fire on every sampled null graph; C1351 (near-exact per-k-set detectors carry the Razborov share). Script experiments/s41/r1428_tradeoff.py. PENDING AUDIT.
- Round 1429 (Claude, item 85 round 5/10): Lemma SHAPE (R472): for any monotone circuit adv <= (ln(1/beta) + Delta_F/2) max_F R_F, and R_F is n^(-Omega(1)) unless F contains K_k minus O(1) edges (exact shape table); the per-k-set assumption of C1351 is replaced by a certificate overlap condition (C1352). Script experiments/s41/r1429_shapes.py. PENDING AUDIT.
- Round 1430 (Claude, item 85 round 6/10): Lemma CORE (R473): grouping by near-clique core removes the pendant-type overlap; core events at threshold density have Delta/mu^2 = 10^(-15)..10^(-300); accepting all 1-cores fires on the null with probability >= 0.9998; C1353. Script experiments/s41/r1430_cores.py. PENDING AUDIT.
- Round 1431 (Claude, item 85 round 7/10): Lemma ONE (R474): every certificate tree has a first discarded union, of Razborov size with probability >= 1 - 3p^2 - o(1) (0.94 at k = ln n) for single-candidate leaves, any tree shape; F232 (exponential product bound false, chain); C1354. Script experiments/s41/r1431_one.py. PENDING AUDIT.
- Round 1432 (Claude, item 85 round 8/10): Lemma CAND (R475): a leaf with E[N(K)] >= 1 has mu >= 1/N* = 10^50..10^3322 and is off in X with probability <= (1 + Delta/mu)/mu; since N(K) is independent of X, the multiple-candidate share loss is at most sum E[C(N(K),2)] (1 + Delta/mu)/mu; C1355. Script experiments/s41/r1432_cand.py. PENDING AUDIT.
- Round 1433 (Claude, item 85 round 9/10): Lemma XS (R476): inside-K X-side errors have probability <= p^(C(L2-2,2)+3) (10^(-162) and smaller); choosing the certificate tree on E(K) alone makes the remaining X-side term E_K[sum q_g] over tree gates; combined share bound; C1356. Script experiments/s41/r1433_xside.py. PENDING AUDIT.
- Round 1434 (Claude, item 85 closing round): pequalnp unchanged (4db4bf9). Audit run 105 recorded (positive plucking errors unpriced: n^(0.44 k) -> n^(c sqrt k)). Lemma CHAIN85 (R477): the conditional chain with hypotheses H1-H6. Item 85 CLOSED (Section 295); item 86 ACTIVE. PENDING AUDIT.
- Round 1435 (Claude, item 86 round 1/10): Lemma LOCAL (R478): for vertex-local detectors the null-side error sum on T(K) equals sum p^|E(H)| over first discarded unions (<= 0.13 computed) and there are no positive plucking errors; such detectors are large by counting; C1357 isolates mixing gates. Script experiments/s41/r1435_qsum.py. PENDING AUDIT.
- Round 1436 (Claude, item 86 round 2/10): Lemma MIX0 (R479): mixing gates above the discard level have no terms or errors; a single vertex-local branch above L2 drives the share; hub detector share >= 0.94 at p = 0.14; no mixing counterexample to C1357 found; C1358. Script experiments/s41/r1436_hub.py. PENDING AUDIT.
- Round 1437 (Claude, item 86 round 3/10): Lemma CUT (R480): an approximation-free counting argument: every detected clique has a certificate cut of gates that must be on in the null graph unless they are many; S >= beta P[detected]/((1 + D) N*), about n^(0.18 k) at s = k/4 under bounded overlap D; C1359. Script experiments/s41/r1437_cut.py. PENDING AUDIT.
- Round 1438 (Claude, item 86 round 4/10): Lemma CORECUT (R481): cut gates cost min(m [k]_c/[n]_c, (1 + D) N*); constant cores give polynomial bounds, sqrt(k) cores n^(Omega(sqrt k)), linear cores or spread families n^(Omega(k)); the needed dichotomy is the ALWZ spread lemma; C1360. Script experiments/s41/r1438_corecut.py. PENDING AUDIT.
- Round 1439 (Claude, item 86 round 5/10): Lemma SPREAD (R482): spread-to-Janson translation for clique families; the needed spread is about n^(u/k) (n^0.20..n^0.49), far below the maximal n/u; the open quantity is the number of pieces in the core decomposition (C1361). Script experiments/s41/r1439_spread.py. PENDING AUDIT.
- Round 1440 (Claude, item 86 round 6/10): Lemma PIECES (R483): a gate made of any number of sunflowers with core size c contributes at most N*_c/(e q); F233: anchored cut gates (constant core size) limit single-level cut arguments to polynomial bounds; C1362 (multi-level). Script experiments/s41/r1440_anchor.py. PENDING AUDIT.
- Round 1441 (Claude, item 86 round 7/10): Lemma ANCHOR (R484): core growth under AND of anchored gates, mixing priced by PIECES, strict doubling false for coinciding anchors (F234); conditional anchor recursion gives about n^(k/4); C1363. Script experiments/s41/r1441_anchor_rec.py. PENDING AUDIT.
- Round 1442 (Claude, item 86 round 8/10): literature calibration (R485): the conditional n^(k/4) of the anchor recursion is Rossman's tight average-case monotone bound for k-Clique; C1356-C1363 restate parts of a known theorem for constant k; F235. PENDING AUDIT.
- Round 1443 (Claude, item 86 round 9/10): uniformity in k also covered by Cavalar-Kumar-Rossman (n^(Omega(k)) for k <= n^(1/3-o(1))); monotonicity audit of items 82-86 (all circuit steps monotone, random-graph estimates reusable); slice bridge recorded (R486); F236; item 87 proposal drafted. PENDING AUDIT.
- Round 1444 (Claude, item 86 closing round): pequalnp unchanged (4db4bf9); consistency of R462-R486, F233-F236 confirmed; item 86 summary (Section 305); R487 SLICE-BREAK with computation r1444_slice.py; item 86 CLOSED, item 87 opened. PENDING AUDIT.
- Round 1445 (Claude, item 87 round 1/10): R488 MIXED-RATIO with exact computation r1445_mixed.py; correct mixed-certificate cost factor exp(nu C(k,2)/(M-f-C(k,2))) replaces the proposed (1-p)^(-nu); C1365 opened. PENDING AUDIT.
- Round 1446 (Claude, item 87 round 2/10): R489 MIXED-OVERLAP with exact computation r1446_overlap.py; mixed cut inequality stated; the slice cost moves to the null Janson term; C1366 opened. PENDING AUDIT.
- Round 1447 (Claude, item 87 round 3/10): R490 CORE-COND with exact computation r1447_core.py (theta_F; core conditioning removes the null blow-up); C1366 reduced to C1367. PENDING AUDIT.
- Round 1448 (Claude, item 87 round 4/10): R491 MIXED-JANSON with exact checks r1448_janson.py; C1367 answered (polynomial null-side loss); C1368 opened as the sharpened form of C1365. PENDING AUDIT.
- Round 1449 (Claude, item 87 round 5/10): R492 PER-GATE-CAP with Monte Carlo r1449_triangle.py; F237 (additive slice counting capped at n^(3/2+o(1))); C1368 vacuous; C1369 opened. PENDING AUDIT.
- Round 1450 (Claude, item 87 round 6/10): R493 SLICE-LITERAL-ERROR with computation r1450_approx.py; F238 (approximation method breaks at the first threshold literal); C1370 opened. PENDING AUDIT.
- Round 1451 (Claude, item 87 round 7/10): R494 CLASS-TEST with computation r1451_dnf.py; F239 (natural non-monotone approximator classes fail C1370); C1370 recast as a non-natural requirement. PENDING AUDIT.
- Round 1452 (Claude, item 87 round 8/10): R495 STRETCH-IDENTITY / SELF-NATURAL with computation r1452_stretch.py; web literature map (planted clique as cryptographic assumption, hardness magnification and the locality barrier); item 88 input. PENDING AUDIT.
- Round 1453 (Claude, item 87 round 9/10): R496 PARAM-CHECK with computation r1453_params.py; R495 (iii) corrected (F240); C1371 refined (magnification must relate different threshold constants). PENDING AUDIT.
- Round 1454 (Claude, item 87 closing round): pequalnp unchanged (4db4bf9); consistency of R487-R496, F237-F240, C1364-C1371 confirmed; item 87 summary (Section 315); R497 SHRINK-POLY; F241; item 87 CLOSED; item 88 opened (GF(2) low-degree correlation). PENDING AUDIT.
- Round 1455 (Claude, item 88 round 1/10): R498 GF2-BIAS with exact computation r1455_gf2.py; F242 (degree route impossible at k = Theta(log n)); item 88 redirected to k = n^delta (C1373). PENDING AUDIT.
- Round 1456 (Claude, item 88 round 2/10): R499 STAR-BIAS with computation r1456_stars.py; literature search on AC0 / AC0[parity] lower bounds for (planted) clique recorded. PENDING AUDIT.
- Round 1457 (Claude, item 88 round 3/10): R500 GF2-OBSTRUCTION with exact computation r1457_deg.py; F243 (Fourier-norm route to C1373 void); C1374 opened. PENDING AUDIT.
- Round 1458 (Claude, item 88 round 4/10): R501 LOW-RANK with exact computation r1458_maxdelta.py; C1374 reduced to its high-rank case C1375. PENDING AUDIT.
- Round 1459 (Claude, item 88 round 5/10): R502 WITNESS with exact computation r1459_quadbias.py; C1376 (p-biased rank-bias bound) opened. PENDING AUDIT.
- Round 1460 (Claude, item 88 round 6/10): R503 COUPLING with computations r1460_coupling.py and r1460_step.py; C1376 reduced to C1377 (pivot existence). PENDING AUDIT.
- Round 1461 (Claude, item 88 round 7/10): R504 NO-FILL with exhaustive computations r1461_pivot.py and r1461_nf.py; C1376/C1377 proved for NF matrices; C1378 opened. PENDING AUDIT.
- Round 1462 (Claude, item 88 round 8/10): R505 CERTIFY with computation r1462_reduce.py; C1378 reduced to C1379 (nonsingular matrices without NF certificate). PENDING AUDIT.
- Round 1463 (Claude, item 88 round 9/10): R506 QUAD-CLOSE with computation r1463_gap.py; quadratic case of C1373 reduced asymptotically to C1377. PENDING AUDIT.
- Round 1464 (Claude, item 88 closing round): pequalnp unchanged (4db4bf9); consistency of R498-R506, F242-F243, C1372-C1379 confirmed; item 88 summary (Section 325); R507 SMALL-Q; item 88 CLOSED; item 89 opened. PENDING AUDIT.
- Round 1465 (Claude, item 89 round 1/10): R508 INTERP with computation r1465_interp.py; C1381 opened (monotonicity of the normalized exponent implies C1377). PENDING AUDIT.
- Round 1466 (Claude, item 89 round 2/10): R509 DOMINATE with computation r1466_dom.py; C1382 opened. PENDING AUDIT.
- Round 1467 (Claude, item 89 round 3/10): R510 RECURSE with computation r1467_recur.py; C1383 opened. PENDING AUDIT.
- Round 1468 (Claude, item 89 round 4/10): R511 INJECT / BIASED-VDC with computations r1468_inject.py and r1468_cubic.py; C1384 opened; cubic step started. PENDING AUDIT.
- Round 1469 (Claude, item 89 round 5/10): R512 CUBIC-BOUND with computation r1469_cubicbound.py; first unconditional bias bound for cubic forms under p-biased measures. PENDING AUDIT.
- Round 1470 (Claude, item 89 round 6/10): R513 ACTIVATION with exact computation r1470_planted_cubic.py on K_6; C1385 opened. PENDING AUDIT.
- Round 1471 (Claude, item 89 round 7/10): R514 RESPONSE with computation r1471_response.py; F244; C1386 opened. PENDING AUDIT.
- Round 1472 (Claude, item 89 round 8/10): R515 CANON with computation r1472_canon.py; C1387 opened. PENDING AUDIT.
- Round 1473 (Claude, item 89 round 9/10): R516 HALL-CHECK with computation r1473_hall.py; item 89 closing inputs prepared. PENDING AUDIT.
- Round 1474 (Claude, item 89 closing round): pequalnp unchanged (4db4bf9); consistency of R507-R516, C1380-C1387 confirmed; audit run 110 recorded (R517); item 89 summary (Section 335); item 89 CLOSED; item 90 opened. PENDING AUDIT.
- Round 1475 (Claude, item 90 round 1/10): R518 BAD-CHAR with computation r1475_symp.py. PENDING AUDIT.
- Round 1476 (Claude, item 90 round 2/10): R519 SLOT-CHAR with computation r1476_slot.py. PENDING AUDIT.
- Round 1477 (Claude, item 90 round 3/10): R520 LEVEL-CHAR with computation r1477_level.py. PENDING AUDIT.
- Round 1478 (Claude, item 90 round 4/10): R521 INDEG with computation r1478_indeg.py; C1388 opened. PENDING AUDIT.
- Round 1479 (Claude, item 90 round 5/10): R522 PIVOT-CE with computations r1479_search.py, r1479_hall9.py, r1479_ce.py; F245 (C1387 for the min-degree rule and C1388 (a) false). PENDING AUDIT.
- Round 1480 (Claude, item 90 round 6/10): R523 MIN-FILL with computation r1480_rules.py; C1389 opened. PENDING AUDIT.
- Round 1481 (Claude, item 90 round 7/10): R524 REC-SLACK with computation r1481_minfill.py; F246 (exact-weight injection route fails for min-degree and min-fill rules); C1390 opened. PENDING AUDIT.
- Round 1482 (Claude, item 90 round 8/10): audit run 111 recorded; R525 REC-ADV with computation r1482_recadv.py. PENDING AUDIT.
- Round 1483 (Claude, item 90 round 9/10): R526 SELF-VDC with computations r1483_cubicvdc.py and r1483_seeded.py; C1391 opened. PENDING AUDIT.
- Round 1484 (Claude, item 90 closing round): pequalnp unchanged (4db4bf9); consistency of R518-R526, F245-F246, C1388-C1391 confirmed; R527 AVG-REC with computation r1484_avg.py; item 90 summary (Section 345); item 90 CLOSED; item 91 opened. PENDING AUDIT.
- Round 1485 (Claude, item 91 round 1/10): R528 DOUBLE-COUNT with computation r1485_perU.py; F247. PENDING AUDIT.
- Round 1486 (Claude, item 91 round 2/10): R529 T-CERT with computation r1486_tcoef.py; C1393 opened. PENDING AUDIT.
- Round 1487 (Claude, item 91 round 3/10): R530 C1393-EXH (compiled exhaustive check on 7 vertices). PENDING AUDIT.
- Round 1488 (Claude, item 91 round 4/10): R531 CLOSED-FORM with computation r1488_closed.c; C1394 opened. PENDING AUDIT.
- Round 1489 (Claude, item 91 round 5/10): audit run 112 recorded; R532 LOCAL-HALL with computations r1489_map.c, r1489_map2.c; F248; C1395 opened. PENDING AUDIT.
- Round 1490 (Claude, item 91 round 6/10): R533 PER-U-FRAC; per-U counts b(U) <= 2, I(U) >= 4, max fractional load 3/4 for N <= 6; C1396 stated; N = 7 C1395 run started in background.
- Round 1491 (Claude, item 91 round 7/10): R534 DROP-OMEGA lemma proved; C1395 verified for N = 7; F249 (b(U) <= 2 false, k disjoint P4 give b = k); C1396 revised to I >= 3b plus load <= 1 (load exactly 1 at N = 7).
- Round 1492 (Claude, item 91 round 8/10): R535 N8-SPLIT; F250 (local Hall C1395 fails at N = 8, 9 of 20000 samples); F251 (uniform load unbounded, star family k/4); C1394 holds on all 20000 samples; C1396 retired.
- Round 1493 (Claude, item 91 round 9/10): R536 EXT-HALL (one outside vertex fixes all local Hall failures in samples) and J1-FORM lemma; C1394 on sparse samples; C1397 stated.
- Round 1494 (Claude, item 91 round 10/10): R537 J1-CENSUS with star-image lemma; F253 (star bound fails from N = 6); pequalnp unchanged (4db4bf9); item 91 closed (Section 356); item 92 opened.
- Round 1495 (Claude, item 92 round 1/10): R538 N8-EXHAUST (C1376 for order <= 8) and J1-STARSHAPE; C1398; F254 (leaf bound fails).
- Round 1496 (Claude, item 92 round 2/10): R539 N9-EXHAUST (C1376 for order <= 9) and ONE-SWAP Hall at j = 1 for N <= 8; C1399; F255.
- Round 1497 (Claude, item 92 round 3/10): R540 ONE-SWAP-ALL (Hall for all j, N <= 9); two-candidate lemma at j = 1; C1400; F256 (degree criterion insufficient).
- Round 1498 (Claude, item 92 round 4/10): R541 GIRTH5; F257 (C1400, C1394 false at N = 10); F258 (C1393 false at N = 12, uniform C1392 false at N = 14, 16); C1377 survives on the counterexamples.
- Round 1499 (Claude, item 92 round 5/10): R542 PIVOT-LP; minimal-key pivots and single-pivot certificates up to 16 vertices and N <= 7; F259 (no pivot distribution works on two girth-5 graphs with 19, 20 vertices); C1382, C1377 still hold there.
- Round 1500 (Claude, item 92 round 6/10): R543 EXPAND (exact q^2 term of the recursion) and TWO-STEP (pivot pairs repair both F259 graphs); C1401.
- Round 1501 (Claude, item 92 round 7/10): R544 MIXED-PIVOT proves C1382, hence C1377 and C1376 for all quadratic forms (pending audit); Lemma GOOD-EDGE; F260 (fixed-k Schur recursions fail on dense girth-5 graphs).
- Round 1502 (Claude, item 92 round 8/10): R545 QUAD-THM (assembled quadratic case of C1373) and CUBIC-NU; C1402.
- Round 1503 (Claude, item 92 round 9/10): R546 CUBIC-TESTS; F262 (C1402 false at s = 1 on K_6); C1402 revised to s <= 1/2; C1403 (with quadratic perturbation).
- Round 1504 (Claude, item 92 round 10/10): R547 CUBIC-REDUCE; F263; C1404; pequalnp unchanged (4db4bf9); item 92 closed (Section 367); item 93 opened.
- Round 1505 (Claude, item 93 round 1/10): R548 SHIFT reduction and computation; C1405; F264 (some pivots and the minimum-degree rule fail).
- Round 1506 (Claude, item 93 round 2/10): R549 PIVOT-RULES; F265 (C1405 fails for every pivot of one cubic; C1404 still holds); main parts of r1502-r1506 scripts guarded by __main__.
- Round 1507 (Claude, item 93 round 3/10): R550 E3-COUNTER; F266 (C1404 false: e3 on 4 variables); C1406; planted-side assessment.
- Round 1508 (Claude, item 93 round 4/10): R551 Deletion Lemma and deletion-injection tests for C1406.
- Round 1509 (Claude, item 93 round 5/10): R552 ONE-MONOMIAL proved; canonical multi-deletion tested on structured e3-block cubics; F268.
- Round 1510 (Claude, item 93 round 6/10): R553 fibre reduction; F269 (Deletion-Lemma relaxation insufficient); C1407 (pure fibre bound).
- Round 1511 (Claude, item 93 round 7/10): R554 NU2-EXHAUST (C1407 at nu = 2, 136.7 million cases); F270 (naive induction charging fails).
- Round 1512 (Claude, item 93 round 8/10): R555 BIAS-FORM; F271 (domination false at j = 2, 6-variable cubic); C1409 (bias form) survives adversarial search.
- Round 1513 (Claude, item 93 round 9/10): R556 NU2-BIAS (C1409 exhaustive at nu = 2); F272.
- Round 1514 (Claude, item 93 round 10/10): R557 NU2-CERT (exact for all s); pequalnp unchanged (4db4bf9); item 93 closed (Section 378); item 94 opened.
- Round 1515 (Claude, item 94 round 1/10): R558 JUNTA-VDC and heterogeneous R544 (planted side for cubics).
- Round 1516 (Claude, item 94 round 2/10): R559 TRIRANK and LOW-RANK-CUBIC; dichotomy for cubics; C1410.
- Round 1517 (Claude, item 94 round 3/10): R560 KRON and TRI-PLANT (conditional on C1411).
- Round 1518 (Claude, item 94 round 4/10): R561 BLOCK lemma and kernel statistics; F273 (elementary rank bounds only n log n); C1412.
- Round 1519 (Claude, item 94 round 5/10): R562 TRI-UNCOND: unconditional planted bound for triangle parity via a second van der Corput step.
- Round 1520 (Claude, item 94 round 6/10): R563 SUPPORT-RANK (general cubic planted reduction); C1413.
- Round 1521 (Claude, item 94 round 7/10): R564 CUBIC-BIAS, PLANT-BIAS, DECOMP; cubic case of C1373 reduced to C1413 without J_*.
- Round 1522 (Claude, item 94 round 8/10): R565 INDUCED-FAMILY; C1414; F274.
- Round 1523 (Claude, item 94 round 9/10): R566 MULTI-STAR; C1415.
- Round 1524 (Claude, item 94 round 10/10): R567 SIGMA-SCALING; pequalnp unchanged (4db4bf9); item 94 closed (Section 389); item 95 opened.
- Round 1525 (Claude, item 95 round 1/10): R568 DEG-D-BIAS; F275 (degree limit log2 N).
- Round 1526 (Claude, item 95 round 2/10): R569 DEG-D-PLANT and conditional AC0[parity] corollary; F276 (principal block weak at high degree).
- Round 1527 (Claude, item 95 round 3/10): R570, new file proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md (self-contained degree-2/3 write-up, audit notes applied, triangle corollary using only R511 (ii)); Section 392.
- Round 1528 (Claude, item 95 round 4/10): R571 STS-SIGMA, F277, C1416; Section 393.
- Round 1529 (Claude, item 95 round 5/10): R572 COSET-BLOCK and STS-BIAS (superpolynomial bias and planted bound for STS cubics), F278 (first-moment proof of C1416 fails); Section 394.
- Round 1530 (Claude, item 95 round 6/10): R573 BLOCK-BIAS, COUPLING-D, LOW-R3, R3-REDUCTION; C1417; Section 395.
- Round 1531 (Claude, item 95 round 7/10): R574 SPARSE-VDC (any degree, planted without loss) and TRI-GROUP (triangle parity adv <= 0.1 for n - k >= 295); degree-d R3-REDUCTION; Section 396.
- Round 1532 (Claude, item 95 round 8/10): R575 TRI-QUAD (triangle parity advantage exp(-Omega((n - k)^2))); SPARSE-VDC tested on STS and random cubics; Section 397.
- Round 1533 (Claude, item 95 round 9/10): R576 (4-clique parity under SPARSE-VDC: rank M[S,S]/|S| -> 0.91 at n = 110), DET-ENTRY, F281, C1420; Section 398.
- Round 1534 (Claude, item 95 round 10/10): R577 item 95 summary (Section 399), write-up Section 7 (SPARSE-VDC, TRI-QUAD); item 95 closed, item 96 opened (1535-1544); pequalnp unchanged at 4db4bf9.
- Round 1535 (Claude, item 96 round 1/10): R578 K4-STAR (4-clique parity adv <= 0.1 for n - k >= 3718, rigorous, linear rate), F282 (why stars give only a linear rate; girth-5 plan); Section 400.
- Round 1536 (Claude, item 96 round 2/10): R579 K4-PLANE (4-clique parity adv exp(-Omega((n - k)^(3/2)))), F283 (C4-free free graphs cap the exponent at 3/2); Section 401.
- Round 1537 (Claude, item 96 round 3/10): R580 KS-STAR (s-clique parity adv exp(-c_s n), loss 2^(s-3) instead of 2^(C(s,2)-2)), BIASED-SZ, C1423; Section 402.
- Round 1538 (Claude, item 96 round 4/10): R581 CLIQUE-PACK (C1423 proved), KS-GROW (clique family to degree Theta((log n)^2) unconditionally), ROW-ESCAPE; F285 (survival obstruction for high degree), C1425 (pattern H parities); Section 403.
- Round 1539 (Claude, item 96 round 5/10): R582 JOIN-PATTERN (H-count parity for H = K_2 join G_1, adv exp(-c_H n), depth |H| - 3), LEADING-VARIABLE; F286 (symmetrization gives no reduction); Section 404.
- Round 1540 (Claude, item 96 round 6/10): R583 MM-WITNESS (clean matrix-multiplication witness of size w gives exp(-Omega(w^2))), STS witness of size N^(1/3); F287 (random cubics have no such witness); C1426; Section 405.
- Round 1541 (Claude, item 96 round 7/10): R584 RANK-DELETION (planted <= E_K 2^(L_K/2) null), LOCAL (adv <= |W| C(k,2)/N), computation of planted/null ratios; F288; C1427; Section 406.
- Round 1542 (Claude, item 96 round 8/10): R585 AVG-DELETION (planted loss 2^(O(k^2)), reduction of the planted half to a null statement), C1428, write-up Section 8 (R578-R585); Section 407.
- Round 1543 (Claude, item 96 round 9/10): R586 SPLIT-PIVOT (sparse functional bounded by a dense-block, sparse-direction functional via MIXED-PIVOT), XOR-AMPLIFY, C1429; Section 408.
- Round 1544 (Claude, item 96 round 10/10): R587 item 96 summary (Section 409), write-up Section 9; item 96 closed, item 97 opened (1545-1554); pequalnp unchanged at 4db4bf9.
- Round 1545 (Claude, item 97 round 1/10): R588 BIAS-COMPARE (biased-direction functional controls the uniform one), C1429 proved for full coordinates; F289 (partitioned case needs a partial U^3 inverse), C1430; Section 410.
- Round 1546 (Claude, item 97 round 2/10): R589 DIRECT-NULL (null side equivalent to the null half of C1417), restricted-bias computation; F290; Section 411.
- Round 1547 (Claude, item 97 round 3/10): R590 R3-CORR and PIVOT-SUM (C1417 null half for pivot sums), F291 (general regularity route), C1431; Section 412.
- Round 1548 (Claude, item 97 round 4/10): R591 GENERAL-PIVOT (remainder terms handled by conditioning; subspace-averaged rank bound), F292 (rank-independence fails for sparse cubics), C1432; Section 413.
- Round 1549 (Claude, item 97 round 5/10): R592 WEIGHT-AVERAGE and PIVOT-BIAS (null and planted bias bounded by a pivot rank functional without squaring; rank-weight cubics done), computation of rank-weight ratios; C1433; Section 414.
- Round 1550 (Claude, item 97 round 6/10): R593 PIVOT-BOGOLYUBOV and COMPRESSION-DECOMP; C1434 (bounded-rank alternating spaces over F2), C1435 (gluing); Section 415.
- Round 1551 (Claude, item 97 round 7/10): R594 PIVOT-KL-TRI (tripartite pivot parts of a biased cubic have bounded r3; C1434 bypassed), F293 (maximal-rank iteration over F2 and the doubling trick fail), C1435 made precise; Section 416.
- Round 1552 (Claude, item 97 round 8/10): R595 RAINBOW and exact check of the R594 identity; F294 (exact gluing fails); C1436; Section 417.
- Round 1553 (Claude, item 97 round 9/10): R596 U3-FIX-INVARIANCE, INVERSE-COMPARE (Lambda_rho <= Lambda_(1/2)^kappa), bias chain to partial U^3 norms, exact check; C1437; Section 418.
- Round 1554 (Claude, item 97 round 10/10): R597 item 97 summary (Section 419), write-up Section 10; item 97 closed, item 98 opened (1555-1564); pequalnp unchanged at 4db4bf9.
- Round 1555 (Claude, item 98 round 1/10): R598 SPARSE-CUBIC (|bias| <= (1 - q^3/4)^t for 3-separated pivots), LOCAL-QUAD, cubic case of C1373 for coordinate degree <= n^(1/2 - delta - eps); amendment of R592; exact check; F295; Section 420.
- Round 1556 (Claude, item 98 round 2/10): R599 PRIVATE-RANK and PRIVATE-PIVOT (t >= w/(3e Delta), planted loss C(k,2)); cubic case of C1373 for primal degree <= n^(2 - 4 delta - eps); exact check; F296; Section 421.
- Round 1557 (Claude, item 98 round 3/10): R600 INDUCED-MATCHING and THREE-EDGE (all 3-edge subgraph-count parities, including the very dense P_4, P_3 + K_2 and 3K_2, have planted advantage exp(-Omega(n - k))); exact identity check; F297; Section 422.
- Round 1558 (Claude, item 98 round 4/10): R601 RANDOM-DENSE (random cubics of density rho >= N^(-1+eps) have adv exp(-Omega(N)) with probability 1 - exp(-Omega(N))), STS induced matching computation, C1438; F298; Section 423.
- Round 1559 (Claude, item 98 round 5/10): R602 TENSOR-POWER and CONV-CUBIC (convolution cubic settled via tricoloured sum-free sets of size (2^r)^0.646), candidate search for exceptional cubics (none found); F299; Section 424.
- Round 1560 (Claude, item 98 round 6/10): R603 INDUCED-DELETION, CODEGREE-INDUCED, LINEAR-INDUCED; adversarial test refutes C1439 (random cubics: arank >= N/2, nu_ind = O(sqrt(log N))); F300; C1440; Section 425.
- Round 1561 (Claude, item 98 round 7/10): R604 PRIVATE-PAIR-RANK and RANK-SPAN (partial C1440, intrinsic rank-metric form of branch II), joint distribution of nu_ind and the SPARSE-VDC quantity at N = 9; F301; C1441; Section 426.
- Round 1562 (Claude, item 98 round 8/10): item (c): R605 CYCLE-FLAT reduces C1420 (s = 4, exponent n^2) to the flattening rank of a random 4-cycle tensor (C1442), sampled ranks m = 4..12; F302; Section 427.
- Round 1563 (Claude, item 98 round 9/10): WRITEUP_LOWDEG_PLANTED_CLAUDE Section 11 (R598-R605 summary); R606 FLAT-LINEAR (partial C1442); F303; Section 428.
- Round 1564 (Claude, item 98 round 10/10): pequalnp recheck (FETCH_HEAD = 4db4bf9, unchanged); R607 FLAT-LEVEL; F304; C1443; Section 429 item 98 summary; item 98 closed, item 99 opened.
- Round 1565 (Claude, item 99 round 1/10): R608 LIVE-PIVOT; F305 refutes C1443 as stated (first block vanishes with probability >= 1 - 3q/4); C1444 replaces C1443; per-block pivot data for m = 6, 8; Section 430.
- Round 1566 (Claude, item 99 round 2/10): item (b): R609 TRACE-CUBIC (explicit deterministic dense cubic satisfying the rank-metric branch of C1441, bias exp(-c (qN)^(1/2))); F306; C1445; Section 431.
- Round 1567 (Claude, item 99 round 3/10): R610 CODE-CUBIC (C1445 proved with planted version; deterministic dense cubics with bias exp(-c N) via good codes); F307; C1446; Section 432.
- Round 1568 (Claude, item 99 round 4/10): R611 ROW-BLOCK (independent row blocks, each of rank >= c m except 2^(-c m)); C1447 (dispersion) implies C1442; F308; exact and sampled rank distributions m = 4..6; Section 433.
- Round 1569 (Claude, item 99 round 5/10): R612 EXP-MOMENT (the fixed blocks disappear; C1442 reduced to the first-moment count C1448 over Lambda in F2^(A x D)); F309; exact checks m = 2, 3; Section 434.
- Round 1570 (Claude, item 99 round 6/10): R613 COLUMN-FACTORIZATION (C1448 reduced to the one-column statement C1449); Monte Carlo of phi for dense and one-row Lambda, m = 4..10; Section 435.
- Round 1571 (Claude, item 99 round 7/10): R614 HYPERCUBE and DIAG-PIVOT; C1449 reduced to the density statement C1450; F311 (min-rank code version false); Monte Carlo of low-rank densities m = 6..12; Section 436.
- Round 1572 (Claude, item 99 round 8/10): R615 planted versions of PRIVATE-PAIR-RANK and of the whole CYCLE-FLAT chain (m -> m - k); F312; Section 437.
- Round 1573 (Claude, item 99 round 9/10): WRITEUP_LOWDEG_PLANTED_CLAUDE Section 12 (R607-R615); R616 computation of C1450 at planted parameters; F313; C1451; Section 438.
- Round 1574 (Claude, item 99 round 10/10): pequalnp recheck (FETCH_HEAD = 4db4bf9, unchanged); R617 rank-growth computation for C1451; F314; Section 439 item 99 summary; item 99 closed, item 100 opened.
- Round 1575 (Claude, item 100 round 1/10): R618 MASKED-RANDOM-RANK and G_L-Markov reduction (C1451 reduced to the 0/1-pattern statement C1452); F315; Section 440.
- Round 1576 (Claude, item 100 round 2/10): R619 PATTERN-DENSE: C1452 proved for p > 1 - 2^(-1/2), giving the 4-clique parity bound exp(-c n^2) for p in (0.293, 1/2] through the chain R605-R618 (pending audit); F316 (threshold; planted p = e^-2 not covered); Section 441.
- Round 1577 (Claude, item 100 round 3/10): R620 BILINEAR-LIGHT proves C1453; with R605-R619 this gives the 4-clique parity bound exp(-c n^2) for every fixed p in (0, 1/2], including the planted value p = e^-2 (pending audit of the chain); F317; Section 442.
- Round 1578 (Claude, item 100 round 4/10): R621 end-to-end Monte Carlo of the CYCLE-FLAT exponent (m up to 24) and FIVE-FLAT (5-clique parity flattening = 4-cycle with an apex); F318; C1455; Section 443.
- Round 1579 (Claude, item 100 round 5/10): R622 AFFINE-EXP-MOMENT and CROSS-SUPPORT for the 5-clique flattening; F319; C1456; Section 444.
- Round 1580 (Claude, item 100 round 6/10): design computation for the 5-clique flattening; F320 (leakage cannot be removed by choosing free cross-edge classes; apex sums are intrinsic); C1457; Section 445.
- Round 1581 (Claude, item 100 round 7/10): R623 RESTRICTED-ARANK (branch II = inheritance of analytic rank under random restriction) and PRODUCT-CUBIC (random product cubics have bias exp(-c N)); C1458; F321; Section 446.
- Round 1582 (Claude, item 100 round 8/10): R624 DIAGONAL-EXACT and restricted analytic-rank rates; precise C1458 (arank^(q) >= c arank for every cubic), which would settle the cubic case of C1373 with LOW-R3; F322; Section 447.
- Round 1583 (Claude, item 100 round 9/10): WRITEUP_LOWDEG_PLANTED_CLAUDE Section 13; R625 adversarial search for C1458 (minimum ratio attained by disjoint monomials); C1459; F323; Section 448.
- Round 1584 (Claude, item 100 round 10/10): pequalnp recheck (FETCH_HEAD = 4db4bf9, unchanged); R626 BLOCK-ARANK (2^(-arank(z x^T A y)) = 1/8 + (7/8) 4^(-rank A)) and sharp C1459 for block-disjoint cubics at q <= 0.7; F324; Section 449 item 100 summary; item 100 closed, item 101 opened.
- Round 1585 (Claude, item 101 round 1/10): proofs/S4_CHAIN_CLAUDE.md (R627), the self-contained audit-support proof of the 4-clique parity bound exp(-c n^2) for every fixed p, null and planted; F325; Section 450.
- Round 1586 (Claude, item 101 round 2/10): R628 BIASED-ARANK (exact identity turning E_S 2^(-arank_S) into a biased analytic-rank expression); C1460; F326; Section 451.
- Round 1587 (Claude, item 101 round 3/10): R629 APEX-ROW: off-block bits make the 5-clique flattening row-local, giving a row factorization and the one-row target C1461; F327; Section 452.
- Round 1588 (Claude, item 101 round 4/10): R630 ROW-LINEAR TRIANGLE: C1461 reduced to the pattern statement C1462 (the s = 5 analogue of C1452); F328; Section 453.
- Round 1589 (Claude, item 101 round 5/10): R631 ROW-SPAN proves the one-row statement C1461 (modulo S-mask bookkeeping), giving the 5-clique parity bound exp(-c n^2) in the null model; F329; Section 454.
- Round 1590 (Claude, item 101 round 6/10): proofs/S5_CHAIN_CLAUDE.md (R632), self-contained proof of the 5-clique parity bound exp(-c n^2) with S-masks and planted version; F329 resolved; F330; Section 455.
- Round 1591 (Claude, item 101 round 7/10): R633 DET-FORM (derivative coefficients are determinants over F2) and the s = 6 flattening; F331 (two-apex leakage); C1463 restated; Section 456.
- Round 1592 (Claude, item 101 round 8/10): R634 APEX-PAIR coefficient lemma for s = 6; F332 (the apex-pair dual conditions do not factorize); C1464; Section 457.
- Round 1593 (Claude, item 101 round 9/10): WRITEUP_LOWDEG_PLANTED_CLAUDE Section 14; R635 end-to-end Monte Carlo of the 5-clique flattening; Section 458.
- Round 1594 (Claude, item 101 round 10/10): R636 APEX-FACTOR (C1464 reduced to C1465, an analytic-rank bound for a 3-tensor); item 101 closed (summary Section 459), item 102 opened; pequalnp recheck: FETCH_HEAD = 4db4bf9, unchanged.
- Round 1595 (Claude, item 102 round 1/10): R637 (the hypothesis of APEX-FACTOR holds), R638 (B x E linearization of the apex tensor; C1465 reduced to the support count C1466), F333 (density q^6 makes small-m simulations with S-masks uninformative), Section 460.
- Round 1596 (Claude, item 102 round 2/10): R639 COLUMN-PROCESS (column independence across g plus a double linearization reduce C1465/C1466 to C1467, a one-matrix rank bound with failure probability exp(-c m)), Section 461.
- Round 1597 (Claude, item 102 round 3/10): R640 RANK-CODE SELECTION (low-rank outcomes of a random 0/1 combination of matrices have small Hamming diameter when large combinations have large rank); C1467 reduced to C1468; Section 462.
- Round 1598 (Claude, item 102 round 4/10): R641 ROW-BLOCK PROCESS (rows indexed by b are independent given F1, giving C1468 for all delta at once with tail exp(-c m^2)); C1468 reduced to C1469, a per-row-block rank bound with only an exp(-c m) tail; Section 463.
- Round 1599 (Claude, item 102 round 5/10): R642 TYPE-KRONECKER proves C1469 at p = 1/2 and closes the s = 6 chain: the 6-clique parity has bias exp(-c n^2) at p = 1/2 in the null model (pending audit); C1470 opened for general p and the planted model; Section 464.
- Round 1600 (Claude, item 102 round 6/10): proofs/S6_CHAIN_CLAUDE.md (self-contained s = 6 proof at p = 1/2); F334 (beta must be 0.15 because Delta1 lies in D1 and delta); R643 SHARP RANK-CODE SELECTION (Bernoulli ball maximal at the mode); Section 465.
- Round 1601 (Claude, item 102 round 7/10): R644 BOOTSTRAP (analytic rank is monotone under coordinate restriction, loses at most 3 per deleted coordinate, and C1458 at a single q0 implies C1458 at every q with c(q) >= c0 q^(log c0/log q0)); C1471; Section 466.
- Round 1602 (Claude, item 102 round 8/10): R645 extends the 6-clique parity bound to every fixed p in (0.08, 1/2] (null model) by biased apex factorization, block masks for S and a two-types selection threshold; proofs/S6_CHAIN_CLAUDE.md Section 10; C1472; Section 467.
- Round 1603 (Claude, item 102 round 9/10): WRITEUP_LOWDEG_PLANTED_CLAUDE Section 15 (R636-R646); R646 PLANTED-REDUCTION (planted model reduces to the null model on V - K for any s, any k <= (1 - eps) n); C1472 (b) closed; Section 468.
- Round 1604 (Claude, item 102 round 10/10): F335 (the s = 7 apex-bit coefficient depends on the graph bits of a second L-apex through (4,3)-completions); C1473; item 102 closed (summary Section 469), item 103 opened; pequalnp recheck: FETCH_HEAD = 4db4bf9, unchanged.
- Round 1605 (Claude, item 103 round 1/10): F336 (decoupling the s = 7 apices on an independent set of G_L[A2] gives only exp(-c m log m) on the x-side and fails on the g-side); R647 MULTIPARTITE-FLAT (all inter-part edges free: transversals only, flattening entries are sums of determinants of direction bits, no graph masks); C1474; Section 470.
- Round 1606 (Claude, item 103 round 2/10): R648 proves C1474 for s = 4 in the multipartite (mask-free) setting at p = 1/2, with numerics showing rank F essentially full (0.99 m^2); C1475 (the same template for s >= 5); Section 471.
- Round 1607 (Claude, item 103 round 3/10): R649 adversarial search for C1471 at q0 = 0.9: smallest ratio 0.620 (N = 4), below the single-monomial value 0.699, attained by a 6-term form spread over all coordinates; Section 472.
- Round 1608 (Claude, item 103 round 4/10): R650 C1475 for s = 5 in the multipartite setting (one more peeling level than R648: apex directions a, b, c, d private to their vertices, nondegeneracy checked for all 255 sets Delta); C1476 (general s); Section 473.
- Round 1609 (Claude, item 103 round 5/10): R651 PEELING-INDUCTION with NONDEGENERACY proved for every s by a Laplace identity det[A; chi]; claimed consequence (pending audit): the s-clique parity has bias exp(-c_s n^2) at p = 1/2 for every fixed s, null and planted; C1477 (general p); Section 474.
- Round 1610 (Claude, item 103 round 6/10): proofs/SGEN_MULTIPARTITE_CLAUDE.md; F337 (row-pattern density across p1 is not independent given the shared p2-rows) repaired by a column process over p2 with iterated linearity; F338 (shared apex-apex rows need exp(-c m^2) typicality) repaired by Janson on disjoint transversal cliques; R652; Section 475.
- Round 1611 (Claude, item 103 round 7/10): R653 reduces the cubic inheritance C1458 (all q) to the derivative conjecture C1478 (total single-coordinate loss of analytic rank at most 3 a, sharp for a monomial) by a deletion supermartingale; computations support C1478; Section 476.
- Round 1612 (Claude, item 103 round 8/10): R654 writes the column small ball for every s (Lemmas A, B and the induction over apex parts through the eta-block matrices) and the Janson bound for disjoint transversal cliques as Sections 10-11 of proofs/SGEN_MULTIPARTITE_CLAUDE.md; Section 477.
- Round 1613 (Claude, item 103 round 9/10): WRITEUP_LOWDEG_PLANTED_CLAUDE Section 16 (R647-R655); R655 targeted search for C1478 at N = 7, 8 (maximum exactly 3, attained by monomials); Section 478.
- Round 1614 (Claude, item 103 round 10/10): R656 (C1478 exhaustively for single-slice forms on 4 coordinates, closed form and additivity); item 103 closed (summary Section 479), item 104 opened; pequalnp recheck: FETCH_HEAD = 4db4bf9, unchanged.
- Round 1615 (Claude, item 104 round 1/10): SGEN Section 12 and R657: the multipartite route extends to every p in (0, 1/2] because all S-bits are private to the process vertex and no Bernoulli(p) selection occurs (claimed, pending audit); Section 480.
- Round 1616 (Claude, item 104 round 2/10): hostile referee pass on proofs/SGEN_MULTIPARTITE_CLAUDE.md, Section 13: five-layer order of conditioning, F339 (pigeonhole constant), F340 (Janson events repaired by marked edges), dependency tracking across p4; R658; Section 481.
- Round 1617 (Claude, item 104 round 3/10): R659 proves C1478 for all single-slice forms by a coloop count (drops only at row or column coloops, double drops only at common coloops) and two one-variable inequalities; equality at r = 1, 2; Section 482.
- Round 1618 (Claude, item 104 round 4/10): R660 closes SGEN soft spot 13.6 (marking is an event, not a conditioning; E_Jan and E_J are both measured on the unconditioned eta and intersected); Section 14 of proofs/SGEN_MULTIPARTITE_CLAUDE.md; Section 483.
- Round 1619 (Claude, item 104 round 5/10): R661 verifies C1478 exhaustively for all two-slice forms with 3 x 3 slices (262143 forms, maximum exactly 3) and on random larger and overlapping cases; pencil formula; the single-slice coloop proof does not transfer directly; Section 484.
- Round 1620 (Claude, item 104 round 6/10): R662 splits C1478 into an x/y part and a z part, proves the per-member rank-drop bound and the z part for two slices (rank subadditivity), verifies both parts exhaustively on 3 x 3 two-slice forms and the z part on random three-slice forms; F341 (the FKG lattice condition fails, so Harris-type correlation is not available); Section 485.
- Round 1621 (Claude, item 104 round 7/10): R663 rewrites (I2) as prod_g P(W_(-g) = 0) <= P(W = 0)^(k-1) for W = (x^T M_g y)_g and reduces it, via the subspace structure U_x, to a positive-correlation statement under a tilted law of x; F342: positive definiteness alone (even mixtures of subspace-uniform laws) does not imply (I2); Section 486.
- Round 1622 (Claude, item 104 round 8/10): R664 confirms (I2) on 8500 random bilinear instances (k = 3, 4) with equality cases, and F343 shows that the positive-correlation sufficient condition fails (worst ratio 1.068), so a proof must use the excess |U_x| / 2^(#unit vectors in U_x); Section 487.
- Round 1623 (Claude, item 104 round 9/10): WRITEUP_LOWDEG_PLANTED_CLAUDE Section 17 (R657-R665); R665 proves pi(A u B) >= pi(A) pi(B) for disjoint coordinate groups; F344: full log-supermodularity of pi fails for overlapping groups, so the Han-type route to (I2) is closed; Section 488.
- Round 1624 (Claude, item 104 round 10/10): response to audit run 131 (SGEN Section 15): the multipartite theorem stands for s = 4, 5, 6 at every p (no gap found by the audit), and for s >= 7 is conditional on the NESTED MULTILINEAR SMALL BALL lemma (C1479); F345 with an exact confirmation at s = 7; item 104 closed (summary Section 489), item 105 opened; pequalnp recheck: FETCH_HEAD = 4db4bf9, unchanged.
- Round 1625 (Claude, item 105 round 1/10): R666 supplies the missing step of audit run 131 (R4) for s = 7 by a two-level nesting (block matrices N^(v5) with rows private to part-6 vertices, then the rows of J private to part-5 vertices); SGEN Section 16; exact structure checks at s = 7; Section 490.
- Round 1626 (Claude, item 105 round 2/10): R667 NESTED ROW PROCESS by induction on the number of apex parts (SGEN Section 17), giving C1479 for every r and, pending audit, the multipartite theorem for every s; exact checks at s = 8; F346 accepts the audit run 129 finding on the single-apex conjectures C1465-C1467; Section 491.
- Round 1627 (Claude, item 105 round 3/10): proofs/SPARSE_VDC_CLAUDE.md, an audit-ready general-degree proof of SPARSE-VDC (R574 with COUPLING-D), with an exact check of every inequality for D = 3, 4, 5 (R668); no gap found by the author; Section 492.
- Round 1628 (Claude, item 105 round 4/10): R669 tests C1478 on the symmetric trilinear forms of cubics (1871 exact evaluations, maximum exactly 3) and reformulates C1458 through the known equivalence of analytic and slice rank for trilinear forms as a slice-rank inheritance statement C1480; Section 493.
- Round 1629 (Claude, item 105 round 5/10): R670 computes slice rank exactly for trilinear forms on F2^4 and shows the naive disjoint-witness route to C1480 fails (F347: 13 of 14 random forms have srk >= 3 but only one induced disjoint witness); ark <= srk confirmed in every case; Section 494.
- Round 1630 (Claude, item 105 round 6/10): response to audit run 132 (no gap found in SGEN Sections 15 to 17 and in R668; R5 to R8 accepted); R671 writes GENERAL NRP out with explicit constants (SGEN Section 18, MILESTONE Section 495).
- Round 1631 (Claude, item 105 round 7/10): no new audit; R672 tests C1480 exactly at N = 4 (min chat 0.618), shows the rank-certifying configuration count can be 1 at slice rank 3 (F348), and proposes the sparse/dense dichotomy C1481; Section 496.
- Round 1632 (Claude, item 105 round 8/10): no new audit; R673 proves nw >= srk/9 (so C1481 is trivially true), gives a fast exact slice rank and tests C1480 at N = 5 (min chat 0.714); F349: disjoint witnesses do not certify the slice rank of the restriction (all-ones tensor, nw = 5, srk = 1); the witness route to C1480 is closed; Section 497.
- Round 1633 (Claude, item 105 round 9/10): no new audit; write-up Section 18 (rounds 1625 to 1632: every clique size through AI audit, explicit constants, cubic program); R674 tests C1480 exactly at N = 6 (min chat 1.403 at q = 1/2); Section 498.
- Round 1634 (Claude, item 105 round 10/10): no new audit; pequalnp unchanged (4db4bf9); R675 DET-FORM in general degree with a self-contained document proofs/DET_FORM_CLAUDE.md (exact check D = 2..6); item 105 closed (summary Section 499), item 106 opened.
- Round 1635 (Claude, item 106 round 1/10): no new audit; R676 derives the R647 flattening from DET-FORM for every s (transversals are exactly the degree-D monomials; row count 4 + 4(s-4) + C(s-4,2) = d0), with an exact check from the clique parity polynomial itself at s = 4, 5, 6; DET_FORM_CLAUDE Section 6; Section 500.
- Round 1636 (Claude, item 106 round 2/10): no new audit; R677 restates AFFINE-EXP-MOMENT in the form of SGEN Section 3 (exact check by enumeration) and tabulates the audit status of all dependencies of C1420; correction: R622, R640, R643, R646 were audited in runs 126 and 130, so only DET_FORM_CLAUDE.md remains; Section 501.
- Round 1637 (Claude, item 106 round 3/10): audit run 133 (DET_FORM and SGEN 18, no gap found; D1 to D3, R9 to R11 accepted) completes the AI audit of every dependency of C1420; R678 proves C1480 for forms whose induced diagonal is linear in slice rank; F350: for random forms the induced diagonal is O(sqrt(log N)); Section 502.
- Round 1638 (Claude, item 106 round 4/10): no new audit; R679 proves C1458 (analytic-rank inheritance under q-random coordinate restriction, rate (log2(1/(1 - q/6)))^3) by a one-mode lemma, Jensen, monotonicity and a coupling; with R623 this bounds the bias of every cubic; Section 503.
- Round 1639 (Claude, item 106 round 5/10): no new audit; proofs/C1458_PROOF_CLAUDE.md written for audit (R679 with the quantitative monotonicity); R680 states the cubic bias bound in the null and planted models and isolates the remaining step C1482; Section 504.
- Round 1640 (Claude, item 106 round 6/10): no new audit; R681 proves C1482 (bounded arank of T implies bounded r3 of the cubic) from the identity U3^8 = bias(T), the inverse U3 theorem over F2 and Kaufman-Lovett; the null side of the cubic case of C1373 is complete, the planted middle regime C1483 remains; Section 505.
- Round 1641 (Claude, item 106 round 7/10): no new audit; R682 reduces the planted middle regime C1483 to C1484 (removal of a random planted clique from all three modes), proves the one-mode removal bound with additive error 4 rho, and computes the actual losses at n = 5, 6 (about 0.35 to 0.45 of the worst case); Section 506.
- Round 1642 (Claude, item 106 round 8/10): no new audit; R683 proves C1484 and the planted middle regime C1483 qualitatively by a bounded-size high-rank subtensor (Draisma-Karam) that a random planted clique misses with probability 1 - O(k^2/n^2); with R679 to R682 this gives the cubic case of C1373, null and planted, pending audit and conditional on four published theorems; Section 507.
- Round 1643 (Claude, item 106 round 9/10): audit run 134 (C1458_PROOF and Sections 503 to 506: no gap found; citation gap for srk <= C ark over F2) answered by Lampert 2025 (every F_q); planted section added to C1458_PROOF_CLAUDE.md; write-up Section 19; R684 end-to-end exact check at K_5; Section 508.
- Round 1644 (Claude, item 106 round 10/10): no new audit; pequalnp unchanged (4db4bf9); R685 extends R679 to k-linear forms (exact check for k = 3, 4); item 106 closed (summary Section 509), item 107 opened (degree 4 of C1373, quantitative cubic bounds).
- Round 1645 (Claude, item 107 round 1/10): no new audit; R686 proves abs(bias_p P)^(2^(D-1)) <= E_S 2^(-arank_S(T)) <= 2^(-a^D arank(T)) in every degree (large-arank side of C1373 in degree D, null); F351: the degree-4 analogue of C1482 is false (the symmetric quartic S_4), so the small-arank side needs non-classical structure; Section 510.
- Round 1646 (Claude, item 107 round 2/10): no new audit; R687 writes the planted large-arank side in every degree (per-K reduction with R685, bounded kernel via Draisma-Karam and a partition-versus-analytic rank bound valid over every finite field); the degree-D case of C1373 is reduced to bounded analytic rank; Section 511.
- Round 1647 (Claude, item 107 round 3/10): no new audit; R688 proves that every function of a linear form mod 2^j in the edge variables has planted-versus-null advantage o(1) (k = n^delta, delta < 1/2), so symmetric polynomials (S_4 of F351 included) are harmless, and reduces C1485 through the non-classical inverse theorem to C1486; Section 512.
- Round 1648 (Claude, item 107 round 4/10): no new audit; R689 computes the trilinear form T_Q of a non-classical quadratic phase i^Q (third derivative identity, exact check) and gets the large-arank side of the Q/4 part of C1486 in both models from R679, R682, R683; the bounded-arank side is C1487; Section 513.
- Round 1649 (Claude, item 107 round 5/10): no new audit; R690 expresses arank(T_Q) through the odd graph G (exact formula, upper bound 3 tau(G)), gives the structure of Q mod 4 for a bounded vertex cover (degree-2 non-classical phases e(L/4 + B/2)) and a van der Corput bound for those phases; data support arank(T_Q) of order nu(G) (C1488); Section 514.
- Round 1650 (Claude, item 107 round 6/10): audit run 135 (Sections 507 to 514 and C1458_PROOF Section 10: no gap found) answered; F352: C1488 is false (complete bipartite odd graphs have arank(T_Q) <= 6 and unbounded matching number); R691: the right parameter is rank_F2(A) (upper bound 3 rank, sub-box lower bound, structure lemma), reducing C1487 to C1488b and C1489; Section 515.
- Round 1651 (Claude, item 107 round 7/10): no new audit; R692 proves C1488b (arank(T_Q) >= 0.2284 rank_F2(A), by the identity blocks of L_h on supp(Ah)), C1489 (degree-2 non-classical phases) and hence C1487: every function of an integer quadratic mod 4 in the edge variables has planted-versus-null advantage o(1); Section 516.
- Round 1652 (Claude, item 107 round 8/10): no new audit; R693 computes the third derivative of a mixed phase e(C/2 + Q/4 + L/8) (T_F = T_C + T_Q + diagonal T_L), proves the large-rank side of mixed families, and reduces the remaining part of the degree-4 case to C1490 (non-classical inverse U3/U4 and non-classical bias-implies-low-rank over F2); Section 517.
- Round 1653 (Claude, item 107 round 9/10): no new audit; write-up Section 20 (rounds 1644 to 1653); R694 end-to-end exact check of the mixed-phase chain at K_5 (8 cases, 0 failures); literature search for the non-classical bias-rank theorem over F2 (not located; BFHHL is stated for p > 2); Section 518.
- Round 1654 (Claude, item 107 round 10/10): no new audit; pequalnp unchanged (4db4bf9); R695 small-case data (maximal degree-2 correlation about U3^2.2 for non-classical cubic phases at N = 4, 5); item 107 closed (summary Section 519), item 108 opened (C1490 in degree 3 first).
- Round 1655 (Claude, item 108 round 1/10): no new audit; R696 characterizes the third-derivative forms of non-classical cubic phases (balanced symmetric forms), shows that naive piecewise integration of a slice-rank decomposition fails (most rank-one pieces are unbalanced), records that C1490 (a) is the Tao-Ziegler low-characteristic inverse theorem, and states the integration lemma C1491; Section 520.
- Round 1656 (Claude, item 108 round 2/10): no new audit; R697 tests the integration lemma exactly on all 2^14 balanced forms at N = 4: with phases built from degree-2 non-classical polynomials and from single weights mod 8, every balanced form is a sum of at most srk(T) such forms; without the weights mod 8 the slice-rank-1 forms l (x) l (x) l are not reached; C1491 refined to C1491b; Section 521.
- Round 1657 (Claude, item 108 round 3/10): no new audit; R698 proves the integration lemma C1491 (low slice rank of the balanced form gives a vanishing subspace of bounded codimension, and in adapted coordinates the phase is a function of O(r^2) non-classical polynomials of degree <= 2), hence non-classical bias-implies-low-rank in degree 3 over F2 (C1490 (b), degree 3); corrects R697 (weights mod 8 not needed); Section 522.
- Round 1658 (Claude, item 108 round 4/10): audit run 136 (R691 to R696 no gap found; R697 partially audited) answered; R699 characterizes the fourth-derivative forms of non-classical quartic phases over F2 and reduces C1490 (b) in degree 4 to the integration of pair pieces (C1492); Section 523.
- Round 1659 (Claude, item 108 round 5/10): no new audit; R700 computes the spans of pair, slice and single-weight block families among the 2^15 realizable 4-linear forms at N = 4 (all reached with at most 4 blocks; single weights alone span everything); C1492 consistent but untested at this size; Section 524.
- Round 1660 (Claude, item 108 round 6/10): no new audit; F353 and R701: a bounded function with tiny U4 norm (the clique indicator) has advantage near 1/2, so the inverse-theorem-plus-energy-increment bypass of the degree-4 structure step fails; C1492 remains necessary; Section 525.
- Round 1661 (Claude, item 108 round 7/10): no new audit since run 136; R702 pair integration lemma proved with exact check at N = 4, 5 (0 mismatches over 20240 entries); new conjecture C1493 (decomposition of realizable forms of bounded partition rank into REAL pair pieces and slice pieces); C1492 follows from C1493 and R702. Section 526.
- Round 1662 (Claude, item 108 round 8/10): audit run 137 read (R698, R699 (ii), R701 no gap found; R702 gap repaired by the auditor). R703: the pair pieces span exactly the realizable coordinates with L = 0 (exact at N = 4, 5, 6); squares e(P^2) give 0; cokernel L spanned by linear phases e(x_a/16). C1493 refined to C1493b (counting statement). Section 527.
- Round 1663 (Claude, item 108 round 9/10): no new audit since run 137. R704: linear quartic phases e(lt/16) have T = l^4 (exact at N = 4, 5, 6). F354: the L-part of a partition-rank-1 realizable form can have support N, so C1493b (L-part on O_r(1) coordinates) is false; replaced by the basis-free C1493c. Write-up Section 21 (degree-4 status). Section 528.
- Round 1664 (Claude, item 108 round 10/10): no new audit since run 137; pequalnp unchanged (FETCH_HEAD 4db4bf9). R705: classical slice phases realize SL(l, T3) exactly; F355: for non-classical cubic P3 the slice phase e(lt P3) differs from SL(l, T3) by a correction that is not the naive pair piece. Item 108 summary (Section 529); item 108 closed, item 109 opened (C1493c).
- Round 1665 (Claude, item 109 round 1/10): no new audit since run 137. R706: T(e(lt x_S/2^(j+1))) = sum of E_(S union U) over U in supp l minus S, 1 <= |U| <= j + 1, exact at N = 4, 5; the |U| >= 2 parts are pair pieces REAL(S(E_ab, A_L1)), REAL(S(diag e_a, A_L1)) and a D-only form; F355 explained (the naive SL is not the realizable slice). Section 530.
- Round 1666 (Claude, item 109 round 2/10): no new audit since run 137. R707: T is GL(N, F2) equivariant; for every linear l and degree-3 non-classical P3, T(e(lt P3)) vanishes on (ker l)^4 and has partition rank at most 4, independent of supp l (the pair pieces in R706 are coordinate artifacts). Exact checks at N = 4, 5. Section 531.
- Round 1667 (Claude, item 109 round 3/10): no new audit since run 137. R708: halving map Phi(T) = T(x,x,y,z); kernel = alternating forms = classical quartics; Phi(T_P) = T3(2P) (exact at N = 4, 5). C1493d reduced to C1494 (prank Phi(T) bounded by prank T) and C1495 (classical alternating case). Section 532.
- Round 1668 (Claude, item 109 round 4/10): no new audit since run 137. R709: C1494 reduced (Jensen over y) to C1496, the diagonal lemma rank(B(x,x)) <= C arank(B) for symmetric bilinear maps over F2; proved for m = 1, conjectured constant C = 1/log2(4/3) supported by exact search n <= 6; direct arank tests of Phi at N = 5, 6 below this constant. Section 533.
- Round 1669 (Claude, item 109 round 5/10): no new audit since run 137. R710: C1496 reduced to the normal form x o z + A(x,z) by monotonicity; affine lemma; weak induction step proved; exhaustive verification of C1496 on 573892 maps (n <= 4) with the extremal ratio 1/log2(4/3); the fixed-coordinate step fails but a good coordinate always exists in the data (C1497). Section 534.
- Round 1670 (Claude, item 109 round 6/10): answered audit run 138: F354 is WITHDRAWN as a refutation of C1493b (l^4 vanishes on (ker l)^4 and is a legal remainder, as the auditor noted); R704 itself stands; C1493b, C1493c, C1493d are equivalent and C1493d is the single name from now on. R711: C1496 in normal form is the counting bound |Z| <= 3^d; non-diagonal equality cases; the BEST coordinate rule never fails in the data, AVG fails exactly at equality cases (d = 3), SPARSE fails (F357). Section 535.
- Round 1671 (Claude, item 109 round 7/10): no new audit since run 138. R712: |Z| is odd; at d = 3 the spectrum of |Z| is {15, 17, 19, 21, 23, 27} with 28 maximizers; C1496 is an analytic-rank lower bound d log2(4/3) for a 3-tensor with identity diagonal plane. F358: compression by deleting single alternating entries fails (local maxima at |Z| = 23 and 21, d = 3); naive entropy subadditivity fails. Section 536.
- Round 1672 (Claude, item 109 round 8/10): no new audit since run 138. R713: exhaustive check of all 2^24 normal forms at d = 4 (and 512 at d = 3) proves C1496 for rank D <= 4; the maximizers are exactly the GL orbit of the diagonal (28 and 840); spectrum with gap 3^d - 12 at d = 4; over F4 the counts stay <= 7^d (C1498). Section 537.
- Round 1673 (Claude, item 109 round 9/10): no new audit since run 138. Write-up Section 22 (degree-4 status after items 108 and 109). R714: one-flip perturbations of maximizers drop |Z| by 0 or at least 4 * 3^(d-3) (d = 3, 4 whole orbit, d = 5 sample), matching the exhaustive second-largest values 27 - 4 and 81 - 12; stability conjecture C1499. Section 538.
- Round 1674 (Claude, item 109 round 10/10): no new audit since run 138; pequalnp unchanged (4db4bf9). R715 and F359: the F_q analogue of the diagonal lemma holds over F4 (d = 2 all, d = 3 sample) and F5 (d = 2) but fails over F3 at d = 3 (|Z| = 153 > 125), so C1496 is a characteristic-2 statement. Item 109 summary (Section 539); item 109 closed, item 110 opened.
- Round 1675 (Claude, item 110 round 1/10): no new audit since run 138. R716: C1496 follows from rank dominance C1500 (#{x : rank M_x <= t} <= binomial partial sums), which holds in every tested normal form up to d = 6, while the pointwise bound rank M_x >= |x| fails (F360). Section 541.
- Round 1676 (Claude, item 110 round 2/10): no new audit since run 138. R717: rank dominance C1500 verified on all 2^24 normal forms at d = 4; the case t = 1 proved (the x with rank M_x = 1 are linearly independent, by linearity of x -> M_x and M_y y = y). Section 542.
- Round 1677 (Claude, item 110 round 3/10): no new audit since run 138. R718: R_t = {x : rank M_x <= t} can have VC dimension t + 1 in the coordinate basis (F361: 12 forms at d = 3, 33 of 20000 at d = 4), but every failing case has a basis with VC <= t; conjecture C1501 (VC <= t in some basis) implies C1500 by Sauer-Shelah. Section 543.
- Round 1678 (Claude, item 110 round 4/10): audit run 139 read: R706, R707, R710 to R717 no gap found; minor notes accepted: R710 (iv) the weak step holds by the principal block (the pivot wording is withdrawn), the 573892 maps are unordered tuples of coordinate forms, the Abel sum runs over t = 0..d. R719: the greedy basis from low-rank fibres gives VC(R_t) <= t for all t in all data (d <= 5); t = 1 proved; conjecture C1502. Section 544.
- Round 1679 (Claude, item 110 round 5/10): no new audit since run 139. R720 and F362: the alternating form of e(sigma_4/2) has partition rank <= 10 while sigma_4 is not a function of boundedly many classical cubics (F351), so the classical C1495 is false; e(sigma_4/2) is a function of the single degree-3 non-classical polynomial |x|/8, consistent with the reformulation C1495b. Section 545.
- Round 1680 (Claude, item 110 round 6/10): no new audit since run 139. R721: exact identity ||e(P)||_U4^16 = bias(T_P); the BFHHL abstract (search result) attributes to Tao and Ziegler a low-characteristic theorem decomposing any polynomial with large Gowers norm into a function of few low-degree non-classical polynomials; under hypothesis H-TZ (that statement over F2 for degree 4 and U4) C1490 (b) in degree 4 and hence C1492, C1493d, C1495b hold qualitatively. Full text not opened. Section 546.
- Round 1681 (Claude, item 110 round 7/10): no new audit since run 139. Literature snippets recorded (Tao-Ziegler low characteristic inverse theorem: correlation with a non-classical polynomial of degree <= s for large U^(s+1); Green-Tao: S_4 has large U4 norm but no correlation with classical cubics). R722: conditional assembly of the degree-4 case of C1373 under H-TZ with the dependency list; end-to-end exact checks for e(sigma_4/2) at n = 6 and through the mod-8 edge-count distribution up to n = 400. Section 547.
- Round 1682 (Claude, item 110 round 8/10): no new audit since run 139. R723: the cubic derivatives D_h P inherit T_P(h,.,.,.) and on average its bias, so for a bias(T_P)/2 fraction of h they are low-complexity by R698; H-TZ in degree 4 reduced to the derivative integration statement C1503. Section 548.
- Round 1683 (Claude, item 110 round 9/10): no new audit since run 139. Write-up Section 23 (item 110: rank dominance, greedy basis, C1495b, conditional degree-4 theorem, two routes). F363: at N = 5, 6, 7 the bias of T and the fraction of good derivatives do not separate structured forms (two pair pieces plus a linear quartic) from random realizable forms (mean bias 0.2416 versus 0.2186, 0.1184 versus 0.1170, 0.0635 versus 0.0601; all h good in both classes), because the structural lower bound on bias is a constant far below 2^(-N) at these sizes. Section 549.
- Round 1684 (Claude, item 110 round 10/10): no new audit since run 139; pequalnp unchanged (4db4bf9). R724: the greedy-basis Sauer-Shelah statement C1502 holds for all 2^24 normal forms at d = 4 (coordinate basis fails in 37244). Item 110 summary (Section 550); item 110 closed, item 111 opened.
- Round 1685 (Claude, item 111 round 1/10): audit run 140 read: R718, R719 (t = 1), R720, R721 (i), R723 (i), (ii) no gap found; C1502 (greedy basis) FALSE at d = 5, t = 3 (auditor forms F1 to F5; rate 3 in 2,000,000 random forms), recorded as F364 and C1502 withdrawn; C1501, C1500 and the d = 4 statements unaffected; H-TZ located as Tao-Ziegler Theorem 1.20 (GIP(s), all prime fields) by an AI web read, to be confirmed on the published text. R725: polynomial-method criterion (N_t invertible implies C1500 at level t), works for t <= 1 in all data, fails for t >= 2 in many forms (F365). Section 552.
- Round 1686 (Claude, item 111 round 2/10): no new audit since run 140. R726: the degree-4 case of C1373 written out (Section 553) from R686, R687, R721 (i) and Tao-Ziegler Theorem 1.20 with the order of choices required by audit run 140 (eps, then r, then K, then at most 8^K phases); the remaining input is the uniform degree-3 statement C1505. Exact check of the Fourier-over-factor identity at N = 5.
- Round 1687 (Claude, item 111 round 3/10): no new audit since run 140. R727: the uniform statements s_1, s_2, s_3 -> 0 by the scheme of Section 553 one and two degrees lower (large rank R686/R687, small rank Tao-Ziegler Theorem 1.20 with s = 1, 2 or R698, base R501); C1505 closed up to cited theorems, so the degree-4 case of C1373 (R726) is complete up to Tao-Ziegler Theorem 1.20 (human confirmation pending) and the external theorems of R687. Section 554.
- Round 1688 (Claude, item 111 round 4/10): no new audit since run 140. R728: (i) the degree-1 base proved directly in the planted model of R687 (sup over edge sets of the planted bias difference is n^(-(2 - 4 delta) + o(1))), exact checks at n = 5 (brute force) and n = 7; (ii) induction on D: for every fixed degree D, every bounded function of a degree <= D non-classical phase in the edge variables has o(1) planted advantage at k = n^delta, up to Tao-Ziegler Theorem 1.20 and the theorems cited in R687. Section 555.
- Round 1689 (Claude, item 111 round 5/10): no new audit since run 140. R729 and F366: the R728 induction passes tolerances down with factors 2^((D-1) K_D) and needs arank thresholds with the R686 loss a^(-D); even with polylog or constant structure bounds the admissible degree stays tiny (D_max <= 4 for log2 n <= 10^6 with linear K), so degree n^(c delta) needs a new architecture. Literature (snippets): quantitative U4 inverse over F2 (Tidor 2022), quantitative U5 and U6 in F2^n (Milicevic 2022), quasipolynomial U4 inverse in F_p^n (Milicevic 2024). Section 556.
- Round 1690 (Claude, item 111 round 6/10): no new audit since run 140. R730: exact restricted biases show the a^D factor of R686 is far from sharp (observed exponents >= 0.041 versus a^D = 1e-4 at D = 4), the genuine loss for q < 1 is about q^D (block tensors), and for p = 1/2 there is no loss (Gowers-Cauchy-Schwarz); with this improvement the R729 recursion still gives only D_max = 8 at log2 n = 10^6 under the linear structure bound, so F366 stands. Section 557.
- Round 1691 (Claude, item 111 round 7/10): no new audit since run 140. Literature (snippets): Rossman (average-case k-clique needs n^(k/4) in AC0 and monotone circuits), Chen-Flum (strong AC0 planted clique), Gamarnik-Mossel-Zadik (sharp thresholds imply bounded-depth lower bounds, exponential in n^(Theta(1/d)) for planted clique), Mardia-Verchand-Wein (non-adaptive low-degree planted clique), and a 2026 paper using F2-polynomial fooling bounds for noisy k-LIN. R731: exact GF(2) degree of k-clique existence is nearly full at n <= 6. Section 558.
- Round 1692 (Claude, item 111 round 8/10): no new audit since run 140. R732: exact identity planted minus null = sum of hat F(S) (-1)^abs(S) Pr[S subset E(K)] at p = 1/2, and the degree-free bound Adv <= 2^(C(k,2)/2) (C(k,2)/C(n,2))^(1/2) for every bounded F; F367: this is only useful for k = O((log n)^(1/2)), below the information-theoretic threshold, so degree must enter a single-step argument. Section 559.
- Round 1693 (Claude, item 111 round 9/10): audit run 141 read: GAP repaired by the auditor (the large-rank side SPARSE-VDC, R686, R687 was written for classical P and is used for non-classical P in R726-R728; extension in the auditor note), minor points 554.2 and 555.1, and a data error in 556.2 (the entry 113 is 999 per the closed-form check of the auditor; 113 was an artefact of the underflow guard in r1689_recursion.py). R733: adversarial best advantage by degree at n = 6, 7, k = 3 grows slowly with D (1.00, 1.12, 1.39 times the single-edge value); conjecture C1508. Write-up Section 24 (item 111). Section 560.
- Round 1694 (Claude, item 111 round 10/10): no new audit since run 141; pequalnp unchanged (4db4bf9). R734: exhaustive degree <= 2 optimum on 6 edge variables is the majority of three edges, 1.5 times the single-edge advantage (k = 2, 3), so the hill climbing of R733 was suboptimal; C1508 revised to C1508b (edge-counting growth about D^(1/2)). Item 111 summary (Section 561); item 111 closed, item 112 opened.
- Round 1695 (Claude, item 112 round 1/10): no new audit since run 141. R735: new proof file proofs/FIXED_DEGREE_PLANTED_CLAUDE.md consolidating the fixed-degree theorem (statement, cited theorems E1-E4 as recorded, lemmas L1-L5 with audit statuses, induction, exact checks, limits); new exact check of the base identity at n = 6, k = 3. Section 563.
- Round 1696 (Claude, item 112 round 2/10): no new audit since run 141. R736: GF(2) degree of MAJ_m is the largest power of 2 not exceeding m; exact closed form for thresholds on a matching of m edges (checked by brute force); the best advantage at degree <= D among symmetric functions grows like 1.1 D^(1/2) single-edge units, independent of n in the tested range, supporting C1508b from below. Section 564.
- Round 1697 (Claude, item 112 round 3/10): no new audit since run 141. R737: exact closed forms for thresholds on stars and small cliques and for triangle-count thresholds inside K_r: none beats the matching curve of R736 at equal GF(2) degree (stars tie, cliques and triangle counts are below). Section 565.
- Round 1698 (Claude, item 112 round 4/10): no new audit since run 141. Literature (snippets): Smolensky correlation O(d/n^(1/2)) with majority and its tightness (Viola 2019); Fourier growth of F2-polynomials (CHHL level-l bound l^l 2^(3 d l); conjecture L_(1,2) = O(d^2); degree-2 level-k bound (1 + 2^(1/2))^k; symmetric polynomials L_(1,k) <= Pr[p = 1] O(d)^k). R738: level decomposition of the planted difference; first-order term <= rho L_(1,1), exhaustive maximum of L_(1,1) is 1.5 for degree 2 (MAJ3); the cited growth bound controls the first-order term up to degree c log n but not the full level sum (F368). Section 566.
- Round 1699 (Claude, item 112 round 5/10): no new audit since run 141. R739: restriction form of the planted difference, per-clique deviation Delta_K, junta bound; exact checks at n = 6, k = 3 (r1699_restrict.py). Section 567.
- Round 1700 (Claude, item 112 round 6/10): no new audit since run 141. R740: C1510 proved for degree 1 (E_K abs(Delta_K) = Pr[T subset E(K)] <= rho); adversarial search at n = 6, 7, k = 3, D <= 3 gives max ratio 1.5 (MAJ3). Section 568.
- Round 1701 (Claude, item 112 round 7/10): answer to audit run 142. FIXED_DEGREE_PLANTED: E5 added (Kazhdan-Ziegler, Lovett 2019) at Step 2 and in L2, T_P defined, L2 order of restriction stated, L4 status updated. F371: C1508b (D^(1/2)) and the R736/R737 reading withdrawn; C1508c. R741: square-wave data for the averaged influence. Section 569.
- Round 1702 (Claude, item 112 round 8/10): no new audit since run 142. R742: first-order constant of C1508c is Theta(D) for symmetric polynomials (cited Blasiok et al.), at most 2.414 for degree 2 (cited Becker et al.), open between 0.6 D and 8^D in general; exhaustive symmetric check N <= 64. Section 570.
- Round 1703 (Claude, item 112 round 9/10): no new audit since run 142. R743: level split of the planted difference (first order = coin-problem term, exact pair probabilities for level 2), exact checks at n = 6, k = 3. WRITEUP_LOWDEG_PLANTED Section 25 (R739 to R743 and the audit run 142 corrections). Section 571.
- Round 1704 (Claude, item 112 round 10/10): no new audit since run 142. pequalnp FETCH_HEAD 4db4bf9 unchanged (next recheck round 1714). R744: exact symmetric level-2 weights (0.46 to 0.66 D^2). Item 112 summary (Section 572), item 112 closed, item 113 opened (rounds 1705-1714).
- Round 1705 (Claude, item 113 round 1/10): no new audit since run 142. R745: exhaustive level-1 and level-2 Fourier data for all polynomials of degree <= 3 on N <= 5 and degree <= 2 on N <= 6 (C program); symmetric functions are not level-1 optimal at D = 3 (MAJ3 chain 1.75 against 1.5); F372. Section 573.
- Round 1706 (Claude, item 113 round 2/10): answer to audit run 143. F373: R742 (iii) and C1511 as open withdrawn; C1511 is the CHLT theorem L_(1,1) <= 4d, so the first-order constant is Theta(D) for all polynomials. R738 wording corrected by note (the bound on the level sum exceeds 1; crossover about ((log n)/(D + log log n))^2). R746: read-once composition lemma with exact mean correction (answers the MINOR point on R745 (ii)). Auditor lemma L_(1,2) <= 21/8 for quadratics recorded under C1512. Section 574.
- Round 1707 (Claude, item 113 round 3/10): no new audit since run 143. R747: M_l exact with brute-force check at n = 7, k = 4; under the CHLT-type hypothesis L_(1,l) <= (c D)^l the level-wise triangle inequality controls only levels spanning at most about 2 log(n/k)/log(c D) vertices. F374: even the conjectured optimal Fourier growth cannot bound the full level sum; the high levels must be handled clique by clique (restriction form R739). Section 575.
- Round 1708 (Claude, item 113 round 4/10): no new audit since run 143. R748: vertex Moebius decomposition Psi(U) of the planted difference with exact checks at n = 7; abs(Psi(U)) grows with u at n = 7 but follows the random conditional-mean law 2^(-(C(n,2) - C(u,2))/2), a finite-size effect. Section 576.
- Round 1709 (Claude, item 113 round 5/10): no new audit since run 143. R749: for functions of a matching count the vertex Moebius blocks are forward differences of phi, the high vertex levels are o(rho) when m = o(n/k), and for square waves at n = 10^4, 10^6 the tail is below 2e-9 rho. Section 577.
- Round 1710 (Claude, item 113 round 6/10): no new audit since run 143. R750: closed-form vertex Moebius blocks for edge-count functions of stars, cliques and complete bipartite graphs (brute-force check at n = 7), and exact tails for square waves at n = 10^4, 10^6 (at most 8.7e-3 rho). The n = 10^6 bipartite and large-clique D = 8 rows were not completed (runtime). Section 578.
- Round 1711 (Claude, item 113 round 7/10): no new audit since run 143. R751: adversarial hill climbing for rank dominance C1500 and the diagonal lemma C1496 at d = 5, 6, 7 (C program): no violation, maxima equal to 3^d and to the binomial sums. Section 579.
- Round 1712 (Claude, item 113 round 8/10): no new audit since run 143. R752: rank dominance C1500 proved at t = 1 (N_1 <= d + 1) by symmetry of B and biorthogonality; exhaustive check at d = 3, 4, hill climbing at d = 5, 6, 7. Section 580.
- Round 1713 (Claude, item 113 round 9/10): no new audit since run 143. R753: the number of x with M_x invertible is odd (swap involution on the zero set), proving C1500 at t = d - 1; with R716 and R752 dominance holds at t = 0, 1, d - 1, d, hence for all t when d <= 3 by proof. WRITEUP_LOWDEG_PLANTED Section 26. Section 581.
- Round 1714 (Claude, item 113 round 10/10): no new audit since run 143. pequalnp FETCH_HEAD 4db4bf9 unchanged (next recheck round 1724). R754: abs(Z) mod 4 and mod 8 take all odd residues at d = 3, 4, so parity is the only congruence. Item 113 summary (Section 582), item 113 closed, item 114 opened (rounds 1715-1724).
- Round 1715 (Claude, item 114 round 1/10): no new audit since run 143. R755: functions h(M_x z) have degree <= rank M_x, so independence of one such function per low-rank x implies C1500; the uniform choices [M_x z = x] and [M_x z = 0] work for t <= 1 but fail at t >= 2 (exhaustive d = 3, 4). F375. Section 583.
- Round 1716 (Claude, item 114 round 2/10): no new audit since run 143. R756: Rado test of the transversal conjecture C1516 at d = 3 (all forms), d = 4 t = 2 (all forms) and d = 4 t = 3 (every 7th form): no violation. The d = 5 run with a fixed stride over 2^50 forms was stopped (infeasible). Section 584.
- Round 1717 (Claude, item 114 round 3/10): no new audit since run 143. R757: hill climbing minimizing the C1516b slack at d = 5, 6 and t = 2, 3 finds minimum 0 exactly at the extremal forms, never negative; full Rado DFS on 499 final forms: no violation. Section 585.
- Round 1718 (Claude, item 114 round 4/10): no new audit since run 143. R758: vertex blocks of multi-count functions on disjoint matchings are mixed forward differences (brute-force check at n = 6, all 64 G); XOR and AND of square waves at n = 10^4 have tails below 1e-5 rho. Section 586.
- Round 1719 (Claude, item 114 round 5/10): no new audit since run 143. R759: vertex-block formula for a star plus a disjoint matching (brute force at n = 7), AND/XOR of square waves at n = 10^4 with tails at most 3.1e-3 rho, and sparse quadratics at n = 7 with vertex tail at most 0.33 M^2 P_3. Section 587.
- Round 1720 (Claude, item 114 round 6/10): no new audit since run 143. R760: spectral-norm bound for the vertex tail of sparse quadratics (tail <= P_3 2^r), checked at n = 7 (ratio at most 0.37); hill climbing gives at most 0.44 M^2 P_3. Section 588.
- Round 1721 (Claude, item 114 round 7/10): no new audit since run 143. R761: literature status of the CHLT level-2 conjecture (proved for degree 2, symmetric and read-Delta; open for degree >= 3); small-N data: cubics on 6 variables reach L_(1,2) = 3.0. Section 589.
- Round 1722 (Claude, item 114 round 8/10): no new audit since run 143. R762: signed level sums over any edge set are coin-problem quantities, bounded by D (level 1) and D^2/2 (level 2) by the V. Markov inequality; the per-vertex bound for the second-order planted term loses a factor k (F376). Section 590.
- Round 1723 (Claude, item 114 round 9/10): no new audit since run 143. R763: exact constant c_2(D) = 2 floor(D/2)^2 for the signed level-2 bound (odd D reduced to D - 1 by the even part; LP check D = 2..8). WRITEUP_LOWDEG_PLANTED Section 27. Section 591.
- Round 1724 (Claude, item 114 round 10/10): no new audit since run 143. pequalnp FETCH_HEAD 4db4bf9 unchanged (next recheck round 1734). R764: mixture identity for the second-order planted term; averaging over K gives 5 to 15 fold cancellation at n = 7. Item 114 summary (Section 592), item 114 closed, item 115 opened (rounds 1725-1734).
- Round 1725 (Claude, item 115 round 1/10): no new audit since run 143. R765: hill climbing for the second-order planted term at n = 6, 7: at most 0.20 rho D, while adversarial polynomials show little cancellation across K (ratio up to 0.81); F377: the mixture-cancellation form of C1518 is not the mechanism. Section 593.
- Round 1726 (Claude, item 115 round 2/10): no new audit since run 143. R766: exact full planted difference of matching and star square waves at n = 10^6 for D up to 64 (matching) and 32 (star): Adv/(rho D) decreases to 0.597 and the full difference equals the first-order term to at least 4.8 digits. n = 10^8 rows not completed. Section 594.
- Round 1727 (Claude, item 115 round 3/10): no new audit since run 143. R767: the t = 2 span contains 1 + L + Q independent functions (row spaces plus wedges of rank-2 row spaces); C1519 (1 + L + Q >= N_2) holds exhaustively at d = 3, 4 and on adversarial forms at d = 5, 6. F378: M_x is not symmetric (task statement corrected). Section 595.
- Round 1728 (Claude, item 115 round 4/10): no new audit since run 143. R768: row lemma (row k of M_x has inner product x_k with x), exhaustive joint distribution of wedge deficiency and row-space excess at d = 3, 4 (slack never negative), and the dichotomy conjecture C1519b. Section 596.
- Round 1729 (Claude, item 115 round 5/10): no new audit since run 143. R769, F379: the dichotomy C1519b (def = 0 or L = d) holds exhaustively at d = 3, 4 but fails at d = 5, 6 (forms with def > 0 and L = 2); C1519 itself has no violation. New candidate C1519c (row-space multiplicity). Section 597.
- Round 1730 (Claude, item 115 round 6/10): no new audit since run 143. R770: the fibres with row space inside a subspace V form a linear subspace meeting V^perp trivially, so at most 2^(dim V) - 1 of them (C1519c proved; plane loads are 0, 1 or 3 in all data up to d = 7). Section 598.
- Round 1731 (Claude, item 115 round 7/10): no new audit since run 143. R771: N_t <= 2^(L_t); image-intersection lemma (trivially meeting images force B(x,y) = 0, generalizing R752); F380: the capacity bounds alone admit 2^d - 1 rank-1 fibres, so the image-intersection structure is essential. Section 599.
- Round 1732 (Claude, item 115 round 8/10): no new audit since run 143. R772: arc graph x -> y iff B(x,y) = x on rank-<=2 fibres; acyclicity proves C1500 at t = 2 by triangularity; cycles occur (56 of 512, 55440 of 2^24 forms) exactly when the evaluation matrix is singular (F381). Section 600.
- Round 1733 (Claude, item 115 round 9/10): no new audit since run 143. R773: modified witnesses [M_x z = x + c] repair every cyclic form at d = 3, 4 with at most two modifications (52080 one, 3360 two at d = 4). WRITEUP_LOWDEG_PLANTED Section 28. Section 601.
- Round 1734 (Claude, item 115 round 10/10): no new audit since run 143. pequalnp FETCH_HEAD 4db4bf9 unchanged (next recheck round 1744). R774: 200 hill-climbed cyclic forms at d = 5 all repaired with at most two modified witnesses; no cyclic form found at d = 6. Item 115 summary (Section 602), item 115 closed, item 116 opened (rounds 1735-1744).
- Round 1735 (Claude, item 116 round 1/10): no new audit since run 143. R775: cyclic arc graphs have shortest cycles of length 3 or 4 (d <= 5 data); single repairs always exist at a rank-2 fibre on a shortest cycle when they exist at all; rank-1 modifications never help; the successor-image rule never works (F382). Section 603.
- Round 1736 (Claude, item 116 round 2/10): no new audit since run 143. R776: predecessors lie in the image of a rank-2 fibre (proof); the repairing modifications are exactly retargeting a rank-2 fibre on a shortest cycle to 0 (kernel indicator) or to its predecessor, in all single-repair forms at d = 3, 4, 5. Section 604.
- Round 1737 (Claude, item 116 round 3/10): no new audit since run 143. R777, F383: replacing the witness of every cyclic rank-2 fibre (or sequentially every fibre still on a cycle) by the kernel indicator makes the evaluation matrix invertible only in 11760 (resp. 9360) of 55440 cyclic forms at d = 4; repairs must be sparse. Section 605.
- Round 1738 (Claude, item 116 round 4/10): no new audit since run 143. R778: the modified-witness method extends to t = 3: at d = 4 all 3233712 singular forms are repaired with at most two modifications; at d = 5 all 150 hill-climbed singular forms are repaired (C1500 at t = 3, d = 5 supported). Section 606.
- Round 1739 (Claude, item 116 round 5/10): no new audit since run 143. R779: C1522 on adversarial singular forms at d = 5 (t = 2: 150, t = 4: 100) and d = 6 (t = 3: 40) all repaired with at most two modified witnesses; at d = 6, t = 3 two are always needed. Section 607.
- Round 1740 (Claude, item 116 round 6/10): no new audit since run 143. R780, F384: on one triangle a degree-2 function (e_1 + e_2) has zero level-1 mass and signed level-2 mass 3/2, so the pointwise form of C1518b is false; the second order must be controlled by the rarity of cliques containing the support (vertex blocks). Section 608.
- Round 1741 (Claude, item 116 round 7/10): no new audit since run 143. F385 (self-found error): the V. Markov argument of R762 used the F2-degree D as the eps-degree of the coin polynomial, but the eps-degree is the real degree (up to the number of variables); counterexample chi_(e,f) with D = 1 and W_2 = 1. R762 (i), (ii) and the application of R763 withdrawn; R764 and the data stand. R781. Section 609.
- Round 1742 (Claude, item 116 round 8/10): no new audit since run 143. R782: list of all statements depending on R762 (i), (ii) and R763 with corrected status (R764 annotated, write-up 28.1 corrected); the R755 degree lemma (ANF degree of [M_x z = w] <= rank M_x) confirmed on 6.1e8 checks at d = 4, so the witness method stands. Section 610.
- Round 1743 (Claude, item 116 round 9/10): no new audit since run 143. R783: kernel-indicator witnesses form symmetric zero-diagonal blocks; the 3360 two-repair forms at d = 4 are never repaired by two kernel indicators. WRITEUP_LOWDEG_PLANTED Section 29. Section 611.
- Round 1744 (Claude, item 116 round 10/10): no new audit since run 143; pequalnp unchanged (FETCH_HEAD 4db4bf9). R784: the 3360 two-repair forms at d = 4 have two node-disjoint 3-cycles and are repaired exactly by one modified fibre per cycle (ZP or PP targets). Section 612 (item 116 summary). Item 116 closed, item 117 opened.
- Round 1745 (Claude, item 117 round 1/10): no new audit since run 143. R785: C1523 holds on 124 hill-climbed and 167 lifted two-repair forms at d = 5 (all with two disjoint 3-cycles); a conforming repair works iff the target types (Z = 0, Pc = 1, Pn = 2) sum to a nonzero value mod 3. F386: the strong form of C1523 is false (Pc/Pn choices never repair). Section 613.
- Round 1746 (Claude, item 117 round 2/10): no new audit since run 143. R786: pairing lemma (proof) for row replacements in a corank-r matrix; for the two-repair forms (d = 4 all, d = 5 hill climbing) corank is 2, each 3-cycle row sum is zero, and the repair pairs are exactly those with distinct pairing vectors in F4^*, which explains the mod-3 rule. Section 614.
- Round 1747 (Claude, item 117 round 3/10): no new audit since run 143. R787: 3-cycle lemma (independence, images of the three fibres); C1524 fails on 20160 single-repair forms at d = 4 (F387), where the left-kernel vector is the cycle plus one extra node; corank of N = maximum number of disjoint 3-cycles on all forms with a 3-cycle at d = 4 and on the d = 5 sample. Section 615.
- Round 1748 (Claude, item 117 round 4/10): no new audit since run 143. R788: extra left-kernel nodes are pendants of the cycle (rank 2, outside span(x, y, z), one arc in from the cycle, none out); for every 3-cycle there is a unique pendant subset S with 1_C + 1_S in the left kernel, and these vectors span it (d = 4 exhaustive, d = 5 two hill-climbing seeds). Section 616.
- Round 1749 (Claude, item 117 round 5/10): no new audit since run 143. R789: a pendant u attached at c lies in the kernel set S iff u + c is not in R_2 (perfect separation at d = 4 exhaustive and on two d = 5 seeds); 4-cycle-only singular forms follow the same subset rule (d = 4: S empty; d = 5: 10 of 10). Section 617.
- Round 1750 (Claude, item 117 round 6/10): no new audit since run 143. R790: the explicit kernel vectors 1_C + 1_S(C) are correct and spanning at d = 4 (exhaustive) and on three d = 5 seeds, including two forms with shortest cycle 5; at d = 6 (lifted forms) 5 of 3191 3-cycles fail because the kernel vector also contains second-level pendants (F388). Section 618.
- Round 1751 (Claude, item 117 round 7/10): no new audit since run 143. R791: the pendant-tree vectors 1_C + 1_T(C) (select a node iff its sum with its unique parent lies outside R_2, at every level) lie in the left kernel and span it in all data: d = 4 exhaustive, three d = 5 seeds, three d = 6 lift runs; the 7 depth-2 trees at d = 6 resolve F388. Item 117 (d) deferred to round 1752. Section 619.
- Round 1752 (Claude, item 117 round 8/10): no new audit since run 143. R792 (item 117 (d)): exact vertex-block decomposition of the planted difference for sparse polynomials at n = 6, 7; abs(Q2) <= D2^2 M_adj and abs(Q2) <= Dr^2 M_adj / 4 on all families, random sparse polynomials and hill climbing, both tight at adjacent-pair characters; vertex tail T3 at most 0.66 D2 rho. Section 620.
- Round 1753 (Claude, item 117 round 9/10): no new audit since run 143. R793: C1518d holds on dense low-degree polynomials at n = 6, 7 (worst ratio 0.625 for the width-2 square wave of a star count, dense random and hill-climbed ANF at most 0.24). WRITEUP_LOWDEG_PLANTED Section 30 (R784 to R793). Section 621.
- Round 1754 (Claude, item 117 round 10/10): no new audit since run 143; pequalnp unchanged (FETCH_HEAD 4db4bf9). R794: C1525t passes on 4- and 5-cycle forms at d = 6 (lifts) and on all corank-2 forms, whose pendant trees never share nodes. Section 622 (item 117 summary). Item 117 closed, item 118 opened.
- Round 1755 (Claude, item 118 round 1/10): no new audit since run 143. R795 (proof): for a directed 3-cycle C the rows of C sum to the indicator of its pendant set; no point of R_2 receives three arcs from C and no pendant candidate has an arc back. Hence the depth-0 case of C1525t is proved, and C1525t reduces to the identity rows of T(C) sum to 1_P(C). Unselected pendants pair up as u, u + c. Section 623.
- Round 1756 (Claude, item 118 round 2/10): no new audit since run 143. R796 (proof): a pendant u of a 3-cycle attached at c has im M_u = span(u, c), B(u, pred c) = 0, B(u, succ c) in {0, c}, and u + c, when in R_2, is a pendant attached at pred(c); so pendants move along a walk around the cycle and the selected ones are the walk ends. Data: each coset of pendants has 1 or 2 elements and one selected pendant. Section 624.
- Round 1757 (Claude, item 118 round 3/10): no new audit since run 143. R797 (proof): u + c + pred(c) is never in R_2 (rank 3 by three explicit image vectors), and a case check over the eight points of u + span(C) with R796 (ii) shows every coset of pendants is one walk segment of length 1 or 2 with exactly one selected pendant; C1526 (a) proved; checked at d = 4, 5, 6. Section 625.
- Round 1758 (Claude, item 118 round 4/10): no new audit since run 143. R798 (proof): for a 3-cycle C with selected pendant set S, (1_C + 1_S) N = 1_Z_odd(C), Z_odd(C) = points of R_2 annihilated by B(., C) and hit by an odd number of arcs from S; so the depth-1 vector is in the left kernel iff Z_odd(C) is empty, and Z_odd(C) is exactly the second level of the pendant tree. Data: Z_odd empty at d = 4, 5; 7 points at d = 6 (the depth-2 cases). Section 626.
- Round 1759 (Claude, item 118 round 5/10): no new audit since run 143. R799 (proof plus data): the error set Z_odd(C) of R798 equals the set of level-2 candidates of the pendant tree, each hit by exactly one selected pendant s with im M_w = span(w, s); in 21 cycles with nonempty Z_odd(C) among 22631 lifted singular d = 6 forms, all level-2 candidates are selected and the depth-2 vector lies in the left kernel. Section 627.
- Round 1760 (Claude, item 118 round 6/10): no new audit since run 143. R800: at depth 2, M_(w + s) has rank 3 for all 22 level-2 nodes but the third image direction always comes from a vector outside the tree, so C1527 (i) needs information beyond C, S and the level-2 nodes; the level-2 rows close in all data. A first native d = 6 search (21966 singular forms) found only forms with a singular coordinate-deletion core. Section 628.
- Round 1761 (Claude, item 118 round 7/10): no new audit since run 143. R801 and F389: inheritance of singularity (C1528) is false: 20988 of the 55440 singular forms at d = 4 have no singular coordinate core, and 15 of 9000 hill-climbed singular forms at d = 5 are native; the zeroing proxy agrees with deletion on every tested pair; uniform random d = 5 forms are never singular (200000 samples). Section 629.
- Round 1762 (Claude, item 118 round 8/10): no new audit since run 143. R802: exact Krawtchouk formula for the second-order planted term of symmetric functions of the edge count; C1518d holds for all tested symmetric families up to n = 40 (worst ratio 0.35 at n = 7, about 0.03 to 0.09 at n = 40) and for structured and hill-climbed sparse polynomials at n = 8 (maximum 1, the adjacent-pair character). Section 630.
- Round 1763 (Claude, item 118 round 9/10): no new audit since run 143. R803 (proof): adding a one-dimensional idempotent summand does not change the corank of the t = 2 evaluation matrix (block triangular form plus the invertible t = 1 matrix of R752), which explains the zeroing-deletion agreement of R801 (vi). WRITEUP_LOWDEG_PLANTED Section 31 (R794 to R803). Section 631.
- Round 1764 (Claude, item 118 round 10/10): no new audit since run 143; pequalnp unchanged (FETCH_HEAD 4db4bf9). R804: on all 4-cycles at d = 4 and on d = 5, 6 samples the cycle points are independent, the diagonal products vanish, off-cycle in-degree is at most 1 and the row sum equals the pendant indicator (4-cycle analogue of R795). Section 622 style summary in Section 632. Item 118 closed, item 119 opened.
- Round 1765 (Claude, item 119 round 1/10): no new audit since run 143. R805 (proof): C1529 holds for every directed 4-cycle: the cycle points are independent, their images are the obvious 2-planes, B on span(C) is an explicit table in which every non-cycle point has rank >= 3, hence in-degree <= 1, no arcs back, and the cycle rows sum to the pendant indicator. Section 633.
- Round 1766 (Claude, item 119 round 2/10): no new audit since run 143. R806 (proof): for every directed cycle of length L >= 4 with independent points, non-neighbour products vanish, every non-cycle point of the span has rank >= 3, and the row-sum lemma follows; in all data (d = 4 exhaustive, d = 5, 6 samples) every directed cycle of length 3 to 6 is a shortest cycle with independent points. Section 634.
- Round 1767 (Claude, item 119 round 3/10): no new audit since run 143. R807: the span of a directed cycle is closed under B, so a dependent cycle gives a long spanning cycle in a lower-dimensional normal form; the exhaustive search at d <= 4 (all cycles of length up to 8) finds none, proving independence and hence the row-sum lemma for every cycle of length <= 5; all forms at d <= 4 have cycles of a single length. Section 635.
- Round 1768 (Claude, item 119 round 4/10): no new audit since run 143. R808: corank N <= tau (minimum feedback vertex set) by unitriangular principal minors; in all data the cycles of a singular form are pairwise disjoint and nu = tau = corank; hence the spanning part of C1525t follows for forms with disjoint cycles whose kernel vectors are of the proved type. Section 636.
- Round 1769 (Claude, item 119 round 5/10): no new audit since run 143. R809 (proof): every node has at most two nonzero in-neighbours, related by u2 = u + v; the span of two cycles is closed under B; with the exhaustive d <= 4 data this proves that two distinct 3-cycles never share a node. Section 637.
- Round 1770 (Claude, item 119 round 6/10): no new audit since run 143. R810 (proof): for a direct sum of normal forms the corank of the t = 2 evaluation matrix is additive and the directed cycles are exactly those of the summands; F390: the sum of a 3-cycle form and a 4-cycle form refutes the uniformity of cycle lengths at d = 7. Checked on 80 sums. Section 638.
- Round 1771 (Claude, item 119 round 7/10): no new audit since run 143. R811 (theorem): for symmetric f of F2-degree D the second-order planted term satisfies abs(Q2) <= D^2 M_adj as soon as C(n,2) >= 2 + (8 D^2 / pi^2) ln(n^3 (k + 4)), by Lucas periodicity (period P <= 2D) and exponential decay of the level-2 coefficient; checked against the exact values on 3714 functions. Section 639.
- Round 1772 (Claude, item 119 round 8/10): no new audit since run 143. R812: the necessary conditions for two cycles sharing a node (arcs and images inside the closed union span) are linear in the unknown products; solving all configurations shows that cycles of lengths (3,3), (3,4), (4,4), (3,5) never share a node, which proves C1532 for all cycle pairs that occur in the data. Section 640.
- Round 1773 (Claude, item 119 round 9/10): no new audit since run 143. R813: no directed cycle of length <= 8 has dependent points (exact linear algebra over all canonical configurations), so the row-sum lemma holds for every cycle of length <= 8. WRITEUP_LOWDEG_PLANTED Section 32 (R804 to R813). The (4,5) pair run of R812 did not finish. Section 641.
- Round 1774 (Claude, item 119 round 10/10): no new audit since run 143; pequalnp unchanged (FETCH_HEAD 4db4bf9). R814: a faster linear-system test proves that a 4-cycle and a 5-cycle never share a node (208 patterns); (5,5) partially done. Section 642 (item 119 summary). Item 119 closed, item 120 opened.
- Round 1775 (Claude, item 120 round 1/10): no new audit since run 143. R815 (proof): if w + s lies in R_2 for a candidate w hit by a selected pendant s, then w + s is itself a selected pendant hitting w, so w is hit twice and is not a level-2 node; hence every level-2 candidate is selected (C1527 (i)). Exact check on the 1024-member linear family at d = 6. Section 643.
- Round 1776 (Claude, item 120 round 2/10): no new audit since run 143. R816: the row of a level-2 node vanishes on C, S, unselected pendants and on w + span(C) except at w, and its other ones lie at points annihilated by C (and by S outside one open case), giving the depth-2 analogue (1_C + 1_S + 1_T2) N = 1_Z3 of R798; in the exact d = 6 family (1024 genuine level-2 configurations) the formula holds with Z3 empty. Section 644.
- Round 1777 (Claude, item 120 round 3/10): no new audit since run 143. R817: in a d = 7 linear family, genuine level-3 nodes occur (179 of 400 samples) and the pendant-tree vector with the uniform selection rule lies in the left kernel in every case; the depth-2 formula of R816 holds throughout and its open case never occurs. Section 645.
- Round 1778 (Claude, item 120 round 4/10): no new audit since run 143. R818: the induction step of C1533 for every depth k, from F(k-1) and Z(k-1) = T(k-1), under two linear-algebra hypotheses (independence of the tree nodes, and Z(k) disjoint from the span of the earlier tree); exhaustive check on the 8192-member d = 7 family (12288 levels, 16640 nodes, no exception). F391: global span closure of the tree is false. Section 646.
- Round 1779 (Claude, item 120 round 5/10): no new audit since run 143. R819: hypothesis (N_k) of R818 is a consequence of independence of the earlier tree (proof by a coefficient count); within a level, pairs of nodes are independent modulo the earlier span (a dependent pair forces w + p into R_2, confirmed on a planted twin family); the hypotheses and the formula hold in every test (d = 4 exhaustive, d = 5 hill climbing, lifts, direct sums, planted trees of depth up to 4 at d = 8). C1534 reduced to C1535. Section 647.
- Round 1780 (Claude, item 120 round 6/10): no new audit since run 143. R820: C1535 proved (independence of the pendant level by the pred-component count; minimal dependent sets of three or more nodes in one level contradict (N_k) without using selection), so by R818 and R819 the pendant-tree formula C1533 holds for every 3-cycle and every depth. Exact checks: 48 dependent-triple systems at d = 8 and 4293 pendant-relation systems at d = 7, all linearly inconsistent. Section 648.
- Round 1781 (Claude, item 120 round 7/10): no new audit since run 143. F392: R819 (i) at k = 2 and R820 (a) used B(s, c2) = 0 for all cycle nodes c2 other than the attachment, but R796 (ii) allows B(s, succ(c)) = c (beta = 1, in fact frequent: 5238 selected pendants in the new data). R821 repairs both (pair lemma for pendants by components; the extra candidate v = p + q + succ(c_p) forces q + succ(c_p) into R_2) and extends R818 to R820 to every independent L-cycle, with the base F(1) for L >= 4 left as C1536. Planted trees with beta free on 3-, 4- and 5-cycles at d = 7, 8: no failure. Section 649.
- Round 1782 (Claude, item 120 round 8/10): no new audit since run 143. R822: the depth-1 formula C1536 for directed L-cycles, 4 <= L <= 8 (coset lemma with a rank-3 selection step valid for L >= 4, row lemma via a finite check on the cycle multiplication table, row sum of C from R806), so with R818 to R821 the pendant-tree formula holds at every depth for every directed cycle of length 3 to 8. F392 audit: R797, R798, R815, R816 handle beta correctly. Checks: d = 4 exhaustive, d = 5 hill climbing, planted 4- and 5-cycles with beta free. Section 650.
- Round 1783 (Claude, item 120 round 9/10): no new audit since run 143. R823: the tree vectors of all directed cycles of length 3 to 6 span the left kernel of N in every tested singular form (d = 4 exhaustive, d = 5 hill climbing, d = 6 lifts, direct sums up to corank 4, planted deep trees). Write-up Section 33: self-contained account of the pendant-tree theorem with the F392 correction. Section 651.
- Round 1784 (Claude, item 120 round 10/10): no new audit since run 143; pequalnp FETCH_HEAD unchanged (4db4bf9). R824: corank N = nu = tau in every form tested (all 2^24 forms at d = 4, d = 5 hill climbing, d = 6 lifts, direct sums up to corank 4). Item 120 closed (Section 652), item 121 opened.
- Round 1785 (Claude, item 121 round 1/10): no new audit since run 143. R825: a node of a directed cycle never lies in the pendant tree of a disjoint cycle (minimal-level argument with R809 and selection); hence pairwise disjointness of directed cycles (C1532) implies corank N = nu = tau and that the tree vectors form a basis of the left kernel (C1537, C1525e). Data: all pairs of directed cycles disjoint and all trees disjoint at d = 4 (exhaustive), d = 5 and in direct sums. Section 653.
- Round 1786 (Claude, item 121 round 2/10): no new audit since run 143. R826: a node of a cycle of length 4 to 8 has only its predecessor as nonzero in-neighbour (R809 plus R806), which gives a uniform proof of C1532 for all cycle pairs of length at most 8 (with R809 (e) for (3,3)); with R825 this proves C1537 (corank N = nu = tau) and C1525e (tree vectors form a basis of the left kernel) for every form without directed cycles longer than 8. F392 audit of R806, R809: no gap. Section 654.
- Round 1787 (Claude, item 121 round 3/10): no new audit since run 143. R827: hand proof of the row step of R822 (b) for every L >= 4, so the pendant-tree theorem, disjointness and corank = nu = tau with the tree basis hold for every form whose directed cycles have independent points; corank-one dependent cycles are linearly impossible for L = 6 to 12 (exhaustive over the dependency subsets). C1538 narrowed to independence of cycle points for L >= 9. Section 655.
- Round 1788 (Claude, item 121 round 4/10): no new audit since run 143. R828: corank-two dependent cycles are linearly impossible for L = 7, 8 (exhaustive) and in 5000 sampled cases at L = 9, 10; minimal inconsistency certificates for corank one range from 2 to L - 1 node groups, mostly image conditions on the support of the dependency, so a purely local proof of C1538 is unlikely. Section 656.
- Round 1789 (Claude, item 121 round 5/10): no new audit since run 143. R829: chord lemma for the induction on C1538 (a chord with a short cycle of length >= 4 contradicts the in-neighbour lemma; a backward 2-chord forces a corank-one dependency excluded up to L = 12), so C1538 reduces to chordless dependent cycles; no chords in any observed cycle. Section 657.
- Round 1790 (Claude, item 121 round 6/10): no new audit since run 143. R830: window lemma. A minimal dependent window of a directed cycle with predecessor outside its span is impossible (proof for m >= 4, exhaustive for m = 2 to 8); with the predecessor inside the span only one local pattern survives (exhaustive up to m = 8), and a rotation argument excludes it. Hence no cycle has a dependent set of at most 9 consecutive nodes, every cycle of length <= 9 is independent, and C1538 is reduced to the classification of the in-span case for windows of 10 or more nodes. Section 658.
- Round 1791 (Claude, item 121 round 7/10): no new audit since run 143. R831: hand proof of C1539 for m >= 5 (the equations E_k of a minimal dependent window with in-span predecessor leave a single pattern), so with R830 every directed cycle has independent points (C1538) and the left-kernel theorem is unconditional: for every normal form the directed cycles are disjoint, corank N = nu = tau = number of cycles, and the pendant-tree vectors form a basis of the left kernel. Section 659.
- Round 1792 (Claude, item 121 round 8/10): no new audit since run 143. R832: the left-kernel theorem gives an exact repair criterion for the witness form of C1500 at t = 2: modifying one row per cycle makes N invertible iff the nu x nu pairing of the row changes with the right kernel is invertible; checked against direct invertibility on 1.46 million repair choices (d = 4 exhaustive, d = 5, direct sums), and every tested form has an invertible one-per-cycle repair. C1521 and C1523 (t = 2) reduced to C1540. Section 660.
- Round 1793 (Claude, item 121 round 9/10): no new audit since run 143. R833: restriction lemma (right-kernel vectors supported in span(C) are exactly the right kernel of the restricted form), so every cycle carries a right-kernel vector in R_2 meets span(C); data show the whole right kernel is cycle-local (supports: cycle nodes, the zero node, second in-neighbours inside span(C)). With trivially intersecting cycle spans, predecessor-type repairs give a diagonal pairing matrix, reducing C1540 to C1541. Write-up Section 34. Section 661.
- Round 1794 (Claude, item 121 round 10/10): no new audit since run 143; pequalnp FETCH_HEAD unchanged (4db4bf9). R834: the right kernel inside each cycle span is one-dimensional and every cycle has an odd predecessor-type repair (all data), but spans of distinct cycles do meet (F393: all pairs at d = 4 and d = 5), so the diagonal reduction fails and C1540 is restated as C1542. Item 121 closed (Section 662), item 122 opened.
- Round 1795 (Claude, item 122 round 1/10): no new audit since run 143. R835: the t = 2 witness form of C1500 is proved with an explicit rule: on each directed cycle retarget any one node x to its predecessor (row [M_x y = pred(x)]); cycle nodes never lie in other cycle spans, the local right-kernel vectors form a basis, and the pairing matrix is the identity. Checked on all 191520 node combinations at d = 4 and on d = 5 and direct-sum data (no exception). Section 663.
- Round 1796 (Claude, item 122 round 2/10): no new audit since run 143. R836: with R835, the witness argument of R773 and R755 gives C1500 (rank dominance) at t = 2 for every normal form. At t = 3 the cycle structure breaks down (F394): corank N_3 differs from nu (both directions), cycles overlap, and the predecessor rule fails in 379392 forms at d = 4; the t = 3 witness statement is recorded as C1543. Section 664.
- Round 1797 (Claude, item 122 round 3/10): no new audit since run 143. R837: the t = 3 witness form C1543 holds for all 2^24 forms at d = 4 and in 1500 singular d = 5 forms, always with exactly corank N_3 modified witnesses; repairs use mostly rank-3 fibres and all target types. Conjecture C1544 (corank-many modifications suffice for every t). Section 665.
- Round 1798 (Claude, item 122 round 4/10): no new audit since run 143. R838: general k-row modification lemma (invertible iff the left kernel restricted to the modified rows and the pairing of the row changes with the right kernel are both invertible), confirmed on 234 million single modifications at t = 3, d = 4; condition (a) is never binding, (b) holds for most support fibres and for at least one in every form; C1544 at corank 1 reduces to C1545. Section 666.
- Round 1799 (Claude, item 122 round 5/10): no new audit since run 143. R839: the row changes at a fibre sum to the all-ones row, right-kernel supports are even, and a fibre admits an odd shift iff the pushforward of the right-kernel support under M_x is not even; C1545 becomes C1545 prime (the left-kernel support is not contained in the even-pushforward set E); exact checks on 40 million fibres. Section 667.
- Round 1800 (Claude, item 122 round 6/10): no new audit since run 143. R840: double counting proves C1545 whenever the pair-count function Phi is nonzero, in particular whenever B(sum of the left-kernel support, sum of the right-kernel support) != 0, which covers all t = 2 data and 87 percent of the corank-1 t = 3 forms at d = 4 (Phi covers all but 20160); F395: without the normal-form axiom C1545 fails (81 of 123 random symmetric maps with corank 1). Section 668.
- Round 1801 (Claude, item 122 round 7/10): no new audit since run 143. R841: a support fibre x with M_x s != 0 always admits an odd shift (linear test on its pushforward), so C1545 holds unless s = sum of the right-kernel support lies in the common kernel; at d = 4, t = 3 this leaves exactly the 151872 forms with s = 0, including none of the 20160 Phi = 0 forms. Section 669.
- Round 1802 (Claude, item 122 round 8/10): no new audit since run 143. R842: second moments of the right-kernel support give a quadratic test for odd pushforwards; in all 151872 s = 0 corank-1 forms at d = 4, t = 3 (and the d = 5 data) some support fibre passes it and no odd fibre needs a cubic test; C1546 restated as a degree-2 statement. Section 670.
- Round 1803 (Claude, item 122 round 9/10): no new audit since run 143. R843 and F396: a corank-1 form at d = 5, t = 3 (hill climbing seed 1805) has no repairable left-kernel support fibre and needs two modified witnesses, so C1544, C1545 and C1546 are false; C1543 (witness form) still holds in all tested forms. C1545, C1546 remain exact at d = 4. Write-up Section 35. Section 671.
- Round 1804 (Claude, item 122 round 10/10): no new audit since run 143; pequalnp FETCH_HEAD unchanged (4db4bf9). R844: the F396 form is stored and described (all pushforwards on the left-kernel support are doubled, 60 two-modification repairs); the corank-4 forms at d = 5 are repaired with 4 modifications. Item 122 closed (Section 672), item 123 opened.
- Round 1805 (Claude, item 123 round 1/10): no new audit since run 143. R845: off-support lemma (an off-support row change keeps the left kernel and moves the right kernel to the solution of N z = e_x2), giving an exact criterion for two-row repairs of corank-1 matrices, confirmed on all 1092 mixed pairs of the F396 form; no further F396-type form in 10200 more singular d = 5 forms and 1500 d = 6 lifts. Correction: the F396 right-kernel support sums to 24, not 0 (R844 text). Section 673.
- 2026-12-07, audit run 96 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 220 to 226, rounds 1359 to 1365). R402 (Lemma HARRIS), R403 (Lemma HARRIS-S): second AI audit: no gap found (exhaustive exact checks on 5 and 6 vertices). R406, Lemma FLOOR: ERROR in the order of the negative precision floor. In the author's own independent-degree model the most negative min-degree advantage at the matched law (k = 2 log2 n + 2, p = 1/2) is 2.1e-3, 2.9e-4, 3.5e-5, 3.8e-6, 2.6e-7 at n = 3200, 12800, 51200, 204800, 1e6: of order k^3 log n/n^2 (first-order cancellation by mean matching), not k^2 sqrt(log n)/n^(3/2), which is an extrapolation from n <= 800. Consequently F207 (refutation of the matched clause of COMP, R404), the cap of about 1.5 log2 n negations and the necessity of C1319 are not supported for large n; the values at n <= 800 are reproduced and confirmed on true graphs at n = 200. R406, Lemma TWODIR: ERROR in the slice count (2^(t+1) - 1 slices, not 2t + 1; corrected inequality 1 - 2 eta <= 2^t max adv^+ + (2^t - 1) max adv^-; conclusions unaffected). R404 (COMP) (ii): false as stated (positive, not negative, first-order advantages for d < d*; already corrected by the author in Section 224). R407 (Lemma MDW): (i) reproduced; ERROR in (ii): the negative advantage is the density term a(0) - null (-9.8e-3 at n = 800), the planted layers 1 to 4 are positive (+5.8e-3); 'absorbed by the allowance of R385' is unverified. R405 (SIGN): (i) no gap found as a first-order identity; scaling of (ii) pre-asymptotic. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 96); Auditor revision of run 96 in the proof file; script audits/scripts/audit_r1359_r1365_harris_floor.py.
- 2026-12-07, audit run 96, second part (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Section 227, round 1366, Lemma DC1, R408). The degree-corrected law Yc and its CLIQUE_k separation: no gap found (means exact). ERROR in the reading of the Monte Carlo table: the exact edge-count advantage of Yc is 4.5e-4, 1.5e-4, 4.1e-5 at n = 200, 400, 800 (order k^2/n^2), so the entries -0.0024, +0.0031, -0.0074 are selection noise of the max over thresholds; the min and max degree residuals at n = 200 are real (split-sample +0.0063 +- 0.0011, -0.0040 +- 0.0011) and equal the independent-degree model (reduced degree variance of clique vertices), which gives 0.29 k^2 ln n/n^2 up to n = 12800, so 'residuals of the same size at n = 400, 800' is not supported. Codegree and triangle statistics not re-measured. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 96, second part); script audits/scripts/audit_r1366_degcorr_edgecount.py.
- 2026-12-07, audit run 97 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 228 to 231, rounds 1367 to 1370). R410 (Lemma QSF-ACC): second AI audit: OPEN GAP. The AND-gate step treats [K_A] AND [K_A'] as [K_(A u A')]; under the dominated law Y = X + K_k the closure loss (both cliques present, union clique absent) is not charged and is of constant order per gate (p^2 (1 - p^4) = 0.016, 0.15, 0.004 for two disjoint edges at k = ln n, (ln n)^2, (ln n)^3, n = 2^64; exact example on 6 vertices: adv(m) = 0.100 against a stated right side 0.036). The upper bound is unproved; the obstruction results OBST, OBST-V, CLQF, F209 to F211 lower-bound the stated charge and are unaffected; the positive targets C1320, C1320' lack this term. R409 (Lemma MOM): ERROR in two null reference values (sum codeg^2 null computed with p instead of p^2 inside K: shift -0.0024 sd at n = 200, not -0.0146; triangle variance lacks a factor 2: shifts +0.0068, +0.0027, +0.0008 sd); the degree dispersion statistic sum deg^2 - 4E^2/n is shifted by -0.037 sd, so the degree extremes of Yc are explained by a second-moment shift. R411: OBST-V second AI audit: gap repaired (constants; holds for l >= 3 and every S >= 2, false for l = 2 with small S); HARRIS-AND: Harris step no gap found, event corrected. R412 (CLQF): second AI audit: no gap found; F211: the boundary (ln n)^3/(ln l)^2 is (ln n)^2.15 to (ln n)^2.30 for n = 2^64 to 2^1024, not (ln n)^3, and a window of term sizes between OBST-V and CLQF is covered only for S = n^(ln n). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 97); scripts audits/scripts/audit_r1367_r1370_moments_accounting.py, audits/scripts/audit_r1370_clqf_boundary.py.
- 2026-12-07, audit run 98 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 232 to 239, rounds 1371 to 1378). C1322' (Section 239, refined target of item 80) is false: for tribes (OR of m ANDs of width w, independent leaves with q^w = 10/m) with relative advantage delta on the leaves of half of the tribes, sum |phi| = delta w m/(2 (m - 1)) to first order while max a/q = delta and sum_j q_j Inf_j(R; q) < 1; exact ratios 5.26 to 1347 for m = 20, w = 10 to 2560 (linear in the number of leaves). R413 (RANDF): second AI audit: no gap found; the kernel criterion was completed for every kernel size (exceptions: l = 3 at p near 1, families larger than C(n,l)); RANDF also covers the window of term sizes left open in run 97. R415 (TL) part (ii): overstated, the vanishing charge of early gates is the coincidence J q = 1. R414, R416, R417, R418, R420: second AI audit: no gap found. Added to R418: W_j <= 3 for every monotone remainder (sum_(i != j) q_i Int t |d_ij R~(t q)| dt <= 2). R420 corollary (i) applies to flat ORs only. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 98); script audits/scripts/audit_r1371_r1378_differential.py.
- 2026-12-07, audit run 99 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 240 to 246, rounds 1379 to 1385). (1) C1322' is still listed as open or supported (Sections 240, 244, 245, OPEN_PROBLEMS) although it is false (run 98); the claim of Section 240 that it holds with C = 2 on the tested class is also wrong: R = (x_0 x_1 x_2) OR (x_3 x_4 x_5), q = 0.99, signal on the first term, gives ratio 2.91 (width 4, q = 0.995: 3.92). No proved statement of Sections 241 to 246 uses C1322'. (2) R428 (JH): second AI audit: gap repaired. The displayed envelope max{e^(Delta/2 - 1), sqrt(Delta/e)} is exponential in Delta and does not give the stated sqrt(Delta) growth nor C1324 for Delta = O(polylog n); refined and proved: adv <= g(l) e^(Delta/2 - 1) for Delta <= 1, adv <= g(l) sqrt(Delta/e) for Delta >= 1. (3) R421, R422, R424, R425, R427: second AI audit: no gap found; tables of R421 and R427 reproduced exactly; mediant bound proved for edge-disjoint terms. R423, R426 numerical, not rerun. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 99); script audits/scripts/audit_r1379_r1385_coupling_jh.py.
- 2026-12-07, audit run 100 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 247 to 253, rounds 1386 to 1392). R429 (SM), R430 (MSF), R431 (LOD), R432 (TRI), R433 (L4), R434 (STARS), R435 (GATE): second AI audit: no gap found in the proved statements (L4 and GATE confirmed by exact enumeration; STARS non-robustness completed for kernels not containing B, needs beta < 1 - p). (1) C1326, construction part, is true for every fixed depth by the exact product formula (tree families B + c_1 + ... + c_j + v, mu_B >= (c_p ln(1/beta))^(l-2), about ln(1/beta)^(l-2) p^(-(C(l,2)-1)) vertices; l = 5 checked: mu_B/ln(1/beta)^3 = 0.93 to 1.00); hence C1325 (fixed exponent of ln(1/beta)) is false whenever k grows with n, e.g. D about 7.6e9 at n = 2^64, k = 44, l = 5. (2) Interface: LOD and L4 assume kernel robustness (Section 233); for disjoint-petal sunflowers (Section 230) the l = 4 bound carries a factor p^(-3), attained by stars. (3) Section 253, Part (2): the nested-star claim is not an application of GATE (R is an OR of families with different gates); supported at leading order only. (4) Numerical corrections: Section 247 Delta/mu for l = 4 (0.128 and 0.282, not 0.05 and 0.30); Section 251 table boundaries (exact maxima m = 140, 362, 1819 and t = 90, 230, 1165; the author's K_372 at p = 0.2 and K_(95,95) at p = 0.3 are robust); Section 253 second-order terms (1.5% of the first term at beta = 1e-3; leaf pairs added). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 100); script audits/scripts/audit_r1386_r1392_overlap_gate.py.
- 2026-12-07, audit run 100, second part (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 254, 255, rounds 1393, 1394). R437 (Lemma PIV): second AI audit: gap repaired (statement). As worded (N_a = number of all pivotal a-sets) the bound equals the expected number of pivotal subsets of K, at least 2^(k-2) times its a = 2 term (0.50, 0.62, 0.37 against the tabulated 0.047, 0.067, 0.046 at n = 60, k = 6), and does not contain R402. The proof gives, and the table computes, the version with pivotal sets V' inside a term T with E(T) subset N + E(V') (PIV'); minimal pivotal sets give a sharper valid form (PIV''). Exact check at n = 6, k = 3 on 120 families: adv <= PIV'' <= PIV' <= HARRIS. Item 82 should use PIV' or PIV''. R436 (Lemma MK, recorded as numerical): the inequality adv <= sum over kernels of the GATE bounds is a theorem (adv(OR_j A_j) <= sum_j adv(A_j) under the monotone coupling). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 100, second part); script audits/scripts/audit_r1393_r1394_pivotal.py.
- 2026-12-07, audit run 101 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 256 to 262, rounds 1395 to 1401). R438 (PAIR), R439 (MIX), R441 (PIVG), R442 (TV) parts (i), (ii): second AI audit: no gap found. R442 (iii) and R443 (COVER): second AI audit: gap repaired: with PIVG's on-switching sets the bound is false (m = e OR f, approximator e, k = 2: (1 - p)/6 > (1 - p)^2/6); valid with two-sided minimal switching sets (TV) and with on-switching sets for downward, off-switching sets for upward substeps (COVER). R444 (CAP) and F222: second AI audit: OPEN GAP: the 'proved lower estimate' is a heuristic (inequality and Harris in the wrong direction) and the claim for every gate with inputs on with constant probability is false (f_1 = f_2 gives D = 0); proved replacement: two-sided pair capacity >= ([k]_2/[n]_2) Var_X(D)/p for every event D, so F222 holds only for gate errors of constant variance under X. Also: Section 260 'E|Pi_2| of order n^2/k^2 for every circuit computing CLIQUE' does not follow (contradicted by Section 261); MIX 'exact fact (ii)' is false as an equality; MIX table rows with l = k - 1 are truncation artefacts; NS2 remaining kernels need beta < 1 - p. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 101); script audits/scripts/audit_r1395_r1401_pivotal_cover.py.
- 2026-12-07, audit run 102 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 263 to 269, rounds 1402 to 1408). R451 (D2): second AI audit: OPEN GAP: step (ii) uses Harris in the wrong direction (counterexample: S copies of one gate, beta = 1 - P_1, sum_j P_j = S P_1), so (iii), (iv) and 'C1336 holds for depth-2 circuits with edge-disjoint inputs' are not proved as worded; proved replacements: gates with pairwise edge-disjoint supports, or the extra Janson term Delta', or the pair part alone (Russo); also 'both inputs off' does not imply switching size > l. R450 (TWO-OFF): (i), (ii) no gap found; last clause of (iii) and the count in (iv) false for fan-in >= 3 (edges 01, 12, 23), second AI audit: gap repaired (minimal on-switching sets are unions of M(T_i) over the off inputs; d = 2: kappa_(>l) <= L^2 [k]_(l+1)/[n]_(l+1)). R445 (DIST) (i)-(iii), R448 (DROP3), R449 (CAPS) (i): second AI audit: no gap found; DIST (iv) 'bounded overlap' is false asymptotically; F223 holds for errors at level l + 1 with l + 3 < k; PROP (R446): K4 gates feed nothing in the circuit as written. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 102), audits/scripts/audit_r1402_r1408_twooff_d2.py.
- 2026-12-07, audit run 103 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 270 to 277, rounds 1409 to 1416). R459 (KILL): ERROR in (i): the re-weighted expansion terms count t-sets of on singly-pivotal leaves, not minimal kill sets (counterexample AND(a,b), t = 2); second AI audit: gap repaired: adv <= (1 - beta)((1 + rho*)^W - 1), which implies the stated (iii). R453 (SHARE): constant in (iii) is 4, not 2 (exact counterexample, four disjoint edges, n = 8); (iv) 'nu <= 1/(1 - m)' is false (correct: Lemma NU); second AI audit: OPEN GAP for the output step of R453 (iii), R454 (iii), R455 (iv) under sharing (ln(1/beta) + Delta_W/2, Delta_W grows with fan-out). R452 (D3) statements, R455 (i)-(iii), R456 (NU, INF), R457 (i), R458 (EXP): second AI audit: no gap found; D3 sharpened to 2^A rho* ln(1/beta). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 103), audits/scripts/audit_r1409_r1416_small_exp_kill.py.
- 2026-12-08, audit run 104 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 278 to 280, rounds 1417 to 1419). R462 (EXACT) (iii): ERROR: the overlap terms of (ii) are not smaller than the V = K term; the j = 2 term (k-clique of X minus one edge inside K) is about k^4/(2 n^2 p), so small-t switches of exact circuits are n^(-2+o(1)) p^(-1), not superpolynomially rare (cover detector, n = 100, k = 5: 0.0275 against 2.3e-4); second AI audit: gap repaired in the polynomial form; R466 (a) quotes the false exponent. R461 (CERT) (iii): second AI audit: OPEN GAP (applies R460 (iii) to edge-sharing leaves and uses the conjectural C^t). C1344 (a): false with an absolute constant (t leaves through one vertex: gamma_A about (n/k)^(t-1) (2/m)^t, exact). R460, R461 (i)-(ii), R462 (i), (ii), (iv): second AI audit: no gap found. No status changed. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 104), audits/STATUS.md row 26c-42zs.
- 2026-12-08, audit run 105 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 282 to 285, rounds 1421 to 1424). 'Razborov part alone gives S >= n^(0.44 k)' (R464 table, C1348, C1349, R467 summary): second AI audit: OPEN GAP: the table ignores the positive errors of plucking (third sum of RZ (ii)); with P <= k petals of size k/2 one plucking step with a core of at most one vertex errs with probability at least 1 - 10^(-192); pricing it (P >= p^(-C(l,2)), Erdős-Rado term bound) leaves n^(Theta(sqrt(k))) at best (n^2.8, n^4.7, n^8.5, n^15.8 at 64 to 4096 bits). R464 (iii): GAP, second AI audit: gap repaired (kappa_large needs inputs with at most L terms: pluck after AND gates too). R464 (i), (ii), R465 (iii), R466 inequality: no gap found; two minor corrections (PATH (i) 'so C~ is off'; SMALLC 'inside K'). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 105); script audits/scripts/audit_r1421_r1424_rz_path_smallc.py; annotations and Auditor revision in the proof file. No status changed.
- 2026-12-08, audit run 106 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 286 to 288, rounds 1425 to 1427). R468 (CHAIN1) (i)-(iii), R469 (TREE) table, R470 (UNC) (i)-(ii) and table: second AI audit: no gap found (tables reproduced independently). R468 (iv): 'V = K with probability tending to 1' is false unconditionally (X has a k-clique with probability 1 - beta); second AI audit: gap repaired (condition on X clique-free; Harris; bound k n^(-1+o(1))). R470, OR-chain rate 'exp(-C(L2,2) p^3)': ERROR in the estimate (contradicted by the section's own table); exact value P[Bin(L2, p) <= 1] * P[no full-degree vertex in G(L2, p)] (0.151, 2.9e-5, 1.1e-21 at k = 44, 177, 710); the conclusion 'share tends to 0' (F231) is unchanged. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 106), audits/scripts/audit_r1425_r1427_chain_trees_unc.py.
- 2026-12-08, audit run 107 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 289 to 292, rounds 1428 to 1431). R472 (SHAPE): (i), (ii) no gap found; the general claim 'R_F >= n^(-o(1)) only for certificates containing K_k minus O(1) edges' is an ERROR (counterexample: complete (k/2)-partite graph with parts of size 5, R_F >= (10 p)^(k/2) - 1 = 10^3.55 at n = 2^64, no K_k minus fewer than k/2 edges inside); consequence (iv), C1352 and the core-free term of R473 (i): second AI audit: OPEN GAP (a bound on the sum over core-free certificates of P[F in Y] - P[F in X] is missing). R473 (CORE) (ii): ERROR in the displayed second moment mu^2/(mu + Delta) (independent pairs dropped; n = 6, k = 3, p = 0.3: exact 0.9199 < 0.9627); second AI audit: gap repaired (P >= 1/(1 + 1/mu + Delta/mu^2), mu_G <= ((1 - beta)/beta)(1 + Delta_G/mu_G)); (iii) proved for extension-free certificates only; table of (iv) reproduced. R471 (DENSE) first moment, R474 (ONE) for an X-independent tree: second AI audit: no gap found. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 107), audits/scripts/audit_r1428_r1431_dense_shape_core_one.py.
- 2026-12-08, audit run 107, second unit (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 293 to 295, rounds 1432 to 1434). R475 (CAND) (iv), C1355, hypothesis (H5) of R477: ERROR in the displayed bound (the leaves of the canonical tree are selected by K, so the unconditional E_K[C(N(K),2)] does not apply; counterexample at n = 2^64, k = 44: displayed below 10^(-64), true probability at least 0.329; the rate n^(-Omega(1)) also needs mu >= n^(Omega(1))); second AI audit: OPEN GAP, replacement hypothesis (H5'): sum over all leaves of P[leaf in T(K), N(K) >= 2] P[leaf off in X] <= n^(-c). R475 (ii): false intermediate display mu^2/(mu + Delta), conclusion true by Chebyshev: second AI audit: gap repaired. R476 (XS) (i): ERROR in the minimum of E(H) (two balanced disjoint cliques: 121, 1936, 31506 edges, not 193, 3658, 62131); second AI audit: gap repaired (bound p^(about L2^2/4); conclusion unchanged). R476 (ii), (iii) and the combination in R477: second AI audit: no gap found; R477 stays conditional on four unproved hypotheses. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 107, second unit), audits/scripts/audit_r1432_r1434_cand_xs.py.
- 2026-12-08, audit run 108 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 296 to 300, rounds 1435 to 1439). R480 (CUT) (ii): ERROR in the existence claim: a fan-in-2 certificate need not have a cut of nodes with unions in [s, 2s] (counterexample: caterpillar / chain certificate; at k = 44, s = 11 the minimal nodes cover 10 of 946 leaves; such a cut exists iff the certificate is s-balanced). (i), (iii), (iv) hold for any cut, so R480, table (v) and C1359 (S >= n^(0.18 k)) are valid only under the hypothesis of the section title; for arbitrary monotone circuits the same counting gives about n^2 only: second AI audit: OPEN GAP. R481 (CORECUT): no gap found, inherits that hypothesis. R482 (SPREAD) (ii): the threshold Sigma(R) <= 1/2 gives P[off] <= 1/mu + 1/2, not the (1 + D)/mu needed, and 'D = O(1) for near-random families' fails for mu above about n^2 (every family has D >= mu C(u,2)/(C(n,2) p) - 1); (iii): display has min where max is needed (counterexample: input gate x_e). Second AI audit: gap repaired (Janson's inequality with Sigma <= 1/(4 ln(1/N*)), exponent of R changes by at most 0.015; C1361 unchanged). R478 (LOCAL), R479 (MIX0): no gap found (two unstated hypotheses in R478 (i)). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 108), audits/scripts/audit_r1435_r1439_cut_spread.py.
- 2026-12-08, audit run 109 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 301 to 305, rounds 1440 to 1444). R483 (PIECES) (ii): ERROR in the bound P[g off in X] <= (1 + D_core) exp(-N p^(C(c,2)) q) (counterexample: all triangles on 6 vertices, p = 0.7: exact 1.112e-2 > 5.67e-3; violated for all n >= 175 at the section's densities); repaired by Janson: cost of a gate <= 2(1 + D) max_i N*_(c_i)/(e m0) with D the Janson ratio of the whole accepted family; second AI audit: gap repaired, still conditional on the cut hypothesis of R480 (OPEN GAP of run 108). R484 (ANCHOR) (i): gap repaired by a hypothesis (all accepted cliques contain the anchor). R485, R486: Rossman's n^(k/4) theorem is for constant k, for computing k-Clique on G(n,p) at two thresholds; the planted-versus-null case at k = ln n is covered by Blasiok-Meierhofer (CCC 2025), not by Cavalar-Kumar-Rossman; F235, F236 unchanged. R487: no gap found. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 109), script audits/scripts/audit_r1440_r1444_pieces_anchor_slice.py.
- 2026-12-08, audit run 109, second unit (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 306 to 310, rounds 1445 to 1449). R488 (MIXED-RATIO) (ii): ERROR for large nu (the product [M-f]_nu/[M-K2-f']_nu is not bounded by ((M-f)/(M-f-K2))^nu; counterexample n = 6, k = 3, N = complement of a triangle: R = 22.75 > 20.09); corrected bound exp(nu K2/(M - f - K2 - nu + 1)); second AI audit: gap repaired (unchanged for nu = o(M)). R488 (iv) and R489 (iv) (mixed cut inequality): the cut inequality charges the excess R - 1, not the ratio R, and 'max R(g) <= max N*_u exp(...)' is false (R = 1.506 against N*_3 = 0.65 at n = 12); second AI audit: OPEN GAP, superseded by the author's Section 310 (1) and F237. R489 (i)-(iii), R490 (ii), R491 (i), R492 (i): no gap found (three MINOR). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 109, second unit), script audits/scripts/audit_r1445_r1449_mixed_slice.py.
- 2026-12-08, audit run 110 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 311 to 315, rounds 1450 to 1454). R493 (SLICE-LITERAL-ERROR) (i): the slice sentence is false (ERROR: the increasing function T_m(x_(-e)) equals NOT x_e on the slice, error 0); corrected to: increasing f with minterms of at most s edges has slice error at least min(p,1-p) - (1-p) s/m, which keeps (ii) and F238 for clique terms on o(n) vertices; second AI audit: gap repaired. R496 (v) / R497 (i) (embedding): GAP, padding an n-slice graph does not give the N-slice law; repaired by resampling the inner edge count (null side exact, planted side within O(k^2/n)); second AI audit: gap repaired. R497 (ii) (shrinking inequality): second AI audit: OPEN GAP (exact clique size of the sub-instance), without consequence for F241. R495 (iii) is withdrawn by R496 (pointer added). R493 product case, R494 (a), R495 (i)-(ii), R496 (i)-(iii): no gap found, numbers reproduced. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 110), script audits/scripts/audit_r1450_r1454_slice_barriers.py.
- 2026-12-08, audit run 111 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 319 to 328, rounds 1458 to 1467). R506 (QUAD-CLOSE) (i): the bound P[t >= 3] <= (2r (k/n)^2)^3 is false (ERROR: three edges of a triangle; 7.42e-4 against 6.4e-5 at n = 100, k = 10, r = 2), and (ii) has a GAP for r of order (n/k)^2 or more; repaired by restricting to a nonsingular principal submatrix of constant order 2 r_0: assuming C1377, adv <= (1 - 2p^2)^(r_0) + r_0 (k/n)^2 for all half-ranks r >= r_0, so the conclusion of (ii) stands; second AI audit: gap repaired. R510 (RECURSE) (ii): the clause 'and for the pairs of a good matching' is false with the symplectic complement (ERROR: edges 01, 04, 05, 12, 13, 23, pivot (0,1); 360 failing pairs on 6 vertices); not used later; corrected by annotation. R501 to R505, R507, R508 (i), R509 (i), R510 (i): no gap found (four MINOR); C1377 confirmed exhaustively for all graphs on 7 vertices at 41 values of q. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 111), scripts audits/scripts/audit_r1458_r1462_rank_bias.c, audit_r1458_r1462_checks.py, audit_r1463_r1467_rec.py.

- 2026-12-08, audit run 112 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 329 to 341, rounds 1468 to 1480). R520 (LEVEL-CHAR) (i): the second half of the proof does not follow as written (GAP); repaired by a short proof from the one-vertex rank rule; statement unchanged; second AI audit: gap repaired. R521 (INDEG) (i): the partial proof is completed by a new lemma (if S0 is bad and T = S0 - w, then a_T and b_T are not both in col(A_T)), which proves C1388 (b) for every pivot; second AI audit: gap repaired. R523 (MIN-FILL) (ii): ERROR, experiments/s41/r1480_rules.py counts created edges only, not the fill pairs A2_ij != A_ij of R523 (i); with the stated definition the unique minimum-fill pivot (3,8) of the F245 graph [108, 196, 499, 385, 100, 213, 183, 366, 140] violates Hall, so the table row is false; C1389 is false under both counts (as the author records in Section 342, F246); no later statement depends on it. C1387 and C1388 (a) false (author's F245, reproduced). R511, R512, R513, R514, R515 (i), R518 (i), R519, R520 (ii), R523 (i): no gap found; all tables reproduced. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 112), scripts audits/scripts/audit_r1468_r1472_inject_canon.py, audit_r1468_r1471_cubic_planted.py, audit_r1473_r1480_hall_structure.py.
- 2026-12-08, audit run 113 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 342 to 348, rounds 1481 to 1487). No gap found in R526 (i), R527 (i), R528 (i), R529 (i), R530; the closed formula of R529 equals the coefficients computed directly from Schur complements, and C1393 holds, on all labelled graphs with at most 7 vertices (independent program). C1390: the clause 'This is (REC) itself' is false (ERROR in a side clause; C1390 is sufficient for (REC), not equivalent; 7-vertex counterexample in the annotation); nothing depends on it. R524 (i), (ii): counts valid only for the one-sided fill and tie rule of experiments/s41/r1481_minfill.py; with the fill pairs of R523 (i), C1389 already fails at 7 vertices (masks [50, 77, 82, 50, 13, 73, 38], unique minimum-fill pivot (2,6)); conclusion F246 unchanged. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 113), scripts audits/scripts/audit_r1481_r1487_c1393.c, audit_r1481_r1484_rec.py.
- 2026-12-08, audit run 113, second unit (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 349 to 352, rounds 1488 to 1491). R531 (CLOSED-FORM) and R534 (DROP-OMEGA): no gap found; both verified exhaustively on all labelled graphs with at most 7 vertices with independent code; C1394 (N_bad <= P1) holds for order at most 7. Section 351.2 (R533): ERROR in the table and title, max b(U) at N = 6 is 8, not 2 (experiments/s41/r1490_perU.c itself prints 8), the joint counts are a truncated window and 'b = 2 occurs only with I = 6' is false; C1396 (a) was false already at N = 6 (hand example: edges 01, 02, 03, 05, 14, 23, b(U) = 3); corrected by annotation, no later statement depends on it. R532 reproduced with the author's programs only. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 113, second unit), script audits/scripts/audit_r1488_r1491_closed.c.
- 2026-12-08, audit run 114 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 353 to 356, rounds 1492 to 1494). Lemma J1-FORM (a), (b), (c) of R536 and the star-image lemma of R537: no gap found, rederived and verified exhaustively against ranks on all labelled graphs with at most 7 vertices. F250 (local Hall C1395 fails at N = 8), the counts of R535 and the first row of the EXT-HALL table confirmed with an independent implementation; all other tables reproduced with the author's programs (seeds 1492, 1493, 1494, not recorded in the text). Section 353.1: ERROR in a descriptive sentence, the tight images of the uniform load at N = 7 are not all of the pendant-star shape (90720 of 305760 have |Z| = 3 with three 5-vertex sets, b = 2, I = 6; example: 0 adjacent to 1..6, 1 adjacent to 2, 3, 4, image ({0,5,6}, 0, 1)); annotated, no later statement depends on it. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 114), script audits/scripts/audit_r1492_r1494_j1_hall.c.
- 2026-12-08, audit run 116 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 364 to 368, rounds 1502 to 1505). ERROR in conjectures: C1402 (revised, s <= 1/2), C1403 (every j), and consequently C1406, C1407 and the bound |E_p[(-1)^C]|^2 <= (1 - s^3/2)^nu are false. Counterexample C_m = (x_1 + ... + x_m)(y_1 + ... + y_m)(z_1 + ... + z_m): nu = m but rank(M_T) <= 2 for all T; j = 2 fails for m = 2 (6 variables) at every s > 0, j = 1 (P(M_T = 0 on T) <= (1 - s^3)^nu) fails for m >= 16 at s = 1/2, the bias bound for m >= 9 at p = 1/2 and m >= 90 at p = e^(-2). R552 (nu = 1), R554 (nu = 2), the Deletion Lemma and the implications R547, R548 (368.1) are not contradicted. GAP repaired in R545 (QUAD-THM): the explicit threshold lacks log2(1/eps) and an o(1); correct condition (2 - 4 delta) log2 n >= ln(2/eps)/lambda + log2(1/eps) + o(1), lambda = 0.0373 (natural logarithm); the quadratic theorem is otherwise unaffected. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 116), scripts audits/scripts/audit_r1503_product_counterexample.py, audits/scripts/audit_r1502_r1505_cubic.c.
- 2026-12-08, audit run 117 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 369 to 378, rounds 1506 to 1514). ERROR in conjectures: C1409 (bias form E_T[2^(-X_T)] <= (1 - s^3/2)^nu, declared live target in R555) and C1407 (pure fibre bound) are false for general nu; counterexample C_m = (x_1 + ... + x_m)(y_1 + ... + y_m)(z_1 + ... + z_m) of run 116 (nu = m, X_T <= 1, E_T[2^(-X_T)] >= 9/16 - o(1)): C1409 fails from m = 9 at s = 1/2 (m = 43 at s = 0.3), C1407 from m = 16. Both hold for nu <= 2: R554, R556, R557 reproduced by an independent enumeration (4172 classes, 136,708,096 fibres, 73312 profiles, 33780 polynomials) with an exact Bernstein certificate on [0, 1/2]; R551, R552, R553: no gap found. The phrase 'null bias controlled by C1409' in Sections 379, 380 is valid only for nu <= 2. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 117), Auditor revision at the end of the proof file; scripts audits/scripts/audit_r1511_r1514_nu2.c, audit_r1511_r1514_cert.py, audit_r1512_c1409_counterexample.py.
- 2026-12-08, audit run 119 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 388 to 396, rounds 1524 to 1531). ERROR in R569 (391.1 DEG-D-PLANT): the factor '(1 + o(1))' is false for degree d >= 4 at fixed p; the conditioning of all d - 2 directions on E(K) costs c_d^(-C(k,2)) with c_d = (1 - s)(1 - s_2)...(1 - s_(d-2)) (c_d >= 0.7293 at p = e^(-2)), and no rank loss occurs. Corrected statement: |bias P_K|^(2^(d-2)) <= c_d^(-C(k,2)) E 2^(-rank M[U,U]/2) (verified exactly for d = 4 on small cases; counterexample to the printed display: P = (x_e + 1) C). GAP, not repaired: the conditional AC0[parity] corollary 391.2 is not a theorem as written (undefined hypothesis, insufficient constant for d >= 4); it is superseded by 396.4 and nothing depends on it. No gap found in R568 DEG-D-BIAS, R571 STS-SIGMA, R572 COSET-BLOCK / STS-BIAS, R573 COUPLING-D / LOW-R3 / R3-REDUCTION (conditional on C1417 and on the quoted Kaufman-Lovett theorem, not read by the auditor), R574 SPARSE-VDC / TRI-GROUP (phi(5) = 0.923893438640 recomputed in 40-digit arithmetic; thresholds 295 / 585 confirmed). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 119); Auditor revision of run 119 in the proof file. No status changed.
- 2026-12-08, audit run 120 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 397, 398, rounds 1532, 1533). No gap found in R575 (TRI-QUAD: block structure, RANDOM-RANK, constants 0.000499 and 2.77e-5; table 397.5 reproduced) and in Lemma DET-ENTRY (R576). ERROR in the statement of conjecture C1420, repaired by annotation: the planted functional is not <= exp(-c_s n^2) for all k (it equals 1 for k >= n - 1); corrected form: exp(-c_s (n - k)^2) in the planted case (what R575 proves for s = 3), consequence adv <= exp(-c_s (n - k)^2 / 2^(C(s,2) - 2)). MINOR: 'TRI-QUAD beats TRI-GROUP from n - k = 560' holds only for all n - k >= 621 (non-monotone bound). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 120); Auditor revision of run 120 in the proof file. No status changed.
- 2026-12-08, audit run 121 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 402 to 411, rounds 1537 to 1546). GAP repaired in R586 (the reduction of 408.2 / 408.3 to C1429 does not match the law of (h, T) produced by SPLIT-PIVOT; direct argument gives the partitioned quantity of 410.3, target C1430). No gap found in R580 to R585, SPLIT-PIVOT, R588, R589. 28 annotations and two Auditor revision sections in the proof file; scripts audits/scripts/audit_r1537_r1540_star.py, audit_r1541_r1546_deletion.py. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 121).
- 2026-12-08, audit run 122 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 412 to 418, rounds 1547 to 1553). Corollary of 414.2 corrected (Jensen direction; hub counterexample); conjectures C1433 and C1436 false as stated (counterexamples), C1436' proposed with the auditor lemma RAINBOW-BOX; no gap found in the proved lemmas of R590 to R596. Ten annotations and one Auditor revision section in the proof file; script audits/scripts/audit_r1547_r1553_pivot.py. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 122).
- 2026-12-08, audit run 123 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 419 to 425, rounds 1554 to 1560). Refutation of C1439 (F300) completed (arank <= 3 r3; restricted first moment covering removed low-r3 parts); open gap recorded in the implication 'C1440 implies cubic C1373' (planted half missing; corrected branches (II'), (II'') proposed); no gap found in the proved statements of R598 to R603. Twelve annotations and two Auditor revision sections in the proof file; scripts audits/scripts/audit_r1555_r1559_matching.py, audits/scripts/audit_r1560_deletion.py. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 123).
- 2026-12-08, audit run 124 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 426 to 432, rounds 1561 to 1567). FLAT-LINEAR step (i) completed; two intermediate statements of FLAT-LEVEL corrected (q/2; exp(-c m)); C1444 false as stated, C1444' / C1444'' proposed; open gap recorded in 'C1441 implies cubic C1373'; no gap found in R604, R605, R608 (i)(ii), R609, R610. Eight annotations and one Auditor revision section in the proof file; new script audits/scripts/audit_r1561_r1567_flat_code.py.
- 2026-12-08, audit run 125 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 433 to 439, rounds 1568 to 1574). ROW-BLOCK (ii) intermediate statement corrected (qm/4 columns, complete proof), hypothesis ad in S added to ROW-BLOCK (i); quantifiers of C1448 / C1449 / C1451 made explicit; no gap found in R611 to R615. Seven annotations and one Auditor revision section in the proof file; new script audits/scripts/audit_r1568_r1574_dual_chain.py.
- 2026-12-08, audit run 125, second unit (second AI audit, WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 1 to 6). QUAD-THM threshold restated (3.5); VDC2 hypothesis interval corrected (4.1); open gap recorded in 'C1415 implies cubic C1373'. Four annotations and one Auditor revision section in the write-up; new files audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md, audits/scripts/audit_writeup_lowdeg_s1_s6.py.
- 2026-12-08, audit run 126 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 440 to 444, rounds 1575 to 1579). Proof of LIGHT-SUBSPACE (441.4) repaired by an auditor note (pivot columns instead of the false echelon ordering); hypothesis t <= r + 1 recorded for 440.1; prefactor 2^t recorded for 442.1 (iii). Seven annotations and one Auditor revision section in the proof file; new scripts audits/scripts/audit_r1575_r1577_pattern_chain.py, audits/scripts/audit_r1578_fiveflat_mc.py.
- 2026-12-08, audit run 127 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 447 to 451; S4_CHAIN_CLAUDE.md). Five annotations and one Auditor revision section in MILESTONE_B_FILTERS_CLAUDE.md (open gap in 447.3 stated precisely with the lemma DROP; proof of the one-variable inequality of 449.2 supplied); one annotation in WRITEUP_LOWDEG_PLANTED_CLAUDE.md Section 13.3; three annotations and one Auditor revision section in S4_CHAIN_CLAUDE.md (no gap). New: audits/AUDIT_S4_CHAIN_CLAUDE.md, audits/scripts/audit_r1582_r1584_arank.py, audit_c1459_exhaustive_n6.c, audit_s4_chain_step3.py.
- 2026-12-09, audit run 129 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 459 to 461). Three annotations and one Auditor revision section in the proof file (after Section 461): single-apex C1465, C1466, C1467 false as stated, corrected forms recorded; S-mask gap of 461.3 (a) repaired. New script audits/scripts/audit_r1594_r1596_apex.py.
- 2026-12-09, audit run 130 (second AI audit, S6_CHAIN_CLAUDE.md; MILESTONE_B_FILTERS_CLAUDE.md Sections 462 to 469). Three annotations and one Auditor revision section in S6_CHAIN_CLAUDE.md (no gap; constants of Section 9 corrected); three annotations in MILESTONE_B_FILTERS_CLAUDE.md (after 464.7, at 466.3: constant of the DELETION remark corrected with a counterexample, after 469.5). New: audits/AUDIT_S6_CHAIN_CLAUDE.md, audits/scripts/audit_s6_chain.py, audits/scripts/audit_r1600_r1603_bootstrap.py.
- 2026-12-09, audit run 131 (second AI audit, SGEN_MULTIPARTITE_CLAUDE.md; MILESTONE_B_FILTERS_CLAUDE.md Sections 470, 471, 473 to 476). Four annotations and one Auditor revision section in SGEN_MULTIPARTITE_CLAUDE.md (open gap for s >= 7 stated precisely; constants and the stacked-rank lemma for s <= 6). New: audits/AUDIT_SGEN_MULTIPARTITE_CLAUDE.md, audits/scripts/audit_sgen_multipartite.py.
- 2026-12-09, audit run 132 (second AI audit, SGEN_MULTIPARTITE_CLAUDE.md Sections 15 to 17; SPARSE_VDC_CLAUDE.md). One Auditor revision section appended to each proof file (SGEN: R5 to R8, no gap found for s = 7 and for the nested induction; SPARSE_VDC: no gap found, one remark). New: audits/AUDIT_SPARSE_VDC_CLAUDE.md, audits/scripts/audit_sgen_s7_nested.py, audits/scripts/audit_sparse_vdc.py.
- 2026-12-09, audit run 133 (second AI audit, DET_FORM_CLAUDE.md; SGEN_MULTIPARTITE_CLAUDE.md Section 18; MILESTONE_B Sections 487, 488). One Auditor revision section appended to each of the two proof files (DET_FORM: D1 to D3, no gap found; SGEN: R9 to R11, no gap found, failure exponent and wording of 18.6 corrected). New: audits/AUDIT_DET_FORM_CLAUDE.md, audits/scripts/audit_det_form.py, audits/scripts/audit_sgen_gnrp_constants.py, audits/scripts/audit_r1622_r1623_i2.py.
- 2026-12-09, audit run 134 (second AI audit, C1458_PROOF_CLAUDE.md; MILESTONE_B Sections 503 to 506). One Auditor revision section appended to proofs/C1458_PROOF_CLAUDE.md (C1 to C3; no gap found in the proof; citation gap for srk <= C ark over F2), three auditor notes in MILESTONE_B_FILTERS_CLAUDE.md. New: audits/AUDIT_C1458_PROOF_CLAUDE.md, audits/scripts/audit_c1458_r679_r682.py.
- 2026-12-09, audit run 137: R698 (integration lemma, degree 3), R699 (ii), R701: second AI audit: no gap found (R698 (iii) conditional on Lampert's bound, citation not opened). R702 (PAIR INTEGRATION LEMMA): second AI audit: gap repaired (the proof in words replaced by a complete proof through the multilinear coefficients of (2 qt + W)(2 qt2 + W2); statement unchanged; checked for N = 4, 5, 6). R699 (iii), R700 not audited. See the auditor note after Section 526 of proofs/MILESTONE_B_FILTERS_CLAUDE.md and audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 137). No status changed.
- 2026-12-09, audit run 138: R703, R704, R705, R708 (i) (ii), R709 (i) (ii): second AI audit: no gap found. F354: second AI audit: OPEN GAP in the conclusion: the example l^4 does not refute C1493b as recorded (it vanishes on (ker l)^4 and is a legal remainder); C1493b, C1493c and C1493d are equivalent algebraic statements, and the open content is the integration of a remainder vanishing on V^4 (coset step of Section 523.3). See the auditor note after Section 528 of proofs/MILESTONE_B_FILTERS_CLAUDE.md and audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 138). No status changed.
- 2026-12-09, audit run 140: R718, R719 (case t = 1), R720, R721 (i), R723 (i) (ii): second AI audit: no gap found. C1502 (greedy low-rank basis, recorded with R719): FALSE at d = 5, t = 3 for both tested tie rules (explicit forms F1 to F5 in the auditor note at the end of proofs/MILESTONE_B_FILTERS_CLAUDE.md; for F5 both tie orders fail); C1501 (some basis), C1500 and the greedy statement at d <= 4 (now exhaustive over 2^24 forms) are not affected. H-TZ: an AI web read of arXiv 1101.1469 finds it as Theorem 1.20 (GIP(s), all prime fields); to be confirmed by a human on the published text. R722 remains an outline. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 140). No status changed.

- 2026-12-09, audit run 141: R726, R727, R728 (degree-4 case and every fixed degree of the planted low-degree statement): second AI audit: gap repaired. The large-rank inputs SPARSE-VDC, R686, R687 were stated and proved for classical polynomials only but are applied to non-classical ones; the extension (symmetric, possibly non-alternating B; abs(bias) <= 2^(-rank B/2)) is written out in the auditor note at the end of proofs/MILESTONE_B_FILTERS_CLAUDE.md and tested exactly (900 cases, 0 failures). Still conditional on Tao-Ziegler Theorem 1.20 (not opened in this run; a human must confirm that GIP(s) covers T-valued polynomials of degree <= s + 1 and that K does not depend on the dimension). MINOR: arithmetic of 554.2; choice of m in 555.1. R729: table entry 113 (K = 1, log2 n = 10^6) is an underflow artifact, the model gives 999. R724, R725: no gap found. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 141). No status changed.
- 2026-12-09, audit run 142: R736, R737, C1508b: second AI audit: ERROR in the conjectured growth (the computed numbers are correct). Thresholds are not the best symmetric functions of GF(2) degree <= D: the square wave 1[(w + c) mod 2D >= D] of the number w of present edges among about 0.8 D^2 matching edges has degree <= D and planted advantage about 0.6 D single-edge units (plus-minus one units; exact 0/1 values at n = 10^4, k = 16: 2.370, 4.765, 9.541 times rho at D = 8, 16, 32, against 1.571, 2.239, 3.179 for majorities), so c_D grows at least linearly and C1508b with D^(1/2) is false for D a small power of n; the use of C1508b (any c_D = o(n^(2 - 2 delta))) is unaffected. R731, R732, R734: no gap found (reproduced); first-order optimum 3/2 at degree 2 proved in the auditor note. R735 (proofs/FIXED_DEGREE_PLANTED_CLAUDE.md): no gap found in the assembly; missing citation arank <= prank added as E5; still conditional on the cited theorems. See the auditor notes at the end of proofs/MILESTONE_B_FILTERS_CLAUDE.md and proofs/FIXED_DEGREE_PLANTED_CLAUDE.md, audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 142), audits/AUDIT_FIXED_DEGREE_PLANTED_CLAUDE.md. No status changed.
- 2026-12-09, audit run 143: R738 to R745 (level decomposition of the planted difference): second AI audit: no gap found in the computed tables and identities (reproduced with independent code); ERROR in the literature status of R742 (iii) and C1511: L_(1,1) <= 4d for every degree-d F2-polynomial is a published theorem (Chattopadhyay-Hatami-Lovett-Tal 2019, quoted in the introduction of arXiv 2107.10797), so C1511 is not open and the first-order constant of C1508c is Theta(D) for all polynomials (0.6 D to 4 D); the open conjecture in the literature is L_(1,2) = O(d^2) (= C1512). Auditor lemma: L_(1,2) <= 21/8 for all F2-quadratics, sharp. Details: auditor note at the end of proofs/MILESTONE_B_FILTERS_CLAUDE.md and audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 143).
- 2026-12-11, audit run 145: R756 to R762 (Sections 584 to 590): second AI audit: no gap found in R756 to R759 and R760 (i) (Rado counts 56 / 10080 / 347684 with 0 violations reproduced, and an explicit independent transversal found in every tested form; matching and star lemmas checked by brute force). Corrections: R760 (ii) "tail/(P_3 L1) <= 0.3684" used a wrong denominator, the true maximum at M = 2 is 1/2 (lemma unaffected), and the C1517 constant is at least 1/2 (M = 1); R761 (iii) hill-climbing values at N = 6, D = 4, 5 are not converged (3.375 and 3.5625 are attained). Gap repaired in part: C1517 holds for M <= n/(8k) with C = 256 by auditor lemma J (for any function of m edges the vertex tail is at most 32 m^2 (k/n)^3/(1 - 2mk/n); counting of vertex sets spanned by sub-forests), open for larger M. R762 (i), (ii) were already withdrawn by the author (F385). Details: auditor revision before Section 591 of proofs/MILESTONE_B_FILTERS_CLAUDE.md and audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 145). No status changed.
- 2026-12-11, audit run 146: R763 to R768 (Sections 591 to 596): second AI audit: no gap found in R763, R764, R766, R767, R768. R767 sharpened by an auditor lemma: dim span{h(M_x z) : x in R_2} = 1 + L + Q exactly (every function of the span is invariant under the common kernel of the M_x), so C1519 is equivalent to C1516b at t = 2; truth-table check on all forms at d = 3, 4. R765: maxima not converged (0.3021 instead of 0.1979 at n = 6, k = 4, D = 2), so "the second-order term stays below 0.2 rho D" is false; F377 stands. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 146) and the auditor revision before Section 597 of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Not independently reviewed.
- 2026-12-11, audit run 147: R769 to R779 (Sections 597 to 607): second AI audit: no gap found in the proofs (R770, R771 (i) (ii), R772 (i), R773, R776 (i)); every exhaustive count at d = 3, 4 (t = 2, and t = 3 for R778) reproduced by an independent program. Conclusions limited by explicit forms: (a) R775 (i) "shortest cycles have length 3 or 4" holds only for d <= 4: the form C_L with B(e_i, e_(i+1)) = e_i has shortest cycle L at d = L (checked 3 <= L <= 8); (b) C1522b is answered negatively at t = 2: at least corank N modified witnesses are needed and corank N = 3 for C_3 + C_3 + C_3 (d = 9), so "at most two" in R773, R774, R779 reflects d <= 6 (C1521, C1522 hold on these forms); (c) cyclic forms exist at d = 6 (direct sums), so "none found" in R774, R779 is a search failure; C1521 tested on 1.37 x 10^6 cyclic forms at d = 6, no violation; (d) explicit C1519b violators at d = 5 (R769); (e) rank-1 modifications never change the rank (proof). See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (two passes of run 147) and the auditor revisions before Sections 603 and 608 of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Not independently reviewed; no status changed.
- 2026-12-11, audit run 148: R780 to R786 (Sections 608 to 614): second AI audit: no gap found in the proved statements (R783 (i), R786 (i) pairing lemma); all exhaustive numbers at d = 3, 4 and the tables of R780, R781 reproduced by independent programs. Refuted beyond d = 5: the mod-3 target rule (R785 (iii), C1523b), "two kernel indicators never repair" (R783 (ii)) and the type map of R786 (iii): for C_3 + C_3 at d = 6 (B(e_1,e_2) = e_1, B(e_2,e_3) = e_2, B(e_3,e_1) = e_3, same on e_4, e_5, e_6) the repairing type pairs are exactly Z/Z, Z/Pc, Pc/Pc; Z/Pn and Pn/Pn fail. Auditor lemma (proof): in a direct sum without mixed fibres in R_2, a set of modifications repairs iff it repairs each block. So C1523 needs "predecessor" = cycle predecessor, and "at most one kernel indicator" is not a general restriction. Proved: the three type vectors of a rank-2 fibre sum to zero. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 148) and the auditor revision before Section 615 of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Not independently reviewed; no status changed.
- 2026-12-11, audit run 149: R787 to R791 (Sections 615 to 619) and R794 to R797 (Sections 622 to 625): second AI audit: no gap found in the proofs (R787 (i), R795, R796, R797; case table of R797 (b) rederived); all d = 4 numbers reproduced by an independent program. One false data sentence: in R795 (and the fifth column of Section 623.2) "unselected pendants come in pairs, u + c being another unselected pendant" should read "u + c is a selected pendant attached at pred(c)" (R796 (iii), R797 (a); 20160 of 20160 at d = 4); annotated in place. Native singular forms at d = 6 exist among random sparse forms (rate 10^-3); the tree rule of R791 holds on 15156 3-cycles there (37 depth-2 trees, none deeper). Sections 620, 621 (R792, R793) not audited. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (two passes of run 149) and the auditor revisions before Sections 620 and 626 of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Not independently reviewed; no status changed.
- 2026-12-11, audit run 150: R798 to R801, R803 to R807 (Sections 626 to 629, 631 to 635): second AI audit: gap repaired in R806 (iii): the rank argument for a sum w of L - 1 points of an independent L-cycle names only two vectors (the indices i_s - 1 and i_t + 1 coincide); repaired by computing rank M_w = L - 1 directly; the statement of R806 is unchanged and confirmed for L = 4 to 10. No gap found in R798, R799, R800 (i), R803, R805, R807 (two missing lines supplied in R798; R807 (iii) cycle census at d = 3, 4 redone with no bound on the cycle length: lengths 3 and 4 only); R801 (i), (ii), (vi) reproduced at d = 3, 4. Section 630 (R802) not audited. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (two passes of run 150) and the auditor revisions before Sections 632 and 636 of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Not independently reviewed; no status changed.
- 2026-12-11, audit run 152: R815 to R821 (Sections 643 to 649): second AI audit: gap repaired in R820 (c) (Section 648.3 step 3): "single nodes by (N_k)" needs T(k) inside Z(k), which R818 step 3 derives from (I_k), the conclusion being proved; repaired by auditor lemma P1 (a selected level-k candidate is annihilated by all levels <= k - 2 when E(k) is independent). ERROR in a statement: R820 (a) / 648.1 as stated for arbitrary pendants ("in fact C together with all pendants" is independent) is false: an unselected pendant u at c and u + c are both pendants with sum c (20160 of the 53760 3-cycles at d = 4); true and sufficient for selected pendants (R821 (c), confirmed). The beta defects of R819 (i) at k = 2 and R820 (a) were found independently and agree with the author's F392 and its repair R821 (b) to (d), rederived for every L. No gap found in R815, R816 (local parts), R818, R819 (ii), R820 (b), R821 (a) to (d). Independent program (d = 4 exhaustive; d = 5, 6 random, 66 trees of depth 2): no failure; depth >= 3 checked by hand only; planted families of R817 to R821 not rerun. See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 152) and the auditor revision before Section 650 of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Not independently reviewed; no status changed.
- 2026-12-11, audit run 154: R832 to R834 (Sections 660 to 662): second AI audit: gap repaired in R833 (b): singularity of N_W (evaluation matrix of the restricted form on W = span(C)) does not give a right-kernel vector of N supported in W, because the relevant matrix is the principal submatrix P of N on R_2 meet W and rank can drop under restriction; ERROR in the identification P = N_W of R833 (a): counterexample at d = 4 (B(x,y) = x, B(y,z) = y, B(z,x) = z, B(x,w) = B(y,w) = 0, B(z,w) = y; 40320 of the 53760 3-cycles at d = 4; never for L >= 4). Repaired by direct computation: for every cycle of every normal form the right kernel of N inside span(C) is one-dimensional, spanned by z_C = 1_C + 1_A (+ 1_0 if that has odd size), A = nonzero points of R_2 in span(C) off C (empty for L >= 4). This also proves R834 (ii) (odd predecessor-type repairs: exactly L of 2L for L >= 4; 3 or 5 of 6 for L = 3; target pred(x) is odd at every node). No gap found in R832 and R833 (c). All d = 4 numbers of R832 to R834 reproduced by an independent program (also random d = 5, 6 and direct sums 3 + 3). See audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 154) and the auditor revision before Section 663 of proofs/MILESTONE_B_FILTERS_CLAUDE.md. Not independently reviewed; no status changed.
- 2026-12-11, audit run 155: R838 to R845 (Sections 666 to 673): second AI audit: no gap found in R838 to R842 and R845 (i). ERROR in R845 (ii) second half and (iii) as general lemmas: if delta2 . rho = 0 then delta2 = w^T N and the corank of the modified matrix becomes 2 when w(x2) = 1 (so 'nothing changes' is false; 693 of 882 such pairs on the F396 form), and a mixed pair also repairs when delta2 . rho = 0, w(x2) = 0 and delta1 . rho = 1 (counterexample N = diag(0,1,1), delta1 = e_1 at row 1, delta2 = e_3 at row 2). Corrected statement X2 added (second AI audit: gap repaired); (iii) as written is correct when no single change at x1 repairs, which is the F396 case, so no data or conclusion changes. R839 (i) needs x != 0. Auditor X1: for rank M_x <= 3 the pushforward of 1_S is odd somewhere iff M_x Q M_x^T != 0 (Reed-Muller duality plus f(x) = 0), so C1545 = C1546 at t <= 3 and 'cubic only = 0' is a theorem. F396 form rebuilt from the stored coefficients and confirmed (corank 1, no single repair among 73, 60 double repairs, all mixed, s = 24); all d <= 4 numbers of R838 to R842 reproduced; d = 5, 6 samples not rerun. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 155), auditor revision after Section 673 of proofs/MILESTONE_B_FILTERS_CLAUDE.md.
- 2026-12-11, audit run 157: R828 (Section 656) and R751 (Section 579): second AI audit: data reproduced, no gap found. ERROR in one sentence of R828 (b), no consequence: not three but exactly one corank-one dependency needs L - 1 groups (the total sum c_0 + ... + c_(L-1) = 0, certificate {A_0, A_1, I_3..I_(L-1)}); exact minimum profiles for L = 6 to 9 are in remark Z3. Scope note: the family of R828 (a) is not all corank-two configurations for L >= 8 (12, 111, 625 classes outside at L = 8, 9, 10); L = 8 is covered by R813. Auditor computation (not independently reviewed): corank two excluded exhaustively at L = 9 (all 32830 classes) and L = 10 (all 60762 family pairs and the 625 classes outside). R751: exhaustive for every t at d <= 4; no violation in an independent per-t search at d = 5, 6, 7. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (run 157), auditor revisions after Sections 656 and 579 of proofs/MILESTONE_B_FILTERS_CLAUDE.md. No status changed.
- 2026-12-11, audit run 160: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 7 to 9 (restatement of R573 to R586): second AI audit: gap repaired in 9.2 (second clause of XOR-AMPLIFY) and 9.3 (reduction chain): the gap found in run 121 in Section 408.2 / 408.3 of the source had not been carried into the write-up; the output of SPLIT-PIVOT has directions uniform on S1 and rows on the complement of S1, so the chain goes (by a Markov argument, without amplification) to the partitioned conjecture C1430, not to C1429. The registry rows R586, R587 still describe the chain through C1429 and should be read with this note. Sections 7, 8, 9.1: no gap found, four minor annotations. Also audited this run, no gap found: papers/invariant_lower_bound.tex with proofs/INVARIANT_LOWER_BOUND.md (R037, R038, R039). Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (pass 2), audits/AUDIT_invariant_lower_bound_tex.md, Auditor revision of run 160 at the end of the write-up. No status changed.
- 2026-12-11, audit run 161: papers/additivity_small_cases.tex (report on R088 to R091): second AI audit: gap repaired for the orbit count used by R089. The statement "11 nonzero GL_7(F_2)-orbits on cubics in 7 variables" was quoted from arXiv:2606.28473, which no session has read; it is now proved by an auditor computation (not independently reviewed): the 11 representatives of experiments/s22/r491_orbits7.txt have pairwise distinct contraction-rank histograms and their orbit sizes add up to 2^35 - 1 (stabilizer orders of the six nondegenerate classes 73728, 92897280, 9216, 688128, 12096, 368640; degenerate classes from the exhaustive 6-variable table). The 6-variable orbit table, the strengths 0,1,1,2,2,1 and the stabilizer orders 120960, 56448 were reproduced without SAT. The SAT-dependent parts of R088, R089, R091 remain unreproduced. Also audited this run, no gap found: papers/slice_strength_all_fields.tex (R092, R093). Details: audits/AUDIT_additivity_small_cases_tex.md, audits/AUDIT_slice_strength_all_fields_tex.md. No status changed.
- 2026-12-11, audit run 162: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md Sections 10 to 12 (restating R588 to R616): second AI audit: OPEN GAP in two sentences of the form 'conjecture implies the cubic case of C1373'. (1) Section 10.4, 'each form of the inheritance core, with LOW-R3, PIVOT-BIAS (planted) and LOCAL, gives the cubic case of C1373' (new finding): the three forms (null half of C1417, C1436, C1437) control the null bias only; the planted half follows for r3(P) > R + 2 C(k,2) and LOW-R3 covers r3(P) = O(log n), the middle regime is not covered (the planted content of C1417, source Section 395.4). C1436 is quoted although false as stated (run 122; read C1436'). (2) Section 11.4, 'C1441 implies the cubic case of C1373': planted half missing (found in runs 123, 124 in the source, not carried into the write-up). No proved result depends on either sentence; no ERROR in a proved statement; the other parts of Sections 10 to 12: no gap found, minor annotations (PIVOT-BIAS is displayed without the amendment of R598; rank-weight corollary in the repaired form of run 122). R597 (documentation of Section 10) should be read with this note. Details: audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (pass 3), Auditor revision of run 162 at the end of the write-up. No status changed.
- 2026-12-11, audit run 163: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 233 to 336 (rounds 541 to 550: R095, R096, R097, R098): second AI audit: no gap found in the four theorems. One false sentence (ERROR, no consequence): the hypothesis of the constant-sum labelling lemma as summarized in round 542 ('no two edges with private vertices share both other vertices') admits a 3-edge counterexample; papers/partition_rank_hardness.tex states the correct hypothesis and the gadget satisfies it when every variable of the source formula occurs at least twice. Two sharpenings recorded as auditor notes, statements unchanged: VC(G_phi) = 9n + minUnsat exactly, so the factor of R095 can be 1 + eps/(27 B); sr_F <= str_F for trilinear forms over every field F itself (elementary proof, no algebraic closure), so R098 holds with K = F. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (pass of run 163), Auditor revision of run 163 at the end of the proof file. No status changed.
- 2026-12-11, audit run 164: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 403 to 497 (rounds 561 to 572: R103, R104, R105, R106): R103, R106 and the two bounds of R104: second AI audit: no gap found. Corollary of R104 and R105: (G1) second AI audit: gap repaired: the UG case c < 4/3 assumed bounded-degree instances, which the quoted source (3-partite graphs with the partition given) does not provide; Nemhauser-Trotter preprocessing gives |V| <= 2 VC with colouring and gap preserved, so the constants 100/99 and 4/3 hold with no degree hypothesis. (G2) second AI audit: OPEN GAP: the clause 'c < 1.36 (bounded degree)' for 3-tensors in R104 and R105 is unsupported, because the bounded-degree instances are (D+1)-coloured, not 3-coloured; papers/partition_rank_hardness.tex states only 100/99 and 4/3. Registry rows R104 and R105 should be read without the 1.36 clause at order 3; an order-d replacement (d >= d0(c)) is proved in auditor note N6. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (pass of run 164), Auditor revision of run 164 at the end of the proof file. No status changed.
- 2026-12-11, audit run 164 (second item): proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 498 to 538 (rounds 573 to 579: R107, F038, R108, R109): R107 and R109: second AI audit: gap repaired: the upper-bound step ('for each z-vertex c of the cover with |L(c)| = 1 put a coordinate of the surviving edge into S') can produce an empty piece (explicit 5-edge instance: the new zero coordinate lowers |L(c')| from 2 to 1 at another z-vertex); iterating the step repairs it, and the statements GR = VC are unchanged (confirmed by an exhaustive zero-set check on 300 small instances). F038, R108: second AI audit: no gap found. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (second pass of run 164), second Auditor revision of run 164 at the end of the proof file. No status changed.
- 2026-12-12, audit run 165: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 539 to 633 (rounds 580 to 588: R110 to R114): R110, R111, R112, R113 (equivalence and cases (a), (b)): second AI audit: no gap found (R110, R111 conditional on quoted theorems). R114: second AI audit: gap repaired: step (iii) of the round 588 proof (projection to parts {1,2,D} is an antichain) is false; the author's round 634 correction (GR_D <= prk <= sr) was rechecked and the original place annotated. Also annotated: the target lemma (L) of round 585 is refuted over F_2 by R138. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 165), Auditor revision at the end of the proof file.
- 2026-12-12, audit run 166: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 634 to 665 (rounds 589 to 591: R115, R116, R117): two-sided bound of R115, R116, R117: second AI audit: no gap found. Corollary of R115 as written in round 589 (analytic rank hard within the R114 factors for every fixed q >= q_0): second AI audit: OPEN GAP in that form (no proof of VC >= c N on the hard instances); gap repaired in two forms: (a) conditional on the sources being gap statements at linear scale with polynomially bounded weights, (b) unconditional for q >= 2^N as part of the input, where |AR_q - VC| <= 1. The registry row R115 is conditional and stays correct. Sharpening noted: nu(H) <= str(f_H) <= VC(H). Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (pass of run 166) and the Auditor revision of run 166 in the proof file.
- 2026-12-12, audit run 167: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 717 to 789 (rounds 600 to 610: R119, R120, R121, F048, 8-edge example, round 609 tools, R122): R119 with corollaries, R120, R121 (a), (b), R122: second AI audit: no gap found. Round 608 (Q = 3 for the 8-edge example): second AI audit: gap repaired (the stated pinning memberships are not forced because of a cancellation; the images of y2, y3 are still supported on {i, j}, which suffices). R121 (c) at order >= 4 (withdrawn in round 942 because Strassen's tight formula is for order 3): second AI audit: gap repaired by a direct proof (maximal matching in a type class gives lim nu(H^{(x)n})^{1/n} = 2^{max_P min_f H(P_f)} for every k; new auditor text, not checked by anyone else). Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 167), Auditor revision of run 167 in the proof file. Not PROVEN.
- 2026-12-12, audit run 168: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 827 to 895 (rounds 618 to 626: F049 to F051, R126, R127, R128, R129): R126, R127, R129: second AI audit: no gap found (R127 at order 4 by the round 942 argument or by G2 of run 167; R129 needs t <= n - 2: with t = n - 1 and isolated vertices of G0 the equivalence as written fails, annotated; R126, R127 conditional on the 'exactly three' 3DM statement, which arXiv:2307.11689 states without proof). R128 at order 4 (withdrawn in round 942): second AI audit: gap repaired by a direct proof that the asymptotic slice rank of a tensor with tight support equals 2^{max_P min_f H(P_f)} at every order (powers of tight supports are tight, Sawin-Tao, type-class cover and type-class matching; new auditor text, not checked by anyone else). Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 168), Auditor revision of run 168 in the proof file. Not PROVEN.
- 2026-12-12, audit run 169: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 940 to 1075 (rounds 631 to 644: F054, R130 to R136, F055, C642): R130, R131, R132, R133, R134, R135, R136, the round 631 lemma and the round 634 correction of R114: second AI audit: no gap found (R133 conditional on the cited linear Cauchy-Davenport theorem, R134 on elimination theory over Z). ERROR in an unregistered remark, no consequence (round 643 (iv)): the optimum on the double subdivision of a cubic H is not |E(H)| + max_I (|I| - s(I)) (counterexample K_{3,3}: |E| + 1 against |E| + 2); corrected formula with proof in the Auditor revision at the end of the proof file. Stale remark of round 633 (R097 route) annotated. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (two passes of run 169).
- 2026-12-12, audit run 170: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1076 to 1167 (rounds 645 to 655: R137, C647 cases, R138 / F056, R139, R140): second AI audit: no gap found. Correction of a statement detail: the R138 tensor A = <5> - S does not have entries in {-1, 0, 1} over Z (entries -3 at (0,2,3), (0,4,3), -2 at (0,2,1), (0,4,1)); the theorem (over F_2) is unaffected. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 170).
- 2026-12-12, audit run 171: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1168 to 1265 (rounds 656 to 665: F058, R141, R142, R143, F059, R144, F060, R145): second AI audit: no gap found. Corrections of statement details: (1) in R143 the parenthesis 'equivalently, cell graph of maximum degree <= 2' is false and the theorem fails under it (support {(0,0,1), (0,1,1), (1,0,0), (1,1,0)}: 4-cycle, alpha = 2, Q = 1); the hypothesis is value degree <= 2 with a private value in every cell, as in the registry row; (2) round 664 / F060: P(K) needs S independent in K (or - e(S)); for m_e in {1, 3} nu_ind = n + #{e : m_e = 3} always; the conclusion of F060 is unaffected. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 171).
- 2026-12-12, audit run 172: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 666 to 672 and 674 to 677 (F061, F062, C669 pivot lemma, claw lemma certificates, format reduction, round 677 steps toward Lemma F): second AI audit: no gap found in the proved parts. Corrections of statement details: (1) F061: the support W8 has Q = 3 > nu_ind = 2 over F2 and for the 0/1 tensor over F3, but over F3 the tensors with an odd number of coefficients -1 have Q = 2 = nu_ind; (2) round 677 (6), (8): c_{y2} != 0 made explicit, support of c_y is {j} or {i, j}. Conjectures C665, C669, C676 untouched. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 172).
- 2026-12-12, audit run 173: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 678 to 690. R146, R147, index structure (680), row replacement (682), torus degeneration (689, 690): second AI audit: no gap found. R148 (rounds 687, 688): second AI audit: gap repaired. The proof treated a double edge J_p = J_q = {i, j} as a whole component of the index multigraph (steps 687 (c), 688 (d)); this is false in characteristic != 2 (6-cell example with D = [[1,1,0],[1,-1,0],[1,0,1]]), and the recipe could select a surrounded cell. Repair: Lemma DE (sigma and covering cells on a double edge can be chosen without shared value) plus a rewritten selection argument, in the Auditor revision of run 173 at the end of the proof file; the statement of R148 is unchanged, and over F2 the original proof was complete. The repair is new auditor text, unchecked by anyone else. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 173).
- 2026-12-12, audit run 174: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 691 to 696 and 699 to 703. R149, cancellation deletion lemma, Lemma K', R150, normal form of R151: second AI audit: no gap found. ERROR in the last clause of R151 (round 702) and the first sentence of round 703: 'a zero column needs (B, C) with a different row space' is false (the alternative 'A has a zero column' of R150 was dropped). Counterexample over F2: Z = {(0,0,0), (1,1,1), (2,2,1)}, b-vectors e1, e2, e1 + e2, c-vectors e1 + e2, e2, A = [[1,1,1],[0,1,0]], H = [[1,0],[1,1]]. Corrected criterion for L = E_jk (zero column p reachable by basis change iff e_p in span(m_jj, m_kk, kappa) - span(m_jj, m_kk); always for r = 2) in the Auditor revision of run 174 of the proof file. No later proof was found to use the false clause. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md, run 174.
- 2026-12-12, audit run 176: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 731 to 748: two inline auditor notes (round 747 one-path Lemma, round 748 cycles) and an Auditor revision with a corrected Lemma and Lemmas C, D completing the cycle and vanishing-cell steps of R164 / R165 (second AI audit: gap repaired; statements unchanged). New: audits/scripts/audit_slice_strength_fq_r731_748.py. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md (run 176).
- 2026-12-12, audit run 176 (second item): proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 749, 750: one inline auditor note (R167 step (2)) and an Auditor revision (missing length-2 case of R167 treated; R166 no gap found). New: audits/scripts/audit_slice_strength_fq_r749_750.py. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md.
- 2026-12-12, audit run 177: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 751 to 753: two inline auditor notes in round 753 (R168 Steps 2 and 5) and an Auditor revision (vanishing-cell case of q' completed; open orientation step of R168 stated, pointer to F109 / R204 / R205). New: audits/scripts/audit_slice_strength_fq_r751_753.py. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md.
- 2026-12-12, audit run 178: proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 755, 756: two inline auditor notes (R171 uses linearity; R172 (a), (c)) and an Auditor revision (R172: second AI audit: OPEN GAP as a written proof in this file; structure lemma, R171, C718: no gap found). New: audits/scripts/audit_slice_strength_fq_r755_756.py. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md.
- 2026-12-12, audit run 178 (second item): proofs/SLICE_STRENGTH_FQ_CLAUDE.md rounds 757 to 768: two inline auditor notes (round 759 normal form, pointer to the author's F096; round 761 pivot cases, ERROR) and an Auditor revision with the corrected pivot criterion and its proof. New: audits/scripts/audit_slice_strength_fq_r757_768.py. Details: audits/AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md.
- 2026-12-12, audit run 181: proofs/LEMMA_F_COMPLETE_CLAUDE.md: Auditor revision appended (two false sentences with a counterexample, three unproved steps, all resolved in Appendix B of papers/subrank_complexity.tex; no original text changed). New: audits/AUDIT_LEMMA_F_COMPLETE_CLAUDE.md, audits/scripts/audit_lemma_f_complete.py.
- 2026-12-12, audit run 181 (second item): papers/quartic_strength_hardness.tex: one sentence added in the proof of Theorem 1 (lower bound str >= s + k on satisfiable instances), marked by an auditor comment line. New: audits/AUDIT_quartic_strength_hardness_tex.md.
- 2026-12-12, audit run 182: papers/quartic_strength_hardness_full.tex and papers/strength_hardness_survey.tex: two sentences added in each (lower bound S_{2,2} >= t in every case; lifts of rank below rho in the forcing theorem), marked by auditor comment lines; one auditor note in Section 4 of the survey (t = Theta(m^3), not Theta(m)). PDFs not rebuilt. New: audits/AUDIT_quartic_strength_hardness_full_tex.md, three scripts in audits/scripts/.
- 2026-12-12, audit run 183: papers/partition_rank_hardness.tex: text added at the end of the proof of R104 and one sentence in the proof of R105 (Nemhauser-Trotter for the UG case), three parentheses (R100, R102, gadget), all marked by auditor comment lines; no original text deleted. PDF not rebuilt. New: audits/scripts/audit_prk_paper_sec4.py, audit_prk_paper_sec6.py, audit_prk_paper_sec7to9.py; passes 2 to 4 in audits/AUDIT_partition_rank_hardness_tex.md.
- 2026-12-12, audit run 184: papers/partition_rank_hardness.tex: four parentheses added (R129: t <= n - 2; R130 (1): 3-colouring; cell graphs: proper colouring only at degree 2; R135: slice case), all marked by auditor comment lines; no original text deleted. PDF not rebuilt. New: audits/scripts/audit_prk_paper_sec10.py, audit_prk_paper_sec11a.py; passes 5, 6 in audits/AUDIT_partition_rank_hardness_tex.md.
- 2026-12-12, audit run 186: proofs/STATUS_ROUTE_B_CLAUDE.md: three bracketed auditor notes (rounds 783, 785, 790: field of validity of the machine verdicts R181, R182, R183) and a second 'Auditor revision' section at the end (with a hand proof for r789_dump_4_191_1); no original text deleted. New: audits/scripts/audit_routeB_r780_790.py, audit_routeB_r791_806.py; passes 2, 3 in audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md.
- 2026-12-13, audit run 189: proofs/LEMMA_K_IDEAS_CLAUDE.md: one bracketed auditor note in K-I2 and an 'Auditor revision' section at the end (cycle minors: M_1 + (-1)^(m-1) M_2 with M_1, M_2 possibly equal; two counterexamples); proofs/STATUS_ROUTE_B_CLAUDE.md: one bracketed note in round 914; no original text deleted. New: audits/AUDIT_LEMMA_K_IDEAS_CLAUDE.md, audits/scripts/audit_lemma_k_ideas.py; pass 7 in audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md.
- 2026-12-13, audit run 191: proofs/MILESTONE_B_FILTERS_CLAUDE.md: two bracketed auditor notes (end of Section 52; after Conjecture DC in Section 53) and an 'Auditor revision' section at the end (first-order value of the omitted flip types; counterexample family to Conjecture DC with proof); proofs/STATUS_ROUTE_B_CLAUDE.md: two bracketed notes (rounds 1193, 1194) and an 'Auditor revision' section at the end; no original text deleted. OPEN_PROBLEMS.md and proofs/JOINT_MILESTONE_B.md not edited (they still state Conjecture DC and 'zero discrepancy' in the original form). New: audits/scripts/audit_routeB_r1194_dense_core.py, audit_routeB_r1193_full_discrepancy.py; pass 13 in audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md; checklist row 26c-5ze.
- 2026-12-13, audit run 196: proofs/MILESTONE_B_FILTERS_CLAUDE.md: three bracketed auditor notes (ends of Sections 170, 171, 172) and an 'Auditor revision' section at the end (recomputed signed tails of G2 and G4 with 4 x 10^5 to 10^6 samples per row); proofs/STATUS_ROUTE_B_CLAUDE.md: six bracketed notes (rounds 1310, 1311, 1312, 1314, 1315, 1318); no original text deleted. OPEN_PROBLEMS.md not edited. New: audits/scripts/audit_r1310_r1311_g2_tail.c, audit_r1310_batchstat.py; pass of run 196 in audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md; pass 26 in audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md.
- 2026-12-13, audit run 197: proofs/MILESTONE_B_FILTERS_CLAUDE.md: one bracketed auditor note in the proof of auditor Lemma LAYERS' and an 'Auditor revision' section at the end (repaired lower-end step; re-derived table of Section 202); proofs/STATUS_ROUTE_B_CLAUDE.md: twelve bracketed notes (rounds 1325 to 1328, 1332, 1333, 1335, 1336, 1340, 1342 to 1344) and an 'Auditor revision' section at the end; no original text deleted. New: audits/scripts/audit_r1325_r1344_pass28_layers.py; pass 28 in audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md; note of run 197 in audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md; checklist row 26c-5zt.
- 2026-12-13, audit run 198: proofs/MILESTONE_B_FILTERS_CLAUDE.md: one bracketed auditor note after Lemma RO (Section 238) and an 'Auditor revision' section at the end; proofs/STATUS_ROUTE_B_CLAUDE.md: seventeen bracketed notes (rounds 1365 to 1371, 1373, 1375 to 1381, 1383, 1384) and an 'Auditor revision' section at the end; THEOREM_REGISTRY.md: one auditor note on row R419 appended; no original text deleted. New: audits/scripts/audit_r1365_r1384_pass30_tree.py; pass 30 in audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md; note of run 198 in audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md; checklist row 26c-5zv.
- 2026-12-13, audit run 207: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1665 to 1684 and proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 534.2, 535.3, 537.3, 538, 540, 549 (first audits). second AI audit: no gap found in proved statements. ERROR in a conjecture: C1497 (good-coordinate step for the diagonal lemma, round 1669, recorded with R710 (v), R711 (iii)) is FALSE at d = 4: exhaustive run over all 2^24 normal forms finds 199 forms with Pr[B = 0] > (3/4) Pr[B_t = 0] for every coordinate t, e.g. A = (59, 47, 31, 1) (masks over the pairs 01, 02, 03, 12, 13, 23), |Z| = 65, |Z_t| = 21, 21, 19, 21. The basis-free step (hyperplane U and vector u outside U) holds for all forms at d = 4; untested at d >= 5. C1496, C1499, C1500 are not affected. R714 confirmed on the whole orbit at d = 5; MINOR: F5, d = 2 has 25 forms (R715). See audits/AUDIT_STATUS_ROUTE_B_CLAUDE.md (audit pass 45). No status changed.
- 2026-12-14, audit run 213: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md: seven bracketed auditor notes in Sections 25, 26 and an 'Auditor revision' section at the end; no original text changed or deleted; no status changed. New scripts audits/scripts/audit_writeup25_26_pass1_quad.c, audit_writeup25_26_pass1_misc.py. See audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 10).
- 2026-12-14, audit run 214: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md: eight bracketed auditor notes in Sections 23, 24 and two 'Auditor revision' sections at the end; no original text changed or deleted; no status changed. New scripts audits/scripts/audit_writeup24_pass1.py, audit_writeup23_pass1.py. See audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Passes 11, 12).
- 2026-12-14, audit run 215: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md: five bracketed auditor notes in Section 22 and an 'Auditor revision' section at the end; no original text changed or deleted; no status changed. New scripts audits/scripts/audit_writeup22_pass1_halving.c, audit_writeup22_pass1_reduction.py. See audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 13).
- 2026-12-14, audit run 215 (second unit): proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md: four bracketed auditor notes in Section 21 and an 'Auditor revision' section at the end; no original text changed or deleted; no status changed. New script audits/scripts/audit_writeup21_pass1.py. See audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 14).
- 2026-12-14, audit run 217: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md: eight bracketed auditor notes in Sections 17, 18 and an 'Auditor revision' section at the end; no original text changed or deleted; no status changed. New script audits/scripts/audit_writeup17_18_pass1.py. See audits/AUDIT_WRITEUP_LOWDEG_PLANTED_CLAUDE.md (Pass 17).
- 2026-12-15, audit run 245: proofs/UNIFORM_ACC_DENSE_IMMUNITY_AND_SHIFT_AMPLIFICATION_CHATGPT.md: one bracketed auditor note at the end of Section 5 and an 'Auditor revision' section at the end (second AI audit: gap repaired, side remark only); no original text changed or deleted; no status changed. New script audits/scripts/audit_dense_immunity_shift_amplification_pass1.py. See audits/AUDIT_UNIFORM_ACC_DENSE_IMMUNITY_AND_SHIFT_AMPLIFICATION_CHATGPT.md.
- 2026-12-18, audit run 263: papers/upper_bounds_Qp.tex: six bracketed auditor notes (proofs of Theorems 7, 9; statements of Theorems 10, 11; support lemma; final summary), each preceded by a comment line, and a comment block after \end{document}; no original text changed or deleted; no status changed; PDF not rebuilt. New script audits/scripts/audit_upper_bounds_Qp_tex_pass1.py. See audits/AUDIT_upper_bounds_Qp_tex.md.
- 2026-12-19, audit run 299: proofs/CLAUSE_GADGET_CLAUDE.md: one bracketed auditor note in the closing section and an 'Auditor note (run 299)' section at the end (second proof of Step 3; correction of the slice cover sentence); proofs/ACYCLIC_REDUCTION_CLAUDE.md: an 'Auditor note (run 299)' section at the end; no original text changed or deleted; no status changed. New scripts audits/scripts/audit_clause_gadget_pass2.py, audit_clause_gadget_pass2_cover.py, audit_acyclic_pass2_unsat.py. See audits/AUDIT_CLAUSE_GADGET_CLAUDE.md and audits/AUDIT_ACYCLIC_REDUCTION_CLAUDE.md (Pass 2).
- 2026-12-20, audit run 309: proofs/BRANCHING_HF_CLAUDE.md: an 'Auditor revision (run 309)' section at the end ((U), (B) of C947 conflict with Q = nu_ind; weaker (U*), (B*)); proofs/PARITY_BOUND_CLAUDE.md: an 'Auditor note (run 309)' section at the end (pq = nu(supp) = t + 1 on the three gadgets); no original text changed or deleted; no status changed. New script audits/scripts/audit_branching_parity_pass2.py. See audits/AUDIT_BRANCHING_HF_CLAUDE.md and audits/AUDIT_PARITY_BOUND_CLAUDE.md (Pass 2).
- 2026-12-20, audit run 310: proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md: an 'Auditor revision, pass 2' section at the end (PC over Q: bit size; Lemma P, prime witness); no original text changed or deleted; no status changed; FAILED_APPROACHES F131 not edited (its words 'even gives UNSAT in P' hold for a fixed finite field only). New script audits/scripts/audit_pc_bitsize_pass2.py. See audits/AUDIT_ALGEBRAIC_CERTIFICATES_CLAUDE.md (Pass 2).
- 2026-12-20, audit run 318: proofs/SLICE_STRENGTH_FQ_CLAUDE.md: one bracketed auditor annotation in round 557 (false inequality 53/52 < 100/99) and an 'Auditor revision (run 318)' section at the end (E318: NP constant 53/52 for d >= 4); no original text deleted; no status changed; registry and paper not edited.
- 2026-12-20, audit run 323: proofs/SLICE_STRENGTH_FQ_CLAUDE.md: three bracketed auditor annotations in data sentences of rounds 628, 629, 630 (counts 53 / 24 instead of 54 / 25; stored totals 181 / 19 / 243 of 244) and an 'Auditor revision (run 323)' section at the end (E323, notes P1 to P4, first toy-size machine test of R134); no original text deleted; no status changed; registry not edited. New programs audits/scripts/audit_r627_r630_pass2.py, audits/scripts/audit_r630_pointcount_pass2.c, audits/scripts/audit_r631_r637_pass2.py.
- 2026-12-20, audit run 326: proofs/SLICE_STRENGTH_FQ_CLAUDE.md: two bracketed auditor annotations (round 662: E326, mu on the R136 gadgets; round 664: linearity) and an 'Auditor revision (run 326)' section at the end; no original text deleted; no status changed; registry not edited. New programs audits/scripts/audit_r661_r672_qf2_pass2.c, audits/scripts/audit_r661_r672_pass2.py.
- 2026-12-20, audit run 327: proofs/SLICE_STRENGTH_FQ_CLAUDE.md: two bracketed auditor annotations (round 676: M327, padding obstruction count; round 679: E327, false dichotomy with counterexample) and an 'Auditor revision (run 327)' section at the end; no original text deleted; no status changed; registry not edited. New programs audits/scripts/audit_r674_r684_full_pass2.c, audits/scripts/audit_r674_r684_pass2.py.
- 2026-12-20, audit run 330: proofs/SLICE_STRENGTH_FQ_CLAUDE.md: one bracketed auditor annotation (round 729: E330, false 'only if' with counterexample) and an 'Auditor revision (run 330)' section at the end; no original text deleted; no status changed; registry not edited. New programs audits/scripts/audit_r708_r713_rank1_pass2.c, audit_r708_r713_pass2.py, audit_r721_r722_counts_pass2.py, audit_r729_pass2.py.
- 2026-12-21, audit run 351: proofs/MILESTONE_B_FILTERS_CLAUDE.md: two bracketed auditor annotations (Section 53 and the run 191 revision: E351, auditor variant DC' false, counterexample) and an 'Auditor revision (run 351)' section at the end (counterexample family, Auditor Lemma DOM+ with proof, open question DC-E); proofs/STATUS_ROUTE_B_CLAUDE.md: one bracketed annotation in the run 191 revision and a short 'Auditor revision (run 351)' section; no original text deleted; no status changed; registry not edited. New programs audits/scripts/audit_routeB_r1194_dcprime_pass2.c, audits/scripts/audit_routeB_r1194_dcprime_pass2.py.
- 2026-12-21, audit run 354: proofs/MILESTONE_B_FILTERS_CLAUDE.md: one bracketed auditor annotation (Section 107: LV1 proved) and an 'Auditor revision (run 354)' section at the end (Auditor Lemma LV1* with proof, explicit constant of PL1, tests); proofs/STATUS_ROUTE_B_CLAUDE.md: one bracketed note in round 1247; no original text deleted; no status changed; registry rows not edited (note appended). New programs audits/scripts/audit_routeB_r1242_star_codeg_pass2.py, audits/scripts/audit_routeB_r1247_lv1_proof_pass2.py.
- 2026-12-22, audit run 356: proofs/MILESTONE_B_FILTERS_CLAUDE.md: three bracketed auditor annotations (Sections 137, 138, 140: E356, heavy-pair count ignores M <= N) and an 'Auditor revision (run 356)' section at the end; proofs/STATUS_ROUTE_B_CLAUDE.md: one bracketed note in round 1280; no original text deleted; no status changed; registry not edited. New program audits/scripts/audit_routeB_r1277_1278_pass2.py.
