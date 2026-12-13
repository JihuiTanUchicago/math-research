# Audit of proofs/AFFINE_EXP_MOMENT_CLAUDE.md (R677)

## Audit pass 1 (run 205, 2026-12-13)

Audited: last author commit f3e217a, blob 28bb865ae2 (HEAD 3a816c9). Scope: the whole file (52 lines), read line by line.

### Findings

- Section 1 (Lemma): OK. Restated: for a x b matrices F0, W_k over F2 and uniform bits u_k,
  E_u 2^(-rank(F0 + sum u_k W_k)) = E_(x,y) (-1)^(x^T F0 y) 1[x^T W_k y = 0 for all k] <= P(x^T W_k y = 0 for all k).
- Section 2 (i): OK. E_y (-1)^(x^T F y) is 1 if F^T x = 0 and 0 otherwise; the kernel of F^T has 2^(a - rank F) elements.
- Section 2 (ii): OK. E_u of (-1)^(sum u_k t_k) is the product of the indicators 1[t_k = 0]; the sums are finite. The
  middle expression is real and at most the probability because the sign is at most 1; equal when F0 = 0. For K = 0 the
  statement reduces to (i).
- Section 3: not a proof step of this file; it quotes the linearization of SGEN Section 2 (audited in run 131, not reread).
- Section 5 (table): MINOR, stale. 'pending audit' for DET_FORM_CLAUDE.md and SGEN Section 18: both were audited in
  run 133 (rows 26c-49, 26c-47c), no gap found. Annotated in the Auditor revision of the proof file.

### Tests

Command: python3 audits/scripts/audit_r1625_r1644_pass43_slicerank.py 400 60     (the line V5; standard library; exact rationals)
Output: V5 AFFINE-EXP-MOMENT: 300 families (a, b, K <= 4), identity, inequality, equality at F0 = 0: failures 0
Independent of experiments/s41/r1636_affine.py (not rerun).

### Verdict

Second AI audit: no gap found. Not PROVEN: AI audit of the same family as the author.
