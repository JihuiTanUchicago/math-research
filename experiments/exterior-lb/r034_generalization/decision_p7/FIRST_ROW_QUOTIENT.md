# R034: complete long-batch audit and four first-row quotient tests

## Decision evidence

All 55 original artifacts of run 47063107401 have been recovered and checked against their digests and domains. The 54 disjoint leaves cover ranks 8 through 14. One additional job measures the overlapping rank-nine all-threes parent. All returned UNKNOWN. The aggregate budget was 104400 seconds, or 29 hours. For the rank-nine parent and the rank-ten 00 and 02 leaves the budgets were 3600 seconds each; they recorded 59, 54 and 1 candidates respectively. The 6960 coupled cubic obstructions were independently verified. No job closed a leaf. The proof below describes solver constraints and gives no new rank exclusion.

## Exact first-row quotient

Let U have basis y_i,z_i,w_i for i modulo seven, in that order. In the rank gauge the first cubic row T is a sum of seven disjoint triples. Its required equation is T=sum l_j P_j, with the rho permitted pure slots P_j and their binary mixed linear partners l_j. Put L=span(l_j). This single row has a solution in arbitrary pure P_j exactly when the image of T in the third exterior power of U/L vanishes. To prove the converse choose a basis of L, extend it to U and expand T. If its quotient is zero, every surviving cubic contains a member of that basis of L. Assign each cubic to one such member, then express that member in the l_j. The forward implication follows by projection. The other target row and pure output can impose further restrictions.

Construct a projection H without assuming independence or particular pivot positions. Starting with the identity, let x be the current image of the next l_j. If x=0 do nothing. Otherwise let p be the unit vector at the least set bit of x. Apply h(v)=v+(p dot v)x to all images. Its kernel is exactly span(x), since p dot x=1. Induction gives ker(H)=L, so the induced map on U/L is injective. Exterior powers preserve this injection by basis extension. Thus testing all coordinates of the projected cubic is equivalent to first-row feasibility.

For a set of three output coordinates S we may impose only its selected coefficient equal to zero. This is sound on every mixed assignment, even when the pivot pattern changes or partners are dependent. The solver computes pivots symbolically from its mixed-variable bits. To evaluate one output dual e_i, apply the transposed steps in reverse order, using h*(d)=d+(d dot x)p. For three such duals compute the seven 3-by-3 determinants on the triples of T, then XOR. The two implementations use different evaluation directions: forward expansion to choose and measure probes, reverse dual evaluation in SMT. check_quotient_smt.py checks both parameter values, all seven ranks, zero, repeated and independently sampled mixed data.

## Measurements

audit_first_row.py extracts a binary basis of the annihilator of L independently and tests the target on triples of its basis. Every one of 6960 archived candidates fails even the first cubic row alone. The four probe masks are greedily chosen on 3576 assignments from training jobs. The other 3384 assignments come from different jobs; the rank-nine owner children and their parent stay together. The four necessary equations detect 2955 training assignments and 2784 held-out assignments. This is a retrospective split of one solver batch. It does not bound the time to decide a leaf. See quotient-row-fit.log for each successive probe.

## Two alternative projections

The shared-color comparison uses the union of three systems, imposing the same P_j in all three. This union comprises all 2450 nonmonochromatic cubic coordinates. Each monochromatic group contributes two times C(7,3)=70 omitted coordinates. In the fixed trajectory-prefix sample, separate one-color tests reject 287 of 381 assignments; joint elimination on the union rejects all 381. mixed_joint.py optionally pivots on these coordinates first, retaining all remaining equations on the same basis.

For a pencil test over F4, let a^2=a+1 and form T0+aT1 with partners l_0j+a l_1j. A triple of annihilating duals evaluates to zero on any such true decomposition. If its value on the target is nonzero, project onto one nonzero binary component. Expanding determinants gives a binary separator on the original two cubic rows. The first row, second row, binary diagonal and F4 slope each already reject all 381 diagnostic assignments. The F4 test contributes zero incremental rejections on this sample. Its binary certificates were independently checked. The harmonic witness passes all five projective slopes. The data favor testing the cheaper first-row construction before the coupled checks.

## Reproduction

    python audit_staged_artifacts.py
    python staged_checkpoint.py
    python compare_row_projections.py
    python check_pencil_probe.py
    python audit_first_row.py
    python measure_quotient_row.py
    python check_quotient_smt.py
    python check_lb39_span.py quotient-row-control2.log
    python audit_template.py
    python audit_frontier.py

The three optional changes are reached via resume.py --joint-color, --joint-pencil, and --quotient-row quotient-row-seed.json. The positive and negative template controls use decide.py with --template --full-word --cube 11111112222222 --refinement-batch 4 --learn-image joint-staged --exact-duals --dual-seed uf-seven.json and the quotient-row seed at rho=14. The finite verification is internal and has not received external mathematical audit.

The optional rank-nine all-threes owner-1 color-first continuation reached its 150-second limit. The F4 continuation on the hour-long rank-ten 00 trace reached its 180-second limit. The unrestricted first-cubic experiment on rank-ten 03 activated all 1323 surviving off-target coordinates of row zero and timed out without returning a candidate. The four quotient tests on the rank-nine 022 long checkpoint timed out after 120.10 seconds without returning a candidate. These runs add no leaf decision. The separate paired pilot starts from the earlier row-batch/job30.log in both arms to measure the cost before restoring the long trace. It is a diagnostic on an existing leaf.

In this paired pilot the common quota of eight rejected models was reached in 12.74 seconds with the baseline and 58.19 seconds with four quotient probes. Both returned UNKNOWN at the quota and all sixteen coupled cuts verified. There is no measured time-to-decision advantage. Keep the quotient probes optional. The next implementation question is whether each expensive symbolic pivot test can be replaced by a cheaper necessary condition that preserves the first-row rejection power on held-out assignments.
