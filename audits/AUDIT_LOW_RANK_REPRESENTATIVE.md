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

## Pass 2, 2026-12-18 (second AI audit, run 267)

- Audited file revision: blob a0b40787c1 (last commit touching the file:
  89ec9e3, an auditor commit; text identical to pass 1 plus the auditor
  revision of pass 1); repository HEAD 74f5682.
- Scope: whole file reread line by line (86 lines); the proof and remark 3
  of the auditor revision rederived by hand. New angle, as asked by pass 1:
  an independent second implementation of the exhaustive search for (T)
  with r = 4, and positive controls. NOT done: the papers of Quinlan (2011)
  and de Seguins Pazzis (arXiv:1102.2493) could again not be read (both
  page fetches were refused in this unattended run); a self-contained
  proof of (T) over F2 was attempted for a few minutes and abandoned (see
  below). (T) for r >= 5 therefore still rests on the citation.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| Proof of the theorem | Rederived: normal form, rank(beta + c_M) = 2 rank(I+M), codim L <= d, I+L nonsingular by minimality, (T). | OK |
| Remark 3 of the pass-1 revision | rank(beta + c_M) = 2 rank(I_{r'} + M) + 2(r - r') for a perturbation of the top left r' x r' block; (T) needed only for size q(d)+1. | OK |
| (T), r = 4, over F2 | Second implementation, different enumeration (bases reduced at lowest bits) and different membership test (no vector fixed by N): no subspace of dimension 7. | OK, agrees with pass 1 |
| Positive control 1 | Number of 6-dimensional subspaces L of M_4(F2) with I+L nonsingular: 7805 by BOTH implementations. Also 1495 (r = 3, D = 2) and 273 (r = 3, D = 3) by both. | OK |
| Positive control 2 | With the span of 7 fixed independent matrices added to S (86 new elements), the D = 7 search reports exactly 1 subspace. | OK |

No GAP, no ERROR, no MINOR. Proof file not modified.

### Partial result on a self-contained proof of (T) (not a proof)

Linear form: L in M_r(K) with no N in L and v != 0 such that N v = v.
For a functional phi put R = phi L (the "phi-rows") and
C = {c in ker phi : c phi in L}. The elements of L with phi N = 0 induce a
space of the same kind on ker phi, so by induction
dim L <= dim R + dim C + (r-1)(r-2)/2, and phi is not in R (transpose
argument), so dim R <= r - 1. What is missing is dim R + dim C <= r - 1 for
a suitable phi; over F2 the usual scalar argument (replace N by N + t c phi)
has only t = 0, 1 and does not give it. This is exactly the small-field
difficulty the cited papers address. Left open here.

### Tests

`gcc -O2 -o t2 audits/scripts/audit_T_affine_nonsingular_pass2.c` and
`gcc -O2 -o t1 audits/scripts/audit_T_affine_nonsingular.c`; runs of about
1.5 to 2 minutes each for r = 4:

```
./t2 3 2   -> pass2 r=3 D=2 plant=0 |S|=168 subspaces_of_dim_D_found=1495   (./t1 3 2: 1495)
./t2 3 3   -> pass2 r=3 D=3 plant=0 |S|=168 subspaces_of_dim_D_found=273    (pass 1: 273)
./t2 3 4   -> pass2 r=3 D=4 plant=0 |S|=168 subspaces_of_dim_D_found=0
./t1 4 6   -> r=4 D=6 |S|=20160 nodes=510325541 subspaces_of_dim_D_found=7805
./t2 4 6   -> pass2 r=4 D=6 plant=0 |S|=20160 subspaces_of_dim_D_found=7805
./t2 4 7   -> pass2 r=4 D=7 plant=0 |S|=20160 subspaces_of_dim_D_found=0
              visited dim 0..7: 1, 20159, 20882185, 363299889, 1927645, 10035, 250, 0
./t2 4 7 1 -> pass2 r=4 D=7 plant=1 |S|=20246 subspaces_of_dim_D_found=1
```

### Verdict

Second AI audit: no gap found. (T) over F2 for r <= 4 now rests on two
independent exhaustive searches that agree; R002 is free of citations for
d <= 9 and depends on the cited theorem for d >= 10.

### For a later pass

The citation itself is still unread by any auditor run: a human should
open Quinlan (2011), Theorem on spaces with no nonzero eigenvalue, and
confirm "any field". r = 5 (D = 11 in a 25-dimensional space) is out of
reach of this search without symmetry reduction.
