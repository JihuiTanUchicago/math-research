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

## Pass 2, 2026-12-18 (second AI audit, run 267)

- Audited file revision: blob 864c9e7d20 (last commit touching the file:
  89ec9e3, an auditor commit); repository HEAD 74f5682.
- Scope: whole file reread line by line (85 lines). New angle: the proof
  rederived from the explicit form of R001,
  i_y i_x (AB) = A(x,y) B + B(x,y) A + (i_x A)(i_y B) + (i_y A)(i_x B),
  so that L_k = E_k = sum_i (i_x A_i)(i_y B_i) + (i_y A_i)(i_x B_i) is a sum
  of 2s products of two vectors, rank <= 4s; and s = 2 kernel elements from
  two generators not used in pass 1. NOT done: a non-vacuous test of the
  final inequality for s >= 2 (see below); the tightness claim.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| Interface with R001 | Explicit identity tested for arbitrary x, y in V^* (not basis vectors), 600 random cases, n = 5 to 8; <x ^ y, A> = A(x,y) with the pairing of the note. | OK |
| Interface with R002 | d = dim W = 2s, coset of W^perp in Lambda^2 V^*: exactly the statement of R002. Case phi restricted to W = 0: beta = 0, C = 0. | OK |
| Decomposition | beta = sum of rank(beta)/2 terms x_k ^ y_k (computed by an explicit reduction), C = sum L_k. | OK |
| L_k = E_k, rank <= 4s | Holds for every pair (x,y), not only for those of a minimal representative; tested for s = 2. The value 4s = 8 is attained at n = 8. | OK |
| Conclusion | rank C <= 4s q', q' <= q(2s). | OK |

No GAP, no ERROR, no MINOR. Proof file not modified.

### Tests

`python3 audits/scripts/audit_kernel_support_rank_pass2.py` (seeded, about 5 s):

```
(a) explicit R001 with arbitrary x, y in V^* and pairing <x^y, A> = A(x,y): 600 random cases ok
(b) s=2, n=5: 12 random rank-4 kernel elements (from 22 random U), all 1024 forms each: 12288 cases, chain ok; max rank C = 4, max rank E_k = 4 (bounds 16 and 8 are vacuous at n=5: identities only)
(c) s=2, n=8 family, 25 random bases: 1500 (T, beta) cases, chain ok; max rank over supports = 8, max rank E_k = 8 (bound 16 vacuous at n=8)
```

Family (c): A2 = xy, B1 = xc + yd, A1 = xa + yb + cd, B2 = ad + bc + xe + yf
(then A1 B1 = A2 B2 = xy(ad + bc), the four bivectors are independent).

Limits: the final inequality rank C <= 16 for s = 2 needs n >= 18 and a
kernel element whose support contains bivectors of rank above 8 to be a
real test. The auditor found none: every construction tried (the family
above, direct sums of two s = 1 examples) has support rank at most 8. So
for s = 2 the largest support rank known to the auditor is 8 against the
bound 16; whether 16 can be approached is exactly the open tightness
question, and the final inequality remains machine-tested for s = 1 only.

### Verdict

Second AI audit: no gap found. Dependent on (T) through R002 for s >= 5.

### For a later pass

Find rank-4 kernel elements with a support element of rank above 8 (or
prove the bound 8 for s = 2): this would decide whether the constant
4s q(2s) is of the right order already at s = 2.
