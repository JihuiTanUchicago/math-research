# Audit of papers/upper_bounds_Qp.tex

## Pass 1, 2026-12-18 (run 263, checklist item 29): whole manuscript (465 lines) against the R034 notes

Audited blob: 27847f48ee (before the auditor revision; `git log -1` shows 15248e9 in this shallow clone).
Read completely, line by line. The notes behind it (proofs/R034_GENERALIZATION_01.md, LB34;
proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 1 to 116, R035 to R076) were audited in rows 25a and 25b-1 to
25b-18; this pass asks whether the manuscript states what the notes prove, with the hypotheses found there, and
re-tests the manuscript's own formulas with a new script that shares no code with the author's scripts or with
the earlier audit scripts.

Verdict: second AI audit: gap repaired (hypotheses missing in Theorems 10, 11 and in the support lemma; one
false sentence and one uncovered case in the proof of Theorem 9; one stale false sentence in the final
summary). The upper bounds (Theorems 1, 3, 4, Proposition 2), which are the subject of the title: no gap found.
Theorem numbers below are those of the compiled manuscript: 1 = thm:A, 2 = five-row gadget, 3 = thm:B,
4 = thm:C, 5 = graph criterion, 6 = lines, 7 = thm:D, 8 = thm:two, 9 = thm:mono, 10 = thm:mixed,
11 = thm:mixed2, 12 = conjecture.

### Findings

Sections 1 to 4 (upper bounds).

- Section 1 (orbit products, corrections). OK. x-degree 0, 1, 2 parts of an orbit sum rederived; a = a' gives no
  term because x_a^2 = 0; rank of the flattening <= number of distinct nonzero N_{aa'}.
- LB34 as quoted. OK. The literal construction leaves a residual of x-degree two with exactly k + 2 distinct
  quadrics (also the flattening rank), k = floor(p/3), for the eight primes 7 <= p <= 31.
- Theorem 1. OK. Case p = 1 mod 3 rederived term by term by hand; in the case p = 2 mod 3 the two-row triple
  was rederived by hand and the triple at 0 by machine. The literal modified construction has residual of
  x-degree two with k + 1 distinct quadrics, total (k + 1)(p + 1); the change of the orbit sums equals the
  Delta displayed in the proof (both cases). The calculation uses only index arithmetic and the distinctness
  of the rows 0, ..., 4, p - 2, p - 1, hence p >= 11 in the second case; p = 5 is the owner's 12 (LB36 in the
  registry; not retested here). MINOR 1: T_c denotes
  sum_b y_b w_{2b+c} here and the row cubic T_a in Section 1.
- Section 3 (SAT). Not reproduced (no SAT solver in the container): '12 optimal at p = 5, 48 optimal at
  p = 11 within LB34's pure parts' rests on the author's CryptoMiniSat runs only.
- Proposition 2. OK. The nine products were listed by hand (2 + 1 + 4 + 2) and match the text; one gadget with
  the other rows monomial has residual of x-degree two for every admissible (lambda, gamma) at p = 7, 11, 13
  (12, 56, 90 pairs).
- Theorem 3. OK. Five blocks (0,1), (1,2), (2,3), (2,4), (3,4) rederived; N_23 = Tr(y_0 y_{-1}) is the same in
  every translate. Totals with grouped corrections, p = 7 to 43: 32, 63, 100, 149, 203, 268, 427, 428, 850,
  equal to the formula except at p = 7, 11, 23 (formula 33, 64, 270); the six 'computed totals' of the
  manuscript are reproduced. In every case the flattening rank equals the number of distinct quadrics.
- Theorem 4. No gap found, with two reservations. MINOR 2 (exposition): the manuscript does not define the
  spokes ('A = x_0 z_0 + y_0 z_gamma + ...'), so the block list of the proof cannot be checked from the
  manuscript alone; it was rederived from the notes in row 25b-7, and the tile N = 68 was expanded there at
  p = 229, 233, 307. This pass checked the arithmetic only: copies fit (w + N(J - 1) <= p - 1, NJ <= p),
  rows of different copies are distinct, and the displayed formula is <= (23/68) p^2 + 320 p + 39 for all
  17 935 primes in (228, 200 000); by the estimate J >= (p - 228)/68 it is <= (23/68) p^2 + 152 p - 128 for
  every p > 228. MINOR 3: the constant 320 is therefore not sharp (true but loose).
- Table 1. lambda = 2 column equals (k + 1)(p + 1) in all 17 rows (by hand). lambda = 3 column equals the
  table of section 38 of the notes (row 25b-7). MINOR 4: 'best explicit upper bounds' is out of date against
  audits/witnesses/ (346, 518, 656 at p = 29, 37, 41; table 347, 519, 658).

Section 5 (one orbit product).

- Criterion for a covered row, Lemma 5, Lemma 6. OK (coordinates, slopes infinity, 0, lambda, all different
  from 1 because lambda is not 0 or 1). MINOR 5: in Lemma 5 't in m_1' should read 't in m_1, t not in m_2'.
- Theorem 7. Statement OK (R054 to R056, row 25b-8, exhaustive there for p <= 17); example reproduced
  (rows 0, 1, -1 at p = 5, 7, 11, 13). MINOR 6: the sentence 'three distinct parallel lines' is false when
  m_2 is a translate of m_1 (same finding as in row 25b-8); conclusion unchanged; bracket added.
- Theorem 8. Statement OK (R059, row 25b-10, exhaustive there for p <= 17). MINOR 7: the proof is a summary.
  'The validity condition leaves P = P' or {c, d} inside ...' is exactly Step 1 of section 60 of the notes,
  where one case (partner class 3, types SA, SB) was missing and was supplied by the auditor in run 26. The
  manuscript proof is complete only together with that revision. Not re-derived in this pass.
- Theorem 9. Statement OK (R061 to R063). GAP in the proof, already found in the notes (run 26) and carried
  into the manuscript unchanged: 'each E_t, t in U minus u_0, contains private classes {t, u_0, w} and is
  useless' is false when Gamma_W = W, because [g^-f u_0, u_0, w] = [g^f u_0, u_0, g^f w]. Counterexample
  re-confirmed with the new script: P = u_0 (sum of all w) + v_0 w_1, E_{g u_0} + E_{g^-1 u_0} is a sum of two
  yzw-classes (p = 7, 11; lambda = 2, 3; three group assignments). Consequence: the case 'both nonempty' is
  not covered when one W-set is full. Repair: auditor revision of sections 62 to 66 of the notes (only d(m_0)
  is covered there). The case 'Gamma_W nonempty, Delta_W empty' does not use the false sentence (no U-generator
  has a yzw-class). Bracket added in the manuscript; statement unchanged.
- Theorem 10. ERROR in the unit clause as worded: the normal form allows l = x (and, in the symmetric case,
  l = y; the two are the same product because P and P + P' give the same product), and then the span has the
  second unit [sigma x y] for BOTH values of epsilon, although l is not in {g^d x, g^-2d x}. Counterexample:
  p = 7, lambda = 3, S = y-group, X = z-group, Y = w-group, s = y_0, x = z_0, y = w_0, d = 1, l = z_0, eps = 0:
  units [y_0 z_0 w_0] and [y_0 z_6 w_4] = [y_1 z_0 w_0]. For l not in {x, y} the clause is correct and is in fact
  an equivalence. The row bounds (at most 1, at most 2 for harmonic lambda, two rows only for l = g^-2d x and
  eps = 0) hold in every configuration, l = x included. Hypothesis added in a bracket. Same finding as run 30
  on R067.
- Support lemma and S-group lemmas (paragraph before Theorem 11). Hypothesis x not in L_X added from run 31
  (R068, counterexample L_X = {x, x - e}); NOT retested in this pass.
- Theorem 11. ERROR in 'a second unit exactly in four families' as worded: L = {x, y} has the second unit
  [sigma x y] for both eps and belongs to none of the families (252 configurations per eps in the test below).
  If L contains exactly one of x, y the only unit is K_0. Row bounds true for all these L. For L avoiding
  {x, y} a control on 11 088 configurations per lambda agrees with the theorem. Hypothesis added in a
  bracket. Same finding as run 31 on R071.
- Section 6. 'rows <= cross pure monomials': section 15 of the notes (row 25b-4). The data sentences (six-row
  pairs at p = 7, 11, 13; 554 880 parameter sets at p = 17; 65 against 56 products at p = 11) were not
  reproduced in this pass (rows 25b-4, 25b-16 cover part of them). ERROR (stale sentence, no dependent
  result): 'the mixed case is open (computations: at most 1)' contradicts Theorems 10, 11 of the same
  manuscript and is false for harmonic lambda (two rows: 84 of 10 584 configurations at p = 7, lambda = 2
  with |L| = 1). Bracket added. What is open is |L| >= 3.

### Tests

    python3 audits/scripts/audit_upper_bounds_Qp_tex_pass1.py A     (0.1 s)
    python3 audits/scripts/audit_upper_bounds_Qp_tex_pass1.py B     (0.2 s)
    python3 audits/scripts/audit_upper_bounds_Qp_tex_pass1.py C     (0.3 s)
    python3 audits/scripts/audit_upper_bounds_Qp_tex_pass1.py S     (3 min)

A (p, k | LB34: distinct N, flattening rank, total | with the saving | (k+1)(p+1)):

     7  2 | 4 4 25 | 3 3 24 | 24
    11  3 | 5 5 49 | 4 4 48 | 48
    13  4 | 6 6 71 | 5 5 70 | 70
    17  5 | 7 7 109 | 6 6 108 | 108
    19  6 | 8 8 141 | 7 7 140 | 140
    23  7 | 9 9 193 | 8 8 192 | 192
    29  9 | 11 11 301 | 10 10 300 | 300
    31 10 | 12 12 353 | 11 11 352 | 352
    all as stated: True
    change of the orbit sums equals the Delta of the proof (both cases), p <= 31: True

B (p | orbit products, distinct N, flattening rank, total | formula | manuscript):

     7 | 4 4 4 32 | 33 | 32
    11 | 5 8 8 63 | 64 | 63
    13 | 7 9 9 100 | 100 | 100
    17 | 8 13 13 149 | 149 | 149
    19 | 10 13 13 203 | 203 | -
    23 | 11 15 15 268 | 270 | 268
    29 | 14 21 21 427 | 427 | -
    31 | 13 25 25 428 | 428 | -
    43 | 19 33 33 850 | 850 | 850

C: 17935 primes in (228, 200000): formula <= stated bound in all; least slack 48831.4 at p = 229 (value 42225).

S, Theorem 10, all groups, x, y, d, l, eps (p = 11: x at two positions). Number of configurations by
(units, rows); 'violations of the unit clause with l != x: 0; violations of the row clauses: 0' in all six runs:

    p = 7 lambda = 2    l != x eps = 0: (1,0) 6048, (1,1) 1008, (2,0) 2604, (2,1) 840, (2,2) 84
                        l != x eps = 1: (1,0) 9072, (1,1) 1512
                        l = x, each eps: (2,0) 1260, (2,1) 504
    p = 7 lambda = 3    l != x eps = 0: (1,0) 6048, (1,1) 1008, (2,0) 2520, (2,1) 1008
                        l != x eps = 1: (1,0) 9072, (1,1) 1512
                        l = x, each eps: (2,0) 1260, (2,1) 504
    p = 11 lambda = 2   l != x eps = 0: (1,0) 9600, (1,1) 960, (2,0) 2200, (2,1) 400, (2,2) 40;  l = x: (2,0) 1080, (2,1) 240
    p = 11 lambda = 3   l != x eps = 0: (1,0) 9600, (1,1) 960, (2,0) 2160, (2,1) 480;            l = x: (2,0) 1080, (2,1) 240
    p = 5 lambda = 2, 3 (both harmonic at p = 5): same pattern, two rows in 40 configurations

S, Theorem 11 at p = 7, lambda = 2 and 3 (identical counts), S-group one of y, z, w with X < Y, x at two positions:

    |L meet {x, y}| = 1: 1 unit, 6048 configurations for each eps
    |L meet {x, y}| = 2: 2 units, not in the four families, 252 configurations for each eps
    largest number of rows when L meets {x, y}: 1
    control, L avoiding {x, y} (one third of them): 11088 configurations, disagreements with the theorem: 0

Here 'unit' means: a single yzw-class that belongs to the span of all Tr(t P'), Tr(t P); 'row covered' means
that the class [y_0 z_a w_a] is such a unit.

Compilation: pdflatex runs without errors on the revised source (9 pages after the added brackets). The file
papers/upper_bounds_Qp.pdf was not rebuilt.

### Not checked

SAT statements (Section 3; optimality claims). The hub-and-spoke block list of Theorem 4 beyond its
arithmetic. The proofs of Theorems 7, 8 beyond the comparison with the audited notes. The support lemma
and the three S-group statements before Theorem 11. Theorem 11 for p >= 11 and for the three group
assignments with X > Y (symmetric by the statement). All data sentences of Section 6. The p = 5 value 12.

### For a later pass

Rederive Theorem 8 from the manuscript text alone (it is the most compressed proof and its key reduction is
only stated). Test the support lemma with the hypothesis x not in L_X at p = 7. If the research session
rebuilds the PDF, check that the brackets survive.
