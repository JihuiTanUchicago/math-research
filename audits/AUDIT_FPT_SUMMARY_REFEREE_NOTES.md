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
