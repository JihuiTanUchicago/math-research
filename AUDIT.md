# Audit record

## R008 and R007 reconciliation

The user consolidation reports that the reviewed material for both claims
showed no gap. Audit checkpoint 10 explicitly calls both unrestricted claims
unresolved. Its reference-lift obstruction concerns the route pursued in
that checkpoint. The record contains insufficient evidence to identify
that route with the five-step proof. Source disagreement is recorded as
an unresolved evidence issue, with no refutation inferred.

R008 has five archived steps in LaTeX. The complete primary proof and its
historical line-by-line audit are outstanding. Recover original materials
before auditing claims or promoting their status. Search the historical
thread associated with each archived report. The matching recorded run and
result identifiers are in the adjacent JSON files.

Correctness assessment, independent audit, and originality are separate
records. A proof appearing in a recovered run is source evidence. A report
that its author reviewed it is insufficient to establish independent review.
Record the exact source revision, reviewer, date, scope, outcome and any
counterexample when an independent audit becomes available.

## Baseline verification

The v0.1 import records available evidence and source disagreements.
The LaTeX compilation and repository integrity checks concern the archive.
They carry no mathematical audit status.

## R022–R026 (a-strength block)

Author: Claude session, 2026-11-27 to 2026-11-29. Self-audit of R025 in
rounds 285–299: hand steps replaced by computation, 1,477 SAT instances
re-verified by an independent encoder and RUP checker, killer counts
confirmed by a second algorithm, second-order tester compared with an
independent implementation on 113,209 matrices. This is not an independent
audit: all code has one author and no external review. Weakest links are
listed in [the proof](proofs/DIRECT_SUM_2C5.md) §9.

## Recomputations of 2026-11-30 (Claude session, round 305)

Reviewer: Claude session (not the author of R001–R021). Code and output:
`experiments/a-strength/r305.py`, `r305.out`; command `python3 r305.py`.
Scope and outcome:

- R021: for \(D=\langle ac,ad,bc,bd,ab+cd\rangle\) in eight variables,
  \(\operatorname{rank}I_6=27\) of 28 (quotient dimension one): confirmed.
  None of the 10,795 two-dimensional subspaces \(N\subset V\) satisfies
  \(D\subseteq N\wedge V\), so no six-dimensional linear quotient kills
  \(D\): confirmed. Not checked: the tensor-power family for general \(k\),
  the exterior-pairing equivalence used in the source proof.
- R001: the identity \(\iota_y\iota_xQ=L+E\) with
  \(\operatorname{rank}E\le4t\) holds on 200 random instances
  (\(n=24\), \(t=2\), coordinate contractions; the bound 8 is attained).
  A numerical check, not a proof review.
- R011: the upper-bound identity for a rank-8 form holds by direct
  multiplication. The lower bounds were not checked.
- R010 applied to \(Q=aT\): \(\gamma_2(aT)=0\), so \(h_\gamma=1\), while
  R022 and R025 give \(\sigma=3\) and \(\sigma\ge5\). No conflict; the
  bound is simply not sharp in this regime.

No status was changed. These are recomputations by a second party, not a
line-by-line audit of the source proofs.

## Recomputations of 2026-11-30, round 306 (R011, R010)

Reviewer: Claude session. Code and output: `experiments/a-strength/r306.py`,
`r306.out`; command `python3 r306.py`.

- R011, rank 8: \(\operatorname{Ann}_2(\gamma_2(A))=0\), hence
  \(\gamma_2(A)\) is not a product of two quadratic elements, without using
  R010. With the two-product identity this confirms \(\sigma=2\) for this
  one form.
- R011, rank 12: the three-product identity holds; \(\gamma_3\ne0\) and
  \(\gamma_4=0\). The lower bound 3 is therefore confirmed only conditional
  on R010. Rank 16: \(\gamma_4\ne0\), \(\gamma_5=0\), same condition.
- R010: the vanishing \(\gamma_{t+1}(\sum_{i\le t}A_iB_i)=0\) holds on 300
  random instances with \(t=1\) and 100 with \(t=2\) (\(n=12\)). Numerical
  evidence, not a proof review.

Not checked: general rank, the elementary-sum and slice statements of R011.
No status was changed.

## R010, round 307

A complete proof of R010 was written from scratch
([proofs/DIVIDED_POWER_BOUND.md](proofs/DIVIDED_POWER_BOUND.md)): product
formula for the generating function, additivity, vanishing of
\(\gamma_j(AB)\) for \(j\ge2\) by a count of bijections. No step failed.
The statement holds for products of arbitrary positive-degree elements
over \(\mathbb F_2\). This is a second proof by a second party; the proof
text itself has not been reviewed by anyone else. With it, the rank-12 and
rank-16 lower bounds of the round-306 entry rest on a written proof.

## R001 and R011 (first statement), round 308

Complete proofs written from scratch in
[proofs/BASIC_IDENTITIES.md](proofs/BASIC_IDENTITIES.md). No step failed.
One point not visible in the synopses was added: the divided powers
defined through monomials are basis independent only on elements without
linear part (Lemma B1); this is enough for R010 and R011. The remaining
statements of R011 were not examined. Proof texts reviewed by their author
only.

## R002, round 309

Tests only (`r309.py`, `r309b.py`; outputs alongside). For \(n=6\): no
failure for \(d=2\) (all pairs up to the action on the first form) and for
random \(W\) with \(d=3,4,5\); an adversarial greedy search found no affine
space contradicting R002. No proof was completed: an induction on two fixed
rows stops at the existence of a pair of vectors whose row map has corank
at least \(s\). Literature found for large fields; see LITERATURE.

Correction, same round: the sentence "No proof was completed" above is
superseded. Using the theorem already recorded in LITERATURE as the input
of R002 (affine spaces of nonsingular matrices have dimension at most
\(r(r-1)/2\)), the proof closes in a few lines:
[proofs/LOW_RANK_REPRESENTATIVE.md](proofs/LOW_RANK_REPRESENTATIVE.md).
It is conditional on that theorem holding over \(\mathbb F_2\), which was
checked exhaustively only for \(r\le3\) (`r309c.py`).

## R003, round 310

Complete proof of the upper bound written
([proofs/KERNEL_SUPPORT_RANK.md](proofs/KERNEL_SUPPORT_RANK.md)); it
follows the synopsis exactly (R002 representative, then R001 on each
decomposable summand with \(Q=0\)). Conditional on (T) through R002.
Test for \(s=1\): exhaustive for \(n=6\), sampled for \(n=8\), no
violation (`r310.py`). The tightness claim was not examined.

## R004, round 311 (finding: one boundary case unproved)

The missing half-dimension lemma was reconstructed in part
([proofs/HALF_DIMENSION.md](proofs/HALF_DIMENSION.md)). Proved: the
intersection bound \(\dim(S\cap U)\ge r\) (pure linear algebra); the lemma
for subspaces of dimension at least \(r+1\) (contraction subspaces plus a
count of radicals); the case \(r=1\). Not proved: subspaces of dimension
exactly \(r\), \(r\ge2\). Consequently R004 is established by second-party
proofs except when \(\dim U'=\dim U=2t\), \(\dim(U\cap U')=2t-r\) and
\(\dim(S\cap U)=r\ge2\). This is a gap in the available evidence, not a
counterexample. The original lemma should be recovered for this case.

## R004, round 312 (round-311 finding resolved)

The boundary case is closed by a sharper form of the R001 error bound
(elements of \(S_x\) have rank at most \(2\dim S_x\)) and a two-covector
argument: Lemmas H1' and H4 of
[proofs/HALF_DIMENSION.md](proofs/HALF_DIMENSION.md). R004 now has a
complete second-party proof that depends on R001 only. The proof text has
been checked by its author only; the original lemma is still unrecovered,
so agreement with the original route cannot be confirmed.

## R005, round 313

An explicit algorithm with a complete correctness proof was reconstructed
([proofs/RANK_GAP_DECODING.md](proofs/RANK_GAP_DECODING.md)): greedy choice
of \(2t\) coordinate contractions by rank gap, unique coordinates of all
contractions (this is where \(16t^2+8t\) is needed), support basis
\(D_k\), pairing by linear algebra using injectivity of \(\mu\) on
\(\Lambda^2U\). Runtime \(2^{O(t)}\operatorname{poly}(n)\). A planted
instance (\(t=1\), \(n=28\)) behaves as predicted (`r313.py`). Checked by
its author only; the original procedure is unrecovered.

## R008, round 314 (steps 1 and 2 only)

Steps 1 and 2 of the five-step outline have a complete second-party proof
([proofs/FPT_STEP1_CLUSTERING.md](proofs/FPT_STEP1_CLUSTERING.md)): at most
\(2^{2t}\) greedy centers, a factor basis within rank \(12t\) of centers,
and a \(2^{O(t^2)}\) skeleton enumeration reducing the decision to an
explicit residual problem. Reading of steps 3 to 5: the gauge step defines
\(J(\ell)=\sum_{i,j}H_{ij}F_i\wedge\iota_{\ell_j}E_j\) and a rank-reducing
substitution; the domain of \(\ell\), the notion of legal solution and the
admissible \(y\) are not specified but look reconstructible. The
projection step states a target property and reports a deterministic
family without construction or proof. Step 5 gives the shape of the
extension equations without the derivation of their coefficients. None of
steps 3 to 5 is verified. The claim R008 as a whole remains unresolved,
consistent with checkpoint 10.

## R008, round 315 (step 3)

Step 3 has a complete second-party proof
([proofs/FPT_STEP3_GAUGE.md](proofs/FPT_STEP3_GAUGE.md)). The missing
definitions were fixed as follows: \(\ell_j\in V^*\) taken modulo the
annihilator of the error support \(S_j\); legal means a solution of the
residual equation with all error ranks at most \(12t\); \(y\) is chosen in
\(S_a\) with \(\ell_a(y)=1\). The key identity (the change of the quartic
is exactly \(y\cdot J(\ell)\)) was also checked on 300 random instances
(`r315.py`). Steps 4 and 5 remain unaudited; R008 as a whole is unresolved.

## R008, round 316 (step 4)

[proofs/FPT_STEP4_PROJECTION.md](proofs/FPT_STEP4_PROJECTION.md).
Existence of a good projection into dimension \(O(t^2)\): proved (random
map, trilinear Schwartz–Zippel, union bound). Deterministic universal
family: constructed explicitly from generalized Vandermonde maps over
\(\mathbb F_{2^s}\) with exponents \(r,rB,rB^2\), with a lowest-term
argument for \(\Lambda^3\); size polynomial in \(n\) and \(t\). Deviation
from the archived claim: the explicit family reaches dimension
\(O(t^2\log t)\), not \(O(t^2)\); closing the gap by enumeration costs
\(2^{O(t^4\log t)}\). So step 4 holds in a form sufficient for a
fixed-parameter algorithm, but the exponent \(2^{O(t^4)}\) of R008 is not
confirmed. Step 5 remains unaudited.

## R008, round 317 (step 5 and overall)

Step 5 has a complete second-party proof
([proofs/FPT_STEP5_EXTENSION.md](proofs/FPT_STEP5_EXTENSION.md)): graph
lifts, explicit extension equations from the bidegree-\((3,1)\) part,
unique solvability from steps 3 and 4, soundness by final verification,
completeness for a minimal legal solution. With steps 1 to 4 this gives a
deterministic algorithm in time \(2^{O(t^4\log t)}\operatorname{poly}(n)\)
([proofs/FPT_SUMMARY.md](proofs/FPT_SUMMARY.md)). Reconciliation with the
two source assessments: the consolidation's "no gap found" and checkpoint
10's "unresolved" both concern the unrecovered original; the present
proofs are a new, self-contained route depending on R001 only. They have
been checked by their author only. No implementation, no end-to-end test.
Status of R008 stays PENDING AUDIT until someone other than the author
reviews the five notes.

## R008, alternative step 4 (2026-11-29, after round 317)

Reviewer: Claude session. Object: the note preserved in
`sources/chatgpt-r008-step4-alternative.md`. Outcome: the construction
(three evaluation points over \(\mathbb F_{2^h}\), the polynomial \(P_T\),
the comparison map between exterior powers over \(\mathbb F_2\) and over
\(K\), the recursion with halving, the family-size sum) is correct; an
explicit constant \(C=256\) for the stopping rule was added. Its step 5
agrees with the independently written Lemmas X1 to X3. Consequence: R008
with running time \(2^{O(t^4)}\operatorname{poly}(n)\) now has a complete
written proof in the archive. This is a cross-check of one assistant's
argument by another; external review and novelty verification are NOT
done, and the status stays PENDING AUDIT. The note's mention of an
NP-completeness proof ("HARD02") refers to material absent from the
archive and is not covered.

## R008, round 318 (numerical self-audit of steps 4 and 5)

Scripts `experiments/a-strength/r318a.py`, `r318b.py` with outputs.
Scope and outcome:

- Step 5: on 200 planted instances (\(\dim X=7\), three outside
  variables, four factors, rank-2 errors) the extension identity of
  Lemma X2 and the \((4,0)\) identity hold in all cases; whenever the
  linear systems have a unique solution (131 cases) it is the planted one;
  no unique-but-wrong solution occurred.
- Step 4, Vandermonde-type family: the lowest-exponent claim holds; for
  \(n=6\), \(N=2\) over \(\mathbb F_{4096}\) the number of bad parameters
  is 10 to 14 per random target, far below the bound 3552.
- Step 4, alternative: the identity
  \(\theta(\Lambda^3\pi_a(T))=P_T(a)\) holds in 120 of 120 random cases.

Not tested: steps 1 to 3 end to end, the recursion, any instance at the
parameter sizes of the theorem. Numerical agreement on small cases is
evidence against algebra slips, not a proof review.

## R008, round 319 (adversarial re-read)

Nine suspicious points were examined in writing
([proofs/FPT_REFEREE_NOTES.md](proofs/FPT_REFEREE_NOTES.md)): degenerate
lifts, the residual equation, legality under gauge moves, external versus
internal sums, universality of the projection family, sections and
bidegrees, completeness, running time, and the use of characteristic two.
No gap found; three clarifications recorded for the write-up. The reader
is the author of most of the notes, so this does not replace an
independent review.

## R006, round 321 (special case only)

The case \(A_i=0\) of R006 (additivity with a high-rank block) was proved
from scratch as R028
([proofs/ADDITIVITY_HIGH_RANK.md](proofs/ADDITIVITY_HIGH_RANK.md)):
unconditionally for threshold \(32t^2\), and for \(8t\,q(4t)\) assuming
(T). The proof also shows that every minimal lift splits off the block.
The general R006 (mixed terms, residual objects, radical) cannot be audited
from the archive: the registry itself notes that its definitions require
the original proof.

## R006, round 322 (reconstruction)

The general probe-gadget statement was reconstructed with explicit
definitions (\(Q_{\rm res}=Q_X+\sum A_{2j-1}A_{2j}\), \(U_{\rm rad}\) the
span of the unpaired \(A_i\), strength modulo \(U_{\rm rad}\)) and proved
completely as R029
([proofs/PROBE_GADGET.md](proofs/PROBE_GADGET.md)), using R001 only.
Differences from the registry row R006: the threshold proved is
\(8(t+s+r)^2\) instead of the reported \(O(t^{3/2})\) expression, and
\(r\) is replaced by \(r_0=\dim U_{\rm rad}\) when the unpaired \(A_i\) are
dependent. Whether the definitions coincide with those of the original
source cannot be checked. The reported probe family of constant rank was
not examined.


## Originating-conversation recovery: R006, R007, HARD02

Normalized complete English proofs were supplied by the user and archived in the three new proof files. A ChatGPT assistant read the supplied arguments and normalized notation and missing copy/paste symbols. No human audit, machine checking, new experiments or novelty verification was performed.

- R006: the small-dimensional factorization of mixed contraction through span(A_i)+im(alpha) is sufficient for the sharp threshold. The pure kernel bound and symplectic completion were checked algebraically. The published abstract of Quinlan (2011), DOI 10.1016/j.laa.2010.11.038, explicitly states the dimension bound over arbitrary fields. The paper itself was not re-proved.
- R007: use the final, stronger R004 theorem in HALF_DIMENSION.md (including H4); specify deterministic Artin-Schreier construction; project anchors and guards in the last step; choose probes at t+1 for the exact one-product gap; account for binary budgets and nonmonotone running-time exponents. The user-reported original experiments were not rerun.
- HARD02: original elementary route retained with the shared-padding variant. No reliance on the sharp rank theorem.
- All proof statuses remain PENDING AUDIT. R007 is the main hardness theorem; HARD02 is the fallback. R029 and the historical records are retained. No ETH-dependent lower bound is asserted.

## R006 sharp forcing proof, cross-check by the Claude research session (round 325)

[proofs/R006_SHARP_FORCING_AUDIT.md](proofs/R006_SHARP_FORCING_AUDIT.md):
every step of the expanded proof in proofs/R006_SHARP_FORCING.md was
checked; no gap found. The result is conditional on the cited eigenvalue
theorem used for R002, which was not verified here. One MINOR remark on
§7. The statement and definitions agree with R029, which remains a
separate proof with a quadratic threshold and no external dependency.
Status of R006 unchanged (PENDING AUDIT); this is an AI cross-check.

## HARD02 (NP-completeness via CLIQUE), cross-check by the Claude research session (round 326)

[proofs/HARD02_CLIQUE_HARDNESS_AUDIT.md](proofs/HARD02_CLIQUE_HARDNESS_AUDIT.md):
all eight sections of proofs/HARD02_CLIQUE_HARDNESS.md were checked step by
step; no gap found; two MINOR wording remarks; Section 5 also tested
numerically (`r326.py`). The proof depends only on NP-completeness of
CLIQUE and the contraction lemma. The optimized variant HARD02-C was not
audited. This is a cross-check between two AI systems; no status is
changed.

## Explicit exterior lower-bound program: Phase A/B pilot

LB01–LB04 are complete written arguments awaiting independent audit. Tests executed locally: S4 n=4..10; 16383 nonzero annihilator candidates each for XOR7 and AP7; verified upper witnesses for larger examples, with no lower-bound inference from failed sampling; XOR certificates n=4..32; 210 general color-rule identities. Raw experiment results and limitations are recorded in [EXPLICIT_LOWER_BOUNDS_PHASE_A.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md). No human review or machine proof checking.

## R007 (linear-parameter NP-hardness), cross-check by the Claude research session (round 327)

[proofs/R007_LINEAR_HARDNESS_AUDIT.md](proofs/R007_LINEAR_HARDNESS_AUDIT.md):
all parts of proofs/R007_LINEAR_HARDNESS.md were checked step by step by
hand (anchor rigidity via R004, linear-syzygy lemma, guard table, forcing);
no gap found. Using R029 for the forcing step makes the chain independent
of any external theorem, with dimension \(O(m^2)\). No computation was
possible at faithful parameters. AI cross-check only; no status changed.

## Explicit lower-bound Phase B second batch

[Proof note](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B.md) and experiments/exterior-lb/phase_b_* record full derivations, upper certificates and observed output. Historical Theorem M was found during the final source comparison, so LB05 is duplicate/reproof, not novel. LB06–LB07 are pending audit. All four new finite solver/lifting witnesses were directly multiplied back; XOR10 structural upper was checked; all 120 planted ideal checks and eight pair-sum membership checks passed. All unknown results retained; no UNSAT proof claimed for t=2 or 3 on the unresolved larger candidates. No independent human review, exhaustive external novelty check, or asymptotic superlinear lower bound.

## Explicit lower-bound Phase A/B file, cross-check (round 329)

[proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A_AUDIT.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A_AUDIT.md):
LB01 to LB04 checked by hand, no gap (one minor omission in LB01:
constant terms). Literature section not checked. New: σ = 2 for both
n = 8 candidates (R032), witnesses verified by multiplication.

## Exterior lower bounds: first Phase C batch

LB08–LB11 complete written arguments, pending audit. Actual computations: six low-strength full-flattening examples, ten MDS-code rank/slice/orbit checks, exact divided-power coefficients for p=3,5,7, four prior witnesses reverified. Nine symplectic-pivot solver branches and one fixed-factor test all returned unknown. No numerical invariant-rank verification, complete new finite exclusion, or unrestricted superlinear lower bound. The new literature note is scoped to the two-partition crossing model; no Lean build was run. See [proof note](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md).

## Explicit lower-bound Phase B file, cross-check (round 331)

[proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B_AUDIT.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_B_AUDIT.md):
LB05 to LB07 checked by hand, no gap; all bitmask witnesses re-verified
(`experiments/a-strength/r331.py`). The method's ceiling is
\(\lfloor(n-1)/3\rfloor\). R032 duplicates the file's XOR8/AP8 result
(found concurrently, different witnesses).

## Phase C second batch

[Proofs](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02.md) and experiments/exterior-lb/phase_c2_*: exact binary elimination verified all four canonical-space lifts at p=3,5,7; product witnesses verified; 1200 seeded diagonal-rank checks passed. Fixed-factor search sampled 30000 candidates without witness; balanced rank search produced upper certificates only. LB12–LB14 written proofs with restricted/unrestricted distinctions explicit. No general superlinear result.

## Phase C third batch

[LB15–LB16](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md) are complete written arguments with the restricted scope explicit. Executed 54 projected W-block systems for two pure groups (all kernel dimension one), 18 mixed systems without pure groups, 36 graph-deformation checks, and ten rank-amplification checks. These tests verify the finite algebraic constraints, not global MinRank optimization. No unrestricted exclusion or exhaustive novelty verification.

## Explicit lower-bound Phase C (first batch), cross-check (round 332)

[proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01_AUDIT.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01_AUDIT.md):
LB08 to LB11 checked by hand, no gap. New: \(\sigma(Q_3)\le4\) and
\(R_{2,2}(Q_3)=5\) (R034), well below the invariant value 9.

## Phase C fourth batch

[Note](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md) and experiments/exterior-lb/phase_c4_* record complete projected-fiber computations, independently verified R034 witness, and all 255 support annihilator tests. 501/511 and 471/511 exact restricted strengths at two placements, no extrapolation. Full unrestricted solver attempts returned unknown; no independent balanced-rank UNSAT proof check. Combined reproduction script assembled from executed checks. Local rank-two perturbation certificate is not global optimality. User's LB15/LB16 reading feedback recorded without changing registry statuses.

## Explicit lower-bound Phase C (second batch), cross-check (round 333)

[proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02_AUDIT.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_02_AUDIT.md):
LB12 and LB14 (first inequality) checked, no gap; LB13 and the
Fourier-charge inequality read but not re-derived line by line. With
R034: for p = 3 no minimum lift of \(Q_3\) is supported in the canonical
space \(S\) (lifts in \(S\) need five products, four suffice).

## Phase C fifth batch

[Proof and finite certificates](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_05.md) and experiments/exterior-lb/phase_c5_*. Actual exhaustive elimination on 255 lines, 10795 planes, 97155 triples; exact higher multiplication ranks; all 97155 triple-product tests, 13 survivors, 43 degree-eight ideal survivors, then all 43 relative one-product cases excluded by complete enumeration. Three new solver variants UNKNOWN. Reproduction scripts have adjusted imports to match repository layout. No global exclusion, and prior exceptional LB17 cases remain open. Concurrent round 333 audit and failed searches preserved.

## Explicit lower-bound Phase C (third and fourth batches), cross-check (round 334)

[proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03_04_AUDIT.md](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03_04_AUDIT.md):
LB15 step 3 and LB18 re-derived, OK; LB18 computation and witness masks
reproduced; LB15 steps 1 and 2, LB16, LB17 read only. Provenance
correction: C_04's remark that LB15/LB16 had been checked by this session
was not accurate at the time. \(\sigma(Q_3)\le3\) remains undecided
(CaDiCaL and Glucose, 570 s, with a new normalization).

## Phase C sixth batch

[Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md) and experiments/exterior-lb/phase_c6_*: actual complete plane-annihilator computation (10795 planes), 3324 insufficient-dimensional cases and 7470 image-membership exclusions. Final plane excluded in the two possible symplectic cases by analytic projection proof; independent checks of its three slices all nonzero divided square after quotient. All 28 group slices and 255 known support vectors checked. Archived reproduction scripts cleaned from executed versions without changing mathematical computations. No general rank-six UNSAT certificate or unrestricted superlinear lower bound.

Concurrent round 334's provenance correction is accepted: earlier feedback supplied by the user was not evidence of a completed audit by the repository's Claude session. Its precise partial-audit scope and UNKNOWN solver results are preserved.

## Phase C seventh batch

[Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_07.md), C++ enumeration and Python cross-check in experiments/exterior-lb/phase_c7_*. All 9550572 normalized ordered bases considered after exact surjectivity pruning; 384 pass T0, zero pass T1. Independent multiplication membership checks on those 384 records. Verified five-cover certificate; four-cover searches only within known witness projection spaces. No global rank-six exclusion. Reproduce by compiling phase_c7_zero_pure.cpp, running in its directory, then phase_c7_check.py; phase_c7_cover.py accepts 4 or 5. Concurrent FPT audits retained.

## Phase C eighth batch

[Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md) and experiments/exterior-lb/phase_c8/: all 43435 planes per slice, exact seven-slice map compatibility, common decomposable factor plane and 1179576 second-factor classes. Final 36 coordinate-slice survivors independently fail the all-ones slice. Code transcribed with minor cleanup from executed scripts; reproduction commands in README, observed outputs in results.txt. Remaining rank-four and rank-six projected cases not excluded. Pending independent full audit.

## Phase C ninth batch

[Proof and scope](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md), phase_c9_pencils.py, phase_c9_constraints.py and phase_c9_results.txt. Pencil enumeration is a superset of congruence representatives; rank-two and one exceptional large-kernel pencil cases handled analytically. 160781 counted quadruples are representatives with repetitions, not distinct types. All rank assertions passed on rerun. 7914 contraction cases pass a necessary test only in subcase b=0. No complete pure-data classification or global rank-six exclusion. Round 336 preserved.

## Phase C tenth batch

[Proof](proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md) and experiments/exterior-lb/phase_c10/: all 7914 pairs checked, 30188 projected-space records, 12790 graph records and 1371136 projected graph tuples (combined rerun), 280 residual-cover survivors, 952 restored graph lifts and 7616 inconsistent full degree-one systems. The pure rank-four relation was multiplied back for every restored graph lift. Scripts consolidated from actual runs; no independent full audit of this batch or global exclusion. The 210 dim-D-two pairs, b≠0 and (6,6) remain undecided. Concurrent round 337 preserved.

## Owner feedback and R034 generalization batch 1

Owner reports reading LB19/LB20/LB22/LB23 and finding the proofs valid, endorses LB30 idea. This is recorded as owner feedback only. LB33 graph-lift explicitly attributed to R008 step 5. Q3 decision frozen. [New construction](proofs/R034_GENERALIZATION_01.md) verified by actual multiplication for p=3,5,7,11,13,17,19,23,31 and exact lift-rank computations. Second independent original solver witness was reported but its coefficients not found in repository; a distinct symmetry-derived witness is provided, with provenance labeled. No lower-bound improvement, no subquadratic claim. Pending independent audit.

## Second AI audit, 2026-11-30: R002, R003, R028

Audit session (same model family as the author; not independent human
review). R002 and R003: no gap found; theorem (T) verified exhaustively
over F2 for matrix size 4, so R002 needs no citation for d <= 9 and R003
none for s <= 4. R028: theorem, no gap found; Remark 2 of
proofs/ADDITIVITY_HIGH_RANK.md was false as written (counterexample
Q' = P) and is corrected by the extra hypothesis U' cap B = 0. Details:
audits/AUDIT_LOW_RANK_REPRESENTATIVE.md, audits/AUDIT_KERNEL_SUPPORT_RANK.md,
audits/AUDIT_ADDITIVITY_HIGH_RANK.md.

- [R034 wide-template tests and exact two-row identity](proofs/R034_GENERALIZATION_04.md): owner confirms LB35/LB37 and LB06 numeric cap; LB36 verified. Actual exact monomial-vs-four trace-zero computation and randomized multi-monomial trials with scope explicit. All 14 two-row witnesses multiplied back; general proof by translation. Solver UNKNOWN before witness discovery has no evidentiary role. Preserve concurrent R037 and prior records.

## R037 self-check (round 344, same session that wrote it; not an independent audit)

proofs/INVARIANT_LOWER_BOUND.md re-read step by step; no error found; factor 6 in step 1 confirmed; end-to-end numerical test at p = 5 over \(\mathbb F_{16}\) (experiments/a-strength/r355.py) passes. Exponent improved to \(1+\log_62\) by a probabilistic choice of the point set.

- Owner confirms LB39 and requests 2h=1, lambda*h=1 condition; recorded in [two-row note](proofs/R034_TWO_ROW_COMPATIBILITY_02.md). Corrected p7 harmonic misclassification. Executed check.py and local_pair.py, actual outputs archived; analytic local-model criterion is stronger than finite search. Concurrent equality identity preserved. [VP/VNP transfer check](proofs/VP_VNP_TRANSFER_NOTE.md) is a scoped review of paper and formal statement, not a full Lean proof audit. No unconditional claim that VP differs from VNP and no nonharmonic unrestricted decision.

- Second AI audit (2026-12-04, recurring audit session, checklist item 23): proofs/Q3_CASE_54.md section 2 states that three of the seven divided-power equations are inhomogeneous; four are (also c = 111). Count corrected by annotation; nothing depends on it. No gap found in GRAPH_STRENGTH_MOD_IDEAL.md (R031), R009_DEFINITION.md, Q3_STRENGTH_STATUS.md. See [audits/AUDIT_Q3_NOTES.md](audits/AUDIT_Q3_NOTES.md).

- Second AI audit (2026-12-04, recurring audit session, checklist item 24c-10): proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md (LB32, LB33). ERROR in the archived computation: the zero-pair test of phase_c10 looks at 3 of the 7 planes of D, so the counts 3465 / 3636 / 603 are 3411 / 3456 / 837, and 10 of the 22 dimension-three projected spaces (two whole orbits, 54 pairs) were never tested. Gap repaired: all 22 are excluded by a supplementary run of the LB33 tests; the conclusion (210 pairs remain in the b = 0 branch) is unchanged. The graph stage for the four-dimensional records is not reproduced. See [audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md](audits/AUDIT_EXPLICIT_LOWER_BOUNDS_PHASE_C_10.md).

- Second AI audit (2026-12-04, recurring audit session, checklist item 25b-4): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 15 to 27. ERROR in a data statement of section 17: the closed form of the two-product gadget covers five rows at p = 29, not "exactly four for every prime 19 <= p <= 199" (confirmed with r364.run); the conclusion that the six-row gadget is sporadic is unaffected. MINOR: r386.py (section 25) skips 66 / 114 four-monomial configurations at p = 7 / 11; all connected configurations were re-enumerated by the auditor and the bounds (3 rows for lambda = 2, 2 rows for lambda = 3) are unchanged. Hand arguments (sections 15, 26, 27): no gap found. See [audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md](audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md), audit pass 4.

- Second AI audit (2026-12-04, recurring audit session, checklist item 25b-5): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 28 to 32 (R045 to R049). No gap: all sixteen stored witnesses expand to Q_p with the stated numbers of products (independent verifier). ERROR in a description of section 29: the stored 48-product witness at p = 11 has the pair (0,10) in the J correction, not in the new one, and only two of its corrections are LB34's; no consequence. MINOR: the file pattern of section 32 names a p = 11 file that does not exist (the value is witnessed by witness_r391_lam2_p11_48.json); UNSAT lines exclude only corrections of the shape xi.E; no UNSAT line could be reproduced (no SAT solver). See [audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md](audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md), pass 5.

- Second AI audit (2026-12-04, recurring audit session, checklist item 25b-10): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 53 to 60 (R059). Small GAP in Step 1 of section 60, repaired: in partner class 3 (\([cb]=[da]\)) the case type\((c)=SA\), type\((d)=SB\) (equal profiles \(S^2AB\)) was not excluded by the text; it is impossible (a nontrivial translation would exchange \(a_s\) and \(b_s\)). MINOR: Lemma E proves only type\((c)=\)type\((d)\) in classes 2 to 4 (enough for the theorem; strong form proved in the revision); the "Reduction" of section 59 is not a proof for class 3 and is superseded by Step 1. Statement of R059 unchanged; all lemmas and counts confirmed exhaustively for p <= 17. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 26). Status unchanged: PENDING AUDIT.

- Second AI audit (2026-12-04, recurring audit session, checklist item 25b-11): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 62 to 66 (R060, R061, R062). ERROR in the intermediate statement "Groups \(U\), \(V\) (proved)" of section 63: for \(\Gamma_W=W\) the \(U\)-group does contribute (counterexample \(P=u_0\sum_{w}w+v_0w_1\): \(E_{gu_0}+E_{g^{-1}u_0}\) is a non-grounded \(yzw\) vector), and the classes \(\{t,u_0,w\}\) are not private for \(|\Gamma_W|\ge2\). GAP in the proof of R061(a) for \(\Gamma_W=W\) or \(\Delta_W=W\), repaired (only \(d(m_0)\) is covered there). R060, R061(b), R062 and the lemma of section 66 are not affected. Statements unchanged; all of them confirmed on all \(2^{4p-2}\) sums \(P\) for p = 5, 7. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 26, continued). Later sections (67 onward) and Theorem 9 of papers/upper_bounds_Qp.tex may reuse the false paragraph: not yet checked. Status unchanged: PENDING AUDIT.

- Second AI audit (2026-12-04, recurring audit session, checklist item 25b-14): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 74 to 80 (R065, R066). R065 and the lemmas of sections 74, 75, 77: no gap found. Small GAP in the proof of R066, repaired: section 79 assumes \(x,y\notin L\), but the statement allows the monomials \(sx\), \(sy\) in \(P\); the case of exactly one of them is supplied in the "Auditor revision (run 29)" of the proof file (bound 2 holds and is attained). Statement unchanged; confirmed on all \(2^{2p}\) sets \(L\) at p = 5, \(\lambda=2,3,4\). Auditor remark with proof: R065 extends to \(|\sigma|=p-1\). Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 29). Status unchanged: PENDING AUDIT.

- Second AI audit (2026-12-04, recurring audit session, checklist item 25b-15): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 81, 82. Equation of section 81 and Lemma of section 82: no gap found. ERROR in a data statement (table of section 80, r435 sentence of section 81): "mixed normal form: at most 1 row" is false for harmonic \(\lambda\) (\(p=7\), \(\lambda=2\), \(s=y_0\), \(x=z_0\), \(y=w_0\), \(\sigma=y_1\), \(L=\{z_5\}\): 2 rows); annotated inline. No theorem affected: R067 and R071 state the correct bound, and a complete enumeration at p = 5, 7 agrees with them. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 29, continued). Status unchanged: PENDING AUDIT.

- Second AI audit (2026-12-04, recurring audit session, checklist item 25b-16): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 83 to 98. R067 (section 98) for \(l\notin\{x,y\}\): no gap found; spans, units and rows of the proof confirmed in every configuration at p = 5, 7 (all \(\lambda\)) and p = 11 (\(\lambda=2,3\)). Gap repaired: the case \(l\in\{x,y\}\) (allowed by the normal form R064 and by the wording of the registry row) is not covered by section 98, and the unit clause is false there (second unit \([\sigma xy]\) always, also for \(\varepsilon=1\)); auditor remark with proof: units exactly \(K_0\), \([\sigma xy]\), at most one row for every \(\lambda\). Displayed product systems of sections 85 to 91 reproduced; searches not re-run. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 30). Status unchanged: PENDING AUDIT.

- Second AI audit (2026-12-04, recurring audit session, checklist item 25b-17): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 99 to 106 (R068 to R071). R069, R070: no gap found. R068: no gap for \(x\notin L_X\); the statement ("arbitrary \(L\)") is false for \(x\in L_X\) (counterexample \(L_X=\{x,x-e\}\): \(T^*=\{x\}\), but the constant chain is a solution); hypothesis annotated, later uses unaffected. R071: gap repaired: (i) the subcase \(l=x-e\), \(m\ne y-c\) is missing from the nine enumerated types (span written out, only \(K_0\)); (ii) \(x\) or \(y\) in \(L\) is not covered: for \(L=\{x,y\}\) there is a second unit \([\sigma xy]\) outside the four families (unit clause needs \(L\ne\{x,y\}\)), for exactly one of them only \(K_0\); the row bound (1 non-harmonic, 2 harmonic) holds for every 2-subset \(L\). Confirmed in every configuration at p = 5, 7 (\(\lambda=2,3\)) and on slices at p = 11. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 31). Status unchanged: PENDING AUDIT.

- Second AI audit (2026-12-05, recurring audit session, checklist item 25b-18): proofs/R034_GENERALIZATION_CLAUDE_01.md sections 107 to 116 (R072 to R076). R073, R074, R075, R076: no gap found (R074, R076 hold also for \(x\in L\)). R072: no gap for \(x\notin L_X\); the statement ("any \(L\)") is false for \(x\in L_X\) (\(L_X=\{x\}\): singleton \(x+e\); \(L_X=\{x,x-2e\}\): singleton \(x-e\)); it holds with \(L_X\setminus\{x\}\); annotated. Conjecture of section 109 (and OPEN_PROBLEMS.md, round 457: \(|\sigma|=1\), \(|L|\ge3\): at most one row for every \(\lambda\)): false as worded, since \(P+P'\) has \(L\triangle\{x,y\}\): \(\varepsilon=0\), \(L=\{x,y,g^{-2d}x\}\) gives two rows for harmonic \(\lambda\) (p = 7, \(\lambda=2\), \(s=y_0\), \(x=z_0\), \(y=w_0\), \(\sigma=y_1\), \(L=\{z_0,z_5,w_0\}\)); it needs \(x,y\notin L\). No theorem affected. Record: audits/AUDIT_R034_GENERALIZATION_CLAUDE_01.md (run 32); proof file section "Auditor revision (run 32)".

- Second AI audit (2026-12-05, recurring audit session, checklist item 26c-5b): proofs/LEMMA_K1_CLAUDE.md. R207, R208 (2) and the converse of round 853: no gap found (conditional on Lemma F where used). ERROR in R208 (1), first half: "with X != 0 no group can be deleted keeping B, C" is false when |supp u| = 1 (the quotation of R150 drops the alternative "A has a zero column"); counterexample: cells (1,a1,c1), (2,a2,c2), (3,a1,c2), M = E_11, E_22, E_12, A = [I_2 | 0]. Corrected: for X != 0, group p can be deleted keeping B, C iff supp u = {p}. The equivalence "K1 iff some codimension-one restriction has |supp u| <= 1" is unaffected. See audits/AUDIT_LEMMA_K1_CLAUDE.md and the Auditor revision in the proof file.

- Second AI audit (2026-12-05, recurring audit session, checklist items 26c-6a, 26c-6b): proofs/LEMMA_K_ACYCLIC_CLAUDE.md and proofs/LEMMA_K_GADGET_CLAUDE.md (research logs of items 18, 19). No gap found in the statements used (forest rank fact, consequences, round 927 to 929 observations). ERROR in the unregistered closing note of round 928 of LEMMA_K_GADGET_CLAUDE.md: "on acyclic supports Lemma K holds trivially for d <= 4 (nu >= d - 1 there)" is true for supports with two cells per group (confirmed exhaustively, also disconnected), false when one-cell groups are allowed (212 labeled acyclic tight supports with nu_ind = 2 at d = 4, e.g. W (+) W); Q = nu_ind there was verified by slice cover (36), R143 (32) or over F_2 only (144). Remark: the Hall-type condition of round 929 (F121) is automatic for two-cell supports, so r929_rankcert.py is vacuous; F121 stands. No registry row affected. See audits/AUDIT_LEMMA_K_GADGET_CLAUDE.md and the Auditor revision in the proof file.

- 2026-12-05, second AI audit (run 48), R223 / R220: no gap found; wording only: in proofs/SUBRANK_GAIN_CLAUDE.md and in the registry row of R223, "g is not bounded by spectral points" holds for the asymptotic subrank (the minimum spectral point) but not for all spectral points (g <= sr <= flattening ranks = gauge points). Q(A) = 3 of R138 re-decided without SAT. See audits/AUDIT_SUBRANK_GAIN_CLAUDE.md.

- 2026-12-05, second AI audit (run 51), F131 / proofs/ALGEBRAIC_CERTIFICATES_CLAUDE.md: gap in scope, repaired by restriction. The transfer "constant-degree refutations for all unsatisfiable phi put UNSAT in NP" is proved (Cramer) for Nullstellensatz certificates only; for Positivstellensatz refutations over R bounded degree does not give polynomial bit size, so their exclusion is not established (F126 still applies to any refutation family of polynomial size, bit size included). The round 981 datum is confirmed independently and extended by a grading argument to multiplier degree <= 5 over three primes. No registry row affected. See audits/AUDIT_ALGEBRAIC_CERTIFICATES_CLAUDE.md and the Auditor revision in the proof file.

- 2026-12-05, second AI audit (run 55), queue item 40 / proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md: one small gap, repaired. The reduction "(3 + eps) n follows from Q2'" (Section 7) used the substitution formula (*), which assumes conciseness at every step; a complete argument without conciseness is added (if the surviving b_l or c_l span too little, some restriction is zero, against Q2'). R236 (mu_2(4) >= 9) and all code lengths reproduced independently; N_2(6, 6) = 15 now proved by exhaustive search. No registry status affected. See audits/AUDIT_TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md and the Auditor revision in the proof file.

- 2026-12-06, second AI audit (run 56), R237 / R238 / proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md: ERROR in R237 (ii) as stated. The span criterion "generic dim(T(x)F^{n_c} + T(F^{n_a})c) >= 3 implies Q_F(T) >= 2" is false: T = e_1 (x) I_3 (format 1 x 3 x 3, or 2 x 3 x 3 with slices I_3, 0) has span dimension 3 and an invertible slice but a-flattening rank 1, so Q = 1; the clause "any T with an invertible slice and n_b >= 3" of the Corollary fails likewise. Corrected: add "a- and c-flattening ranks >= 2" (then p in T(x)F^{n_c}, q in T(F^{n_a})c_2 independent with v exist); proof in the "Auditor revision" of the proof file. R238: statement unaffected, its proof quoted R237 in the false form; gap repaired (conciseness with n_a, n_c >= 2 gives the extra hypothesis). Field-extension corollary and threshold-3 lemma: no gap found. Statuses unchanged. See audits/AUDIT_SUBRANK_Q_THRESHOLD2_CLAUDE.md.

- 2026-12-06, second AI audit (run 58), R241 to R246 / proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md (whole file, rounds 1094 to 1100): one ERROR in a remark and one GAP, repaired. ERROR: "the projection route is saturated at N^(3/2) gates" (Sections 3, 7; R241 row) does not follow from Lemma 2 and is refuted by R245 (a projection bound of order N^(5/2)); annotated, Lemma 2 itself is correct. GAP: R243 under the regular promise relied on computed cases m = 2, 3; a proof for all m >= 3 is added (every vertex of the Lemma 3 graph has non-neighbours in at most 3 classes, so omega(H) <= max(7, omega(G) + 2)). R245 (Lemma A, Lemma B, Theorem, Corollary) and R246 re-derived: second AI audit: no gap found; Lemma A confirmed by exact computation in 81 cases. Not checked: the Kane-Williams and Forster statements as quoted, novelty. Note: the R245 bound exceeds the number of input bits only from N about 2^79. Details: audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md.

- 2026-12-06, second AI audit (run 59), R248 to R251 / proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Sections 12 to 17 (rounds 1102 to 1107): R248 (N^(7/2)/polylog wires) and R249 (average case): second AI audit: no gap found; Lemma A'' confirmed by exact computation in 56 cases. R250: GAP, repaired: the count lets middle gates read inputs, which gives the constant term t(k^2+k+1) + k^2 + 2; the displayed (k+1)(t+k+2) + 2 is valid only when middle gates read bottom gates only; the Clique statement s (t + log N) = Omega(N^(5/2)/polylog) is false at s = 0 in the general model and is proved in the layered model by a supplementary lemma (s >= sqrt(L)/(12(k+1)), k >= 10). The total-size bound N^(5/4)/polylog is unaffected. R251: ERROR as stated: the proof gives three branches (s large, s W' large, or W' >= T sqrt(L)/(c k^4)); the stated dichotomy fails for s = 0 with input-to-middle wires; corrected (Clique: s W' = Omega(N^3/polylog) unless s or W' is Omega(N^(5/2)/polylog)). Statuses unchanged. Details: audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md, Pass 2.

- 2026-12-06, second AI audit (run 59), R252 / proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md (round 1108): ERROR in the sentence "thrdeg(K-Clique on N vertices) >= min(K - 1, N/2)": for K = N the function is the AND of all edges (threshold degree 1). Corrected to min(K - 1, N - K + 1) (walk gadget plus 2K - N - 2 universal vertices; proof in the file, exhaustive check for N <= 9). The lower bound Omega(N) therefore needs K and N - K both Omega(N). Gadget, upper bounds: no gap found. Details: audits/AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md.

- 2026-12-06, second AI audit (run 60), R241 Lemma 2 (CNF half), proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md Sections 2, 3 (rounds 1109, 1110) and F140: ERROR. "A projection of g into K-Clique_N has a CNF with at most C(N,K) <= 2^N clauses" is false: the minimum CNF of K-Clique_N has one clause per maximal K-clique-free graph (7 > C(4,3) for N = 4, K = 3; 211 > 2^6 for N = 6; at least 2^(N^2/8)). The auditor's run 58 pass had wrongly accepted it. R241 to R251 use only the DNF half and are not affected. Affected: the composition ceiling of round 1109 (repaired by a DNF-only lemma: thrdeg(g o parity_L) <= 2N for any such projection) and the closing argument of item 47 / F140 (the stated obstruction "threshold degree above the logarithm of the DNF and CNF sizes" is not the right one; correct requirement: threshold degree N^(1+delta) on <= C(N,2) variables with min(DNF, CNF) <= 2^N; OPEN). Also: papers/clique_threshold_depth2.tex Lemma 'DNF/CNF ceiling' states the false half (comment added). LP data of round 1109 reproduced; new: thrdeg(4-Clique_6) = thrdeg(5-Clique_6) = 3. Details: audits/AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md (Pass 2), audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md (correction).

- 2026-12-06, second AI audit (run 60), proofs/SAT_CIRCUIT_LINEAR_CLAUDE.md (rounds 1111 to 1113, F141): lemma and data: second AI audit: no gap found. ERROR in a quoted statement: "L041: 5k + 1 gates at length 4k + 2" gives 6 at n = 6, above the file's exact minimum 5; the range or exact statement of L041 must be quoted (pequalnp not read by the auditor). New datum: the minimum circuit size of SAT_10 is 10 or 11 (9 essential bits and two NOT gates by Markov's theorem; explicit circuit with 11 gates), so the unfinished size-9 search has answer "no". Section 3 (b) / F141 is a heuristic account, not a proof. Details: audits/AUDIT_SAT_CIRCUIT_LINEAR_CLAUDE.md.

- 2026-12-06, second AI audit (run 61), proofs/CLIQUE_FORMULA_CLAUDE.md (rounds 1114 to 1116): R253, R254: second AI audit: no gap found (conditional on the cited shrinkage theorem). ERROR in the remark "Nechiporuk does not apply to address functions": for the partition into L transversals (one variable per parity block) each block has 2^T subfunctions, so L_B2(A_{k1,k2,L}) = Omega(T L) and R254 holds without logarithmic factors (Omega(N^3/log N) for Clique over B2). F142: two ERRORs in the argument, second AI audit: gap repaired, conclusion unchanged: (i) minimum DNF size is not multiplicative for AND on disjoint variables (4-variable f with dnf 5 and dnf(f AND f') <= 24; certificate audits/scripts/audit_r1116_dnf_product_cert.py), repaired with fractional covers at an additive cost k log2(N^2); (ii) "Pr[g|rho non-constant] <= p I(g)" is false (OR of 3 variables, p = 1/2: 13/32 > 12/32), replaced by a switching-lemma bound. proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md (R255, Lemmas S, T): no gap found. Details: audits/AUDIT_CLIQUE_FORMULA_CLAUDE.md, audits/AUDIT_CLIQUE_NEGATION_LIMITED_CLAUDE.md.

- 2026-12-06, second AI audit (run 62), proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md Sections 6 to 11 (rounds 1121 to 1126): R256, R257, R258 (a), R259, R260 with Lemmas D, D', E, E', D0, F, G: second AI audit: no gap found (conditional on the cited bounds, which the auditor could not read). GAP in Lemma H / F146: Lemma G transfers lower bounds only from g to OR_N o g; the text uses it as an equivalence. Repaired in restricted form (Lemma H' in the proof file): at Fischer's exact count ceil(log2(n+1)) the halving bound is at most poly(L(g)) and the two targets are equivalent; below that count the equivalence is not proved. R258 (b) is withdrawn by its own proof (now marked). Statuses unchanged. See audits/AUDIT_CLIQUE_NEGATION_LIMITED_CLAUDE.md, Pass 2.

- 2026-12-06, second AI audit (run 63), proofs/CLIQUE_SLICE_KW_CLAUDE.md (rounds 1131 to 1133): ERROR in the construction of Lemma EMB (R261): balancing by copies of (z_i OR NOT z_i) does not equalize the occurrences, so the image graphs do not have constant weight (15 and 17 edges on Psi = (z_0)(z_0 OR w_0)); 's' = s + N' unjustified. Repaired (copy variables; k = s + 2N + 1, m <= 1 + 3s + 4N), verified by brute force on 400 random instances. GAP in the range paragraph (degree Omega(m) false in general, e <= t not strict), repaired: C(k,2) + N(k-4) <= e < t(m, k-1). R261: second AI audit: gap repaired. Lemma SK: second AI audit: no gap found (one missing case written out). Details: audits/AUDIT_CLIQUE_SLICE_KW_CLAUDE.md; script audits/scripts/audit_r1128_r1134_slices_emb.py.

- 2026-12-06, second AI audit (run 64), proofs/STATE_REGIONS_CLAUDE.md (rounds 1139 to 1141): Lemma SR: second AI audit: no gap found (cuts strengthened: monotone circuits of size s + T on one copy of the skeleton). ERROR in the first sentence of Lemma CH ("some step must have eps_i < 1/(2K); if all eps_i >= 1/(2K) nothing is forced"): with K = 64, M = 4K, all eps_i = 0.6/K, eta = 0 the criterion (2) is violated. Corrected: forcing needs mean eps_i < 1/K; Lemma PREC to be read accordingly; Lemma BB constant corrected (zero errors give K >= M + 1). Asymptotic conclusions unchanged. proofs/AVG_NEGATION_CLAUDE.md Sections 3 to 7: no gap found. Details: audits/AUDIT_STATE_REGIONS_CLAUDE.md, audits/AUDIT_AVG_NEGATION_CLAUDE.md.

- 2026-12-06, second AI audit (run 65), proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 1 to 6 (rounds 1145 to 1147): Lemmas BAT, CS2, OBS: second AI audit: no gap found. ERROR in Section 6: "Lemma OBS is not violated" is false for the Tseitin-Karp pairs K(B, even) / K(B, odd): both graphs have 2N(4N - 10) edges (one slice) and their isomorphism classes are separated in polynomial time (decoder run on 60/60 random relabellings), so by the slice argument (auditor Lemma SL in the proof file: negated inputs replaced by thresholds) a polynomial-size monotone circuit has advantage 1; C1147 has a negative answer and the dual witness is void. New necessary filter (g2): a milestone-B witness must spread its edge counts over about n / polylog weights unless it proves a general circuit lower bound. proofs/STATE_REGIONS_CLAUDE.md Sections 6, 7 (rounds 1142, 1143): Lemma MC1: second AI audit: OPEN GAP (mean triangle shift is (k-2)(1-p)^2 and sd(T) carries sqrt(1-p); the cap Theta(log log n) is shown only for k = O(log m), the triangle constraint is void for k >= (ln m)^3; minimiser k ~ 5 ln m); Lemma MC2: no gap found; F150 and the OPEN_PROBLEMS sentence "Random G(m, p) backgrounds cannot work" overstate. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, audits/AUDIT_STATE_REGIONS_CLAUDE.md (pass 2), script audits/scripts/audit_r1142_r1147_chains_filters.py.

- 2026-12-06, second AI audit (run 67), proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 13 to 19 (rounds 1154 to 1160): R263 (Lemma SLB), Lemma PAD, R264 (Theorem SNC), R265 (Theorem CF), Lemmas DSL, SL-DEG: second AI audit: no gap found (MINOR: in R263 the width satisfies r < b <= 3r, not b <= 2r + 1, when N = 2^k - 1). Lemma RL: second AI audit: gap repaired (the proof's instance f = up(u) with "G = 1 above slice w + 1" is inadmissible for bands with t >= w + 2, where a gluing exists; repaired with f = up(u) OR strict-up(v)). Lemma CNT: second AI audit: gap repaired (the inequality max c < min c needs two separate functions; conclusion and F155 unchanged). Lemma DEG: ERROR in scope: false for merely monotone slice simulators (f = Th_k: all simulators constant), true for sandwich simulators; F156 holds for the latter. Theorem MSC: ERROR as stated for a general poset (counterexample n = 2, sigma = identity into a linear extension); true for the order generated by comparable points, which covers the chain case used for R264 (a). Remark of Section 13: a 2^(O(b)) poly middle-strip simulator would push the barrier to deficits g >= log2 log2 n + omega(1), not log2 log2 log2 n. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass run 67), 'Auditor revision (run 67)' in the proof file, script audits/scripts/audit_r1154_r1160_strips.py.

- 2026-12-06, second AI audit (run 68), proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 20 to 26 (rounds 1161 to 1167): Lemma BR, R266, Lemmas WB, IMP, FI, UNB, SP, GR-dense: second AI audit: no gap found. Lemma CW1 (c): ERROR in the range (log_{1/p1} must be log_{1/p0}; counterexample [p0, p1] = [0.1, 0.9]); corrected, and the unwritten second-moment step replaced by auditor Lemma EXT (Pr[f(X + e) = 0] = m^(-omega(1))): second AI audit: gap repaired. Lemma TR: ERROR in "every maxterm of CLIQUE_k is complete (k-1)-partite" (C5 joined with K_{k-3}); true for multipartite hosts; F158 restated (Lemma TR': K_k-freeness forbids independence on the pairs of any k-set for every host law; independence on K_k-free probes for non-multipartite hosts not settled). Claim GR: incident bound false by a constant and coverage overstated (matchings are not covered); second AI audit: gap repaired in the independent-label model (auditor Lemma GR-ind: E[e(S)/(1 + cut(S))] <= C(alpha) for every graph); exact-size model: second AI audit: OPEN GAP. R267 (Theorem SPR-CW) Consequence (d): the additive term Pr[f(X + e) = 0] must be O(1/n), only o(1) was claimed: second AI audit: gap repaired (Lemma EXT). R267 still rests on the unaudited ChatGPT round-24 theorem. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass run 68), 'Auditor revision (run 68)' in the proof file, script audits/scripts/audit_r1161_r1167_clique_witness.py.

- 2026-12-06, second AI audit (run 69), proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 27 to 34 (rounds 1168 to 1175): Lemmas ID, NP, CD (F159), ALPHA, COMP, KC, SUB, CL, Theorem MS (R269): second AI audit: no gap found (KC now proved: C_r <= C_(q-1) < (1 + alpha)/alpha; COMP: normalisation misprint). Theorem CC (R268): second AI audit: gap repaired (step (ii) concentration is void for clique sizes growing with k and the error term L exp(-Omega(m p0^2)) is unproved; 'max term <= 2 avg' false; replaced by auditor Lemma UE and Theorem CC'; union bound over clique sizes instead of thresholds gives O(log log n / n) for any L, whereas the stated O(log L / n) with L = n^c is above the B-scale). ERROR: Conjecture PC (C1174) false as stated: P = C5 join K_(k-3) has clique number k - 1 and infinite C_P; read chromatic number <= k - 1. ERROR (interpretation only): Section 34 'constant-depth polynomial-size circuits over saturating primitives are at the B-scale': the bound is O(log n / n) for polynomial fan-in. Lemma MED: only availability extends to medium probes, not the O(1/n) bound. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 69), 'Auditor revision (run 69)' in the proof file.

- 2026-12-06, second AI audit (run 70), proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 35 to 41 (rounds 1176 to 1182): Lemma RC, F161, Lemma BR (R270), Lemma UBP (R271): second AI audit: no gap found. ERROR in the consequences drawn from R270 (Section 40 Consequence (2), F164 cap, registry row, OPEN_PROBLEMS note): the count test of P_N has 2N + 2k - 4 vertices, size n^(N + k - 2), not n^(O(N)); for k -> infinity it is superpolynomial and larger than CLIQUE_k, so no cap n^(O(log log log n)) on (*) follows. 'Corrected target (*)_s' (Section 41): second AI audit: OPEN GAP (unproved size claim; alpha/x >= k - 2 not constant; motivation void): keep (*) with C = polyloglog(n). ERROR in Lemma GATE's parenthesis 'C_P < 3 by Lemma KC'. New auditor Lemma LD: C_P <= h q^2/((1 - alpha)^2 (q - 1)(q + 2 - D)), D = max over edges of d(a) + d(b), so C_P <= 4 (1 + alpha)/(1 - alpha) for D <= q/2 + 2 (corrected Conjecture PC holds for low-degree patterns). MINOR: Lemmas LR, SC, HYB, F163. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 70); 'Auditor revision (run 70)' in the proof file.
- 2026-12-06, second AI audit (run 70, addendum), proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 42 (round 1183, R272): Lemma SPARSE: second AI audit: gap repaired (the denominator 1 - alpha_d^2 - 1/(q - d) is not positive in general, e.g. alpha = 1/2, q = 2, d = 1 or alpha = 9/10, q = 8, d = 4, and then the stated inequality is false; auditor Lemma SPARSE': C_P <= 4/(1 - 1/(q - d)) <= 8 for all alpha in (0, 1), d <= q/2, q - d >= 2). Part (a): the formula is at fixed p (witness average O(C_P/(Delta h n))), alpha^2 misplaced. Part (b) agrees with the run-70 finding on R270. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.
- 2026-12-06, second AI audit (run 71), proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 43 to 48 (rounds 1184 to 1189). Lemma SF (R273): second AI audit: OPEN GAP in the host-domination consequence (the weights are not direction-independent once an endpoint label in V(K) moves; at frozen L the conditional constant is void); auditor Lemma SF' proves it with constant 2(1 + alpha)/alpha when no petal has a pair inside V(K); with such pairs per-direction domination is false (double star). Lemma JH (R274) (b): ERROR in the constant e^(-Delta) (counterexample D = x_1 OR (x_1 AND x_j)), repaired with kappa = min prod (1 - Pr[B_s | A_t^j]) >= 1 - Delta. Lemma GRAM (R276) (b): mu must be supported on parts adjacent to a (counterexample given); SPW unaffected. Lemma LCT (R275): host bound O(1/(q Delta m^2)) too small by q (Russo), simulated host influences underestimated; F165 stands. Lemma DOM (R277), Lemma UNI (R278): second AI audit: no gap found. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.

- 2026-12-06, audit run 72 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 49 to 56, rounds 1190 to 1197). R280 (Lemma SP2, single probes on SPW): second AI audit: gap repaired. The proof bounds the point mass of Bin(h1, p) + Bin(h2, rho p) by the maximal point mass of one summand and then uses the Beta integral, which holds for a fixed point only (the integral of the supremum is of order h^(-1/2)). Auditor Lemma PM: int_0^1 Pr[S = k] dp <= min(1/k, 1/(rho (h - k))) <= (1 + rho)/(rho h); SP2 holds with constant 4 in place of 2 (constant 1 on an exact grid of 13176 cases, unproved). R279, R281 (SPW-specific steps), R283, R284: second AI audit: no gap found (MINOR annotations); R282 read only. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.

- 2026-12-06, audit run 73 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 57 to 63, rounds 1198 to 1204). R286 (Lemma ADD): second AI audit: ERROR. False as stated: for D = [deg_W(u) >= t] OR [deg_W(v) >= t] OR x_uv (one level; q = 4, w_a = 0.3, rho = 0.1, p in [0.55, 0.65], |W| = 400, t = 60) the discrepancy is >= (1 - 1e-9)/n while C * (host pivotal rate) + Err <= 1.3e-5/n with C = 272; the planted/host comparison of pivotal creations is the label transfer under a decreasing conditioning (F166), and the Russo identity for the non-monotone pivotal count is false. R285 (Lemma REC): second AI audit: OPEN GAP. The recursion step (omega 'absorbed') is false (D = OR of all pairs in V0: Delta = Pi = 0, group constant about 1.5^|V0|); the final bound is unproved, not refuted. F166, F167, C1201 and the quoted VTW circulants: second AI audit: no gap found. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 73), 'Auditor revision (run 73)' in the proof file, audits/scripts/audit_r1198_r1204_spw.py.

- 2026-12-06, audit run 75 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 71 to 78, rounds 1212 to 1219). R291 (Lemma SFV), part (b): second AI audit: ERROR. The position-level bound rho_pet(H) is false: with balanced labels the factor F_i of the other petals depends on the labels of Z_i by a constant factor when the petals cover a constant fraction of the vertices (triangle core, petal z on (c0, c1), every other vertex a single-edge petal on c2, three small families concentrating the core labelling; limiting ratio 1.5101 against rho_pet = 1.2535 at p = 109, also violated at p = 89, 97). Repaired by auditor Lemma SFV' (factor (1 - q)^(-|Z_i|), coupling of balanced completions); (d) holds only in the corrected form; group-level violation not decided. R290 (Lemma LW), part (b): second AI audit: gap repaired (same factorisation step false, factor 1/(1 - p) for every m in an explicit example; corrected bound has the extra factor e^(2 |V_j| lambda_*)). R288 (VGRP), R289 (JHV), R290 (a): second AI audit: no gap found. Theorem CT63 uses an unverified transfer of R268 / R269 to VTW. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 75), 'Auditor revision (run 75)' in the proof file, audits/scripts/audit_r1215_r1219_vtw_groups.py.

- 2026-12-06, audit run 75, addendum (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 71, 72, 79). Auditor Proposition TT (twin transfer): on a VTW blow-up with blob size B >= C log m the monotone polynomial-size function f(X) = OR over u' of (x_(u'v) AND [codeg(u, u') >= theta]) (u, v fixed; the threshold certifies twins of u for p in a window) has E f(X + e) - E f(X) >= ((a' - a)/Delta) B / C(m, 2) (1 - o(1)): when (u, v) is of planted type each of the B pairs (u', v), u' a twin of u, completes it, and no host pair does. So host domination (*) and the B-target with C = polyloglog FAIL on VTW unless B = O(polyloglog); with hosts of size polylog(m) (hypothesis (H1) of Theorem CT63) the conclusion of CT63 is false, hence CT63 is vacuous there, and the bearing of Section 71 ('inferable pair types do not help monotone local tests') is false: second AI audit: ERROR. Simulation on C_17({1,2,3,4,5,8}): C(m,2) * disc >= 3.4, about 4, about 29 at B = 30, 60, 120 (tests of Sections 62, 71: <= 0.72). R292 (Lemma DEC) part (c): second AI audit: OPEN GAP (VGRP is not pointwise in the labelling; the restriction to {delta >= delta0} is a label event); (a), (b) no gap found. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 75, addendum), items 7 and 8 of the addendum in the proof file, audits/scripts/audit_vtw_twin_transfer.py.

- 2026-12-06, audit run 76 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 80 to 85, rounds 1221 to 1226). (1) Sections 84 and 85 (R295, C1225, R296): second AI audit: ERROR of scale. They take n = number of vertices, while milestone B (log2 n - o(log log n) NOT gates) and the B-target (polyloglog(n)/n) are stated in n = C(m, 2) = number of variables; the correct per-slice target is (log n)^(o(1))/C(n, 2). Auditor Lemma EW: for any two laws, sum over theta of the advantage of [e(x) >= theta] equals E e(Y) - E e(X), so some edge-count threshold has advantage >= (E e(Y) - E e(X))/N. For the planted K_k this is C(k,2)(1 - E p)/N: C1225 is false at the milestone-B scale by a factor log^2 n (exact: N * advantage = 1468 at n = 400, k = 26 under the mixture), as written it only concerns (1/2) log2 N negations, and the 'polynomial slack' of R296 disappears (needs C_n < 1). Lemma SLC itself, Proposition EC and the HYB identity: no gap found. (2) R293 (Lemma SPG): (a), (b), (c) no gap found; the consequence with R288 is an OPEN GAP (the collapsed grouping depends on the labels and on p). (3) R294 (Lemma BT): no gap found; the bearing 'single-pair blow-up witnesses excluded' is overstated (Turan host meets the BT requirement with B = 1). Computations r1222 to r1226 not rerun. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 76); proofs/MILESTONE_B_FILTERS_CLAUDE.md, 'Auditor revision (run 76)'; script audits/scripts/audit_r1225_r1226_slice_scale.py.

- 2026-12-06, audit run 77 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 86 to 94, rounds 1227 to 1234). R297 (DPC), R298 (MM), R299 (NOC) parts (a) to (c), R300 (RDOM): second AI audit: no gap found. Application of RDOM in Section 93: second AI audit: gap repaired (by the author's marginal form of (SPR) in Section 94, confirmed: the joint form with Z independent of K is false for edge thresholds, and the count-matched coupling is not G(n, .)). R299 bearing overstated: the remainder R_3 is of the same order as the second-order term (triangle count: ratio (1 - p)/(3p)); the expansion must be ordered by vertices. Marginal (SPR) with delta = tau Delta / N: exact degree-tail means give N * advantage >= 0.045 k^3 up to n = 10^5; absorbed only once k^3 sqrt(log n)/sqrt(n) << tau Delta. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 77) and the 'Auditor revision (run 77)' section of the proof file.

- 2026-12-06, audit run 78 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 96 to 102, rounds 1236 to 1242). R302 (SMON), R303 (VB, part (a) as corrected in round 1238), R304 (SXC), R305 (RCH): second AI audit: no gap found (exhaustive enumeration on 5 vertices, 15 monotone functions). R306 (STAR): (a), (b) and the bound N |defect| <= kappa^3 (1 - p')^2 sup_[p', q1] phi' / (4 q (1 - q)): second AI audit: no gap found; the clause 'at most kappa^3/(4 q (1 - q) Delta) times the RCH allowance Delta I(g)' is an ERROR as stated (sup over [p', q1] replaced by the value at p; counterexample AND of the whole star, n = 1000: factor 5e6, magnitudes 1e-245, harmless against the full allowance tau (1 + Delta I)); it holds when phi' varies by a bounded factor on [p', q1] (degree thresholds). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, run 78; proof file, 'Auditor revision (run 78)'.

- 2026-12-06, audit run 79 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 103 to 107, rounds 1243 to 1247). R308 (FD2), R309 (PL1, conditional on LV1): second AI audit: no gap found. R307 (D2S): conditional as stated; its stated conclusion already follows from PL1 + LV1 without C1243'' (log(eM/phi') <= 1 + log M + log^+(1/phi')). ERROR in the explanation of F177: for thresholds Cauchy-Schwarz over pairs is tight; the factor sqrt(M) is lost in sum_i ghat(i)^2 <= W_1^2, and with the true level-1 weight the Talagrand route gives the C1243'' form for equal-influence functions (degree thresholds). LV1 needs C_0 >= 1 (slices). Three MINOR points annotated. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 79); Auditor revision, run 79, in the proof file; script audits/scripts/audit_r1243_r1247_second_derivative.py.

- 2026-12-07, audit run 81 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 115 to 121, rounds 1255 to 1261). R316 (DNFH), R317 (CNFH), R318 (ADH), R319 (ANC), R320 (SQR): second AI audit: no gap found. R321 (ULR) part (b): second AI audit: gap repaired: the middle inequality is false (n = 3, g = 'has an edge', v_0 = 3: ratio 2) and the pointwise bound 2^|K| is false from |K| = 28; auditor Lemma ULR' gives |sum_{v >= v_0} L_v| <= min((6 max(1, kappa))^(v_0), e^(4 kappa)) Pr[B']^(1/2), so the stated display holds when (6 max(1, kappa))^(v_0) <= e^(3 kappa/2), and (*) is replaced by (*') with the factor (6 max(1, kappa))^(-2 v_0). F181: counterexample to C1257 confirmed; ERROR in its side claim: the minimal repairs are {w} + non-neighbours of w in U0, expected weight about 4.8e-11 (p' = 0.5, n = 1e6), not n a^(m+1) = 1.39e-130 (also quoted in FAILED_APPROACHES.md). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 81; revision at the end of the proof file.

- 2026-12-07, audit run 82 (audit run 82, second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 123 to 128, rounds 1263 to 1268). R323 (KFD), R324 (LOC), R326 (KFD'), R327 (LIN): second AI audit: no gap found (LOC: the (*') threshold is n^(-4 - o(1)), so v_0 > (4 + o(1)) / eps, not (2 + o(1)) / eps). R325 (CT68): conditional; assembly: no gap found. R328 (LINB), R329 (PDB): displayed bounds: no gap found; deduction of (H2): second AI audit: gap repaired: at mu just above 8 kappa^2 the tail Pr[|K| >= sqrt(mu/2)] is exp(-0.386 kappa) = n^(-0.386 C) for kappa = C ln n, not exp(-Omega(log^2 n)), above the (*') threshold for C < 10.3; since the first bound holds whenever A = a C(s,2) mu <= 1, splitting at mu* = n^(1/8) gives (*') for v_0 >= 5 (v_1 >= 5 for PDB) and kappa = n^(o(1)). C1265: false as stated, and one sentence of F182 wrong: Section 123 defines B' with all sets V(F_t(W)) inside K instead of the minimal repairs of Section 121; for D = x_{e0} AND TRI, on {both endpoints of e0 in K, e0 absent} the larger event holds, so its probability and the C1265 expectation are >= (1 - p') a^2 (1 - o(1)) for every v_0 (the minimal-repair event has probability exp(-Omega(n^2)) for v_0 >= 3). All proved bounds remain valid (they bound the larger event); a successor of C1265 must keep minimality. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 82), run 82 revision in the proof file, audits/scripts/audit_r1263_r1268_dnf_union.py.
- 2026-12-07, audit run 83 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 131 to 136, rounds 1271 to 1276). R331 (HVY) / R332 (b): second AI audit: gap repaired: the single-pair repairs of R332 kind (i) use the full residual R_h, while R331 step (2) and R333 treat the light residual only (example D = (h1 or h2) and (g1 or g2), d = 1: proof bound 0, true probability positive); repaired by auditor Lemma ENC (encoding W -> W + G, G a union of minimal missing sets, at most N(k, q) preimages): Pr[B'_{v_0}(D)] <= C(q, v_0, p') a^(v_0) for every monotone DNF with terms of at most q pairs, any size and pair-degrees; Corollary ENC' (polynomial size, support n^(o(1))): Pr[B'_{v_0}] <= L(e s a)^(2c+5) + n^(o(1)) a^(v_0), which with R334 would give C1276; this corollary goes beyond a repair and needs an independent reader. R336 (PDB''): second AI audit: gap repaired: needs v_0 >= 8 (not 6) and the tail event |K| >= n^(eps/3) (not n^(1/8)). Section 132 calibration: ERROR (eta_h >= 1 - p' for triangle pairs of F182's DNF, not exponentially small). R333 (with BK), R334: second AI audit: no gap found. R335: sketch, no gap found in the checked parts, two constants corrected. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 83), run 83 revision in the proof file, audits/scripts/audit_r1271_r1276_heavy_pairs.py.
- 2026-12-07, audit run 84 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 139 to 144, rounds 1279 to 1284). R337 (Lemma SLS), R338 (Lemma ENC-m), R340 (Lemma RMI): second AI audit: no gap found (independent tests: 400 random circuits; exhaustive repair counts on 5 vertices). R341 (CT68'): no gap found, conditional; its hypothesis (H2') is false at kappa = Theta(log n). R339 (Lemma FM): implication no gap found; remark (a) 'the edge-count threshold satisfies (**) asymptotically' is an ERROR: it compares a left side averaged over the density mixture with a right side at the central density; with one convention on both sides the ratio is >= 2c(2 kappa)^(v_0)/(v_0! tau Delta), so the threshold of F187 already violates (**) / (H2') at kappa = Theta(log n) (same for Section 143, Consequence (a), second half). Section 144, heuristic mechanism for C1282 (unregistered): ERROR: the Moebius transform of f(U) = [x in U, U - x meets S] is (-1)^(|S'|+1) on every star x + S', not supported on sets of size <= 2; the lemma 'mu_f(U) = 0 for |U| > 1 + sum r_x' is false (mu_f({x,y,z}) = -1); the signed tail of one critical vertex of deficit 1 is (-1)^(v_0) C(|S|-1, v_0-2). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 84), run 84 revision in the proof file, audits/scripts/audit_r1279_r1284_slices_repairs.py.
- 2026-12-07, audit run 85 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 145 to 151, rounds 1285 to 1291). R342 (Lemma CSV), R343 (Lemma GEO), R344 (Lemma GEO-Phi), R345 (Lemma COMP), R346 (Lemma LAT): second AI audit: no gap found (all five tested as exact polynomial identities on small ground sets). ERROR in data: in the table of Section 146 the v_0 = 7 values at n = 1e5 and n = 1e6 (6.357e-10, 8.266e-11) are floating-point noise of the lgamma evaluation; exact rational values 5.946e-10 and 4.376e-12; the value 3.74e-7 quoted in the row of R343 is confirmed. Auditor identity: for arbitrary weights sum_r w_r A(m, r, s) = sum_{j=s}^{m} C(m, j) (Delta^(j-1) w)(1); consequently (i) there is no separate non-geometric correction of order kappa^2 / n in C1284 (refined): only differences of order >= v_0 - 2 of the degree law enter; (ii) the applications of R344 to R346 and C1287 / C1288 need small higher differences of the threshold law; consecutive ratios 1 + o(1), which is what C1288 and the cited local limit theorems give, yield first-order cancellation only (weights 1 + eps (-1)^r: signed tail 2752 eps against absolute 2756 for m = 10, s = 6). MINOR: single coset sums in R346 (a) can vanish; R345 is not applicable as stated to the linked thresholds of Section 151 (direct identity supplied). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 85), run 85 revision in the proof file, audits/scripts/audit_r1285_r1291_signed_tail.py.
- 2026-12-07, audit run 86 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 152 to 159, rounds 1292 to 1299). R347 (Lemma ACT) parts (a), (b), R348 (Lemma ONE), R349 (Lemma DIFF), R350 (Lemma SPLIT), R351 (Lemma LOCPAT), R352 (Lemma REM): second AI audit: no gap found. ERROR in R347 (c): the bound Pr[|A| >= j] <= C(k, j) (rho kappa / n)^j is not an inequality (exact, n = 100, kappa = 6, d = 50: two degree gates at distinct vertices are both active with probability 1.44 times the square of the single-gate probability; two levels at the same vertex: 52 times; the table of Section 152 itself exceeds the bound at k = 5). Second AI audit: gap repaired for degree-threshold gates at pairwise distinct vertices (auditor Lemma ACT': Pr[j given gates all active] <= (2 kappa (kappa + j) m* / n)^j with m* = max_k Pr[Bin(n - j, p') = k]); second AI audit: OPEN GAP for general vertex-local gates (a joint anti-concentration statement is needed). MINOR: misprint in the generating function of Lemma ONE; wording of the corner term in Section 154; d_g = r(W) only for the edge count in Section 155. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 86), run 86 revision in the proof file, audits/scripts/audit_r1292_r1299_active_split.py.
- 2026-12-07, audit run 87 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 160 to 164, rounds 1300 to 1304). R353 (Lemma DISJ), R354 (Lemma DIFF-Phi, Lemma SUB), R355 (Proposition EDGE), R357 (Proposition DEG-EDGE), F190: second AI audit: no gap found. R356 (Lemma BIN-DIFF): second AI audit: gap repaired; the statement is unchanged, four proof steps corrected: |H'| <= C (1 + |z|) / sigma on the window is false for j > sigma (1 + |z|) (correct: C (1 + |z| + sqrt(j)) / sigma, same conclusion); the polygamma bound is not uniform in m (harmless extra term); Cauchy radius constant; step (iv) holds by |H'| = O(1), not by log-concavity. Exact test of BIN-DIFF for every j <= sigma^2 / 4, |z| <= sigma / 4, p' = 1/2, 1/3, 1/10, 9/10, M <= 1600: effective constant below 0.64. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 87), run 87 revision in the proof file, audits/scripts/audit_r1300_r1304_count_thresholds.py.
- 2026-12-07, audit run 88 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 165 to 169, rounds 1305 to 1309). R358 (Lemma CHF), R361 (Lemma PAR; exact constant 1.6460) and the two displayed bounds of R359 (Lemma MESO): second AI audit: no gap found. R359, Fourier form of the window error: second AI audit: gap repaired; the display is false as stated (Bin(400, 1/2) against its Gaussian, X = 5: left side 5.97e-3, right side 1.25e-4), corrected by adding (X/2) int |theta| |g-hat| + 2 int_{|theta| > pi} |g-hat| / |theta|; the consequence (C1296) is unchanged. R360 (Lemma DEC1): second AI audit: gap repaired; ERROR in the stated bound: the factor is theta, not 2 theta (counterexample n = 3, p' = 1/2, theta = pi/2: |phi|^2 = 0.78125 > D = 0.75); corrected by auditor Lemma DEC1' (D' = E prod |q + p' e^(i theta a_u)|, terms linear in the star of v allowed) and Lemma DEC1'' (proved rate D' <= exp(-p'q m/4) + exp(-p'q |B| (1 - exp(-2 (p'q)^2 m theta^2 / pi^2))) for |theta| <= pi). Consequences: the bound is not vacuous at theta = pi, C1296 (ii) holds on all of [n^(-1+delta), pi], C1297 (b) is void (only C1297 (a) and C1296 (i) remain); the column theta = pi/2 of the Section 168 table is a Monte Carlo artefact. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 88), 'Auditor revision (run 88)' at the end of the proof file, audits/scripts/audit_r1305_r1309_fourier_triangle.py.
- 2026-12-07, audit run 89 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 172 to 178, rounds 1312 to 1318). R363 (Lemma CUM), perturbed case: second AI audit: gap repaired (the proof drops a factor (log n)^2, A^r = A^2 A^(r-2), and as written needs |theta| <= c / (m (log n)^3); repaired and strengthened by auditor Lemma CUM': redistribute the linear term over the triples, Y_tau = 1_tau + sum_{e in tau} a_e X_e / (m - 2), bounded by 2, same dependency graph, so the bound holds for |theta| <= c / m with or without perturbation; the window of C1300 becomes c / n <= |theta| <= C sqrt(log n) / n, still open). R362 (BAL), R364 (TAU, slice count only), R365 (MDIFF), R367 (QENC, conditional on auditor ENC'): second AI audit: no gap found; R366 (CTC, conditional, sketch): no gap found in the reduction, hypothesis (J) must be read conditionally on the local pattern and on the inactive leaves. MINOR: BAL identity needs r_i >= 1 (else terms with V_i empty); QENC's (**) is n^(-3 + o(1)), not polylog / n^3, at v_0 = 3, and R367 is vacuous for every n <= 10^1000 in the cases computed (asymptotic only); Hamiltonicity is not polynomial-time (Section 176). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 89), 'Auditor revision (run 89)' at the end of the proof file, audits/scripts/audit_r1312_r1318_bal_cum_mdiff_qenc.py.
- 2026-12-07, audit run 90 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 180 to 184, rounds 1320 to 1324; no R-numbered result). ERROR in the reading of a computation (Section 182, echoed in Section 183 and in the status lines of C1306): the contrast 'm = 10 n inner gates cancel (ratio 0.029), m = n do not (3.0 se, ratio 0.163)' rests on one run per size on different random circuits. Ten seeds per size give pooled ratios 0.018 (noise 0.020) and 0.019 (noise 0.022); the two original circuits on fresh samples (168000 and 384000 samples) give N E[tail] = -28.7 (se 11.4) and -31.2 (se 16.4), ratios 0.041 (noise 0.016) and 0.023 (noise 0.012): no significant difference, and the test does not reach the mean-field regime (at most 12.5 gates per pattern). The 'numerical support for the mean-field mechanism' and 'intermediate regime is the hardest' are not supported by the data; C1306 stays a conjecture with no numerical evidence either way. F194 reproduced independently and strengthened ((A) fails already at m = n: E 4^|S| = 1.9e5 at n = 60). r1324 reproduced. MINOR: F193 shows that the classical error analysis fails, not a lower bound on the error. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 90), 'Auditor revision (run 90)' in the proof file, audits/scripts/audit_r1320_r1324_pool_active.py, audits/scripts/audit_r1322_same_circuit_fresh_samples.py.
- 2026-12-07, audit run 90, second part (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 185, 186, rounds 1325, 1326). R368 (Observation 185.1): ERROR in the stated scaling: the mean-shift proxy of closed walks of length L is Theta(k^3 / (Delta n)) for every fixed L >= 3 (walks through two adjacent planted pairs, order k^3 n^(L-3), are not cancelled by density matching), not O(k^L n^(3-L) / Delta), which is false for L >= 5 (exact cycle counts: L = 6, n = 20000: 3.05 against 9e-4); no geometric decrease in L; the conclusion for fixed L (below the edge-count scale) stands, L = log n is open. R369 (Lemma AND2): lemma: second AI audit: no gap found; its Reading in the near-locked regime and the phrase 'times polylog': second AI audit: gap repaired (the MDIFF expansion has polylog constants only for s >= C (log n)^2; for small s the truncated Moebius bound gives polylog / max(s_A, s_C) directly); case s_A = 0 < s_B supplied; the table's 'locked: decays' is an artefact of offset 0 (offset 1: signed x s_C -> 13.9 = Tail_5 / sqrt(2 pi)). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 90, second part), 'Auditor revision (run 90, second part)' in the proof file, audits/scripts/audit_r1325_r1326_walks_and2.py.
- 2026-12-07, audit run 92 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 190 to 196, rounds 1330 to 1336). R379 (Lemma VJUNTA): second AI audit: gap repaired (steps 2, 3 of the proof do not justify the coefficient bound; auditor Lemma VJUNTA' gives the complete and sharper bound |err| <= sum_(u = v_0)^(min(s,k)) C(k,u) 2^(u-1) C(s,u) / C(n,u) <= (2sk/n)^(v_0) e^(2sk/n) / (2 v_0!), without 2^s, so juntas on n^epsilon vertices are covered). ERROR (Section 192, literature paragraph, no downstream use): 'polynomial-size monotone properties have threshold width at least about 1 / log n' is false (edge majority, width Theta(1/n)); Friedgut-Kalai is an upper bound. GAP (Observation 196.1, heuristic): Friedgut-Kalai exclude symmetry only for I = o(log n), not for I <= polylog. R373, R375, R377, R378: second AI audit: no gap found (R378: rho_m(2) = 1 holds for fixed p', not under the mixture with mean normalisation). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 92), 'Auditor revision (run 92)' in the proof file, audits/scripts/audit_r1330_r1336_newton_inc_star_vjunta.py.
- 2026-12-07, audit run 93 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 197 to 204, rounds 1337 to 1343). R385 (Lemma LAYERS): ERROR in the statement for fixed epsilon > 0: v_c >= k - C log log n is false, since v_c <= t - 1 for every k >= t (T_t >= sqrt(n)); the top window has k - t + O(1) layers (16 and 19 in the author's own k = 1.1 t rows; 71 at n = 1e96). Second AI audit: gap repaired by auditor Lemma LAYERS' (complete proof): t - C_1(p, epsilon) <= v_c <= t - 1, via T_v = C(k, v) / sqrt(E #K_v) and log-concavity of E #K_v. GAP of the same kind in C1312 (the constant C must depend on k / t). C1313, the equivalence with C1252 (Section 203) and the chain for milestone B' (Sections 204, 205) are valid as written for t <= k <= t + O(log log n); for larger k the window must start at t - C_1. R382 (PROJ), R383 (VSPEC, Corollary CS): second AI audit: no gap found (exact tests on 5 vertices). R380, R381, R384, R386: model tables not recomputed. Five MINOR. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 93); Auditor revision of run 93 in the proof file; script audits/scripts/audit_r1337_r1343_proj_vspec_layers.py.

- 2026-12-07, audit run 94 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 206 to 212, rounds 1345 to 1351). R390 (Lemma CROSS) and the consequence registered under R392: second AI audit: OPEN GAP (max over the pattern L instead of the expectation makes the bound of order k^2 rho for a single clique indicator; (SM) is pointwise and does not bound tails; with v_0 = 5 the terms r >= 1 are low-order link tails covered by neither CIDW nor Corollary CS; Corollary CS is not available under conditioning; corrected form of the reduction, with v_0 = v_c + 1 and three explicit requirements, in the Auditor revision of run 94). R388 (Lemma CIDW): ERROR confirmed (the author's F202); in addition the displayed inequality itself fails at finite parameters (all pairs inside 30 vertices, p = 0.02, n = 1e10: factor 40), while the n = 7 table of Section 211 refutes only the proof. Section 211: ERROR in the reading '|window| <= H1 + U2' (three disjoint pairs on 6 vertices: 0 against 1/8); the first display of C1316 is a theorem (CIDU-P (a)). R391 (SMD): proved in the Poisson model and, by the auditor, for r = 1 without the model; r >= 2 open. R387 (WERR), R389 (PROD), R393 (MU), R394 (CIDU-P, model): second AI audit: no gap found. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 94); Auditor revision of run 94 in the proof file; script audits/scripts/audit_r1345_r1350_werr_cross_mu.py.

- 2026-12-07, audit run 95 (second AI audit, MILESTONE_B_FILTERS_CLAUDE.md Sections 213 to 219, rounds 1352 to 1358). R395 (Lemma CIDU-S): second AI audit: gap repaired (the generating function of step 5 omits terms whose missing set is the core missing set C_Y, r = 0; with them the family count of step 1 exceeds the stated right side, factor 328 for triangles on a common pair, L = 40, n = 1e6, k = 20, v_c = 3, p = 1/2; the statement stands: such a term makes mu_W the point mass at C_Y, and the window sum is at most [q > v_c], the z^0 coefficient of the stated tail). R396: ERROR in the number of petals needed for plucking error 1/N (the core term enters with a minus sign: r >= (ln N - C(c,2) ln 2)^+ 2^e; two table entries are 0, not 1.8e29 and 2.2e45; the necessity claim fails for cores with C(c,2) >= log2 N); the conclusion for classical plucking with uncontrolled cores is unaffected. R399: its hypothesis is one-sided, so it is valid only through PREC1 (R400) with Y = N + K_k; condition (ii) is not available from the quoted Cavalar-Kumar-Rossman theorem. Synthesis of item 77 (Sections 214, 215): statuses of R390 to R392 and 'one composition layer is harmless' ignore the OPEN GAP of audit run 94. R397 (PREC), R400 (PREC1), F203, classical accounting of Section 219: second AI audit: no gap found. R398 (literature): not checked. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 95); Auditor revision of run 95 in the proof file; script audits/scripts/audit_r1352_r1358_sunflower_prec.py.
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
