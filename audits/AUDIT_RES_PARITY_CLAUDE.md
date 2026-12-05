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
    python3 audits/scripts/audit_r1080_r1082_pdt.py php    (same lines, then) PHP(3->2) n=6 DT,PDT = (4, 4)

### Verdict

second AI audit: no gap found (one missing step of the folklore lemma written out). The literature map is
unverified by this audit. Re-audit when the file grows (it is the active item of the research session).
