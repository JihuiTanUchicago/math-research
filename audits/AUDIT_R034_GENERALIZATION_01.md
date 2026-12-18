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

## Pass 2, 2026-12-18 (second AI audit, run 280, checklist item 25a)

Audited blob: 32cf93c (shallow clone, so the last commit touching the file cannot be
named; the file ends with the auditor revision of pass 1 and no research
commit exists after 2026-12-15). Scope: the whole file reread
(Steps 1 to 3 and the auditor revision). New angles: a second
implementation; every odd modulus, composite included; the boundary of the
hypothesis (even modulus); the count argument redone by hand; the "lift
half-rank" outputs, which pass 1 had not reproduced.

### By hand

- Identity (1): the three corrections rederived from the products
  (x_{r+2s} w')(x_r y_b + x_r y_{b-s}), x_r (y_b + y_{b+s}) x_{r+s} w'' and
  (x_{r+2s} w')(x_{r+s} w''), with the reindexing b -> b + s in one summand
  of each D and d = 2b + r + s in J. They are x_r x_{r+2s} D_{r+3s},
  x_r x_{r+s} D_r and x_{r+s} x_{r+2s} J as stated. The three code monomials
  have the labels (r, b+s), (r+s, b), (r+2s, b) with the correct z and w
  indices. OK.
- Count: p = 3k + e. Main products k p + p in both cases e = 1 (p monomial
  products (x y)(z w)) and e = 2 (two-row gadget). Pure factors D_h for
  h = 0, 3, ..., 3k: these k + 1 labels are distinct modulo p because
  3k < p; triple j uses D_{3j} and D_{3j+3}, the two-row remainder uses
  D_{3k}; one J. Hence k + 2 correction products, each (sum of x x) times
  (pure quadric). Total (k+1) p + k + 2. OK. Values 13, 25, 49, 71, 109,
  141, 193, 353 for p = 5, ..., 31 follow from the formula. OK.
- p = 3 remark (generic grouping gives 5): k = 1, e = 0, D_3 = D_0, so two
  corrections, 3 + 2 = 5. OK.

### Test

    python3 audits/scripts/audit_r034_gen_01_pass2.py      (4 s)

    n =  3 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n =  5 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n =  7 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n =  9 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 11 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 13 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 15 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 17 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 19 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 21 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 23 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 25 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 27 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 29 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 31 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n = 33 odd: identity (1) for all r, s != 0: True   two-row variant: True
    n =  4 even: identity (1) fails for 8 of 8 (r, s) with 2s != 0; two-row variant fails for 0 of 12
    n =  6 even: identity (1) fails for 24 of 24 (r, s) with 2s != 0; two-row variant fails for 0 of 30
    n =  8 even: identity (1) fails for 48 of 48 (r, s) with 2s != 0; two-row variant fails for 0 of 56
    n = 10 even: identity (1) fails for 80 of 80 (r, s) with 2s != 0; two-row variant fails for 0 of 90
    n =   5: main   10 corrections  3 total   13 formula True multiplies back True LB12 bound 13  factors independent True  lift half-rank 13
    n =   7: main   21 corrections  4 total   25 formula True multiplies back True LB12 bound 25  factors independent True  lift half-rank 25
    n =  11: main   44 corrections  5 total   49 formula True multiplies back True LB12 bound 61  factors independent True  lift half-rank 49
    n =  13: main   65 corrections  6 total   71 formula True multiplies back True LB12 bound 85  factors independent True  lift half-rank 71
    n =  17: main  102 corrections  7 total  109 formula True multiplies back True LB12 bound 145  factors independent True  lift half-rank 109
    n =  19: main  133 corrections  8 total  141 formula True multiplies back True LB12 bound 181  factors independent True  lift half-rank 141
    n =  23: main  184 corrections  9 total  193 formula True multiplies back True LB12 bound 265  factors independent True  lift half-rank 193
    n =  25: main  225 corrections 10 total  235 formula True multiplies back True LB12 bound 313  factors independent True  lift half-rank 235
    n =  29: main  290 corrections 11 total  301 formula True multiplies back True LB12 bound 421  factors independent True  lift half-rank 301
    n =  31: main  341 corrections 12 total  353 formula True multiplies back True LB12 bound 481  factors independent True  lift half-rank 353
    n =  35: main  420 corrections 13 total  433 formula True multiplies back True LB12 bound 613  factors independent True  lift half-rank None
    n =  37: main  481 corrections 14 total  495 formula True multiplies back True LB12 bound 685  factors independent True  lift half-rank None
    n =  41: main  574 corrections 15 total  589 formula True multiplies back True LB12 bound 841  factors independent True  lift half-rank None
    n =  43: main  645 corrections 16 total  661 formula True multiplies back True LB12 bound 925  factors independent True  lift half-rank None
    n =  47: main  752 corrections 17 total  769 formula True multiplies back True LB12 bound 1105  factors independent True  lift half-rank None
    n =  49: main  833 corrections 18 total  851 formula True multiplies back True LB12 bound 1201  factors independent True  lift half-rank None
    n =  53: main  954 corrections 19 total  973 formula True multiplies back True LB12 bound 1405  factors independent True  lift half-rank None
    n =  55: main 1045 corrections 20 total 1065 formula True multiplies back True LB12 bound 1513  factors independent True  lift half-rank None
    n =  59: main 1180 corrections 21 total 1201 formula True multiplies back True LB12 bound 1741  factors independent True  lift half-rank None
    n =  61: main 1281 corrections 22 total 1303 formula True multiplies back True LB12 bound 1861  factors independent True  lift half-rank None
    n = 101: main 3434 corrections 35 total 3469 formula True multiplies back True LB12 bound 5101  factors independent True  lift half-rank None
    FAILURES: []

Reading: identity (1) and the two-row variant hold for every odd modulus
3 <= n <= 33 and all r, s != 0. For even n identity (1) fails for every (r, s) with 2s != 0 (the
reindexing d = 2b + r + s in J is not a bijection), so the hypothesis "odd"
is used exactly there; the two-row variant, which has no J term, holds for
even n as well. The decomposition multiplies back to Q_n and has
(k+1) n + k + 2 products for every odd n = 3k + e, e in {1, 2}, from 5 to
61 and for n = 101. The lift half-rank equals the number of products for
n = 5, ..., 31 (the eight values of the text reproduced: 13, 25, 49, 71,
109, 141, 193, 353), and the 2t factors are linearly independent for all
n tested.

### Not checked

analysis.txt and the second (derived) witness of Step 1; the "preliminary
fixed-first-factor correction hyperplane test" (reported in the text as
inconclusive, no claim rests on it). Step 3 is interpretation, no
mathematical claim beyond p <= sigma(Q_p) <= min(...), whose lower bound p
is LB-phase material audited elsewhere.

### Verdict

second AI audit: no gap found (pass 2). File unchanged in this pass.
