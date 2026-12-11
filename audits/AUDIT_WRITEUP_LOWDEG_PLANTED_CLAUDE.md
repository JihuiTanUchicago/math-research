# Audit of proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md (second AI audit)

## Audit pass 2026-12-08 (run 125): Sections 1 to 6

Audited commit of the proof file: efdde45 (Round 1573). Scope: Sections 1 to 6 (setting, biased van der Corput
identity, degree 2, degree 3, 'What is not proved', dependency summary), read line by line. For 3.5 the source
(milestone file Sections 324 and 364 with the auditor notes of runs 111 and 116) was reread. Sections 7 to 12 not
audited in this pass. Corollary 4.7 had been checked in run 119; it was rechecked.

Findings by statement.
- Section 1 constants: OK (recomputed). Lemma 2.1 and the general product form: OK.
- 3.1 GOOD-EDGE: OK. Case 1 (a kernel vector with x_u = 1 makes row and column u dependent on the others); Case 2
  (A on V' invertible, inverse alternating, Jacobi for the complementary 2 x 2 minor). Exhaustive on all 33861
  labelled graphs of rank >= 2 with <= 6 vertices (A2).
- 3.2 MIXED-PIVOT, 3.3: OK (off D the bound uses only S' and C = A on V - u - v; binomial tail recursion). Exact
  stochastic dominance on all graphs with <= 5 vertices (A3).
- 3.4 COUPLING, (Q-BIAS): OK (A4).
- 3.5 QUAD-THM: GAP in the displayed threshold, repaired by restating. The run 116 correction (term log2(1/eps),
  o(1) of R501, r_0 form of R506) is not applied in the write-up. Displayed exponent at delta = 0.3, eps = 0.1 is
  127.4, not 126; corrected condition gives 102.9. The qualitative theorem stands.
- 4.1 VDC2: MINOR, interval [pi_0, 1 - pi_0] should be [p_*, 1 - p_*] (the application has pi_i = p_*); the
  inequality needs no hypothesis (A5a). 4.2 SUBSPACE: OK. 4.3 CUBIC-BIAS: OK (A5b).
- 4.4 PLANT-BIAS and the sigma_h form: OK (loss C(k,2) columns; conditioning factor (1 - s)^(-C(k,2))).
- 4.5 DECOMP: OK (identity checked; 4^R terms of weight 2^(-R)).
- 4.6 MULTI-STAR: OK (the 'first index' is only a way to choose a centre with h = 1; independence of the star
  coordinates from the centre coordinates is what is used). 4.7: OK (A1, A6).
- 4.8: OK; '(and each P1_K)' not needed; 'm, t >> k^2 + R' quantified (about 250 R).
- Section 5, row 1: OPEN GAP as stated. 'C1415 implies the cubic case of C1373' needs quantitative bounds on R(t)
  that C1415 does not contain (R(t) <= 0.051 (2 - 4 delta) log2 n at t ~ n^(2 delta) when P1 = 0; R(t) <= t/250
  otherwise). Heuristic example (unchecked) suggesting that R(t) must be of order t: sum_(i<t) x_i Q_i(y).
- Section 6: consistent with the text.

Tests: python3 audits/scripts/audit_writeup_lowdeg_s1_s6.py (1 s). Output:
```
A1 s = 0.234039, p_* = 0.0239120, pi_0 = 0.0466804, c_3 = 0.994472, 1-2p^2 = 0.963369, lambda = 0.03732
   4.7: bound <= 0.1 from n - k = 1661 on (value 0.09994; at 1660: 0.10022); rate -ln(c_3)/4 = 0.001386
   4.7: bound <= 0.01 from n - k = 3323 on (value 0.00999; at 3322: 0.01002); rate -ln(c_3)/4 = 0.001386
   3.5: displayed formula at delta = 0.3, eps = 0.1: exponent 127.4 (text: about 126); run 116 condition 2^(r0-2) k^4/n^2 <= eps with r0 = 81: exponent 102.9
        eps = 1e-06: displayed 513.2, needed 510.9
        eps = 1e-09: displayed 744.7, needed 754.7
A2 GOOD-EDGE: holds for all 33861 labelled graphs of rank >= 2 on 2..6 vertices
A3 MIXED-PIVOT: rank(A_S)/2 >=_st Bin(r, q^2) for all 1094 graphs on 2..5 vertices, q in {0.1, 0.2707, 0.5, 0.8, 0.95} (min slack -2.2e-16)
A4 Q-BIAS: |bias_p| <= (1 - 2p^2)^(rank/2) on 60 random quadratics with linear parts (max ratio 1.000)
A5a VDC2: |E_nu(-1)^Q|^2 <= P_h((M h)_R = 0) on 40 instances with arbitrary pi_i off R, including p_* (max ratio 0.993)
A5b CUBIC-BIAS: bias^2 <= E_h (1 - pi_0)^(sigma_h/2) on 25 random cubics, N = 8, p = e^-2 and 0.3 (max ratio 0.742)
A6 DECOMP identity OK; triangle parity n = 6: sigma_h >= #{h(a_l) = 1} whenever h(centre) = 1 (failures: 0 of 2^15); bias^2 = 0.83881 <= E_h (1-pi_0)^(sigma_h/2) = 0.94942 <= (1-s)^1 + c_3^3 = 1.74947
```

Verdict: Sections 2, 3.1 to 3.4, 4.1 to 4.8: second AI audit: no gap found (one hypothesis corrected in 4.1).
3.5: second AI audit: gap repaired (threshold restated). Section 5 row 1: second AI audit: OPEN GAP as stated.
A later pass should look at: Section 7 against the audited 396, 397; Sections 8 to 12 against the auditor notes of
runs 120 to 125 (are the corrections applied, as the header claims: C1444, R607 q/2, R611 qm/4, planted half of
C1440 / C1441); test the heuristic example for C1415 at small t.

## Pass 2 (Sections 7 to 9), 2026-12-11 (second AI audit, run 160; part of checklist row 26c-43)

- Audited blob: 84ca8d1ea1 (before the auditor notes of this run); HEAD 0a9a670. Scope: Sections 7, 8, 9
  (lines 149 to 219), read completely; each statement compared with its source Section (395 to 398, 400 to
  408 of MILESTONE_B_FILTERS_CLAUDE.md) and with the auditor notes of runs 119 to 121 there. Sections 10 to
  12 NOT audited. Proofs of the sources were not redone, except the short ones listed below.
- Findings by subsection:

| Part | Check | Finding |
|---|---|---|
| 7.1 COUPLING-D | x = y AND z has bias p; planted form with E(K) set to 1. Exact check (C3). | OK |
| 7.2 SPARSE-VDC | Null form as the source. Planted form: directions must be uniform subsets of S', not S. DET-ENTRY: permanent = determinant over F2. | MINOR (annotated) |
| 7.3 TRI-GROUP | phi(3), phi(4), phi(5) recomputed by enumeration (C1): 0.991324, 0.967395, 0.923893; 59 and 117 groups, thresholds 295 and 585. | OK |
| 7.4 RANDOM-RANK, TRI-QUAD | Hypotheses p <= 1/2, t <= r missing. Constants 0.000499 and 2.7743e-5 (C2). Crossover 'from 560': with gamma = 0.01 first better at 534, worse at 47 later values up to 620; with gamma optimized per n - k better for every n - k >= 534. The run 120 note had not been applied. | MINOR (annotated) |
| 7.5 | Row on s-clique parities: corrected form of C1420 (run 120) not reflected. | MINOR (reading note) |
| 8.1 | CONDITION, PARTIAL-VDC, LEADING-VARIABLE immediate. RANDOM-RANK-MASKED: a row supported on K_a lies in a subspace W with probability <= (1 - p)^(|K_a| - dim W); exact check (C5). BIASED-SZ exhaustive in 3 bits, equality attained (C4). ROW-ESCAPE compared with the source only. | OK |
| 8.2 | Table against Sections 400 to 404 and their notes: 3718 true (holds from 3688), c_s = (ln 2/6)(p/2)^(s-2), 2.693, 1.25e7. | OK |
| 8.3 | LOCAL: coupling, P(E(K) meets W) <= |W| C(k,2)/N. AVG-DELETION: E 4^(Bin(m,q)) = (1 + 3q)^m and Cauchy-Schwarz. MM-WITNESS: 'random cubics have none' imprecise. | MINOR (annotated) |
| 9.1 SPLIT-PIVOT | As source 408.1; q' = 0.1565, 0.98775, p/2 (C6). | OK |
| 9.2, 9.3 | GAP as printed (the 'so a large Psi forces' clause and the arrow to C1429): the gap of run 121 in 408.2 / 408.3 was never carried into the write-up. Repaired by the Markov argument and the replacement of C1429 by C1430 (rederived: psi <= P(rank <= r) + (1 - q'^2/2)^(r/2), r = ceil(2 ln(4/eta)/ln(1/(1 - q'^2/2))), 2/ln(1/0.987751) = 162.3). | GAP, repaired (conditional on C1430) |

- Tests: `python3 audits/scripts/audit_writeup_lowdeg_s7_s9.py` (1 s):
```
C1 phi(3) = 0.991324 phi(4) = 0.967395 phi(5) = 0.923893
   adv <= 0.1 needs 59 groups, n - k >= 295
   adv <= 0.01 needs 117 groups, n - k >= 585
C2 (3 p^2/16) ln(1/(1-p)) = 0.000499 ; divided by 18: 2.7743e-05
   TRI-QUAD vs TRI-GROUP, gamma = 0.01 : first better at n - k = 534 ; still worse at 47 later values, the last one 620 ; at 560: -4.743 vs -4.433
   TRI-QUAD vs TRI-GROUP, best gamma on a grid : first better at n - k = 534 ; still worse at 0 later values, the last one None ; at 560: -5.513 vs -4.433
C3 COUPLING-D (null and planted form), 20 random polynomials on 6 coordinates: largest |lhs - rhs| = 3.33e-16
C4 BIASED-SZ, all 255 nonzero polynomials in 3 bits, 4 bias vectors in [p, 1-p]: least P(F = 1)/p^D = 1.0000 (must be >= 1)
C5 RANDOM-RANK-MASKED, 12 random masks, all t: largest (left side)/(right side) = 0.241 (must be <= 1)
C6 SPLIT-PIVOT at q1 = q2 = p: q' = 0.1565, 1 - q'^2/2 = 0.98775, direction density p/2 = 0.0677
```
- Verdict: Sections 7, 8, 9.1: second AI audit: no gap found (restatements of audited sources; four MINOR).
  Sections 9.2 (second clause), 9.3: second AI audit: gap repaired (chain now ends in C1430; still
  conditional on that open conjecture).
- Repair made: six annotations and one "Auditor revision" section at the end of the proof file.
- For a later pass: Sections 10 to 12 (sources 409 to 438); whether Section 10.4 and later sections (13
  onward) still quote the chain through C1429; whether the registry row R586 states the reduction with
  C1429.

## Pass 3 (Sections 10 to 12), 2026-12-11 (second AI audit, run 162; checklist row 26c-43)

- Audited blob: c0dbbdf975 (before the auditor notes of this run); HEAD 12764f4. Scope: Sections 10, 11, 12
  (lines 230 to 287), read completely; each statement compared with its source (Sections 410 to 438 of
  MILESTONE_B_FILTERS_CLAUDE.md, lines 14971 to 16037, read completely with the auditor notes of runs 121 to
  125). Proofs of the sources were not redone except the checks E1 to E8. Sections 13 to 35 NOT audited.
- Findings by subsection:

| Part | Check | Finding |
|---|---|---|
| 10.1 | Identity Lambda_rho = E lambda^|w|, BIAS-COMPARE formula, INVERSE-COMPARE, C1429-FULL against 410, 418. Exact test E2. L undefined in the file; BIAS-COMPARE superseded by the trivial left inequality. | OK, MINOR (annotated) |
| 10.2 DIRECT-NULL | Markov after COUPLING-D; null only. | OK |
| 10.3 | PIVOT-SUM 'w.h.p.' needs r >= C R/q^2. PIVOT-BIAS displayed without the author's amendment 420.1 (2^(-s), c in V): proved only without pivot-pivot quadratic terms; unamended inequality not refuted (4000 random exact cases at q = 1, scratch script, not kept). 'Rank-weight cubics settled' only in the repaired form of run 122 (E5). PIVOT-KL-TRI / RAINBOW vacuous for dense cubics; RAINBOW-BOX is the usable form. | MINOR (annotated) |
| 10.4 | (a) C1436 false as stated (run 122), C1436' to be read. (b) 'equivalent forms' unproved. (c) 'Each form, with LOW-R3, PIVOT-BIAS (planted) and LOCAL, gives the cubic case of C1373': the forms are null statements; planted half follows only for r3(P) > R + 2 C(k,2) (E7), LOW-R3 only for r3 = O(log n); middle regime uncovered (author's own Remark in 395.4). | GAP, OPEN as stated (new) |
| 11 preamble | N = n^(1+o(1)) should be C(n,2). | MINOR (annotated) |
| 11.1 | R599, R601, R602, R600 against 421 to 424 and their notes. | OK |
| 11.2 | R600, R603 (arithmetic E8), R604 against 422, 425, 426. | OK |
| 11.3 | F300 with the repair of run 123; F301 read. | OK (reading note) |
| 11.4 | 'C1441 implies the cubic case of C1373': planted half missing (runs 123, 124; not carried). | GAP, OPEN as stated (known in the source) |
| 11.5 | CYCLE-FLAT reduction, R606 statement. | OK |
| 12.1 | Formula of F against 427.2. | OK |
| 12.2 | Both halves; registry row R607 still has the uncorrected constants. | OK |
| 12.3 | Block formula; conditioning and the hypothesis ad in S made explicit (E6); per-row statement true unconditionally. | MINOR (annotated) |
| 12.4 | EXP-MOMENT: 'live' = 'ad in S' (E4 exact); quantifiers of C1449, C1451; 0.7902. | MINOR (annotated) |
| 12.5 | Trace cubic r = (qN/3)^(1/2) (E8); code cubic rate restriction. | MINOR (annotated) |
| 12.6 | Planted transfer; unequal part sizes; k <= m/2. | OK |

- Tests: `python3 audits/scripts/audit_writeup_lowdeg_s10_s12.py` (under 1 s):
```
E1 q' = 0.1565, 1 - q'^2/2 = 0.98775, kappa1 = 0.00889 (text 0.00889)
   lambda2 = 0.97854, t = ln 2/ln(1/lambda2) = 31.95; q^3/4 = 0.00496; log2(2(1-p)) = 0.7902
E2 identity rank form = weight form: OK on 120 cases; max(Lambda_1/2 - Lambda_rho) = 0.00e+00, max(Lambda_rho - Lambda_1/2^kappa) = 0.00e+00 (both must be <= 0)
E3 WEIGHT-AVERAGE on all 67 subspaces of F2^4: largest ratio 1.000000 (must be <= 1)
E4 EXP-MOMENT with the indicator over all ad in S: equality in 12 of 12 instances (m = 2, all u, all x, y)
E6 blocks (a, d) with ad outside S: nonzero entries found: 0 (must be 0)
E5 hub example m =   10: E lambda^|A2| = 0.9646 >= q = 0.2707, while exp(-gamma q^2 E|A2|/4) = 9.645e-01
E5 hub example m =  100: E lambda^|A2| = 0.7144 >= q = 0.2707, while exp(-gamma q^2 E|A2|/4) = 6.966e-01
E5 hub example m = 1000: E lambda^|A2| = 0.2757 >= q = 0.2707, while exp(-gamma q^2 E|A2|/4) = 2.690e-02
E7 P = (x_w + 1) dP/dx_w + P_(w=1): 200 of 200 random polynomials of degree <= 3
E8 CODEGREE-INDUCED: rho m - rho^2 X2 - rho^3 X3 >= (5/18) sqrt(m/D2) - 1/3 at the extreme X2, X3: OK
   TRACE-CUBIC: r = 40, L = r ceil(r/q) = 5920, N = 17760, (qN/3)^(1/2) = 40.0; last term 3 (2^r - 1)(1-q)^(L/r) = 1.70e-08 vs 3 (2/e)^r = 1.40e-05
   CODE-CUBIC: rate bound c log2(1/(1-q))/4 at c = 0.1: 0.01138 (null term needs /2: 0.02277); bound is void above c log2(1/(1-q)) = 0.04554
```
- Verdict: 10.1, 10.2, 11.1 to 11.3, 11.5, 12.1 to 12.6: second AI audit: no gap found (restatements of
  audited sources; MINOR annotations). 10.4 (last-but-one sentence) and 11.4 ('implies the cubic case of
  C1373'): second AI audit: OPEN GAP as stated; both are statements of the form 'conjecture implies C1373
  (cubic case)', no proved result depends on them.
- Repair made: sixteen annotations and one "Auditor revision" section at the end of the proof file; no
  repair of the two implications is possible without a new statement (the planted half on the middle regime).
- For a later pass: Sections 13 to 35 of the write-up (not audited as a file; their sources are audited in
  rows 26c-42-*); whether later sections repeat 'inheritance core gives the cubic case'; prove or refute the
  unamended PIVOT-BIAS inequality with pivot-pivot quadratic terms; registry rows R597, R607.
