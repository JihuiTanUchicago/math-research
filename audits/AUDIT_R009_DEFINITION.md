# Audit of proofs/R009_DEFINITION.md

## Pass 1, 2026-12-04 (run 11)

Audited blob 4bfec9d165 (HEAD f0d636e). Scope: whole file. The file
contains a definition and four small checks; the bound of R009 is not
proved there and was not audited.

- Definition well posed: OK (d(t) may be infinite).
- Equivalent form: OK (Lambda pi is an algebra homomorphism, so strength
  does not increase; the converse direction is the definition).
- d(0) = 4: OK.
- d(t) >= n_min(t): OK (if d < n_min every image has strength <= t).
- n_min(t) <= 4t + 4 uses R011 (sigma(S_4) = floor(n/4)); the audit of
  item 1 covered only the first statement of R011, and the exact value
  has no proof in the repository. So this inequality is CONDITIONAL on
  R011; n_min(t) >= (1 - o(1)) sqrt(6t) is conditional on LB02 (item 24,
  not yet audited). Arithmetic 4t + 4 checked by the script.

Verdict: second AI audit: no gap found in what the file proves; the two
numerical bounds inherit the status of R011 and LB02.

## Pass 2, 2026-12-18 (run 274, second AI audit, re-audit rule (b), new angle)

- File: proofs/R009_DEFINITION.md, blob 4bfec9d165 before this pass (last
  modifying commit b2c16ef), d839899d36 after the auditor note.
- Scope: whole file reread line by line; every statement of "Checked by
  the recording session" rederived. The claim of R009 itself
  (d(t) <= 2^{O(t^2 log t)}) is not proved in the file and was NOT audited.
- New angle: exact decision of "sigma(Q) <= 1" by machine for n <= 8, to
  get the true value of n_min(1) and an unconditional instance of the
  bound n_min(t) <= 4t + 4.
- Verdict: **second AI audit: no gap found.** One MINOR (the bound
  4t + 4 is not sharp at t = 1; n_min(1) = 7), recorded as an auditor
  note in the proof file.

### Findings

- Definition: OK. Added check: the set of admissible d is upward closed
  (compose pi with an injection F_2^d -> F_2^{d+1}; an injective linear
  map preserves strength because it has a linear left inverse), so
  "least d" determines the whole set.
- Equivalent form: OK (Lambda pi is a ring homomorphism; the other
  direction is the definition).
- d(0) = 4: OK.
- d(t) >= n_min(t): OK (needs n_min(t) finite, which follows from any
  form of strength > t; for t = 1 see below).
- n_min(t) <= 4t + 4: conditional on R011 in general (as in pass 1). For
  t = 1 it is now unconditional: sigma(x1x2x3x4 + x5x6x7x8) = 2 by a
  short hand argument (both factors of a product lie in the annihilator,
  which consists of the forms of bidegree (1,1); a product of two such
  has bidegree (2,2)). Confirmed by the program.
- MINOR: n_min(1) = 7, not 8. For n <= 6 every quartic is a single
  product (hand: Lambda^4 V = Lambda^2 V^* for dim V = 6 and the three
  nonzero orbits x1x2x3x4, x1x2(x3x4 + x5x6),
  (x1x2 + x3x4)(x3x4 + x5x6) are products; machine: all pairs). For
  n = 7 about 42 per cent of the quartics are not a single product.
  Consequence: d(1) >= 7. Note that the dimension count gives
  D_1 = 39 >= 35 = dim Lambda^4 F_2^7, so counting does not predict this
  (compare remark 1 of the auditor revision of Q3_STRENGTH_STATUS.md).
- e_4 in n variables: sigma <= 1 for n = 4..7, sigma > 1 for n = 8;
  agrees with R011 (floor(rank S_2 / 4), rank 4, 4, 6, 6, 8).

### Tests

`gcc -O2 -o nmin audits/scripts/audit_item23_pass2b_nmin.c && ./nmin` (1.5 s):

```
n = 4: 2 of 2 quartics are a single product AB (direct enumeration of all pairs)
   annihilator method agrees with the table on 2 of 2 quartics
n = 5: 32 of 32 quartics are a single product AB (direct enumeration of all pairs)
   annihilator method agrees with the table on 32 of 32 quartics
n = 6: 32768 of 32768 quartics are a single product AB (direct enumeration of all pairs)
   annihilator method agrees with the table on 40 of 40 quartics
n = 7: 127 of 300 random quartics are NOT a single product (dim Ann between 14 and 14)
   first witness, monomials: 1234 1345 1346 2346 1256 2356 1456 1237 1247 1347 1257 2357 1267 3567
   witness re-decided over all 2^21 forms A without the shortcut: product does not exist
e_4 in 4 variables: sigma <= 1 is TRUE (dim Ann = 6)
e_4 in 5 variables: sigma <= 1 is TRUE (dim Ann = 10)
e_4 in 6 variables: sigma <= 1 is TRUE (dim Ann = 14)
e_4 in 7 variables: sigma <= 1 is TRUE (dim Ann = 14)
e_4 in 8 variables: sigma <= 1 is FALSE (dim Ann = 0)
x1x2x3x4 + x5x6x7x8: sigma <= 1 is FALSE (dim Ann = 16)
```

A first version of the program reduced vectors in a single pass (not a
correct membership test); it was corrected before these numbers were
taken, and the n = 7 witness is confirmed by a separate loop without the
annihilator shortcut.

### For a later pass

The value d(1) itself (only d(1) >= 7 is known here); n_min(2) (the
annihilator method does not extend to two products); the proof route of
R009 is audited under the FPT items, not here.

Correction to the wording of both passes (same run 274): the bound
n_min(t) <= 4t + 4 uses only sigma(S_4) = floor(n/4), which follows from
the FIRST statement of R011 (sigma(gamma_2(A)) = floor(rank A / 4), proof
in proofs/BASIC_IDENTITIES.md Part B, checklist item 1: second AI audit,
no gap found) together with S_4 = gamma_2(S_2) (each 4-set arises from
three pairs of disjoint pairs) and rank S_2 = 2 floor(n/2). So it is not
conditional on the unproved slice statements of R011; "conditional on
R011" in pass 1 should be read as "depends on the first statement of
R011".
