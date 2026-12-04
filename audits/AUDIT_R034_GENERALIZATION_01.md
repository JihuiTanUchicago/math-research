# Audit of proofs/R034_GENERALIZATION_01.md (LB34)

## Pass 1, 2026-12-04 (run 19)

- Audited blob: 6c40917d4eb200496a65d031e258a8a170b3d1ff (last commit
  touching the file: 7908c89; HEAD at audit time d2566af).
- Scope: the whole file (70 lines), read line by line. Registry row LB34
  and the AUDIT.md entry read. The repository scripts construct.py and
  analyze.py and the file analysis.txt were NOT read or run.

### Findings

Step 1 (structure of the archived witness). OK. Checked by machine on
experiments/a-strength/r332_Q3_t4_witness.txt: the four products sum to
Q_3; type counts of the eight factors as stated; A1B1 has 12 monomials of
type x^2yw and 3 of type x^2w^2; each other product has 3 code monomials,
2 of type xy^2z, 4 of type x^2yw, 1 of type x^2w^2; pairs 4, 3, 2 are
(A_b, B_b) for b = 0, 1, 2 at p = 3, r = 0, s = 1; the quartic A1B1 is
fixed exactly by the three b-translations; the lift A1^B1 (and the lift of
the whole witness) is fixed only by the identity among the nine
translations, while the lift of products 2 to 4 is fixed by the
b-translations. The image under (a,b,c,d) -> (b,a,c,2d) is a decomposition
of Q_3 different from the original. The sentences about r336/r341 are
provenance statements, not mathematics; not checked.

Step 2, identity (1). OK. Re-derived by hand: all 24 monomial products of
A_b B_b classified (table now appended to the proof file). The reindexings
are correct: first correction sum_b x_r x_{r+s} y_b (w_{r+2b+s} +
w_{r+2b-s}) = x_r x_{r+s} D_r; second sum_b x_r x_{r+2s} y_b (w_{r+2b+2s}
+ w_{r+2b+4s}) = x_r x_{r+2s} D_{r+3s}; third needs 2 invertible.
MINOR: the proof did not list the products vanishing through a shared x_r
or y_b; fixed by the appended table.

Two-row variant. OK (set x_{r+2s} = 0 in (1); the row r + 2s and the last
two corrections disappear). Verified by machine.

p = 3 sentence. OK: D_0 = D_3 and A1B1 equals the sum of the three generic
corrections (machine check), so the generic grouping gives 3 + 2 = 5 and
the witness gives 4.

Count. OK. p = 3k + e; triples r = 0, 3, ..., 3(k-1) with s = 1 are
disjoint and use rows 0..3k-1; the remaining e rows cost p products in
both cases; D-factors needed: D_0, D_3, ..., D_{3k} (k + 1 of them, the
two-row remainder for e = 2 reuses D_{3k}), plus J: k + 2 corrections.
Total (k+1)p + k + 2. A product "quadric times quadric" with the summed
x-quadric as one factor is a legitimate product.

Step 3. Interpretation only; consistent with the proved statement
p <= sigma(Q_p) is quoted from elsewhere (not audited here).

Remark added: the argument works for every odd modulus n >= 5.

### Tests

    python3 audits/scripts/audit_r034_gen_01.py lift

Output (abridged): witness multiplies back to Q_3: True; pairs 4,3,2 equal
(A_b,B_b): True; A1B1 equals the generic correction at p=3: True;
translations fixing the quartic A1B1: (0,0),(0,1),(0,2); fixing the lift:
(0,0) only; identity (1) and the two-row variant True for p = 3, 5, 7, 11,
13 and all r, s != 0; negative control (D_r in place of D_{r+3s}) fails as
it should; decompositions: p=5: 10+3=13, p=7: 21+4=25, p=11: 44+5=49,
p=13: 65+6=71, p=17: 102+7=109, p=19: 133+8=141, p=23: 184+9=193,
p=31: 341+12=353, each equal to Q_p.

### Not checked

The "lift half-rank" outputs of construct.py; the fixed-first-factor
hyperplane test; the lower bound sigma(Q_p) >= p (LB12 file, audited
earlier as item 24c-2).

### Verdict

second AI audit: no gap found (one MINOR completed; one remark).
