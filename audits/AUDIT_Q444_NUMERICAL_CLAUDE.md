# Second AI audit of proofs/Q444_NUMERICAL_CLAUDE.md (queue item 23, F125)

## Pass 1: 2026-12-05 (recurring audit session, run 51, checklist item 26c-17d)

Audited file: proofs/Q444_NUMERICAL_CLAUDE.md, blob 312518f6a4 before the auditor revision (last commit touching
it: 321cdcf; HEAD dda46b2). Scope: the whole file (48 lines), read line by line, against the six output files
experiments/s22/r935_*.txt, r936_*.txt, r937_near9.txt, r938_near9.txt and the script r936_numsub.py (read).
The file contains no proof and claims none ("numerical evidence only"); the audit checks that the record matches
the outputs and that the two exact facts it quotes are right.

### Findings

- Method description against r936_numsub.py: OK (residual of (A x B x C)<n,n,n> - <q> plus sqrt(lam) x, analytic
  Jacobian, two phases).
- Norms. OK: a restriction made of unit vectors for a matching of size m has norm sqrt(3m): 4.24 = sqrt(18)
  (n = 3, q = 6), 5.20 = sqrt(27) (9-matching), 4.90 = sqrt(24) (8 of 9 found).
- Counts. OK: q = 10: round 936: 4 starts (3 stuck, 1 border-type); round 937: 2 (1, 1); round 938: 10 (9, 1);
  cumulative 6 = 4 + 2 and 16 = 13 + 3. Norm ranges as printed.
- MINOR: the calibration table says "all 2.82e-03 (8.3)" for n = 4, q = 9 in round 935; the output has five starts
  at 2.817e-03 and one at 3.245e-03 (norm 9.15). No consequence.
- "Border subrank 7" for <3,3,3> and "12" for <4,4,4>: the cited value ceil(3 n^2 / 4) (Kopparty, Moshkovitz,
  Zuiddam), not reproved here. "Q(<3,3,3>) = 6" is R212, not audited in this pass.
- The 9-cell induced matching printed in r937_near9.txt: OK, checked from the definition (nine support cells of
  <4,4,4>, pairwise distinct in each coordinate, no further support cell in their box).
- "Fix the nine rows and search the tenth is impossible (F115)": OK, and true over every field. For matching
  coordinates J, K at most one I has (I, J, K) in the support of <4,4,4>, so the conditions T(a, e_J, e_K) = 0
  force a_I = 0 for each such I; these I exhaust all 16 values (also the seven unused ones), and likewise in the
  other two directions. So a = b = c = 0 and T(a, b, c) = 1 is impossible.
- Interpretation ("border-type", "consistent with Q = 9 over R"): stated as evidence only; 16 starts. Nothing to
  audit beyond that; no statement about other fields is made.

No GAP, no ERROR; one MINOR, noted in the proof file.

### Tests

    $ python3 audits/scripts/audit_ns_graded.py m444
    <4,4,4>: the 9 cells are support cells, pairwise disjoint; support cells in their box: 9
      coordinates on which a tenth row may be nonzero (after the conditions with two matching rows): [[], [], []]
      support cells inside free x free x free: []
      unused values per coordinate: [7, 7, 7]
      => T(a, b, c) = 0 for every admissible tenth row, over every field: the matching cannot be extended by one row

Not run: the Levenberg-Marquardt scripts (numpy and scipy are present, but each start takes minutes and the
record is of timed runs; the outputs in the repository were compared with the text instead).

### Verdict

second AI audit: no gap found (a record of numerical evidence; nothing is claimed as proved).
