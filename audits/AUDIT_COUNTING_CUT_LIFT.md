# Audit of proofs/COUNTING_CUT_LIFT.md

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: git blob 88e60f9d66 (before the auditor note); repository HEAD 6ce667d.
- Scope: whole file (63 lines) read line by line. This note has no registry row; it is linked from
  MASTER.md ("Algorithm-side research resumed") and belongs to a direction that MASTER.md now marks
  as superseded. Not checked: any statement of the two ETH preprints (ETH_CONTRACTION_NOTE.md).
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| Factorization M = xor a_i(x) b_i(y), r terms | rank factorization over F2 | OK |
| Integer identity | prod(1 - 2 z_i) = (-1)^(sum z_i); expansion gives coefficient (-2)^(\|S\|-1) for nonempty S; 2^r - 1 terms. Rederived by hand and tested (17a). | OK |
| Truncation modulo 2^p | terms with \|S\| >= p + 1 have coefficient divisible by 2^p; kept: sum_{j=1}^{min(p,r)} C(r,j). Tested for p = 1..r+1 (17a, 17c). | OK |
| Overlap truncation | if at most w of the z_i are nonzero at every entry, every term with \|S\| > w is identically zero. Tested (17a). | OK |
| Sharpness | binary rank r (identity submatrix on unit vectors). M = Z D Z^T: entry (X,Y) is the sum over nonempty S inside X cap Y of (-2)^(\|S\|-1), which is the identity above. Z unit triangular, D of rank 2^r - 1. Hence rational rank 2^r - 1 and no shorter separable expansion over Q (nor over any field of characteristic 0). Tested r = 1..5 (17b); the author's script gives the same. | OK |
| "n + 1 bits" | a count lies in [0, 2^n]: 2^n + 1 values. | OK |
| "See the exact-rank check below" | nothing follows in the file; the check is experiments/check_counting_cut_lift.py. | MINOR, pointer added |

Remark (not a defect): the truncated count modulo 2^p is an upper bound only; the note does not claim
it is sharp, and the auditor did not test sharpness.

### Tests

`python3 audits/scripts/audit_counting_notes.py` (0.4 s):

    17a signed expansion, truncation mod 2^p (p=1..r+1), overlap truncation: 7666 entries OK
    17b inner product r=1..5: F2 rank r, rational rank 2^r - 1 (1, 3, 7, 15, 31)
    17c kept-term count formula OK

`python3 experiments/check_counting_cut_lift.py`: binary rank r, rational rank 2^r - 1 for r = 1..5.

### Verdict

second AI audit: no gap found. One dangling pointer annotated in the proof file.
