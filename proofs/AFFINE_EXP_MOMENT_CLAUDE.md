# AFFINE-EXP-MOMENT in the form used by SGEN Section 3 (R622; R677, round 1636)

Status: R622 itself was audited in run 126 (no gap found). This document restates it in the exact form used by
proofs/SGEN_MULTIPARTITE_CLAUDE.md Section 3 and records the audit status of every dependency of C1420.
The restatement and Section 3 below are PENDING AUDIT.

## 1. Statement

Lemma. Let F0, W_1, ..., W_K be a x b matrices over F2 and u_1, ..., u_K independent uniform bits.
Put F = F0 + sum over k of u_k W_k. Then, with x uniform on F2^a and y uniform on F2^b,
  E_u 2^(-rank F) = E_(x,y) (-1)^(x^T F0 y) 1[x^T W_k y = 0 for all k] <= P_(x,y)(x^T W_k y = 0 for all k),
with equality in the last step when F0 = 0.

## 2. Proof

(i) For a fixed matrix F: E_y (-1)^(x^T F y) = 1[F^T x = 0], so E_(x,y) (-1)^(x^T F y) = P_x(F^T x = 0) = 2^(-rank F).
(ii) Insert F = F0 + sum u_k W_k and average over u first: E_u (-1)^(sum u_k x^T W_k y) = product over k of
1[x^T W_k y = 0]. Exchange the finite averages. The upper bound uses (-1)^(...) <= 1; for F0 = 0 the sign is 1. QED.

## 3. Use in SGEN Section 3

F (the flattening of R647) is linear in the independent uniform bits z_k(p3 p4), k = 1..d0, p3 in P3, p4 in P4,
with no constant term, given all other rows (Section 2 of SGEN, linearization). The Lemma with F0 = 0 gives
E_z 2^(-rank F) = P_(x,y)(E) with E the system of SGEN Section 3, conditionally on the other rows; the remaining
averages are taken afterwards. Only the inequality is used downstream.

## 4. Exact check

experiments/s41/r1636_affine.py: 300 random families (a, b, K <= 4, F0 = 0 in about half), full enumeration over
u, x, y with exact rationals: identity (i) for every F, identity (ii), and equality for F0 = 0: 0 failures.

## 5. Audit status of the dependencies of C1420 (every fixed s, every p in (0, 1/2], null and planted)

| dependency | content | audit |
|---|---|---|
| R574 / R668 | SPARSE-VDC, general degree | run 132: no gap found |
| R622 | AFFINE-EXP-MOMENT | run 126: no gap found |
| R640, R643 | RANK-CODE SELECTION and its sharp form | runs 130, 130b: no gap found |
| R646 | PLANTED-REDUCTION | run 130b: no gap found |
| R647 via R675, R676 | DET-FORM general degree and the flattening | pending audit (proofs/DET_FORM_CLAUDE.md) |
| SGEN Sections 0-14 | s = 4, 5, 6 | run 131: no gap found |
| SGEN Sections 15-17 | s = 7 and NESTED ROW PROCESS | run 132: no gap found |
| SGEN Section 18 (R671) | explicit constants | pending audit (not needed for the theorem) |

Correction (round 1636): reports of rounds 1630 to 1635 listed R622, R640 and R646 as unaudited. They were audited
in runs 126 and 130. The only dependency of C1420 that has not passed an AI audit is DET_FORM_CLAUDE.md.

## 6. Referee self-criticism

1. The correction above shows that status tables were copied forward without checking audits/STATUS.md.
2. Section 3 asserts linearity without constant term from SGEN Section 2; that linearization was audited in run 131.
3. Every audit referred to is an AI audit.

## Auditor revision (2026-12-13, second AI audit, run 205)

No statement or proof was changed. Sections 1 to 4: second AI audit, no gap found (Section 2 (i), (ii) rederived; identity,
inequality and the equality case checked exactly on 300 families by an independent script, V5 of
audits/scripts/audit_r1625_r1644_pass43_slicerank.py). Section 3 rests on the linearization of SGEN Section 2 (run 131).
Section 5 is the state at round 1636; since then DET_FORM_CLAUDE.md (R675, R676) and SGEN Section 18 (R671) were audited
in run 133: no gap found. Details: audits/AUDIT_AFFINE_EXP_MOMENT_CLAUDE.md. Not PROVEN: AI audit of the same family as the author.
