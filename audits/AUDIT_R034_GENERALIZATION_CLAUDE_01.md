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

## Audit pass 3 (2026-12-04, run 21): sections 12 to 14 (R042, R043, R044)

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 7324541474
(before the auditor revision of this run; HEAD e2b1d73). Scope: sections
12, 13, 14, lines 436 to 567, read completely; sections 1 and 9 to 11
(audited in passes 1 and 2) re-read as the interface. The repository
scripts r371.py, r373.py, r374.py, r375.py, r376.py were NOT read; their
result files and the witness JSON files were used as data. r372.py (the
author's verifier, 15 lines) was read only after the auditor's verifier
was written, and was used once as a cross-check.

### Findings by statement

Section 12 (R042).
- The four-step recipe: OK. Step (2) is correct: the residual of
  x-degree two is sum over pairs a < a' of x_a x_a' N_aa' with N_aa'
  invariant (section 1), every orbit of pure pair monomials has size p,
  so the residual is a matrix (pairs) x (orbit classes) over F_2, and a
  matrix of rank r is a sum of r products (xi_k in Lambda^2 X) * (E_k
  invariant pure quadric). Each such product is a product of two
  quadrics, so it counts as one product for sigma.
- Table arithmetic (orbit products = (1 + m) p, safe count (9p - 3)/2,
  total = orbit products + r + p * uncovered, column (p^2 + 1)/2): all 15
  rows OK.
- Column "triples (max possible)": the maximum number of disjoint spoke
  triples in Z_p minus {0, gamma} is confirmed EXACTLY for all 15 primes
  by an exhaustive search of the auditor (multiplication by a unit
  permutes the triples, so gamma = 1 is no restriction): 23, 29, 41, 47,
  53 have no perfect packing, the others have one.
- Bounds 57, 121, 405 (p = 11, 17, 31): the stored witness files were
  parsed and multiplied out by the auditor's own verifier: every product
  is a product of two homogeneous quadrics, the number of products is as
  claimed, the sum equals Q_p; a control with one product dropped fails.
- Bounds 172, 254, 380, 563, 702, 736 (p = 19, 23, 29, 37, 41, 43; no
  witness stored): the auditor's own implementation of the construction
  gives totals 170, 251, 375, 554, 701, 734 with other packings (so the
  claimed values hold as upper bounds; verified at the level of the exact
  x-linear part by expansion plus the matrix identity for the corrections,
  see "Scope of the checks" below).
- Rows p = 47 to 61 ("not expanded"): one packing each by the auditor
  gives 898, 1118, 1253, 1410 (claimed 901, 1118, 1253, 1410); the
  x-linear part was expanded, the corrections counted by rank.
- MINOR (wording): "the true number of corrections is about 1.1p to
  1.25p" does not fit the table at p = 7 (4 = 0.57p) and p = 13
  (12 = 0.92p); for p >= 17 the ratios lie between 1.04 and 1.24.
  Annotated in the revision; nothing depends on it.
- Not checked: the sentence on the previous record 61 at p = 11 (LB12).

Section 13 (R043).
- Translated hub A = x_s z_s + y_0 z_s', B = x_s' w_s' + y_0 w_s: hand
  check OK (x_s y_0 z_s w_s is in row s, x_s' y_0 z_s' w_s' in row s',
  pure part y_0 z_s' * y_0 w_s = 0, the rest is x_s x_s' z_s w_s').
- Table arithmetic: OK in every row (lambda = 3 and lambda = 2; LB34
  column = p * ceil(p/3) + floor(p/3) + 2).
- Bounds 77, 152, 228 (p = 13, 19, 23): stored witnesses verified as
  above.
- Bounds 25, 347, 369, 519, 658, 691 (p = 7, 29, 31, 37, 41, 43): the
  auditor's own search over packings reproduces 25, 369, 691 and finds
  SMALLER totals 346, 518, 656 at p = 29, 37, 41 (and 151 at p = 19,
  already known from section 38). So the claimed values hold.
- lambda = 2 column (26, 56, 77, 134, 151, 228): reproduced (and 75 at
  p = 13); all above LB34, as the text says.
- By-product (not a defect): the three decompositions with 346, 518, 656
  products were expanded literally and are stored in audits/witnesses/;
  they are also accepted by the author's r372.py. They improve R043 and
  the lambda = 3 column of the section 38 table by 1, 1, 2. The auditor
  did not edit the registry or the manuscript.

Section 14 (R044).
- Translation a -> a + s: symmetry of Q_p, commutes with g: OK.
- Proposition: OK. Points checked: (a) spoke parameters are nonzero
  modulo p because t and v are differences of two elements of R and
  hi - lo < p; (b) rows of one copy distinct modulo p for the same
  reason; (c) the count p - JN <= N + hi - lo; (d) the hypothesis p > N
  is not needed: when hi - lo >= p no copy fits, J = 0 and the bound is
  the trivial p^2 <= (N + hi - lo) p. The constant is
  C = N + hi - lo + 9/2, and hi - lo depends on the integer
  representatives chosen, not only on N.
- "for all primes p" in the lambda = 3 display: for p = 2, 3 the code is
  degenerate and R041 is not available; the inequality is then the
  trivial one. No issue.
- Tiles: all nine listed tiles for lambda = 3 (N = 5 to 68, read from
  r375_l3.txt) verified directly: N = 2 + 3m and the N integers are
  distinct modulo N. Auditor's exhaustive search over all gamma for
  N = 5, 8, ..., 44: tiles exist exactly for N = 5, 8, 11, 17, 20, 32,
  44; none for N = 14, 23, 26, 29, 35, 38, 41, as stated. Non-existence
  for N = 47 to 65 (not claimed in the text) was not checked.
- Mechanism tested by direct expansion on four instances, including the
  largest tile: N = 8 at p = 61 (6 copies), N = 11 at p = 101 (7), N = 20
  at p = 197 (7), N = 68 at p = 307 (2 copies, 46 products per orbit):
  x-free part zero, x-linear part equal to the covered rows, rest of
  x-degree two. The correction ranks 15, 53, 71 of the text belong to the
  author's choice of representatives (3, 6, 5 copies) and were not
  reproduced; the auditor's instances give 34, 61, 115 (linear in the
  number of copies, as remark (ii) says).
- Remark (ii): types fixed by the translation (yy, zz, ww) and the term
  count per spoke (Z: two ww terms and two hub terms; S: one yy, two yz,
  one hub term): OK by hand.

### Scope of the checks

"Literal expansion" = every product of the final list multiplied out and
the sum compared with Q_p: done for the nine witness files above and for
the auditor's decompositions with p <= 23 and p = 29, 37, 41. For the
other auditor decompositions (p = 31, 43; section 12 values for p >= 29)
the orbit products were expanded and the residual was checked to be of
x-degree two and invariant; the corrections were then checked at the
level of the (pairs) x (classes) matrix (each row is the sum of the
tagged basis rows).

### Tests

    python3 audits/scripts/audit_r034_claude_sec12_14.py witness
    python3 audits/scripts/audit_r034_claude_sec12_14.py pack
    python3 audits/scripts/audit_r034_claude_sec12_14.py tiles
    python3 audits/scripts/audit_r034_claude_sec12_14.py build 3 400 7 11 13 17 19 23
    python3 audits/scripts/audit_r034_claude_sec12_14.py build 3 80 29 31 37
    python3 audits/scripts/audit_r034_claude_sec12_14.py build 3 300 31
    FULL=1 python3 audits/scripts/audit_r034_claude_sec12_14.py build 3 120 41
    python3 audits/scripts/audit_r034_claude_sec12_14.py build 3 120 43
    python3 audits/scripts/audit_r034_claude_sec12_14.py build 2 100
    (cd experiments/a-strength && python3 r372.py ../../audits/witnesses/*.json)

Outputs (shortened):

    witness_lam3_p11.json   57 products, sum equals Q_p: True; control: False
    witness_lam3_p17.json  121 True / False     witness_lam3_p31.json  405 True / False
    witness2_lam3_p13.json  77 True / False     witness2_lam3_p19.json 152 True / False
    witness2_lam3_p23.json 228 True / False
    auditor_lam3_p29_346.json 346 True / False  auditor_lam3_p37_518.json 518 True / False
    auditor_lam3_p41_656.json 656 True / False
    pack: p = 7 .. 61: packing with k triples found for k = 1, 3, 3, 5, 5, 6, 8, 9, 11, 12, 13, 14, 16, 19, 19;
          k + 1 triples: none (exhaustive) for p = 23, 29, 41, 47, 53; impossible by size otherwise
    tiles: exhaustive search N = 5 .. 44: exist for 5, 8, 11, 17, 20, 32, 44; none for 14, 23, 26, 29, 35, 38, 41
           N 8 at p 61: 6 copies, 48 rows, True, rank 34;  N 11 at p 101: 7 copies, 77 rows, True, rank 61
           N 20 at p 197: 7 copies, 140 rows, True, rank 115;  N 68 at p 307: 2 copies, 136 rows, True
    build, lambda 3, section 13 construction (claimed): p 7: 25 (25); 11: 57 (57); 13: 77 (77); 17: 121 (121);
           19: 151 (152); 23: 228 (228); 29: 346 (347); 31: 369 (369); 37: 518 (519); 41: 656 (658); 43: 691 (691)
    build, lambda 3, section 12 construction (claimed): 7: 32 (32); 11: 57 (57); 13: 90 (90); 17: 121 (121);
           19: 170 (172); 23: 251 (254); 29: 375 (380); 31: 400 (405); 37: 554 (563); 41: 701 (702); 43: 734 (736)
    build, lambda 2 (claimed): 7: 26 (26); 11: 56 (56); 13: 75 (77); 17: 134 (134); 19: 151 (151); 23: 228 (228 with 400 tries)

The search is deterministic for a given prime and number of tries. An
earlier, differently seeded version of the script was used while
searching; the values above are those of the committed version.

### Verdict (sections 12 to 14)

second AI audit: no gap found (one MINOR wording note; three remarks
appended to the proof file).

### For the next part

Sections 15 to 27 (mostly data and negative results, F017 to F021;
section 16 is corrected by section 17: check that nothing later quotes
the six-row gadget of section 16 as a family; sections 26 and 27, the
line picture and the star lemma, are hand arguments). Then 28 to 34
(R045 to R050; sections 33, 34 are the hand proofs of R050 and need a run
of their own). The functions hub_spokes, corrections, decomposition and
the witness verifier of audit_r034_claude_sec12_14.py can be reused for
sections 28 to 38 (witness_r373_*, witness_r392_*, witness_r393_*).

## Audit pass 4 (2026-12-04, run 22): sections 15 to 27

Audited blob: 510ebe3cbc34a2df95b22800de427b60e996f736 of
proofs/R034_GENERALIZATION_CLAUDE_01.md (HEAD 626f592), lines 569 to 971,
read completely. Scope: the proposition of section 15, the two-product
gadget of sections 16 and 17, the data sections 18 to 25 (F017 to F021),
the line picture (26) and the star lemma (27). Repository scripts read:
r364.py (header and interface), r377.py, r379.py, r384.py, r385.py,
r386.py (to compare enumeration conventions). Not read: r378, r380, r381,
r382, r383, r387, r388.

### Findings by statement

- Section 15, proposition (rows <= monomials): OK. The span is generated
  by single orbit sums Tr(v m), all orbits have size p, distinct orbit
  sums are independent, and T_a is one orbit sum, so T_a is in the span
  iff it is one of the generators. The row formulas were rederived
  (for z_j w_k: lambda j - k = (lambda - 1) a). Random test: 3600
  instances, k = 1..3 products, pure parts with same-group monomials
  allowed, no violation.
- Section 15, table (r377.py): not reproduced independently. The line
  lambda = 3, shape 3+1 was re-run with the author's script: 33760 /
  33862 / 1244 / 14 as stated. Conjecture (<= 3k rows): stated as a
  conjecture, no proof claimed.
- Section 16: Tr(P_1P_1' + P_2P_2') = 0 checked by hand and by machine
  (and Tr(P_1P_1') != 0). Rows of the six monomials rederived: 0, -9/2,
  -17/8, 3/2, 3, -3/2. Normal-form enumeration over (c, e, g), e != 0,
  reproduced exactly: p = 7: {2: 94, 3: 121, 4: 71, 5: 7, 6: 1}, six rows
  at (4,6,6); p = 11: {2: 568, 3: 487, 4: 141, 5: 13, 6: 1} at (6,7,10);
  p = 13: {2: 1058, 3: 796, 4: 150, 5: 22, 6: 2} at (7,1,4), (7,1,12).
  No six rows for lambda = 2 (p = 11, 13) and lambda = 4 (p = 11): OK.
  The tiling paragraph is moot after section 17.
- Section 17: ERROR (data statement, no consequence). "for every prime
  19 <= p <= 199 exactly the four rows {0, 3, 3/2, -3/2}" fails at
  p = 29: five rows [0, 3, 10, 13, 16]. Counterexample confirmed with
  the author's own checker:
  run(29, 3, [("z0w0", "y15w26 + z0w26"), ("z1w0", "y28w0 + y16w3")])
  returns ([0, 3, 10, 13, 16], True). The other claims are correct: six
  rows at 7, 11, 13; five at 17 (but there e = 0, a degenerate triple
  not among the 4624); four rows at the 41 other primes; histogram at
  p = 17 {2: 2841, 3: 1505, 4: 261, 5: 17} reproduced. Later sections
  (85 to 94) and papers/upper_bounds_Qp.tex speak of six-row pairs as
  small-prime coincidences: nothing quotes section 16 as a family.
- Sections 18, 19, 21: SAT runs with result UNKNOWN; the text itself
  says they carry no information. Counts 969 = 4845/5 and 973 = 968 + 5
  checked by hand; "(1,2,3,0) fixes w" checked. Variable counts not
  checked.
- Section 20: MINOR wording ("pure orbits cannot work" against the row
  k = 5, e = 0 of section 19; no proof for fewer than p orbits). The SAT
  rows were not re-run (no solver); the 15-product witness is covered by
  the check of section 22.
- Section 22: OK. The witness file has 15 products with sum Q_5; the
  three displayed products have 11 monomials, their expansions are as
  stated (junk x1x3y1z3 twice), and the orbit sum under
  h = (x+1, y+1, z+2, w+3) is Q_5.
- Section 23: MINOR misprint (333 015 products at p = 5, not 332 815).
  Reproduced: p = 5: (1,0) 2220, (1,1) 30420, (2,1) 720, (2,2) 1080,
  rest (0,0) 75, (0,2) 360, (1,2) 126000, (1,3) 172140; p = 7, lambda 2
  and 3: (1,0) 4452, (1,1) 91098, (2,1) 1512, (2,2) 3780, total
  1 802 829. Maximum two diagonals, never two without junk. The
  deductions (every covering product has a pair m_1m_3 in Q_p up to
  relabelling; two products cover at most 4 of 7 diagonals) follow.
- Section 24: p = 7, lambda = 2 reproduced with the same convention
  (898 338 products; junk <= 2: (1,0) 210, (1,2) 4914; three diagonals
  need at least 3 junk classes). p = 7 lambda = 3 and p = 11: not re-run.
- Section 25: MINOR, scope. See item 4 of the Auditor revision. The
  auditor's enumeration with the convention of r386.py and WITHOUT its
  gating gives 107 472 (p = 7) and 745 992 (p = 11, both lambda); minus
  the gated 66 and 114 this is exactly 107 406 and 745 878. Histograms
  of rows 2 and 3 agree in every case. The author's script was re-run at
  p = 7, lambda = 2 (107406, as archived).
- Section 26: OK. Invariant plane, lines, slopes rederived by hand;
  harmonic iff lambda in {-1, 2, 1/2}: the cross ratio of 0, infinity,
  1, lambda. Machine: invariants constant on orbits and injective on
  classes, p^2 points, each line has p points and meets the diagonal
  exactly at row(m) (p = 5, 7, 11; lambda = 2, 3).
- Section 27: OK, with the remark of item 5 (unstated reasons for two
  exclusions in the support bound). All six rows of the star table
  rederived by hand. The "case analysis" is declared unfinished by the
  text; nothing is claimed.

### Tests

    S=audits/scripts/audit_r034_claude_sec15_27.py
    python3 $S prop15 ; python3 $S gadget16 ; python3 $S witness22 ; python3 $S lines26
    for a in "7 3" "11 3" "13 3" "11 2" "13 2" "11 4" "17 3"; do python3 $S enum16 $a; done
    python3 $S diag23 5 2 ; python3 $S diag23 7 2 ; python3 $S diag23 7 3 ; python3 $S diag24 7 2
    python3 $S enum25 7 2 ; python3 $S enum25 7 3 ; python3 $S enum25 5 2 ; python3 $S enum25 11 3 ; python3 $S enum25 11 2   (minutes)

Outputs (shortened):

    prop15: random instances 3600 violations: 0 | covered rows {0: 1235, 1: 1085, 2: 634, 3: 346, 4: 206, 5: 94}
    gadget16: rows covered 6: primes [7, 11, 13]; 5: [17, 29]; 4, equal to {0,3,3/2,-3/2}: all other primes < 200
    witness22: products 15 sum equals Q_5: True; displayed three products, orbit sum under h equals Q_5: True
    lines26: all True for p = 5, 7, 11 and lambda = 2, 3
    star27: P one monomial, P' = y0z0: absorbed coordinate subspace of a group of m has dimension <= 2 (p = 5, 7)
    enum25 p 7 lambda 2: r386 convention 107472 {1: 106728, 2: 696, 3: 48}; gated 66 {1: 66}; all connected 107478 {1: 106734, 2: 696, 3: 48}
    enum25 p 7 lambda 3: 107472 {1: 106680, 2: 792}; gated 66; all connected 107478 {1: 106686, 2: 792}
    enum25 p 11 lambda 3: 745992 {1: 744672, 2: 1320}; gated 114; all connected 745998 {1: 744678, 2: 1320}
    enum25 p 11 lambda 2: 745992 {1: 744752, 2: 1160, 3: 80}; gated 114 {1: 114}; all connected 745998 {1: 744758, 2: 1160, 3: 80}
    enum25 p 5 lambda 2: 24324 {1: 23828, 2: 464, 3: 32}; gated 42; all connected 24330

### Not checked

SAT runs (sections 18 to 22); r378.py (random search of section 16);
the exact expansion "verified True" of the six-row gadgets beyond the
criterion (the criterion is the proposition of section 1, audited in
pass 1); r380.py; the 3000 and 2000 random instances of r387.py, r388.py
(replaced by the exhaustive test lines26); references to the owner's
LB38, LB41.

### Verdict (sections 15 to 27)

second AI audit: no gap found in the hand arguments; one ERROR in a data
statement of section 17 (p = 29), annotated, without consequence; three
MINOR points annotated.

### For the next part

Sections 28 to 32 (R045 to R049: witnesses witness_r373_*, witness_r392_*,
witness_r393_*; reuse the verifier of audit_r034_claude_sec12_14.py), then
33 and 34 (hand proofs of R050) in a run of their own. Class XFix of
audit_r034_claude_sec15_27.py (criterion with integer variables, rows,
trace_zero, row_of) is faster than the earlier helpers and can be reused
for sections 40 to 116 (single-product theory: enum25 enumerates all
connected configurations and can be extended to |P'| = 2).

## Audit pass 5 (2026-12-04, run 23): sections 28 to 32 (R045 to R049)

Audited text: proofs/R034_GENERALIZATION_CLAUDE_01.md, lines 988 to 1191
of blob 9420007798 (repository HEAD 732f13b; last commit touching the file:
46eb878, the auditor's own run 22). Scope: every sentence of sections 28
to 32 read; the hand arguments (two paragraphs) checked; every stored
witness multiplied out; every data statement that needs no SAT solver
recomputed with an independent script. Registry rows R045 to R049 read.

### Findings by statement

- Section 28, "Corrections of LB34 are optimal for LB34's own linear
  parts" (flattening rank 3, 4, 5, 6, 7, 8, 9 for p = 5 to 23): OK,
  reproduced with an own implementation of LB34 (also p = 19: 8).
- Section 28, "Freedom" (kernel K, residual formula, corrections = rank
  of the flattening): OK. Derivation written out in the Auditor revision,
  item 1. Tested: 20 random kernel changes per prime keep the residual of
  x-degree exactly two.
- Section 28, table: dim K = 12, 37, 37, 76, 129 reproduced; the blank
  entry at p = 13 is 83 (MINOR, annotated). The equal values at p = 7 and
  11 are not a misprint. Search statistics not reproducible.
- R045: OK. Witness verified (48 products, 4 complete orbits with LB34's
  pure parts, 4 corrections).
- Section 29, table and R046: OK for the witness (56 products). Search
  runs not reproducible.
- Section 29, analysis of the p = 11 gain: LB34's chain is as stated;
  the rows changed (0, 1, 3, 6, 7, 8, 9, 10) are as stated. ERROR in the
  description of the witness's corrections: the stored file has
  x-quadrics (6,8)+(9,10) [D_9], (3,5)+(6,7) [D_6],
  (0,10)+(1,2)+(4,5)+(7,8) [J], and a new one with the ten pairs (0,2),
  (0,9), (1,2), (2,3), (2,6), (2,7), (2,8), (2,9), (2,10), (3,4). The
  text puts (0,10) in the new correction and calls the other three
  LB34's. The eleven-pair quadric of the text differs from the stored one
  by (0,10), which is not in the span of the four stored quadrics, so no
  change of basis reconciles them (the text may describe the second-seed
  witness, which is not in the repository). No consequence. Annotated.
- Section 30, encoding: OK (invariant classes suffice; class coefficient
  correct, see Auditor revision item 1). MINOR: "UNSAT means none exists
  with these pure parts" holds for orbit products plus corrections of the
  shape xi.E only. Annotated.
- R047, R048: OK. Five witnesses verified (24, 24, 70; 108, 76), plus
  the rows01 file at p = 13 (only rows 0, 1 differ from LB34).
- Section 31, "which rows must move": the SAT (existence) part is
  witnessed only for p = 13; all UNSAT parts not reproducible here.
- R049: OK. Witness verified for each of the eleven primes (p = 11 via
  the R045 file) and for lambda = 3, p = 17 (120). MINOR: the file
  pattern names a p = 11 file that does not exist; the stored p = 7 and
  p = 17 files do not respect the row sets of the table. Annotated.
- Section 32, "Toward a proof": kernel statements OK by hand
  (y_u P = w_v P' = y_u z_{u+1} w_v; w_d z_c w_d = 0; P' = 0). The four
  changes were located in LB34 (triple r = 0, monomial row a = p - 1,
  e = 0) and the rank drop confirmed for p = 7, 13, 19, 31; unique among
  all triples and shifts. "Three monomials is UNSAT at p = 7": not
  reproducible.

### Tests

    S=audits/scripts/audit_r034_claude_sec28_32.py
    python3 $S witness ; python3 $S lb34 ; python3 $S four 7 13 19 31      (seconds)

Outputs (shortened):

    witness_r391_lam2_p11_48.json | R045 | products 48 (claimed 48) | expansion equals Q_p: True | orbit products 44 = 4 x p, closed under g: True | corrections 4 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 1, 3, 6, 7, 8, 9, 10] | changed monomials per orbit: 17.0
    witness_r392_lam3_p11_56.json | R046 | products 56 (claimed 56) | expansion equals Q_p: True | orbit products 44 = 4 x p, closed under g: True | corrections 12
    witness_r393_lam2_p7_24.json | R047 | products 24 (claimed 24) | expansion equals Q_p: True | orbit products 21 = 3 x p, closed under g: True | corrections 3 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 1, 3, 5, 6] | changed monomials per orbit: 43.0
    witness_r393_lam3_p7_24.json | R047 | products 24 (claimed 24) | expansion equals Q_p: True | orbit products 21 = 3 x p, closed under g: True | corrections 3
    witness_r393_lam2_p13_70.json | R047 | products 70 (claimed 70) | expansion equals Q_p: True | orbit products 65 = 5 x p, closed under g: True | corrections 5 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 1, 9] | changed monomials per orbit: 8.0
    witness_r393_lam2_p17_108.json | R048 | products 108 (claimed 108) | expansion equals Q_p: True | orbit products 102 = 6 x p, closed under g: True | corrections 6 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 2, 3, 15] | changed monomials per orbit: 9.0
    witness_r393_lam3_p13_76.json | R048 | products 76 (claimed 76) | expansion equals Q_p: True | orbit products 65 = 5 x p, closed under g: True | corrections 11
    witness_r393_lam2_p13_70_rows01.json | R048 | products 70 (claimed 70) | expansion equals Q_p: True | orbit products 65 = 5 x p, closed under g: True | corrections 5 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 1] | changed monomials per orbit: 6.0 | inside the stated rows [0, 1]: True
    witness_r393_lam2_p19_140.json | R049 | products 140 (claimed 140) | expansion equals Q_p: True | orbit products 133 = 7 x p, closed under g: True | corrections 7 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 1] | changed monomials per orbit: 37.0 | inside the stated rows [0, 1]: True
    witness_r393_lam2_p23_192.json | R049 | products 192 (claimed 192) | expansion equals Q_p: True | orbit products 184 = 8 x p, closed under g: True | corrections 8 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 3, 21] | changed monomials per orbit: 9.0 | inside the stated rows [0, 3, 21]: True
    witness_r393_lam2_p29_300.json | R049 | products 300 (claimed 300) | expansion equals Q_p: True | orbit products 290 = 10 x p, closed under g: True | corrections 10 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 3, 27] | changed monomials per orbit: 9.0 | inside the stated rows [0, 3, 27]: True
    witness_r393_lam2_p31_352.json | R049 | products 352 (claimed 352) | expansion equals Q_p: True | orbit products 341 = 11 x p, closed under g: True | corrections 11 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 1] | changed monomials per orbit: 6.0 | inside the stated rows [0, 1]: True
    witness_r393_lam2_p37_494.json | R049 | products 494 (claimed 494) | expansion equals Q_p: True | orbit products 481 = 13 x p, closed under g: True | corrections 13 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 1] | changed monomials per orbit: 9.0 | inside the stated rows [0, 1]: True
    witness_r393_lam2_p41_588.json | R049 | products 588 (claimed 588) | expansion equals Q_p: True | orbit products 574 = 14 x p, closed under g: True | corrections 14 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 3, 39] | changed monomials per orbit: 9.0 | inside the stated rows [0, 3, 39]: True
    witness_r393_lam2_p43_660.json | R049 | products 660 (claimed 660) | expansion equals Q_p: True | orbit products 645 = 15 x p, closed under g: True | corrections 15 | pure parts equal LB34: True | rows whose linear parts differ from LB34: [0, 1] | changed monomials per orbit: 9.0 | inside the stated rows [0, 1]: True
    witness_r393_lam3_p17_120.json | R049 | products 120 (claimed 120) | expansion equals Q_p: True | orbit products 102 = 6 x p, closed under g: True | corrections 18
    witness_r393_lam2_p11_48.json : FILE NOT IN THE REPOSITORY (R049 (file name pattern of section 32))
    lb34: p 5: rank 3, dim K 12 | p 7: 4, 37 | p 11: 5, 37 | p 13: 6, 83 | p 17: 7, 76 | p 19: 8, 143 | p 23: 9, 129
          (each: LB34 expands to Q_p True; residual terms not of x-degree 2: 0; 20 random kernel changes keep x-degree 2: True)
          chain at p = 11: D_0 (0,1) | D_3 (0,2)+(3,4) | D_6 (3,5)+(6,7) | D_9 (6,8)+(9,10) | J (1,2)+(4,5)+(7,8)
    four: p 7: 14 candidates, only (j, e) = (0, 0), rank 3 | p 13: 52, only (0, 0), rank 5 | p 19: 114, only (0, 0), rank 7 | p 31: 310, only (0, 0), rank 11
    negative controls of the verifier (one term deleted; one product dropped): expansion equals Q_p False, False

### Not checked

Every UNSAT and UNKNOWN line (no SAT solver here: pycryptosat, pysat and
solver binaries are absent); the local searches of sections 28, 29 (step
counts, times, restricted-row searches); `r393_round379_verification.txt`
was replaced by the own verifier. The smallest UNSAT statement (p = 5,
r = 1: 5 rows, dim K = 12) is within reach of an exhaustive C program and
was not attempted for lack of time.

### Verdict (sections 28 to 32)

second AI audit: no gap found. R045 to R049 are upper bounds with stored
witnesses, all verified. One inaccurate description (section 29) and
three MINOR points annotated.

### For the next part

Sections 33 and 34 (hand proofs of R050, LB34 minus one for all primes).
Mode 'four' of audit_r034_claude_sec28_32.py already implements the
p = 1 mod 3 change (triple r = 0, row a = p - 1, e = 0) on an own LB34;
function lb34 returns the orbit products in the order (triple j, b), then
the remainder block, and flatten_rank gives the residual rank: test the
closed form of section 33 for many primes with it, then read the proof.
For p = 2 mod 3 compare with the stored witnesses at p = 23, 29, 41 (9
changed monomials per orbit, rows 0, 3, p - 2).

## Audit pass 6 (2026-12-04, run 23): sections 33, 34 (R050)

Audited text: sections 33 and 34 of
proofs/R034_GENERALIZATION_CLAUDE_01.md as of commit a54418b (the
auditor's commit of pass 5; the two sections are unchanged since the
research session wrote them). Scope: both proofs redone by hand, term by
term, before running anything; then the constructions expanded.

### Findings by statement

- Section 33, description of LB34 and of its correction chain: OK
  (R_01(r) = D_r, R_02(r) = D_{r+3}, R_12 = J in the notation of
  R034_GENERALIZATION_01.md; k + 2 corrections; the end (x_0 x_1) R_01(0)
  is alone because -3 is not a triple start and D_h = D_h' only for
  h = h').
- Theorem R050, p = 1 mod 3: OK. Triple r = 0: alpha B leaves
  x_0 y_b (x_1 w_{2b+1} + z_{b+1} w_{2b+2}), A beta leaves
  x_0 w_{2b+2} y_b z_{b+1}, alpha beta = 0; monomial row: alpha B = 0
  (w twice), A beta = 0 (y_b twice), alpha beta = x_0 x_1 y_b w_{3k+2b},
  3k = -1. Sum = x_0 x_1 R_01(0). The new factors are quadratic forms.
- Section 33, totals 24, 70, 140, 352, 494, 660, 1302, 1564: OK
  ((k+1)(p+1)).
- Section 33, closed form for p = 2 mod 3 and its description (eight
  monomials, four further pair blocks of p monomials each): OK, consistent
  with section 34.
- Theorem of section 34, p = 2 mod 3: OK. Triple r = 3 as in section 33
  with r = 3 (x_3 x_4 T_4). Triple r = 0: A', B' as displayed; the three
  terms of A' beta and five of alpha B' are right; yyz terms cancel after
  b -> b - 1; remainder x_0 x_2 T_4 + x_0 x_1 (T_1 + T_{-1}) + x_0 row_0.
  Two-row triple: A beta = 0, alpha beta cancels the first term of
  alpha B, remainder x_0 x_{p-2} T_2 + x_0 x_{p-1} R_12 + x_0 row_0
  (2b runs through F_p). Total Delta as stated; merging as stated; k + 1
  corrections. Hypothesis p >= 11 is what makes the triples 0, 3 and
  p - 2 three different products.
- Final statement for every prime p >= 5: OK (p = 5 by the stored
  12-product witness, verified).

No MINOR, GAP or ERROR.

### Tests

    python3 audits/scripts/audit_r034_claude_sec33_34.py 100      (one second)

Output:

    n = 1 mod 3: decomposition equals Q_n with (k+1)n + k+1 products, change of the orbit products equals the stated Delta:
       primes: [7, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97]
       odd composites: [25, 49, 55, 85, 91]
    n = 2 mod 3: decomposition equals Q_n with (k+1)n + k+1 products, change of the orbit products equals the stated Delta:
       primes: [11, 17, 23, 29, 41, 47, 53, 59, 71, 83, 89]
       odd composites: [35, 65, 77, 95]
    failures: []
    totals: {7: 24, 13: 70, 19: 140, 31: 352, 37: 494, 43: 660, 61: 1302, 67: 1564}
    witness_r393_lam3_p19_151.json | p 19 lambda 3 | products 151 (claimed 151) | expansion equals Q_p: True | all factors quadratic: True
    witness_r382_lam2_p5_s01_12.json | p 5 lambda 2 | products 12 (claimed 12) | expansion equals Q_p: True | all factors quadratic: True

### Not checked

"Six or fewer changed monomials UNSAT at p = 11" (no SAT solver);
r394.py and its logs (replaced by the own construction).

### Verdict (sections 33, 34)

second AI audit: no gap found.

### For the next part

Sections 35 to 39 (R051, R052: explicit corrections for the five-row
gadget and for hub-and-spoke tiles, lambda = 3; table of section 38; F022).
Reuse class Code / hub_spokes of audit_r034_claude_sec8_11.py and
sec12_14.py for the gadgets and Ctx / expand / flatten_rank of
audit_r034_claude_sec28_32.py (lambda is a parameter of Ctx) for the
expansions.


## Audit pass 2026-12-04 (run 24): sections 35 to 39 (R051, R052, table, F022)

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 403e36d309
(HEAD d952eb7), lines 1350 to 1480. Read completely. Sections 9, 10, 11,
14 (definitions of the gadget, hub, spokes, tiles; audited in runs 20, 21)
were re-read for the interface.

### Findings by statement

- Section 35, Theorem R051. Restated: with T = floor(p/5) translated
  copies of the five-row gadget (lambda = 3, gamma = 1) and the other rows
  monomial, the x-degree-two residual is a sum of at most 4T + 1 products.
  Checked: the x-terms of the four factors are as listed (from the closed
  form of section 10 with c = 2, beta = -4/3, c_1 = 8/3, c_2 = 4/3); the
  products x-term times x-term give exactly the five blocks (0,1), (1,2),
  (2,3), (2,4), (3,4) (the sixth, x_4 z_{c_1} x_4 z_{c_2}, is zero);
  different copies are different products, so there are no blocks between
  copies; the translation fixes y, hence Tr(y_0 y_{-1}) is the same for
  all copies. Count 2pT + (p mod 5)p + 4T + 1. OK. Remark: the statement
  also holds for p = 5 (value 15, of no interest). The same argument
  holds verbatim for lambda = 2 with gamma = 4 (tested).
- Section 36: pointer to the manuscript; the two formulas in
  papers/upper_bounds_Qp.tex (lines 21, 22, 129, 157) agree with R051,
  R052. The manuscript itself is not audited here (new checklist item 29).
- Section 37, residual of one hub-and-spoke system. Rederived from the
  factors of section 11: hub (0, gamma); per Z-spoke two blocks with
  gamma (from the hub additions) and two ww blocks; per S-spoke one block
  with gamma, one yy block, two yz blocks. Total 1 + 4 m_Z + 4 m_S. OK.
- Lemma (invariance of Tr(y_i y_j), Tr(w_i w_j) under a -> a + s). OK
  (lambda invertible mod p is what is used for w).
- Theorem R052. J = floor((p - 1 - w)/N) + 1 is the number of copies
  with -lo + (J-1)N + hi <= p - 1; rows of different copies are distinct
  integers in [0, p) (section 14); within a copy the rows are distinct
  mod p because p > w. Count as stated. OK. "The tile with N = 5 is
  R051": J = floor(p/5), formula identical. OK.
- Table of tiles: m_Z, m_S, per copy / shared, leading coefficient
  recomputed; windows 4, 18, 31, 40, 57, 228 reproduced by an own
  normalization of the tiles of r396.py and of r375_l3.txt (N = 68:
  17 Z-spokes, 5 S-spokes). OK.
- Bound 23/68 p^2 + 320 p + 39 (p > 228): the three inequalities are
  correct; actually p - NJ <= w (not only w + N) and the linear
  coefficient is below 151 for every prime 229 <= p < 20000 (computed);
  320 is a valid, generous constant. OK.
- Quoted checks: p = 61, N = 8: 1925 = formula; p = 71: 2591 against
  2595: the formula value 2595 is reproduced; my construction with the
  displayed corrections has 39 corrections of which 35 distinct quadrics,
  which explains 2591 (the author merges equal quadrics). OK.
- Section 38, table: columns R050 = (floor(p/3)+1)(p+1), R051 formula and
  (p^2+1)/2 recomputed, all 16 rows correct. Column "lambda = 3 best
  explicit": p = 47 to 67 verified from the five stored witnesses
  (850, 1065, 1253, 1350, 1597 products, expansion equals Q_p); p <= 43
  come from R043 (section 13: 228, 347, 369, 519, 658, 691) and sections
  29 to 32 (24, 56, 76, 120, 151), all verified in earlier passes.
  MINOR (wording): "All other entries as in sections 30 to 35" should
  include section 13. Remark: the auditor's by-products of run 21 are one
  or two smaller at p = 29, 37, 41 (346, 518, 656; audits/witnesses/).
- Sections 37 (last paragraph), 38 (last paragraph), 39: reports of SAT
  runs (UNSAT / UNKNOWN / timings). They are stated as data, no theorem
  depends on them. NOT reproduced (no SAT solver in the audit
  environment). The conclusion of section 39 ("stays open") claims nothing.

No GAP, no ERROR. One MINOR (wording).

### Tests

Script audits/scripts/audit_r034_claude_sec35_39.py (own typing of the
factors from sections 10, 11 and of the corrections from the block list
of section 37; the corrections are NOT read off the residual; nothing
imported from r370.py, r395.py, r396.py).

    python3 audits/scripts/audit_r034_claude_sec35_39.py r051      (1.5 s)
    python3 audits/scripts/audit_r034_claude_sec35_39.py random 300 (2 s)
    python3 audits/scripts/audit_r034_claude_sec35_39.py tiles     (18 s)
    python3 audits/scripts/audit_r034_claude_sec35_39.py table     (0.2 s)

Output (abridged where marked):

    lambda 3 p 7 total 33 corrections 5 distinct quadrics 4
    lambda 3 p 11 total 64 corrections 9 distinct quadrics 8
    lambda 3 p 43 total 850 corrections 33 distinct quadrics 33
    lambda 3 p 61 total 1574 corrections 49 distinct quadrics 49
    lambda 3 : orbit products + the 4T+1 displayed corrections = covered rows of Q_p, total = R051 formula, primes: [5, 7, 11, ..., 61, 67] failures: []
    lambda 2 : (same line) primes: [5, 7, 11, ..., 61, 67] failures: []
    negative control (one correction dropped, p = 31): equality False
    300 random systems (lambda 2..5, p < 60, random shift), residual = the 1 + 4 mZ + 4 mS blocks of section 37; failures: 0 | (mZ, mS) seen: [(0, 0), ..., (3, 1)]
    N  8 mZ,mS 2,0 window  18 | p  61 J 6 | orbit  1098 corrections  34 (distinct quadrics  34) | total   1925 formula   1925 | per copy/shared 5/4 | equality True
    N  8 mZ,mS 2,0 window  18 | p  71 J 7 | orbit  1491 corrections  39 (distinct quadrics  35) | total   2595 formula   2595 | per copy/shared 5/4 | equality True
    N 11 mZ,mS 2,1 window  31 | p  67 J 4 | orbit  1072 corrections  37 (distinct quadrics  31) | total   2650 formula   2650 | per copy/shared 8/5 | equality True
    N 17 mZ,mS 1,4 window  40 | p  59 J 2 | orbit   708 corrections  36 (distinct quadrics  33) | total   2219 formula   2219 | per copy/shared 15/6 | equality True
    N 20 mZ,mS 4,2 window  57 | p  79 J 2 | orbit  1106 corrections  40 (distinct quadrics  40) | total   4227 formula   4227 | per copy/shared 15/10 | equality True
    N 68 mZ,mS 17,5 window 228 | p 229 J 1 | orbit  5267 corrections  89 (distinct quadrics  86) | total  42225 formula  42225 | per copy/shared 50/39 | equality True
    N 68 mZ,mS 17,5 window 228 | p 307 J 2 | orbit 14122 corrections 139 (distinct quadrics 131) | total  66758 formula  66758 | per copy/shared 50/39 | equality True
    (17 tile lines in all: N = 8 at p = 19, 31, 41, 61, 71; N = 11 at 37, 61, 67; N = 17 at 41, 43, 59; N = 20 at 59, 61, 79; N = 68 at 229, 233, 307; all "equality True", total = formula)
    N = 68 bound 23/68 p^2 + 320 p + 39: violations for primes 229..20000: [] | largest (formula - 39 - 23/68 p^2)/p = 150.95
    table of section 38, columns R050, R051 formula, (p^2+1)/2: wrong rows: []
    witness p 47 lambda 3 | products 850 (table 850) | expansion equals Q_p: True | all factors quadratic: True
    (same for p = 53: 1065, 59: 1253, 61: 1350, 67: 1597)

New with respect to the author's checks: the corrections are the ones
displayed in the proof (the author's scripts group the residual, which
cannot detect a wrong block list); the tiles N = 17, 20 and 68 are
expanded (the author expanded N = 5, 8, 11 only); lambda = 2..5.

### Not checked

Every SAT statement of sections 37 to 39; r397.py; the manuscript beyond
the two formulas.

### Verdict (sections 35 to 39)

second AI audit: no gap found (R051, R052; given R040, R041, R044,
audited in runs 20, 21).

## Audit pass 2026-12-04 (run 24, second item): sections 40 to 43 (R053 to R056)

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 5cdad04b0e
(state after the first auditor revision of this run, commit fefab9c),
lines 1482 to 1712. Read completely; sections 1, 25 to 27
re-read for the definitions (criterion, line picture).

### Findings by statement

- Section 40, validity condition (sharing monomials, plus possibly one
  pair of non-sharing monomials with equal quartic class). OK: Tr(m m0) is
  zero or a single orbit class. For |P| = 3 the kinds are share3 and
  share1+pair only. OK.
- R053 (computational). Reproduced and extended, see Tests.
- Section 41, Lemma 1 (graph criterion). OK (the generators are unit
  vectors of grounded classes and edge vectors; standard fact over F2).
- Line picture. Coordinates, the three line types, intersection with the
  diagonal (needs lambda not 0, 1). OK.
- Case S, type(m0) = A. MINOR: "all three lines are distinct" is false
  when m2 is a translate of m1 (m1 = (u0, v1), m2 = (u2, v0)); conclusion
  unchanged (the common line is parallel to l(m0)). Annotated inline.
  Non-sharing alternative (m1, m2 = g^{+-c} m0): OK.
- Case S, type(m0) not A. OK (both must share s0; the lines l(m1), l(m2)
  are distinct, components are pairs; r1 covered only if r1 = r0).
- Case D. Degree of the leaves, profiles, component {r, N1(r), N2(r)},
  list of grounded yzw-vertices, grounding of the leaves: OK. Sub-cases
  type(m0) = {a,b}; (i); (ii): OK, including the computation
  a_t = g^c a0.
- Table of the six assignments: all twelve equations rederived from the
  coordinates (m0 = (s0, a0), m2 = (g^c s0, a0), m1 = (s0, b1)), and the
  six differences: lambda = 2, 2, 1/2, 1/2, -1, -1. OK.
- Theorem R054 and the example (lambda = 2, P' = y0z0, P = y1z0 + y0w1,
  rows 0, 1, -1: alpha = 0, sigma = 1, beta = 1). OK.
- Section 42, support lemma; lemma share1+pair; R055(a). OK.
  R055(b), heredity: reproduced (Tests).
- Section 43. Peeling lemma: OK. H_{u0}, H_{v0} = 0 modulo grounded: OK.
  Profiles and privacy of the U^2W, W^2U classes of a single gamma: OK.
  Cases (1,1), (1,2), (2,1): OK. Case (3,0): the conclusion (<= 2) is
  correct; the argument is terse; in fact the case gives 1 row (remark 2
  of the Auditor revision). Case (2,0): every peeling step rechecked
  (private W^2U for w outside {w1, w2}; H_{w1}, H_{w2} share one W^2U
  class; U^2W classes private except the pair at g^{+-c} u0, which is
  then peeled in two steps; exactly one v* survives, for X = alpha it is
  v1, for X = beta the v with [v X] grounded); two weight-two vectors of
  ungrounded points: OK, 1 row. Case (0,0): OK (with two equal lines the
  third line still carries one point per generator). Case (1,0): MINOR,
  two missing lines (why H_{w_gamma} is unusable for beta beta; why a
  single H_v suffices for alpha beta), supplied in the Auditor revision;
  the conditions v1 = g^e v0 and v1 = g^{-2e} v0 rederived with the
  V^2U classes written as pairs (two stars with centres k1 and -e); the
  exceptional relation for k1 = -e (sum over all v) noted, harmless.
  3e = 0 excluded by p >= 5. Identification with R054 case (ii) for
  gamma + beta: OK.
- Theorem R056 and the check by kinds: OK; kinds table reproduced.

No GAP, no ERROR. Two MINOR (one false intermediate sentence with
unchanged conclusion; two missing lines), fixed by annotation.

### Tests

Script audits/scripts/audit_r034_claude_sec40_43.py: literal row
criterion (F2 elimination on orbit classes computed by brute-force
canonical forms), all valid P with |P| <= 3, m0 in P allowed.

    python3 audits/scripts/audit_r034_claude_sec40_43.py 5 full          (0.6 s)
    python3 audits/scripts/audit_r034_claude_sec40_43.py 7 full          (m0: all 3p monomials)
    python3 audits/scripts/audit_r034_claude_sec40_43.py 11 ; ... 13 ; ... 17     (all lambda)
    python3 audits/scripts/audit_r034_claude_sec40_43.py 19 2 3 10 18
    python3 audits/scripts/audit_r034_claude_sec40_43.py 23 2 3 12 22
    python3 audits/scripts/audit_r034_claude_sec40_43.py 29 3 ; ... 31 3          (7 minutes in all)

The script asserts the bounds (it aborts on a violation); none occurred.
Sample output:

    p 23 lambda 3
        s=1              rows -> number of products: {1: 9, 2: 264}
        s=2 share2       rows -> number of products: {1: 11625, 2: 660}
        s=2 pair         rows -> number of products: {1: 33}
        s=3 share3       rows -> number of products: {1: 363531, 2: 924}
        s=3 share1+pair  rows -> number of products: (maximum 2 in all cases)
        share3 products with >= 2 rows not hereditary: 0 | three-row share3 products without a three-row pair: 0
    p 23 lambda 2 (harmonic)
        s=2 share2       rows -> number of products: {1: 11669, 2: 572, 3: 44}
        s=3 share3       rows -> number of products: {1: 363619, 2: 748, 3: 88}
    p 7 lambda 2: example of three rows with |P| = 2: m0 = y0z0 P = y0z1 + z0w1 rows [0, 1, 6]

Summary over the 50 cases with p >= 7 (three representatives of m0,
products with m0 in P removed, counts divided by p - 1):

    32 non-harmonic cases: two-row |P|=1: 12 | |P|=2: two-row 18, three-row 0 | share3: two-row 24, three-row 0
    18 harmonic cases:     two-row |P|=1: 12 | |P|=2: two-row 14, three-row 2 | share3: two-row 20, three-row 2
    maxima by kinds: identical in all 32 (resp. 18) cases; 3 only for {alpha, beta, gamma}, {alpha, beta, delta} (harmonic);
    2 for {alpha, gamma, delta}, {beta, gamma, delta}, {alpha, beta, gamma or delta}; 1 for all other kinds without m0.

("s=2 pair": 3(p-1)/2 products, all with one row.) The text's 36(p-1), 48(p-1), 4(p-1) are
twice these numbers (six representatives in r398 to r402). p = 5: all
three lambda are harmonic, maximum 3.

### Not checked

r398.py to r404.py were not run (replaced by the own enumeration); the
graph criterion was not machine-tested separately (r400); the owner's
LB38, LB41 (quoted for comparison) are not part of this file.

### Verdict (sections 40 to 43)

second AI audit: no gap found (R054, R055(a), R056 by hand, case by
case; R053, R055(b) and the heredity data reproduced and extended to
p = 31 for lambda = 3).

## Audit pass 2026-12-04 (run 25): sections 44 to 52 (R057 data, R058)

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob a9f375f701
(commit 0b479f8), lines 1719 to 1966. Read completely; sections 40 to 43
re-read for the notation (graph criterion, line picture).

### Findings by statement

- Section 44, setup. Tr(P P') = 0 iff sig(m1) = sig(m2): OK (each
  Tr(m m') is zero or one orbit class). Generators Tr(t P'), Tr(t P) of
  weight <= 2, grounded classes [t m'] with t in the partner only: OK.
- R057 (computational). Reproduced, see Tests.
- Section 45, Lemma A. OK. Consequence (C1), (C2) imply R057: OK.
- Section 47, "no mixing". OK, and in fact a tautology of the graph
  criterion (remark 3 of the Auditor revision).
- Section 48, proved part (no pi0-edge at K0). OK: K0 has one
  S-variable, so a translate of a or b inside K0 is a or b itself.
- Section 49. Data, reproduced. The conditional conclusion is correct.
- Section 50, Proposition C2(a). OK, both cases redone (same type: no
  yzw-class is joined to a grounded class; different types: leaves of
  profiles beta^2 s, alpha^2 s have degree one, grounded non-yzw classes
  have profiles s^2 beta, s^2 alpha; G1, G2 on the line of a_alpha
  b_beta). Lemma (all-sharing structure) and the factorization: OK.
  Joining mechanism: OK.
- Section 51. Table reproduced (half counts). The e = 0 argument: OK.
- Section 52, Step 1: OK. Step 2, reduction to cases (1), (2): OK.
  Case (1): OK (e = 0; e != 0 with y' in S; y' in Y). Case (2): MINOR,
  the justification of e != 0 is incomplete (completed: validity forces
  d = (x, y)). (alpha): OK. (beta): OK; MINOR, [ca] != [db] is not "the
  same pair comparison" (completed); sub-case y = g^{-e} x not mentioned,
  harmless. "At most one" joining edge: OK (e is determined by s' -> s).
  Step 3: all pairs of v against all translates of a, b, c, d: OK.
- Theorem R058. OK. Sharpening: the joined component has at most one
  row (remark 4), which proves (C1) for both-sharing products.

No GAP, no ERROR. Two MINOR (missing lines), completed.

### Tests

    python3 audits/scripts/audit_r034_claude_sec44_52.py p lam [literal]

(three representatives of m0; all m0'; unordered {m1, m2}; 'literal'
compares Gaussian elimination on the generators with the component
criterion on every configuration). Runs: p 5 (lam 2, 3, 4, literal),
7 (2, 3, literal), 11 (2, 3 literal; 6, 10), 13 (2, 3), 17 (3, 5),
19 (2); p = 13 takes 25 s, p = 19 about 2 minutes. Output for p = 13,
lambda = 3:

    p 13 lambda 3: 58518 configurations; rows -> number: {0: 53388, 1: 5058, 2: 72}; two-row / (p-1) = 6.0
    ('a pair does not share', 0): 6012   ('a pair does not share', 1): 864
    ('both share', 0): 47376   ('both share', 1): 4194   ('both share', 2): 72
    ('rows in one grounded component', 0): 125712   (.., 1): 6354
    component of K0: {K0}: 44298; path K0 -pi1- v -pi0- K1: 7344 (rows in it: 0: 6480, 1: 864; the row is K0 / K1 / v: 288 each)
    occurrences in K0: grounding 612; pair {s,x}: 3672; pair {s,y}: 3672; other: 0
    non-sharing pair with a covered row: P = P': 144; ssss: 720; other: 0

Configurations: 3726, 9774, 36018, 58518, 128034, 177354 for p = 5, 7,
11, 13, 17, 19 (independent of lambda): the cubic through the first four
gives the last two and 615654, 749718 at p = 29, 31, half of the text's
1 231 308 and 1 499 436. Histograms identical for all lambda at a given
p; two-row count 6(p-1) everywhere; literal elimination: 0 disagreements
(p = 5, 7, 11). All counts are half of the text's (r405.py uses six
representatives of m0).

### Not checked

r405.py to r416.py were not run. p >= 23 not enumerated. The hill
climbing of sections 46, 47 (r408 to r410) and the manuscript paragraphs
were not examined (item 29). Section 46 (|P| = 4, 5, 6 with a monomial
P') not reproduced.

### Verdict (sections 44 to 52)

second AI audit: no gap found (R058 and the proved parts of sections 45,
48, 50, 51 by hand; data of sections 44, 45, 47, 48, 49, 51 reproduced
independently).

## Audit pass 2026-12-04 (run 26): sections 53 to 60 (R059 = R057 for all primes) and the data paragraph of section 61

Audited state: proofs/R034_GENERALIZATION_CLAUDE_01.md at commit ebcd2a0
(blob c76999ed51 before this run's annotations). Scope: sections 53 to
60 read line by line; every lemma redone by hand before running
anything; then an exhaustive independent enumeration. The scripts r417
to r423 of the research session were not read or run. Sections 44 to 52
(R058, used by the Theorem) were audited in run 25.

### Findings by statement

- Section 53 (partner classes of a disjoint pair): OK. The signature of
  a monomial is empty (SS, or 00 with [ma] = [mb]), one class (S0, 0S) or
  two classes (00); equal signatures give exactly classes 1 to 4.
- Section 54, Lemma Z: OK (the indicator of all yzw-classes vanishes on
  every generator). Counts: reproduced (half, three representatives).
- Section 55, Lemma M: OK. pi_E-components are pairs or whole lines; a
  pi_D-edge has at most one yzw end and it lies on L_D.
- Section 56, Lemma E: MINOR. The proof shows type(c) = type(d) in
  classes 2 to 4, not that this type is A. The strong statement is true
  (three short arguments, written in the Auditor revision of the proof
  file) and holds on every enumerated configuration. Only the weak form
  is used.
- Sections 57, 58 (data and its correction): reproduced; "four grounded
  classes", "every covered row is grounded", "weight-two generators at a
  grounded class stay inside the grounded classes": no exception.
- Section 59, Reduction: MINOR, superseded by Step 1 of section 60. Not
  a proof as written for class 3 and for the crossed matching of class 4
  (no common partner), and the reason given for self-cancelling partners
  is wrong (the translation need not fix m); the correct reason is that
  ma and mb have different profiles when a, b have different types.
  Families (A), (B): counts reproduced.
- Section 60, Step 1: GAP (small), repaired. Class 3, [cb] = [da]: the
  text excludes a nontrivial translation by "profiles S^2B^2 and
  S^2A^2", which presupposes that a nontrivial translation needs the
  profile (2,2,0). Without a common partner this is not automatic: for
  type(c) = SA, type(d) = SB both quartics have profile S^2AB. Repair:
  f != 0 forces c_s = a_s and d_s = b_s (sharing), then g^f exchanges
  a_s and b_s, so 2f = 0. Classes 2 and 4: OK after supplying the
  reasons (wording, MINOR); "or d = a" in class 4 does not occur.
- Section 60, Step 2 (family (A)): OK. All generators written out. The
  B^2S classes N(t), N'(t) coincide only as N(g^{f0} beta) =
  N'(g^{-f0} beta); h and h' have weight two, disjoint supports, and
  avoid g1, g2; unit vectors of <g1, g2, h, h'> are g1, g2, on the line
  of alpha beta.
- Section 60, Step 3 (family (B)): OK. Peeling order checked group by
  group; survivors K and Q = E_{a2} + E'_{bY}, both on the line of d.
- Section 60, Theorem: OK given R058 (run 25) and the repair above. The
  case division is exhaustive.
- Section 61, first paragraph: confirmed exhaustively (not on a random
  sample) for the primes below.

### Tests

    python3 audits/scripts/audit_r034_claude_sec53_60.py p lam

Runs: p = 5 (lam 2, 3, 4), 7 (2, 3, 5), 11 (2, 3, 6), 13 (2, 3),
17 (3); p = 13 takes about a minute, p = 17 a few minutes. "total
violations: 0" in every run. Output for p = 11, lambda = 3 (36018
configurations; rows 0 / 1 / 2: 32220 / 3738 / 60):

    equal/equal types, 0 rows: 8760
    mixed equal/different: 0 rows 12960, 1 row 1560 (all both-sharing)
    pi0 disjoint: SS/SS with pi1 disjoint 840 + 120 (1 row); pi1 sharing 1080 + 240;
      SS/self-cancelling 60; class 2: 60; class 3, P != P': 60; P = P': 840 + 120; class 4: 120
    remaining (a disjoint pair, different/different, P != P'): 2700 + 600 (1 row); four grounded classes: 3300
    family A: 540 + 120; family B: 2160 + 480
    Step 1: P = P' 1320, family (A) 1320, family (B) 2640 (ordered by which pair is the disjoint one)
    Step 2: rank of the yzw-part of the span: 4 in all 1320
    weight-two generators with both ends grounded: 2640

All counts are half of the text's (sections 54, 57, 59), which uses six
representatives of the first monomial.

### Not checked

r417.py to r423.py not run. p >= 19 not enumerated. The manuscript
sentences of sections 53 and 61 (papers/upper_bounds_Qp.tex, Theorem 8)
belong to checklist item 29.

### Verdict (sections 53 to 60)

second AI audit: gap repaired (one missing case in Step 1, class 3, of
the proof of R059; three MINOR points completed; statement unchanged;
exhaustive confirmation for p <= 17).

## Audit pass 2026-12-04 (run 26, continued): sections 62 to 65 and the Lemma of section 66 (R060, R061, R062)

Audited state: commit ebcd2a0 plus the auditor revision for sections 53
to 60. Scope: sections 62, 63, 64 line by line; section 65 read (data,
not reproduced as such); section 66: the Lemma only. r424.py to r426.py
were not read or run.

### Findings by statement

- Section 62, R060: OK. Only the W-generators carry yzw-classes; the
  condition on the lines is a system in F2[x]/(x^p - 1), and a unit on
  the row's line kills every other line. Tr(P m0) = 0 is not used.
- Section 63, Reduction lemma (i), (ii), (iii): OK (machine check of
  (ii), (iii) on random P).
- Section 63, Group W: OK (T in {0, Gamma_W}; the classes {u0, w1, w2}
  have a single U-variable, so there they ARE distinguished).
- Section 63, Groups U, V: ERROR in the statement, wrong reason. The
  classes {t, u0, w} (t in U) have a single W-variable but two
  U-variables, and [g^-f u0, u0, w] = [g^f u0, u0, g^f w]: not private
  when |Gamma_W| >= 2. Correct criterion: T(k) Gamma(w) + T(-k)
  Gamma(g^-k w) = 0 for all k != 0, w. Consequence: the U-group
  contributes nothing iff Gamma_W is not all of W (given Gamma
  nonempty); for Gamma_W = W the symmetric combinations survive.
  Counterexample: P = u0 (sum of all w) + v0 w1, E_{g u0} + E_{g^-1 u0}
  = [g u0, v0, w1] + [g^-1 u0, v0, w1] (verified by machine for the
  three types of m0, p = 7 and 11).
- Section 63, R061(a): GAP for Gamma_W = W or Delta_W = W ("only the
  W-group survives" is false there); repaired: in these cases the
  yzw-contributions are symmetric position sets on the delta-lines
  (never a unit off the grounded position), or full lines parallel to
  l(m0) when both sets are full; only d(m0) is covered. Statement
  unchanged.
- Section 63, R061(b): OK (no dependence on the false paragraph: for
  Delta empty no U-generator has a yzw-class).
- Section 64, both cases, and R062: OK (same remark). The case list
  (Gamma, Delta nonempty; both empty; exactly one empty) is exhaustive
  after the reduction.
- Section 66, Lemma (|Gamma_W| >= 3: at most two rows): OK.

### Tests

    gcc -O2 -o sec62_66 audits/scripts/audit_r034_claude_sec62_66.c
    ./sec62_66 p lam type          (type 0, 1, 2: m0 = y0z0, y0w0, z0w0)
    python3 audits/scripts/audit_r034_claude_sec62_66.py p lam [trials]

The C program visits ALL 2^(4p-2) sums P of monomials sharing a variable
with m0 and tests R060 (with its "single line" clause), R061(a), (b),
R062 and the Lemma of section 66 on each. Runs: p = 5, lam = 2, 3, 4,
types 0, 1, 2 (seconds); p = 7, lam = 2, 3, types 0, 1, 2 (2^26 sums
each, a few minutes each). "total violations: 0" in all 15 runs. Output
for p = 7, lambda = 3, type 0 (rows 1 / 2 / 3 / 4+):

    R060 (Gamma = Delta = 0)                              4083 / 12 / 0 / 0
    R061(a) (Gamma, Delta nonempty)                       65028084 / 12 / 0 / 0
    R061(a), a full W-set                                 1036288 / 0 / 0 / 0
    R061(b) (only gamma, or only delta)                   240 / 12 / 0 / 0     (full W-set: 2 / 0)
    R062 case, |Gamma_W| or |Delta_W| = 1                 57222 / 108 / 0 / 0
    same, = 2                                             171990 / 0 / 0 / 0
    same, >= 3 (section 66)                               802620 / 0 / 0 / 0   (full W-set: 8190 / 0)

For lambda = 2 the line "= 1" reads 57246 / 60 / 24 / 0 for type 0 and
57222 / 108 / 0 / 0 for types 1, 2; everything else is identical. So at
p = 7, lambda = 3 no P whatever covers three rows (consistent with
R063, section 67, not yet audited).

Python script, p = 7 lambda = 3 (200 trials per type) and p = 11
lambda = 2 (60 trials): counterexample confirmed (weight-two yzw vector
without non-yzw class, not grounded; covered rows of that P: only row
0); class coincidence confirmed; non-sharing monomials cancel only in
the (p-1)/2 pairs g^f m0, g^-f m0; deleting them never changes the
rows.

### Not checked

Section 65 (r425 random data at p = 11, 13) and the data paragraph of
section 66 (r426) not reproduced. Exhaustive test only for p = 5, 7.
The manuscript's Theorem 9 belongs to item 29: it must be checked for
the same false paragraph.

### Verdict (sections 62 to 66, lemma)

second AI audit: gap repaired (R061(a) with a full W-set; one false
intermediate statement annotated with a counterexample and replaced by
the correct criterion). R060, R061, R062 unchanged.

## Audit pass 2026-12-04 (run 27): sections 66 (data), 67, 68 (R063)

Audited state: blob da5e77b28d of the proof file (HEAD 127afd4), i.e.
after the auditor revision for sections 62 to 66. Scope: section 67
line by line; section 68 and the data paragraph of section 66 read and
compared with independent computations (r426.py, r427.py and their
result files not read, not run). Sections 69 onward: NOT audited (only
a text search, see "For the next pass").

### Preliminary question from run 26

Does R063 use the false paragraph "Groups U, V" of section 63? No. R063
is the case Gamma nonempty, Delta empty. There the U-generators carry
only classes of profiles U^2 V and U^2 W; these profiles occur in no
V- or W-generator, and the grounded U^2 V classes are unit generators.
So a usable U-combination is grounded, whatever Gamma_W is.

### Findings by step

- Reduction to |Gamma_W| in {1, 2}: OK (R060, R061 as repaired in run
  26, R062, Lemma of section 66; the case Delta nonempty, Gamma empty
  is the same argument with U and V exchanged; tested for all six
  ordered choices of the groups of u0, v0).
- |Gamma_W| = 2: OK. Rederived: a covered row off l(m0) has eps = 1;
  off l_2 it is congruent to Z_2 = Y_W + sum over S_2 of E_t, whose
  yzw-part is O + l_1[S_1 xor S_2]; no point of Y_W lies on l(m0), so O
  must be empty and S_1 xor S_2 = {x} up to v0; the two rows would be
  [x u0 w1] and [x u0 w2], two points of the UV-line l(u0 x), which
  meets the diagonal once (checked for the three line types: the row
  index on l(z_a w_b) solves i (1 - lambda) = b - lambda a, unique
  because lambda != 1). MINOR: "eps = 1" and "no point of Y_W on l(m0)" are not written
  in the text (recorded in the Auditor revision).
- |Gamma_W| = 1: OK. Y_W = E_{w1} has the points [w1 u0 v_alpha] on l_1
  and the |B| distinct points [w1 u_beta v0] off l_1 and off l(m0). An
  off row forces eps = 1, |B| = 1, T = A_V up to v0; the V^2 U part of
  the sum over A_V: alpha-terms cancel in pairs, beta-terms {t, u1, v0}
  are pairwise distinct (single U-variable) and grounded iff
  t = g^e v0 (translate by g^-e and compare with {t', u0, v0}); so A_V
  is inside {g^e v0}. A row on l_1 at d has eps = 0, T = {d}; its
  beta-term is grounded iff d = g^e v0 and equals the alpha-term
  {d, u0, g^e v0} only if 3e = 0. This is the only place where p >= 5
  is needed. Final step: both G = [w1 u1 v0] and [(g^e v0) u0 w1] on
  the diagonal; for (U, V, W) = (y, z, w) this gives lambda = 2 by a
  two-line computation (in the Auditor revision); the other five
  assignments by machine. MINOR: the appeal to "R054 case (ii)" is to
  its table of diagonal conditions only, since P may contain the extra
  alpha-monomial.
- Theorem R063: follows. Verdict: no gap found.
- Section 68 and data of section 66: consistent with the independent
  runs below. Not reproduced as such.

### Tests

    gcc -O2 -o sec67 audits/scripts/audit_r034_claude_sec67_68.c
    ./sec67 p lam GU GV k nsamp seed

(GU, GV: groups of u0, v0, 0 = y, 1 = z, 2 = w; k = |Gamma_W|; nsamp = 0
means all 2^(2p-2) pairs (A, B) for every Gamma_W of size k.) The
program computes rows literally (span of the generators) and tests:
k = 2: rows <= 2; k = 1: rows <= 3, and rows = 3 implies lambda
harmonic, |B| = 1, A_V inside {g^e v0}, and the covered rows are G and
[(g^e v0) u0 w1]; it also compares, in the family |B| = 1, A_V inside
{g^e v0}, "three rows" with "both classes on the diagonal".

Runs (all "violations: 0"):

- p = 5 (lambda 2, 3, 4) and p = 7 (lambda 2 to 6), six (GU, GV), k = 1
  and 2, exhaustive: 96 runs. p = 7, k = 1: rows 1/2/3 = 28624/36/12 in
  the two harmonic assignments of each harmonic lambda, 28612/60/0
  otherwise; k = 2: always one row.
- p = 11, k = 1, exhaustive (11 534 336 products per run): lambda = 3
  for the six (GU, GV): 11534236 / 100 / 0; lambda = 4, 5, 7, 8, 9 for
  (y, z): the same; lambda = 2 for (y,z), (z,y), lambda = 6 for (y,w),
  (w,y), lambda = 10 for (z,w), (w,z): 11534256 / 60 / 20, the 20
  three-row products all of the predicted structure; converse family
  (220 products per run): 20 with three rows, 0 mismatches.
- p = 11, k = 2, exhaustive for (y, z), lambda = 2 and 3 (57 671 680
  products each): always one row. Random (20 000 pairs (A, B) per
  Gamma_W) for every lambda in 2..10 and the six (GU, GV): always one
  row.
- p = 13, random (200 000 per Gamma_W for k = 1, 30 000 for k = 2),
  lambda = 2, 3, 5, 7, 12 and (y,z), (y,w), (w,z): at most 2 rows for
  lambda = 3, 5; three rows seen only at harmonic lambda (2 and 12).

Total time about 9 minutes on two cores.

Limits: uniform random (A, B) are dense and almost never give a second
row, so the random runs are weak; the weight is on the exhaustive
ones (p <= 11). For p >= 13 the statement rests on the hand proof.

Observation: for |Gamma_W| = 2, Delta empty, no product with a second
row was found at all; the text only claims <= 2.

### For the next pass (item 25b-13, sections 69 onward)

Text search for later uses of the section-63 slip: the word "private"
occurs in sections 74 (Lemma eps = 1: classes {t, y, x} of profile
Y^2 X with a single X-variable, which is the safe pattern; then
"{t, s, y} is private unless cancelled by E_y": a class with TWO
Y-variables and one S-variable, the unsafe pattern, to be checked
against [g^k y', y, s] = [y', g^-k y, g^-k s]) and 75 (Lemma on pairs
{t - c, y0 - c}); section 90 cites section 63. These were not
audited in this run.

## Audit pass 2026-12-04 (run 28): sections 69 to 73 (data, reduction, R064)

Audited state: blob d9300f0a70 of the proof file (HEAD 2f826be), lines
2391 to 2501. Scope: sections 72 and 73 line by line, after rederiving
the normal form from scratch without reading the proof; sections 70, 71
(data) reproduced by an independent script; section 69 (hill-climbing
data of r410.py, r428.py) read only, NOT reproduced. r428.py to r430.py
were read (16 to 27 lines each) to learn the conventions, not run.

### Setting, as used

Variables y_i, z_i, w_i (i mod p), g: y, z -> +1, w -> +lambda, lambda
not 0, p odd, so g^f (f != 0) moves every variable and no g^f with
f != 0 has order two. P, P' are sums of cross monomials (two variables
of different groups). Tr(P P') = 0 means: the XOR of the orbit classes
[m m'] over the pairs without a common variable is empty. The rule used
throughout: two 4-sets of the same class that contain THE SAME variable
as their only variable of some group are equal (the translation fixes
that variable). The rule is only applied in this form in sections 72,
73 (checked at each use; this is the pattern that went wrong in
section 63).

### Independent derivation (before reading the proof)

a = (s, x), b = (s, y). Classes by profile:

- S X^2 Y: from m = (x', y') disjoint (class [m a]) and from
  m = (y, z), z in X minus x. All contain s as the only S-variable, so
  classes are equal only as sets; the sets are pairwise distinct. Hence
  no such monomial. Likewise S X Y^2: no (x', y') and no (x, z), z in Y.
- S^2 X^2: only from disjoint m = (s', x'), class {s', x', s, x}. A
  nontrivial coincidence needs g^f s' = s, g^f x' = x, so m = g^-f a and
  the partner is g^f a; a set is never its own partner (2f != 0). So
  the disjoint SX-monomials are translates g^f a with D_a = -D_a.
  Likewise S^2 Y^2: translates g^f b, D_b = -D_b.
- S^2 X Y: C_f = {g^f s, g^f x, s, y} from g^f a (f in D_a), C_-h from
  g^h b (h in D_b), {x, z, s, y} from (x, z), {y, z, s, x} from (y, z),
  z in S minus s. The sets from the last two kinds contain x and y;
  C_f contains y and g^f x != x. So C_f = C_f' iff f = f', C_f meets no
  class of the other kinds, and (x, z), (y, z) cancel exactly each
  other. Hence D_a = -D_b = D_b and (x, z) in P iff (y, z) in P.
- Monomials with no class: those containing s, and (x, y).

This is R064, with the same intermediate statements as sections 72, 73.

### Findings by statement

- Section 69: data of a heuristic search; no statement. Not reproduced.
- Section 70 (table): reproduced, see Tests. MINOR: every count in the
  file (72, 48, and the histograms of r429_results.txt) is exactly twice
  the number of products with a in {y0 z0, y0 w0, z0 w0}; the author's
  list of representatives is evidently twice as long (not traced). The
  maxima, which are the content, agree. The table covers BOTH kinds of
  P' (same type and two types), which the text does not say; split by
  kind: two-row products occur only for two types; for same type the
  maximum is 1 for k = 2, 3 and lambda = 2, 3.
- Section 71: reproduced (same factor 2: 3276 + 3276 and 2592 + 3024
  per side). "A monomial disjoint from both never occurs": confirmed for
  |P| <= 3 (and for two types explained by 72 (ii): translates need at
  least four monomials).
- Section 72 (i): OK. The class {x, z, s, y}, z in Y, has profile
  S X Y^2; "a b-class m' cup {s, y} with m' of type XY" covers both the
  sharing m' = (x, z') and the disjoint m' = (x', y'); the single
  S-variable s gives equality of sets, so m' = m.
- Section 72 (ii): OK. Type XY: single S-variable s, sets pairwise
  distinct. Type SX: the class [m b] = {s', x', s, y} can only meet a
  class {s'', y'', s, x} (the other three kinds of S^2 X Y sets contain
  y and are then equal to it as sets, which is impossible for x' != x
  or gives the same monomial), with g^k x' = x, g^k s' = s: m is a
  translate of a. The harmlessness of a whole translate
  (Tr(t g^f P') = Tr(g^-f t P')): OK.
- Section 73, "Translates come in whole copies": OK (A_f = A_h iff
  h = +-f uses 2f != 0 only implicitly; C_f = C_h iff f = h; no
  coincidence with the classes of sharing monomials; D_a = -D_a,
  D_b = -D_b, f in D_a iff -f in D_b).
- Section 73, "Pairing": OK.
- Theorem R064: follows. MINOR: hypotheses left implicit (P a sum of
  cross monomials; p odd; lambda != 0). MINOR: "can be deleted" is true
  in the sense that the span of all generators Tr(t P), Tr(t P') does
  not change when one whole translate g^f P' is removed from P (so the
  covered rows do not change), although P minus ONE translate is no
  longer valid (translates occur in pairs +-f; P minus the pair is
  valid). Recorded in the Auditor revision.

No GAP, no ERROR. Three MINOR (remarks).

### Tests

    python3 audits/scripts/audit_r034_claude_sec69_73.py A p lam
    python3 audits/scripts/audit_r034_claude_sec69_73.py B p lam k
    python3 audits/scripts/audit_r034_claude_sec69_73.py C p lam
    python3 audits/scripts/audit_r034_claude_sec69_73.py D p lam n

Test A is a COMPLETE check of R064 for the given p, lambda: the map
P -> Tr(P P') is F2-linear on the 3p^2 cross monomials; R064 says that
its kernel is the span of s l (2p), x y (1), s'(x + y) (p - 1) and
g^f P' + g^-f P' ((p - 1)/2), which have disjoint supports. The script
checks that these (7p - 1)/2 vectors are in the kernel and that the
rank of the map is 3p^2 - (7p - 1)/2, for the six assignments of groups
and all p^2 positions of x, y. Runs (all pass): p = 5 (lambda 2, 3, 4),
7 (2 to 6), 11 (2, 3, 6, 10), 13 (3, 4), 17 (3), 19 (2), 23 (3).

    A: p 13 lambda 3: 1014 products P' = s(x+y) of three types; kernel of P -> Tr(P P') has dimension (7p-1)/2 = 45 and equals the R064 span in all of them

Test B (section 70; a in three representatives, b sharing with a, P all
k-sets of sharing monomials other than a, b):

    B: p 7 lambda 3 |P| = 2: rows histogram {0: 5400, 1: 936, 2: 36}; by types {('same type', 0): 2664, ('same type', 1): 180, ('two types', 0): 2736, ('two types', 1): 756, ('two types', 2): 36}
    B: p 7 lambda 3 |P| = 3: rows histogram {0: 26244, 1: 2580}; by types {('same type', 0): 13356, ('same type', 1): 180, ('two types', 0): 12888, ('two types', 1): 2400}
    B: p 7 lambda 2 |P| = 2: rows histogram {0: 5400, 1: 936, 2: 36}; by types (as for lambda 3)
    B: p 7 lambda 2 |P| = 3: rows histogram {0: 26268, 1: 2532, 2: 24}; by types {('same type', 0): 13356, ('same type', 1): 180, ('two types', 0): 12912, ('two types', 1): 2352, ('two types', 2): 24}

(r429_results.txt: {0: 10800, 1: 1872, 2: 72}, {0: 52488, 1: 5160},
{0: 52536, 1: 5064, 2: 48}: exactly twice.)

Test C (section 71, p = 7, lambda = 3, all valid P with |P| = 2, 3 of
arbitrary monomials other than a, b): no disjoint monomial; two types:
252 + 252 (k = 2), 3276 + 3276 (k = 3), always of the type of the
monomial shared with; same type: 216 common + 252 other per side
(k = 2), 2592 + 3024 (k = 3). Twice these numbers are those of
r430_results.txt.

Test D (random normal forms sigma(x+y) + sL + eps xy, |sigma| <= 3,
|L| <= 4; 1500 each for (p, lambda) = (7,2), (7,3), (11,2), (11,3),
(11,6), (13,4)): all valid; adding pairs of whole translates, or one
whole translate, never changes the set of covered rows; at most 2 rows
(this last point is the data of section 74, not a statement of this
pass).

Total time about 5 minutes (test B, k = 3, dominates).

### Preliminary check for the next pass (not an audit of section 74)

Run 27 flagged "{t, s, y} is private" in the Lemma of section 74. By
hand: for eps = 1 the generators E_t (t in Y minus y) are dropped first
(class {t, y, x}, single X-variable x, the same in all: safe); the
Y^2 S classes that remain are {t, s, y} in E'_t and {y, s, l} in E_y,
which all contain s ITSELF as the only S-variable, so the rule applies
and the lemma is correct as stated. The classes {t, g^c s, y} with a
varying S-variable sit only in the dropped E_t. Section 75 (eps = 0)
is where they stay; not checked.

### Verdict (sections 69 to 73)

second AI audit: no gap found. R064 unchanged; confirmed completely by
linear algebra for the primes listed.

## Audit pass 2026-12-04 (run 29): sections 74 to 80 (lemmas of 74, 75, 77; R065; R066)

Audited text: proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 74 to 80,
blob e787999d02 (HEAD f31d7ab; last change of the file: auditor commit
a6ffacf). Checklist item 25b-14, first part. Scope: every lemma and both
theorems read line by line and rederived; data of sections 77, 78 and
the R065, R066 rows of the table of section 80 reproduced by new code.
NOT in scope: the "mixed" row of section 80 (random data, not re-run);
section 76 (a map of results, read only); sections 81 onward.

### Setting, as used

Variables in three groups of size p, shift g with steps (1, 1, lambda);
classes = g-orbits of 3-sets; generators E_t = Tr(tP), E'_t = Tr(tP');
a row is covered iff its class lies in the span of the generators. The
non-yzw profiles of the generators of the three groups are different
(Y^2 S, Y^2 X | X^2 S, X^2 Y | S^2 X, S^2 Y), so the yzw-vectors of the
span are sums of yzw-vectors of the three group spans.

### Findings by statement

- Section 74, profiles: OK (checked monomial by monomial for
  sigma(x+y), sL, eps xy and t in each group).
- Section 74, Lemma (eps = 1): OK. MINOR: the sum is over
  l in (L cap Y) minus y. Verified: test E.
- Section 75, Lemma (support of T): OK. Rederived: {t-c, y_0-c} equals
  {t'-c', y_0-c'} iff (t', c') = (t, c) or (2y_0 - t, c + y_0 - t);
  with c' = 0 this is E'_{y_0-c}, t = y_0 + c. Needs p odd. The
  normalization by g^-c is legitimate: a class {u, v, g^c s} has exactly
  one S-variable, so it has a unique representative containing s. This
  is the pattern flagged by runs 26 to 28 (varying S-variable); here it
  is handled correctly. Verified on a basis of the Y-group kernel: test
  R (d).
- Section 77, Lemma: OK. The four supports and the shift rule were
  rederived; "exactly <K_0, E_{y_0}>" holds (K_0 and the classes of
  E_{y_0} are p distinct classes). Verified: test R (b).
- R065: OK. MINOR: the proof does not say that the S-group has no
  yzw-class (true: no XY monomial in P, P'). REMARK: the excluded case
  |sigma| = p - 1 also has at most one row; proof in the Auditor
  revision, item 2; dimension (p+3)/2 confirmed.
- Section 79, eps = 0, L_X and L_Y nonempty: OK (edge by edge; the case
  |L_Y| = 1 gives the same three vectors).
- Section 79, eps = 0, L_Y empty: OK. MINOR: uses "a line has exactly
  one row" without saying so; for |L_X| = 1 the span contains the whole
  line l(sl).
- Section 79, eps = 1: OK, and the argument gives at most ONE row for
  |L| != 1 (K_0 is on l(xy)). The case L empty (P = xy) is not
  mentioned; the same argument applies.
- R066: GAP (small), repaired. The proof assumes x, y not in L; the
  statement, the registry row and the normal form of R064 allow sx, sy
  in P. Both in P: P + P' reduces to the text. Exactly one: not covered
  by the text; the bound 2 holds (and is attained); complete argument
  in the Auditor revision, item 3. Statement unchanged.
- Section 80: the R065 and R066 rows agree with the tests below.

### Tests

audits/scripts/audit_r034_claude_sec74_77.py (new, Python 3 standard
library; yzw-span by elimination with the non-yzw classes as pivots,
keeping track of the combination of generators):

    python3 audit_r034_claude_sec74_77.py R 5 2      (also R 5 3)
    R: p 5 lambda 2: 2250 configurations (all group assignments, all positions of x, y); all assertions hold
      ('2<=|C|<=p-2', 'rows', 0) 1200 / ('2<=|C|<=p-2', 'rows', 1) 300
      ('|C|=1', 'dim all', 3, 'rows', 0) 360 / ('|C|=1', 'dim all', 3, 'rows', 1) 240
      ('|C|=p-1', 'dimY', 4, 'dim all', 4, 'rows', 0) 120 / (... 'rows', 1) 30
    python3 audit_r034_claude_sec74_77.py R 7 3 3    (also R 7 2 3): all C, 18522 configurations, all assertions hold;
      rows 0 / 1: 14112 / 2352 (2 <= |C| <= p-2); |C| = p-1: dimension 5, rows <= 1
    python3 audit_r034_claude_sec74_77.py R 11 3 3   (also R 11 6 3): 21780 configurations (3 random C per size), all hold;
      |C| = p-1: dimension 7, rows <= 1
    python3 audit_r034_claude_sec74_77.py R 13 4 3: 36504 configurations, all hold; |C| = p-1: dimension 8, rows <= 1
    python3 audit_r034_claude_sec74_77.py E p lam 1500  for (7,3), (11,3), (11,2), (13,4):
      Y- and X-group yzw-spans equal <K_0, E_z + sum E'_l>; dimensions 2 (about 93 percent) or 1

In all runs with |C| = 1 the complete yzw-span has dimension 3 and at
most one row was seen (R058 allows 2).

audits/scripts/audit_r034_claude_sec78_80.py (new; imports the first):

    python3 audit_r034_claude_sec78_80.py X 5 lam   for lam = 2, 3, 4 (about 80 s each):
    X: p 5 lambda 2: 122880 configurations, all assertions hold
      eps 0: LX, LY nonempty: rows 0 / 1 / 2 = 10656 / 2796 / 48
             one of LX, LY empty: 1056 / 264 / 0;   |L| = 1: 0 / 384 / 96
             x or y in L: 24288 / 6336 / 96;        x and y in L: 11760 / 3456 / 144
      eps 1: L empty: 0 / 60;  LX, LY nonempty: 10752 / 2748;  one empty: 1056 / 264
             |L| = 1: 288 / 192;  x or y in L: 24384 / 6336;  x and y in L: 12096 / 3264
      (the three values of lambda give the same histogram)
    python3 audit_r034_claude_sec78_80.py S 7 3 3000; S 11 2 4000; S 13 6 3000: all assertions hold;
      2 rows occur for eps = 0 (most often with exactly one of x, y in L); never for eps = 1

The assertions include: rows <= 2; span = <K_0, Y_1, Y_2> (eps = 0, both
parts nonempty, x, y not in L); dimension p + 1 and the copies of B
(one part empty); for eps = 1, every basis vector is a sum of points of
l(xy) plus possibly Y_1; rows <= 1 for eps = 1, x, y not in L, |L| != 1.

### Verdict (sections 74 to 80)

Sections 74, 75, 77, R065: second AI audit: no gap found.
R066: second AI audit: gap repaired (missing case sx or sy in P;
statement unchanged, bound 2 confirmed exhaustively at p = 5).

### For the next pass

Sections 81, 82 (equations of the mixed form; finite-support lemma):
check the four matches of B_c(t) listed in section 81 with L possibly
containing y (the D-edges {t, l} with l = y coincide with A-edges), and
whether "coupled" should include y_0 - c = y_0, which cannot happen
(c != 0). Then R067 (section 98) onward by registry row. The functions
yzw_span (returns the combinations) and check of the two new scripts
are generic for any P, P'.

## Audit pass 2026-12-04 (run 29, continued): sections 81, 82

Audited text: sections 81, 82 of the same blob (e787999d02 before the
auditor revisions of run 29). Checklist item 25b-15, first part. Scope:
the displayed equation of section 81, the finite set after it, the
Lemma of section 82, and the data sentence of section 81 ("at most 1
row"). Not in scope: the paragraph "Direction" of section 82.

### Findings

- Equation of section 81: OK. Rederived: B_c(t) = {t-c, y_0-c}, t = y_0+d,
  equals B_c'(t') iff (t', c') = (y_0-d, c-d); A(t') iff d = c,
  t' = y_0-c; D_l(t') iff (l, t') = (y_0-c, t-c) or (t-c, y_0-c). Two
  degenerate coincidences checked (y in L; d = -c with t-c in L_Y):
  both are covered by the formula as written.
- Lemma of section 82: OK. MINOR: the size bound can be |C| + |L_Y| + 1.
- ERROR (data, no theorem affected): "mixed, sigma and L nonempty: at
  most 1 row" (table of section 80; r435 sentence of section 81, which
  lists lambda = 2 at p = 7, 11, 13) is false for harmonic lambda.
  Counterexample: p = 7, lambda = 2, s = y_0, x = z_0, y = w_0,
  sigma = y_1, L = {z_5}: 2 rows. It belongs to the family l = g^-2d x of
  R067, whose statement (2 rows for harmonic lambda) is the correct one.
  Annotated inline in section 80.

### Tests

    python3 audit_r034_claude_sec81_82.py p lam 3000   for (7,3), (7,2), (11,3), (11,2), (13,6)
    p 7 lambda 2: 3000 samples; equation of section 81 and lemma of section 82 hold on the formal kernel
      all shifts coupled: rows 0 / 1 / 2 = 618 / 104 / 1;  some shift uncoupled: 1712 / 305 / 1
    p 7 lambda 3: coupled 609 / 92; uncoupled 1730 / 310       (no 2)
    p 11 lambda 2: coupled 624 / 53; uncoupled 1896 / 185      (no 2 in the sample)
    p 11 lambda 3: coupled 609 / 55; uncoupled 1894 / 200
    p 13 lambda 6: coupled 553 / 49; uncoupled 1976 / 167

Complete enumeration (one-off script, not archived; it is the loop of
check() over |C| = 1, 2, |L| = 1, 2, eps = 0, all group assignments and
positions of x, y): numbers of forms by rows, with x, y not in L:

    p 7 lambda 2: |C|=1,|L|=1: 17304 / 3696 / 168;  |C|=1,|L|=2: 99456 / 16800 / 168;
                  |C|=2,|L|=1: 45360 / 7560 / 0;    |C|=2,|L|=2: 249480 / 41580 / 0
    p 7 lambda 3: |C|=1,|L|=1: 17136 / 4032 / 0;    |C|=1,|L|=2: 99288 / 17136 / 0;   |C|=2: no 2
    p 5 lambda 2: |C|=1,|L|=1: 3440 / 1280 / 80;    |C|=1,|L|=2: 13280 / 3440 / 80;   |C|=2: no 2
    with x or y in L: never 2 rows in these ranges.

### Verdict (sections 81, 82)

second AI audit: no gap found in the equation and the lemma; one false
data sentence annotated (superseded by R067, R071 in the file itself).

### For the next pass

Sections 83 to 97 are searches and data; then R067 (section 98). The
enumeration above is an independent check of the ROW statement of R067
at p = 5, 7 (two rows only at harmonic lambda, 168 = 6 assignments x 7
x 4 at p = 7); the unit statement of R067 (second unit exactly for
l in {g^d x, g^-2d x}) should be checked with yzw_span directly, and
R067 assumes l not in {x, y}: compare with the registry row.

## Audit pass 2026-12-04, run 30: sections 83 to 98 (data of 83 to 97; R067)

Audited blob: d2431a9ade (HEAD c97b5d7), before the auditor revision of this run.
Checklist item 25b-16 (item split: sections 99 onward are 25b-17).

### Scope

Sections 83 to 97 read completely; they contain no proof except the one-line
lemma of section 96 (K_0 is a unit: x.P' = [x s y], correct). Their data come
from hill climbing, SAT and chunked scans; only the claims that are cheap to
recompute were recomputed (list below). Section 98 (R067): every step redone
by hand, and the result tested exhaustively at small primes.

### Findings

Sections 83 to 97:
- OK. All displayed products recomputed with the literal row criterion
  (yzw-part of the span of all generators of both products, independent
  code): the seven six-row pairs of sections 85, 89, 91 give exactly the
  stated row sets; separately the pairs of section 90 cover 2 + 1 rows;
  the product of section 86 covers rows 4, 6; the four products of section
  87 cover all 11 rows.
- OK. Arithmetic: 3^2+3+1 = 13, 5^2+1 = 26, 8^2+1 = 65, 3^2-3+1 = 7,
  7^2+7+1 = 57 = 3.19, 3^2+2 = 11; family size p^2 (p-1) C(p-1,2) = 54 450,
  554 880, 994 194 for p = 11, 17, 19; histogram of section 92 sums to
  554 880; chunks of sections 92, 93 sum to 984 844 (99.06 %), the two gaps
  to 9 350; 6.4(p-1)p^2 = 7 056, 29 040 and 4.12.169 = 8 112.
- OK. Table of section 96 at p = 7, 11 (max 2 units; 168 and 440
  configurations with two unit rows at lambda = 2, none at lambda = 3) and
  the location of the second unit of section 97 (exactly l in g^d{x,y} u
  g^-2d{x,y}, eps = 0; 4(p-1)p^2 configurations per group assignment):
  consequences of the R067 run below.
- NOT CHECKED: hill-climbing maxima (83, 84, 85, 89), SAT reports and the
  82- and 65-product witnesses (86, 87), the scans of 91 to 93 (r442,
  r442c), section 95 (r443), the stratified samples of 96, p = 13 of 97.

Section 98, R067:
- Setting, decoupling of the three groups: OK.
- eps = 0, Y-group (alpha on {y-c}, beta on {y, y+c}, alpha_{y-c} =
  beta_{y+c}; K_0, W_1, Z): OK.
- eps = 0, X-group, pairs through x and the remaining system: OK. Generic l:
  OK; MINOR: the last step ("{x+e, l} forces gamma_{x+e} = 0") uses that an
  edge {t, l} with t not in {x, l, x-e} can only be matched by an edge
  through x-e; written out in the revision. l = g^d x, g^-2d x, g^-d x: OK
  (V, U, V' recomputed; in the last case gamma is constant on X minus {x}).
- MINOR: for eps = 0 the proof does not say why the S-group is absent (it
  has no yzw class); written out.
- Units for eps = 0, case eps = 1 (all three groups), rows (line map and
  the six assignments; lambda = 2 for (S,X,Y) = (y,z,w), (z,y,w) as the
  proof says): OK.
- Interface: the statement requires l not in {x, y}; the registry row
  ("one l") and the normal form of R064 do not. For l in {x, y} the unit
  clause is FALSE (the second unit [sigma x y] always exists, also for
  eps = 1), the row bound is true. Classified as a small coverage GAP of
  the single-product classification (|sigma| = |L| = 1), repaired by an
  auditor remark with a complete proof (units exactly K_0 and [sigma x y],
  at most one row for every lambda).

### Tests

    python3 audits/scripts/audit_r034_claude_sec98.py p lam      (hypothesis of R067)
    python3 audits/scripts/audit_r034_claude_sec98.py p lam xy   (l in {x, y})
    python3 audits/scripts/audit_r034_claude_sec83_97.py

sec98, default mode: all six group assignments, all x, y, d, all l in
(X u Y) minus {x, y}, eps = 0, 1. Asserted in every configuration: the
yzw-span of each group and of all generators equals the span written in
the proof; the units are K_0, and U exactly in the two families; two rows
only for l = g^-2d x and harmonic lambda; rows <= 1 otherwise.

    p 5  lambda 2, 3, 4 (all harmonic):   9 600 configurations each; 80 with two rows
    p 7  lambda 2, 4, 6 (harmonic):      42 336 each; 168 with two rows
    p 7  lambda 3, 5 (non-harmonic):     42 336 each; never two rows
    p 11 lambda 2:                      290 400; 440 with two rows (S,X,Y = yzw, zyw)
    p 11 lambda 3:                      290 400; never two rows
    dimension of the full span: 2 (eps = 1), 3 (generic), 4 (three special l)

p = 11 takes 5 minutes per lambda in Python (the machine has 2 cores: do
not start more than two jobs). Two rows occur for lambda = 2 with
(S,X,Y) = (y,z,w), (z,y,w); lambda = 1/2 with (w,y,z), (y,w,z); lambda = -1
with (w,z,y), (z,w,y) (after exchanging X, Y so that l is in X).

sec98, mode xy: asserted units = {K_0, [sigma x y]} and rows <= 1:
p 5 (lambda 2, 3), p 7 (2, 3, 6), p 11 (2, 3): 2 400, 7 056, 29 040
configurations each, all pass.

sec83_97: output "all claimed row sets reproduced" (nine cases).

### Verdict (sections 83 to 98)

R067 for l not in {x, y}: second AI audit: no gap found. Case l in {x, y}
(allowed by R064 and by the registry wording): second AI audit: gap
repaired (auditor remark; statement of section 98 unchanged). Data of
sections 83 to 97: displayed instances reproduced, searches not re-run.

### For the next pass

Item 25b-17: sections 99 to 106 (R068, R069, R070, R071). In each of them
check whether x or y may belong to L (R071 has |L| = 2: is L = {x, l}
covered? P + P' turns L = {x, l} into {y, l}, and L = {x, y} into the
form with L empty, i.e. R058). audit_r034_claude_sec98.py is easily
generalized to |L| = 2 (replace the loop over l by pairs; at p = 7 this is
about 20 times more configurations). The manuscript
papers/upper_bounds_Qp.tex must state R067 with l not in {x, y} or add the
remark (item 29).

## Audit pass 2026-12-04, run 31: sections 99 to 106 (R068, R069, R070, R071)

Audited: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 0dc6b907a1 (HEAD
97cbffd), lines 3001 to 3199, read completely. Sections 99, 100, 104 are
data and plans; 101, 102, 103, 105, 106 contain proofs. Every pair
equation was rederived by hand from the generators before reading the
proof. Not re-run: r447.py, r447x.py, r448.py (exhaustive data of 99,
100, 102, in particular p = 13); the manuscript statements (item 29).

### Findings

R068 (section 101).
- x not in L_X: OK. Equation, formula for alpha, both steps checked;
  two omitted occurrences written out in the revision (MINOR).
- ERROR if x in L_X (the setting says "an arbitrary set L"): for
  L_X = {x, x-e} the hypothesis |L_X| >= 2 holds, T* = {x}, but gamma
  constant on X minus {x} is a solution; for L_X = {x}, T* is empty and
  delta_{x+e} is a solution. The proof fails at "the pair {u, l_j} occurs
  only in gamma_u {u, l_j}" for l_j = x. Correct statement: L_X minus {x}
  in place of L_X (P + P' argument). Inline note added; not used with
  x in L_X later in the audited range.

Section 102. OK. MINOR: "cancel among themselves" forgets the pairs
through x cancelled by alpha (adds only t = x+e, L_X inside {x+e}).

R069 (section 103). OK. Pairs {t,0}, {t,d}, {t-k,-k} rederived; the three
singleton cases and the displacement argument checked.

R070 (section 105). OK for x, y not in L (built into K_X, K_Y). (a) also
holds for k = d, which the author's verification excluded.

R071 (section 106).
- eps = 1: OK (the non-D part of W has weight 2 because x, y not in L).
- eps = 0, (2,0): OK. The exclusion of W is correct; shorter reason: the
  point (x-e, y-c) of W can be cancelled only by t = x, which is not in T'.
- eps = 0, (1,1): GAP (small, repaired). After discarding the chain C_X
  for l = x-e, m != y-c, the proof passes to "no chains: nine types" with
  l in {generic, x+e, x-2e}; the span without C_X for l = x-e is not one
  of the nine and is not in r452.py. Three spans, done by hand in the
  revision: only K_0.
- Coverage GAP (repaired): x or y in L is allowed by the normal form and
  by the registry row, and is not covered. L = {x, y}: second unit
  [sigma x y] for both eps, outside the four families (unit clause false
  there), at most one row. Exactly one of x, y in L: only K_0. Proofs in
  the revision. The row bound of R071 is true for all 2-subsets L.
- The hypothesis p >= 7 is not needed for the conclusion (p = 5 passes).

### Tests

audits/scripts/audit_r034_claude_sec99_106.py (new).

    python3 audits/scripts/audit_r034_claude_sec99_106.py T 7 2      (3 x 34 s, run per group as "T 7 2 0" etc.)
    python3 audits/scripts/audit_r034_claude_sec99_106.py T 7 3
    python3 audits/scripts/audit_r034_claude_sec99_106.py T 5 2 ; T 5 3
    python3 audits/scripts/audit_r034_claude_sec99_106.py T 11 3 0 2 ; T 11 2 1 2   (2.5 min each)
    python3 audits/scripts/audit_r034_claude_sec99_106.py X 7 3 ; X 11 2 ; X 11 3
    python3 audits/scripts/audit_r034_claude_sec99_106.py S 7 3 ; S 11 2 ; S 11 3

T (all 2-subsets L of X u Y, both eps, all x, y, d; s in each group, X < Y):
asserted for x, y not in L: units = K_0 plus the unit of the four families;
rows <= 1 (non-harmonic), <= 2 (harmonic).

    p 7 lambda 2: 3 x 53 508 configurations; two rows: 42 (S = y), 42 (S = z), 0 (S = w), all eps = 0
    p 7 lambda 3: 3 x 53 508; never two rows
    p 5 lambda 2, 3: 27 000 each; two rows 40 each (eps = 0)
    p 11 lambda 3, S = y, x at 2 positions: 101 640; never two rows
    p 11 lambda 2, S = z, x at 2 positions: 101 640; two rows 20
    per group at p = 7, x, y not in L: 588 two-unit configurations for each eps
      (= 2 (p-1) p^2 with X < Y, i.e. the count 4 (p-1) p^2 of section 100 per ordered permutation)
    exactly one of x, y in L: always 1 unit (14 112 per group at p = 7)
    L = {x, y}: always 2 units, never 2 rows (588 per group at p = 7)

X (p 7 lambda 3; p 11 lambda 2, 3; all six permutations, all x, d, all L_X
of size 1, 2, 3): with x not in L_X and the hypothesis, support in T* and
alpha formula in all 10 080 (p = 7) / 114 840 (p = 11) cases; with
x in L_X: support claim false in 252 + 252 (p = 7), 660 + 660 (p = 11)
cases (L_X = {x} and {x, x-e}); output shows three counterexamples.

S (eps = 1, all K_X, K_Y of size <= 2, 0 allowed = x resp. y in L): R070
(a), (b) in all 17 424 (p = 7) / 188 160 (p = 11) cases with x, y not in
L, k = d included; R069 singletons as stated; for |L| = 2 the singleton
solutions are those used in R071. (With x or y in L and K defined without
0, (a) and (b) also held in every case; computed, not proved.)

### Verdict (sections 99 to 106)

R068: second AI audit: no gap found for x not in L_X; statement false for
x in L_X (hypothesis must be added; annotated). R069, R070, section 102:
second AI audit: no gap found. R071: second AI audit: gap repaired (one
missing subcase; cases x or y in L; unit clause needs L != {x, y}).

### For the next pass

Item 25b-18: sections 107 to 116 (R072 to R076). Same question in each:
x, y in L, and "L in one group" when that group contains x. testT is
generic in L (replace the 2-subsets by any family) and in sigma after
changing makeP; the membership test for units avoids the 2^dim loop.
Item 29: papers/upper_bounds_Qp.tex, thm:mixed2 (line 410) must exclude
L = {x, y} in its unit clause, and its support lemma needs x not in L_X.

## Audit pass 2026-12-05, run 32: sections 107 to 116 (R072 to R076; data of 108, 109, 111, 112)

Audited blob: 74064c6d23b0f8a41c57cab43b8d8e84a4e9fdef (proof file before the auditor
revision of run 32; HEAD 036e415). Scope: lines 3210 to 3406 read line by line;
sections 98 and 101 and the auditor revisions of runs 30, 31 re-read for the
setting. Every lemma rederived by hand before running the script. Not in scope:
the author's scripts r453 to r462 (not read), the p = 11, 13 data.

### Findings

- Section 107 (wrap-up): status text; consistent with R067 to R071 as corrected
  in run 31. OK.
- Section 108, 111, 112 (data): the counts show x, y are excluded from L
  (776 160 = 6 * 49 * 6 * 2 * C(12,3); 105 840 = 6 * 49 * 15 * 2 * 12).
  Reproduced partly at p = 7, lambda = 2 (below). OK as data.
- Section 109, |L| = 3 family: both generators and the sum [sigma x y]
  recomputed. OK.
- Section 109, Conjecture (also OPEN_PROBLEMS.md, update of round 457): ERROR
  in scope. "For |L| >= 3 at most one row for every lambda" is false when
  x, y in L: eps = 0, L = {x, y, g^{-2d} x} has the span of L = {g^{-2d} x}
  (P + P' has L symmetric-difference {x, y}), two unit rows for harmonic
  lambda (R067). Counterexample found by the script: p = 7, lambda = 2, S = y,
  X = z, s = y_0, x = z_0, y = w_0, sigma = y_1, L = {z_0, z_5, w_0}, eps = 0.
  Needed hypothesis: x, y not in L. Exactly one of x, y in L is a separate
  family, not covered by the author's data (auditor: |L| = 3, p = 7, lambda = 2,
  one x position: at most one row). Annotated inline. No theorem depends on it.
- R072 (section 110): OK for x not in L_X. ERROR for x in L_X (setting says
  "any L"): L_X = {x} has the singleton x+e, L_X = {x, x-2e} has x-e. The
  proof forgets the pair {t, x}, which passes through x. Correct for all L
  with L_X minus {x}. Annotated inline; the use in section 110 is unaffected.
- R073 (section 113): (a) OK (p >= 5; special case of R075 + lemma of 116).
  (b) OK for l != x; MINOR: for l = x the proof does not apply; (b) is unused.
- R074 (section 114): OK, including x in L (MINOR: then the delta_x solution
  has output B + K_0, not B; conclusion unchanged) and eps = 1 with l = x.
- R075 (section 115), lemma and R076 (section 116): OK. k <= p-2 is sharp for
  the lemma (k = p-1: T = Z_p^*, nonempty B' exist).

### Tests (audits/scripts/audit_r034_claude_sec107_116.py)

    python3 audit_r034_claude_sec107_116.py N 7 3      (4 s)
    counterexample (x in L_X): x index 0 d 1 L_X [0] singletons [1]
      counterexample (x in L_X): x index 0 d 1 L_X [0, 1] singletons [1]
    N: p 11 lambda 2  [N 11 2, 93 s]
          ('x in L_X', 'lemma as stated', False) 2640
          ('x in L_X', 'lemma as stated', True) 34320
          ('x in L_X', 'lemma with L_X minus {x}', True) 36960
          ('x not in L_X', 'lemma as stated', True) 116160
          ('x not in L_X', 'lemma with L_X minus {x}', True) 116160
    N 7 3: x not in L_X: as stated 10 584 of 10 584; x in L_X: as stated false in 1 008 of 5 544,
           with L_X minus {x} true in 5 544 of 5 544

    python3 audit_r034_claude_sec107_116.py C 13       (0.1 s)
    for every p in 5, 7, 11, 13 and every 2 <= k <= p-2: all k-subsets C, max |T| = 1,
    no nonempty solution B'; k = p-1: |T| = p-1 and a nonempty solution exists

    python3 audit_r034_claude_sec107_116.py Y 7 3      (0.3 s)
    Y: p 7 lambda 3
          ('k', 2, 'Y-kernel supported on y', True) 180
          ('k', 3, 'Y-kernel supported on y', True) 240
          ('k', 4, 'Y-kernel supported on y', True) 180
          ('k', 5, 'Y-kernel supported on y', True) 72
          ('k', 6, 'Y-kernel supported on y', False) 12

    python3 audit_r034_claude_sec107_116.py K 7 2 2    (153 s)
    K: p 7 lambda 2, y positions < 2
          ('k<=p-2', 'eps', 0, 'x in L', 'units == {K0}', True) 32928
          ('k<=p-2', 'eps', 0, 'x not in L', 'units == {K0}', True) 98784
          ('k<=p-2', 'eps', 1, 'x in L', 'units == {K0}', True) 1260
          ('k<=p-2', 'eps', 1, 'x not in L', 'units == {K0}', True) 7560
          ('k=p-1', 'eps', 0, 'x in L', 'units == {K0}', True) 588
          ('k=p-1', 'eps', 0, 'x not in L', 'units == {K0}', True) 1764
    python3 audit_r034_claude_sec107_116.py K 7 3 1    (79 s)
    K: p 7 lambda 3, y positions < 1
          ('k<=p-2', 'eps', 0, 'x in L', 'units == {K0}', True) 16464
          ('k<=p-2', 'eps', 0, 'x not in L', 'units == {K0}', True) 49392
          ('k<=p-2', 'eps', 1, 'x in L', 'units == {K0}', True) 630
          ('k<=p-2', 'eps', 1, 'x not in L', 'units == {K0}', True) 3780
          ('k=p-1', 'eps', 0, 'x in L', 'units == {K0}', True) 294
          ('k=p-1', 'eps', 0, 'x not in L', 'units == {K0}', True) 882

    python3 audit_r034_claude_sec107_116.py M 7 2 3 1  (77 s; |sigma| = 1, |L| = 3, X < Y)
    two rows: S=y X=z x 0 y 0 shifts (1,) L [('X', 0), ('X', 5), ('Y', 0)] eps 0
      two rows: S=y X=z x 0 y 0 shifts (2,) L [('X', 0), ('X', 3), ('Y', 0)] eps 0
    M: p 7 lambda 2, |sigma| = 1, |L| = 3, x positions < 1, GS [0, 1, 2]
          ('|L & {x,y}| =', 0, 'units', 1, 'rows', 0) 47304
          ('|L & {x,y}| =', 0, 'units', 1, 'rows', 1) 7884
          ('|L & {x,y}| =', 0, 'units', 2, 'rows', 0) 180
          ('|L & {x,y}| =', 0, 'units', 2, 'rows', 1) 72
          ('|L & {x,y}| =', 1, 'units', 1, 'rows', 0) 28296
          ('|L & {x,y}| =', 1, 'units', 1, 'rows', 1) 4716
          ('|L & {x,y}| =', 1, 'units', 2, 'rows', 0) 180
          ('|L & {x,y}| =', 1, 'units', 2, 'rows', 1) 72
          ('|L & {x,y}| =', 2, 'units', 1, 'rows', 0) 2160
          ('|L & {x,y}| =', 2, 'units', 1, 'rows', 1) 360
          ('|L & {x,y}| =', 2, 'units', 2, 'rows', 0) 372
          ('|L & {x,y}| =', 2, 'units', 2, 'rows', 1) 120
          ('|L & {x,y}| =', 2, 'units', 2, 'rows', 2) 12
    python3 audit_r034_claude_sec107_116.py D 7 2 1 7  (50 s; |sigma| = 2, |L| = 1)
    D: p 7 lambda 2, |sigma| = 2, |L| = 1, x positions < 7, GS [0, 1, 2]
          ('|L & {x,y}| =', 0, 'units', 1, 'rows', 0) 45360
          ('|L & {x,y}| =', 0, 'units', 1, 'rows', 1) 7560
          ('|L & {x,y}| =', 1, 'units', 1, 'rows', 0) 7560
          ('|L & {x,y}| =', 1, 'units', 1, 'rows', 1) 1260
    python3 audit_r034_claude_sec107_116.py D 7 2 2 1  (52 s; |sigma| = 2, |L| = 2)
    D: p 7 lambda 2, |sigma| = 2, |L| = 2, x positions < 1, GS [0, 1, 2]
          ('|L & {x,y}| =', 0, 'units', 1, 'rows', 0) 35532
          ('|L & {x,y}| =', 0, 'units', 1, 'rows', 1) 5922
          ('|L & {x,y}| =', 0, 'units', 2, 'rows', 0) 90
          ('|L & {x,y}| =', 0, 'units', 2, 'rows', 1) 36
          ('|L & {x,y}| =', 1, 'units', 1, 'rows', 0) 12960
          ('|L & {x,y}| =', 1, 'units', 1, 'rows', 1) 2160
          ('|L & {x,y}| =', 2, 'units', 1, 'rows', 0) 540
          ('|L & {x,y}| =', 2, 'units', 1, 'rows', 1) 90

The script takes s in each group and X < Y (the exchange of X and Y is a
symmetry), so its counts are half of the author's six-permutation counts:
252 * 14 = 3 528 (section 108), 126 * 14 = 1 764 (section 112).

### Verdict (sections 107 to 116)

R073, R074, R075, R076: second AI audit: no gap found (R074, R076 also for
x in L). R072: second AI audit: no gap found for x not in L_X; statement
false for x in L_X (hypothesis must be added; annotated). Conjecture of
section 109: false as worded when x, y in L (hypothesis annotated).

### For the next pass

Item 25b is finished up to section 116; new sections added by the research
session after 116 (if any) become item 25b-19. Item 26: proof files added
later. Item 29: papers/upper_bounds_Qp.tex must carry the hypotheses found in
runs 30 to 32 (l not in {x, y} in thm:mixed; L != {x, y} in thm:mixed2;
x not in L_X in the support and singleton lemmas; x, y not in L in the
|L| >= 3 conjecture). Re-audit angle for 107 to 116: R076 at k = p-1 (units
were {K_0} at p = 7 although the lemma fails), and the family "exactly one of
x, y in L" for |L| >= 3.

## Pass 2 of sections 1 to 4 (lines 1 to 104), 2026-12-18 (second AI audit, run 280, checklist item 25b-1)

Audited blob of the whole file: 8fc0674 (shallow clone; no research commit
after 2026-12-15). Scope: sections 1 to 4 reread completely. This pass does
what pass 1 left open (table rows 1 and 3 of section 4) and uses a new,
independent program for the whole table.

### By hand

- Proposition (R035), both directions, rederived: g is an algebra
  automorphism fixing the x_a, so the orbit sum of g^j(A) g^j(B) is
  Tr(AB), and AB splits by x-degree into P'P, sum_a x_a (lambda_a P +
  mu_a P'), sum_{a, a'} x_a x_a' lambda_a mu_a'; the diagonal vanishes
  (x_a^2 = 0) and the off-diagonal pairs give N_aa'. The x-degree
  components are independent because the x_a do not occur in W, which gives
  the converse. S(P, P') is exactly {Tr(lambda P + mu P')}. OK.
- dim I_2 = (9p - 3)/2: the group <g> of odd prime order p acts freely on
  the 3p variables of W (the w-shift 2 is nonzero modulo p) and on the
  C(3p, 2) pair monomials (an element of odd order cannot swap two
  variables), so there are C(3p, 2)/p orbits and the orbit sums are a basis
  of the invariants. OK.
- Cost bound k p ceil(p/m) + (9p - 3)/2: the residual of ALL gadgets is
  sum over a < a' of x_a x_a' N with N in I_2, hence at most dim I_2
  products (xi_k)(E_k). OK under the hypothesis recorded in pass 1 (every
  set of at most m rows, in a partition of the rows, must be coverable).
- Sections 2 and 3 are explicitly "not a proof" (search evidence and a
  reading); nothing is claimed.

### Test: the table of section 4, all three rows, by an independent program

    gcc -O2 -o sec4 audits/scripts/audit_r034_claude_sec4_pass2.c
    ./sec4 1 2 ; ./sec4 2 2 ; ./sec4 1 6 ; ./sec4 3 3 ; ./sec4 2 4      (about 30 s each for the three table rows)

    p 5, |P'| <= 1, |P| <= 6: pairs 3298571475, valid 810870, rows covered 0..5: 0 / 802870 / 7480 / 520 / 0 / 0
    p 5, |P'| <= 3, |P| <= 3: pairs 3009586875, valid 2849085, rows covered 0..5: 1299530 / 1388355 / 151680 / 9520 / 0 / 0
    p 5, |P'| <= 2, |P| <= 4: pairs 1465840500, valid 19621035, rows covered 0..5: 19031680 / 583355 / 5600 / 400 / 0 / 0
    (1, 2): pairs 42750, valid 2880, rows covered 0..5: 0 / 2080 / 760 / 40 / 0 / 0
    (2, 2): pairs 3249000, valid 69450, rows covered 0..5: 45360 / 22050 / 1920 / 120 / 0 / 0

All three rows of the table are reproduced exactly (pairs, valid, the six
histogram entries), and the two small cells agree with pass 1. The program
was written from the text (orbit classes of cubic and quartic monomials by
canonical bitmask, validity as a linear condition in P for fixed P',
elimination in F_2^85); r351.c was not read. The author's program was also
re-run for rows 1 and 3 (copy in a scratch directory: `python3 r351_gen.py 5`,
`./r351 1 6` 30 s, `./r351 3 3` 41 s): same two lines as the table.

Conventions confirmed by the counts (as recorded in pass 1): "pairs" are
tuples; P' = orbit representative + at most |P'| - 1 further monomials
added modulo 2 (so P' = 0 and P' without its representative occur), P a
nonempty set. "No pair covers four rows" holds in all three ranges.

### Not checked

The searches of section 2 (random and SAT; reported as evidence only).

### Verdict

second AI audit: no gap found (pass 2 of sections 1 to 4). File unchanged
in this pass.

## Pass 2 of sections 5 to 11 (lines 106 to 434), 2026-12-18 (run 281)

- Audited blob: 8fc067437a (shallow clone; the file is unchanged since the
  last auditor commit). Proof file NOT modified in this pass.
- Scope: sections 5 to 11 reread line by line. New angles, chosen from the
  "not checked" list of pass 1: (a) the p = 7 and p = 11 data line of
  section 6 "(1,2) is impossible" (author: SAT solver), now by exhaustive
  search without a solver AND by a hand proof valid for all p >= 7;
  (b) the hypothesis of Proposition R041 (section 11) tested exhaustively
  instead of on random instances, including the direction "hypothesis
  fails"; (c) the enumeration claim of section 9 ("solutions exactly for
  c = e = -3b/2"), which pass 1 did not touch; (d) section 10 by a second
  implementation, including the form of the x-degree-two remainder.
  Programs written from the text. Disclosure: the first 35 lines of the
  author's r365.py were displayed while looking for its result file (its
  enumeration ranges were seen: g, c in Z_p, b, e nonzero); my enumeration
  uses the full ranges and my own code. r353.py, r366 to r370 not read.

### Findings

Section 5. OK (reread; nothing to add to pass 1 and its remarks 2, 3).

Section 6, Proposition (linear lower bound). OK, rederived without the
text: a solution gives e_{i+j} = a_ij + b_ij; the slice structure gives
sum dim U_i + sum dim V_j rank-one terms; restriction to I x J keeps only
the terms of i in I and j in J; the restricted tensor has a third
flattening of rank |I + J| = 2m - 1 when 2m - 1 <= p; double counting
with weight pm.

Section 6, data line "p = 7: (1,2) UNSAT; p = 11: (1,2) UNSAT"
(r353_results.txt). CONFIRMED, and in fact it has a short hand proof,
which was not in the repository:

  Proposition A (auditor). Let p >= 7 (any integer, prime or not), K any
  field. There are no nonzero u_0, ..., u_{p-1} in K^p and subspaces
  V_0, V_1 of dimension at most 2 with e_{i+j} in <u_i> + V_j for all
  i in Z_p and j in {0, 1}. In particular the two-class problem has no
  solution with dim U_i <= 1, dim V_j <= 2 for p >= 7. More generally
  dimensions (1, n) are impossible when p > 4n.

  Proof. Put S = V_0 + V_1, dim S <= 4. Let X be the set of i with
  e_i in V_0 or e_{i+1} in V_1, and B the set of k with e_k in V_0 or
  e_k in V_1. Since V_0 and V_1 contain at most 2 basis vectors each,
  |X| <= 4, and B is empty iff X is empty. For i outside X:
  e_i = alpha u_i + v, e_{i+1} = alpha' u_i + v' with v in V_0, v' in V_1
  and alpha, alpha' nonzero (else e_i in V_0 or e_{i+1} in V_1), hence
  alpha' e_i - alpha e_{i+1} in S. So S contains a vector supported
  exactly on {i, i+1} for every i outside X, and e_k for every k in B.
  These vectors are the edge vectors of a graph on Z_p plus a root r:
  edges {i, i+1} for i outside X, edges {r, k} for k in B (an edge vector
  with support {i, i+1} and nonzero entries; e_k is the edge {r, k} after
  adding one coordinate, which does not change ranks of this family: the
  family is independent iff the edge set is a forest, by the usual
  leaf-removal argument, valid for arbitrary nonzero entries). If X is
  empty the cycle gives rank at least p - 1 >= 6 > 4. If X is nonempty
  the cycle edges form |X| paths (forest, p - |X| edges), and each path
  that contains an element of B can be joined to r by one more
  independent edge. So 4 >= dim S >= p - |X| + (number of paths meeting
  B). For p >= 9 this is false. For p = 7 or 8: |X| >= 3, so B is
  nonempty, so at least one path meets B, so |X| = 4 (p = 7 only) and
  exactly one path meets B. |X| = 4 forces V_0 = <e_s, e_t>,
  V_1 = <e_s', e_t'> with X = {s, t, s'-1, t'-1}; the edges {s, s+1} and
  {t, t+1} are removed, so s and t are the last vertices of two DIFFERENT
  paths, both meeting B: contradiction. For dimensions (1, n) the same
  count gives 2n >= p - |X| >= p - 2n (X nonempty) or 2n >= p - 1.  QED

  The proof uses only the two lines j = 0, 1, in agreement with the
  machine search below (no compatible pair (V_0, V_1) exists at p = 7).
  At p = 5 the count allows X empty with dim S = 4 = p - 1, and a (1,2)
  solution exists (section 6, pass 1). The other data of the line
  ((2,3) SAT at p = 7; UNKNOWN entries) remain not reproduced.

Section 6, heuristic and "character twists". Not a theorem; unchanged.

Section 9, enumeration claim ("solutions exactly for c = e = -3b/2").
OK. Over the full ranges g, b, c, e in Z_p (lambda = 3; p = 7, 11, 13)
the tuples covering at least five rows are exactly those with
c = e = -3b/2, b nonzero, and for each b exactly p - 4 values of g; no
tuple covers six rows. The count p - 4 is what section 10 predicts
(gamma is any row outside 0, lambda - 1, lambda, lambda + 1, scaled by
the multiplier taking -4/3 to b). The gadget of section 9 (b = -4/3,
c = e = 2, g = 1) is in the list with rows 0 to 4.

Section 10. OK. Second implementation, full expansion: 875 triples
(lambda, p, gamma), 2 <= lambda <= 11, p <= 61 (all gamma for p <= 23);
no term without x, x-linear part equal to the five rows, and the rest has
x-degree exactly two with a g-invariant coefficient at every pair
x_a x_a' (always exactly 5 pairs). Controls with gamma equal to one of
0, lambda - 1, lambda, lambda + 1 fail, as they must (a row counted
twice).

Section 11, Proposition R041. OK, and the hypothesis is sharp in the
following tested sense. Reading "pairwise distinct" as "the 2 + 3m rows
are distinct" (this also excludes a Z-triple with lambda v = (1 - lambda) v,
which happens when 2 lambda = 1 mod p, for example lambda = 4, p = 7):
for ALL gamma and ALL sets V, T at p = 5, 7 (lambda = 2 to 5), and all
sets with at most 3 spokes at p = 11 (lambda = 2, 3, 4) and 2 spokes at
p = 13 (lambda = 4), the identity holds whenever the rows are distinct
(2384 configurations, 0 failures). When rows collide the identity with R
taken as a set holds only in a minority of cases (for example 492 of
28630 at lambda = 3, p = 7): the hypothesis cannot be dropped, and the
statement does not claim those cases. Why the hypothesis suffices
(rederived): products are only A_i B_i with the same i; a hub addition
has its x index among the rows of its own spoke, so two spokes with
distinct rows have distinct hub additions, and none equals x_0 z_0; the
additions multiply only y_0 w_0 (cancelling the spoke leftover) and
x_gamma w_gamma (x-degree two).

### Tests

    gcc -O2 -o s6 audits/scripts/audit_r034_claude_sec6_pass2.c
    ./s6 5 ; ./s6 7                                   (0.03 s)
    python3 audits/scripts/audit_r034_claude_sec8_11_pass2.py     (5 min 17 s; part 3 is the slow part)

    solution: V_j = (3,20) (5,24) (6,9) (10,17) (12,18) ; u_i = 2 1 16 8 4
    p = 5, dims (1,2): 2-dim subspaces 155; nodes per depth: 38 255 52 1 1; complete assignments (stopped at the first): 1
    p = 7, dims (1,2): 2-dim subspaces 2667; nodes per depth: 2667 0 0 0 0 0 0; complete assignments: 0
    1. R041, exhaustive over gamma and all subsets V, T of nonzero parameters
       lambda 2 p  5 (at most  8 spokes): rows distinct:     12 configurations, identity holds in     12; rows not distinct:    1268, identity (with R as a set) holds in 56; most rows covered 5
       lambda 3 p  5 (at most  8 spokes): rows distinct:      8, holds in      8; not distinct:    1272, holds in 76
       lambda 2 p  7 (at most 12 spokes): rows distinct:     42, holds in     42; not distinct:   28630, holds in 444
       lambda 3 p  7 (at most 12 spokes): rows distinct:     42, holds in     42; not distinct:   28630, holds in 492
       lambda 4 p  7 (at most 12 spokes): rows distinct:     24, holds in     24; not distinct:   28648, holds in 576
       lambda 5 p  7 (at most 12 spokes): rows distinct:     42, holds in     42; not distinct:   28630, holds in 444
       lambda 3 p 11 (at most  3 spokes): rows distinct:    380, holds in    380; not distinct:   14481, holds in 670; most rows covered 11
       lambda 2 p 11 (at most  3 spokes): rows distinct:    380, holds in    380; not distinct:   14481, holds in 670; most rows covered 11
       lambda 4 p 11 (at most  3 spokes): rows distinct:    470, holds in    470; not distinct:   14391, holds in 540; most rows covered 11
       lambda 4 p 13 (at most  2 spokes): rows distinct:    984, holds in    984; not distinct:    2929, holds in 120; most rows covered 8
    2. triples (lambda, p, gamma): 875 failures: 0 ; number of pairs x_a x_a' in the remainder (set of values): [5]
       controls (gamma in {0, lambda-1, lambda, lambda+1}, p = 13, lambda = 3) accepted: 0
    3. p = 7: histogram of covered rows {1: 25, 2: 498, 3: 1284, 4: 576, 5: 18}; tuples with >= 5 rows: 18, of which c = e = -3b/2: 18; g per b: 3
       p = 11: histogram {1: 81, 2: 2430, 3: 8580, 4: 3480, 5: 70}; tuples with >= 5 rows: 70, of which c = e = -3b/2: 70; g per b: 7
       p = 13: histogram {1: 121, 2: 4308, 3: 17616, 4: 6408, 5: 108}; tuples with >= 5 rows: 108, of which c = e = -3b/2: 108; g per b: 9

(Lines of part 1 and 3 abbreviated here; the script prints them in full.
The p = 5 solution is the one found in pass 1. In the C program a vector
of F_2^p is an integer, bit k = e_k. The exhaustive search is over F_2;
Proposition A is over any field.)

### Not checked

Section 6: (2,3) SAT at p = 7 and the UNKNOWN entries; the three-class
data at p = 3 (pass 1 did p = 5). Section 8 (random search, evidence
only). Section 11: the 550 third products of r368.py, the 85 % greedy
figure and r370_results.txt. Cited results LB38, LB41, R039, R037.

### Verdict (sections 5 to 11, pass 2)

second AI audit: no gap found. One addition (Proposition A: hand proof of
a data line of section 6, for all p >= 7), recorded here only.

## Audit pass 2 of sections 12 to 14 (2026-12-18, run 282; item 25b-3): R042, R043, R044

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 8fc067437a
(last commit touching the file: a4366ca, an auditor commit; sections 12
to 14, lines 436 to 567, unchanged since pass 1). Scope: sections 12, 13,
14 read again completely, sections 9 to 11 as the interface. Angle of
this pass: the two items left open by pass 1 (the correction ranks 15,
53, 71 of the r376 checks; non-existence of tiles for N = 47 to 65), the
bound in the proof of R044 tested literally, and everything with a new
implementation (the pass 1 script was not imported). r376.py (42 lines)
was read this time, only to learn the author's integer representatives
and number of copies; r374.py, r375.py were not read; r375_l3.txt,
r375_l2.txt, r376_results.txt were used as data.

### Findings by statement

Section 12 (R042). Step (2) re-derived: the residual of x-degree two is
sum over pairs a < a' of x_a x_a' N_aa' with N_aa' a sum of orbit sums
of pure pair monomials; a (pairs) x (classes) matrix of rank r over F_2
is a sum of r rank-one matrices u v^T, giving r products (quadric in x)
* (invariant pure quadric). The number of classes is 3 (p-1)/2 + 3p =
(9p-3)/2 (types yy, zz, ww: (p-1)/2 each; yz, yw, zw: p each), which is
the "safe count". OK. The table and the witnesses were not re-done in
this pass (pass 1 multiplied out all stored witnesses).

Section 13 (R043). Nothing new in this pass (hand check of the
translated hub repeated: OK).

Section 14 (R044).
- Proposition, proof re-read step by step: OK. Additional point checked:
  in a tile no parameter is 0 modulo N (the triple would contain the
  residue 0 three times), and the three elements of a triple are
  distinct modulo N, so the tile condition is an exact cover of
  Z_N minus {0, gamma} by triples t{lam-1, lam, lam+1}, v{lam, 1-lam,
  -lam}; it depends only on the residues of t, v modulo N, while the
  constant C depends on the integer representatives (pass 1, remark 2).
- The bound in the proof, (1+m) p J + (p - J N) p + (9p-3)/2 with
  p - J N <= N + hi - lo, tested LITERALLY (every product of the
  decomposition multiplied out, corrections taken as one product per
  orbit class, sum compared with Q_p) for the tiles N = 5, 8, 11 at
  p = 29, 31, 37 (J = 0: no copy fits, trivial decomposition), 43, 53,
  61, 67: the sum equals Q_p and the number of products is below the
  bound in every instance. At p = 61, N = 8 the total 2821 is the
  author's figure in r376_results.txt.
- Correction ranks of the three checks (remark (ii): "15, 53, 71"):
  REPRODUCED with the author's tiles and representatives (N = 8, gamma 4,
  Z5 Z7 at p = 61: 3 copies, 24 rows, rank 15; N = 11, gamma 8, Z3 Z5 S7
  at p = 101: 6 copies, 66 rows, rank 53; N = 20, gamma 7, Z1 S4 Z5 S11
  Z13 Z17 at p = 197: 5 copies, 100 rows, rank 71); the identity (x-free
  part 0, x-linear part = covered rows, rest of x-degree 2) holds in the
  three instances. In all three the rank equals the number of orbit
  classes that occur. This closes the pass 1 item.
- Tiles, exhaustive (exact cover by depth-first search, all gamma, no
  solver, 0.1 s for N <= 68). lambda = 3: tiles exist for
  N = 5, 8, 11, 17, 20, 32, 44, 59, 68 and for NO other N = 2 mod 3 below
  68; in particular none for N = 47, 50, 53, 56, 62, 65 (pass 1 item,
  closed; agrees with "max triples < m" in r375_l3.txt, which came from
  a MaxSAT solver). lambda = 2 (remark (iii): "N = 5, 8, 11, 20, 35,
  44"): exactly these for N <= 68. OK.
- By-product (not a defect; the text says the search "stopped at N = 68
  for time"). Continuing the same exhaustive search:
  lambda = 3, 71 <= N <= 125: exactly two tiles, N = 80 (m = 26) and N = 122 (m = 40):
      N = 80: gamma 1; S: 53, 36, 64; Z: 13, 33, 7, 1, 39, 25, 15, 29, 11, 3, 37,
      23, 17, 31, 9, 76, 5, 35, 20, 28, 12, 21, 19   (parameters modulo 80)
      N = 122: gamma 61; S: 86, 110, 96, 44, 90, 118, 30, 112, 42, 108; Z: 41, 51, 5, 33, 47, 7,
      27, 25, 111, 43, 9, 49, 37, 35, 83, 105, 13, 29, 119, 45, 55, 53, 57, 91, 107, 121, 23, 63,
      103, 101   (parameters modulo 122)
  They give (1+m)/(2+3m) = 27/80 = 0.3375 and 41/122 = 0.33607, both below
  23/68 = 0.33824, so by R044
      sigma(Q_p^(lambda=3)) <= (41/122) p^2 + O(p).
  Checked: the N integers are distinct modulo N (Python, independent of
  the C search); with the parameters reduced to (-N/2, N/2] the ranges
  are hi - lo = 261 and 354, and the translated-copies identity was
  expanded for N = 80 at p = 401 (2 copies, 160 rows), p = 499 (3 copies,
  240 rows) and for N = 122 at p = 523 (2 copies, 244 rows), p = 647
  (3 copies, 366 rows): x-free part 0, x-linear part equal to the covered
  rows, rest of x-degree 2 (ranks 161, 217, 250, 343). No tile for the
  other N = 2 mod 3 in 71 <= N <= 125 (N = 116 took 67 million nodes,
  between 5 and 15 minutes with other jobs running). N = 128 onward: not
  searched (the C program uses 128-bit masks, N <= 127).
  lambda = 2, 71 <= N <= 125: exactly one tile, N = 77 (m = 25, gamma 7;
  verified as a tile; of no use, LB34 has the coefficient 1/3).
  The registry row R044, R052 and the manuscript still say 23/68; the
  auditor did not edit them (a note is appended to the proof file).

### Tests

    gcc -O2 -o t14 audits/scripts/audit_r034_claude_sec14_pass2.c
    ./t14 3 5 68 > l3a.txt ; ./t14 3 69 127 > l3.txt ; ./t14 2 5 127 > l2.txt
    python3 audits/scripts/audit_r034_claude_sec12_14_pass2.py l3a.txt l3.txt l2.txt     (0.8 s)

Run times of the C program: N <= 68: 0.1 s; lambda = 3, N = 69 to 113:
about 40 s (N = 92: 4.6 million nodes, N = 104: 1.1 million), N = 116:
67 million nodes, between 5 and 15 minutes; lambda = 2 to N = 125: about 40 s. Output (shortened):

    lambda 3: TILE for N = 5, 8, 11, 17, 20, 32, 44, 59, 68, 80, 122; "no tile (all gamma)" for every other
              N = 2 mod 3, 14 <= N <= 125 (nodes between 23 and 67403569)
    lambda 2: TILE for N = 5, 8, 11, 20, 35, 44, 77; no tile for every other N = 2 mod 3, 14 <= N <= 125
    1. every TILE line of the C program: tile True (18 lines); the nine tiles of r375_l3.txt and N = 80, 122: True
    2. p  61 N  8 copies 3 rows covered 24 orbit products 549 identity True rank 15 (pairs 27, classes 15)
       p 101 N 11 copies 6 rows covered 66 orbit products 2424 identity True rank 53 (pairs 78, classes 53)
       p 197 N 20 copies 5 rows covered 100 orbit products 6895 identity True rank 71 (pairs 125, classes 71)
       new tile N 80 (m 26), p 401: hi - lo = 261, copies 2 rows covered 160 orbit products per orbit 54 identity True rank 161
       new tile N 80 (m 26), p 499: hi - lo = 261, copies 3 rows covered 240 orbit products per orbit 81 identity True rank 217
       new tile N 122 (m 40), p 523: hi - lo = 354, copies 2 rows covered 244 orbit products per orbit 82 identity True rank 250
       new tile N 122 (m 40), p 647: hi - lo = 354, copies 3 rows covered 366 orbit products per orbit 123 identity True rank 343
    3. p 29 tile N  5: copies 4, products 510 (corrections 17) <= bound of the proof 622: True; sum equals Q_p: True
       p 31 tile N  5: copies 4, products 606 (corrections 17) <= 727: True; True
       p 37 tile N  8: copies 0, products 1369 (corrections 0) <= 1534: True; True
       p 43 tile N  8: copies 1, products 1643 (corrections 9) <= 1826: True; True
       p 53 tile N  8: copies 2, products 2292 (corrections 13) <= 2516: True; True
       p 61 tile N  8: copies 3, products 2821 (corrections 15) <= 3079: True; True
       p 67 tile N 11: copies 3, products 3107 (corrections 25) <= 3382: True; True
       control (one hub addition removed): x-linear part has 9 classes instead of 8

### Not checked in this pass

Sections 12, 13: the tables and witnesses (pass 1). The claim "up to 40
optimal packings" of r373.py. Section 14: tiles for lambda = 3 with
N >= 128; whether the exact-cover search has a structural explanation
(tiles are rare: eleven values of N up to 125).

### Verdict (sections 12 to 14, pass 2)

second AI audit: no gap found. Both open items of pass 1 closed. One
addition: tiles with N = 80 and N = 122 for lambda = 3 (coefficients
27/80 and 41/122, the second is the best known: 0.33607 against 23/68).

## Audit pass 2 of sections 15 to 27 (2026-12-18, run 282; item 25b-4)

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 8fc067437a
before the auditor note of this run (sections 15 to 27, lines 569 to
986, unchanged since pass 1 except for the pass 1 annotations). Scope of
this pass, stated exactly: sections 15, 26, 27 re-read completely and
rederived (the three hand arguments of the block); sections 16 to 25
re-read once, NOT re-derived and not re-tested, except the p = 11 lines
and the p = 7, lambda = 3 line of the table of section 24, which pass 1
had left out. Angle: the lemmas of sections 26 and 27 as full statements
(pass 1 had tested only the invariants), exhaustively in the linear form
l, with a new implementation. No repository script was read in this pass.

### Findings by statement

- Section 15, proposition (rows <= monomials): OK (rederived: Tr(v m) is
  0 or one orbit sum of size p; T_a is one orbit sum; the three row
  formulas).
- Section 26, lemma (line picture): OK. Rederived: (d_1, d_2) is
  invariant and separates the p^2 classes; for m = z_j w_k and t = y_i
  the point is (j - i, k - lam i), on d_2 - lam d_1 = k - lam j; each
  phi_m is a bijection onto its line; L(m) meets the diagonal at row(m).
  Machine: for every l in W (all 2^15 at p = 5; 4000 random at p = 7)
  and 210 random sums P of one to four cross monomials, the classes of
  Tr(l P), computed directly as least translates, are exactly those
  predicted by the placed points and the stars: 5.2 million pairs
  (P, l), no failure.
- Section 26, consequence 2 (harmonic iff lambda in {-1, 2, 1/2}): OK.
  Side remark: at p = 5, lambda = 3 = 1/2 is harmonic, and the test
  below finds a single product with three rows there, as it should;
  the two-row statement of section 25 is for p = 7, 11.
- Section 27, invariants and star table: OK (six rows rederived; edge
  counts p(p-1)/2 per type confirmed).
- Section 27, "the classes [t m_0] for distinct t are distinct": OK for a
  cross monomial m_0 (the variable of m_0 in the group not containing t
  pins the translation); it would be FALSE for a same-group m_0 (for
  m_0 = y_i y_{i+s}: t = y_{i+2s} and t' = y_{i-s} give the same class).
  Section 25 fixes m_0 cross-type, so no issue; recorded because the
  sentence does not repeat the hypothesis.
- Section 27, the criterion in terms of edges and points: OK. Machine:
  for every (P, m_0, l, a) the direct statement "Tr(l P) + T_a lies in
  span(M_0)" (M_0 computed directly, 3p - 2 distinct classes) is
  equivalent to "every surviving edge of the two types of m_0's kind
  contains c(m_0), no edge survives in the other four types, and every
  surviving point other than (a, a) lies on L(m_0)" (with (a, a)
  toggled): 26.2 million cases, no failure.
- Section 27, support bound: OK under the two exclusions already
  recorded by pass 1 (item 5 of the run 22 revision: m_0 not in P, and
  Tr(P m_0) = 0), which were rederived independently in this pass before
  reading that item, and are now machine-confirmed: (i) for arbitrary P
  the bound is false exactly in the situation "singly occupied line at
  c(m_0), kind of m_0" (912 (P, l) cases found; for example p = 5,
  lambda = 3, P = y_2 z_1 + y_3 w_4, m_0 = y_3 z_2, l = y_3); (ii) for
  P with Tr(P m_0) = 0 and m_0 not in P this situation never occurs
  (142 configurations) and the leaves of the star at a singly occupied
  line value are contained in (other centres of the kind) + {c(m_0)},
  hence |alpha| <= #centres + 1: 43 000 inclusions, no failure, the
  bound is attained (slack 0). No new annotation is needed: the text of
  item 5 of the run 22 revision is accurate.
- Section 24, table: the lines not re-run by pass 1 are now reproduced
  with the pass 1 enumeration (auditor's convention, written without the
  author's code): p = 11, lambda = 2 and 3: 8 660 850 products, at most 3
  diagonals overall, with junk <= 2 only (1,0): 330 and (1,2): 12 870,
  at least 3 junk classes when 3 diagonals are hit; p = 7, lambda = 3:
  898 338 products, (1,0): 210, (1,2): 4 914. All as stated.

### Tests

    S=audits/scripts/audit_r034_claude_sec26_27_pass2.py
    python3 $S 5 2 60 1 ; python3 $S 5 3 60 2 ; python3 $S 5 4 30 3 ; python3 $S 7 3 30 4 ; python3 $S 7 2 30 5   (8 min in total)
    python3 audits/scripts/audit_r034_claude_sec15_27.py diag24 11 2     (same for "11 3", "7 3"; about 3 min each)

    p 5 lambda 2 : invariants constant on orbits and bijective; classes per type: 25 and 10
      test 1 (line picture + stars == direct classes): (P, l) pairs 1966080 failures 0
      test 2 (criterion == star-lemma conditions): (P, m0, l, a) cases 9830400 failures 0; rows covered per (P, m0): {1: 38, 2: 22}
      test 3 (support bound, only for P with Tr(P m0) = 0 and m0 not in P: 40 of 60 configurations): leaf inclusions checked 20776 , inequalities 20776 , failures 0; least slack 0
             invalid P with a singly occupied line at c(m0) of the kind of m0 (star absorbed, no bound): 136 (P, l) cases; valid P: 0
    p 5 lambda 3 : test 1: 1966080, 0; test 2: 9830400, 0; rows {1: 39, 2: 20, 3: 1}; test 3: 41 of 60, 16552, 0, slack 0; absorbed 648; valid P: 0
    p 5 lambda 4 : test 1: 983040, 0; test 2: 4915200, 0; rows {1: 17, 2: 13}; test 3: 20 of 30, 5712, 0, slack 0; absorbed 128; valid P: 0
    p 7 lambda 3 : test 1: 120000, 0; test 2: 840000, 0; test 3: 21 of 30, 30 inclusions, 0 failures
    p 7 lambda 2 : test 1: 120000, 0; test 2: 840000, 0; test 3: 20 of 30, 54 inclusions, 0 failures
    diag24 (auditor convention): p 11 lambda 2 products 8660850 | max diagonals overall 3 | with junk <= 2: {(1, 0): 330, (1, 2): 12870} | min junk when 3 diagonals: 3
    diag24 (auditor convention): p 11 lambda 3 products 8660850 | max diagonals overall 3 | with junk <= 2: {(1, 0): 330, (1, 2): 12870} | min junk when 3 diagonals: 3
    diag24 (auditor convention): p 7 lambda 3 products 898338 | max diagonals overall 3 | with junk <= 2: {(1, 0): 210, (1, 2): 4914} | min junk when 3 diagonals: 3

(The "rows covered" counts include l = 0 and, for a third of the
configurations, P without the validity condition; at p = 7 the forms l
are sampled, so the row counts there mean nothing and test 3 is nearly
vacuous. The exhaustive statements are those at p = 5.)

### Not checked in this pass

Sections 16 to 23 and 25 (pass 1 only). The table of section 15 is still
not reproduced independently (pass 1 re-ran one line with the author's
r377.py). Every SAT run of sections 18 to 22 (no solver available).

### Verdict (sections 15 to 27, pass 2)

second AI audit: no gap found. The proof file was not edited for this
item.

## Audit pass 2 of sections 28 to 32 (2026-12-19, run 283; item 25b-5): R045 to R049

Audited text: proofs/R034_GENERALIZATION_CLAUDE_01.md lines 988 to 1214
(blob 3e45643 of the file at HEAD ee51091; the last commits touching the
file are auditor commits; sections 28 to 32 are unchanged since pass 1,
run 23, apart from the pass 1 annotations). Re-read completely.

Angle of this pass (pass 1 leftover): the negative (UNSAT) lines of
sections 30 and 31, which pass 1 could not reproduce for lack of a SAT
solver. Decided here by exhaustive search and by linear algebra, with no
solver. Positive statements (witnesses) were verified in pass 1 and are
not redone.

### Model (rederived, no gap)

With LB34's pure parts fixed, row \(a\) has the vector
\(v_a=b_a+\sum_tc_{a,t}\kappa_t\in W^{2k}\), \(b_a\) = LB34's linear parts
of \(x_a\), \(\kappa_t\) a basis of \(K\). The coefficient of
\(x_ax_{a'}\) in the orbit sum is \(N_{aa'}=\beta(v_a,v_{a'})\) with
\(\beta(u,v)=\sum_i\operatorname{Tr}(u_{i,A}v_{i,B}+v_{i,A}u_{i,B})\),
symmetric, zero on the diagonal, values in the invariant pure quadrics
(21 orbit classes at \(p=5\), 30 at \(p=7\), 48 at \(p=11\), 57 at
\(p=13\)). The least number of corrections \(\xi\cdot E\) is the rank
of the family \((N_{aa'})_{a<a'}\) (pass 1, item 1). The tables of
\(\beta\) on \(\{b_a\}\cup\{\kappa_t\}\) were built by
`audits/scripts/audit_r034_claude_sec30_pass2.py` (own LB34, nothing
imported from experiments/a-strength) and validated against the direct
expansion of the orbit sum: LB34 point rank 3, 4, 5, 6 at
\(p=5,7,11,13\), and 300 random kernel changes per prime with table rank
equal to the direct flattening rank in 300 of 300 cases.
\(\dim K=12,37,37,83\) as in section 28 (with the pass 1 value 83).

### Finding 1: "lambda = 2, p = 5, r = 1: UNSAT" (section 30). CONFIRMED exhaustively.

Rank \(\le1\) means: all ten \(N_{aa'}\) lie in one line \(\{0,E\}\).
`audits/scripts/audit_r034_claude_sec30_pass2.c` enumerates all
\(2^{24}\) choices \((c_0,c_1)\); once \(E=N_{01}\ne0\) is known, the
admissible \(c_a\) of each later row are the solutions of a linear
system (\(N_{ja}\bmod E=0\), \(j<a\)), all of which are tried; while all
\(N\) so far vanish the next row is enumerated in full.

```
$ python3 audits/scripts/audit_r034_claude_sec30_pass2.py 5 > tables.h
p 5 k 2 dim W^{2k} 60 classes of pure quadrics 21 dim K 12
LB34 point: rank from tables 3 | direct flattening rank 3
300 random kernel changes: table rank == direct flattening rank in 300 | rank histogram [(5, 1), (6, 3), (7, 10), (8, 34), (9, 79), (10, 173)]
$ gcc -O2 -I. -o sec30 audits/scripts/audit_r034_claude_sec30_pass2.c
$ ./sec30 selftest
selftest depth 1 (solvable by construction): 1999 systems, mismatches 0, total solutions 7503
selftest: 1999 systems, mismatches 0, nonempty 0, total solutions 0
$ ./sec30 planted 1        (also seeds 2, 3: planted solution found each time)
planted E=739524 c = 966 2153 2163 3153 3327
SOLUTION E=739524 c = 966 2153 2163 3153 3327
$ ./sec30                  (7.6 s)
nodes by depth: 1 4096 16777216 30296 0 0
linear systems solved: 16805192
solutions with all N_{aa'} in one line (rank <= 1): 0
```

So no choice of linear parts gives rank \(\le1\): with LB34's pure parts
at \(p=5\), \(10+2=12\) is optimal inside the class (two orbits plus
corrections of the shape \(\xi\cdot E\); scope as in the pass 1
annotation of section 30). The search dies at row 3: 30 296 triples
\((c_0,c_1,c_2)\) are consistent, none extends. The solver was checked
against brute force over all 4096 \(c\) (no mismatch) and the whole
search against three planted rank-one instances.

### Finding 2: "p = 7: no single row" (section 31). CONFIRMED.

If only row \(a\) moves, the \(N_{bb'}\) with \(b,b'\ne a\) are fixed;
let \(F\) be their span. LB34's rank is 4, target 3. For rows 2, 4, 6,
\(\dim F=4\) already. For rows 0, 1, 3, 5, \(\dim F=3\), so every
\(N_{ab}(c_a)\) (affine in \(c_a\)) must lie in \(F\): one linear system
in 37 unknowns, which has no solution in each of the four cases. The
same computation gives "no single row" at \(p=11\) (target 4) and
\(p=13\) (target 5); at \(p=5\) (target 2) rows 0, 2, 3, 4 are
impossible and row 1 is not decided by this argument (fixed rank 1).

### Finding 3: "p = 7: among the 21 pairs exactly {0,1} and {3,5} work" (section 31). PARTLY confirmed.

Same idea for a pair \(S\): when the fixed part has rank exactly 3, both
rows must send their \(N_{ab}\), \(b\notin S\), into \(F\) (two linear
systems) and \(N_{aa'}\in F\) is then checked over the two affine
solution spaces completely.

```
$ python3 audits/scripts/audit_r034_claude_sec30_pass2.py 7 2>&1 >/dev/null | grep ^pair
pair (0, 1) : WORKS (rank <= 3 reachable) (solution spaces of dimension 10, 10, searched completely)
pair (3, 5) : WORKS (rank <= 3 reachable) (solution spaces of dimension 11, 11, searched completely)
impossible: (0,2) (0,6) (1,2) (1,6) (3,4) (3,6) (4,5) (5,6) (linear system of one row has no solution); (2,6) (4,6) (fixed rank 4)
NOT DECIDED here (fixed rank 1 or 2 < 3): (0,3) (0,4) (0,5) (1,3) (1,4) (1,5) (2,3) (2,4) (2,5)
```

(the last two lines are a summary of the 19 remaining output lines). So
the two working pairs are confirmed, ten pairs are confirmed impossible,
and nine pairs remain unreproduced (the author's statement says they are
UNSAT; nothing found here contradicts it).

A necessary condition (fixed part of rank at most the target) was also
run on all pairs and triples: \(p=11\): 29 of 55 pairs and 137 of 165
triples pass; \(\{0,3,9\}\) passes. It is too weak to decide "all 55
pairs UNSAT" at \(p=11\).

### Not reproduced in this pass

"48 is optimal at \(p=11\)" (\(r=3\) UNSAT, 11 rows of 37 kernel bits),
"24 is optimal at \(p=7\), \(\lambda=3\)" (\(r=2\) UNSAT), the nine
undecided pairs at \(p=7\), the pair and triple statements at \(p=11\),
"three monomials is UNSAT at \(p=7\)" (section 32), all UNKNOWN lines and
solver times. None of them supports a registry bound.

### Verdict

Sections 28 to 32, pass 2: second AI audit: no gap found. No GAP, no
ERROR, no repair; the proof file was not edited in this pass.


## Audit pass 2 of sections 33, 34 (2026-12-19, run 284; item 25b-6): R050

Audited text: proofs/R034_GENERALIZATION_CLAUDE_01.md lines 1216 to 1348
(blob 3e456433cd of the file at HEAD c3359d1; the last commits touching
the file are auditor commits; sections 33, 34 are unchanged since pass 1,
run 23). Both sections re-read completely, together with the owner's
`experiments/exterior-lb/r034_generalization/construct.py` (the two-row
triple and the monomial row are not displayed in section 33 and were
taken from `construct.py`: `triple(p, 3k, three=False)` is the displayed
triple without the term \(x_{r+2}w_{r+2b+2}\) of \(A\) and with the single
correction \((x_rx_{r+1})R_{01}(r)\)).

Angles of this pass (different from pass 1, which redid the proofs term by
term and expanded the constructions for n <= 100):

1. a machine proof that does not depend on p;
2. direct expansion on a larger range, with an implementation written
   from the text;
3. the pass 1 leftover (the cardinality claims "three is UNSAT at p = 7"
   of section 32 and "six or fewer UNSAT at p = 11" of section 33),
   attacked by exhaustive enumeration without a SAT solver.

### 1. Proof independent of p

Let \(\mathcal E\) be the exterior algebra over \(\mathbb F_2\) on
variables \(x_L\) (\(L\) a label), \(y_h,z_h\) (\(h\in\frac12\mathbb Z\))
and \(w_c\) (\(c\in\mathbb Z\)), and \(\tau\) the automorphism
\(y_h\mapsto y_{h+1/2}\), \(z_h\mapsto z_{h+1/2}\), \(w_c\mapsto w_{c+1}\).
For odd \(n\), reduction of the indices modulo \(n\) (with
\(\frac12\mapsto2^{-1}\)) is an algebra homomorphism onto the algebra of
\(Q_n\) (squares stay zero), it carries \(\tau^2\) to the code translation
\(g\), and \(\sum_{b\in\mathbb Z/n}g^b=\sum_{s\in\mathbb Z/n}\tau^s\)
because \(n\) is odd. So the orbit sum of the reduction of a monomial
depends only on its class modulo \(\tau\), and an identity between
\(\tau\)-classes gives the identity of orbit sums for every odd \(n\) for
which the labels are distinct rows. The indices \(3k\equiv-1\)
(\(n\equiv1\)) and \(r_*\equiv-2\) (\(n\equiv2\)) occur in \(y,z,w\)
indices only modulo \(n\) and are replaced by \(-1\), \(-2\). A monomial
without \(y,z,w\) variable would have orbit sum \(n\) times itself; the
script asserts that none occurs.

Identities checked between classes (all true):

- LB34 triple at \(r\): orbit products plus the three corrections = rows
  \(r,r+1,r+2\); two-row triple: orbit products plus
  \((x_rx_{r+1})R_{01}(r)\) = rows \(r,r+1\); monomial row (checked at
  \(r=0\), general \(r\) by the symmetry \(x_a\mapsto x_{a+r}\),
  \(z_c\mapsto z_{c+r}\), \(w_c\mapsto w_{c+r}\) of \(Q\)).
- \(n\equiv1\): change of triple 0 is \(x_0x_1T_1\), change of the
  monomial row is \(x_0x_1T_{-1}\), total \(x_0x_1R_{01}(0)\).
- \(n\equiv2\): change of triple 0 is
  \(x_0x_1R_{01}(0)+x_0x_2T_4+x_0\,\mathrm{row}_0\); change of triple 3
  is \(x_3x_4T_4\); change of the two-row triple is
  \(x_0x_{n-2}T_2+x_0x_{n-1}R_{12}+x_0\,\mathrm{row}_0\); and
  \(\Delta\) = (LB34 corrections \(x_0x_1R_{01}(0)\),
  \((x_0x_2+x_3x_4)R_{02}(0)\)) + (displayed corrections
  \((x_0x_2+x_3x_4+x_0x_{n-2})T_2\), \(x_0x_{n-1}R_{12}\)).

Labels used: \(0,1,2,n-1\) for \(n\equiv1\) (distinct for \(n\ge7\));
\(0,\dots,5,n-2,n-1\) for \(n\equiv2\) (distinct for \(n\ge11\)). Hence
both theorems hold for every odd \(n\) prime to 3 in the stated ranges,
given LB34; primality is not used (pass 1 had observed this numerically).

Count of corrections, rechecked against `construct.py`: LB34 merged list
is \(R_{01}(0),R_{01}(3),\dots,R_{01}(3k),R_{12}\) (\(k+2\) quadrics) in
both residue classes (for \(n\equiv2\) the last one is the correction of
the two-row triple, \(R_{01}(3k)=R_{02}(3k-3)\)); the list "LB34's
corrections" in the proof of section 34, with \(j=k-1\) giving
\(x_{3k}x_{3k+1}R_{01}(3k)\), is this list. OK.

### 2. Direct expansion

Every odd \(n\) prime to 3, \(7\le n\le160\) (51 values, 16 of them
composite): the decomposition built from the displayed formulas with
exactly the displayed corrections expands to \(Q_n\) and has
\((k+1)n+k+1\) products. No failure.

By-product (MINOR, remark only): the construction of section 34 also
works at \(n=5\) (\(k=1\), \(r_*=3\): the changes "triple 3" and
"two-row triple" fall on the same product; the list of corrections is
\((x_0x_2+x_3x_4+x_0x_3)T_2\) and \((x_1x_2+x_0x_4)R_{12}\)): the
expansion equals \(Q_5\) with 12 products. So the hypothesis
\(p\ge11\) is sufficient but \(p=5\) is not an exception of the closed
form, and \(\sigma(Q_5)\le12\) needs no stored witness. (Not covered by
the p-independent proof of part 1, whose labels 3 and \(n-2\) coincide
at \(n=5\); checked by expansion only.) Noted in the proof file.

### 3. Cardinality claims, without a solver

Model exactly as in the header of `r393.py` (joint kernel
\(K=\{(l_i,m_i)_i:\sum_i\operatorname{Tr}(l_iP_i+m_iP'_i)=0\}\), rank of
the flattening of \(N_{aa'}\)), pure parts of LB34, EVERY row allowed to
move (the SAT runs of section 32 allowed two or three rows, so this is a
stronger statement). A configuration with at most \(D\) changed
coefficients is a set of rows, each with a nonzero element of \(K\), of
total weight at most \(D\); all of them are enumerated (up to the
simultaneous translation of all rows, a symmetry) and the rank of the
\(\binom p2\times\frac{9p-3}2\) matrix is computed.

| p | LB34 rank | elements of K of weight 1 / 2 / 3 | configurations, D = 3 | rank <= k + 1 |
|---|---|---|---|---|
| 7 | 4 | 27 / 359 / 3142 | 562 800 | none |
| 11 | 5 | 8 / 48 / 217 | 169 257 | none |
| 13 | 6 | 49 / 1200 / 19602 | 17 689 542 | none |

Positive controls: the LB34 rank is \(k+2\); the closed forms of
sections 33 (four coefficients, p = 7, 13) and 34 (eight coefficients,
p = 11) consist of elements of \(K\) and give rank \(k+1\).

Result: "three is UNSAT at p = 7" (section 32) CONFIRMED, for all rows
and also at p = 13; so four changed coefficients is the minimum at
p = 7, 13. At p = 11 only "three or fewer impossible" is established;
"six or fewer UNSAT" (and whether seven is possible) stays unreproduced.
It looks within reach of a C program: \(K\) at p = 11 has only 8, 48,
217 elements of weight 1, 2, 3, the elements of weight 4 to 6 can be
found by meeting in the middle on the 264 coordinates, and the count of
configurations is dominated by six rows of weight 1
(about \(88^6/720/11\approx6\cdot10^7\)).

### Tests

    python3 audits/scripts/audit_r034_claude_sec33_34_pass2.py 160     (2 s)

    formal: LB34 triple = rows r, r+1, r+2 : True
    formal: LB34 two-row triple = rows r, r+1 : True
    formal, n = 1 mod 3: change of triple 0 is x0 x1 T_1 : True
    formal, n = 1 mod 3: change of the monomial row is x0 x1 T_{-1} : True
    formal, n = 1 mod 3: total change = x0 x1 R01(0) : True
    formal: monomial row : True
    formal, n = 2 mod 3: change of triple 0 = x0x1 R01(0) + x0x2 T_4 + x0 row_0 : True
    formal, n = 2 mod 3: change of triple 3 = x3 x4 T_4 : True
    formal, n = 2 mod 3: change of the two-row triple = x0 x_{n-2} T_2 + x0 x_{n-1} R12 + x0 row_0 : True
    formal, n = 2 mod 3: Delta = (LB34 corrections) + (displayed corrections) : True
    formal part all true: True
    n = 1 mod 3, expansion equals Q_n with (k+1)n + k + 1 products: [7, 13, 19, 25, ..., 151, 157]   (26 values)
    n = 2 mod 3, expansion equals Q_n with (k+1)n + k + 1 products: [11, 17, 23, 29, ..., 149, 155]  (25 values)
    failures: []
    n = 5 (outside the hypothesis p >= 7 / p >= 11): (True, 12, 12)

    python3 audits/scripts/audit_r034_claude_sec32_delta_pass2.py 7 3     (3 s)
    python3 audits/scripts/audit_r034_claude_sec32_delta_pass2.py 11 3    (2 s)
    python3 audits/scripts/audit_r034_claude_sec32_delta_pass2.py 13 3    (4 minutes)

    p 7 bases 3 coordinates 126 invariant quadric classes seen 30 LB34 rank 4 (k + 2 = 4 )
    positive control: closed form changes 4 coefficients, all row changes in K, rank 3
    elements of K of weight 1, 2, 3: 27 359 3142
    configurations tested (up to simultaneous translation, some counted twice): 562800
    configurations with rank <= 3 : 0
    p 11 ... LB34 rank 5; positive control: 8 coefficients, rank 4; K: 8 48 217; 169257 tested; rank <= 4 : 0
    p 13 ... LB34 rank 6; positive control: 4 coefficients, rank 5; K: 49 1200 19602; 17689542 tested; rank <= 5 : 0

### Not checked

"Six or fewer UNSAT" at p = 11 beyond D = 3; r394.py and its logs; the
lambda = 3 witness of section 33 (verified in pass 1, not again). The
enumeration of part 3 has no independent second implementation; its
checks are the positive controls and the dimension 30 / 48 / 57 of the
invariant quadrics, equal to (9p - 3)/2.

### Verdict

Sections 33, 34, pass 2: second AI audit: no gap found. No GAP, no
ERROR, no repair; one remark (n = 5) appended to the proof file.

## Audit pass 2026-12-19 (run 285): sections 35 to 39, second pass (R051, R052)

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 4a5493f58a
(HEAD e591947), lines 1350 to 1480, read again completely. Re-audit by
rule (b) (no research commit since ef94e26). Angle of this pass: the
block list of section 37 typed a second time from the displayed text and
compared, as a formal sum of (x-pair, trace class) terms, with the
residual of an implementation of sections 10, 11 that pass 1 did not use;
R052 evaluated on tiles it had never been evaluated on (N = 32, 44, 59 of
r375_l3.txt; the auditor's tiles N = 80, 122 of run 282); explicit linear
terms for every tile.

### Findings by statement

- Section 35 (R051) and section 37, block list. Rederived by hand from
  the x-linear terms as displayed in section 37: for one orbit product
  with factors A = sum_a x_a l_a + (pure), B = sum_b x_b l'_b + (pure),
  the x-degree-two part of sum_j g^j(AB) is sum_{a != b} x_a x_b
  Tr(l_a l'_b), because g fixes x. Hub: the 1 + 2 m_Z + m_S x-terms of
  A_0 against x_gamma w_gamma. Z-spoke: 2 x-terms of A against 1 of B.
  S-spoke: 2 against 2, of which the pair ((lambda+1)t, (lambda+1)t)
  vanishes. This gives exactly the displayed list, 1 + 4 m_Z + 4 m_S
  blocks. OK. Blocks between different products do not exist, so
  nothing is missing between copies. OK.
- Lemma of section 37. Tr(w_{i+s} w_{j+s}) = Tr(w_i w_j) because s is a
  multiple of lambda mod p; Tr(y y) is fixed since y is not moved. OK.
  Remark: Tr(z_i z_j) is invariant too (not needed: no zz block occurs),
  and the mixed traces yz, yw, zw are NOT invariant (test D), so the
  split "2 m_Z + m_S shared, 1 + 2 m_Z + 3 m_S new per copy" is exactly
  what the lemma gives and cannot be improved by the same argument.
- Theorem R052, count. J = floor((p-1-w)/N) + 1 equals the number of
  copies placed by the independent rule "s = -lo, -lo + N, ... while
  s + hi <= p - 1" (asserted for every tile and prime of test B). The
  grouped correction (sum over copies of x x) times (shared quadric) is
  one product of two quadratic forms. OK.
- Degenerate coincidences only lower the count ("at most" is right): a
  shared class can be 0 or two shared classes can coincide
  (Tr(y_0 y_{-t}) = Tr(y_0 y_t); for N = 17 only 4 distinct shared
  classes against 2 m_Z + m_S = 6). In all 33 runs of test B the number
  of distinct classes is between count - 28 and count.
- By-product 1 (optimality inside the shape). In all 33 runs the
  flattening rank of the residual (x-pairs against pure quadric classes)
  EQUALS the number of distinct classes. So, for these tiles, grouping
  equal quadrics is optimal among corrections of the form
  (quadric in x) times (g-invariant pure quadric): R052 loses nothing
  there beyond the listed coincidences.
- By-product 2 (R052 for the tiles missing from the table of section
  37; window w with all parameters reduced to (-N/2, N/2]):

      N    m_Z, m_S   w     per copy / shared   leading coefficient
      32   8, 2       93    23 / 18             11/32
      44   12, 2      127   31 / 26             15/44
      59   9, 10      195   49 / 28             20/59
      80   23, 3      261   56 / 49             27/80
      122  30, 10     354   91 / 70             41/122

  With c = 1 + 2 m_Z + 3 m_S, sh = 2 m_Z + m_S and N J >= p - w,
  J <= (p - 1 - w)/N + 1, the formula of R052 gives for every tile
      sigma <= (1+m)/N p^2 + ((2m+1) w + c)/N p + c + sh
  (proof: the formula is p^2 - (2m+1) p J + c J + sh). For N = 122:
      sigma(Q_p^(3)) <= (41/122) p^2 + 236 p + 161   for all primes p > 354.
  For N = 68 the same computation gives 152 p + 89, consistent with the
  constant 320 of the text (valid, not sharp; pass 1 found 150.95).
  Checked for all primes below 60000 (test E, no violation).
- MINOR (reading note, no statement is false). The bounds of R052 with
  monomial rows in the window are weaker than the baseline (p^2+1)/2 of
  the table of section 38 for small p: the R052 value is below
  (p^2+1)/2 for every prime only from p = 31 (N = 5), 97 (N = 8),
  149 (N = 11), 163 (N = 17), 239 (N = 20), 911 (N = 68), 1063 (N = 80),
  1361 (N = 122). In particular "23/68 p^2 + 320 p + 39 for all primes
  p > 228" is true but says nothing new for 228 < p < 709. And the tile
  N = 122 gives a smaller R052 value than N = 68 only from p = 6211 on,
  irregularly, and at every prime only beyond p = 58913. The text already
  says that the linear term comes from the uncovered rows.
- Sections 36, 38, 39: nothing new in this pass (table arithmetic and
  witnesses were verified in pass 1; not repeated).
- SAT reports of sections 37 (last paragraph), 38 (last paragraph), 39:
  still NOT reproduced. They are data without a dependent theorem. The
  enumeration of run 284 handles at most three changed coefficients and
  lambda = 2, r = 1; the statements here (p = 7 with r = 2; p = 13 with
  r = 4 on row subsets) are out of its reach.

No GAP, no ERROR. One MINOR (reading note). Proof file: one dated
auditor note appended, no statement changed.

### Tests

Script audits/scripts/audit_r034_claude_sec35_39_pass2.py (block list
typed from the text of section 37; residual from
audit_r034_claude_sec12_14_pass2.py, functions hub_spokes, mechanism,
literal; nothing from pass 1 or from the author's scripts).

    python3 audits/scripts/audit_r034_claude_sec35_39_pass2.py A B D   (8 s)
    python3 audits/scripts/audit_r034_claude_sec35_39_pass2.py C E     (6 s)

Output (shortened; 33 lines of A, B, three primes per tile):

    N   5 mZ,mS  0, 1 w   4 | p   7 J 1 | identity True blocks = residual True shared invariant True (1 <= 1) | classes   4 <= R052 count   5 | flattening rank   4 | total     32 <= formula     33
    N   8 mZ,mS  2, 0 w  18 | p  47 J 4 | ... True ... True ... True (4 <= 4) | classes  24 <= R052 count  24 | flattening rank  24 | total   1293 <= formula   1293
    N  17 mZ,mS  1, 4 w  40 | p  97 J 4 | ... (4 <= 6) | classes  64 <= R052 count  66 | flattening rank  64 | total   5205 <= formula   5207
    N  32 mZ,mS  8, 2 w  93 | p 197 J 4 | ... (18 <= 18) | classes 110 <= R052 count 110 | flattening rank 110 | total  22371 <= formula  22371
    N  44 mZ,mS 12, 2 w 127 | p 269 J 4 | ... (26 <= 26) | classes 150 <= R052 count 150 | flattening rank 150 | total  41307 <= formula  41307
    N  59 mZ,mS  9,10 w 195 | p 379 J 4 | ... (27 <= 28) | classes 214 <= R052 count 224 | flattening rank 214 | total  84731 <= formula  84741
    N  68 mZ,mS 17, 5 w 228 | p 439 J 4 | ... (37 <= 39) | classes 233 <= R052 count 239 | flattening rank 233 | total 113934 <= formula 113940
    N  80 mZ,mS 23, 3 w 261 | p 509 J 4 | ... (49 <= 49) | classes 245 <= R052 count 273 | flattening rank 245 | total 151418 <= formula 151446
    N 122 mZ,mS 30,10 w 354 | p 727 J 4 | ... (70 <= 70) | classes 433 <= R052 count 434 | flattening rank 433 | total 293414 <= formula 293415
    (all 33 lines: identity True, blocks = residual True, shared invariant True, rank = classes <= count)
    lambda = 2, N = 5 (gamma 4, S1), p = 7, 11, 13, 29: same checks hold: True
    negative control (one block removed, N = 11, p = 37): blocks = residual False
    failures: 0
    D. lambda 3 p 7 (also (3,11), (2,11), (4,13), (5,17)): Tr invariant for all i, j, s: {'yy': True, 'ww': True, 'zz': True, 'yz': False, 'yw': False, 'zw': False}
    C. N  80 p 263 (w 261, J 1): products  55334 = (1+m) p J + (p - N J) p + 104 classes | equals Q_p: True | R052 formula  55335
       N 122 p 359 (w 354, J 1): products  99960 = (1+m) p J + (p - N J) p + 158 classes | equals Q_p: True | R052 formula  99963
    E. N  68 (...; w 228; per copy/shared 50/39): leading 23/68 = 0.33824, L = 151.62, K = 89 | violations for primes w < p < 60000: 0 | largest (formula - leading)/p: 150.95
       N  80 (...; w 261; per copy/shared 56/49): leading 27/80 = 0.33750, L = 173.61, K = 105 | violations: 0 | largest: 173.61
       N 122 (...; w 354; per copy/shared 91/70): leading 41/122 = 0.33607, L = 235.78, K = 161 | violations: 0 | largest: 235.11
       N = 122 against N = 68 (primes 355 <= p < 200000): first prime where N = 122 is smaller: 6211; last prime where it is not: 58913; smaller at 14506 of 17913 primes
       p 359: N = 68: 96710, N = 80: 90988, N = 122: 99963, (p^2+1)/2 = 64441
       p 100003: N = 68: 3394475268, N = 80: 3391371617, N = 122: 3382775895, (p^2+1)/2 = 5000300005

The thresholds against (p^2+1)/2 were computed by a short inline loop
over the primes w < p < 5000 with the same formula (not kept as a file).

### Not checked

Every SAT statement of sections 37 to 39; r397.py. The residual
implementation of run 282 and the block list typed here share the
constants beta, c_1, c_2 of section 10 (typed twice, from the same
text). Literal expansions with the new tiles only at J = 1 (larger J for
these tiles: by classes only, test B, and by run 282 at p = 401 to 647).

### Verdict (sections 35 to 39, pass 2)

second AI audit: no gap found.

## Audit pass 2 of sections 40 to 43 (2026-12-19, run 286; item 25b-8): R053 to R056

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 97ea964949
(before the auditor note of this run), lines 1482 to 1717, read completely
again. No research commit since ef94e26. Angle of this pass: the two
leftovers of pass 1 (Lemma 1 tested on its own; a proof of the counts),
and every case of sections 41 and 43 turned into an exact description of
the row set, which is then asserted on every configuration.

### Findings by statement

- Section 41, Lemma 1 (graph criterion). OK, and now machine-tested
  separately: union-find on the cubic classes with the grounded vertices
  exactly as in the statement, against F2 elimination, on every valid P
  with |P| <= 2 (sharing or not): 0 disagreements (test A).
- Case S; Case D with type(m0) = {a,b}. OK: exactly one row on every
  configuration (test B).
- Case D (i). OK. Exact form: rows = {r0} plus r1 iff d(m1) = [a2 m1]
  (the point G1 = G2 is a row); then r1 != r0.
- Case D (ii). OK. Exact form: rows = {r0} + {r1 if E1} + {r2 if E2},
  E1: d(m1) = [(g^c a0) m1], E2: d(m2) = [b1 m2], the three rows pairwise
  distinct. Reading note: the alternative "r1 = G1 (then r1 = r2)" in the
  text never occurs in (ii) (G1 = [b1 s2 a0] contains no translate of
  m1 = (s0, b1) because s2 != s0), so it is harmless. The sentence
  "r2 is covered iff r2 = G1" was attacked through the one configuration
  it does not discuss (r2 = r1 = l(m1) cap l(m2), covered through the leaf
  N1): impossible, since that point is [s0 b1 g^{-c} a0] and E1 asks for
  [s0 b1 g^{c} a0]; confirmed by enumeration (0 cases at p = 7, 11).
- Section 42. Support lemma, lemma share1+pair: OK (reread; unchanged).
- Section 43. Every case reread. The bounds "<= 2" stated for (1,2),
  (2,1), (3,0), (0,3) and for (1,0) with alpha alpha or beta beta are
  correct but not sharp: these kinds give exactly one row (short proofs
  below). Reading note on case (1,0), alpha beta: "c_v (v != v1) iff
  [v u0 v1] = [v u1 v0], i.e. v1 = g^{-2e} v0" holds for one v only,
  v = g^{-e} v0 (the translation must also carry v to v0); the conclusion
  is unaffected.

No GAP, no ERROR, no MINOR that changes a statement.

### Proposition C (auditor): the counts of section 41 hold for all primes

Fix m0 = (u0, v0); count unordered P = {m1, m2}, m0 not in P, Tr(P m0) = 0.
Non-sharing pairs and Case S and Case D with type(m0) = {a,b} give one row.
Remaining: m1 = (s0, b1) of another type than m0 (s in {u, v}: 2p choices),
m2 of the type of m0.
(i) m2 = (s0, a2), a2 != a0. The points of l(m1) are [t m1], t in the group
a, bijectively, so d(m1) = [a* m1] for one a*, and a* = a0 iff
d(m1) in l(m0) iff b1 is the one b with d(m0) = [b m0]. Two rows iff
a2 = a* != a0: 2(p - 1) products.
(ii) m2 = (g^c s0, a0), c != 0. E1 holds iff g^c a0 = a*: for each of the
2(p - 1) monomials m1 with a* != a0 exactly one c. E2 holds iff b1 = b*
where d(m2) = [b* m2]: for each of the 2(p - 1) monomials m2 exactly one
m1. Hence #E1 = #E2 = 2(p - 1), and with T = #(E1 and E2):
two-row products 2(p - 1) + 4(p - 1) - 2T, three-row products T.
By the table of section 41, T = 0 unless lambda is harmonic; for a
harmonic value two of the six assignments are consistent, each with
sigma != 0 free and beta determined: T = 2(p - 1) over the three types
of m0. So over m0 in {y0z0, y0w0, z0w0}: 18(p - 1) two-row products for
non-harmonic lambda (the text's 36(p - 1) with six representatives),
and 14(p - 1) two-row, 2(p - 1) three-row products for harmonic lambda
(the text's 4(p - 1)), p >= 5. For |P| = 1: rows = {d(m0), d(m1)}, two
rows iff d(m1) != d(m0): 2(p - 1) of the type of m0 and 2p - 2 of the other
types, 12(p - 1) in all.

### Proposition D (auditor): the share3 count 24(p - 1) (text: 48(p - 1))

Notation of section 43, m0 not in P, lambda not in {0, 1}, p >= 5.
(a) alpha beta gamma, alpha = (u0, v1), beta = (g^e u0, v0), gamma =
(u0, w): rows = {d(m0)}, plus [w beta] and [v1 gamma] (each if it is a
row) when v1 = g^e v0, plus [(g^{-e} v0) gamma] (if a row) when
v1 = g^{-2e} v0. This is the case analysis of the text with the
quantifier on v made explicit. Count: first family, e free, exactly one
w makes [w beta] a row and exactly one makes [v1 gamma] a row, the same w
only for harmonic lambda: 2(p - 1) two-row products; second family, e
free, exactly one w: p - 1. Total 3(p - 1); same for alpha beta delta.
(b) X gamma delta, X in {alpha, beta}: a single gamma and a single delta
delete every H_t except H_{w*} when w_gamma = w_delta = w*, and
H_{w*} = [w* X]: rows = {d(m0)} plus [w* X] if it is a row: p - 1 products
for X = alpha, p - 1 for X = beta.
(c) One row for every other kind multiset:
 alpha alpha gamma (all three contain u0): the classes [v u0 v_i] are the
 pairs {v, v_i}; {v, v1} with v outside {v0, v1, v2} occurs in H_v only
 and is not grounded, so only H_{v1}, H_{v2} survive, they share the
 ungrounded {v1, v2}, and H_{v1} + H_{v2} = H_{w_gamma} has weight two.
 beta beta gamma: H_{w_gamma} = [w beta1] + [w beta2], two ungrounded
 points occurring nowhere else; in H_v the classes [v u1 v0], [v u2 v0]
 are different (a translation exchanging v and v0 has order two) and are
 grounded for v = g^{e1} v0, v = g^{e2} v0 respectively, never both; a sum
 of several H_v contains several points c_v.
 gamma delta delta: after the deletions by the single gamma the survivors
 are H_v and H_{w_gamma}; the class [v v0 w1] of H_v (v != v0) is private
 and not grounded, so no H_v survives and no point is left.
 gamma gamma gamma: only the H_v carry points, with disjoint supports,
 and the grounded points all lie in H_{v0}.
 (2,0), (0,2), (0,0): one row by the text.
Total per m0: 3 + 3 + 1 + 1 = 8, hence 24(p - 1) two-row share3 products
over the three types of m0 for non-harmonic lambda; for harmonic lambda
(a) loses 2 per three-row product: 20(p - 1) two-row and 2(p - 1)
three-row. All numbers agree with pass 1 and with the text.

Consequence: heredity (R055 (c)) for share3 is now explicit: every
multi-row share3 product is of kind (a) or (b), and its rows are those of
a sub-product of at most two monomials: in (a) gamma + beta for the first
family (its conditions E1, E2 of Case D(ii) are exactly "[v1 gamma] is a
row", "[w beta] is a row") and gamma alone for the second (the row is
d(gamma)); in (b) the single monomial X (the row is d(X)).

### Tests

Script audits/scripts/audit_r034_claude_sec40_43_pass2.py (written from
the statements; shares nothing with the pass 1 script).

    python3 audits/scripts/audit_r034_claude_sec40_43_pass2.py 5      (all lambda)
    python3 audits/scripts/audit_r034_claude_sec40_43_pass2.py 7
    python3 audits/scripts/audit_r034_claude_sec40_43_pass2.py 11     (40 s)
    python3 audits/scripts/audit_r034_claude_sec40_43_pass2.py 13 2 3 5   (18 s)
    python3 audits/scripts/audit_r034_claude_sec40_43_pass2.py 17 2 3     (100 s)

It asserts: (A) graph criterion = elimination; (B) the exact row sets of
Cases S, D{a,b}, D(i), D(ii) and the counts of Proposition C; (D) the row
set of EVERY share3 product equals the description of Proposition D.
No assertion failed. Sample output:

    p 17 lambda 3
      (A) configurations |P| <= 2: 6657, graph criterion != elimination: 0
      (B) cases: {'S': 2304, 'D(i)': 1632, 'D(ii)': 1632, 'D ab': 867} | all case assertions passed
          counts / (p-1): {'D(i) two-row': 6.0, 'E1': 6.0, 'E1&E2': 0.0, 'E2': 6.0, 's1 two-row': 12.0, 's2 three-row': 0.0, 's2 two-row': 18.0}
      (C) share3 with >= 2 rows, (kinds, rows) -> count / (p-1): {('abc', 2): 9.0, ('abd', 2): 9.0, ('acd', 2): 3.0, ('bcd', 2): 3.0} | total two-row / (p-1): 24.0
    p 17 lambda 2 (harmonic)
          counts / (p-1): {'D(i) two-row': 6.0, 'E1': 6.0, 'E1&E2': 2.0, 'E2': 6.0, 's1 two-row': 12.0, 's2 three-row': 2.0, 's2 two-row': 14.0}
      (C) ... {('abc', 2): 7.0, ('abc', 3): 1.0, ('abd', 2): 7.0, ('abd', 3): 1.0, ('acd', 2): 3.0, ('bcd', 2): 3.0} | total two-row / (p-1): 20.0

### Not checked

r398.py to r404.py not run. Propositions C and D rest on the hand cases
(2,0), (0,2), (0,0) of section 43 as read in pass 1 (their one-row claim
is asserted by test D for p <= 17 only). Share1+pair products are not in
the new script (pass 1 covered them). p >= 19 only by the hand proofs.

### Verdict (sections 40 to 43, pass 2)

second AI audit: no gap found. The "symbolic proof (not done)" of section
40 is supplied (Propositions C, D).

## Audit pass 2 of sections 44 to 52 (2026-12-19, run 287; item 25b-9): R057 data, sections 46, 47, R058

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob e0198ca7d5 (before the auditor note of this
run), lines 1719 to 1969. Read completely again. Angle of this pass: the three leftovers of pass 1
(p >= 23; the |P| >= 4 data of section 46; the hill climbing of sections 46, 47), with a new C
program that shares no code with pass 1 (audits/scripts/audit_r034_claude_sec44_52.py) or with the
author's r405 to r416.

Scope, honestly: the hand proof of R058 (section 52) was re-read step by step and I found nothing
new, but it was NOT rederived from scratch in this pass; pass 1 redid it sub-case by sub-case. What
is new here is machine evidence only. The hill climbing itself (r409.py, r410.py) was not run; it is
replaced by exhaustive enumerations in smaller ranges (below), which are stronger where they apply
and silent outside (|P'| = 3; |P| = 4 with |P'| = 2; p >= 13 for the larger sizes).

### Program

    gcc -O2 -o a44 audits/scripts/audit_r034_claude_sec44_52_pass2.c
    a44 B p lam [check]     P' = m0 + m0', P = m1 + m2, all valid configurations (R057)
    a44 A p lam kmax        P' = m0, EVERY valid P with |P| <= kmax (sections 46, 47; R062, R063)
    a44 C p lam             P' = m0 + m0', EVERY valid P with |P| = 3 (section 47)

Conventions: three representatives of m0 (y0z0, y0w0, z0w0), so every count is half of the text's
(r405.py, r408.py use six); P is an unordered set; m0 is not allowed in P in mode A. Mode B uses the
component criterion with two edge families (section 44); 'check' compares it with F2 elimination on
the generators Tr(t P'), Tr(t P) for every configuration. Modes A and C use elimination only.

### Findings

- Section 44, R057 for larger primes (pass 1 leftover "p >= 23"): OK. Mode B, lambda = 2 and 3:

      p    configurations   two-row     more than two   grounded components with >= 2 rows
      23       310878       132 = 6(p-1)      0               0
      29       615654       168 = 6(p-1)      0               0
      31       749718       180 = 6(p-1)      0               0      (lambda = 3 only)
      37      1265454       216 = 6(p-1)      0               0

  615654 and 749718 are half of the text's 1 231 308 and 1 499 436, and equal the values predicted
  in pass 1 from the cubic through p = 5 to 13. Histograms are identical for lambda = 2 and 3 at
  each p ("no harmonic effect"). At p = 13 the output equals the pass 1 output line by line (58518;
  both share 47376 / 4194 / 72; a pair does not share 6012 / 864). 'check' at p = 5 (lambda 2) and
  p = 7 (lambda 3): 0 disagreements with elimination. p = 41 is beyond the table sizes of the
  program.
- Section 45, (C1) and (C2): the last column above is (C1) on ALL configurations for p = 23 to 37
  (the text has p = 13, 17, 19); (C2) is the row "one pair shares / no pair shares: at most one
  row", also confirmed in all eight runs (for example p = 37: 0 rows 25380 + 30240, 1 row
  864 + 1728, none with 2). Both are theorems by sections 52 and 60; this is a consistency test.
- Section 46, r408.py (pass 1 leftover): OK, every number reproduced. Mode A, subfamily "all
  monomials of P share a variable with m0":
  p = 11, lambda = 3, k = 4: 335790 configurations (text 671 580 = 2 x), max 2 rows (120 two-row);
  p = 7, lambda = 3, k = 5: 197340, max 2 (36 two-row); k = 6: 690690 (text 1 381 380 = 2 x),
  max 1; p = 7, lambda = 2, k = 5: max 2. Extension: at p = 7 the maximum is 1 for k = 6, 7, 8 and
  every lambda = 2, ..., 6 (4 686 825 configurations at k = 8).
- Section 46, r409.py (hill climbing over general valid P, |P| <= 6; pass 1 leftover): replaced by
  an exhaustive enumeration. Mode A, all valid P (sharing monomials and cancelling pairs):
  p = 7, |P| <= 8, every lambda: max 2 rows for lambda = 3, 5, max 3 for the harmonic lambda =
  2, 4, 6 (|P| = 8: 6 894 420 configurations each); p = 11, |P| <= 5: lambda = 3 max 2, lambda = 2
  max 3 (2 725 464 configurations at |P| = 5); p = 13, lambda = 3, |P| <= 4: max 2 (712 995).
  This agrees with the text and is at the same time an exhaustive test of R062 / R063 (sections
  64, 67: at most 3 rows for every P, at most 2 unless lambda is harmonic) in these ranges.
  Internal controls: |P| = 1: 12(p-1) two-row; |P| = 2 all-sharing: 18(p-1) two-row for lambda = 3
  and 18(p-1) - 4(p-1), 2(p-1) three-row for lambda = 2; |P| = 3 all-sharing, lambda = 3:
  24(p-1): these are the counts proved in run 286 (Propositions C, D), obtained there with a
  different program. The number of cancelling pairs is 3(p-1)/2, as it must be ([m m0] = [m' m0]
  with m0 = y0z0 forces {m, m'} = {y_j z_j, y_-j z_-j}).
- Section 47, r410.py (hill climbing with general P', |P'| <= 3, |P| <= 4; pass 1 leftover):
  partly replaced. Mode C (|P'| = 2, |P| = 3, every valid P, elimination):

      p = 7:  44166 configurations; lambda = 3, 5: rows 0 / 1 / 2 = 37998 / 5952 / 216;
              lambda = 2, 4, 6: 38022 / 5928 / 192 and 24 with three rows
      p = 11: 256266; lambda = 3: 237090 / 18816 / 360; lambda = 2: 237130 / 18776 / 320, 40 with 3
      p = 13: 493146; lambda = 3: 463644 / 29070 / 432
      p = 5:  12114; 9412 / 2558 / 128 / 16 for lambda = 2, 3, 4 (all three are harmonic at p = 5)

  So "no product with more than 3 rows, or more than 2 for non-harmonic lambda" holds
  exhaustively for |P'| = 2, |P| = 3 at these p. Observation (not in the text, not proved here):
  the three-row count is 4(p-1) and the two-row count is 36(p-1) (non-harmonic), 32(p-1)
  (harmonic), in all runs. Not covered: |P'| = 3, and |P'| = 2 with |P| = 4.
- Section 47 "no mixing", sections 48 to 51 data: not repeated (pass 1 reproduced them; remark 3
  of the 2026-12-04 Auditor revision explains why "no mixing" is automatic).
- Section 52 (R058): re-read; OK as annotated in pass 1. Machine side: (C1) above for p up to 37.

No GAP, no ERROR, no MINOR. One reading note: in section 46 "k = 6 at p = 7: one row only" is a
statement about the all-sharing family only; with cancelling pairs allowed two rows (three for
harmonic lambda) persist for every |P| <= 8 at p = 7.

### Tests run (wall time)

    a44 B 5 2 check; a44 B 7 3 check; a44 B 13 3                     (< 0.2 s each)
    a44 B p lam for (p, lam) = (23,2) (23,3) (29,2) (29,3) (31,3) (37,2) (37,3)   (2 s to 13 s each)
    a44 A 7 lam 8 for lam = 2..6 (about 10 s in all); a44 A 11 2 5; a44 A 11 3 5 (1.4 s each);
    a44 A 11 3 4; a44 A 13 3 4; a44 A 5 2 3
    a44 C 5 lam (2, 3, 4); a44 C 7 lam (2..6); a44 C 11 2; a44 C 11 3 (1.1 s); a44 C 13 3

### Not checked

r405.py to r416.py and the hill climbing programs were not run or read. |P'| = 3 (section 47).
The manuscript paragraphs named in sections 44, 48 (item 29 and its rows). p >= 41.

### Verdict (sections 44 to 52, pass 2)

second AI audit: no gap found (R058 re-read, not rederived; R057 / (C1) / (C2) data extended to
p = 23, 29, 31, 37; section 46 data reproduced and the hill climbing of sections 46, 47 replaced
by exhaustive enumerations in the ranges stated above).

## Audit pass 2 of sections 53 to 60 (2026-12-19, run 288; item 25b-10): R059 = R057 for all primes

Audited file: proofs/R034_GENERALIZATION_CLAUDE_01.md, blob 2c99e7bdde (before the auditor note of
this run), lines 1971 to 2179, with the 2026-12-04 Auditor revision for sections 53 to 60. Read
completely again. Angle of this pass: (1) every hand statement that the Theorem of section 60 uses
was rederived on paper from the definitions before looking at the proof text or at pass 1 (Lemma Z,
weak Lemma E, Step 1 with all four partner classes, Steps 2 and 3 with every generator written
out); (2) the pass 1 leftover "p >= 19"; (3) a new program that does not test only the row counts
but asserts the exact yzw-part of the span claimed in Steps 2 and 3, on every configuration.

Scope, honestly: R058 (both pairs sharing) and the case P = P' (section 50) are used by the Theorem
but belong to item 25b-9; they enter here only through the machine counts. The data scripts r417
to r423 were not read or run. The data paragraph of section 61 is covered by the exact test of
Steps 2, 3 (exhaustive instead of a random sample).

### Findings by statement

- Section 53 (partner classes): OK. Tr(P P') = 0 is sig(c) = sig(d); the signature has 0, 1 or 2
  points according to SS / S0, 0S / 00, so equal signatures are exactly classes 1 to 4.
- Lemma Z: OK. The two pairs may have two different types; the argument is per pair and still works
  (edges of a pair of equal type join two yzw-classes or two non-yzw classes; its weight-one
  generators have a repeated group).
- Lemma M: OK (rederived; not used by the Theorem). Two lines of the same type are equal or disjoint,
  which gives the stated components (matched pairs, or a whole line through a p-cycle).
- Lemma E: OK in the weak form type(c) = type(d), which is all that the Theorem uses (pass 1 remark
  stands). Rederived: class 1 forces type A for SS and for self-cancelling monomials (a monomial of
  another type leaves a singleton group in both quartics, so the translation is trivial and a = b);
  class 2 has a common partner, so a nontrivial translation needs the profile (2,2,0); in classes 3
  and 4 the profiles of the two quartics determine the types.
- Section 60, Step 1: OK with the pass 1 repair. Rederived independently; I arrive at the same
  missing case (class 3, type(c) = SA, type(d) = SB, common profile S^2AB) and the same way out
  (c_s = a_s and d_s = b_s, then g^f exchanges a_s, b_s, so 2f = 0). Class 2: the common partner b
  gives a fixed singleton unless c has type SB; class 4: the direct matching reduces to class 2
  twice, the crossed matching needs type(c) = SB, type(d) = SA from [ca] = [db] and then [cb], [da]
  have profiles S^2B^2, S^2A^2. Self-cancelling: the profiles of ma and mb differ for every type of m.
- Section 60, Step 2 (family (A)): OK. With u = g^{f0} u': N(t) = N'(t') only for t = g^{f0} beta,
  t' = g^{-f0} beta; h = [g^{f0}beta u' alpha] + [g^{-f0}beta u alpha],
  h' = [g^{f0}alpha u' beta] + [g^{-f0}alpha u beta]. Reading note: that the points of h' differ from
  g1, g2 and from the points of h is not a "single variable" argument for the pairs that do not
  share u or u' (yzw-classes have one variable in every group); there the two required exponents
  are f0 and -f0, and p is odd. The parity argument of the text does not need the supports of h, h'
  to be disjoint, so nothing depends on this.
- Section 60, Step 3 (family (B)): OK. All twelve kinds of generator written out; the peeling order
  X (X^2Z, then X^2Y), Y (Y^2Z, then Y^2X with the single coincidence at t = a_2), Z is valid;
  survivors K = E'_{a_1} = E_{b_Y} = E_{b_Z} and Q = E_{a_2} + E'_{b_Y} = E'_{b_Z}.
- Theorem (R059): OK given R058 and section 50. The case division is exhaustive and the symmetry
  between P and P' holds for the validity condition and for the generator set.
- Remark (not in the text): Steps 1 to 3 and Lemmas Z, E, M use only that p is odd and
  lambda not in {0, 1}. At p = 3, lambda = 2 every assertion of the program holds as well (858
  configurations, at most 2 rows), so the restriction p >= 5 of R059 can only come from R058 or from
  the surrounding setting; not investigated.

No GAP, no ERROR, no new MINOR. One reading note (Step 2, above).

### Program

    python3 audits/scripts/audit_r034_claude_sec53_60_pass2.py p lam [elim]

Written from the statements; no code shared with pass 1, with the run 287 C program or with the
author's scripts. Every generator has weight at most 2, so the span is described exactly by a graph
with a ground vertex; with 'elim' the row count is compared with literal F2 elimination on every
configuration. Asserted on every valid configuration and in both roles (P' or P as the disjoint
pair): at most 2 rows; Lemma Z; Lemma E in the strong form; Lemma M; Step 1 (a disjoint pair of
different types has only the partners P = P', (A), (B)); Step 2 (the yzw-classes in grounded
components are exactly g1, g2, and the components without ground that carry at least two
yzw-classes are exactly supp h and supp h', with h, h' computed from the formulas above); Step 3
(the yzw-classes in grounded components are exactly K, Q, and no component without ground carries
two yzw-classes); covered rows = rows among g1, g2 (resp. K, Q), at most one; two rows occur only
when both pairs share.

### Tests run

All runs end with "0 violations" (an assertion failure would stop the program).

      p   lambda        configurations   rows 0 / 1 / 2            wall
      3   2 (elim)             858       468 / 378 / 12            < 1 s
      5   2, 3, 4 (elim)      3726       2772 / 930 / 24           < 1 s
      7   2, 3, 5 (elim)      9774       8064 / 1674 / 36          1 s
     11   2 (elim), 3        36018       32220 / 3738 / 60         4 s
     13   2, 3               58518       53388 / 5058 / 72         6 s
     17   3                 128034       119664 / 8274 / 96        15 s
     19   2, 3              177354       167076 / 10170 / 108      26 s
     23   2, 3              310878       296208 / 14538 / 132      54 s
     29   3                 615654       592956 / 22530 / 168      140 s
     31   3                 749718       723960 / 25578 / 180      179 s

The configuration totals for p = 23, 29, 31 equal those of the run 287 C program (mode B), and the
p = 11 breakdown equals the pass 1 output (8760 equal/equal; 12960 + 1560 mixed; 1320, 1320, 2640
for Step 1), three programs with no common code. Breakdown at p = 31, lambda = 3: equal/equal types
185580 (0 rows); mixed 334080 + 11880 (one row); disjoint pair of equal type 14400 (0 rows); Step 1:
P = P' 11160, family (A) 11160, family (B) 22320, which are 12p(p-1), 12p(p-1), 24p(p-1) (asserted
by the program for every p; both roles counted). One-row configurations: P = P' 720, (A) 720, (B)
1440, that is 24(p-1), 24(p-1), 48(p-1) in every run (observation, not proved here, not in the text).
The histograms do not depend on lambda (2 against 3 at p = 11, 13, 19, 23; 2, 3, 4 at p = 5; 2, 3, 5 at p = 7).
The run p = 37 was started and stopped unfinished at the end of the time box.

### Not checked

R058 and section 50 (item 25b-9, pass 2 in run 287). r417.py to r423.py. The manuscript Theorem 8
(papers/upper_bounds_Qp.tex, item 29, run 263). p > 31. Whether R059 needs p >= 5 (remark above).

### Verdict (sections 53 to 60, pass 2)

second AI audit: no gap found (the gap of pass 1 in Step 1, class 3, was found again independently
and its repair confirmed; Steps 2, 3 confirmed as exact statements about the span on every
configuration for all primes 5 <= p <= 31, and at p = 3).

## Audit pass 2 of sections 62 to 65 and the Lemma of section 66 (2026-12-19, run 289; item 25b-11): R060, R061, R062

Audited state: blob d4b403d2cb (HEAD a90003a), which contains the pass 1
annotations and the Auditor revision of run 26. Scope: sections 62, 63,
64 and the Lemma of section 66 REDERIVED on paper from the definitions
before reading the proofs (angle of this pass), then compared line by
line with the text and with the run 26 repair; data of section 65
(r425) and of section 66 (r426) reproduced with a new program; r424,
r425 not read; r426.py read (22 lines) only to explain a factor 2.

### Rederivation (auditor), and comparison

Notation: m0 = u0 v0, W the third group, shifts s_U, s_V, s_W (a
permutation of 1, 1, lambda). Profiles of the classes of E_t:

| t in | alpha (u0 v) | beta (u v0) | gamma (u0 w) | delta (v0 w) |
|---|---|---|---|---|
| U | U^2 V | U^2 V | U^2 W | yzw |
| V | V^2 U | V^2 U | yzw | V^2 W |
| W | yzw | yzw | W^2 U | W^2 V |

Grounds [t m0]: U^2 V, V^2 U, and the yzw line l(m0). Consequence used
everywhere: U^2 W occurs only in the U-group, V^2 W only in the
V-group, W^2 U and W^2 V only in the W-group, so in any representation
of a row each group's combination must have these parts equal to zero
on its own, and the grounded yzw classes are exactly l(m0).

- R060. OK. The yzw classes are Z_p^2; with u_a v_b w_c normalised to
  a = 0 the line of a UV monomial is the fibre of b - a s_V / s_U, so UV
  lines are parallel and a monomial on the line L is g^f m_L with
  distinct f; E_{w_c} restricted to L is x^c sigma_L. The diagonal
  meets every line of each of the three parallel families exactly once
  (for the family zw this is a(1 - lambda), bijective because lambda is
  not 1: the only place where lambda != 1 enters; lambda != 0 is needed
  for the classes to have p elements). Auditor's sharper form, which the
  proof gives without change: for ANY sum P of UV monomials (Tr not
  needed) the number of covered rows is

      1 + [ exactly one line L* != l(m0) carries monomials of P, and
            gcd(sigma_L*, x^p - 1) = 1 over F2 ].

  In particular a second row needs an odd number of monomials on L*.
  Tested as an equality (mode A below).
- Section 63, Reduction lemma. OK. (i) the V-variable v0 is alone in its
  group in [m m0], so a translation matching two such classes is
  trivial. (ii) j s_U = a and a' = -a, j s_V = b and b' = -b: uses p odd
  only through "the pair is two different monomials". (iii) OK.
  MINOR (reading): the decomposition P = A + B + Gamma + Delta omits the
  monomial m0 itself, which may belong to P (m0 m0 = 0); it contributes
  only grounded classes, like a translate, and is deleted by (iii) with
  f = 0.
- Group W. OK (classes {u0, w1, w2} have one U-variable; |W| >= 2).
- Groups U, V. The run 26 correction is right: I obtained
  T(k) Gamma(c) + T(-k) Gamma(c - k s_W / s_U) = 0 independently, hence
  T inside {u0} iff Gamma_W is neither empty nor W. New in this pass:
  the criterion is tested as a dimension statement on every P visited
  (dimension of the admissible T in U minus u0: 0, (p-1)/2 for
  Gamma_W = W, p-1 for Gamma empty), modes C, D.
- R061(a). OK with the run 26 repair; rederived: when both W-sets are
  full, the U-group vectors are the full lines l(u_k v0) and the V-group
  vectors the full lines l(u0 v), all parallel to l(m0).
- R061(b). OK. MINOR (reading): "at most 2 rows" is attained for
  |P| = 1 except when the row of the line l(u0 w) is its grounded point
  (one w per type; 6 of the 6p single monomials over the three types
  give one row, mode C).
- Section 64. OK. The sentence "By section 63 the U-group contributes
  nothing" is true for Delta empty for the reason given in the run 26
  revision (no yzw class at all), independent of the false paragraph.
  "At most one row off l_2 and l(m0)": epsilon = 0 would make e_r
  grounded. The three bounds may count d(m0) twice; harmless.
- Lemma of section 66. OK.
- Case list of R062: exhaustive.

### Tests

    python3 audits/scripts/audit_r034_claude_sec62_66_pass2.py MODE p lam [arg]

Pure Python, rows by F2 elimination on integers, three types of m0.

Mode A (exact form of R060; exhaustive |P| <= arg over ALL p^2 monomials
of type UV, then 3000 random P per type on one or two lines with a pair
of translates half of the time): predicted = computed in every case.

    A 5 2 (|P|<=3)   16875 sums, two rows in 3804       A 5 3: same
    A 7 3 (|P|<=3)   67947 sums, two rows in 6600
    A 11 2 (|P|<=3)  895083 sums, two rows in 30030     (13 s)
    A 13 3 (|P|<=2)  52095 sums, two rows in 9768
    A 17 2 (|P|<=2)  134715 sums, two rows in 17817

Mode B (section 66, r426: p = 11, lambda = 2, m0 = y0 z0, all P of 2 or
3 sharing monomials):

    (|P|, rows): (2,1) 821, (2,2) 20, (2,3) 20, (3,1) 11420, (3,2) 40, (3,3) 20
    three rows by kinds: beta gamma 10, alpha delta 10, alpha beta gamma 10, alpha beta delta 10
    every three-row triple contains a three-row pair (asserted); example y0 w1 + y1 z0: 3 rows

The text has 20 for each kind: exactly twice. r426.py sums over the
list `reps` of r399.py (six representatives, see pass 1 of sections 40
to 43), and for lambda = 2 only m0 of type yz gives three rows. Same
pattern p - 1 per kind at p = 5, 7, 13; for lambda = 3, 6, 10 at p = 11
and m0 = y0 z0: no three-row product of size <= 3. MINOR (reading note
only): the counts of section 66 are per six representatives.

Mode C (ALL P of at most arg sharing monomials; R061(a), (b), R062,
Lemma of 66, U / V criterion asserted on each): no violation. Rows
1 / 2 / 3, three types together:

    p = 11, lambda = 2, |P| <= 4          lambda = 3
    R060 (sharing only)       18525 / 60 / 0      18525 / 60 / 0
    R061(a)                   172728 / 60 / 0     172728 / 60 / 0
    R061(b), |P| = 1          6 / 60 / 0          6 / 60 / 0
    R061(b), |P| >= 2         3300 / 0 / 0        3300 / 0 / 0
    one empty, |.| = 1        88666 / 460 / 40    88626 / 540 / 0
    one empty, |.| = 2        69630 / 0 / 0       69630 / 0 / 0
    one empty, |.| >= 3       22770 / 0 / 0       22770 / 0 / 0

    p = 13, |P| <= 3: lambda = 2: "|.| = 1" 23022 / 408 / 48; lambda = 4: 22974 / 504 / 0
    p = 17, |P| <= 3, lambda = 2: "|.| = 1" 53350 / 544 / 64; all other lines x / y / 0
    p = 5, |P| <= 4, lambda = 2, 3: "|.| = 1" 2590 / 184 / 16 (both harmonic at p = 5)

Mode D (random large P, shapes: up to 15 sharing monomials; Gamma_W = W;
Gamma_W = Delta_W = W; one of Gamma, Delta empty; pair of translates
added half of the time and the rows compared): no violation at
(p, lambda, trials per type) = (7, 2, 400), (7, 3, 400), (11, 2, 4000),
(11, 3, 4000), (13, 2, 4000), (13, 4, 4000), (17, 3, 2000),
(19, 2, 2000), (23, 2, 1000). Full W-set: always one row (5142 sums at
p = 11, 5148 at p = 13, 2537 at 17, 2548 at 19, 1265 at 23). Three rows:
only at lambda = 2 (5 sums at p = 13), always with a single gamma or
delta. This reproduces the content of the table of section 65 (never
above 3; 3 only for harmonic lambda), not its histograms (different
sampling).

Observation (not a statement of these sections): with |Gamma_W| = 2 or
|Delta_W| = 2 and the other set empty, one row in every case visited
(69630 sums at p = 11, 26928 at p = 17). Still unproved in the
repository as far as these sections go (pass 1 of item 25b-12 has the
same remark).

### Not checked

r424.py, r425.py not read; histograms of section 65 not reproduced as
such. For |P| >= 5 at p >= 11 only random sums. "Manuscript Theorem 9"
(section 65) belongs to the paper rows of the checklist.

### Verdict (sections 62 to 66 lemma, pass 2)

second AI audit: no gap found (beyond the gap repaired in run 26, whose
repair was rederived and confirmed). Two reading notes (m0 itself in P;
counts of section 66 per six representatives) and one sharper form of
R060.

## Audit pass 2 of sections 66 (data), 67, 68 (2026-12-19, run 290; item 25b-12): R063

Audited state: blob 66b3cbb89a (HEAD f5e4769), which contains the pass 1
remarks (Auditor revision of run 27). Scope: section 67 REDERIVED from
the definitions before reading its proof (angle of this pass: work in
coordinates where g is a translation on every group, and determine the
exact set of covered rows rather than a bound), then compared line by
line with the text; section 68 and the data paragraph of section 66 read
and compared with the exact result. r426.py, r427.py and their result
files: not read, not run (section 66 data were reproduced in run 289).

### Rederivation

Case Gamma nonempty, Delta empty; u_k = g^k u0, v_k = g^k v0,
w_k = g^k w_0; yzw class [u0, v_x, w_y] = (x, y); V^2 U class
[u0, v_i, v_j] = {i, j}, grounded iff 0 in {i, j}; l(m0) is the column
x = 0; the rows are an affine line D of slope mu not in {0, 1, infinity}.
P = (A, B, C) with A = alpha-indices, B = beta-indices, C = Gamma_W.

    E_{w_c}: yzw part  sum_{a in A} (a, c) + sum_{b in B} (-b, c - b)
    E_{v_x}: yzw part  sum_{c in C} (x, c)
             V^2 U     sum_{a in A, a != x} {x, a} + [x != 0] sum_{b in B} {x - b, -b}

Result (Proposition in the Auditor note of run 290 at the end of the
proof file, with complete proof):

1. |Gamma_W| >= 2: only d(m0) is covered. Reason: with eps = 0 the vector
   is T x C; with eps = 1 the column x != 0 is [x in S] C + [x in -B] (C + x),
   which is never a single point (C + x != C for a proper subset, and
   |C xor (C + x)| is even).
2. Gamma_W = {w_c}: besides d(m0) exactly the points of D of the forms
   (a) (x, c) with A inside {x, 2x}, B inside {x, -x}, (2x in A) iff
   (-x in B); (b) (-b, c - b) with B = {b}, A inside {b}.
3. Three rows iff B = {b}, A inside {b}, and (b, c), (-b, c - b) on D;
   this forces mu = 1/2; 2(p - 1) such products per assignment with
   slope 1/2.

### Comparison with the text, by step

- Reduction to |Gamma_W| in {1, 2}: OK (as pass 1). With item 1 above it
  is not needed: every |Gamma_W| >= 2 gives one row.
- |Gamma_W| = 2 of section 67: OK, and not sharp. In the notation of the
  text, O is empty iff B is empty (for b = +-(c_2 - c_1) one of the two
  points of the beta-term is still off both gamma-lines, since 2d != 0),
  and then S_1 = S_2 = A, so Z_1 = Z_2 = 0 modulo grounded classes: the
  configuration "r_1 on l_1, r_2 on l_2" and the off row never occur. The
  final appeal to "a UV line meets the diagonal once" is correct but
  vacuous. No error.
- |Gamma_W| = 1 of section 67: OK. "A third row needs a row off l_1,
  hence eps = 1 and |B| = 1": agrees with (b). "A_V inside {g^e v0}":
  agrees. "A row on l_1 at position d (with eps = 0) uses T = {d}": for
  B = {b} a row on l_1 with eps = 1 is impossible, as the text says
  (S must be empty). "grounded iff d = g^e v0; otherwise cancels neither
  the alpha-term (3e = 0) nor anything else": this is (a) with
  x in {b, -b}; x = -b needs -2b in A inside {b}. Agrees.
  MINOR (reading, not a gap): rows on l_1 also arise with eps = 1 when
  B is empty (A = {x}, T empty: the row is E_{w_c} itself); the text does
  not need this case because it only counts.
- The harmonic condition: enters only through the slope of D (mu = 1/2);
  for (U, V, W) = (y, z, w), mu = 1/lambda, so lambda = 2, as in the
  run 27 computation. The six slopes printed by the program are 1/2
  exactly for the pairs listed in pass 1 (lambda = 2: yz, zy; 1/2: yw,
  wy; -1: zw, wz at the roles of (u0, v0) used there; see outputs).
- Theorem R063: follows. p >= 5 used only at 3b != 0.
- Section 68: "|Gamma| = 2: always 1 row in these samples" is now a
  proved statement; "3 rows ... all with |Gamma| = 1 and exactly one
  monomial (u, v0), as the proof predicts": agrees with (3). The remark
  on lambda = -1 at p = 11: with m0 of type yz and a gamma-monomial the
  slope is 1/lambda, so lambda = 10 cannot give three rows at all in that
  assignment (not a sampling effect); harmless.
- Data paragraph of section 66: "always with a single gamma or delta":
  now proved. Counts: see run 289 (per six representatives).

Classification: no GAP, no ERROR. One sharpening proved and appended to
the proof file (Auditor note of run 290). Pass 1 leftovers closed:
"|Gamma_W| = 2 gives one row" is proved; p >= 13 is covered by the exact
test below in the sparse regime where rows occur.

### Tests

    python3 audits/scripts/audit_r034_claude_sec67_68_pass2.py MODE p lam [arg]

New program (own class table, literal span of all 3p generators and the
grounds); the SET of covered rows is compared with the Proposition, six
ordered choices of the groups of (u0, v0). Rows 1 / 2 / 3 by |C|:

    X 3 2     672 products       |C|=1: 192 / 72 / 24        mismatches 0
    X 5 l     47616 (l = 2,3,4)  |C|=1: 7456 / 208 / 16      mismatches 0
    X 7 2|4|6 3121152            |C|=1: 171696 / 312 / 24    mismatches 0
    X 7 3|5   3121152            |C|=1: 171672 / 360 / 0     mismatches 0
    S 11 2 3  2973696            |C|=1: 2043856 / 520 / 40   mismatches 0
    S 11 3 3  2973696            |C|=1: 2043816 / 600 / 0    mismatches 0
    S 11 6 2, S 11 10 2  301056  |C|=1: 206416 / 520 / 40    mismatches 0
    S 13 2 2, S 13 7 2   674028  |C|=1: 486126 / 624 / 48    mismatches 0
    S 17 9 2  2477508            |C|=1: 1913542 / 832 / 64   mismatches 0
    R 19 10 20000  120000        |C|=1: 43009 / 2697 / 57    mismatches 0
    R 23 2 10000   60000         |C|=1: 21610 / 1316 / 28    mismatches 0
    R 23 5 10000   60000         |C|=1: 21582 / 1372 / 0     mismatches 0
    R 29 15 4000   24000         |C|=1: 8598 / 534 / 9       mismatches 0
    R 31 16 3000   18000         |C|=1: 6399 / 358 / 8       mismatches 0

In every run: |C| = 2 and |C| >= 3 give one row only (for instance
516096 and 2433024 products at p = 7; 30896 and 43341 at p = 19). The
three-row counts are 4(p - 1) = 2(p - 1) for each of the two assignments
with slope 1/2 (24, 40, 48, 64 at p = 7, 11, 13, 17), as item 3 says;
p = 7 agrees with pass 1 (28612 / 60 / 0 per non-harmonic assignment and
28624 / 36 / 12 per harmonic one; six times the first is 171672 / 360 / 0,
four times the first plus twice the second is 171696 / 312 / 24).
Time: 40 s per X 7 run, about 4 minutes for the rest on two cores.

Limits: for p >= 11 not all (A, B) are visited (sparse exhaustive and
random only); dense (A, B) give one row by the Proposition and are
sampled in mode R. The Proposition's proof is short and by hand; a human
can check it in ten minutes.

### Verdict

second AI audit: no gap found (R063 and sections 66 data, 67, 68);
exact description of the covered rows added.

### For a later pass

Nothing specific in these sections. The same coordinates (g a
translation on each group, D an affine line of slope mu) would give exact
row sets for R061(a) and for the binomial P' of sections 69 to 73; not
done.


## Audit pass 2 of sections 69 to 73 (2026-12-19, run 291; item 25b-13): data of 69 to 71, reduction of 72, R064

Audited state: blob 34c51ccf21 of the proof file (last commit touching it:
f53a50d, the auditor's run 290), lines 2391 to 2501. Re-audit under rule
(b), angles taken from the pass 1 leftovers: (i) section 69 (hill-climbing
data) replaced by exhaustive enumerations; (ii) the binomial of ONE type,
for which the file has no normal form; (iii) R064 once more by hand and
at p = 3. New script with integer bit vectors, no code shared with pass 1
or with the author's r410.py, r428.py to r430.py (the author's scripts
were not run).

### Hand check of sections 72, 73

All classes of a monomial m against a = s x, b = s y were listed by
profile again (S X^2 Y, S X Y^2: single S-variable s itself, sets
pairwise distinct, so no XY-monomial except xy and no (x, y'), (y, x');
S^2 X^2, S^2 Y^2: translates with D_a = -D_a, D_b = -D_b; S^2 X Y: y,
resp. x, is the single variable of its group IN EVERY set of this
profile, so equal classes are equal sets: C_f = C_h iff f = h, pairing
(x, s') with (y, s'), f in D_a iff -f in D_b). Every use of the
single-variable rule in 72, 73 is with the SAME variable. The only
arithmetic input is f != -f for f != 0 (p odd) and g^f x != x
(lambda != 0); nothing needs p >= 5. Result: sections 72 (i), (ii), the
two lemmas of 73 and R064: OK.

### Findings

- Sections 72, 73, R064: OK (as in pass 1). R064 also holds at p = 3
  (mode E).
- Section 69, last sentence ("No product with |P'| = 2 and |P| >= 2
  exceeding 2 rows was found"): MINOR. P and P + P' are both valid
  (Tr(P'P') = 0) and give the same generator span, hence the same rows.
  So for harmonic lambda the valid P = m + P' with |P| = 3 covers 3 rows
  (P' = y0 z0 + y1 w0, P = P' + y1 z0; p = 5, 7, 11, lambda = 2): a
  product with |P'| = 2, |P| >= 2 and 3 rows exists; it is the
  single-monomial configuration in disguise. The sentence reports a
  search, so it is not a false claim, but any future statement "binomial
  P', |P| >= 2: at most 2 rows" must be made modulo P -> P + P'.
  Annotated in section 69 and in the Auditor note of run 291.
- Section 69, exhaustive replacement (mode F): with P counted modulo
  P -> P + P', a binomial P' with 2 <= |P| <= 4 (p = 5, 7) or
  2 <= |P| <= 3 (p = 11) never exceeds 2 rows; three rows only for a
  disjoint P' with a single monomial P (lambda = 2 or 1/2 tested), two
  rows with |P| >= 2 only for a sharing P' of two types. This agrees
  with R059, R062/R063 by symmetry, sections 70 and 76.
- Sections 70, 71: not rerun (reproduced in pass 1). Mode F reproduces
  the content of the table of section 70 on ALL binomials: for two
  types, p = 7, lambda = 3, |P| = 3 the maximum is 1 modulo P + P'
  (the 252 products with 2 rows among the |P| = 3 are exactly of the
  form m + P'); lambda = 2: maximum 2.
- New (auditor), binomial of one type P' = s(x + x'): normal form
  P = s L + sigma (x + x') + sum of pairs g^f P' + g^-f P', sigma in
  (S minus s) union T, kernel dimension (9p - 3)/2. Proved by hand (the
  proof is in the Auditor note of run 291 in the proof file) and
  confirmed as an equality of spaces (mode E). Two points where the
  one-type case differs from the argument of sections 72, 73 and where
  a careless transfer would be wrong: (1) for m = S_i T_k the two
  classes have single X-variables x and x', which are DIFFERENT, so the
  single-variable rule does not apply and there is a real coincidence
  [S_-d T_k a] = [S_d T_(k+d) b] (x' = g^d x in normalised indices);
  such m are still excluded because -d != d; (2) the translates
  g^d a = S_d x' and g^-d b = S_-d x are sharing monomials.
- Disjoint binomials: kernel dimension not constant (p = 7: 6, 7, 8, 9,
  30; p = 13: 9, 10, 11, 12, 57); (9p - 3)/2 exactly when b is a
  translate of a (checked p = 5, 7). No normal form attempted.

No GAP, no ERROR. One MINOR (annotation), one addition.

### Tests

    python3 audits/scripts/audit_r034_claude_sec69_73_pass2.py E p lam
    python3 audits/scripts/audit_r034_claude_sec69_73_pass2.py F p lam k

Mode E (kernel of P -> Tr(P P') for every binomial up to translation;
asserts: predicted vectors valid, independent, and as many as the kernel
dimension):

    E: p 3 lambda 1
       disjoint                72 binomials up to translation; kernel dimensions {5: 54, 8: 9, 12: 9}
       sharing, same type      18 binomials up to translation; kernel dimensions {12: 18}
       sharing, two types      27 binomials up to translation; kernel dimensions {10: 27}
       normal form = kernel in all 45 sharing binomials (two types: (7p-1)/2 = 10; same type: (9p-3)/2 = 12)
    E: p 3 lambda 2
       disjoint                72 binomials up to translation; kernel dimensions {5: 54, 8: 9, 12: 9}
       sharing, same type      18 binomials up to translation; kernel dimensions {12: 18}
       sharing, two types      27 binomials up to translation; kernel dimensions {10: 27}
       normal form = kernel in all 45 sharing binomials (two types: (7p-1)/2 = 10; same type: (9p-3)/2 = 12)
    E: p 5 lambda 2
       disjoint               420 binomials up to translation; kernel dimensions {6: 300, 7: 60, 8: 30, 21: 30}
       sharing, same type      60 binomials up to translation; kernel dimensions {21: 60}
       sharing, two types      75 binomials up to translation; kernel dimensions {17: 75}
       normal form = kernel in all 135 sharing binomials (two types: (7p-1)/2 = 17; same type: (9p-3)/2 = 21)
    E: p 5 lambda 3
       disjoint               420 binomials up to translation; kernel dimensions {6: 300, 7: 60, 8: 30, 21: 30}
       sharing, same type      60 binomials up to translation; kernel dimensions {21: 60}
       sharing, two types      75 binomials up to translation; kernel dimensions {17: 75}
       normal form = kernel in all 135 sharing binomials (two types: (7p-1)/2 = 17; same type: (9p-3)/2 = 21)
    E: p 7 lambda 3
       disjoint              1260 binomials up to translation; kernel dimensions {6: 126, 7: 882, 8: 126, 9: 63, 30: 63}
       sharing, same type     126 binomials up to translation; kernel dimensions {30: 126}
       sharing, two types     147 binomials up to translation; kernel dimensions {24: 147}
       normal form = kernel in all 273 sharing binomials (two types: (7p-1)/2 = 24; same type: (9p-3)/2 = 30)
    E: p 7 lambda 2
       disjoint              1260 binomials up to translation; kernel dimensions {6: 126, 7: 882, 8: 126, 9: 63, 30: 63}
       sharing, same type     126 binomials up to translation; kernel dimensions {30: 126}
       sharing, two types     147 binomials up to translation; kernel dimensions {24: 147}
       normal form = kernel in all 273 sharing binomials (two types: (7p-1)/2 = 24; same type: (9p-3)/2 = 30)
    E: p 7 lambda 5
       disjoint              1260 binomials up to translation; kernel dimensions {6: 126, 7: 882, 8: 126, 9: 63, 30: 63}
       sharing, same type     126 binomials up to translation; kernel dimensions {30: 126}
       sharing, two types     147 binomials up to translation; kernel dimensions {24: 147}
       normal form = kernel in all 273 sharing binomials (two types: (7p-1)/2 = 24; same type: (9p-3)/2 = 30)
    E: p 11 lambda 2
       disjoint              5280 binomials up to translation; kernel dimensions {8: 990, 9: 3630, 10: 330, 11: 165, 48: 165}
       sharing, same type     330 binomials up to translation; kernel dimensions {48: 330}
       sharing, two types     363 binomials up to translation; kernel dimensions {38: 363}
       normal form = kernel in all 693 sharing binomials (two types: (7p-1)/2 = 38; same type: (9p-3)/2 = 48)
    E: p 11 lambda 3
       disjoint              5280 binomials up to translation; kernel dimensions {8: 990, 9: 3630, 10: 330, 11: 165, 48: 165}
       sharing, same type     330 binomials up to translation; kernel dimensions {48: 330}
       sharing, two types     363 binomials up to translation; kernel dimensions {38: 363}
       normal form = kernel in all 693 sharing binomials (two types: (7p-1)/2 = 38; same type: (9p-3)/2 = 48)
    E: p 11 lambda 6
       disjoint              5280 binomials up to translation; kernel dimensions {8: 990, 9: 3630, 10: 330, 11: 165, 48: 165}
       sharing, same type     330 binomials up to translation; kernel dimensions {48: 330}
       sharing, two types     363 binomials up to translation; kernel dimensions {38: 363}
       normal form = kernel in all 693 sharing binomials (two types: (7p-1)/2 = 38; same type: (9p-3)/2 = 48)
    E: p 13 lambda 3
       disjoint              8892 binomials up to translation; kernel dimensions {9: 1872, 10: 6084, 11: 468, 12: 234, 57: 234}
       sharing, same type     468 binomials up to translation; kernel dimensions {57: 468}
       sharing, two types     507 binomials up to translation; kernel dimensions {45: 507}
       normal form = kernel in all 975 sharing binomials (two types: (7p-1)/2 = 45; same type: (9p-3)/2 = 57)
    E: p 13 lambda 4
       disjoint              8892 binomials up to translation; kernel dimensions {9: 1872, 10: 6084, 11: 468, 12: 234, 57: 234}
       sharing, same type     468 binomials up to translation; kernel dimensions {57: 468}
       sharing, two types     507 binomials up to translation; kernel dimensions {45: 507}
       normal form = kernel in all 975 sharing binomials (two types: (7p-1)/2 = 45; same type: (9p-3)/2 = 57)

Mode F (every binomial P' up to translation, every valid P with
|P| <= k, monomials of P' allowed; rows = classes [y0 z_a w_a] in the
span of all Tr(t P), Tr(t P'); second histogram: only P with
|P| <= |P + P'|). Run times: seconds for p = 5, about 1 minute for
p = 7, k = 4, about 5 minutes for p = 11, k = 3.

    F: p 5 lambda 2: 555 binomials P' up to translation, every valid P with |P| <= 4
       disjoint             |P| = 1:     1170 valid P, rows histogram {1: 970, 2: 160, 3: 40}; with |P| <= |P + P'|: {1: 970, 2: 160, 3: 40}
       disjoint             |P| = 2:     1650 valid P, rows histogram {0: 1170, 1: 480}; with |P| <= |P + P'|: {0: 870, 1: 360}
       disjoint             |P| = 3:     2010 valid P, rows histogram {0: 510, 1: 1300, 2: 160, 3: 40}; with |P| <= |P + P'|: {0: 510, 1: 330}
       disjoint             |P| = 4:     2790 valid P, rows histogram {0: 2190, 1: 600}; with |P| <= |P + P'|: {0: 1320, 1: 240}
       sharing, same type   |P| = 1:      600 valid P, rows histogram {1: 480, 2: 120}; with |P| <= |P + P'|: {1: 480, 2: 120}
       sharing, same type   |P| = 2:     3240 valid P, rows histogram {0: 2820, 1: 420}; with |P| <= |P + P'|: {0: 2760, 1: 420}
       sharing, same type   |P| = 3:    12600 valid P, rows histogram {0: 11700, 1: 900}; with |P| <= |P + P'|: {0: 11700, 1: 420}
       sharing, same type   |P| = 4:    39360 valid P, rows histogram {0: 38520, 1: 840}; with |P| <= |P + P'|: {0: 36480, 1: 660}
       sharing, two types   |P| = 1:      825 valid P, rows histogram {1: 585, 2: 240}; with |P| <= |P + P'|: {1: 585, 2: 240}
       sharing, two types   |P| = 2:     4425 valid P, rows histogram {0: 2940, 1: 1425, 2: 60}; with |P| <= |P + P'|: {0: 2880, 1: 1410, 2: 60}
       sharing, two types   |P| = 3:    15675 valid P, rows histogram {0: 11320, 1: 4195, 2: 160}; with |P| <= |P + P'|: {0: 11320, 1: 3640, 2: 40}
       sharing, two types   |P| = 4:    41850 valid P, rows histogram {0: 32920, 1: 8830, 2: 100}; with |P| <= |P + P'|: {0: 30880, 1: 7930, 2: 40}
       witness of 3 rows, disjoint, |P| = 1: P' = ((0, 5), (1, 10)), P = ((1, 5),)
       witness of 3 rows, disjoint, |P| = 3: P' = ((0, 5), (1, 10)), P = ((0, 5), (1, 5), (1, 10))
    F: p 5 lambda 3: 555 binomials P' up to translation, every valid P with |P| <= 4
       disjoint             |P| = 1:     1170 valid P, rows histogram {1: 970, 2: 160, 3: 40}; with |P| <= |P + P'|: {1: 970, 2: 160, 3: 40}
       disjoint             |P| = 2:     1650 valid P, rows histogram {0: 1170, 1: 480}; with |P| <= |P + P'|: {0: 870, 1: 360}
       disjoint             |P| = 3:     2010 valid P, rows histogram {0: 510, 1: 1300, 2: 160, 3: 40}; with |P| <= |P + P'|: {0: 510, 1: 330}
       disjoint             |P| = 4:     2790 valid P, rows histogram {0: 2190, 1: 600}; with |P| <= |P + P'|: {0: 1320, 1: 240}
       sharing, same type   |P| = 1:      600 valid P, rows histogram {1: 480, 2: 120}; with |P| <= |P + P'|: {1: 480, 2: 120}
       sharing, same type   |P| = 2:     3240 valid P, rows histogram {0: 2820, 1: 420}; with |P| <= |P + P'|: {0: 2760, 1: 420}
       sharing, same type   |P| = 3:    12600 valid P, rows histogram {0: 11700, 1: 900}; with |P| <= |P + P'|: {0: 11700, 1: 420}
       sharing, same type   |P| = 4:    39360 valid P, rows histogram {0: 38520, 1: 840}; with |P| <= |P + P'|: {0: 36480, 1: 660}
       sharing, two types   |P| = 1:      825 valid P, rows histogram {1: 585, 2: 240}; with |P| <= |P + P'|: {1: 585, 2: 240}
       sharing, two types   |P| = 2:     4425 valid P, rows histogram {0: 2940, 1: 1425, 2: 60}; with |P| <= |P + P'|: {0: 2880, 1: 1410, 2: 60}
       sharing, two types   |P| = 3:    15675 valid P, rows histogram {0: 11320, 1: 4195, 2: 160}; with |P| <= |P + P'|: {0: 11320, 1: 3640, 2: 40}
       sharing, two types   |P| = 4:    41850 valid P, rows histogram {0: 32920, 1: 8830, 2: 100}; with |P| <= |P + P'|: {0: 30880, 1: 7930, 2: 40}
       witness of 3 rows, disjoint, |P| = 1: P' = ((0, 5), (1, 12)), P = ((0, 12),)
       witness of 3 rows, disjoint, |P| = 3: P' = ((0, 5), (1, 12)), P = ((0, 5), (0, 12), (1, 12))
    F: p 7 lambda 3: 1533 binomials P' up to translation, every valid P with |P| <= 4
       disjoint             |P| = 1:     3465 valid P, rows histogram {1: 2961, 2: 504}; with |P| <= |P + P'|: {1: 2961, 2: 504}
       disjoint             |P| = 2:     4788 valid P, rows histogram {0: 3780, 1: 1008}; with |P| <= |P + P'|: {0: 2772, 1: 756}
       disjoint             |P| = 3:     5670 valid P, rows histogram {0: 1323, 1: 3843, 2: 504}; with |P| <= |P + P'|: {0: 1323, 1: 882}
       disjoint             |P| = 4:     9135 valid P, rows histogram {0: 7623, 1: 1512}; with |P| <= |P + P'|: {0: 4851, 1: 756}
       sharing, same type   |P| = 1:     1764 valid P, rows histogram {1: 1512, 2: 252}; with |P| <= |P + P'|: {1: 1512, 2: 252}
       sharing, same type   |P| = 2:    13104 valid P, rows histogram {0: 11970, 1: 1134}; with |P| <= |P + P'|: {0: 11844, 1: 1134}
       sharing, same type   |P| = 3:    68796 valid P, rows histogram {0: 66150, 1: 2646}; with |P| <= |P + P'|: {0: 66150, 1: 1134}
       sharing, same type   |P| = 4:   285768 valid P, rows histogram {0: 283500, 1: 2268}; with |P| <= |P + P'|: {0: 274176, 1: 1638}
       sharing, two types   |P| = 1:     2205 valid P, rows histogram {1: 1701, 2: 504}; with |P| <= |P + P'|: {1: 1701, 2: 504}
       sharing, two types   |P| = 2:    16317 valid P, rows histogram {0: 12474, 1: 3717, 2: 126}; with |P| <= |P + P'|: {0: 12348, 1: 3696, 2: 126}
       sharing, two types   |P| = 3:    80115 valid P, rows histogram {0: 65520, 1: 14343, 2: 252}; with |P| <= |P + P'|: {0: 65520, 1: 12684}
       sharing, two types   |P| = 4:   295911 valid P, rows histogram {0: 252126, 1: 43659, 2: 126}; with |P| <= |P + P'|: {0: 242550, 1: 41013}
    F: p 7 lambda 2: 1533 binomials P' up to translation, every valid P with |P| <= 4
       disjoint             |P| = 1:     3465 valid P, rows histogram {1: 3045, 2: 336, 3: 84}; with |P| <= |P + P'|: {1: 3045, 2: 336, 3: 84}
       disjoint             |P| = 2:     4788 valid P, rows histogram {0: 3780, 1: 1008}; with |P| <= |P + P'|: {0: 2772, 1: 756}
       disjoint             |P| = 3:     5670 valid P, rows histogram {0: 1323, 1: 3927, 2: 336, 3: 84}; with |P| <= |P + P'|: {0: 1323, 1: 882}
       disjoint             |P| = 4:     9135 valid P, rows histogram {0: 7623, 1: 1512}; with |P| <= |P + P'|: {0: 4851, 1: 756}
       sharing, same type   |P| = 1:     1764 valid P, rows histogram {1: 1512, 2: 252}; with |P| <= |P + P'|: {1: 1512, 2: 252}
       sharing, same type   |P| = 2:    13104 valid P, rows histogram {0: 11970, 1: 1134}; with |P| <= |P + P'|: {0: 11844, 1: 1134}
       sharing, same type   |P| = 3:    68796 valid P, rows histogram {0: 66150, 1: 2646}; with |P| <= |P + P'|: {0: 66150, 1: 1134}
       sharing, same type   |P| = 4:   285768 valid P, rows histogram {0: 283500, 1: 2268}; with |P| <= |P + P'|: {0: 274176, 1: 1638}
       sharing, two types   |P| = 1:     2205 valid P, rows histogram {1: 1701, 2: 504}; with |P| <= |P + P'|: {1: 1701, 2: 504}
       sharing, two types   |P| = 2:    16317 valid P, rows histogram {0: 12474, 1: 3717, 2: 126}; with |P| <= |P + P'|: {0: 12348, 1: 3696, 2: 126}
       sharing, two types   |P| = 3:    80115 valid P, rows histogram {0: 65604, 1: 14175, 2: 336}; with |P| <= |P + P'|: {0: 65604, 1: 12516, 2: 84}
       sharing, two types   |P| = 4:   295911 valid P, rows histogram {0: 252210, 1: 43491, 2: 210}; with |P| <= |P + P'|: {0: 242634, 1: 40845, 2: 84}
       witness of 3 rows, disjoint, |P| = 1: P' = ((0, 7), (1, 14)), P = ((1, 7),)
       witness of 3 rows, disjoint, |P| = 3: P' = ((0, 7), (1, 14)), P = ((0, 7), (1, 7), (1, 14))
    F: p 11 lambda 3: 5973 binomials P' up to translation, every valid P with |P| <= 3
       disjoint             |P| = 1:    14355 valid P, rows histogram {1: 13035, 2: 1320}; with |P| <= |P + P'|: {1: 13035, 2: 1320}
       disjoint             |P| = 2:    19470 valid P, rows histogram {0: 16830, 1: 2640}; with |P| <= |P + P'|: {0: 12210, 1: 1980}
       disjoint             |P| = 3:    22440 valid P, rows histogram {0: 4785, 1: 16335, 2: 1320}; with |P| <= |P + P'|: {0: 4785, 1: 3300}
       sharing, same type   |P| = 1:     7260 valid P, rows histogram {1: 6600, 2: 660}; with |P| <= |P + P'|: {1: 6600, 2: 660}
       sharing, same type   |P| = 2:    83160 valid P, rows histogram {0: 78870, 1: 4290}; with |P| <= |P + P'|: {0: 78540, 1: 4290}
       sharing, same type   |P| = 3:   660660 valid P, rows histogram {0: 649770, 1: 10890}; with |P| <= |P + P'|: {0: 649770, 1: 4290}
       sharing, two types   |P| = 1:     8349 valid P, rows histogram {1: 7029, 2: 1320}; with |P| <= |P + P'|: {1: 7029, 2: 1320}
       sharing, two types   |P| = 2:    95469 valid P, rows histogram {0: 81510, 1: 13629, 2: 330}; with |P| <= |P + P'|: {0: 81180, 1: 13596, 2: 330}
       sharing, two types   |P| = 3:   726363 valid P, rows histogram {0: 649440, 1: 76263, 2: 660}; with |P| <= |P + P'|: {0: 649440, 1: 69300}
    F: p 11 lambda 2: 5973 binomials P' up to translation, every valid P with |P| <= 3
       disjoint             |P| = 1:    14355 valid P, rows histogram {1: 13255, 2: 880, 3: 220}; with |P| <= |P + P'|: {1: 13255, 2: 880, 3: 220}
       disjoint             |P| = 2:    19470 valid P, rows histogram {0: 16830, 1: 2640}; with |P| <= |P + P'|: {0: 12210, 1: 1980}
       disjoint             |P| = 3:    22440 valid P, rows histogram {0: 4785, 1: 16555, 2: 880, 3: 220}; with |P| <= |P + P'|: {0: 4785, 1: 3300}
       sharing, same type   |P| = 1:     7260 valid P, rows histogram {1: 6600, 2: 660}; with |P| <= |P + P'|: {1: 6600, 2: 660}
       sharing, same type   |P| = 2:    83160 valid P, rows histogram {0: 78870, 1: 4290}; with |P| <= |P + P'|: {0: 78540, 1: 4290}
       sharing, same type   |P| = 3:   660660 valid P, rows histogram {0: 649770, 1: 10890}; with |P| <= |P + P'|: {0: 649770, 1: 4290}
       sharing, two types   |P| = 1:     8349 valid P, rows histogram {1: 7029, 2: 1320}; with |P| <= |P + P'|: {1: 7029, 2: 1320}
       sharing, two types   |P| = 2:    95469 valid P, rows histogram {0: 81510, 1: 13629, 2: 330}; with |P| <= |P + P'|: {0: 81180, 1: 13596, 2: 330}
       sharing, two types   |P| = 3:   726363 valid P, rows histogram {0: 649660, 1: 75823, 2: 880}; with |P| <= |P + P'|: {0: 649660, 1: 68860, 2: 220}
       witness of 3 rows, disjoint, |P| = 1: P' = ((0, 11), (1, 22)), P = ((1, 11),)
       witness of 3 rows, disjoint, |P| = 3: P' = ((0, 11), (1, 22)), P = ((0, 11), (1, 11), (1, 22))

Controls of the new script: the numbers of valid P agree with a direct
enumeration of all k-subsets (p = 3, k = 2, 3, 4, and p = 5, k = 3; a
first version counted each 4-set three times, found by this control and
corrected before any number was recorded); row sets and validity agree
with the pass 1 functions rows_of, sig on 1600 random pairs (P, P'),
p = 5, 7, 11 (712 with a covered row).

### Not done

- Sections 70, 71 tables were not recomputed in the author's
  normalisation (the factor 2 of pass 1 stays unexplained).
- r410.py, r428.py were not run; their p = 11 searches go to |P| <= 6,
  the exhaustive enumeration here stops at |P| = 3 for p = 11 and at
  |P| = 4 for p = 5, 7.
- No row bound is proved for the one-type normal form, and no normal
  form for disjoint binomials.

### Verdict (sections 69 to 73, pass 2)

second AI audit: no gap found. R064 unchanged.


## Audit pass 2 of sections 74 to 80 (2026-12-19, run 291; item 25b-14): lemmas of 74, 75, 77, R065, R066

Audited state: the proof file after the auditor note of run 291 (commit
26367bd; sections 74 to 80, lines 2504 to 2670, are unchanged since
pass 1 apart from the auditor notes of run 29). Scope: the lemmas of
sections 74, 75, 77, R065 and the case eps = 0, L_X, L_Y nonempty of
R066 rederived by hand; R066 for eps = 1 and for one empty part, and the
run 29 repair (exactly one of sx, sy in P), were READ and tested, not
rederived. Sections 76, 78, 80 (map, data) read only. New script with no
code in common with the pass 1 scripts; the author's r431.py to r434.py
were not run.

### Hand check

- Section 74, Lemma (eps = 1): the classes of profile Y^2 X come only
  from x y (no other monomial of the normal form or of P' has an X- and
  a Y-variable), one class {t, y, x} per t in Y minus y, all with the
  same single X-variable x: E_t is unusable. The remaining Y^2 S classes
  ({t, s, y} in E'_t, {y, s, l} in E_y, l in L_Y) contain s itself, so
  they are equal only as sets: E_y is used iff every E'_l, l in L_Y, is.
  OK. (This is the "private class" point flagged in run 27: the unsafe
  pattern, a varying S-variable, sits only in the dropped E_t.)
- Section 75, Lemma: for t != y0 the pair {t-c, y0-c} of E_t equals the
  pair of E'_t' only for t = y0 + c, and a pair of E_t', c' only for
  t' = 2 y0 - t, c' = c + y0 - t (the two pairs of one E_t are distinct
  since t != y0). Hence t - y0 in c - C_0 for every c in C. OK;
  |T| <= |C| + 1 follows.
- Section 77, Lemma and R065: the relation "support at 2 y0 - t = support
  at t shifted by y0 - t" and the four possible supports: a nonzero
  shift maps a nonempty support to a support only if it is invariant
  (size p, excluded by |C| <= p - 2 for both C and C_0) or {0} -> C with
  |C| = 1. OK. The S-group generators have no yzw-class (every monomial
  of P and P' contains an S-variable), the X-group is symmetric and gives
  the same two vectors, the three groups have disjoint non-yzw profiles:
  the complete yzw-span is <K_0, E_y0>. The classes [s_c x y] are
  pairwise distinct and differ from K_0 (x is fixed). OK.
- Section 79, eps = 0, both parts nonempty: the edge-by-edge conditions
  were rederived (edges {u, y}, {u, l}, {l, y}, {l, l'}); free
  parameters alpha_y, beta_y = alpha_l, beta on L_Y; vectors K_0, Y_1,
  Y_2 with disjoint supports; the X-group gives the same Y_1, Y_2. OK.

### Findings

None (no GAP, no ERROR, no MINOR). R065 and R066 unchanged.

### Tests

    python3 audits/scripts/audit_r034_claude_sec74_80_pass2.py G p lam [n]
    python3 audits/scripts/audit_r034_claude_sec74_80_pass2.py H p lam k

G: R065 as an equality of spaces (span of ALL generators intersected
with the yzw-classes = <K_0, E_y0>, rows inside {K_0}) for all six
group assignments, all positions of x, y, all C (p = 5, 7) or 3 random
C per size (p = 11, 13). H: R066 with all L of size <= k, x, y allowed
in L, eps = 0, 1: rows <= 2, and span = <K_0, Y_1, Y_2> when eps = 0,
x, y not in L, both parts nonempty. p = 5: every L (complete).

    G: p 7 lambda 3: 18522 configurations; R065 holds as an equality of spaces in all with 2 <= |C| <= p-2
          ('2<=|C|<=p-2', 'rows', 0) 14112
          ('2<=|C|<=p-2', 'rows', 1) 2352
          ('|C|=1', 'dim', 3, 'rows', 0) 1260
          ('|C|=1', 'dim', 3, 'rows', 1) 504
          ('|C|=p-1', 'dim', 5, 'rows', 0) 252
          ('|C|=p-1', 'dim', 5, 'rows', 1) 42
    G: p 7 lambda 2: 18522 configurations; R065 holds as an equality of spaces in all with 2 <= |C| <= p-2
          ('2<=|C|<=p-2', 'rows', 0) 14112
          ('2<=|C|<=p-2', 'rows', 1) 2352
          ('|C|=1', 'dim', 3, 'rows', 0) 1260
          ('|C|=1', 'dim', 3, 'rows', 1) 504
          ('|C|=p-1', 'dim', 5, 'rows', 0) 252
          ('|C|=p-1', 'dim', 5, 'rows', 1) 42
    G: p 11 lambda 3: 20328 configurations; R065 holds as an equality of spaces in all with 2 <= |C| <= p-2
          ('2<=|C|<=p-2', 'rows', 0) 15840
          ('2<=|C|<=p-2', 'rows', 1) 1584
          ('|C|=1', 'dim', 3, 'rows', 0) 1781
          ('|C|=1', 'dim', 3, 'rows', 1) 397
          ('|C|=p-1', 'dim', 7, 'rows', 0) 660
          ('|C|=p-1', 'dim', 7, 'rows', 1) 66
    G: p 13 lambda 4: 34476 configurations; R065 holds as an equality of spaces in all with 2 <= |C| <= p-2
          ('2<=|C|<=p-2', 'rows', 0) 28080
          ('2<=|C|<=p-2', 'rows', 1) 2340
          ('|C|=1', 'dim', 3, 'rows', 0) 2575
          ('|C|=1', 'dim', 3, 'rows', 1) 467
          ('|C|=p-1', 'dim', 8, 'rows', 0) 936
          ('|C|=p-1', 'dim', 8, 'rows', 1) 78
    H: p 5 lambda 2: 307050 configurations with |L| <= 10; rows <= 2 in all; span = <K0, Y1, Y2> whenever eps = 0, x, y not in L, both parts nonempty
          (0, 'x or y in L', 0) 90120
          (0, 'x or y in L', 1) 24480
          (0, 'x or y in L', 2) 600
          (0, 'x, y not in L', 0) 29280
          (0, 'x, y not in L', 1) 8610
          (0, 'x, y not in L', 2) 360
          (1, 'x or y in L', 0) 91200
          (1, 'x or y in L', 1) 24000
          (1, 'x, y not in L', 0) 30240
          (1, 'x, y not in L', 1) 8160
    H: p 5 lambda 3: 307050 configurations with |L| <= 10; rows <= 2 in all; span = <K0, Y1, Y2> whenever eps = 0, x, y not in L, both parts nonempty
          (0, 'x or y in L', 0) 90120
          (0, 'x or y in L', 1) 24480
          (0, 'x or y in L', 2) 600
          (0, 'x, y not in L', 0) 29280
          (0, 'x, y not in L', 1) 8610
          (0, 'x, y not in L', 2) 360
          (1, 'x or y in L', 0) 91200
          (1, 'x or y in L', 1) 24000
          (1, 'x, y not in L', 0) 30240
          (1, 'x, y not in L', 1) 8160
    H: p 7 lambda 3: 276066 configurations with |L| <= 3; rows <= 2 in all; span = <K0, Y1, Y2> whenever eps = 0, x, y not in L, both parts nonempty
          (0, 'x or y in L', 0) 38556
          (0, 'x or y in L', 1) 10710
          (0, 'x or y in L', 2) 1008
          (0, 'x, y not in L', 0) 70812
          (0, 'x, y not in L', 1) 16044
          (0, 'x, y not in L', 2) 756
          (1, 'x or y in L', 0) 41328
          (1, 'x or y in L', 1) 8946
          (1, 'x, y not in L', 0) 74340
          (1, 'x, y not in L', 1) 13566
    H: p 7 lambda 2: 276066 configurations with |L| <= 3; rows <= 2 in all; span = <K0, Y1, Y2> whenever eps = 0, x, y not in L, both parts nonempty
          (0, 'x or y in L', 0) 38556
          (0, 'x or y in L', 1) 10710
          (0, 'x or y in L', 2) 1008
          (0, 'x, y not in L', 0) 70812
          (0, 'x, y not in L', 1) 16044
          (0, 'x, y not in L', 2) 756
          (1, 'x or y in L', 0) 41328
          (1, 'x or y in L', 1) 8946
          (1, 'x, y not in L', 0) 74340
          (1, 'x, y not in L', 1) 13566
    H: p 11 lambda 2: 368082 configurations with |L| <= 2; rows <= 2 in all; span = <K0, Y1, Y2> whenever eps = 0, x, y not in L, both parts nonempty
          (0, 'x or y in L', 0) 24420
          (0, 'x or y in L', 1) 5478
          (0, 'x or y in L', 2) 1320
          (0, 'x, y not in L', 0) 119460
          (0, 'x, y not in L', 1) 31020
          (0, 'x, y not in L', 2) 1980
          (1, 'x or y in L', 0) 25080
          (1, 'x or y in L', 1) 6138
          (1, 'x, y not in L', 0) 136620
          (1, 'x, y not in L', 1) 16566
    G: p 11 lambda 6: 20328 configurations; R065 holds as an equality of spaces in all with 2 <= |C| <= p-2
          ('2<=|C|<=p-2', 'rows', 0) 15840
          ('2<=|C|<=p-2', 'rows', 1) 1584
          ('|C|=1', 'dim', 3, 'rows', 0) 1790
          ('|C|=1', 'dim', 3, 'rows', 1) 388
          ('|C|=p-1', 'dim', 7, 'rows', 0) 660
          ('|C|=p-1', 'dim', 7, 'rows', 1) 66

The histograms of G at p = 5 and p = 7 coincide with those of the
pass 1 script (1200 / 300, 360 / 240, 120 / 30; 14112 / 2352), obtained
there with different code. As in pass 1: for eps = 1 two rows never
occur, and for |C| = 1 at most one row is seen (R058 allows 2).

### Verdict (sections 74 to 80, pass 2)

second AI audit: no gap found.

## Audit pass 2 of sections 81, 82 (2026-12-19, run 292; item 25b-15): equation of the mixed form, finite-support lemma

Second AI audit (same model family as the author; not an independent
human review). Audited blob of the proof file: 65f01f86ad (HEAD e23f74e;
no research commit since pass 2 of sections 74 to 80).
Scope: section 81 (the list of matches of the edge B_c(t), the
displayed equation, the "finite set" sentence), section 82 (Lemma and
the paragraph on the fully coupled case). The data sentences of
section 81 (r435.py, "at most 1 row") were NOT re-run; they carry the
ERROR annotation of run 29 (false for harmonic lambda) and no statement
depends on them. Angle of this pass: pass 1 verified the displayed
equation on kernel bases for random (C, L); this pass computes, for
EVERY (C, L_Y) at p = 5, 7, the exact set of t carrying a nonzero beta
somewhere in the solution space and compares it with the Lemma, and it
settles what happens in the case the Lemma excludes.

### Findings

1. Matches of B_c(t), t = y_0 + d, d != 0 (section 81): OK. Rederived
   without the text: {t-c, y_0-c} = {t'-c', y_0-c'} with (t', c') !=
   (t, c) forces c' = c-d, t' = y_0-d; = {t', y_0} forces d = c,
   t' = y_0-c; = {t', l} gives the two D-terms. No two edges of the
   same generator coincide except B_c(t) = D_{t-c}(t) for d = -c (the
   fourth term is then beta_t itself, as pass 1 noted). The equation
   follows.
2. Lemma of section 82: OK (one line from the equation: with the third
   term absent, beta_t = 1 needs one of the other three terms). Tested
   as an inclusion of the exact support in the set of the Lemma for
   every uncoupled c: no violation. The inclusion is an equality (with
   the intersection over the uncoupled c) in a minority of the
   configurations only; the Lemma claims no more.
3. Fully coupled case (text: "the support need not be finite a
   priori"): new. The support is all of Y exactly in one family,
   L_Y \ {y} = g^{-C} y, where beta = all ones is a solution
   (Proposition with proof in the "Auditor note (run 292)" of the proof
   file; it also gives the uncoupled twin L_Y \ {y} = complement, where
   the set of the Lemma is all of Y, consistently). Otherwise the
   support had at most |C| + |L_Y| + 1 elements in every fully coupled
   configuration computed (DATA, not proved). For |C| = |L| = 1 the
   family is l = g^{-d} y, the constant solution kappa of section 98.
   No MINOR, GAP or ERROR.

### Tests

    cd audits/scripts
    python3 audit_r034_claude_sec81_82_pass2.py S 5 2      (also S 5 3)
    S: p 5 lambda 2: 14400 configurations (all C, all L_Y, all y_0, all group assignments)
          ('fully coupled', 'L_Y larger: no all-ones solution, |supp| <= |C| + |L_Y| + 1') 3000
          ('fully coupled', 'L_Y minus y = g^{-C} y: beta = all ones is a solution, supp = Y') 900
          ('some c uncoupled', 'L_Y minus y = complement of g^{-C} y: beta = all ones is a solution') 900
          ('some c uncoupled', 'supp = intersection of the sets') 1260
          ('some c uncoupled', 'supp strictly smaller') 9240
    python3 audit_r034_claude_sec81_82_pass2.py S 7 2      (S 7 3: same counts)
    S: p 7 lambda 2: 338688 configurations (all C, all L_Y, all y_0, all group assignments)
          ('fully coupled', 'L_Y larger: no all-ones solution, |supp| <= |C| + |L_Y| + 1') 50568
          ('fully coupled', 'L_Y minus y = g^{-C} y: beta = all ones is a solution, supp = Y') 5292
          ('some c uncoupled', 'L_Y minus y = complement of g^{-C} y: beta = all ones is a solution') 5292
          ('some c uncoupled', 'supp = intersection of the sets') 11004
          ('some c uncoupled', 'supp strictly smaller') 271824
    python3 audit_r034_claude_sec81_82_pass2.py S 11 3 400   (sampled, half with forced coupling)
          fully coupled 7493 (bounded) + 5836 (all-ones family); uncoupled 13071
    python3 audit_r034_claude_sec81_82_pass2.py S 13 2 300   6754 + 4963; 11683
    python3 audit_r034_claude_sec81_82_pass2.py S 17 4 150   4624 + 3026; 7650

(The line "complement" counts configurations that are also counted in
one of the two lines below it.) The script asserts in every
configuration: the Lemma for every uncoupled c; the all-ones criterion
in both directions; independence of the Y-group solution space from
L_X (a random L_X is added and the result compared).

### Verdict (sections 81, 82, pass 2)

second AI audit: no gap found.

## Audit pass 2 of section 98 (2026-12-19, run 292; item 25b-16): R067, the mixed case |sigma| = |L| = 1

Second AI audit (same model family as the author; not an independent
human review). Audited blob: 65f01f86ad for section 98 (the auditor
note of run 292 was appended after it; section 98 itself unchanged
since pass 1).
Scope: section 98 only (statement and whole proof of R067), together
with the auditor remark of run 30 for l in {x, y}, and the counts of
sections 96, 97 that follow from R067 (two-unit configurations
6 * 4 (p-1) p^2; two unit rows 168 / 440 at p = 7 / 11, lambda = 2).
NOT in scope and not re-run: the searches and SAT / hill-climbing data
of sections 83 to 95 (pass 1 reproduced the displayed products only).
Angle: pass 1 compared the spans group by group with the spans written
in the proof (p <= 11). This pass (i) rederives every case by hand
before looking at the proof's intermediate claims, and (ii) tests the
THEOREM as one exact statement, the set of unit vectors and the
dimension of the yzw-span computed jointly over the three groups, for
every l in X u Y (x, y included), extended to p = 13 exhaustively and
p = 17, 19, 23 by sampling, with the row clause decided by the line map
rather than by a list of harmonic values.

### Findings by step

- Separation by group: OK (for eps = 0 the non-yzw profiles are X^2 S,
  Y^2 S, S^2 X, S^2 Y, one family per group of t; the S-group has no yzw
  class; for eps = 1 also X^2 Y, Y^2 X).
- eps = 0, Y-group: OK. alpha on {y-c} (and y), beta on {y, y+c},
  alpha_{y-c} = beta_{y+c}; W_1 = (x-e, y-c) + (l, y),
  Z = (x, y-c) + (x-e, y) + (l, y+c): recomputed, agree.
- eps = 0, X-group: OK. Pairs through x: alpha_u = [u = l] gamma_x +
  [u = x-e] gamma_{x+e}. Pairs through x-e give gamma_t = [t = l+e]
  gamma_{x-e} for t not in {x, x+e}. Generic l: uses x-e != l+e
  (l != x-2e), x-e != x+e (p odd), and the private pair {x+e, l}
  (l != x-e); only gamma_x = alpha_l survives. l = x+e: gamma_l free
  with alpha_{x-e} = gamma_l, V = (x, y-c) + (x-e, y), U = Z + V; needs
  x-e != x+2e (p != 3). l = x-2e: gamma_{x-e} free and pure,
  U = (l, y-c). l = x-e: gamma constant on X \ {x}; the p-1 >= 4 terms
  of V' in the column y-c against at most 2 from W_1, Z: V' is in no
  unit (this is where p >= 5 is used a second time). All four agree
  with the text.
- Units for eps = 0: OK (supports recomputed; disjoint in the two
  two-unit cases; W_1 + Z has weight 3 for l = x-e, 5 otherwise).
- eps = 1: OK. The sentence "gamma_sigma leaves [sigma s l]
  uncancelled" was checked with care, because S^2 X classes with
  different X-variables (x and l) CAN coincide after translation
  ([sigma s l] = [t s x] when l = g^d x, t = g^{-d} s). It is correct
  because the S^2 Y equations have already confined alpha to {sigma}
  and gamma to {s, sigma}, and alpha_sigma {sigma, s}@x cancels against
  gamma_s {s, sigma}@x; nothing is left to cancel {sigma, s}@l.
- Rows: OK. The six displacements of U for l = g^{-2d} x are
  (-2d, -lambda d), (-d, -2 lambda d), (d, 2 lambda d), (2d, lambda d),
  (-d, lambda d), (d, -lambda d): diagonal iff lambda = 2, 1/2, 1/2, 2,
  -1, -1.
- Byproduct (not in the text, consistent with it): the dimension of
  the yzw-span is 2 for eps = 1; for eps = 0 it is 3, and 4 exactly
  when l is g^d, g^{-d} or g^{-2d} of x or y (and 4 / 2 for l in
  {x, y}, as in the remark of run 30).

No MINOR, GAP or ERROR. The hypothesis l not in {x, y} of the unit
clause (pass 1) stays as annotated.

### Tests

    cd audits/scripts
    python3 audit_r034_claude_sec98_pass2.py U p lam [n]

asserts in every configuration (all six group assignments, all x, y,
d != 0, l in X u Y, eps): unit set = predicted set, dimension =
predicted, two rows only in the family l = g^{-2d} x or y with eps = 0,
and there exactly when the displaced point is on the diagonal.

    U: p 5 lambda 2: 12000 configurations; ... configurations with 2 rows: 80     (lambda 3 = 1/2: 80; lambda 4 = -1: 80)
    U: p 7 lambda 2: 49392 configurations; ... 2 rows: 168      (lambda 3: 0; lambda 4 = 1/2: 168; lambda 6 = -1: 168)
    U: p 11 lambda 2: 319440 configurations; ... 2 rows: 440    (lambda 3: 0; lambda 6 = 1/2: 440; lambda 10 = -1: 440)
    U: p 13 lambda 2: 632736 configurations; ... 2 rows: 624
    U: p 13 lambda 7: 120000 configurations (sampled); ... 2 rows: 95     (7 = 1/2)
    U: p 17 lambda 9: 48000 configurations (sampled); ... 2 rows: 21      (9 = 1/2)
    U: p 19 lambda 18: 30000 configurations (sampled); ... 2 rows: 7      (18 = -1)
    U: p 23 lambda 5: 18000 configurations (sampled); ... 2 rows: 0       (not harmonic)

At p = 7, lambda = 2 the configurations with two units and l not in
{x, y} number 7056 = 6 * 4 (p-1) p^2 (section 97), those with two unit
rows 168 (section 96 table; 440 at p = 11). The value 624 at p = 13 is
not stated in the file (its p = 13 run reports the maximum only).

### Verdict (section 98, pass 2)

second AI audit: no gap found.

## Audit pass 2 of sections 99 to 106 (2026-12-19, run 293; item 25b-17): R068, R069, R070, R071

Second AI audit (same model family as the author; not an independent
human review). Audited blob: 7c1050848b (sections 99 to 106 unchanged
since pass 1, apart from the two inline auditor notes of run 31).
Scope: statements and proofs of R068 (101), the proved paragraph of 102,
R069 (103), R070 (105), R071 (106), the run 31 auditor revision for
these sections, and the counts of sections 99, 100 that follow from
R071 (number of two-unit configurations, two unit rows at lambda = 2).
NOT in scope and not re-run: the author programs r447, r447x, r448,
r449 to r452b; the p = 13 exhaustive table of section 102 (replaced
here by sampling at p = 13, 17); sections 99, 104 manuscript remarks.
Angle: pass 1 compared spans group by group and tested units by a
membership test (p <= 7 exhaustive, two slices at p = 11). This pass
(i) rederives every proof by hand, including all nine "no chain" types
of the (1,1) case, which the file leaves to r452.py; (ii) tests R071
with the run 31 hypotheses as ONE exact statement about the unit set of
the joint yzw-span, for every 2-subset L of X u Y, exhaustively at
p = 5, 7 (four lambda), p = 11 (two lambda), sampled with planted family
members at p = 13, 17; (iii) tests R068 and R070 on the exact solution
space of one group, with new code.

### Findings by lemma

**R068 (section 101).** Rederived for x not in L_X. Step 1 (u outside
{x, x-e} u L_X, partner l_j != x-e): the pair {u, l_j} contains neither
x nor x-e, so only gamma_u {u, l_j} and gamma_{l_j} {l_j, u} can produce
it, the latter only if u in L_X. Step 2 (t in {x-e} u L_X, t != x,
u = t-e outside {x, x-e} u L_X): the pair {u, x-e} comes from
gamma_t {t-e, x-e}, from gamma_u {u, x-e} (if x-e in L_X; gamma_u = 0 by
step 1) and from gamma_{x-e} {x-e, u} (needs u in L_X, excluded). OK.
The run 31 form (L_X - x in place of L_X when x in L_X) follows from
P -> P + P'. OK. Tested on the exact X-group solution space, all L_X
with |L_X| <= 3 (x allowed), all x, d, six group assignments, random
L_Y: exhaustive p = 5, 7, 11; sampled p = 13, 17. The two exceptional
cases (L_X - x empty: support off x is exactly {x+e}; L_X - x = {x-e}:
gamma off x is a multiple of the constant vector) also hold in all.
Data (not a statement of the file): the closing sentence of section 101
bounds the dimension of the X-group solution space by |L_X| + 3; in all
kernels computed it is at most 3 (at most 2 for |L_X| = 3, x not in
L_X, p >= 7). The bound |L_X| + 3 is therefore far from sharp; a proof
of "at most 3" would simplify the type analysis of section 104.

**Section 102, proved paragraph.** (x-e).P with L_X = {x-e, x-2e}: the
two X^2 S pairs are both {x-2e, x-e}; output [sigma, x-e, y] =
(x-2e, y-c). OK. The remark of run 31 on singletons (pairs through x)
stands.

**R069 (section 103).** Pairs and the common equation rederived
([t s g^k x] -> {t-k, -k} after applying g^{-k}). delta_d: {d-k, -k}
must contain 0, so k = d. delta_t, t != 0, d: {t, d} = {t-k, -k} forces
t = -k, d = -2k (t = t-k is impossible). Rows: only the S-variable
moves. OK.

**R070 (section 105).** (a) and (b) rederived; in (a) the case k = -d
(alpha_d = gamma_0 + gamma_{-d}) is covered by the sum formula. In (b)
the match t = d - u is legal (t != 0 because u != d). OK.
MINOR (sharpening, proved; recorded in the auditor note of run 293 in
the proof file): the identity of (b), gamma_u = [-u in K_X]
gamma_{d-u}, applied to u and to d - u (also outside {0, d}) gives:
in the uncoupled case a point u outside {0, d} of the support needs
BOTH -u and u - d in K_X cap K_Y (or u = d/2 with -d/2 in K_X cap K_Y).
So the support is inside
{0, d} u {u : -u in K_X cap K_Y and u - d in K_X cap K_Y}.
Tested: all K_X, K_Y of size <= 3 (p = 5, 7), <= 2 (p = 11, 13), all d,
six assignments; (a), (b), (b') hold in all; the set of (b) is attained
only in 48 kernels at p = 5 and never at p = 7, 11, 13; the set of (b')
is attained in a small part of the kernels only (36 of 24300 at p = 7):
usually d is absent from the support, sometimes a pair u, d - u.

**R071 (section 106).** eps = 1: the X- and Y-group outputs K_0, W
rederived (W is the same vector from both groups); a D_t with t != 0
differs from K_0 in both coordinates, the non-D part of W shares one
coordinate with K_0, so W is in no unit; delta_d needs every pair
{d-k, -k} through 0 (the pairs for distinct k are distinct: equality
would give 2d = 0) and equal alpha_{-d} from the two equations, so
K_X = K_Y = {d}; delta_t needs t = d/2 and K_X, K_Y in
{{-d/2}, {-d/2, d/2}} with equal alpha, so both {-d/2} when |L| = 2
(neither can be empty, since {t, d} occurs in both equations). OK.
eps = 0, (2,0): W, Z, Q rederived; Z and W excluded as in the file;
a single gamma_t, t not in {x, x+e}, has the pairs {t-e, x-e}, {t, l}
(l in L_X - t), none through x, so their number must be even: t in
L_X, and then t = x-e, l_2 = x-2e. OK.
eps = 0, (1,1): W, V_X, U_X, C_X rederived; C_X = C_Y = W when both are
chains. The nine "no chain" types, done by hand here (the file refers
to r452.py): generic/generic <K_0, W>, weight of W is 3; x+e/generic:
W, V_X disjoint, weights 3, 3; x-2e/generic: W, U_X disjoint, weights
3, 2; x+e/y+c: V_X = V_Y, disjoint from W; x-2e/y-2c: U_X = U_Y,
disjoint from W; x+e/y-2c: W, V_X, U_Y pairwise disjoint (8 points);
the three mirror types by symmetry. None contains K_0; so the only unit
is K_0 in all nine. OK. The subcase "exactly one chain" is the run 31
repair; reread: OK.
MINOR (not an error; recorded in the auditor note): the proof lists
V_X, V_Y, U_X, U_Y as if independent; V_X = V_Y when l = x+e, m = y+c
and U_X = U_Y when l = x-2e, m = y-2c. The dimension of the yzw-span in
the (1,1), eps = 0 case is therefore
2 + [l special] + [m special] - [same kind] - [both chains],
special = g^d a, g^{-2d} a or g^{-d} a of the own a; confirmed in every
configuration below. No effect on the units.

### Tests

    cd audits/scripts
    python3 audit_r034_claude_sec99_106_pass2.py U2 p lam [n]
    python3 audit_r034_claude_sec99_106_pass2.py K8 p lam [n]
    python3 audit_r034_claude_sec99_106_pass2.py K0 p lam [n]

U2 asserts, for every 2-subset L of X u Y, both eps, all x, y, d, six
group assignments: unit set of the joint yzw-span = predicted set
(x, y not in L: K_0 plus the unit of the four families; L = {x, y}: K_0
and [sigma x y]; exactly one of x, y in L: K_0), dimension = predicted
in the (1,1), eps = 0 case, two unit rows only in the eps = 0 families
and there exactly when the displaced point is on the diagonal.

    U2: p 5 lambda 2: 54000 configurations; ... two units in the four families: 2400; configurations with 2 rows: 80   (lambda 3, 4: same)
    U2: p 7 lambda 2: 321048 configurations; ... four families: 7056; 2 rows: 168   (lambda 4, 6: same; lambda 3: 0 rows)
    U2: p 11 lambda 2: 3354120 configurations; ... four families: 29040; 2 rows: 440
    U2: p 11 lambda 3: 3354120 configurations; ... four families: 29040; 2 rows: 0
    U2: p 13 lambda 7: 918000 configurations (sampled + planted); ... 2 rows: 315    (7 = 1/2)
    U2: p 17 lambda 9: 244800 configurations (sampled + planted); ... 2 rows: 50     (9 = 1/2)

7056 = 6 * 4 (p-1) p^2 and 168 at p = 7 agree with the table of section
99; 29040 = 6 * 4840 at p = 11 agrees with it per assignment. The entry
"110" (p = 11, lambda = 2, one permutation) is not comparable with the
total 440 over six assignments without knowing the permutation; not
checked. The theorem also holds at p = 5 (stated for p >= 7).

    K8: p 5 lambda 2: 3120 kernels, R068 (run 31 form) and the two exceptional cases hold in all   (lambda 3: same)
    K8: p 7 lambda 2: 16128 kernels ...   (lambda 3: same)
    K8: p 11 lambda 2: 153120 kernels ... (exhaustive; lambda 3: same)
    K8: p 13 lambda 5: 180000 kernels (sampled) ...
    K8: p 17 lambda 3: 120000 kernels (sampled) ...
      largest dimension of the X-group solution space by |L_X - x|: {0: 3, 1: 3, 2: 3, 3: 2}   (p >= 7; {.., 3: 3} at p = 5)
    K0: p 5 lambda 2: 10752 S-group kernels; R070 (a) in all, (b) in all uncoupled
    K0: p 7 lambda 2: 63468 ...   (lambda 3: same)
    K0: p 11 lambda 2: 188100 ...
    K0: p 13 lambda 5: 449280 ...

### Verdict (sections 99 to 106, pass 2)

second AI audit: no gap found. Two MINOR remarks (sharpened support set
for R070 (b); coincidences V_X = V_Y, U_X = U_Y and the dimension
formula in R071), both recorded in the proof file as an auditor note;
no statement changed. The hypotheses added in run 31 (x not in L_X for
R068; L != {x, y} for the unit clause of R071) stay as annotated.
A later pass should look at: the p = 13 exhaustive data of section 102
(only sampled here); a proof that the X-group solution space has
dimension at most 3; the manuscript statement thm:mixed2 (item 29).

## Audit pass 2 of sections 107 to 116 (2026-12-19, run 293; item 25b-18): data of 108, 109, 111, 112; R072 to R076

Second AI audit (same model family as the author; not an independent
human review). Audited blob: e7b05fd1c0 (sections 107 to 116 unchanged
since pass 1, apart from the two inline auditor notes of run 32).
Scope: the proved paragraph of section 109, R072 (110), R073 (113),
R074 (114), R075 and the conditional proposition (115), the lemma and
R076 (116), the run 32 auditor revision, and the data tables of
sections 108 (|L| = 3, p = 7) and 112 (|sigma| = 2, |L| = 2, p = 7).
NOT in scope and not re-run: the author programs r453 to r462; the
|L| = 4 data of section 109 (r455.py); the p = 11 tables of sections
111, 112 as exhaustive runs (sampled here); R072 was reread but not
re-tested (pass 1 tested it exhaustively for |L_X| <= 3).
Angle: pass 1 tested the lemmas group by group at p = 7 (11 for some).
This pass (i) rederives the proofs by hand, (ii) tests R074 / R076 as
exact unit-set statements on the joint span for ALL C with
2 <= |C| <= p-2 at p = 5, 7 and sampled C at p = 11, 13, (iii) turns the
data of section 108 into an exact unit-set prediction tested for every
3-subset L (x, y allowed), which also covers the family "exactly one of
x, y in L" left open by pass 1, (iv) treats the case |C| = p-1 excluded
from R076.

### Findings

**Section 109, proved paragraph; R072.** Reread; nothing to add to
pass 1 (hypothesis x not in L_X as annotated). OK.

**R073 (a), R075, lemma of 116.** Star argument rederived: star i has
centre y - c_i and leaves B - c_i; an edge from the centre y - c_i to a
non-centre lies in star i only; {y, y - c_i} lies in the star of y and
in star i (iff c_i in B'); {y - c_i, y - c_j} in star i iff
c_i - c_j in B', in star j iff c_j - c_i in B'. Lemma: tau in T is some
c_i - c_j with i != j (otherwise c_i - tau = 0 for all i, impossible for
k >= 2), so B' = -B'; with C - tau and C + tau inside C u {0} the forward
and backward walks from c in C stay in C until they hit 0, and together
cover the cycle: k = p-1. OK.

**R074 (114).** eps = 0: the only points in rows y - c_1 != y - c_2 are
the translates of Gamma (X-group) and of {x} (B); a unit forces
Gamma = b{x}; then alpha = b 1_L off x and the X-output is bB (+ K_0 if
x in L, pass 1). OK. eps = 1, |L| = 1: the S^2 Y equation kills gamma
outside {0, d_1, d_2} and gives gamma_{d_1} = gamma_{d_2}; alpha is
common to the S^2 X and S^2 Y equations, so the S^2 X equation reduces
to gamma_{d_1} ({d_1 - k, -k} + {d_2 - k, -k}) = 0, two distinct pairs.
OK.

**R076 (116).** Follows from the lemma and the row count with k >= 2
rows. OK. Nothing in the proof restricts |L| (L = X is allowed).

**Addition 1 (proved; auditor note of run 293, item 1): the case
k = p-1.** R076 excludes k = p-1 because the lemma fails there. The
conclusion still holds for every nonempty proper L in X (eps = 0,
p >= 5): with P + P' = N (x + y) + s L, N the sum of all S-variables,
every generator output is a full line in the direction of g plus points
of L-columns, and a count of points per row (the Y-group solutions are
beta symmetric about y) leaves only K_0. Proof in the proof file;
tested for ALL nonempty L at p = 5, 7 and sampled L at p = 11 (mode
R7). For L = the whole group the proof does not apply; the data give
the single unit K_0 there too.

**Addition 2 (data).** Section 108 as an exact statement: for
|sigma| = 1, |L| = 3, x, y not in L, the unit set is {K_0}, plus
[sigma x y] exactly for eps = 0 and L = {g^-d a, g^-2d a, g^-2d b}:
no mismatch in any configuration, also at p = 5. For x, y both in L the
unit set is that of R067 for the third element (as predicted by
P -> P + P'). For exactly one of x, y in L (not covered by the author's
data; pass 1: rows <= 1 on one slice): rows <= 1 in all configurations,
and there is exactly one two-unit family,
  eps = 0, L = {a, g^d x, g^d y}, a in {x, y}  (one class under L -> L + {x, y}),
with second unit [sigma x y] (an S-move of K_0, never a second row);
(p-1) p^2 members per assignment and per a. Not proved.

No GAP, no ERROR. The hypothesis notes of run 32 stay as annotated.

### Tests

    cd audits/scripts
    python3 audit_r034_claude_sec107_116_pass2.py U3|R6|R7|S2 p lam [n]

    U3: p 5 lambda 2: 144000 configurations; rows <= 1 whenever x, y are not both in L; mismatches of the predicted unit set: 0   (lambda 3, 4: same)
    U3: p 7 lambda 2: 1284192 configurations; ... mismatches: 0      (lambda 3: same)
        ('x, y not in L', units 1): 384552 + 388080; family of section 108 (units 2): 3528   [776160 and 3528 as in the table of section 108]
        two units, one of x, y in L: L = {x, g^d x, g^d y}: 1764; L = {y, g^d x, g^d y}: 1764   (eps 0, second unit [sigma x y])
    U3: p 11 lambda 2: 2424000 configurations (sampled + planted); ... mismatches: 0
    U3: p 13 lambda 7: 909000 configurations (sampled + planted); ... mismatches: 0
    R6: p 5 lambda 2: 58500 configurations; for |C| <= p-2: unit set {K_0} in all, other-group solution space supported on the base variable in all   (lambda 3, 4: same)
    R6: p 7 lambda 2: 1000188 configurations; ...  (lambda 3: same)   |C| = p-1: units = {K_0} in 16464 of 16464, other-group support all 7 variables
    R6: p 11 lambda 2: 42840 configurations (sampled); ...
    R6: p 13 lambda 3: 34811 configurations (sampled); ...
    R7: p 5 lambda 2: 9300 configurations; sigma = S - s, eps = 0: unit set {K_0} for every nonempty proper L   (lambda 3: same; L = whole group: 1 unit, K_0, in 300 of 300)
    R7: p 7 lambda 2: 74676 configurations; ...   (lambda 3: same; whole group: 588 of 588)
    R7: p 11 lambda 2: 59532 configurations (sampled L); ...
    S2: p 7 lambda 2: 582120 configurations; max unit rows 1; two-unit configurations 1764   (lambda 3: same; all with eps = 1 and L in two groups)
    S2: p 11 lambda 2: 456000 configurations (sampled); max unit rows 1; two-unit configurations 247

R6 covers L inside one group with 1 <= |L| <= 2 (x, y allowed), eps = 0,
and eps = 1 for |C| = 2, |L| = 1. S2 reproduces the p = 7, |L| = 2 row of
the table of section 112 (582 120 configurations, 1 764 with two
units); new information: all two-unit configurations have eps = 1 and
L split between the two groups.

### Verdict (sections 107 to 116, pass 2)

second AI audit: no gap found. One proved addition (k = p-1), one data
addition (the family with exactly one of x, y in L). A later pass
should look at: a proof for the new family and for "rows <= 1" when
exactly one of x, y is in L; |L| = 4 data of section 109 (never
re-run); k = p-1 with L the whole group (data only); OPEN_PROBLEMS.md
wording of the conjecture (hypothesis x, y not in L).
