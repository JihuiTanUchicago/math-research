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

## Pass 2, 2026-12-18 (second AI audit, run 270; new angle: sharpness of the truncation modulo 2^p)

- Audited file revision: git blob 30dfd248fc (text of the note unchanged since pass 1; only the pass 1
  auditor note had been appended); repository HEAD f2c4c32.
- Scope: whole file, 73 lines, reread line by line. Statement, integer identity, both truncation claims and
  the sharpness paragraph rederived by hand. New: the item left by pass 1 (is the truncated count sharp?).
  Not checked: the two ETH preprints.
- Auditor: a Claude session of the same model family as the author; not the independent human review.

### Findings

| Step | Check in this pass | Finding |
|---|---|---|
| Identity, 2^r - 1 terms | (1 - prod(1 - 2 z_i)) / 2 with z_i bits; expansion by hand. | OK |
| Truncation mod 2^p | coefficient (-2)^(\|S\|-1) is 0 mod 2^p exactly when \|S\| >= p + 1. | OK |
| Sharpness over Q | M = Z D Z^T reread; also confirmed through the Smith normal form of M over Z computed directly from M (17d), which does not use Z or D: C(r, j) invariant factors 2^(j-1) and one zero, r <= 5. | OK |
| Sharpness of the truncated count (new) | Proposition with proof appended to the proof file: for the inner-product matrix every expansion modulo 2^p with q separable terms (arbitrary integer factors) has q >= sum_{j <= min(p,r)} C(r,j). Proof: conjugate by the unimodular Z, restrict to the block T of the S with 1 <= \|S\| <= min(p,r); N'_T = D_T (I - 2^p D_T^(-1) W'_T) and the second factor is congruent to I mod 2. | OK (complement, not a defect of the note) |
| "n + 1 bits" | modulus must exceed 2^n. | OK |

No GAP, no ERROR. The note claims the truncation only as an upper bound; the proposition shows it is also a
lower bound on the note's own extremal example.

### Tests

`python3 audits/scripts/audit_counting_notes_pass2.py` (1.7 s for items 17 to 19):

    17d Smith form of the inner-product matrix, r = 1..5: C(r,j) factors 2^(j-1); factors nonzero mod 2^p = sum_{j<=min(p,r)} C(r,j) for p = 1..r+1: OK
    17e r = 2: two separable terms modulo 4: none among all 4096 x 4096 pairs (arbitrary factors in Z/4); modulo 2: exist.  Matches the bounds 3 and 2
    17f det(D_T - 2^p W) != 0 with 2-adic valuation sum(|S|-1): 200 random W OK

17e is run on the nonzero 3 x 3 block of the 4 x 4 matrix (rows and columns 01, 10, 11); a two-term
expansion of the full matrix would restrict to one of the block. For r >= 3 and 1 < p < r the lower bound
rests on the proof and on 17d, 17f; no exhaustive search was possible.

### Verdict

second AI audit: no gap found (pass 2). One proposition added in an auditor revision of the proof file.

### For a later pass

Whether the truncated count is sharp for matrices other than the inner product (it is not in general: the
count depends on the chosen factorization); nothing else specific.
