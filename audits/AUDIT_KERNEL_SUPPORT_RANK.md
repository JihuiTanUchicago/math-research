# Audit of proofs/KERNEL_SUPPORT_RANK.md (R003)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 8af9449; repository HEAD 76d59f9.
- Scope: whole file read line by line. Interfaces checked: R001 as proved
  in BASIC_IDENTITIES.md (Theorem A2, item 1), R002 as proved in
  LOW_RANK_REPRESENTATIVE.md (item 11), registry row R003, R006 section 2.
  Not examined: the tightness claim of the registry (the file says so).
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| Contraction formula | (A ^ B)(phi) = phi(A)B + phi(B)A; rank of T = dimension of the image. | OK |
| Pairing | <x ^ y, A> = iota_y iota_x A is bilinear and vanishes for x = y (iota_x iota_x = 0), so it is defined on Lambda^2 V^*; on basis elements it is the Kronecker pairing for i<j, k<l; perfect. The identification with alternating forms on V preserves rank, so the R002 representative (an alternating form on V of rank 2q') is a sum of q' terms x_k ^ y_k with x_k, y_k in V^*. | OK (MINOR: well-definedness spelled out in the proof file) |
| Normal form of T | T = sum of s terms A_i ^ B_i with A_i, B_i a basis of the support W. | OK |
| C = T(phi), only phi restricted to W matters | Clear from the formula, tested. | OK |
| Use of R002 | Applied to W of dimension d = 2s: the interface is exactly the statement proved (coset of W^perp in Lambda^2 V^*). | OK |
| C = sum L_k | phi(A_i) = sum_k A_i(x_k,y_k). | OK |
| Use of R001 | Theorem A2 with t = s products and Q = 0: L_k = E_k in characteristic 2, rank E_k <= 4s. A2 is basis independent (auditor remark in BASIC_IDENTITIES.md), so arbitrary x_k, y_k in V^* are allowed. | OK |
| Conclusion | Subadditivity of rank. | OK |
| Test paragraph | The count 878,850 was reproduced by an independent program and by hand: 651 forms of rank 2 with kernel of dimension 9, 18228 of rank 4 with kernel of dimension 5, 13888 of rank 6 with kernel {0, A}: 651 * 510 + 18228 * 30 = 878850. | OK |

No GAP, no ERROR.

### Tests

`python3 audits/scripts/audit_r002_r003_r028.py`, lines for this file:

```
(3b) R003, s=1, n=6 exhaustive: 878850 ordered independent pairs with AB=0 (repository: 878,850); max rank in span 4 <= 4; dim ker(B -> AB) by rank of A: {2: [9], 4: [5], 6: [1]}
(3c) R003 proof chain, n=6: kernel elements tested by rank {2: 25, 4: 25}: rank T = dim support; T(phi) depends only on phi|W; minimal representative has rank <= 2q(2s); C = sum_k L_k; rank L_k <= 4s
```

Limits of the tests: for s = 2 the bounds 4s = 8 and 4s q(4) = 16 exceed
n = 6, so (3c) tests the identities and the R002 step (rank <= 4 instead
of 6), not the final inequality. The final inequality is tested only for
s = 1.

### Verdict

Second AI audit: no gap found. Dependent on (T) through R002 for s >= 5;
free of citations for s <= 4 (remark added to the proof file).

### For a later pass

A non-vacuous test for s = 2 needs n >= 18 (structured kernel elements,
not enumeration). The tightness claim has no proof in the repository.
