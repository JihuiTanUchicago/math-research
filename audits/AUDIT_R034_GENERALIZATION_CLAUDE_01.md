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

## Pass 1, part 2: sections 5 to 11 (lines 106 to 434), 2026-12-04 (run 20)

- Audited blob: cc6278ade49134b33bd8ead955d5ff668494bdd6 (HEAD at audit time
  3ea667c), before the auditor revision appended in this run.
- Scope: sections 5 to 11 read line by line. Archived scripts r352.py
  (looked at, to compare the search design), r353_results.txt,
  r366_results.txt, r370_results.txt (read as data). Not read: r353.py,
  r362 to r370 .py. INVARIANT_LOWER_BOUND.md was opened only to compare
  the statement quoted in section 7 (it is item 26, not audited here).

### Findings

Section 5, invariant lift and the three blocks. OK. An orbit sum and a
correction xi E (xi in Lambda^2 X, E invariant) are H-invariant lifts. Q_p
has type xyzw, so only the blocks (XY|ZW), (XZ|YW), (XW|YZ) of the lift
contribute; each is an off-diagonal block of an alternating matrix of rank
2 sigma, so its flattening rank is at most 2 sigma; three blocks give the
factor 6.

Section 5, Fourier form. OK, re-derived: with v_r = sum_b zeta^{rb} y_b,
g v_r = zeta^{-r} v_r (zeta^{-2r} on w), the coefficient of
x_a v_{r2} v_{r3} v_{r4} in Q_p is zeta^{a(r2+r4)} on r2 + r3 + 2 r4 = 0
and 0 elsewhere (the sign of the exponent is a convention); an inverse
transform on the a axis gives delta_{c = r2+r4}. Block structure: in the
flattening (a, r2) x (r3, r4) the support r3 = -r2 - 2 r4 pairs each r2
with its own p columns, so T_12 is block diagonal in r2 with free p x p
blocks; same for T_14 (r4) and T_13 (r3 = line r2 + 2 r4 constant).
Equivalence with (star): S_l = column space of the block of the line l.
Trivial solutions (cost p^2) and trivial lower bound p: OK.
Remarks 2 and 3 of the appended revision (field of the identification;
the other three variable groups give the same problem).

Section 6, data. Reproduced for p = 3 and p = 5 (see tests). MINOR:
"per-line dimension 2/3, 3/5, <= 5/7 of p" is cost / p^2 (annotated).
The p = 7 and p = 11 SAT outcomes were not reproduced.

Section 6, Proposition (linear lower bound). OK. A solution writes
e_{i+j} = a_ij + b_ij, a_ij in U_i, b_ij in V_j; sum_j e_j (x) a_ij has
rank at most dim U_i, so E is a sum of sum dim U_i + sum dim V_j rank-one
tensors with e_i in slot one or e_j in slot two. Coordinate restriction
to I x J kills the terms with i outside I (j outside J). The restricted
tensor has third flattening of rank 2m - 1 since i + j takes 2m - 1
distinct values when 2m - 1 <= p. Each i lies in m intervals and t' is
free: factor pm. Arithmetic 2p^2/(p+1) = 2p - 2 + 2/(p+1): OK.

Section 6, heuristic. Declared not a theorem. The constants are right
(c x^2 - 2 c x + 1 = 0, x = 1 - sqrt(1 - 1/c)). The covariant claim is
proved in one line: apply X^{-i} to e_{i+j} in X^i U_0 + X^j V_0; then
U_0 + X^s V_0 contains every e_j, so dim U_0 + dim V_0 >= p. ("Character
twists" is not defined; not checked.)

Section 7. Quotation agrees with the statement of INVARIANT_LOWER_BOUND.md
(sigma^H >= p rho_p / 6 >= p^{1 + log_7 2} / 12).

Section 8. Data, declared not a proof; totals consistent (670 + 27449 +
54757 = 82876; 61 of 25393). Not re-run. The references to LB38, LB41,
R039 were not followed.

Section 9. Criterion for k products: same proof as section 1, OK. The
gadget is the case lambda = 3, gamma = 1 of section 10 (beta = -4/3,
c_1 = 8/3, c_2 = 4/3; at p = 7: 1, 5, 6, as printed). "Computed fact"
reproduced at all 43 primes. Consequence: the translation a -> a + 5t is
a symmetry of Q_p commuting with g; numbers 1798 / 1861 and 17212 / 19801
and the range of primes: OK.

Section 10, Proposition. OK. The table lists all nine products of an
x-term of one factor with a pure term of the other (A_1: 2 x 1, B_1:
1 x 1, A_2: 2 x 2, B_2: 2 x 1); every row index and both cancellations
were recomputed (c_1 - beta = lambda + 1, -lambda beta = lambda + 1;
c_2 + c/lambda = c, c + c/lambda = c_1). The cancelling monomials are
nonzero and distinct from the surviving ones under p not dividing
lambda (lambda^2 - 1); even without that the identity holds with
multiplicities. Corollary: R is a complete residue system mod 5 iff
lambda = 2, 3 mod 5 (residues 0, lambda - 1, lambda, lambda + 1 must be
distinct mod 5); gamma = 1 or 4 never collides with the other rows; the
condition 5T + lambda + 3 <= p is sufficient for no wrap-around; for
lambda = 3 one can take T = floor(p/5) because R + 5t is an interval.

Section 11. Z spoke: the five x-linear products recomputed, OK; S spoke:
multiplication of all indices by t is a symmetry of Q_p normalizing <g>
and fixing y_0, w_0, OK. Proposition R041: OK under its hypothesis (see
remark 4 of the appended revision). Numbers 92, 177, 332 and 103, 211,
355 and 61, 145, 265: OK.

### Tests

    gcc -O2 -o s57 audits/scripts/audit_r034_claude_sec5_7.c && ./s57
    gcc -O2 -o s57c audits/scripts/audit_r034_claude_sec5_7_three.c && ./s57c 1
    python3 audits/scripts/audit_r034_claude_sec5_7.py
    python3 audits/scripts/audit_r034_claude_sec8_11.py

Outputs:

    A two classes dims (1,1): u-tuples 28629151, solutions 0
    B two classes dims (1,2): solution after 8318036 random u-tuples
    B u: 8 4 2 1 16 ; B V: (6,9) (10,17) (12,18) (3,20) (5,24)
    three classes: U: 29 4 2 27 16  V: 6 17 18 20 24  W: 26 28 19 21 25, violated points 0
    1. Fourier form, p = 3 : mismatches 0 ; p = 5 : mismatches 0
    2. two classes, p = 3 q = 2 : subspaces 16 minimum 6 ; q = 4 : subspaces 44 minimum 6
       displayed solution for p = 3 valid: True
    3. both p = 5 solutions re-verified valid, cost 15 each
    4. interval inequalities violated on the (1,2) solution: 0
    section 10: triples (lambda, p, gamma) tested 3721 failures 0
    section 10: lambda = 3, gamma = 1, primes 5..199: failures 0
    section 10: negative controls (one index shifted, p = 13) accepted: 0
    section 9: printed factors at p = 7 give rows 0..4: True ; equal to the closed form: True
    section 9: criterion, primes 7..199 (43 primes): exceptions: []
       p = 7: product 1 alone [0, 1] product 2 alone [3, 4]
    section 11: random hub-and-spoke instances 216 failures 0 (largest number of spokes 29)
    section 11: perfect packing, lambda = 3: p = 11, 17 yes (gamma = 1); p = 23, 29 none

(Vectors of F_2^5 are written as integers, bit k = e_k.) The count 3721
equals the author's count for r367.py, obtained independently.

### Not checked

SAT data of section 6 for p = 7, 11; searches of sections 8 and 11; the
"character twists" clause; the cited results LB38, LB41, R039, R037.

### Verdict (sections 5 to 11)

second AI audit: no gap found (one MINOR wording note and three remarks
appended to the proof file).

### For the next part

Sections 12 to 14 (R042 full decompositions, R043 extra hubs and the
lambda = 2 comparison, R044 tiles and the 23/68 bound): section 12 claims
"full verified decompositions", so the corrections must actually be
expanded; the class Code and the functions gadget10, hub_spokes,
rows_by_criterion of audit_r034_claude_sec8_11.py can be reused.
