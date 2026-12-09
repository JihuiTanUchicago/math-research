# Audit of proofs/SGEN_MULTIPARTITE_CLAUDE.md (second AI audit)

## Pass 1: run 131, 2026-12-09

Audited state: last commit of the file 3e1ced9d (round 1618), blob 568d13108d before the auditor notes, 157 lines.
Scope: the whole file, Sections 0 to 14, read line by line, together with Sections 470, 471, 473 to 476 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md (R647, R648, R650 to R653). NOT read: Section 472 (R649, a computation) and
Sections 477 to 479. NOT audited here: R574 (SPARSE-VDC in degree C(s,2)), R622, R640 (audited in run 130), R646
(run 130), Janson's inequality as quoted.

### Verdict

- s = 4, 5, 6, every p in (0, 1/2], null and planted: second AI audit: no gap found, conditional on R574, R622, R640,
  R646; constants must be read as in R1 to R3 of the Auditor revision (several unions do not close as literally
  written).
- s >= 7: second AI audit: OPEN GAP. The induction of Section 10 (i) ('the same argument is repeated') and the last
  sentence of Section 14 are not proofs; for s >= 7 the blocks J_(v5 v6) depend on further apex-apex rows and on
  alpha_t(p1, .), t >= 7. Precise statement of the missing lemma: R4 of the Auditor revision (NESTED MULTILINEAR
  SMALL BALL). The auditor believes s = 7 goes through with one more level and sees no obstruction in general, but
  no proof exists in the repository.

### Findings by section

| Section | Claim | Finding |
|---|---|---|
| 0, 1 | setup, flattening, reduction to E 2^(-rank F) | OK (top degree only on transversals; the edges p1p3, p2p4 carry the quadratic variables, so their directions do not occur; rank M >= rank F, Cauchy-Schwarz). Conditional on R574. |
| 2 | four linearizations | OK (multilinearity of det; unit rows give the minor). |
| 3 | linearity in z, P(E) | OK; it is an identity: E_z 2^(-rank F) = E_z E_(x,y) (-1)^(x F y) = P(all z-coefficients vanish). |
| 4 | factorization over p4 | OK (y(., p4), v(., p4), delta(p4, .) occur only in conditions with that p4; the function of (Sh, Phi) is the same for every p4). |
| 5 | RANK-CODE SELECTION | OK given R640; the union over (Delta, delta(p4, .)) has 2^(O(m)) terms. |
| 6 (a) to (d) | row process, pigeonhole, support, column process | OK with |A1| >= beta m/d0^2 (13.2). G_l depends on p3 through gamma(p3, .) and on k; the L3 event must hold for all typical values gamma0 (a 2^(O(m)) union, as 13.1 says). |
| 6 (e) | column small ball, s = 5 | MINOR, two points, annotated: nonvanishing of L_p1 is not enough (dimension of W_p1 is what is used); rank of the stacked map versus dimension of the span (factor d0, lemma R1). |
| 7 (a), (b), 11, 13.3 | row goodness, Janson with marked edges | OK as mathematics (distinct tuples give distinct beta-monomials, G4; count |C| - 1 = C(r,2) + 4r exactly; the reduction to the 9 x 9 determinant, G2). After Sections 10 and 14 no step for s <= 6 seems to use E_Jan. |
| 8 | NONDEGENERACY | OK (Laplace; chi restricted to C nonzero because j0 is in C). |
| 9 | assembly | OK; constants as in R2. |
| 10 Lemma A, B | block row process, linear block | OK. |
| 10 (i) | J rank, K count | s = 6: MINOR (constants: H(3c) > 3c, two constants needed; J depends on p1 through chi). s >= 7: GAP, open. |
| 10 (ii), (iii) | bad rows, stack rank | OK. |
| 10 (iv) | column small ball | MINOR: '2^m 2^(-c m)' is vacuous; entropy count supplied. |
| 12 | every p | OK at the level of detail given (a transversal contributes only if all its edges are in S; every thinning is private to the process vertex or enters the density of the shared eta-graph). Inherits the s >= 7 gap. |
| 13, 14 | referee pass, repair of 13.6 | OK for s = 6 (G1); last sentence of 14 false as stated for s >= 7 (annotated). |
| 476 (R653) | C1478 implies C1458 | OK (convexity on [0, 3]; supermartingale; needs a([N]) <= N for the deviation of Bin(N, q), true; conditional on the conjecture C1478). |
| 470, 471, 473, 474 | R647, R648, R650, R651 | 470, 471: OK. 473 (v) and 474 step 5 are superseded (F337, F338) by the document; R651's claim for every s inherits the gap. |

### Tests

Command: python3 audits/scripts/audit_sgen_multipartite.py (40 s). Output:

    G1 independent cases 186, dependent cases 214, mismatches 0
    G2 cases 2000, nonzero 562, mismatches 0
    G3 cases 3000, violations of stack >= span/d: 0, cases with stack < span: 2000
    G3 example L1 = E_11, L2 = E_21: span 2, stack rank 1
    G4 cases 120, mu nonzero in 115, mismatches 0
    G6 m = 2: P(#nonzero <= m/4) = 0.2458 (Binomial(m,1/2): 0.2500), mean fraction nonzero 0.502
    G6 m = 3: P(#nonzero <= m/4) = 0.1217 (Binomial(m,1/2): 0.1250), mean fraction nonzero 0.493
    G6 m = 4: P(#nonzero <= m/4) = 0.3146 (Binomial(m,1/2): 0.3125), mean fraction nonzero 0.500
    G6 m = 5: P(#nonzero <= m/4) = 0.1954 (Binomial(m,1/2): 0.1875), mean fraction nonzero 0.498
    G6 m = 6: P(#nonzero <= m/4) = 0.1138 (Binomial(m,1/2): 0.1094), mean fraction nonzero 0.502
    G6 m = 7: P(#nonzero <= m/4) = 0.0675 (Binomial(m,1/2): 0.0625), mean fraction nonzero 0.495

G6 is a Monte Carlo of the s = 6 column small ball (one coordinate i): the count of nonzero rows behaves like
Binomial(m, 1/2), consistent with the claimed 2^(-c m) lower tail; it is evidence, not proof, and m <= 7.
Author scripts rerun (experiments/s41): r1609_mp6.py, r1612_colball.py, r1616_depend.py, r1618_jblocks.py reproduce
the quoted numbers. Note: r1612_colball.py (2) uses one configuration and 60 samples per m (its value 0.3 at m = 5
is noise around the binomial value 0.19).

### What a later pass should look at

1. Whether the research session supplies the NESTED MULTILINEAR SMALL BALL lemma; audit it for s = 7 first, with an
   exact check at s = 7 (d0 = 19, 16 x 16 determinants) of which rows each block J_(v5 v6) depends on.
2. R574 in general degree: common root of every s; a human expert is most needed there.
3. An alternative proof of the column small ball for s = 6 through P(all mu_p1 = 0, p1 in I) = E_lambda 2^(-rank Q_lambda)
   (Fourier over lambda in F2^I, Q_lambda the bilinear form sum of lambda_p1 Q_p1) would be an independent check.


## Audit pass 2: run 132, 2026-12-09 (Sections 15 to 17: s = 7 and the NESTED ROW PROCESS)

Audited file: proofs/SGEN_MULTIPARTITE_CLAUDE.md, last research commit f21235f (round 1626), blob 04086089.
Scope: Sections 15, 16, 17 read line by line against Sections 10, 12, 13.1, 14 and the run 131 revision (R1 to R4);
MILESTONE_B_FILTERS_CLAUDE.md Sections 489 to 491 (records of the same results) read. Not re-read: Sections 0 to 9, 11.
Author scripts r1625_s7nest.py, r1626_nested.py were NOT rerun (independent script written instead).

### Findings

| Item | Claim | Finding |
|---|---|---|
| 15 | acceptance of run 131, F345 | OK |
| 16.1 (a) | J_(v5 v6) linear in the block eta(v5, P7), sum of N_(v5; v6 v7) | OK (each determinant uses the row eta(v5 v7) once); T4 |
| 16.1 (b) | locality of N | OK (it is the single determinant of tau = (v5, v6, v7)) |
| 16.1 (c) / 17.1 | nonvanishing in a set of rows iff the other rows and chi are independent on C | OK. Rederived: generalized Laplace along the free rows; the maximal minors of generic rows are linearly independent multilinear polynomials, and multilinear polynomials over F2 are functions. T1 |
| 16.2 | nested typicality | OK in substance, argument not written: MINOR, see R8 (finitely many subspaces; Markov step for alpha7(p1, .) against beta(p2, .)) |
| 16.3 | E_N by a row process over v6 | OK: N^(v5) does not depend on eta(v5, .) (argument only), rows private through eta(v6, P7), blocks uniform on a subspace nonzero iff admissible. MINOR: 'every set of >= m/2 rows' needs good fraction > 1/2 (R6) |
| 16.4 | Lemma B in eta(v5, P7), then row process over v5 | OK: two-stage row (eta(v5, P7) fixes the subspace, eta(v5, P6) is uniform on it), bad rows independent with probability 2^(-c m), then Lemma A conditionally; union over alpha7(p1, .) included |
| 16.5 | Section 10 (i) to (iv) for s = 7; every p | OK at p = 1/2; for p < 1/2 'verbatim' hides the column mask of eta(v5, P7): MINOR, repaired in R7 |
| 17.2 | statement NRP(d) | MINOR: not general enough for its own induction (no frozen ancestors, F_a undefined for a > 1); general form in R5 |
| 17.3 | induction | OK with R5: checked the free / fixed split at every depth (2j + 1 free rows at depth j; frozen rows eta(v_a v_b), b >= a + 3, are fixed families at v_b with 2^(O(m)) values per ancestor), the privacy of each row family used in a row process, and each union (m^(j-1) chains times 2^(O(m)) values against exp(-c m^2)) |
| 17.4 | NRP(s - 4) is E_J of Section 10 (i) | OK (free rows alpha5, alpha6, beta5; argument alpha6(p1 v6)) |

No GAP and no ERROR. Four MINOR, all repaired in the proof file (Auditor revision of run 132, R5 to R8).
What was NOT verified: any numerical value of the constants; the Monte Carlo behaviour of the column small ball
for s >= 7 (too expensive at useful m); R574 in degree C(s,2).

### Tests

    $ python3 audits/scripts/audit_sgen_s7_nested.py     (1.1 s)
    T1 general nonvanishing: cases 200 disagreements 0
    T2 stacked rank >= span/d: cases 2000 violations 0 (stacked < span in 232 cases)
    T3 s = 7 m = 2 : K_(p1,v5) != 0 (12 sample points) in 120 of 120
    T3 s = 7 m = 3 : K_(p1,v5) != 0 (12 sample points) in 120 of 120
    T3 s = 8 m = 2 : K_(p1,v5) != 0 (12 sample points) in 60 of 60
    T4 linearity of M_(v5 v6) in the block eta(v5, P7) at sample points: mismatches 0 ; instances with nonzero map: 25 of 25

### Verdict

Sections 16 and 17: second AI audit: no gap found (constants and statement as in R5 to R8). With run 131 this
closes the open gap R4 at the level of an AI audit: the general-s theorem of this document now rests on the
dependencies R574 (general degree), R622, R640, R646.

### What a later pass should look at

1. R574 (SPARSE-VDC) in general degree: the document of round 1627 (R668) is the next thing to audit; every s depends on it.
2. A full write-out of GENERAL NRP (R5) with explicit constants by the author, then re-audit of that text.
3. Section 12 at p < 1/2 once more, end to end, with R6 and R7 (the thresholds 'm/2' appear in several places).


## Audit pass 3: run 133, 2026-12-09

Audited: Section 18 (R671, round 1630: GENERAL NRP with explicit constants; the author's answer to item 2 of the
run 132 list) at commit f1524b3, blob 5b3d6b255a before the auditor revision; with MILESTONE_B Section 495.

### Findings

| Step | Claim | Finding |
|---|---|---|
| 18.2 | split of pair rows at depth j; f_j = 2 j + 1; D_j = d0^(f_j) | OK (f_j = 2 j + 1 for every j <= d - 1; restriction 'j <= d - 2' unnecessary) |
| 18.3 | GNRP(j), failure exp(-x_j m^2/4) | statement OK; MINOR: the failure constant is not what 18.4 derives (factor g missing; 1/4 unreachable). Correct: exp(-x_j g m^2/16), m large (R9) |
| 18.4 | base; x_(d-1) = min(q a_s/6, g/8) | OK for the rank constant (3 x <= q a_s/2; x <= g/8 gives g m/4 - x m >= g m/8). MINOR: 'charged to v_(d-1)' needs the count of failing rows (R10) |
| 18.5 | step; H(3 c') <= x/(2 D), 3 c' <= g/2; x_j = min(q c'_j/2, g/8) | OK. R1 is applied with target dimension D_(j+1) (the true target, forms in the other free rows, has dimension d0^(f_(j+1) - 1): conservative). Lemma B: P(image vanishes on Z) = 2^(-stacked rank). Union binom(m, 3 c' m) <= 2^(H(3c') m) needs 3 c' <= 1/2: holds |
| 18.6 | closed bound for the constant | arithmetic OK (script). MINOR: it bounds x_1, not the Theorem's c_s; 'quasi-polynomially small in s' is wrong wording (it is exp(-Theta(s^2 log s))) (R11) |

No GAP, no ERROR. Three MINOR, repaired in the proof file (Auditor revision of run 133, R9 to R11).
Not verified: the values of a_s and g (never computed in the file); the Theorem's final constant.

### Tests

    $ python3 audits/scripts/audit_sgen_gnrp_constants.py     (1 s)
    C1  s, q, log2(1/x_1) from the recursion, bound of 18.6, ratio
        6 1 4.0 39.48 0.101
        7 1 33.86 116.88 0.29
        8 1 79.32 245.22 0.323
        10 1 220.41 679.5 0.324
        14 1 724.06 2376.27 0.305
        14 0.01 784.11 2495.86 0.314
    C1  maximum ratio 0.348 (bound holds iff <= 1)
    C2  natural-log exponents per m^2: Lemma A gives x*g*ln2/8 = 0.0433 x at g = 1/2; 18.3 claims x/4 = 0.25 x
    C3  True
(excerpt; s = 6..14, q in {1, 1/2, 1/10, 1/100})

### Verdict

Section 18: second AI audit: no gap found (constants as in R9 to R11).

### What a later pass should look at

1. Section 12 at p < 1/2 end to end with R6, R7 and D2 of DET_FORM_CLAUDE.md (still not done as one pass).
2. Values of a_s and g as functions of s and q, if an explicit c_s is ever claimed for the Theorem.
