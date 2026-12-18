# Audit of proofs/FPT_SUMMARY.md and proofs/FPT_REFEREE_NOTES.md (R008, consistency with the steps)

## Pass 1, 2026-11-30 (second AI audit)

- Audited blobs: FPT_SUMMARY.md c8d4b38fd8, FPT_REFEREE_NOTES.md 8b2603689c
  (before the auditor note); repository HEAD 0199f40.
- Scope: both files completely. Every entry of the summary table and each
  of the nine referee points was compared with the text on disk of
  FPT_STEP1_CLUSTERING.md, FPT_STEP3_GAUGE.md (both re-read completely in
  this run), FPT_STEP5_EXTENSION.md sections 2 to 5 (re-read) and with the
  earlier audit files for FPT_STEP4_PROJECTION.md and
  FPT_STEP4_ALTERNATIVE.md (those two proof files were NOT re-read in full
  in this run; only the lines stating family size, target dimension and
  the budget D = 48 t^2).
- Auditor: a Claude session of the same model family as the author.

### Findings

| Item | Check | Finding |
|---|---|---|
| Summary, steps 1 and 2 | 2^{2t} centers, error rank 12t, 2^{O(t^2)} skeletons: as in Propositions 1 and 2. | OK |
| Summary, step 3 | G4 as stated. | OK |
| Summary, step 4 | Dimension O(t^2 log t) plus a log log n term: this is the two-stage family; the absorption (log n)^{O(t^4)} <= n + 2^{O(t^4 log t)} is proved in FPT_STEP5_EXTENSION.md section 5 (inequality (log_2 n)^k <= n + k^{2k} + 16^k, checked in the audit of item 6). So the note left under item 8 is already answered in the step 5 file. | OK |
| Summary, "Dependencies: R001 only" | Step 3 also uses Lemma A1 (contraction is a derivation), which is in the same Part A as R001; steps 4 use elementary field theory. | OK |
| Summary, first "Result" paragraph | Says 2^{O(t^4)} is not confirmed; superseded by the update section below it, which is dated. Historical layering, consistent with the registry row. | OK |
| Referee 1 | rank H even and <= 2t, L_p span the support also for dependent factors: tested (600 decompositions). "H = 0 means Q = 0": one direction only. | MINOR, note 1 |
| Referee 2 | mu of the lift for any alternating M. | OK |
| Referee 3 | Gauge move changes only E_j; G2 gives legality; independence of the F_j is not used in G1 to G4 or X1 to X3 (re-read). | OK |
| Referee 4 | External sum, budgets 24 t^2. | OK |
| Referee 5 | Family depends on n and D only. | OK; letter D, note 2 |
| Referee 6 | (3,1) part only from (2,0) x (1,1). | OK |
| Referee 7 | Completeness chain as in step 5 section 4. | OK |
| Referee 8 | Greedy centers polynomial (abort above 2^{2t} centers); n - dim X systems. Letter D used for the target dimension here. | MINOR, notes 2 and 3 |
| Referee 9 | Characteristic two: G3 (symmetry of M), G4 (g kills y). | OK |
| C1 to C3 | C1: with m = 0 the algorithm of step 5 accepts iff Q = 0 (empty tuple, systems on the zero space, final test). C2, C3 agree with the auditor remarks already appended to steps 4 and 5. | OK |

No GAP, no ERROR.

### Repair made

proofs/FPT_REFEREE_NOTES.md: section "Auditor revision" appended (three
reading notes). FPT_SUMMARY.md unchanged.

### Tests

`python3 audits/scripts/audit_fpt_summary_paper_I.py` (2 s), part (a):

```
(a) n=6, 3 independent forms, t=4: 300 decompositions with dependent factors, rank H even, <= 2t, span of L_p = support of H; largest defect 2t - m = 8
(a) n=7, 5 independent forms, t=4: 300 decompositions with dependent factors, rank H even, <= 2t, span of L_p = support of H; largest defect 2t - m = 6
(a) example x1x2 . x1x3 = 0 with lift of rank 2: Q = 0 does not force H = 0 (only the converse holds)
```

### Verdict

second AI audit: no gap found (three reading notes added).

### For a later pass

The same as for items 6 and 7: no end-to-end implementation of steps 1 to
5 exists, and the parameter sizes make a faithful one infeasible; a
"scaled" variant (thresholds replaced by parameters) could still test the
interfaces.

## Pass 2, 2026-12-18 (run 271, second AI audit)

- Audited blobs: FPT_SUMMARY.md c8d4b38fd8 (unchanged since pass 1),
  FPT_REFEREE_NOTES.md 79ea24e584 (pass 1 text plus the auditor note);
  repository HEAD 0ceccc7.
- Scope: both files reread completely. FPT_STEP1_CLUSTERING.md,
  FPT_STEP3_GAUGE.md and FPT_STEP5_EXTENSION.md reread completely (they are
  the source of the test below). FPT_STEP4_ALTERNATIVE.md and
  FPT_STEP4_PROJECTION.md were NOT reread in this run.
- New angle: the item left open by every earlier pass on R008, a scaled
  end-to-end run of the chain, written from the statements only.

### What the run does (audits/scripts/audit_fpt_end_to_end_scaled.py)

Faithful to the notes: contractions c_p on all coordinate pairs; greedy
centers with the true threshold 8t; error bound rho = 12t; the gauge move of
G4 iterated until J is injective on the external sum of the S_j^*; then the
algorithm of step 5 section 3 for one projection and one tuple (e_j): the
(4,0) test, the systems J_X(l^k) = b_k for every outside index k with the
uniqueness test, the rebuilding E_j = Lambda^2(id + L_j)(e_j), the final test.

NOT faithful (stated so that nobody reads more into it):
1. the skeleton is found with the planted decomposition (for t = 1 all six
   ordered bases of U, for t = 2 the planted basis A_1, B_1, A_2, B_2); the
   enumeration over all skeletons is not run;
2. the projection is the coordinate projection of a random (hence generic)
   instance onto the first D = sum rank E_j + margin coordinates, not a
   member of either family of step 4; its goodness is tested directly;
3. the enumeration of all tuples (e_j) of rank <= rho in Lambda^2 X is
   replaced by the true tuple plus 20 perturbed tuples per case.
So the run tests the interfaces step 1 -> step 2 -> step 3 -> step 5 on
real centers and real residual problems, and nothing about step 4.

### Output

```
gauge unit test: 400 random legal solutions (n=7), 33 needed moves, total rank drop 78; equation preserved, ranks never increased, J injective at the end
n=32 t=1, seeds 0..3 (margin 6), 10 (margin 0), 11 (margin 2): centers=4 (bound 4), max rank E_p=4 (bound 4)
   all 36 skeletons: rank E_j = [4, 4], 0 gauge moves needed, projection good, result 'accept',
   rebuilt E_j equal to the planted E_j; perturbed tuples: 718 of 718 rejected at the (4,0) test
n=60 t=2 seed=0 margin=6 (argument t2): centers=16 (bound 16), max rank E_p=8 (bound 8)
   rank E_j = [8, 8, 8, 8], 0 moves, D=38, good, 'accept', rebuilt equal; 20 of 20 perturbed rejected
time 3.5 s (t = 1), 7.1 s (t = 2)
```

Reading. (a) Proposition 1 holds with equality in both parameters at the
true thresholds (2^{2t} centers, rank E_p = 4t). (b) On generic instances
the solution E_j = u_j + G_j produced by Proposition 1 (3) already has J
injective, so the gauge move is never needed there; it was exercised
separately on 400 small random legal solutions (33 with a kernel), where the
asserted invariants of G2, G3, G4 hold. (c) With J injective and a good
projection the systems of step 5 are uniquely solvable for every k and X1
rebuilds the solution exactly, also with margin 0 (D = sum rank E_j = 8).
(d) The summary table and the nine referee points agree with what the code
had to implement; point 2 (any alternating M), point 4 (external sum) and
point 6 (the (3,1) part comes only from (2,0) x (1,1)) are the ones the code
depends on.

### Findings

No GAP, no ERROR, no MINOR. Files not modified.

### Verdict

second AI audit: no gap found.

### For a later pass

A run with the real projection family (FPT_STEP4_ALTERNATIVE.md) in place of
the coordinate projection; non-generic instances (dependent factors, low-rank
factors, distinct L-values at distance <= 8t) pushed through the same
pipeline; the enumeration of (e_j) remains infeasible at true parameters.
