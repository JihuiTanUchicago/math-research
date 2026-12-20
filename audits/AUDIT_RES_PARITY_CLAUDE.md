# Second AI audit of proofs/RES_PARITY_CLAUDE.md (queue item 41)

## Pass 1: 2026-12-05 (recurring audit session, run 55, checklist item 26c-19b)

Audited file: blob db6a36c064 before the auditor revision (last commit touching it: 4a8f5f3; HEAD 4a8f5f3). The research
session is still extending this file; rounds after 1082 are not covered.
Scope: the whole file (80 lines), read line by line. The file contains one lemma (XOR-lift calibration) and small
computed data; Sections 1 and 4 are literature statements and were NOT checked against any source.

### Findings

- Section 2: "PDT depth = tree-like Res(+) refutation depth": standard, OK. PHP(3 -> 2): DT = PDT = 4 reproduced.
  The nine random 3-CNFs were not rerun (the instances are in the author's script, not read).
- Section 4: the "heuristic reason" is labelled as the author's reading, to be checked; nothing to audit. Its
  constants should not be quoted as a statement of the cited papers.
- Section 5, table: all five finished rows reproduced by an independent solver (affine subspaces as point
  bitmasks, memoised): triangle (3, 3), C4 (3, 3), K4 (5, 4), K_{2,3} (5, 4), XOR-lifted triangle (6, 5).
- Section 5, lemma. PDT part: OK (a leaf of the PDT of F fixes every y_e + z_e, e in C; w queries of y_e fix one
  expanded clause). Size part: MINOR / missing step: the substituted axioms are linear clauses, not clauses of
  F o XOR, and their derivation in O(2^w) steps is not written. Written out as Auditor revision item 1
  (semantic weakening of each expanded clause, then 2^w - 1 resolutions on y_1..y_w). Statement correct.
  Random test: 60 unsatisfiable CNFs on 3 variables, width 2 or 3: PDT(F o XOR) <= PDT(F) + w in all, largest
  increase 2.
- "XOR-type gadgets give nothing against Res(+)": follows from the lemma for constant width; OK as calibration.

### Tests

    python3 audits/scripts/audit_r1080_r1082_pdt.py        (12 s)
      Tseitin triangle n=3 DT,PDT = (3, 3)   Tseitin C4 n=4 (3, 3)   Tseitin K4 n=6 (5, 4)   Tseitin K23 n=6 (5, 4)
      XOR-lifted triangle n=6 DT,PDT = (6, 5)
      XOR-lift lemma on 60 random unsatisfiable CNFs (3 variables, width 2 or 3): holds; largest PDT increase 2
    python3 audits/scripts/audit_r1080_r1082_pdt.py php    (prints only) PHP(3->2) n=6 DT,PDT = (4, 4)

### Verdict

second AI audit: no gap found (one missing step of the folklore lemma written out). The literature map is
unverified by this audit. Re-audit when the file grows (it is the active item of the research session).

## Pass 2: 2026-12-20 (recurring audit session, run 314, checklist item 26c-19b)

Audited file: blob 3c3149cbe2 (last commit touching it: 6f26e3c). The file has not grown since pass 1 (no round after
1082, and the file ends with the pass 1 auditor revision). HEAD at the start of the run: ae02958.
Correction of scope: the clone of this run is shallow (history starts at 6f26e3c), so the pass 1 blob db6a36c064
could not be compared; 'unchanged since pass 1' is inferred from the content of the file, not from git.
Scope: the whole file reread line by line (97 lines). Angle of this pass: the XOR-lift lemma rederived without
reading its proof, and a new exact solver in C that decides the table row the author could not finish.
Sections 1 and 4 (literature statements) were again NOT checked against any source.

### Findings

- Section 5, lemma, rederived. Tree part: run the PDT of F with every form in x replaced by the same form in
  y + z; at a leaf the affine space fixes y_e + z_e = 1 + b_e for the w variables of a falsified clause
  C = OR_e (x_e = b_e); querying the w variables y_e fixes z_e, and the point set then lies in the falsifying
  set of exactly one expanded clause. Depth <= PDT(F) + w. OK. DAG part: as in the pass 1 auditor revision
  (item 1), rechecked: the expanded clause for alpha weakens semantically to
  OR_e (y_e != alpha_e or y_e + z_e = b_e), and 2^w - 1 resolutions on y_1..y_w give the substituted axiom. OK.
- Section 5, table: all five finished rows reproduced a second time, by a new program
  (audits/scripts/audit_r1082_pdt_pass2.c, bitmasks of 2^n points, iterative deepening with memo).
- New data, the row "XOR-lifted Tseitin, C4, n = 8" (timed out after 540 s for the author; out of reach of the
  pass 1 Python solver): DT depth 6, PDT depth 5, in 2 s (966705 affine subspaces visited). The lemma predicts
  PDT <= 3 + 2 = 5: holds, with equality, as for the triangle. Parity queries save one level (6 versus 5).
- Section 2: the nine random 3-CNFs were again not rerun (instances only in the author's script).

### Tests

    gcc -O2 -o pdt audits/scripts/audit_r1082_pdt_pass2.c
    ./pdt tri 0 -> DT 3, PDT 3     ./pdt c4 0 -> DT 3, PDT 3     ./pdt k4 0 -> DT 5, PDT 4
    ./pdt k23 0 -> DT 5, PDT 4     ./pdt tri 1 -> DT 6, PDT 5
    ./pdt c4 1  -> c4 lift=1 n=8 clauses=32 DT depth = 6 (states 811)
                   c4 lift=1 n=8 clauses=32 PDT depth = 5 (states 966705)      (1.7 s)

### Verdict

second AI audit: no gap found in pass 2. Proof file not changed. A later pass should: check the literature map
(Sections 1, 4) against the sources; re-audit if the research session adds rounds after 1082.
