# Exterior strength over the field with two elements

This English research archive preserves the available mathematical record.
The long-term research objective is P versus NP. The current phase is
preservation, independent verification and consolidation. Exploratory research
and rederivation of established results are suspended.

## Mathematical setting

Let \(V=\mathbb F_2^n\) and use juxtaposition for exterior multiplication.
The strength \(\sigma(Q)\) of \(Q\in\Lambda^4 V\) is the least number of
products \(A_i B_i\), with \(A_i,B_i\in E=\Lambda^2 V\), whose sum is \(Q\).
Squaring any quadratic exterior element gives zero in characteristic two.
Consequently multiplication induces \(\mu:\Lambda^2 E\to\Lambda^4 V\).
The lift formulation in the baseline is
\[
\sigma(Q)=\tfrac12\min_{\mu(T)=Q}\operatorname{rank}T.
\]
Rank of a bivector means the rank of its contraction map from the dual to
the underlying space. The support of a lift is the image of that map. For
a factor space, minimum rank means the minimum over its nonzero elements.
A deterministic FPT algorithm in \(t\) must have runtime \(f(t)n^{O(1)}\)
with an exponent independent of \(t\), on coordinate input.

## Research record

- [Theorem registry](THEOREM_REGISTRY.md) contains permanent IDs, statements,
  sources, proof evidence, complexity and status.
- [Dependency graph](DEPENDENCY_GRAPH.md) records proof prerequisites and
  missing source material.
- [Proof sources](proofs/) include the five-step FPT outline and separate
  files for high-rank uniqueness, coordinate inversion, universal projection
  and gauge normalization.
- [Paper I](papers/paper_I.tex) is an English LaTeX manuscript draft.
- [Audit record](AUDIT.md) distinguishes mathematical evidence, review and
  novelty. [Literature](LITERATURE.md) records the pending originality work.
- [Open problems](OPEN_PROBLEMS.md), [failed approaches](FAILED_APPROACHES.md),
  [experiments](experiments/README.md) and [changelog](CHANGELOG.md) track
  unresolved work and reproducibility.

General deterministic FPT (R008) and unrestricted NP-completeness (R007)
are preserved as reported claims with unresolved audit discrepancies.
The bounded-support algorithm (R019) addresses a restricted input regime.
The supplied consolidation and the recovered audit checkpoint provide
different assessments. The recorded proofs and counterexamples currently
available in full are in the archived automation reports.

## Status definitions

- **PROVEN** means the complete proof has been independently verified.
- **CONDITIONAL** means the conclusion is established subject to a stated
  hypothesis whose proof is unresolved.
- **PENDING AUDIT** means a proof is reported or available but its
  independent review is incomplete. The registry specifies which proof
  materials are actually accessible.
- **CONJECTURE** means no complete proof is known to the project.
- **REFUTED** means a counterexample is recorded.
- **SUPERSEDED** means a stronger result covers the same claim's scope.
  Its record, evidence and permanent identifier survive.

## Incremental updates

Use the current Git revision as the baseline. Check the registry before
selecting an open problem. When exploration resumes, record the precise
claim, dependencies, source, proof and any experiments as they occur.
Compare against the existing registry and literature for duplicate or
subsumed claims. Route new results to independent audit and record failed
attempts with their specific obstruction. Update the registry, graph and
changelog in the same commit. Retain original source files and mark later
corrections with provenance. Count independently verified, nonduplicate
results usable as proof dependencies. Any restarted automation must first
read this document and the current revision of the registry.

## Algorithm-side research resumed

The two ETH preprints are working assumptions for the algorithm-side
comparison. See the [contraction reading note](ETH_CONTRACTION_NOTE.md)
and the [cut-rank lift proof](proofs/COUNTING_CUT_LIFT.md). The exterior
strength archive remains available for reference.

## a-strength of graph cubics (added 2026-11-29)

For a cubic \(T\) and a new variable \(a\), \(s(T)=\sigma(aT)\). Results
R022–R026 concern \(T_{C_5}\), small direct sums, and the bound
\(s(T_{C_5}\oplus T_{C_5})\ge5\) ([proof](proofs/DIRECT_SUM_2C5.md)).
Whether \(s\) is additive on disjoint variables is open. All entries are
PENDING AUDIT.

## Manuscript for external review (added 2026-11-30)

[papers/fpt_theorem.tex](papers/fpt_theorem.tex) is a self-contained
six-page proof of the fixed-parameter theorem (R008,
\(2^{O(t^4)}\operatorname{poly}(n)\)) assembled from the notes listed in
[proofs/FPT_SUMMARY.md](proofs/FPT_SUMMARY.md). It has no author line and
states its review status. Build: `pdflatex fpt_theorem.tex` twice in
`papers/`.


## Recovered hardness proofs (originating conversation, 2026-11-29)

The complete normalized proofs are now available:
- [R006 sharp unified forcing](proofs/R006_SHARP_FORCING.md), including the mixed-interference argument and the original O(t^{3/2}) threshold.
- [R007 linear-parameter hardness](proofs/R007_LINEAR_HARDNESS.md), the main hardness theorem for Paper I.
- [HARD02 independent CLIQUE route](proofs/HARD02_CLIQUE_HARDNESS.md), retained as an alternative.

These restore the previously missing mathematical evidence; they are not verbatim historical sources and remain PENDING AUDIT. Quinlan (2011) supplies the classical arbitrary-field trivial-spectrum bound needed by R002. R029 is retained as an elementary quadratic-threshold alternative. The user directs that redundant hardness parameter optimization stop; prioritize proof audit and algorithm-side research. State complexity transfers unconditionally, without assuming ETH. Earlier historical descriptions of missing proofs above and in the archive refer to the pre-recovery state.

## Current research phase: explicit exterior lower bounds

The user's latest instructions supersede historical algorithm-side directions above: no SAT/ALG work, no optimization of hardness reductions or FPT exponents, and no fixed deadline. Phase A literature comparison and initial Phase B computations are in [EXPLICIT_LOWER_BOUNDS_PHASE_A.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md). Paper I is frozen for independent audit. The current objective is a polynomial-time explicit quartic family with superlinear restricted quadratic-product strength, with no claim of P != NP. S4 and XOR-plane families have proved linear upper bounds and are calibration examples. Cyclic arithmetic-progression quartics remain a candidate pending exact small-instance results and structural checks.

## Phase B follow-up

[Phase B second batch](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md): recovered Theorem M and extended it to a nonzero residual divided-power ideal condition; ruled out the natural pair-sum rule for odd cyclic AP; obtained additional exact small values and certified intervals. No explicit superlinear lower bound yet. Active scope and lack of deadline are unchanged.

## Phase C initial batch (Phase B still partially open)

[EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md) records LB08–LB11. All three full flattenings can occur at strength two, so full flattenings are not a reliable strength certificate. New four-partite MDS-code candidate Q_p has p≤σ≤p² and h_gamma≤p−2; invariant balanced rank sum is exactly p², with quadratic lower bound for invariant exterior lifts only. Active target: quantify arbitrary symmetry-breaking cancellation. AP9/AP10/XOR10 remain unresolved after timeout; no lower-bound inference from it. No SAT algorithm or FPT/hardness optimization, no deadline.

## Phase C second batch

[Canonical-space rigidity and cancellation tradeoffs](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md) (LB12–LB14). Improved ordinary and invariant upper bound to (p²+1)/2. Exact restricted minimum in S=span(F_c,B,D) is (p²+1)/2, without invariance; full kernel of multiplication on Λ²S has dimension two. Any O(p)-length unrestricted lift requires Ω(p³) off-code cancellation positions and Ω(p) Fourier charges in some component. These conditions do not prove an unrestricted superlinear bound. Next: quantify rank reduction when arbitrary outside directions are introduced. Phase B unresolved intervals unchanged. No deadline or frozen-line optimization.

## Phase C third batch

[Half-space rigidity and rectangle rank amplification](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md) (LB15–LB16). Exact restricted minimum (p²+1)/2 persists with arbitrary coefficients on two complementary cross pairs and up to two pure group blocks. For two pure groups the allowed space is half of the full quadratic space. One rank-two perturbation can create a rectangle residual of rank p²−p+2; hence a per-equation rank estimate cannot extend rigidity. Next: simultaneous multidegree constraints and shared coefficient-space perturbations. General bound remains p≤σ(Q_p)≤(p²+1)/2. Phase B intervals unchanged.

## Phase C fourth batch (user feedback)

[Single-direction experiments and Q3](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md). Stop interpreting allowed factor-space dimension as percentage progress. For p=3, 501 of 511 nonzero single directions in E13 preserve exact restricted strength 5 with pure blocks 2,4; ten exceptions remain [4,5]. Other pure-block choices behave differently. R034's concurrent explicit witness independently verified, ordinary 3≤σ(Q3)≤4. Its outside dimension is six or eight relative to the LB15 spaces; no rank reduction by one rank-two kernel correction of that particular lift. Priority: decide σ(Q3)≤3, study the witness's structure, and resolve exceptional k=1 cases rather than expand restricted models as an end in itself. No deadline or unrelated research.

## Phase C fifth batch

[Exact support-intersection exclusion](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md): for the actual R034 four-product witness with support U of dimension eight, all lines, planes and three-dimensional subspaces of U satisfy an exact multiplication intersection identity. The degree-four multiplication kernel is generated by the divided square of the witness. Every extension by up to three arbitrary directions retains restricted strength four. A rank-six lift, if it exists, must intersect U in dimension at most two and differ by a kernel element of rank at least ten. Ordinary sigma(Q3) remains 3 or 4; three new solver variants returned UNKNOWN. The next relevant cases have support intersection 0,1,2; do not mistake local exclusion for global minimality. No deadline, no frozen-line optimization.

## Phase C sixth batch

[Global trilinear annihilation condition and shared-plane exclusion](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md). For a rank-six lift of any quartic Q with γ₂(Q)=0, its support S obeys QABC=0 for all A,B,C∈S. For Q3, exact elimination on all 10795 planes in R034's support leaves one exceptional plane, which is excluded analytically by two slice arguments. Every rank-six lift must share at most one dimension with that support; any correction from H* has rank at least twelve. Sixteen full-height group slices also exclude one of the 255 potential shared lines. Ordinary σ(Q3) remains 3 or 4; zero and one-dimensional intersections are serious open cases. Prioritize the global necessary condition rather than further local rank walks. No unrelated research or deadline.

## Phase C seventh batch

[Global cubic-cover obstruction](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md): exact finite proof that the three cubic slices require a common quadratic space of dimension at least four, with verified upper bound five. Thus any hypothetical rank-six Q3 lift must have nonzero pure lift after each whole-group deletion; possible projected dimension/rank pairs are (4,2),(4,4),(5,4),(6,6). Rank-two pure factors share a linear support of dimension at most four. Next prioritize classifying these graded cases. Ordinary sigma(Q3) remains 3 or 4. No asymptotic breakthrough, no unrelated optimization.

## Phase C eighth batch

[LB27–LB28](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md) exclude both (4,4) analytically and (4,2) by complete finite enumeration. Every whole-group deletion of a hypothetical rank-six Q3 lift must have ρ≥5, pure rank 4 or 6. No common zero-product pure pair survives all seven slice constraints. Remaining classes (5,4),(6,6) are open; ordinary σ(Q3) remains 3 or 4. Prioritize rank-four projected kernel lift structure; no asymptotic claim or unrelated optimization.

## Phase C ninth batch

[Rank-four pure kernel support theorem](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md): every rank-four kernel on nine variables has common linear support ≤8 and minimum quadratic rank ≤4 (analytic cases plus exhaustive pencil representatives). General multiplication degree cap LB30; LB31 gives contraction constraints for the (5,4) case. Concurrent round 336's r341.py tests individual pure data; a complete target-compatible enumeration is still missing. Rank-six pure kernels can have full nine-dimensional linear support. Ordinary sigma(Q3) remains 3 or 4. No asymptotic claim or unrelated optimization.

## Phase C tenth batch

[Joint contraction and graph recovery](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md) (LB32–LB33): in case (5,4), b=0, the three contractions modulo c must span exactly two dimensions and c≠0. All 7704 dimension-three pairs surviving LB31 excluded by exact linear computations and finite enumeration; 210 pairs in 12 orbits remain. The b≠0 branch and case (6,6) remain open. Concurrent round 337 gauge normalization and divided-cube identity preserved. Ordinary sigma(Q3) remains 3 or 4; no general superlinear bound.

## ACTIVE DIRECTION (owner supersedes Phase C): R034 generalization only

Freeze ordinary Q3 decision: 3 ≤ σ(Q₃) ≤ 4，倾向 4；已排除交叠维数 ≥ 2 的情形、秩零与秩二纯 lift、秩四纯核 b = 0 分支的三维收缩像；剩余情形见归档。Retain every previous proof, audit, script and unresolved record. No further work on the 12 dimension-two orbits, b≠0, or rank-six pure kernel. LB33 graph recovery is the R008 step-5 mechanism reused, not a new technique. Other agents should respect this change of research scope.

[R034 generalization, batch 1](proofs/R034_GENERALIZATION_01.md): exact translated three-row gadget extracted from the archived first witness, explicit general construction σ(Q_p)≤p²/3+O(p). Actual lengths p=5:13, p=7:25 (tie LB12); p=11:49 vs61, p=13:71 vs85, p=31:353 vs481. Second original solver witness not available in repository, so a separately verified symmetry image was analyzed and clearly labeled. The new bound saves Θ(p²) from LB12 but remains quadratic. No growth exponent decision. Continue improving R034 construction, with priority to larger row coverage or shared orbits; no new subproblems or optional divided-power task before completing this direction. Only report milestones of steps 2 or 3, otherwise archive silently.

## R034 step 3: code variants and row-subform bounds

[New results and exact computation](proofs/R034_GENERALIZATION_03.md): the existing LB34 template covers at most three rows, with three possible exactly for harmonic cross ratios and two otherwise. At p=11,13 λ=2 bounds 49,71 (leading coefficient 1/3); λ=3,4 best tested general upper bounds 61,85 (LB12, coefficient 1/2). Simplified gadget improves Q5 upper bound to 12. Row forms k=1..6 have lower bound p, with equality certified only at k=1; no ck p bound uniformly in growing k. Retain Q_p; λ=3 comparison only. No expanded pure-support search or reopened Q3 decision.

## R034 step 3: candidate promotion and exact row-increment result

[LB38–LB39](proofs/R034_GENERALIZATION_04.md): λ=3 is co-primary with λ=2 by owner directive. Nonharmonic wide monomial-vs-four-monomial trace-zero class (all cross orientations) covers at most two rows at p11,13. Both multi-monomial factors only sampled; best proved nonharmonic upper remains (p²+1)/2. Harmonic two distinct rows have exact ordinary strength p for all odd primes: zero first row increment, explicit p-product identity. p5 k3 remains [5,7]; p7 k3 [7,10]. k4 upper improves to 2p. No uniform superlinear lower bound; Q3 decision remains frozen. Concurrent R037 preserved.

## R034 two-row compatibility

[LB40–LB41](proofs/R034_TWO_ROW_COMPATIBILITY_02.md): equality cases have every pure projection dimension p through 2p. Complete zero-pure-lift subclass parametrization by block lines and a linear equation; local monomial-pair compatibility iff harmonic, without translation equivariance. The first nonharmonic lambda=3 prime is p=7 (not p=11); p=5 has exact strength 5 by relabeling. Unrestricted p7 interval [7,8] remains. No other branch reopened. [VP/VNP transfer check](proofs/VP_VNP_TRANSFER_NOTE.md): characteristic two included for HC, not permanent; single-spectral-point uniform balanced-pair pricing has linear ceiling. Conditional VP/VNP separation alone gives no Q_p bound.

## Active checkpoint: unrestricted nonharmonic two rows

[LB42](proofs/R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md) refutes single-row block localization under symplectic changes of factor basis at every pure projection dimension, including zero pure lift. LB40 still classifies the linear cover and its correction space. At p=7, lambda=3, the unrestricted seven-product Boolean model returned UNKNOWN (timeout); strength remains in [7,8]. Continue this decision only. The two ETH preprints remain working assumptions. Other research branches are frozen.

## Two-row checkpoint

LB43 excludes two coordinate linear covers at pure dimension seven. At least one block line must mix coordinates in that case. The unrestricted interval is [7,8]. [Proof](proofs/R034_TWO_ROW_COORDINATE_COVERS.md)

## Active two-row checkpoint

LB44 excludes even one coordinate cover at pure dimension p. Both rows must have a mixed block line. Unrestricted p7 strength remains in [7,8]. [Proof](proofs/R034_ONE_COORDINATE_COVER.md)

## Active checkpoint: zero pure lift excluded

LB45 excludes all rho=p two-row code witnesses. At p=7, lambda=3 only rho=8,...,14 remain; smallest pure rank is two. Unrestricted strength remains 7 or 8. [Proof](proofs/R034_ZERO_PURE_LIFT_EXCLUSION.md)

## Rank-two checkpoint

LB46 forces the common divisor of a divisible pure pencil to be one coordinate and leaves 168 ordered cover pairs at p7 lambda3. The rank-two branch and [7,8] interval remain open. [Proof](proofs/R034_RANK_TWO_COMMON_DIVISOR.md)

## Rank-two pencil checkpoint

LB47 excludes all common-divisor candidates. At rho=8 only the pure pencil <ab, ac+bd> on four independent directions remains. Unrestricted p7 strength remains 7 or 8. [Proof](proofs/R034_RANK_TWO_PENCIL_EXCLUSION.md)

## Direct p7 two-row decision checkpoint

[Solver, coverage justification and outputs](experiments/exterior-lb/r034_generalization/decision_p7/README.md). Both unrestricted exact-rank encodings returned UNKNOWN for lambda=3 at rho=8 through 14. LB39's lambda=2 certificate recovered and independently multiplied back at rho=14. Recovered the previously unpublished workspace frontier, added translation-canonical pairing words and processed an unrestricted rho=9 leaf. Continue from frontier.json; no new branch theorem or exact nonharmonic decision.

## Direct p7 search: affine parity words

[Computational checkpoint](experiments/exterior-lb/r034_generalization/decision_p7/README.md). The lambda-three action has 42 coordinate maps and 6,394,144 complete parity-word orbits. The relabelled LB39 control passed independent expansion and rank verification. All-threes unrestricted leaves at rho 8 through 14 and rho-ten and rho-eleven zero prefixes timed out. No certified global exclusion or nonharmonic witness. Verified disjoint frontier coverage at each rank, with 26 pending leaves. Continue via resume.py.


### R034 direct decision checkpoint: incidence graph normalization

The full coordinate group has order 336 at lambda three, giving 804,460 formal parity-word orbits. A replayable coordinate map sends every 01 prefix to 00, skipping seven duplicate leaves across the seven ranks. The harmonic template returned SAT and independent multiplication recovered the target at pure rank 14. The unrestricted prefix 0 timed out at ranks 12, 13 and 14. The frontier audit verifies 28 pending leaves and zero unrestricted UNSAT records awaiting certification. The nonharmonic strength remains in {7,8}. See [proof, reproduction and scope](experiments/exterior-lb/r034_generalization/decision_p7/INCIDENCE_NORMALIZATION.md).


### R034 direct decision: coefficient simplification

At pure rank eight the existing LB47 equations imply all 5,985 pure quartet equations. Compiling this identity and explicit zero coefficients leaves 2,870 quartic equations with 71,400 bilinear term occurrences. Unrestricted leaves 00 and 02 at rank eight timed out. The audited frontier contains 32 pending leaves across ranks 8 through 14; the next leaf is 03 at rank eight. The LB39 control passed independent multiplication at rank fourteen. The matching nonharmonic support has a replayable forced off-target coefficient. Unrestricted nonharmonic strength is still in {7,8}. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COEFFICIENT_SIMPLIFICATION.md).


### R034 direct decision: exact fixed-pure completion

Both calibrated pure lists have cubic rank 259, leaving 35 kernel variables per row. Unrestricted mixed completion on the harmonic list recovers a verified rank-14 seven-product solution. The corresponding nonharmonic list has seven forced off-target terms, replayed independently from singleton triples. The varying-pure search now drops redundant double-row coefficients. Rank-eight 03 and rank-nine 00 timed out; 36 pending leaves cover ranks 8 through 14 with the recorded symmetry skips. The strength remains in {7,8}. [Derivation, scope and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/FIXED_PURE_COMPLETION.md).


### R034 direct decision: projection tests on varying pure factors

The unrestricted encoder now includes all 2,660 odd-target boxes with two singleton axes; the tests use only pure coefficients. An independently generated table matches exactly. Rank-nine leaves 02 (266 probes) and 03 (full probes) timed out; the replayed partition has 38 pending leaves over ranks 8 through 14. The rank-14 harmonic control passed independent expansion; the negative template control retains its forced-coefficient certificate. The unrestricted decision is open. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/PURE_PROJECTION_CUTS.md).


### R034 direct decision: partition of the all-threes word

The all-threes leaf requires 42 nonzero pure columns, subsuming all 2660 box probes. Split by first nonzero active-row indices; replayed cover has 54 pending leaves. Rank-nine parent and first child timed out at 120 and 15 seconds. The rank-14 harmonic control passed witness multiplication on its measured word. The nonharmonic decision remains open. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COLUMN_OWNERS.md).


### R034 frozen-frontier measurement

Submitted 54 leaves plus one overlapping diagnostic parent to a local four-worker pool. Both hour-budget priority tasks started. No unrestricted result at launch. The independently verified harmonic control took 0.242 s with Z3 and 11.419 s with the native-XOR backend including translation. Queue remains 54; automatic splitting disabled. See [measurement](experiments/exterior-lb/r034_generalization/decision_p7/LONG_MEASUREMENT.md).


### R034 long-budget recovery

The four local jobs lost their processes before emitting terminal status. Four partial logs are archived as interrupted. No verified closure; 54 leaves remain. A read-only Actions matrix is defined for the frozen frontier plus the overlapping diagnostic parent. Workflow publication alone is not evidence of execution.


### R034 persistent runner checkpoint

GitHub Actions run 46620607065 on commit 733c29f produced 38 checked timeout artifacts, including the overlapping one-hour rank-nine diagnostic parent and 37 distinct half-hour leaves. The rank-ten 00 priority leaf was still in progress at this snapshot. Each artifact was matched to its command, native solver status and timeout reason. No closed leaf or split; 54 pending. Retrieve the remaining 17 artifacts before evaluating final batch performance. Raw logs and provenance are in decision_p7/run46620607065.


### R034 completed frozen-frontier measurement

All 54 mutually exclusive leaves and the overlapping rank-nine diagnostic parent returned UNKNOWN (timeout). The 53 half-hour leaves, the one-hour rank-ten 00 leaf and the one-hour parent used 28.5 hours of configured solver budgets in total. Rank-ten 00 logged 3600.92 s; the parent logged 3604.08 s. No leaf closed, no split and no unrestricted certificate. Every leaf has exactly one matching batch artifact. The final paired template control reproduced the harmonic witness, independently multiplied at rank 14; the nonharmonic template contradiction was replayed. Stop re-running this frozen batch with the same settings. The unrestricted strength remains in {7,8}.

## R034 decision checkpoint: quotient gauge on mixed ranks

On unrestricted, owner-free leaves of ranks 9 through 13 the radical partners can be cleared on the symplectic pivot columns. This implies the exact rank check. The rank-ten 00 pilot returned UNKNOWN (90 s). The rank-fourteen harmonic control passed independent multiplication. A separate partial-input certificate fixes 36 of 210 labeled pure columns at lambda three. No leaf was closed or split; the queue contains 54 leaves. [Proof, code and replay](experiments/exterior-lb/r034_generalization/decision_p7/QUOTIENT_GAUGE.md).

## R034 coordinate-support cut and running comparisons

At p=7 and lambda=3 the rank-fourteen encoder now requires at least fifteen active pure coordinate columns. A replayable certificate checks all 228486 marked records for the fourteen-column case. The harmonic calibration retains LB39. Unrestricted timed runs are in progress at ranks 10 and 14 with prefix 00. No frontier leaf is closed. [Derivation and replay](experiments/exterior-lb/r034_generalization/decision_p7/COORDINATE_SPAN_CHECK.md).

## R034 persistent measurement of the two changed models

The local rank-10 and rank-14 prefix-00 attempts lost their execution environment before any solver status was logged. Their partial outputs are archived as interrupted, with zero closed leaves. A two-job workflow repeats only these changed models on persistent runners (3600 and 1800 seconds respectively). Each job checks the certificate and tests the literal harmonic LB39 witness up to coordinate and pair permutations. The coverage remains 54 pending leaves. See `.github/workflows/r034-support-measurement.yml` and `interrupted-support/` in the decision directory.

## R034: completed durable measurements and dual projection probes

Reconciled both verified ZIP archives from run 46680280469. The unrestricted prefix-00 leaves timed out at rank ten (3600.71 s) and rank fourteen (1807.32 s). An equivalent optional row-span encoding reduced the rank-ten 02 probe assertions from 2534 to 282. The 90-second test also timed out. All 54 leaves remain pending. The harmonic control independently reproduces LB39. [Derivation, measurements and replay](experiments/exterior-lb/r034_generalization/decision_p7/DUAL_PROBES.md).

## R034 incremental coefficient checks

The rank-fourteen all-threes unrestricted leaf rejected eight relaxed assignments across two time-limited runs. Both ended UNKNOWN. The reusable seed has 4071 original off-target equations. The harmonic template was verified against LB39; the queue remains at 54 pending leaves. [Exactness and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COEFFICIENT_REFINEMENT.md).

### R034 seven-product decision checkpoint

The rank-14 all-threes restart rejected 102 additional models in 40 seconds. The 116-coordinate restart seed blocks all archived rejections. The unrestricted verdict remains UNKNOWN, with 54 pending leaves. [Proof, measurements and replay](experiments/exterior-lb/r034_generalization/decision_p7/PACKED_QUARTETS.md).

### R034 projected dual decision checkpoint

Three coefficient functionals yield exact bilinear constraints of ranks 20, 58, 58. Independent expansion checked all three. Nine unrestricted attempts covering ranks 8 through 14 ended UNKNOWN. All 54 leaves remain pending. [Proof, solver and replay](experiments/exterior-lb/r034_generalization/decision_p7/PROJECTED_DECISION.md).

### R034 matched rank-14 dual measurements

The same 116-coordinate seed and 120-second budget yielded UNKNOWN with and without the three duals. Exact elementary basis changes reduced input occurrences from 28847 to 22876. Four measurements closed no leaf. The restart union has 133 coordinates, with 54 leaves pending. [Proof and actual comparisons](experiments/exterior-lb/r034_generalization/decision_p7/PAIRED_DUALS.md).

### R034 rank-14 relaxation certificate

303 multiplied assignments cover every one of the 37,910,278 two-coordinate augmentations of the 133-equation seed on the all-threes leaf. A tested three-coordinate augmentation also has an explicit relaxation witness. Five unrestricted attempts returned UNKNOWN. All 54 leaves remain pending. The restart seed has 196 coordinates. [English proof and replay](experiments/exterior-lb/r034_generalization/decision_p7/CORE_PAIR_COVER.md).

### R034 shared cubic functionals

One cubic functional excludes the pure spans of four archived assignments for every mixed lift. The combined image of five spans has full dimension 1330. Two unrestricted transfer attempts were UNKNOWN. Rank-14 and rank-10 coordinate restarts have 203 and 202 equations. All 54 leaves remain pending. [Proof, checks and replay](experiments/exterior-lb/r034_generalization/decision_p7/SHARED_CUBIC.md).

### R034 joint projected image checkpoint

Six projected coordinates detect an archived pure span passing all separate tests. Fresh models fill the six- and seven-dimensional projections. Three unrestricted runs were UNKNOWN; 54 leaves remain pending. Rank-14 and rank-10 restart unions have 217 and 203 coordinates. [Proof and actual checks](experiments/exterior-lb/r034_generalization/decision_p7/JOINT_IMAGE.md).

### R034. Adaptive full cubic-image checks for p=7

A common two-dimensional projection separates three sampled unrestricted pure spans, with concatenated image rank 714. Seven unrestricted solver runs returned UNKNOWN on two leaves. The harmonic control matches LB39 under independent multiplication. The cover has 54 pending leaves. [Proof, replay instructions and checks](experiments/exterior-lb/r034_generalization/decision_p7/LEARN_IMAGE.md).

### R034. Projected quotient rank for the two-row seven-product decision

Two sampled pure spans admit checked quotient-rank-three cuts. On 1395 rank-ten observations the frozen cut rejected only four occurrences of the same starting assignment. Nine interrupted trajectories and two completed UNKNOWN continuations closed no leaf. The harmonic control independently reproduces LB39. All 54 leaves remain pending. [Derivation, counts and replay](experiments/exterior-lb/r034_generalization/decision_p7/PROJECTED_EXTENSION.md).

### R034. Simultaneous mixed-row completion

Joint elimination now tests both target rows against the same pure unknowns. A calibrated translation family at lambda three has two row-compatible 117-dimensional affine spaces, both ruled out by checked pure-quartic parity certificates. Releasing the pure translation constraint gives dimension 819 and explicit counterexamples to transfer of both certificates. Two unrestricted leaf runs returned UNKNOWN; 54 leaves remain pending. [English proof, solver and checks](experiments/exterior-lb/r034_generalization/decision_p7/JOINT_MIXED.md).


### R034 unrestricted p=7 decision checkpoint: unfolded parity

Two calibrated 819-dimensional pure fibers share an independently checked 78-quartet contradiction. Seven translated necessary equations rejected all 59 archived candidates on rank ten, prefix 02. New unrestricted runs remain UNKNOWN. All 54 leaves remain pending. [Proof, scope and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/UNFOLDED_PARITY.md).


### R034: exact row completion across the unrestricted frontier

All 54 leaves reached a reproducible eight-model checkpoint. Independently verified 432 obstructions and 1728 newly activated coordinates. All 432 also fail the cubic-only test. The new staged mode reserves full row completion for cubic passes. No leaf closed. [Proof, measurements and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/ROW_COMPLETION.md).


### R034: first staged long-budget artifact audit

Nineteen distinct leaf jobs returned UNKNOWN after 9.5 aggregate solver-budget hours. Independently checked all 3696 joint cubic obstructions. On a fixed 147-assignment sample the tripartite projection detects 20 and the union of three one-color tests detects 93. A tripartite preload continuation of rank ten prefix 03 timed out without returning a model. The 54-leaf cover remains open. [Proof, evidence and restart instructions](experiments/exterior-lb/r034_generalization/decision_p7/STAGED_LONG_AUDIT.md).

R034 staged batch, second artifact wave: 38 disjoint leaves and the rank-nine parent returned UNKNOWN in 20 aggregate solver-budget hours. All 6135 cubic obstructions verified. All 54 leaves remain open. [Cumulative audit](experiments/exterior-lb/r034_generalization/decision_p7/STAGED_LONG_AUDIT.md).


### R034: completed 55-job long batch and first-row quotient tests

All 54 unrestricted leaves and the overlapping rank-nine parent returned UNKNOWN in 29 aggregate solver-budget hours. All 6960 candidates already fail the first row. Four quotient-coordinate tests rejected 2784 of 3384 held-out assignments. The eight-model paired pilot took 58.19 seconds with the tests and 12.74 seconds without them. No leaf closed. [English proof, controls and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/FIRST_ROW_QUOTIENT.md).

### R034: exact row-deletion lifting at p=7

Seven factors of pure rank 13 multiply to the full first row and second-row indices 4,5,6 at slope 3. The unrestricted rank-14 prefix 02 continuation timed out; 54 leaves remain pending. [Proof, certificate and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/ROW_DELETION_LIFT.md).

### R034: certified two-sided repair tests

Any full repair of the recorded rank-13 ten-term witness must change monomials involving at least three of the ten coordinates outside the four missing quartets. Forty local spaces have direct coefficient certificates and five have independently replayed clause proofs. The unrestricted rank-13 prefix 03 timed out after strengthening. All 54 leaves remain open. [Proof, traces and full scope](experiments/exterior-lb/r034_generalization/decision_p7/TWO_SIDED_PATCH.md).

### R034: three-coordinate repair checkpoint

Of 120 choices, 104 now have checked local refutations and 16 remain pending. Eleven prior proofs transfer by affine image inclusion. The unrestricted rank-12 prefix 02 remains UNKNOWN and all 54 global leaves remain open. [English proof and reproducible audit](experiments/exterior-lb/r034_generalization/decision_p7/TRIPLE_CORE_TRANSFER.md).

### R034: checked 83-equation triple core

The extra coordinates 8,14,21 admit no full repair of the rank-13 reference. The reduced core has a replayed 2610-derived-clause refutation. There are 105 checked and 15 open triple choices. The unrestricted rank-11 prefix 00 timed out; 54 global leaves remain pending. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/REDUCED_TRIPLE_CORE.md).

### R034 mixed block-line filter

R034: mixed block-line separation for the unrestricted two-row solver. A rank-one block column must be independent of all outside columns. The filter rejects 219 of 6960 archived relaxation models and retains every valid two-block subspace in an exhaustive check. The LB39 control multiplies back. Rank 11 prefix 00 timed out at 120 s after one mixed cut and four quartet refinements. All 54 unrestricted leaves remain open. [Proof, code and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/BLOCK_LINE_FILTER.md).

### R034 deficient block filter

R034: a deficient three-column block forces a rank drop after its deletion. The filter is exact for a two-volume cubic over F2 and rejects 3208/6960 archived seven-block relaxation models. The LB39 control was multiplied back. Unrestricted rank 11 prefix 00 remains UNKNOWN with 54 global leaves open. [English proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/BLOCK_PLANE_FILTER.md).

### R034 contracted quotient planes

R034: contraction of a vanishing quotient cubic forces the span of k active planes to have dimension at most k. Coordinate probes reject all 6960 archived relaxed assignments across the two rows. A fresh unrestricted rank-ten prefix 00 candidate has rank 4 at k=2 and an explicit odd determinant certificate. One mixed cut and four quartets were learned before timeout. All 54 leaves remain open. [Proof and reproducible outputs](experiments/exterior-lb/r034_generalization/decision_p7/CONTRACTED_PLANE_RANK.md).

### R034 simultaneous row obstruction

R034: the rank-ten 00 continuation with 14 replayed mixed-row probes produced a model admitting both separate cubic completions. Three shared coefficient equations give 0=1 on that model. The fixed probes missed all 6960 historical assignments; a weight-two kernel test added 1872 historical rejections to the block filter offline. After 120 s the leaf is UNKNOWN; all 54 leaves remain pending. [Proof and reproducible outputs](experiments/exterior-lb/r034_generalization/decision_p7/MIXED_ORBIT_REPLAY.md).

### R034 shared-edge elimination

R034: two shared coefficients give a minimum-size cubic contradiction on the individually feasible rank-ten assignment. Exact elimination at a fixed edge agrees with direct elimination in 168 checks and rejects 217 archived assignments. The 336-member three-slot orbit misses all archived models; the matched rank-ten prefix 00 run timed out without a model. All 54 leaves remain open. [English proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/SHARED_EDGE_ELIMINATION.md).

### R034 simultaneous contraction

R034: online edge elimination learned a two-equation shared obstruction before the unrestricted rank-ten prefix 00 timed out at 240 seconds. Simultaneous contraction has obstruction rank ten on the reference model and positive rank on all 88411 arrays within mixed-bit distance two. All 54 leaves remain open. [English proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/ADAPTIVE_EDGE_CONTRACTION.md).

### R034 coordinate repair projections

R034: eleven odd cubic identities certify 1320 of 1330 triple-coordinate deletions of the rank-ten reference are inconsistent. The remaining ten projected completions multiplied back. One of 30 first-coordinate lifts of chosen representatives succeeded. Rank-ten 00 remained UNKNOWN after another mixed cut and four refinements; 54 global leaves pending. [Proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COORDINATE_REPAIR_COVER.md).

### R034. Unrestricted p7 decision, mixed-column restoration

The complete affine-kernel restoration scan and a rank-based cross-check rule out seven of ten three-coordinate repair neighborhoods of the stored rank-ten mixed reference. Three neighborhoods survive these tests. The guarded solver adds 49 translated clauses. Two unrestricted rank-ten `00` continuations reported UNKNOWN (180 s and 120 s). No leaf was closed or split. The disjoint frontier has 54 pending leaves over ranks 8 through 14. The harmonic control reproduced LB39, checked by independent multiplication. See [proof and reproduction](experiments/exterior-lb/r034_generalization/decision_p7/COLUMN_EXTENSION_SPACE.md) and [frontier audit](experiments/exterior-lb/r034_generalization/decision_p7/column-cut-cover.log).
