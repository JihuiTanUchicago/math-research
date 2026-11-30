# Audit of proofs/LOW_RANK_REPRESENTATIVE.md (R002)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit 9f1f1a7; repository HEAD 76d59f9.
- Scope: whole file read line by line (statement of (T), setting, theorem,
  proof, remarks, field-hypothesis update). Interfaces checked: registry
  row R002; the way R003 (KERNEL_SUPPORT_RANK.md) and R006 section 1 call
  the result. NOT checked: the proof of the cited theorem. The paper of
  Quinlan (2011) was not read in this run (a web search returned links
  only); the earlier bibliographic note in LITERATURE.md is taken as is.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| Setting | Forms inducing the same functional on W differ by an element of W^perp; W^perp has codimension d because the pairing between alternating forms and Lambda^2 V is perfect. | OK |
| Normal form | A form of rank 2r has a basis with beta(x_i,y_j) = delta_ij and zero on the other basis pairs (symplectic basis extended by a basis of the radical; valid over every field, alternating in characteristic 2). | OK |
| rank(beta + c_M) = 2 rank(I+M) | Gram matrix is block antidiagonal with blocks I+M and its transpose, plus zeros. Tested, 1200 random M. | OK |
| L has codimension <= d | Preimage of a subspace of codimension d under an injective linear map. | OK |
| I+L nonsingular | M in L gives beta + c_M in the coset, rank >= 2r by minimality. The case r = 0 is trivial. | OK |
| Use of (T) | dim(I+L) >= r^2 - d and (T) give r(r+1)/2 <= d, so r <= q(d). | OK, given (T) |
| Field-hypothesis update | An affine space P+L' of nonsingular matrices gives the linear space P^{-1}L' with I+N nonsingular; closed under scalars, so no nonzero eigenvalue in the field. Over F2 the two conditions coincide literally. The translation is correct. | OK (MINOR: reduction written out in the proof file) |
| Remark 2 | Only a hope, labelled as such. | OK |

No GAP, no ERROR. The result remains dependent on a cited theorem for
d >= 10; see below for d <= 9.

### Added by the auditor

1. Exhaustive verification of (T) over F2 for r = 4 (new; r = 2, 3 were
   known from r309c.py): no linear subspace L of M_4(F2) of dimension 7
   with I+L inside GL_4(F2).
2. The proof needs (T) only for the size q(d)+1 (perturb an r' x r' part
   of the cross block). Hence R002 holds for d <= 9 without any citation.
   Recorded in the "Auditor revision" section of the proof file.

### Tests

`gcc -O2 -o t4 audits/scripts/audit_T_affine_nonsingular.c`, then
`./t4 2 2; ./t4 3 3; ./t4 3 4; ./t4 4 7` (the last takes about 85 s):

```
r=2 D=2 |S|=6 nodes=6 subspaces_of_dim_D_found=0
r=3 D=3 |S|=168 nodes=1936 subspaces_of_dim_D_found=273
r=3 D=4 |S|=168 nodes=1710 subspaces_of_dim_D_found=0
r=4 D=7 |S|=20160 nodes=494794307 subspaces_of_dim_D_found=0
  visited dim 0: 1
  visited dim 1: 20159
  visited dim 2: 20921163
  visited dim 3: 468108627
  visited dim 4: 5689131
  visited dim 5: 54775
  visited dim 6: 451
  visited dim 7: 0
```

The search enumerates subspaces by reduced echelon bases with the prune
"at least 2^(D-k) - 1 admissible candidates"; the positive count 273 for
r = 3, D = 3 shows that the enumeration does find subspaces at the bound.
Not done: an independent second implementation of the r = 4 search, and
a positive control for r = 4, D = 6.

`python3 audits/scripts/audit_r002_r003_r028.py` (seeded, about 65 s),
lines for this file:

```
(1) rank(beta + c_M) = 2 rank(I+M): 1200 random M, r = 1..4: ok
(2) R002 exhaustive, n=4: all 2730 cosets of all subspaces W^perp of codimension 1 and 2 (651 of codimension 2) contain a form of rank <= 2
(2) R002 exhaustive, n=5: all 699050 cosets of all subspaces W^perp of codimension 1 and 2 (174251 of codimension 2) contain a form of rank <= 2
(3a) R002 sampled, n=6: 40 random W per d, all functionals; max minimal rank found per d: {1: 2, 2: 2, 3: 2, 4: 2, 5: 2} bounds {1: 2, 2: 2, 3: 4, 4: 4, 5: 4}
```

For n <= 5 all ranks are at most 4, so (2) is the complete statement of
R002 for these n. The sample (3a) is weak evidence only (random W never
needed rank 4).

### Verdict

Second AI audit: no gap found. Dependent on the cited theorem (T) for
d >= 10; free of citations for d <= 9.

### For a later pass

Read Quinlan (2011) or de Seguins Pazzis and confirm the statement for
the field with two elements from the paper itself, or write a
self-contained proof of (T) over F2. Positive control and second
implementation for the r = 4 search.
