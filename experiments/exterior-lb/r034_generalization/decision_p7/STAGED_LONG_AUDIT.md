# R034: 19 long-budget checkpoints and the mixed completion of the tripartite projection

At this snapshot of Actions run 47063107401, nineteen disjoint leaves have returned UNKNOWN after 1800 seconds each. The remaining workers include an overlapping parent and are not assumed to have returned any particular result. The manifest identifies each ZIP by its GitHub artifact ID and SHA-256. The stored command and leaf are checked against row-batch/leaves.json; solve.log and models.jsonl are inside each original ZIP. Each of 3696 relaxed candidates failed the first, joint cubic test. No candidate in these files reached the two-row scalar test. The logs record 14784 new coordinate activations counted separately per job.

## Verification of the observed cubic contradictions

Write the two target cubics as T_r on U, and denote the mixed linear partner of the j-th allowed pure factor in row r by l_{r,j}. The common unknown pure quadratics P_j must satisfy T_r = sum_j l_{r,j} P_j. Let c select row/triple coordinates with odd target evaluation. For each pure edge e and each slot j form the parity of the coefficients of l_{r,j} at v over all selected (r,e union v), v outside e. If every such parity is zero then c annihilates the entire image, while its target evaluation is one. This proves failure of the candidate's mixed assignment for every pure completion. In audit_staged_artifacts.py each column is packed across pure slots, and its bits are XORed independently for each e. All recorded first-stage certificates pass this identity. They exclude assignments and leave all 54 leaves open.

## Projection comparison

Split the 21 pure variables into three groups of seven, Y,Z,W. Keep the same pure unknowns on both rows. Project their joint linear system onto (i) triples containing one of each group, or (ii) triples containing exactly one variable of a chosen group G. The former has 2*7^3=686 rows; the latter has 2*7*C(14,2)=1274. Each projected contradiction is sound because any complete solution restricts to a solution of the retained equations. The projection dimension is a count of equations; success of the linear completion test need not imply a true seven-product solution.

For each archived job take its first eight candidates or all if fewer. The 147 resulting assignments are a fixed diagnostic sample. The tripartite test detects 20, the Y, Z and W tests detect 65, 73 and 74 respectively, and at least one of the latter detects 93. The remaining 54 pass all three separate tests even though they fail the common full system. The tests may use different completions. No inference of a population rate or a rank exclusion is made.

As a solver measurement, --tripartite activates all surviving off-target XYZW equations before refinement (the 14 target coefficients are already asserted). Thus every surviving model passes the first projection. A template may have identically zero coordinates, which need no assertion. The same program reproduces the harmonic LB39 witness and returns UNSAT on the matched nonharmonic template, with an independent restricted-template check. On unrestricted leaf 0, rank ten, prefix 03, the continuation replayed the 230 long-run cuts and 920 coordinate activations, enabled all 672 additional-family off-target coordinates subject to overlap with prior assertions, and timed out at 180.14 seconds before returning a candidate. There is no demonstrated speedup from preloading this family.

## Reproduction

Run from the decision directory:

    python audit_staged_artifacts.py
    python compare_row_projections.py
    python staged_checkpoint.py
    python audit_frontier.py
    python check_lb39_span.py trip-control2.log
    python audit_template.py

To continue the original timed-out leaf with its archived assertions, use resume.py --checkpoint staged47063107401/0/solve.log --tripartite --seconds 180. The original measurement also requested a checkpoint after four candidates; the timeout occurred first. To continue after this measurement use resume.py --checkpoint trip-next.log --seconds 3600. Archives are unpacked before restoring their inputs. The artifact manifest is a partial snapshot. Future collections must include already registered artifacts and keep the overlapping parent separate. No external audit or unrestricted UNSAT certificate is claimed.

## Second artifact wave

The cumulative snapshot now contains 38 disjoint leaves and the overlapping rank-nine all-threes parent. All 39 returned UNKNOWN in 72000 aggregate budget seconds. The parent ran for 3600 seconds and produced 59 rejected candidates. Across all jobs 6135 of 6135 recorded assignments failed the first-stage test; all 6135 certificates were independently evaluated. There were 24540 new per-job coordinate activations. On the expanded trajectory-prefix sample of 288 candidates, the tripartite projection detects 33, the one-Y, one-Z and one-W tests detect 155, 164 and 154, and their union detects 195. The remaining 93 pass all three separate projections. The first-wave figures above are retained for reproducibility at commit 8fce385. The full answer remains open.
