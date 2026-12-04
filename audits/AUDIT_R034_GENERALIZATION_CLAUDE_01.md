# Audit of proofs/R034_GENERALIZATION_CLAUDE_01.md (3312 lines; audited by sections)

## Pass 1, part 1: sections 1 to 4 (lines 1 to 104), 2026-12-04 (run 19)

- Audited blob: 0a61b7b6452ca66b7603232474e169c2e4893945 (HEAD at audit time d2566af), before the
  auditor revision appended in this run.
- Scope: header and sections 1 to 4, read line by line. Scripts read:
  experiments/a-strength/r351_gen.py, r351.c (section 4). Not read: r349,
  r350*.py.

### Findings

Section 1, Proposition (R035). OK. Expansion of AB re-derived; the
x-degree 0, 1, 2 parts of the orbit sum are Tr(PP'), sum_a x_a Tr(lambda_a
P + mu_a P'), sum_{a<a'} x_a x_a' Tr(lambda_a mu_a' + lambda_a' mu_a). g
has order p (shift 2 on w, p odd) and fixes the x_a, so Tr of anything is
invariant. T_a = Tr(y_0 z_a w_a) is correct. Converse: comparison of the
x-degree 0 and 1 parts. Both directions are complete.

Section 1, cost of corrections. dim I_2 = (9p-3)/2: OK (no pair of
variables is fixed by a nontrivial power of g since p is odd; confirmed by
machine for p = 3, 5, 7, 11). MINOR: the hypothesis of the "Hence" bound
is informal; precise version appended to the proof file (cover of F_p by
row sets each admitting a gadget; ceil(p/m) requires a near-tiling, true
for progressions by the row translation symmetry, not for arbitrary sets).

Section 2. Declared "not a proof". The displayed SAT gadget was checked
by hand and by machine: rows {0,1,2} at p = 5; the cubic junk
Tr(y4 z4 z0) + Tr(y3 z3 z4) cancels because the two monomials are in one
orbit. The rule "yz gives row gamma - beta, yw row delta - 2 beta, zw row
2 gamma - delta" is correct. The searches were not re-run.

Section 3. Interpretation, no claim.

Section 4. Conclusion OK as far as reproduced. MINOR: the table counts
enumerated tuples (repetitions and P' = 0 included), explained in the
appended note; the column "pairs" verified by the closed formula for all
three rows; coverage argument: every nonzero P' has a translate containing
an orbit representative, so the enumeration is complete.

### Tests

    python3 audits/scripts/audit_r034_claude_sec1_4.py 1 2
    python3 audits/scripts/audit_r034_claude_sec1_4.py 2 2
    (copy of r351_gen.py, r351.c in a scratch directory) ./r351 1 2 ; ./r351 2 2 ; ./r351 2 4

Outputs: invariant quadrics dim 12, 21, 30, 48 for p = 3, 5, 7, 11; section
2 gadget and LB34 gadget: 3 rows, expansion ok; 300 random valid pairs:
full expansion agrees with the criterion in all; (1,2): tuples 42750,
valid 2880, histogram 0/2080/760/40/0/0 (both implementations); (2,2):
tuples 3249000, valid 69450, histogram 45360/22050/1920/120/0/0 (both
implementations; with P' != 0: valid 26700, 13860/10800/1920/120);
r351 2 4: pairs 1465840500, valid 19621035, 19031680/583355/5600/400/0/0,
as in the table.

### Not checked

Table rows 1 and 3 of section 4 (author's program not re-run: about
3 x 10^9 tuples each); all searches of section 2.

### Verdict (sections 1 to 4)

second AI audit: no gap found (two MINOR notes appended to the proof file).

### For the next part

Sections 5 to 7 (lines 106 to 227: invariant model, problem (star), linear
lower bound), then 8 to 11 (five-row gadget with hand proof in section 10;
hub and spokes in section 11). The registry rows point to sections 13, 28,
30, 32 to 34; sections 33 and 34 (hand proofs of R050) deserve a run of
their own.
