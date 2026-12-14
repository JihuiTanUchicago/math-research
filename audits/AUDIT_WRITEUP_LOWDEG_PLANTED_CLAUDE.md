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


## Pass 4 (Sections 34 and 35), 2026-12-13 (second AI audit, run 210, second unit; checklist row 26c-43c-r210)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md 2719f7484e (HEAD f6a522a), lines 798 to 887.
- Scope: Sections 34 (theorem 34.1 = R831, outline, data, open problems) and 35 (35.1 = R835, 35.2 = R836, 35.3 to
  35.6) read completely; compared with registry rows R806, R842, R843, R844, milestone Sections 666 to 672 and the
  verdicts of runs 153, 154, 155 in audits/STATUS.md. Milestone Sections 653 to 665 NOT reread. Sections 13 to 33 of
  the write-up NOT covered (row 26c-43c stays open for them).
- Findings by item:
  - 34.1 (i) to (iv), 34.2: OK as restatement. MINOR: step 1 'R_2 meets span(C) only in C' must include 0 (annotated).
    Step 2 covers a 3-cycle meeting a longer cycle through step 1 applied at the shared node of the longer cycle; OK.
    Step 5: U2, U3 of run 153 not carried (recorded in the revision; conclusion unchanged).
  - 34.3: data rows not rerun, except that the new test below covers rows 1 to 3 on other distributions.
  - 34.4: R833 quoted as data only, so the run 154 corrections are not needed here.
  - 35.1: OK. Checked by hand that the modification is legal: pred(x) = p has B(p, x) = p, so M_x p = p lies in im M_x
    and c = x + p is a nonzero element of im M_x. The three steps are those audited in run 154 (no gap found).
  - 35.2: OK given R773, R755 (not re-audited here or in run 154). The bound is attained in the data below.
  - 35.3 last sentence, 35.5 row 2: MINOR (scope): true for the R837 sample, false at d = 5 in general (F396; 115
    forms of audit pass 51). Annotated.
  - 35.4: X1 of run 155 carried by a note; 'except one form' is sample-specific (annotated).
  - Audit status tables: 'pending' is outdated; see the revision.
- Tests. Program audits/scripts/audit_writeup34_35_pass1_t2.c (gcc -O2; usage: prog d seed forms density [L]).
  Sanity: at d = 4 with density 50 percent (uniform forms) the rate of singular forms is 6647 of 2,000,000 = 0.332
  percent and of forms with two cycles 428, against the exhaustive values 55440 and 3360 of 2^24 (0.330 percent; 401
  expected). Output (first two blocks: runs made before the z_C check was added to the program, so their second line
  ends at the rule counts; third block: with the z_C check; the last run of the first block is the one that
  completed before a 2 minute limit):
```
d=4 seed 2, 2000000 forms, density 50%, planted L=0: mean |R_2| 2.46, max |R_2| 11 (bound 11, violations 0); forms with a cycle or singular N 6647 (two or more cycles: 428); cycles 7075, by length: 3:6478 4:597
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 21394 rule choices
d=5 seed 2, 2000000 forms, density 25%, planted L=0: mean |R_2| 1.97, max |R_2| 16 (bound 16, violations 0); forms with a cycle or singular N 673 (two or more cycles: 14); cycles 687, by length: 3:656 4:29 5:2
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 2080 rule choices
d=5 seed 2, 2000000 forms, density 10%, planted L=0: mean |R_2| 6.35, max |R_2| 16 (bound 16, violations 0); forms with a cycle or singular N 6355 (two or more cycles: 253); cycles 6608, by length: 3:6368 4:225 5:15
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 19826 rule choices
d=6 seed 2, 1000000 forms, density 12%, planted L=0: mean |R_2| 3.03, max |R_2| 22 (bound 22, violations 0); forms with a cycle or singular N 316 (two or more cycles: 5); cycles 321, by length: 3:311 4:10
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 968 rule choices
d=6 seed 2, 1000000 forms, density 5%, planted L=0: mean |R_2| 8.89, max |R_2| 22 (bound 22, violations 0); forms with a cycle or singular N 1177 (two or more cycles: 30); cycles 1207, by length: 3:1182 4:25
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 3616 rule choices
d=5 seed 2, 300000 forms, density 20%, planted L=3: mean |R_2| 6.08, max |R_2| 12 (bound 16, violations 0); forms with a cycle or singular N 300000 (two or more cycles: 1870); cycles 301870, by length: 3:301870
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 903740 rule choices
d=5 seed 2, 300000 forms, density 20%, planted L=4: mean |R_2| 6.06, max |R_2| 7 (bound 16, violations 0); forms with a cycle or singular N 300000 (two or more cycles: 0); cycles 300000, by length: 4:300000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 1200000 rule choices
d=5 seed 2, 300000 forms, density 20%, planted L=5: mean |R_2| 6.00, max |R_2| 6 (bound 16, violations 0); forms with a cycle or singular N 300000 (two or more cycles: 0); cycles 300000, by length: 5:300000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 1500000 rule choices
d=6 seed 2, 300000 forms, density 15%, planted L=3: mean |R_2| 4.97, max |R_2| 16 (bound 22, violations 0); forms with a cycle or singular N 300000 (two or more cycles: 58); cycles 300058, by length: 3:300058
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 900116 rule choices
d=6 seed 2, 300000 forms, density 15%, planted L=4: mean |R_2| 5.59, max |R_2| 10 (bound 22, violations 0); forms with a cycle or singular N 300000 (two or more cycles: 0); cycles 300000, by length: 4:300000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 1200000 rule choices

d=6 seed 2, 100000 forms, density 15%, planted L=5: mean |R_2| 6.65, max |R_2| 8 (bound 22, violations 0); forms with a cycle or singular N 100000 (two or more cycles: 0); cycles 100000, by length: 5:100000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 500000 rule choices
d=6 seed 2, 100000 forms, density 15%, planted L=6: mean |R_2| 7.00, max |R_2| 7 (bound 22, violations 0); forms with a cycle or singular N 100000 (two or more cycles: 0); cycles 100000, by length: 6:100000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 600000 rule choices
d=6 seed 2, 100000 forms, density 40%, planted L=3: mean |R_2| 4.55, max |R_2| 13 (bound 22, violations 0); forms with a cycle or singular N 100000 (two or more cycles: 1); cycles 100001, by length: 3:100001
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 300002 rule choices
d=6 seed 2, 100000 forms, density 40%, planted L=4: mean |R_2| 5.43, max |R_2| 10 (bound 22, violations 0); forms with a cycle or singular N 100000 (two or more cycles: 0); cycles 100000, by length: 4:100000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 400000 rule choices
d=5 seed 3, 400000 forms, density 10%, planted L=0: mean |R_2| 6.34, max |R_2| 16 (bound 16, violations 0); forms with a cycle or singular N 1285 (two or more cycles: 55); cycles 1340, by length: 3:1289 4:49 5:2
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 4018 rule choices; z_C = 1_C + eps 1_0 not in the right kernel 0 of 51 cycles of length >= 4
d=5 seed 3, 100000 forms, density 20%, planted L=4: mean |R_2| 6.06, max |R_2| 7 (bound 16, violations 0); forms with a cycle or singular N 100000 (two or more cycles: 0); cycles 100000, by length: 4:100000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 400000 rule choices; z_C = 1_C + eps 1_0 not in the right kernel 0 of 100000 cycles of length >= 4
d=5 seed 3, 100000 forms, density 20%, planted L=5: mean |R_2| 6.00, max |R_2| 6 (bound 16, violations 0); forms with a cycle or singular N 100000 (two or more cycles: 0); cycles 100000, by length: 5:100000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 500000 rule choices; z_C = 1_C + eps 1_0 not in the right kernel 0 of 100000 cycles of length >= 4
d=6 seed 3, 60000 forms, density 15%, planted L=4: mean |R_2| 5.60, max |R_2| 10 (bound 22, violations 0); forms with a cycle or singular N 60000 (two or more cycles: 0); cycles 60000, by length: 4:60000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 240000 rule choices; z_C = 1_C + eps 1_0 not in the right kernel 0 of 60000 cycles of length >= 4
d=6 seed 3, 60000 forms, density 15%, planted L=5: mean |R_2| 6.66, max |R_2| 8 (bound 22, violations 0); forms with a cycle or singular N 60000 (two or more cycles: 0); cycles 60000, by length: 5:60000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 300000 rule choices; z_C = 1_C + eps 1_0 not in the right kernel 0 of 60000 cycles of length >= 4
d=6 seed 3, 60000 forms, density 15%, planted L=6: mean |R_2| 7.00, max |R_2| 7 (bound 22, violations 0); forms with a cycle or singular N 60000 (two or more cycles: 0); cycles 60000, by length: 6:60000
 violations: component not a simple cycle 0; dependent cycle 0; corank != number of cycles 0; pred(x) not in im M_x 0; predecessor rule not invertible 0 of 360000 rule choices; z_C = 1_C + eps 1_0 not in the right kernel 0 of 60000 cycles of length >= 4
```
- Verdict: Sections 34, 35: second AI audit: no gap found (restatements of audited sources; four annotations, two
  MINOR). No status changed. Not PROVEN.
- For a later pass: Sections 13 to 33; the pendant-tree basis on the planted L >= 4 family (needs the literal tree
  rule of 619.1 from the pass 49, 50 programs); a planted family with two cycles joined by pendants; d = 7 (128-bit
  rows).

## Pass 5 (Sections 32 and 33), 2026-12-13 (second AI audit, run 211; checklist row 26c-43c-r211)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md 4511ffb90a (HEAD 38645db), lines 720 to 797.
- Scope: Sections 32 (32.1 to 32.6) and 33 (33.1 to 33.7) read completely; compared with the registry rows R810,
  R811 (read completely) and with the verdicts of runs 150 to 153, 156, 209 as recorded in audits/STATUS.md.
  Milestone Sections 632 to 652 NOT reread (run 209 read them). Author programs not read. Sections 13 to 31 of the
  write-up NOT covered (row 26c-43c stays open for them).
- Angle: implement Theorem 33.3 from the text of 33.1, 33.2 alone, as a referee who has only the write-up would,
  and run it on families that earlier runs did not have (depth >= 2 on cycles of length >= 4; depth 4).
- Findings by item:
  - 32.1: OK as restatement. The restriction L >= 4 of 'R_2 meets span(C) only in C' is necessary: for L = 3 the
    span contains further points of R_2 in 845 of 859 3-cycles of the sample (not an error of the text; annotated,
    with the remark that 'only in C' includes 0, as in run 210). 'At most one arc from C into a node', 'no arc
    back', 'no arc from C into span(C) off C' (33.4 (1)): 0 exceptions on 1364 cycles (L = 3, 4, 5).
  - 32.2: OK. Rederived: on U = R_2 minus a feedback vertex set the diagonal of N is 1 and the arcs are acyclic, so
    N_U is unitriangular in a topological order and rank N >= abs(U). corank N = number of cycles in all 4712 forms
    of the sample.
  - 32.3: OK. Rederived the in-neighbour statement: an in-neighbour u != v of v has u = B(u, v) = M_v u in im M_v,
    which has at most 4 elements, among them 0 and v = M_v v; so the nonzero in-neighbours other than v are u and
    u + v. Closure of the span of two cycles: B(c, c') lies in im M_c. The inconsistency computations were
    reproduced in run 151 (not redone).
  - 32.4: OK; tested (below). The author's R810 counts 0 in R_2 with N[0, .] = 1; column 0 is then the unit vector
    of 0, so rank N = 1 + rank of the nonzero part and the corank is the same in both conventions.
  - 32.5: MINOR: hypotheses of R811 dropped (D >= 1, n >= 6, 3 <= k <= n; N = C(n,2)); annotated. Rederived by hand:
    step (2) (E[omega^(r abs(x)) chi_S(x)] = ((1 - omega^r)/2)^2 ((1 + omega^r)/2)^(N-2), abs((1 + omega^r)/2) =
    abs(cos(pi r/P)), cos t <= exp(-t^2/2)); step (3) arithmetic (n^3/2 + (n^4/8)(2k/n) = n^3 (k+2)/4; the
    inequality (k-3)/(n-3) <= 2k/n is 6k <= kn + 3n); step (4). R802 (i) not re-audited (run 156).
  - 33.1, 33.2: MINOR: 'point' = nonzero point of R_2 (annotated).
  - 33.3: OK as tested (below). MINOR: 'Z(k) = L(k) = T(k)' holds for k >= 2 only; at k = 1, Z(1) = P(C) and T1 = S
    differ whenever a coset has two pendants (annotated).
  - 33.4 (2): OK; the first version of the test assumed that the two pendants of a coset differ by the attachment of
    EITHER; false (half of the pendants failed), the step starts at the unselected pendant (annotated with an
    example). Recorded because the sentence of the write-up can be read both ways.
  - 33.4 (3), (7): OK as tested (row statements, check W).
  - 33.4 (4) to (6): not rederived (run 152: gap repaired in R820 (c), P1; R820 (a) true for S only: the write-up
    states the S version). Independence of all tree nodes: check I, 0 failures.
  - 33.5, 33.6: data rows not rerun. 33.7 item 4 is outdated (R806, R809 were re-read in runs 150, 151, 209).
  - Audit status tables: 'pending' is outdated; see the revision section of the write-up.
- Tests.
  (a) audits/scripts/audit_writeup33_pass1_tree.c (gcc -O2; usage: prog d mode L q_percent nforms seed; mode 0
  random, mode 1 planted L-cycle; -DNEG reverses the selection rule). Checks per directed cycle of length 3 to 8:
  A independence; B 1_C N = 1_P; P pendant products; Q cosets; F identity of 33.3 at every level; Z = L = T at
  levels >= 2; I independence of the tree; W row statements. Depth histogram: 0 = no selected pendant, k = last
  nonempty level. Output:
    == ./t33 4 0 0 100 2000000 1
    A indep C            checks 7169 failures 0
    B 1_C N = 1_P        checks 7169 failures 0
    P pendant products   checks 4942 failures 0
    Q cosets             checks 4942 failures 0
    F identity           checks 2471 failures 0
    Z = L = T            checks 2471 failures 0
    I indep tree         checks 7169 failures 0
    W rows of nodes      checks 2471 failures 0
    forms 2000000 (cycle cap reached in 0)
    L=3 cycles 6564; by depth (0 = no selected pendant): 0:4093 1:2471
    L=4 cycles 605; by depth (0 = no selected pendant): 0:605
    == ./t33 5 0 0 50 2000000 2
    A indep C            checks 2347 failures 0
    B 1_C N = 1_P        checks 2347 failures 0
    P pendant products   checks 744 failures 0
    Q cosets             checks 744 failures 0
    F identity           checks 376 failures 0
    Z = L = T            checks 376 failures 0
    I indep tree         checks 2347 failures 0
    W rows of nodes      checks 415 failures 0
    forms 2000000 (cycle cap reached in 0)
    L=3 cycles 2304; by depth (0 = no selected pendant): 0:1931 1:373
    L=4 cycles 43; by depth (0 = no selected pendant): 0:40 1:3
    == ./t33 6 0 0 12 3000000 17
    A indep C            checks 1577 failures 0
    B 1_C N = 1_P        checks 1577 failures 0
    P pendant products   checks 82 failures 0
    Q cosets             checks 82 failures 0
    F identity           checks 40 failures 0
    Z = L = T            checks 40 failures 0
    I indep tree         checks 1577 failures 0
    W rows of nodes      checks 41 failures 0
    forms 3000000 (cycle cap reached in 0)
    L=3 cycles 1574; by depth (0 = no selected pendant): 0:1534 1:40
    L=4 cycles 3; by depth (0 = no selected pendant): 0:3
    == ./t33 6 1 3 30 300000 21
    A indep C            checks 310763 failures 0
    B 1_C N = 1_P        checks 310763 failures 0
    P pendant products   checks 179248 failures 0
    Q cosets             checks 179248 failures 0
    F identity           checks 91902 failures 0
    Z = L = T            checks 91902 failures 0
    I indep tree         checks 310763 failures 0
    W rows of nodes      checks 118979 failures 0
    forms 300000 (cycle cap reached in 0)
    L=3 cycles 310763; by depth (0 = no selected pendant): 0:226270 1:77084 2:7409
    == ./t33 7 1 4 25 400000 11
    A indep C            checks 400989 failures 0
    B 1_C N = 1_P        checks 400989 failures 0
    P pendant products   checks 235634 failures 0
    Q cosets             checks 235634 failures 0
    F identity           checks 117248 failures 0
    Z = L = T            checks 117248 failures 0
    I indep tree         checks 400989 failures 0
    W rows of nodes      checks 147817 failures 0
    forms 400000 (cycle cap reached in 0)
    L=3 cycles 989; by depth (0 = no selected pendant): 0:989
    L=4 cycles 400000; by depth (0 = no selected pendant): 0:290693 1:101366 2:7941
    == ./t33 7 1 5 30 400000 12
    A indep C            checks 400000 failures 0
    B 1_C N = 1_P        checks 400000 failures 0
    P pendant products   checks 227196 failures 0
    Q cosets             checks 227196 failures 0
    F identity           checks 107250 failures 0
    Z = L = T            checks 107250 failures 0
    I indep tree         checks 400000 failures 0
    W rows of nodes      checks 125811 failures 0
    forms 400000 (cycle cap reached in 0)
    L=5 cycles 400000; by depth (0 = no selected pendant): 0:292750 1:107250
    == ./t33 8 1 3 22 100000 16
    A indep C            checks 101455 failures 0
    B 1_C N = 1_P        checks 101455 failures 0
    P pendant products   checks 37433 failures 0
    Q cosets             checks 37433 failures 0
    F identity           checks 24505 failures 0
    Z = L = T            checks 24505 failures 0
    I indep tree         checks 101455 failures 0
    W rows of nodes      checks 29012 failures 0
    forms 100000 (cycle cap reached in 0)
    L=3 cycles 101393; by depth (0 = no selected pendant): 0:81225 1:16486 2:3075 3:572 4:35
    L=4 cycles 61; by depth (0 = no selected pendant): 0:48 1:13
    L=5 cycles 1; by depth (0 = no selected pendant): 0:1
    == ./t33 8 1 4 25 150000 13
    A indep C            checks 150612 failures 0
    B 1_C N = 1_P        checks 150612 failures 0
    P pendant products   checks 69619 failures 0
    Q cosets             checks 69619 failures 0
    F identity           checks 40948 failures 0
    Z = L = T            checks 40948 failures 0
    I indep tree         checks 150612 failures 0
    W rows of nodes      checks 49485 failures 0
    forms 150000 (cycle cap reached in 0)
    L=3 cycles 576; by depth (0 = no selected pendant): 0:476 1:100
    L=4 cycles 150036; by depth (0 = no selected pendant): 0:114468 1:30758 2:4340 3:470
    == ./t33 8 1 5 25 150000 14
    A indep C            checks 150214 failures 0
    B 1_C N = 1_P        checks 150214 failures 0
    P pendant products   checks 83748 failures 0
    Q cosets             checks 83748 failures 0
    F identity           checks 42396 failures 0
    Z = L = T            checks 42396 failures 0
    I indep tree         checks 150214 failures 0
    W rows of nodes      checks 52042 failures 0
    forms 150000 (cycle cap reached in 0)
    L=3 cycles 214; by depth (0 = no selected pendant): 0:214
    L=5 cycles 150000; by depth (0 = no selected pendant): 0:110143 1:37318 2:2539
    == ./t33 8 1 6 30 100000 15
    A indep C            checks 100000 failures 0
    B 1_C N = 1_P        checks 100000 failures 0
    P pendant products   checks 49546 failures 0
    Q cosets             checks 49546 failures 0
    F identity           checks 23855 failures 0
    Z = L = T            checks 23855 failures 0
    I indep tree         checks 100000 failures 0
    W rows of nodes      checks 27426 failures 0
    forms 100000 (cycle cap reached in 0)
    L=6 cycles 100000; by depth (0 = no selected pendant): 0:76145 1:23855
    == ./t33 8 1 7 30 100000 18
    A indep C            checks 100000 failures 0
    B 1_C N = 1_P        checks 100000 failures 0
    P pendant products   checks 31204 failures 0
    Q cosets             checks 31204 failures 0
    F identity           checks 15602 failures 0
    Z = L = T            checks 15602 failures 0
    I indep tree         checks 100000 failures 0
    W rows of nodes      checks 15602 failures 0
    forms 100000 (cycle cap reached in 0)
    L=7 cycles 100000; by depth (0 = no selected pendant): 0:84398 1:15602
    == negative control: ./t33neg 8 1 4 25 20000 13 (FAIL lines omitted)
    A indep C            checks 20073 failures 0
    B 1_C N = 1_P        checks 20073 failures 0
    P pendant products   checks 9184 failures 0
    Q cosets             checks 9184 failures 2188
    F identity           checks 2929 failures 2929
    Z = L = T            checks 2929 failures 0
    I indep tree         checks 20073 failures 0
    W rows of nodes      checks 3498 failures 3498
    forms 20000 (cycle cap reached in 0)
    L=3 cycles 69; by depth (0 = no selected pendant): 0:55 1:14
    L=4 cycles 20004; by depth (0 = no selected pendant): 0:17089 1:2915
  Totals: 1,725,126 cycles, 0 failures; trees of depth 2: 10,484 (L = 3), 12,281 (L = 4), 2539 (L = 5); depth 3:
  572 (L = 3), 470 (L = 4); depth 4: 35 (L = 3). L = 6, 7: depth 1 only. L = 8: no pendant possible at d = 8, not
  tested. About 45 seconds in total.
  (b) audits/scripts/audit_writeup32_pass1_dsum.py (python3, seed 211, about 25 s). Pool: all 512 forms of
  dimension 3, planted and random forms of dimension 4, 5; 14,900 direct sums. Output:
    d = 3: 512 forms, 56 with corank > 0; corank histogram [(0, 456), (1, 56)]
    pool 4712 singular 1284
    {'forms': 4712, 'cycles': 1364, 'struct_fail': 845, 'corank_ne_cycles': 0, 'pairs': 14900, 'dsum_corank_fail': 0, 'dsum_cycle_fail': 0, 'sum_points': 160949}
    pairs by (d1, d2, corank1, corank2): [((3, 3, 0, 0), 9), ((3, 3, 1, 0), 10), ((3, 3, 1, 1), 422), ((3, 4, 0, 0), 39), ((3, 4, 1, 0), 73), ((3, 4, 1, 1), 329), ((3, 4, 1, 2), 34), ((3, 5, 1, 1), 117), ((4, 3, 0, 0), 66), ((4, 3, 1, 0), 188), ((4, 3, 1, 1), 342), ((4, 3, 2, 0), 15), ((4, 3, 2, 1), 25), ((4, 4, 0, 0), 386), ((4, 4, 1, 0), 1146), ((4, 4, 1, 1), 5284), ((4, 4, 1, 2), 484), ((4, 4, 2, 0), 104), ((4, 4, 2, 1), 475), ((4, 4, 2, 2), 43), ((4, 5, 1, 1), 1797), ((4, 5, 1, 2), 24), ((4, 5, 2, 1), 161), ((4, 5, 2, 2), 2), ((5, 3, 1, 0), 52), ((5, 3, 1, 1), 132), ((5, 3, 2, 0), 3), ((5, 3, 2, 1), 4), ((5, 4, 1, 0), 405), ((5, 4, 1, 1), 1811), ((5, 4, 1, 2), 163), ((5, 4, 2, 0), 4), ((5, 4, 2, 1), 26), ((5, 4, 2, 2), 2), ((5, 5, 1, 1), 704), ((5, 5, 1, 2), 13), ((5, 5, 2, 1), 5), ((5, 5, 2, 2), 1)]
    cycles of the pool by length: [(3, 859), (4, 412), (5, 93)]
    structural exceptions by (L, reason) [for L = 3 the first reason is NOT a claim of 32.1, which assumes L >= 4]: {(3, ('R_2 meets span(C) off C',)): 845}
- Verdict: Sections 32, 33: second AI audit: no gap found (three MINOR wording points, six annotations). The
  pendant-tree theorem now has a machine check at depth 2, 3 on 4-cycles and depth 2 on 5-cycles.
- A later pass should look at: Sections 13 to 31 (next: 31, 30, backwards); a d = 9 or 10 version of the tree test
  (L = 6, 7, 8 with depth >= 2; needs 512 or 1024 points, bitsets of 16 words); 33.4 (4) to (6) by a planted family
  of dependent configurations.

## Pass 6 (Section 31), 2026-12-13 (second AI audit, run 211, second unit; checklist row 26c-43c-r211b)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md b12f98ec76 (HEAD 0f71e5e), lines 692 to 719.
- Scope: Section 31 read completely; registry rows R798, R799, R801 read completely; verdicts of runs 149, 150, 156
  taken from audits/STATUS.md (rows 26c-42-r149b, r150, r156). Milestone Sections 622 to 631 NOT reread. Author
  programs not read. Data of R794, R800, R801 (iii) to (v), 31.6 ratios NOT rerun.
- Findings by item:
  - 31.1: OK. Table rederived from B(x, y) = x, B(y, z) = y, B(z, x) = z and symmetry; independence: z = x + y
    would give B(z, x) = x + x = 0, not z; images: im M_x contains x and z = B(x, z), rank <= 2.
  - 31.2: OK. With B(w, x) = a_x x + b_x z, B(w, y) = a_y y + b_y x, B(w, z) = a_z z + b_z y the determinant is
    a_x a_y a_z + b_x b_y b_z; three arcs give 1. Note: two arcs are not excluded by this (annotated; harmless).
    Arc back: w = B(w, c) lies in im M_c inside span(C).
  - 31.3: OK as tested (check X below). Case table of R797 (b) was rederived in run 149, not again.
  - 31.4: OK as tested (checks F, Z, W of Pass 5 and check Y below). The sentence '... N = 0 in all data' is
    sample-specific (annotated): deeper trees exist.
  - 31.5: OK; R801 d = 4 numbers were reproduced in run 150 (not again); R803 tested (below).
  - 31.6: formula rederived and tested (below); ratios not rerun.
  - 31.7 table: 'pending' outdated; see the revision section.
- Tests.
  (a) audits/scripts/audit_writeup33_pass1_tree.c with the added checks X (31.3) and Y (31.4, 33.4 (5)). Output
  (all ten checks; same usage as in Pass 5):
    == ./t33 4 0 0 100 2000000 1
    A indep C            checks 7169 failures 0
    B 1_C N = 1_P        checks 7169 failures 0
    P pendant products   checks 4942 failures 0
    Q cosets             checks 4942 failures 0
    F identity           checks 2471 failures 0
    Z = L = T            checks 2471 failures 0
    I indep tree         checks 7169 failures 0
    W rows of nodes      checks 2471 failures 0
    X 31.3 pendants      checks 4942 failures 0
    Y 31.4 level >= 2    checks 0 failures 0
    forms 2000000 (cycle cap reached in 0)
    L=3 cycles 6564; by depth (0 = no selected pendant): 0:4093 1:2471
    L=4 cycles 605; by depth (0 = no selected pendant): 0:605
    == ./t33 5 0 0 50 2000000 2
    A indep C            checks 2347 failures 0
    B 1_C N = 1_P        checks 2347 failures 0
    P pendant products   checks 744 failures 0
    Q cosets             checks 744 failures 0
    F identity           checks 376 failures 0
    Z = L = T            checks 376 failures 0
    I indep tree         checks 2347 failures 0
    W rows of nodes      checks 415 failures 0
    X 31.3 pendants      checks 744 failures 0
    Y 31.4 level >= 2    checks 0 failures 0
    forms 2000000 (cycle cap reached in 0)
    L=3 cycles 2304; by depth (0 = no selected pendant): 0:1931 1:373
    L=4 cycles 43; by depth (0 = no selected pendant): 0:40 1:3
    == ./t33 6 1 3 30 300000 21
    A indep C            checks 310763 failures 0
    B 1_C N = 1_P        checks 310763 failures 0
    P pendant products   checks 179248 failures 0
    Q cosets             checks 179248 failures 0
    F identity           checks 91902 failures 0
    Z = L = T            checks 91902 failures 0
    I indep tree         checks 310763 failures 0
    W rows of nodes      checks 118979 failures 0
    X 31.3 pendants      checks 179248 failures 0
    Y 31.4 level >= 2    checks 10237 failures 0
    forms 300000 (cycle cap reached in 0)
    L=3 cycles 310763; by depth (0 = no selected pendant): 0:226270 1:77084 2:7409
    == ./t33 7 1 3 25 300000 31
    A indep C            checks 306746 failures 0
    B 1_C N = 1_P        checks 306746 failures 0
    P pendant products   checks 138571 failures 0
    Q cosets             checks 138571 failures 0
    F identity           checks 81830 failures 0
    Z = L = T            checks 81830 failures 0
    I indep tree         checks 306746 failures 0
    W rows of nodes      checks 101509 failures 0
    X 31.3 pendants      checks 138571 failures 0
    Y 31.4 level >= 2    checks 15749 failures 0
    forms 300000 (cycle cap reached in 0)
    L=3 cycles 306618; by depth (0 = no selected pendant): 0:236617 1:59394 2:9385 3:1222
    L=4 cycles 128; by depth (0 = no selected pendant): 0:128
    == ./t33 8 1 3 22 200000 32
    A indep C            checks 203080 failures 0
    B 1_C N = 1_P        checks 203080 failures 0
    P pendant products   checks 75401 failures 0
    Q cosets             checks 75401 failures 0
    F identity           checks 49314 failures 0
    Z = L = T            checks 49314 failures 0
    I indep tree         checks 203080 failures 0
    W rows of nodes      checks 58657 failures 0
    X 31.3 pendants      checks 75401 failures 0
    Y 31.4 level >= 2    checks 11222 failures 0
    forms 200000 (cycle cap reached in 0)
    L=3 cycles 202967; by depth (0 = no selected pendant): 0:162555 1:32968 2:6127 3:1198 4:119
    L=4 cycles 111; by depth (0 = no selected pendant): 0:89 1:22
    L=5 cycles 2; by depth (0 = no selected pendant): 0:2
    == ./t33 8 1 4 25 150000 13
    A indep C            checks 150612 failures 0
    B 1_C N = 1_P        checks 150612 failures 0
    P pendant products   checks 69619 failures 0
    Q cosets             checks 69619 failures 0
    F identity           checks 40948 failures 0
    Z = L = T            checks 40948 failures 0
    I indep tree         checks 150612 failures 0
    W rows of nodes      checks 49485 failures 0
    X 31.3 pendants      checks 69619 failures 0
    Y 31.4 level >= 2    checks 6557 failures 0
    forms 150000 (cycle cap reached in 0)
    L=3 cycles 576; by depth (0 = no selected pendant): 0:476 1:100
    L=4 cycles 150036; by depth (0 = no selected pendant): 0:114468 1:30758 2:4340 3:470
    == ./t33 8 1 5 25 150000 14
    A indep C            checks 150214 failures 0
    B 1_C N = 1_P        checks 150214 failures 0
    P pendant products   checks 83748 failures 0
    Q cosets             checks 83748 failures 0
    F identity           checks 42396 failures 0
    Z = L = T            checks 42396 failures 0
    I indep tree         checks 150214 failures 0
    W rows of nodes      checks 52042 failures 0
    X 31.3 pendants      checks 83748 failures 0
    Y 31.4 level >= 2    checks 3236 failures 0
    forms 150000 (cycle cap reached in 0)
    L=3 cycles 214; by depth (0 = no selected pendant): 0:214
    L=5 cycles 150000; by depth (0 = no selected pendant): 0:110143 1:37318 2:2539
    == ./t33 7 1 4 25 400000 11
    A indep C            checks 400989 failures 0
    B 1_C N = 1_P        checks 400989 failures 0
    P pendant products   checks 235634 failures 0
    Q cosets             checks 235634 failures 0
    F identity           checks 117248 failures 0
    Z = L = T            checks 117248 failures 0
    I indep tree         checks 400989 failures 0
    W rows of nodes      checks 147817 failures 0
    X 31.3 pendants      checks 235634 failures 0
    Y 31.4 level >= 2    checks 10870 failures 0
    forms 400000 (cycle cap reached in 0)
    L=3 cycles 989; by depth (0 = no selected pendant): 0:989
    L=4 cycles 400000; by depth (0 = no selected pendant): 0:290693 1:101366 2:7941
  Totals of this block: 1531920 cycles, 787907 pendants (check X), 57871 nodes of level >= 2 (check Y), 0 failures.
  (b) audits/scripts/audit_writeup31_pass1.py:
    (a) R803: forms 2712 failures 0 ; (d, corank) histogram [((3, 0), 456), ((3, 1), 56), ((4, 0), 1485), ((4, 1), 380), ((4, 2), 35), ((5, 1), 291), ((5, 2), 9)]
    (b) R802 formula: comparisons 1040 mismatches 0
- Verdict: Section 31: second AI audit: no gap found (four annotations; one sample-specific sentence).
- A later pass should look at: Sections 13 to 30 (next: 30, 29, backwards).

## Pass 7 (Section 30), 2026-12-13 (second AI audit, run 211, third unit; checklist row 26c-43c-r211c)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md f44f069ad3 (HEAD 99438cb), lines 671 to 691.
- Scope: Section 30 read completely; verdicts of runs 148, 149, 156 taken from audits/STATUS.md and from
  audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (remark Y2); tables of milestone Sections 620.1 and 630 looked at.
  Milestone Sections 608 to 621 NOT reread. Data of R784, R785 (two-repair forms), R791 (spanning), R792, R793 NOT
  rerun. Author programs not read.
- Findings by item:
  - 30.1 lemma: OK. Rederived: N' k_b is zero on unmodified rows and delta_a . k_b on row i_a; if W is singular a
    kernel combination survives; if the unmodified rows are dependent N' is singular (unstated, trivial); if W is
    invertible, a dependency sum c_a (N_(i_a) + delta_a) in the span of the unmodified rows pairs to c W = 0.
    MINOR wording: 'F2^2, a cyclic group of order 3' (annotated). E3 of run 148 (mod-3 TYPE rule false at d = 6)
    not carried (annotated). Data sentences (3360 forms, 291 forms): reproduced at d = 4 in run 148, not again.
  - 30.2: OK. F387 count and the cycle census at d = 4 recomputed (below). 'Depth one suffices through d = 5':
    consistent with 6,534,153 planted 3-cycles at d = 5 (no depth 2); data only.
  - 30.3: scope of 0.625 (Y2), annotated; recomputed 5/8 (5 edges) and 21/32 (7 edges).
  - 30.4: OK (states what is proved and what is observed). Table 'pending' outdated.
- Tests.
  (a) audits/scripts/audit_writeup30_pass1.py (python3, 5 s):
    (a) pairing lemma: cases 58403 mismatches 0 ; (corank, N invertible after modification): [((1, False), 8144), ((1, True), 3177), ((2, False), 12371), ((2, True), 3408), ((3, False), 8659), ((3, True), 1811), ((4, False), 5986), ((4, True), 1152), ((5, False), 4223), ((5, True), 850), ((6, False), 3017), ((6, True), 602), ((7, False), 2105), ((7, True), 509), ((8, False), 1271), ((8, True), 349), ((9, False), 530), ((9, True), 239)]
    (b) star with 5 edges, D = 2: ratio C(m,2)|c2|/4 for g = e_2: 5/8 ; for g = e_1 + e_2: 0
    (b) star with 6 edges, D = 2: ratio C(m,2)|c2|/4 for g = e_2: 15/32 ; for g = e_1 + e_2: 15/32
    (b) star with 7 edges, D = 2: ratio C(m,2)|c2|/4 for g = e_2: 0 ; for g = e_1 + e_2: 21/32
    (b) star with 8 edges, D = 2: ratio C(m,2)|c2|/4 for g = e_2: 7/16 ; for g = e_1 + e_2: 7/16
  (b) audits/scripts/audit_writeup33_pass1_tree.c, mode 2 (exhaustive) and planted d = 5 (lines with failures or
  cycle counts only for the last four runs; no failure line was printed):
    == ./t33 4 2 0 0 16777216 0
    A indep C            checks 58800 failures 0
    B 1_C N = 1_P        checks 58800 failures 0
    P pendant products   checks 40320 failures 0
    Q cosets             checks 40320 failures 0
    F identity           checks 20160 failures 0
    Z = L = T            checks 20160 failures 0
    I indep tree         checks 58800 failures 0
    W rows of nodes      checks 20160 failures 0
    X 31.3 pendants      checks 40320 failures 0
    Y 31.4 level >= 2    checks 0 failures 0
    forms 16777216 (cycle cap reached in 0)
    L=3 cycles 53760; by depth (0 = no selected pendant): 0:33600 1:20160
    L=4 cycles 5040; by depth (0 = no selected pendant): 0:5040
    == ./t33 3 2 0 0 512 0
    forms 512 (cycle cap reached in 0)
    L=3 cycles 56; by depth (0 = no selected pendant): 0:56
    == ./t33 5 1 3 20 2000000 520
    L=3 cycles 2209439; by depth (0 = no selected pendant): 0:1739261 1:470178
    == ./t33 5 1 3 30 2000000 530
    L=3 cycles 2183077; by depth (0 = no selected pendant): 0:1561623 1:621454
    == ./t33 5 1 3 40 2000000 540
    L=3 cycles 2141637; by depth (0 = no selected pendant): 0:1422375 1:719262
  55440 singular forms + 3360 forms with two cycles = 58,800 cycles, as in runs 148, 153.
- Verdict: Section 30: second AI audit: no gap found (three annotations, one MINOR wording, two earlier auditor
  remarks not carried by the write-up).
- A later pass should look at: Sections 13 to 29 (next: 29, 28, backwards; 29 contains the F385 correction).

## Pass 8 (Sections 28 and 29), 2026-12-13 (second AI audit, run 212; checklist row 26c-43c-r212)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md 469d877df3 (HEAD acb5973), lines 633 to 670.
- Scope: Sections 28, 29 and the two correction paragraphs (rounds 1741, 1742) between them read completely.
  Compared with registry rows R755, R764 to R767, R770 to R776, R778 to R783 (read completely), the C1522 entry of
  OPEN_PROBLEMS.md (round 1738), and the auditor notes B3, D1 to D4 of runs 146, 147 in the milestone file (read);
  B2, E3 taken from audits/STATUS.md. Milestone Sections 592 to 611 NOT reread. Author programs not read. NOT
  re-run: R765 (hill climbing, second order), R766 (series), the d = 5, 6 hill-climbing rows of R774, R778, R779,
  the 6.1e8 checks of R782.
- Findings by item:
  - 28.1: ERROR in a data conclusion (carried from run 146, B3): 'below 0.2 rho D' false (0.3021 at n = 6, k = 4,
    D = 2). Annotated. Identity (R764) OK; the withdrawn bound is marked by the author's correction paragraph.
  - 28.2: MINOR: D = 64 is the matching family only; '4.8 digits' is the star family. Annotated.
  - 28.3: OK. Rederived by hand:
    degree lemma (h(M_x z) factors through rank M_x linear forms);
    capacity lemma (M_x linear in x, so W_V is a subspace; z in V^perp is killed by every M_x with rows in V; x in
    W_V cap V^perp, x != 0 contradicts M_x x = x; hence dim W_V <= d - dim V^perp);
    image-intersection (B(x,y) lies in im M_x and in im M_y);
    R772 (i) (B(x,x) = x gives the unit diagonal; B(x,y) = x and B(y,x) = y force x = y; the point 0 has arcs to
    all points and none into it; acyclic implies unitriangular in a topological order);
    C1500 at t = 2 from an invertible evaluation matrix of functions of degree <= 2.
    MINOR: 1 + L + Q is an equality (B2), annotated; re-tested.
  - 29.1: ERROR in three summary sentences (carried from runs 147, 148: D3, D4, E3), all true at d <= 4 and false
    as general statements: girth 3 or 4; two kernel indicators never repair; at most two modified witnesses.
    Counterexamples recomputed below (C_5 to C_8; C_3 + C_3; C_3 + C_3 + C_3). New remark: at t = 3 both sentences
    fail already at d = 4 (girth up to 7 on R_3; 47040 of the 87360 two-repair forms are repaired by two kernel
    indicators). 'This is the witness statement C1522': C1522 has no bound on the number of modifications.
    R776 (i) rederived (B(p,x) = p gives p = M_x p). No proof depends on the false sentences; Section 35.1
    supersedes them at t = 2.
  - 29.2: OK as restatement; triangle numbers of R780, R781 recomputed exactly.
  - Tables: 'pending' outdated (see the revision section in the write-up).
- Tests.
  (a) audits/scripts/audit_writeup28_29_pass1_wit.c (gcc -O2; './wit 3 2', './wit 4 2' 30 s, './wit 4 3' 95 s):
    d=3 T=2: 512 forms, max |R_T| 7; opposite arc pairs 0; cyclic 56; N singular 56; singular but acyclic 0; cyclic but invertible 0
     girth of singular forms: 3:56
     minimal number of modified witnesses: one 56, two 0, more than two 0
     single-repair forms: with a repair at a rank-1 fibre 0; rank-2 fibre on a shortest cycle with target 0: 56, target predecessor p: 56, target x+p: 0; target 0 or p: 56
     two-repair forms repaired by two kernel indicators (targets 0,0): 0
    d=4 T=2: 16777216 forms, max |R_T| 11; opposite arc pairs 0; cyclic 55440; N singular 55440; singular but acyclic 0; cyclic but invertible 0
     girth of singular forms: 3:50400 4:5040
     minimal number of modified witnesses: one 52080, two 3360, more than two 0
     single-repair forms: with a repair at a rank-1 fibre 0; rank-2 fibre on a shortest cycle with target 0: 52080, target predecessor p: 52080, target x+p: 40320; target 0 or p: 52080
     two-repair forms repaired by two kernel indicators (targets 0,0): 0
    d=4 T=3: 16777216 forms, max |R_T| 15; opposite arc pairs 0; cyclic 3803232; N singular 3233712; singular but acyclic 0; cyclic but invertible 569520
     girth of singular forms: 3:2506560 4:529200 5:165312 6:26880 7:5760
     minimal number of modified witnesses: one 3146352, two 87360, more than two 0
     single-repair forms: with a repair at a rank-1 fibre 0; rank-2 fibre on a shortest cycle with target 0: 1028160, target predecessor p: 1008000, target x+p: 322560; target 0 or p: 1169280
     two-repair forms repaired by two kernel indicators (targets 0,0): 47040
  Agreement with the registry: R772 (56; 55440, singular exactly on cyclic forms), R773 (52080 / 3360 / 0), R775
  (girth 50400 / 5040; rank-1 repairs 0), R776 (target 0: 52080, target p: 52080, target x + p: 40320), R783 (ii)
  (0), R778 (3233712; 3146352 / 87360), remark of D4 (3803232 cyclic at t = 3). The shortest-cycle columns at t = 3
  refer to rank-2 fibres only and are not a statement of the write-up.
  (b) audits/scripts/audit_writeup28_29_pass1_span.py (python3, 10 s):
    random forms 1490 : (1) degree lemma checks 488062 violations 0 ; (2) dim span != 1+L+Q in 0 forms (1+L+Q > N_2 in 942 forms) ; (3) capacity checks 16680 violations 0 ; (4) image-intersection pairs 4836 violations 0
    C_3 d 3 |R_2| 7 girth 3 corank N 1 choices of 1 kernel indicators at rank-2 fibres that make N invertible: 3
    C_4 d 4 |R_2| 5 girth 4 corank N 1 choices of 1 kernel indicators at rank-2 fibres that make N invertible: 4
    C_5 d 5 |R_2| 6 girth 5 corank N 1 choices of 1 kernel indicators at rank-2 fibres that make N invertible: 5
    C_6 d 6 |R_2| 7 girth 6 corank N 1 choices of 1 kernel indicators at rank-2 fibres that make N invertible: 6
    C_7 d 7 |R_2| 8 girth 7 corank N 1 choices of 1 kernel indicators at rank-2 fibres that make N invertible: 7
    C_8 d 8 |R_2| 9 girth 8 corank N 1 choices of 1 kernel indicators at rank-2 fibres that make N invertible: 8
    C_3 + C_3 d 6 |R_2| 13 girth 3 corank N 2 choices of 2 kernel indicators at rank-2 fibres that make N invertible: 9
    C_3 + C_4 d 7 |R_2| 11 girth 3 corank N 2 choices of 2 kernel indicators at rank-2 fibres that make N invertible: 12
    C_3 + C_3 + C_3 d 9 |R_2| 19 girth 3 corank N 3 choices of 3 kernel indicators at rank-2 fibres that make N invertible: 27
    (6) triangle, F2-degree <= 1 : max real degree 3 ; max |W_1| 1 ; max |W_2| 1 ; max |W_2| with A_1 = 0: 1 ; max |W_2|/A_1: 0
    (6) triangle, F2-degree <= 2 : max real degree 3 ; max |W_1| 3/2 ; max |W_2| 3/2 ; max |W_2| with A_1 = 0: 3/2 ; max |W_2|/A_1: 2
    (6) triangle, F2-degree <= 3 : max real degree 3 ; max |W_1| 3/2 ; max |W_2| 3/2 ; max |W_2| with A_1 = 0: 3/2 ; max |W_2|/A_1: 2
- Verdict: second AI audit: no gap found in the proved statements quoted by Sections 28, 29; four data or summary
  sentences false as written (known since runs 146 to 148, now annotated in the write-up). No status changed.

## Pass 9 (Section 27), 2026-12-13 (second AI audit, run 212, second unit; checklist row 26c-43c-r212b)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md 8f1554eb66 (HEAD 126950d5), lines 613 to 632.
- Scope: Section 27 read completely; registry rows R754 to R763 read completely; notes A1, A5 read, A2 to A4 and
  the verdicts of runs 143 to 145, 157, 208 taken from audits/STATUS.md. Milestone Sections 582 to 591 NOT reread.
  NOT rederived or re-run: the lemmas of R758, R759 (vertex blocks), R760 (i), the Rado search of R756, the
  hill-climbing rows of R757, R761, lemma J.
- Findings by item:
  - 27.1: OK as restatement. MINOR: R756 at d = 4, t = 3 is a 1/7 sample; closed by R778 (exhaustive, recomputed in
    Pass 8: 3233712 singular forms, all repaired). Degree lemma rederived (Pass 8).
  - 27.2: OK as restatement, not rederived. L1(hat F) = 2^r for a quadratic of symplectic rank 2r checked by hand
    (flat spectrum of modulus 2^(-r) on 2^(2r) points). Lemma J (A5) not carried: annotated.
  - 27.3: ERROR, known and withdrawn by the author (F385); F376 omitted from the correction paragraph: annotated.
    New: signed W_2 = 5/2 at D = 2 (f = e_2 on 5 variables), so the withdrawn level-2 bound fails for D = 2 as well;
    abs(W_1) <= D has no counterexample in the exhaustive range below.
- Tests.
  (a) audits/scripts/audit_writeup27_pass1_levels.c (gcc -O2; './lev m D'; the largest case m = 5, D = 3 takes
  about 20 s):
    m=3 D=1: 16 functions; max |W_1| = 8/8 = 1.0000 (withdrawn bound D = 1); max |W_2| = 8/8 = 1.0000 (withdrawn bound 2 floor(D/2)^2 = 0)
      maximizer of |W_1| (monomials as masks): 0 1
      maximizer of |W_2|: 1 2
    m=4 D=1: 32 functions; max |W_1| = 16/16 = 1.0000 (withdrawn bound D = 1); max |W_2| = 16/16 = 1.0000 (withdrawn bound 2 floor(D/2)^2 = 0)
      maximizer of |W_1| (monomials as masks): 0 1
      maximizer of |W_2|: 1 2
    m=6 D=1: 128 functions; max |W_1| = 64/64 = 1.0000 (withdrawn bound D = 1); max |W_2| = 64/64 = 1.0000 (withdrawn bound 2 floor(D/2)^2 = 0)
      maximizer of |W_1| (monomials as masks): 0 1
      maximizer of |W_2|: 1 2
    m=3 D=2: 128 functions; max |W_1| = 12/8 = 1.5000 (withdrawn bound D = 2); max |W_2| = 12/8 = 1.5000 (withdrawn bound 2 floor(D/2)^2 = 2)
      maximizer of |W_1| (monomials as masks): 0 3 5 6
      maximizer of |W_2|: 1 2 3 4 5 6
    m=4 D=2: 2048 functions; max |W_1| = 24/16 = 1.5000 (withdrawn bound D = 2); max |W_2| = 24/16 = 1.5000 (withdrawn bound 2 floor(D/2)^2 = 2)
      maximizer of |W_1| (monomials as masks): 0 3 5 6
      maximizer of |W_2|: 1 2 3 4 5 6
    m=5 D=2: 65536 functions; max |W_1| = 48/32 = 1.5000 (withdrawn bound D = 2); max |W_2| = 80/32 = 2.5000 (withdrawn bound 2 floor(D/2)^2 = 2)
      maximizer of |W_1| (monomials as masks): 0 3 5 6
      maximizer of |W_2|: 3 5 6 9 10 12 17 18 20 24
    m=6 D=2: 4194304 functions; max |W_1| = 96/64 = 1.5000 (withdrawn bound D = 2); max |W_2| = 160/64 = 2.5000 (withdrawn bound 2 floor(D/2)^2 = 2)
      maximizer of |W_1| (monomials as masks): 0 3 5 6
      maximizer of |W_2|: 3 5 6 9 10 12 17 18 20 24
    m=4 D=3: 32768 functions; max |W_1| = 24/16 = 1.5000 (withdrawn bound D = 3); max |W_2| = 24/16 = 1.5000 (withdrawn bound 2 floor(D/2)^2 = 2)
      maximizer of |W_1| (monomials as masks): 0 3 5 6
      maximizer of |W_2|: 1 2 3 4 5 6
    m=5 D=3: 67108864 functions; max |W_1| = 56/32 = 1.7500 (withdrawn bound D = 3); max |W_2| = 80/32 = 2.5000 (withdrawn bound 2 floor(D/2)^2 = 2)
      maximizer of |W_1| (monomials as masks): 0 11 13 14 19 21 22 24
      maximizer of |W_2|: 3 5 6 9 10 12 17 18 20 24
    m=4 D=4: 65536 functions; max |W_1| = 24/16 = 1.5000 (withdrawn bound D = 4); max |W_2| = 24/16 = 1.5000 (withdrawn bound 2 floor(D/2)^2 = 8)
      maximizer of |W_1| (monomials as masks): 0 3 5 6
      maximizer of |W_2|: 1 2 3 4 5 6
  (b) audits/scripts/audit_writeup27_pass1_dom.py (python3, 10 s; t1 = forms with N_1 > d + 1, Ieven = forms with an
  even number of invertible M_x, dom = forms violating rank dominance at some t, diag = forms with abs(Z) > 3^d,
  eq1 = forms with N_1 = d + 1):
    d = 3 exhaustive: {'forms': 512, 't1': 0, 'Ieven': 0, 'Zeven': 0, 'dom': 0, 'eq1': 28, 'diag': 0} |Z| mod 4: [(1, 224), (3, 288)]
    d = 4 density 0.5 : {'forms': 4000, 't1': 0, 'Ieven': 0, 'Zeven': 0, 'dom': 0, 'eq1': 0, 'diag': 0}
    d = 4 density 0.15 : {'forms': 4000, 't1': 0, 'Ieven': 0, 'Zeven': 0, 'dom': 0, 'eq1': 365, 'diag': 0}
    d = 5 density 0.5 : {'forms': 1500, 't1': 0, 'Ieven': 0, 'Zeven': 0, 'dom': 0, 'eq1': 0, 'diag': 0}
    d = 5 density 0.1 : {'forms': 3000, 't1': 0, 'Ieven': 0, 'Zeven': 0, 'dom': 0, 'eq1': 82, 'diag': 0}
    d = 6 density 0.5 : {'forms': 400, 't1': 0, 'Ieven': 0, 'Zeven': 0, 'dom': 0, 'eq1': 0, 'diag': 0}
    d = 6 density 0.08 : {'forms': 1200, 't1': 0, 'Ieven': 0, 'Zeven': 0, 'dom': 0, 'eq1': 2, 'diag': 0}
- Verdict: second AI audit: no gap found in the statements that still stand; one known withdrawn statement (27.3)
  now annotated in place. No status changed.

## Pass 10 (Sections 25 and 26), 2026-12-14 (second AI audit, run 213; checklist row 26c-43c-r213)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md 99ccc32901 (HEAD e200c08), lines 571 to 611.
- Scope: Sections 25, 26 read completely; registry rows R738 to R753 read completely; verdicts of runs 142 to 144,
  157, 208 taken from audits/STATUS.md. NOT reread: milestone Sections 566 to 581,
  proofs/FIXED_DEGREE_PLANTED_CLAUDE.md (25.1 is a pointer to it), the hill-climbing data of R740, R751, the
  n = 1000 and n = 10^4, 10^6 square-wave values of R741, R749, R750 (only the tail bound was recomputed).
  NOT opened: the CHLT 2019 paper (the publisher PDF could not be fetched in an unattended run); its level-1
  theorem is confirmed only through the verbatim quotation in arXiv 2107.10797, Section 1.2.
- Findings by item:
  - 25.1: pointer only; not audited here (FIXED_DEGREE_PLANTED_CLAUDE.md has its own audit file).
  - 25.2: ERROR as written, MINOR in effect: 'has GF(2) degree <= D' needs D a power of 2 (hypothesis present in the
    auditor note of run 142, dropped in the write-up). Counterexample D = 3, m = 6: degree 6. 'c_2 = 3/2': OK, now
    exhaustive for N <= 7 by brute force and with a one-line proof (at most 2r + 1 unit vectors in an affine space
    of dimension 2r); this gives L_(1,1) <= 3/2 for every quadratic.
  - 25.3: OK (identity, level 1, M_2 rederived and tested). Carried ERROR 'level sum diverges' (author's own
    correction is in 26.1). MINOR: p = 1/2 not stated; factor 2 between Adv of R739 and adv of Section 1.
  - 25.4: carried ERROR 'general degree: only 2^(3D)' (F373, corrected in 26.1). MINOR wording on square waves.
  - 26.1: OK. Lemma L_(1,2) <= 21/8 rederived (edges of a graph inside an affine space of dimension 2r: at most
    max(C(2r + 1, 2), (r + 1)^2); times 2^(-r): 2, 5/2, 21/8, 9/4, ...) and confirmed exhaustively at N = 7 (brute
    force) and N = 8 (coset count). Citation numbering: MINOR.
  - 26.2: OK; three MINOR wordings (0.46 D^2 at D = 8; sublinear growth only for MAJ3 compositions; 'sum fails').
  - 26.3: OK; MINOR (heuristic law at n = 7 stated without the word data).
  - 26.4: OK; R752, R753 rederived by hand.
- Tests.
  (a) audits/scripts/audit_writeup25_26_pass1_quad.c (gcc -O2 -o quad; './quad A N' brute force, './quad B N' coset
  count; A 7 takes 15 s, B 8 takes 5 minutes):
    A N=3: max|W_1| = 12/8, max L_(1,1) = 12/8, max|W_2| = 12/8, max L_(1,2) = 12/8 = 1.5000
    A N=4: max|W_1| = 24/16, max L_(1,1) = 24/16, max|W_2| = 24/16, max L_(1,2) = 32/16 = 2.0000
    A N=5: max|W_1| = 48/32, max L_(1,1) = 48/32, max|W_2| = 80/32, max L_(1,2) = 80/32 = 2.5000
    A N=6: max|W_1| = 96/64, max L_(1,1) = 96/64, max|W_2| = 160/64, max L_(1,2) = 160/64 = 2.5000
    A N=7: 2097152 alternating parts x 128 linear parts; max|W_1| = 192/128, max L_(1,1) = 192/128, max|W_2| = 336/128, max L_(1,2) = 336/128 = 2.6250 (first maximizer: edge mask a43f, linear mask 1)
    B N=3..6: identical maxima (3/2 and 3/2, 2, 5/2, 5/2)
    B N=7: max L_(1,1) = 3/2^1; max L_(1,2) = 21/2^3 = 2.6250; max number of weight-2 vectors in a coset by r: r=0:1 r=1:4 r=2:10 r=3:21
    B N=8: 268435456 alternating matrices; max L_(1,1) = 3/2^1; max L_(1,2) = 21/2^3 = 2.6250; by r: r=0:1 r=1:4 r=2:10 r=3:21 r=4:28
  The values at N = 4, 5, 6 agree with R745 (2.0, 2.5, 2.5; 1.5 at level 1). Note: the first maximizer at N = 7 is
  not the symmetric form e_2 + e_1 (edge mask a43f has 9 edges): the maximum is attained on a whole orbit under
  linear changes of variables that preserve the coset of weight-2 vectors only up to the count; not analysed.
  (b) audits/scripts/audit_writeup25_26_pass1_misc.py (python3, 3 s):
    (1) degrees of the square wave, m = D, 2D, 12, 20, 40, 64: D = 2: 2 2 2 2 2 2; D = 3: 3 6 12 20 40 64;
        D = 4: all 4; D = 5: 5 10 12 20 40 64; D = 6: 6 12 12 20 40 64; D = 8: all 8; D = 16: 16 16 12 16 16 16
    (2) n = 6, random +-1 function and random integer function: Fourier form of Psi error 0; identity exact and
        level-1 part = u = 2 vertex term, for k = 3 and 4
    (3) matching (2 tables), star m = 4, clique r = 4, K_(2,3) (2 random tables each): 0 mismatches with the closed
        forms; identity exact in every case
    (4) 10^142.0, 10^440.7, 10^17878.6; controlled range v <= 13, 8, 4, 2 (D = 1, 2, 4, 16); matching tail:
        n = 10^4, k = 16, m = 52: 4.6e-8 <= 1.4e-7 (0.019 rho with the crude 2^(j+1)); n = 10^6, k = 32, m = 208:
        1.5e-13 <= 3.6e-13 (1.5e-4 rho); m = 600 (about n/k): 2.6 rho; m = 5000: 183 rho
- Verdict: second AI audit: no gap found in the proved statements of Sections 25, 26; one new ERROR as written
  (25.2, dropped hypothesis, no consequence) and two carried ERRORs in summary sentences (25.3, 25.4), all
  annotated in place. No status changed.

## Pass 11 (Section 24), 2026-12-14 (second AI audit, run 214; checklist row 26c-43c-r214)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md d0ed751474 (HEAD 7f1a043), lines 550 to 570.
- Scope: Section 24 read completely; registry rows R686, R687, R725 to R733 read completely; milestone Sections 555
  (R728) and 557 (R730, with the auditor note of run 141) read completely; verdicts of runs 140, 141, 142, 207 taken
  from audits/STATUS.md. NOT reread: milestone Sections 552 to 554, 556, 558 to 560. NOT opened: Tao-Ziegler
  Theorem 1.20 and the rank theorems cited in R687. The random-form rows of 557.1 were only re-run with the author's
  script (same seed, same values), not reimplemented.
- Findings by item:
  - 24.1: OK. Agrees with rows 26c-42-r140, r140b, r141.
  - 24.2: OK as a summary of R726 to R728. Rechecked by hand: Gamma o P is a combination of at most 2^D phases
    e(cP) with coefficients of modulus <= 1 (values in a coset of 2^(-D) Z); cancellation of the j_K = 0 terms in
    Delta(S); the two bounds 2 Pr[j_K > 0] and 2 (1-2p)^(|S| - C(k,2)); the split at |S| = C(k,2) + m. The rate
    n^(-(2 - 4 delta) + o(1)) needs m = 2 log n / log(1/(1-2p)) (with the m of 555.1 the second term is 2/n, larger
    than the claimed rate for delta < 1/4): this is the MINOR 'm in 555.1' of run 141, in the source only; the
    write-up does not quote the rate. Test C: formula against brute force (Walsh transform of the planted
    distribution) for all 1023 and 32767 edge sets, 24 parameter choices, error < 1e-15, 0 bound violations.
    Remark: at p = e^(-2) the supremum is at 3-sets (n = 6, k = 3: perfect matching, 0.6 t^2 (1 + t) = 0.5519).
  - 24.3: OK. FIRST AUDIT of R730 (run 141 gave no verdict). (i) q = 1 trivial. (ii) DIAG: coordinates are
    independent, E(-1)^(h_1..h_D) = 1 - 2^(-(D-1)) per coordinate, so bias = (1 - 2^(-(D-1)))^N and the restricted
    bias is (1 - q 2^(-(D-1)))^N. BLOCK: the symmetrized product on one block is the permanent = determinant over F2
    of the D x D matrix (h_j restricted to the block), so b_D = 1 - 2 prod_(i<=D)(1 - 2^(-i)) = 1/4, 11/32, 0.3848;
    a partially kept block restricts to 0, so the restricted bias is (1 - q^D (1 - b_D))^m. Exponents 0.415, 0.464,
    0.483 and 0.150, 0.080, 0.041: reproduced by direct enumeration over all subsets (test D, exact rationals) and
    equal to the closed forms. Auditor lemma: c_BLOCK <= q^D (convexity of t -> b^t), so the loss q^D is necessary;
    sufficiency of an exponent of order q^D is NOT proved (the registry row says 'genuine loss is about q^D', the
    milestone 557.3 item 1 calls it heuristic: both are consistent with this). (iii) Recursion L_(D-1) = L_D +
    (D-1) K_D + D with L = log2(1/eps): both tables reproduced (test E), also by hand for K_D = 1
    (D_max = floor((log2 n - 2.32)^(1/2))). a^(-D) and a^D values reproduced. MINOR wording 'intrinsically
    constant-degree'.
  - 24.4: OK. R731 reproduced (test A). R732: identity rederived (chi_S averages to 0 unless S is inside E(K), then
    equals (-1)^|S|); bound: Cauchy-Schwarz, sum_S Pr[S in E(K)]^2 <= max Pr * sum Pr <= (C(k,2)/C(n,2)) 2^C(k,2),
    Parseval; test B, identity error < 1e-16, W <= bound in all 25 cases (W / bound <= 0.57). Threshold k about
    2 (log2 n)^(1/2) confirmed numerically. MINOR: p = 1/2 not stated; factor 2 against adv of Section 1. C1508:
    pointer to Section 25 and runs 142, 207 added.
  - Table: MINOR, audit column out of date for R725, R730, R731 to R733 (annotated).
- Tests: python3 audits/scripts/audit_writeup24_pass1.py (about 4 s). Output (rows for p = 0.4 and the individual
  functions of part B omitted):

```
Part A (R731)
  n=4 k=3: exists: degree 6 of 6, 11 monomials; count parity: degree 3, 4 monomials (C(n,k) = 4)
  n=5 k=3: exists: degree 9 of 10, 155 monomials; count parity: degree 3, 10 monomials (C(n,k) = 10)
  n=6 k=3: exists: degree 15 of 15, 4563 monomials; count parity: degree 3, 20 monomials (C(n,k) = 20)
  n=5 k=4: exists: degree 9 of 10, 15 monomials; count parity: degree 6, 5 monomials (C(n,k) = 5)
  n=6 k=4: exists: degree 13 of 15, 425 monomials; count parity: degree 6, 15 monomials (C(n,k) = 15)
  n=6 k=5: exists: degree 14 of 15, 21 monomials; count parity: degree 10, 6 monomials (C(n,k) = 6)
Part B (R732), p = 1/2
  n=5 k=2: max identity error 1.30e-18, max W/bound 0.5503
  n=5 k=3: max identity error 3.47e-18, max W/bound 0.5623
  n=5 k=4: max identity error 2.34e-17, max W/bound 0.3019
  n=6 k=3: max identity error 4.34e-19, max W/bound 0.5481
  n=6 k=4: max identity error 1.73e-18, max W/bound 0.3348
  log2 n = 10: largest k with degree-free bound < 1 is 6; 2 sqrt(log2 n) = 6.32; 2 log2 n = 20
  log2 n = 100: largest k with degree-free bound < 1 is 20; 2 sqrt(log2 n) = 20.00; 2 log2 n = 200
  log2 n = 1000: largest k with degree-free bound < 1 is 63; 2 sqrt(log2 n) = 63.25; 2 log2 n = 2000
  log2 n = 10000: largest k with degree-free bound < 1 is 200; 2 sqrt(log2 n) = 200.00; 2 log2 n = 20000
Part C (R728 (i))
  n=5 k=2 p=0.1353: all 1023 sets, formula error 1.7e-16, bound violations 0, s_1 = 0.275960 at |S| = 3 (single edge value 0.172933)
  n=5 k=2 p=0.2500: all 1023 sets, formula error 1.1e-16, bound violations 0, s_1 = 0.150000 at |S| = 1 (single edge value 0.150000)
  n=5 k=2 p=0.5000: all 1023 sets, formula error 5.6e-17, bound violations 0, s_1 = 0.100000 at |S| = 1 (single edge value 0.100000)
  n=5 k=3 p=0.1353: all 1023 sets, formula error 2.2e-16, bound violations 0, s_1 = 0.756751 at |S| = 2 (single edge value 0.518799)
  n=5 k=3 p=0.2500: all 1023 sets, formula error 1.1e-16, bound violations 0, s_1 = 0.450000 at |S| = 1 (single edge value 0.450000)
  n=5 k=3 p=0.5000: all 1023 sets, formula error 1.1e-16, bound violations 0, s_1 = 0.300000 at |S| = 1 (single edge value 0.300000)
  n=5 k=4 p=0.1353: all 1023 sets, formula error 2.5e-16, bound violations 0, s_1 = 1.107099 at |S| = 3 (single edge value 1.037598)
  n=5 k=4 p=0.2500: all 1023 sets, formula error 6.5e-16, bound violations 0, s_1 = 0.900000 at |S| = 1 (single edge value 0.900000)
  n=5 k=4 p=0.5000: all 1023 sets, formula error 7.4e-16, bound violations 0, s_1 = 0.600000 at |S| = 1 (single edge value 0.600000)
  n=6 k=2 p=0.1353: all 32767 sets, formula error 3.3e-16, bound violations 0, s_1 = 0.183973 at |S| = 3 (single edge value 0.115289)
  n=6 k=2 p=0.2500: all 32767 sets, formula error 5.6e-17, bound violations 0, s_1 = 0.100000 at |S| = 1 (single edge value 0.100000)
  n=6 k=2 p=0.5000: all 32767 sets, formula error 1.4e-17, bound violations 0, s_1 = 0.066667 at |S| = 1 (single edge value 0.066667)
  n=6 k=3 p=0.1353: all 32767 sets, formula error 3.3e-16, bound violations 0, s_1 = 0.551920 at |S| = 3 (single edge value 0.345866)
  n=6 k=3 p=0.2500: all 32767 sets, formula error 5.6e-17, bound violations 0, s_1 = 0.300000 at |S| = 1 (single edge value 0.300000)
  n=6 k=3 p=0.5000: all 32767 sets, formula error 1.4e-16, bound violations 0, s_1 = 0.200000 at |S| = 1 (single edge value 0.200000)
  n=6 k=4 p=0.1353: all 32767 sets, formula error 6.5e-16, bound violations 0, s_1 = 0.829510 at |S| = 3 (single edge value 0.691732)
  n=6 k=4 p=0.2500: all 32767 sets, formula error 5.3e-16, bound violations 0, s_1 = 0.600000 at |S| = 1 (single edge value 0.600000)
  n=6 k=4 p=0.5000: all 32767 sets, formula error 2.8e-16, bound violations 0, s_1 = 0.400000 at |S| = 1 (single edge value 0.400000)
Part D (R730 (ii)), q = 1/2
  D=2 N=6 DIAG  bias 0.015625 restricted 0.177979 exponent c = 0.4150 (closed forms agree)  q^D = 0.2500  a^D = 0.03711
  D=2 N=6 BLOCK bias 0.015625 restricted 0.536377 exponent c = 0.1498 (closed forms agree)  q^D = 0.2500  a^D = 0.03711
  D=3 N=6 DIAG  bias 0.177979 restricted 0.448795 exponent c = 0.4642 (closed forms agree)  q^D = 0.1250  a^D = 0.00198
  D=3 N=6 BLOCK bias 0.118164 restricted 0.842667 exponent c = 0.0802 (closed forms agree)  q^D = 0.1250  a^D = 0.00198
  D=4 N=4 DIAG  bias 0.586182 restricted 0.772476 exponent c = 0.4833 (closed forms agree)  q^D = 0.0625  a^D = 0.00008
  D=4 N=4 BLOCK bias 0.384766 restricted 0.961548 exponent c = 0.0411 (closed forms agree)  q^D = 0.0625  a^D = 0.00008
  c_BLOCK / q^D <= 0.9776 over D = 2..12 and q in {0.05, .., 0.99} (always <= 1); limit (1 - b)/ln(1/b) with b -> 0.4223 is 0.6701
Part E (R729, R730 (iii)): admissible degree, delta = 1/4, eps = 0.1
  R686 bound, q = 1 (R729)
    K_D linear   : log2 n = 10: 1, log2 n = 100: 2, log2 n = 1000: 3, log2 n = 10000: 3, log2 n = 1e+06: 4
    K_D quadratic: log2 n = 10: 1, log2 n = 100: 2, log2 n = 1000: 2, log2 n = 10000: 2, log2 n = 1e+06: 2
    K_D one      : log2 n = 10: 2, log2 n = 100: 9, log2 n = 1000: 31, log2 n = 10000: 99, log2 n = 1e+06: 999
  p = 1/2 bound (557.2)
    K_D linear   : log2 n = 10: 2, log2 n = 100: 3, log2 n = 1000: 5, log2 n = 10000: 6, log2 n = 1e+06: 8
    K_D quadratic: log2 n = 10: 1, log2 n = 100: 2, log2 n = 1000: 3, log2 n = 10000: 3, log2 n = 1e+06: 3
    K_D one      : log2 n = 10: 2, log2 n = 100: 9, log2 n = 1000: 31, log2 n = 10000: 99, log2 n = 1e+06: 999
  a^(-D), q = 1, D = 2..6: 5.8, 54.9, 726.1, 12323.6, 255562.1
```

  Author script re-run: python3 experiments/s41/r1690_restrict.py, random symmetric rows at q = 0.5: c = 0.357, 0.503
  (D = 2), 0.326, 0.367 (D = 3), 0.287, 0.257 (D = 4), as in 557.1.
- Verdict: second AI audit: no gap found (Section 24 as a summary; R730 first audit: no gap found). Four bracketed
  notes and an 'Auditor revision' section added to the write-up. Conditional on Tao-Ziegler Theorem 1.20 (unopened).
- A later pass should look at: Sections 13 to 23 (start at 23, backwards); is there a T with restricted-bias
  exponent below c_BLOCK (search over small symmetric forms at D = 2, N <= 6 is exhaustive-feasible); Theorem 1.20
  on the published text (human).

## Pass 12 (Section 23), 2026-12-14 (second AI audit, run 214, second unit; checklist row 26c-43c-r214b)

- Audited blob: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md 2a5461545e (HEAD 3145989), lines 530 to 548.
- Scope: Section 23 read completely; registry rows R716 to R723 read completely; verdicts of runs 139 (row
  26c-42-r139b), 140 (rows 26c-42-r140, r140b), 141, 207 taken from audits/STATUS.md. NOT reread: milestone
  Sections 541 to 549. NOT opened: Tao-Ziegler, BFHHL. The explicit counterexamples to C1502 of run 140 were not
  recomputed in this run.
- Findings by item:
  - 23.1: Abel summation (R716 (i)): OK, rederived (sum_x 2^(-r(x)) is a positive combination of the N_t, t < d,
    plus N_d 2^(-d), and N_d = 2^d). t = 1 lemma (R717 (ii)): OK, rederived line by line (M_x = x v_x^T with
    v_x . x = 1; a minimal dependent set has at least 3 elements and sums to 0; linearity of x -> M_x gives equal
    v_i; y = x_i + x_j has M_y y = 0, contradiction). 'pointwise rank bounds fail (F360)': data, run 139. Carried
    ERROR in the last sentence: C1502 was refuted by run 140; annotated. Sauer-Shelah direction (VC <= t gives the
    binomial bound) is correct.
  - 23.2: OK. Moebius coefficient of a set partition is prod (-1)^(|B|-1) (|B|-1)!, odd iff all blocks have size
    <= 2: 1 + 6 + 3 = 10 partitions of a 4-set; every term is a product of forms in disjoint argument sets, of
    partition rank 1 (the all-singletons term is a product of four linear forms). C(w, 4) mod 2 = bit 2 of w
    (Lucas), and |x|/8 mod 1 is non-classical of degree 3. Test A.
  - 23.3: OK as a summary of R721 (i), R722, R723 at the time of writing; out of date, annotated (H-TZ = Theorem
    1.20 by an AI read; R722 superseded by R726; run 207 for R723 (iii), F363).
  - 23.4: route (b) rests on the refuted C1502; annotated.
  - Table: MINOR, out of date; C1502 'open' is wrong since run 140.
- Tests: python3 audits/scripts/audit_writeup23_pass1.py (under 1 s). Output:

```
  Part A: N = 5, 625 entries, mismatches 0 (10 of 15 partitions)
  Part A: N = 6, 1296 entries, mismatches 0 (10 of 15 partitions)
  Part A: C(w,4) mod 2 = bit 2 of w for all w < 4096
  Part B: d = 3, all 512 forms: dominance 512, R1 independent 512, |Z| <= 27 512, max |R1| = 3
  Part B: d = 4, 4000 forms (half dense, half with at most two nonzero values): dominance 4000, R1 independent 4000, |Z| <= 3^d 4000, max |R1| = 4
  Part B: d = 5, 1500 forms (half dense, half with at most two nonzero values): dominance 1500, R1 independent 1500, |Z| <= 3^d 1500, max |R1| = 5
  Part B: d = 6, 400 forms (half dense, half with at most two nonzero values): dominance 400, R1 independent 400, |Z| <= 3^d 400, max |R1| = 2
  Part B: d = 7, 100 forms (half dense, half with at most two nonzero values): dominance 100, R1 independent 100, |Z| <= 3^d 100, max |R1| = 1
```

- Verdict: second AI audit: no gap found in the proved statements summarized by Section 23; one carried ERROR
  (C1502 presented as holding in all data and used in route (b)), annotated in place. No status changed.
- A later pass should look at: Sections 13 to 22 (start at 22, backwards).


## Pass 13 (Section 22), 2026-12-14 (second AI audit, run 215; checklist row 26c-43c-r215)

- Audited blob of the proof file: c2429ca313 (HEAD afc29b3), Section 22, lines 506 to 528.
- Scope: Section 22 read completely, line by line, against milestone Sections 532 to 539 (reread completely, with
  their auditor notes of runs 138, 207), the registry row R708, OPEN_PROBLEMS rounds 1666 to 1688, and the audit
  passes of runs 138, 139, 207 in audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md. NOT reread: milestone Sections 526
  to 531 (R702 to R707; verdicts of runs 137 to 139 taken as recorded); registry rows R709 to R714 (the milestone
  sections and the run 139 findings were used instead); author scripts; citations.
- Findings by subsection:
  - 22.1: OK. Agrees with runs 137 to 139; F354 withdrawn (run 138) is carried.
  - 22.2: proved part OK: kernel of Phi = alternating forms (run 138); Phi(T_P) = T3(2P) rechecked by hand
    (P(u + 2x) = P(u) over F2^N, so D_x D_x P = 2P(u) - 2P(u + x) = -D_x (2P); sign irrelevant in {0, 1/2}).
    Carried ERROR in the route sentence: 'a classical alternating part (C1495)'. C1495 was refuted by the author
    (F362, round 1679; no gap found in run 140) and replaced by C1495b; the write-up records this only in 23.2.
    Also the splitting needs the halving of the defining polynomials (R708 (iii)), a sketch (532.5 item 1) that no
    run has audited. Annotated.
  - 22.3: OK. R709: bias(T) = E_y Pr[B_y = 0], bias(Phi T) = E_y 2^(-rank D_y); C1496 gives Pr[B_y = 0] <=
    (2^(-rank D_y))^c with c = log2(4/3) < 1, Jensen (concave) gives bias(T) <= bias(Phi T)^c, i.e.
    arank(Phi T) <= arank(T) / c. Rederived without reading 533.2. MINOR: B is a bilinear map, A alternating, the
    constant is unstated.
    'By monotonicity it suffices to treat the normal form': rederived from scratch (this step carries the whole
    extension of the d <= 4 enumeration to arbitrary maps, 537.4 item 3):
    (1) pi a projection of the target onto im D: Z(B) is contained in Z(pi B) and the diagonal of pi B is D.
    (2) V = ker D + U (direct). For fixed k, k' in ker D the map (u, u') -> B'(u + k, u' + k') on U x U is
        B'|U plus terms affine in u, u'. For each functional lambda the character sum of
        b_lambda(u, u') + a(u) + a'(u') + c has absolute value at most 2^(-rank b_lambda) (sum over u first: the u'
        with b_lambda(., u') = a form the empty set or a coset of the kernel). Averaging over lambda:
        Pr[B'(u + k, u' + k') = 0] <= E_lambda 2^(-rank b_lambda) = Pr over U x U of [B' = 0]. Averaging over k, k':
        Pr over V x V <= Pr over U x U.
    (3) With a basis (e_i) of U and the basis (D e_i) of im D, B'(x, x) = x, so B' - x o z is symmetric with zero
        diagonal, i.e. alternating: a normal form of size d = rank D.
    No gap. Tested step by step (script 2).
    New (auditor): because C1496 holds for rank D <= 4 and rank D_y <= N, arank(Phi T) <= 2.4094 arank(T) is
    unconditional (computer-assisted) for N <= 4. Confirmed for ALL realizable forms at N = 3, 4, together with the
    per-y inequality. The maximum of the ratio there is 2.1544 = log(3/4) / log(7/8), attained by l^4 (bias 7/8,
    halved bias 3/4), so the constant of C1494 in arank form cannot be below 2.1544. The author's table 533.3 gives
    max 1.937 at N = 5 for a sample, which is not the maximum (the sampled N = 5 run below reaches 2.1544).
  - 22.4: OK. d = 3, 4 second values 23 = 27 - 4 and 69 = 81 - 12 agree with the spectra reproduced in run 139.
    MINOR: 'drop by at least 36' holds for the nonzero drops (run 207: drop 0 for 22400 flips). C1497 false at
    d = 4 (run 207) is not mentioned. F358 counts not audited by any run.
  - 22.5: MINOR: 'equivalently' is an implication in the record, through R708 (iii); C1495 should read C1495b.
  - Table: MINOR, out of date (R706, R707, R710 to R714 audited in runs 139, 207; C1495 false).
- Tests.
  gcc -O2 -o wr22 audits/scripts/audit_writeup22_pass1_halving.c -lm; ./wr22 3 0; ./wr22 4 0; ./wr22 4 2 200000 1;
  ./wr22 5 1 60000 2; ./wr22 5 2 60000 3; ./wr22 6 1 3000 4; ./wr22 6 2 3000 5 (55 s in total). For N >= 5 the per-y
  line is a hostile test of the open conjecture C1496 on the maps B_y that actually occur. Output:

```
 N=3 mode=0 (realizable, 7 coordinates) forms=128  per-y violations of C1496=0  per-y equality cases (rank D_y > 0)=784  max rank D_y=3  Jensen violations=0  max arank(Phi T)/arank(T)=2.1544 (C=2.4094)
 N=4 mode=0 (realizable, 15 coordinates) forms=32768  per-y violations of C1496=0  per-y equality cases (rank D_y > 0)=284160  max rank D_y=4  Jensen violations=0  max arank(Phi T)/arank(T)=2.1544 (C=2.4094)
 N=4 mode=2 (general symmetric) forms=200000  per-y violations of C1496=0  per-y equality cases (rank D_y > 0)=3974  max rank D_y=4  Jensen violations=0  max arank(Phi T)/arank(T)=1.7106 (C=2.4094)
 N=5 mode=1 (realizable, 30 coordinates) forms=60000  per-y violations of C1496=0  per-y equality cases (rank D_y > 0)=287106  max rank D_y=5  Jensen violations=0  max arank(Phi T)/arank(T)=2.1544 (C=2.4094)
 N=5 mode=2 (general symmetric) forms=60000  per-y violations of C1496=0  per-y equality cases (rank D_y > 0)=9  max rank D_y=5  Jensen violations=0  max arank(Phi T)/arank(T)=1.3171 (C=2.4094)
 N=6 mode=1 (realizable, 56 coordinates) forms=3000  per-y violations of C1496=0  per-y equality cases (rank D_y > 0)=1857  max rank D_y=6  Jensen violations=0  max arank(Phi T)/arank(T)=1.8563 (C=2.4094)
 N=6 mode=2 (general symmetric) forms=3000  per-y violations of C1496=0  per-y equality cases (rank D_y > 0)=0  max rank D_y=6  Jensen violations=0  max arank(Phi T)/arank(T)=1.1673 (C=2.4094)
 (histogram lines of rank D_y omitted; at N = 5 realizable: 408034 pairs (T, y) with rank D_y = 5, at N = 6: 40286 with rank 6)
```

  python3 audits/scripts/audit_writeup22_pass1_reduction.py (3 s). Output:

```
 n=2 m=2 all: maps 64, failures step1 0, step2 0, step3 0, |Z(normal form)| > 3^d (d <= 4) 0; equality Pr[B=0] = (3/4)^d with d > 0: 27; rank D histogram [(0, 4), (1, 36), (2, 24)]
 n=2 m=3 all: maps 512, failures step1 0, step2 0, step3 0, |Z(normal form)| > 3^d (d <= 4) 0; equality Pr[B=0] = (3/4)^d with d > 0: 147; rank D histogram [(0, 8), (1, 168), (2, 336)]
 n=3 m=2 all: maps 4096, failures step1 0, step2 0, step3 0, |Z(normal form)| > 3^d (d <= 4) 0; equality Pr[B=0] = (3/4)^d with d > 0: 147; rank D histogram [(0, 64), (1, 1344), (2, 2688)]
 n=3 m=3 random: maps 6000, failures step1 0, step2 0, step3 0, |Z(normal form)| > 3^d (d <= 4) 0; equality Pr[B=0] = (3/4)^d with d > 0: 319; rank D histogram [(0, 239), (1, 1424), (2, 3085), (3, 1252)]
 n=4 m=3 random: maps 1500, failures step1 0, step2 0, step3 0, |Z(normal form)| > 3^d (d <= 4) 0; equality Pr[B=0] = (3/4)^d with d > 0: 4; rank D histogram [(0, 16), (1, 203), (2, 644), (3, 637)]
 n=4 m=4 random: maps 1500, failures step1 0, step2 0, step3 0, |Z(normal form)| > 3^d (d <= 4) 0; equality Pr[B=0] = (3/4)^d with d > 0: 1; rank D histogram [(0, 8), (1, 83), (2, 404), (3, 699), (4, 306)]
 n=5 m=3 random: maps 300, failures step1 0, step2 0, step3 0, |Z(normal form)| > 3^d (d <= 4) 0; equality Pr[B=0] = (3/4)^d with d > 0: 0; rank D histogram [(0, 1), (1, 20), (2, 96), (3, 183)]
 n=5 m=5 random: maps 300, failures step1 0, step2 0, step3 0, |Z(normal form)| > 3^d (d <= 4) 0; equality Pr[B=0] = (3/4)^d with d > 0: 0; rank D histogram [(1, 2), (2, 28), (3, 71), (4, 150), (5, 49)]
```

- Verdict: second AI audit: no gap found in the proved statements summarized by Section 22; one carried ERROR
  (C1495 presented as the open classical part; it is false, F362), annotated in place. No status changed.
- A later pass should look at: Sections 13 to 21 (start at 21, backwards); in 21.5 the sentence 'the coordinate
  version of the remaining statement fails (F354)' is the conclusion withdrawn after run 138 and 21.6 still names
  C1493c: check and annotate. R708 (iii) (halving sketch) has no audit.


## Pass 14 (Section 21), 2026-12-14 (second AI audit, run 215, second unit; checklist row 26c-43c-r215b)

- Audited blob of the proof file: 191598f327 (HEAD 8ec3177), Section 21, lines 479 to 503.
- Scope: Section 21 read completely against milestone Section 523 (with the auditor notes of runs 137, 206), the
  registry row R698 (i) to (iii), OPEN_PROBLEMS rounds 1652 to 1663, and the checklist verdicts of runs 135 to
  138, 206. NOT reread: milestone Sections 520 to 522, 524 to 528; 21.1 (R686, R687) and 21.4 (R701, F353) were
  only compared with the recorded verdicts, not rederived.
- Findings by subsection:
  - 21.1: OK as a summary (run 135; external theorems not opened, as stated).
  - 21.2: OK. Rederived: for symmetric T, T(x,x,y,z) = sum_a x_a T[a,a,y,z] (cross terms cancel), so symmetry in
    (x, y, z) is T[aabc] = T[abbc] for all a, b, c, i.e. the entry depends only on the support; coordinates
    D, C, Q, L = supports of size 4, 3, 2, 1, in bijection with the monomials x_S / 2^(j+1), |S| + j = 4. The second
    displayed condition follows from the first (Phi(x,x,y) = Phi(y,x,x)) and, tested over all vectors, is also
    equivalent to it. Remark only.
  - 21.3: OK (m <= r + C(r,2) + 2r; (iii) conditional on Lampert, as the section says).
  - 21.4: OK as a summary (run 137).
  - 21.5: R702, R703, R704 summaries OK (runs 137, 138). Carried ERROR: last sentence (F354), withdrawn after run
    138; the author's own correction is in 22.1 and milestone 535.1 but was not carried back here. Annotated.
  - 21.6: MINOR (C1493c = C1493d). The implication 'C1493c gives the degree-4 case with C1490 (a)' is the chain
    C1493c -> C1492 (R698, R702, R704 and the coset step) -> C1490 (b) in degree 4 -> C1373 in degree 4 (R686 to
    R693); its links were audited in runs 135 to 138 and 206; not rederived as a whole in this pass.
  - Table: MINOR, out of date.
- Test: python3 audits/scripts/audit_writeup21_pass1.py (1 s). Output:

```
 N=3: unknowns 15, rank of (1) 8, solution dimension 7, supports of size <= 4: 7, support-only forms satisfy (1): True, rank of (1)+(2) 8, rank of (2) alone 8
 N=4: unknowns 35, rank of (1) 20, solution dimension 15, supports of size <= 4: 15, support-only forms satisfy (1): True, rank of (1)+(2) 20, rank of (2) alone 20
 N=5: unknowns 70, rank of (1) 40, solution dimension 30, supports of size <= 4: 30, support-only forms satisfy (1): True, rank of (1)+(2) 40, rank of (2) alone 40
```

- Verdict: second AI audit: no gap found in the proved statements summarized by Section 21; one carried ERROR
  (F354 presented as a refutation), annotated in place. No status changed.
- A later pass should look at: Sections 13 to 20 (start at 20, backwards). R697 (ii) is still unaudited.


## Pass 15 (Section 20), 2026-12-14 (second AI audit, run 216; checklist row 26c-43c-r216)

- Audited blob of the proof file: 99111c36b8 (HEAD ae3a164), Section 20, lines 462 to 476.
- Scope: Section 20 read completely against the registry rows R685 to R694 and the checklist verdicts of runs
  135, 136, 140. NOT reread: milestone Sections 509 to 518. NOT opened: every external theorem named in the
  section. The end-to-end K_5 check of R694 was not re-run (run 136 re-ran it).
- Findings by subsection:
  - 20.1: OK. Rederived without reading the source. One mode: bias = E over the first k - 2 arguments of
    2^(-rank M); a column basis of M has rank M columns, each kept with probability q, so
    E_S 2^(-rank M_S) <= (1 - q/2)^(rank M) = 2^(-a' rank M), a' = log2(1/(1 - q/2)) <= 1; Jensen (t -> t^a' is
    concave) gives E_S bias <= bias^a'; the bias is symmetric in the modes. k independent (q/k)-random sets
    S_1, ..., S_k give exponent a^k; the union has density 1 - (1 - q/k)^k <= q, so a q-random S can be coupled
    to contain it, and the bias does not decrease when a mode is restricted, so
    bias(T; S^k) <= bias(T; S_1 x ... x S_k). Tested exactly (96 cases).
  - 20.2: OK as a summary (run 135). The reduction 'equivalent to its bounded-analytic-rank part' rests on the
    cited theorems, as stated.
  - 20.3: OK. Rederived: each coordinate of A_t contributes a factor of modulus at most exp(-4 p / M^2)
    (1 - cos(2 pi / M) >= 8 / M^2, p <= 1/2), planted and null characters agree when E(K) misses A_t (probability
    of meeting at most abs(A_t) C(k,2)/C(n,2)), split at abs(A_t) = n, TV <= (1/2) sum over t != 0. MINOR (1): the
    exponent in the registry is c p n/(2 M^2) with c = 4; the write-up drops the 2, correct with c = 2.
    MINOR (2): TV versus advantage for test functions in [-1, 1] (factor 2; accepted in R691 (i), not carried).
    Degree range n^(1/2 - delta - eps) checked: needs M k^2/n -> 0 and M^2 = o(n / log n), both hold.
  - 20.4: OK. Rederived: L_h = A D_h + D_h A + D_(Ah); principal blocks on supp(Ah) cap supp(h) and on
    supp(Ah) minus supp(h) are identity matrices, so rank L_h >= wt(Ah)/2; Ah uniform on the column space;
    information set; c0 = 0.2284. Upper bound: 6 slices per hyperbolic piece, rank(A)/2 pieces. Low rank M:
    pieces w w^T (i^(W^2) depends on W mod 2) and u v^T + v u^T ((-1)^(UV)), remainder a classical linear phase;
    rank(M) + 1 parities; R688 with M = 2. All steps follow. MINOR wording only.
  - 20.5: OK. The L/8 part: the third derivative in one coordinate is e(4 c / 8) = (-1)^c, diagonal form.
  - 20.6 and status line: out of date, annotated (run 136 audited R691 to R694; C1490 (b) = Tao-Ziegler
    Theorem 1.20 per run 140, AI web read, human confirmation pending). Citation doubt, UNVERIFIED: the auditor
    recalls that the abstract of arXiv 1212.3849 says 'any fixed prime p >= 2', against 'p > 2' in 20.6 and
    LITERATURE.md round 1653; the page could not be opened in this run (fetch refused). Run 136 raised the same
    question. Needs a human look; no proved statement depends on it.
- Test: python3 audits/scripts/audit_writeup20_pass1.py (1 s). Output:

```
(a) inheritance and one-mode lemma: cases 96, failures 0, smallest slack 0.0000
(b) LINEAR-MOD per frequency (c = 4): cases 198, failures 0, max ratio 0.750; TV <= half sum: failures 0
(c),(d) third derivative of e(C/2 + Q/4 + L/8) equals (-1)^(T_C + T_Q + T_L): 8 phases, mismatches 0
(c) c0 = 0.2284; graphs 81, failures of c0 rank A <= arank(T_Q) <= 3 rank A: 0; arank/rank in [0.467, 1.481]; rank L_h >= wt(Ah)/2 failures 0
```

  (Slack 0 in (a) is attained at q = 1 in the one-mode lemma, where a' = 1.)
- Verdict: second AI audit: no gap found in the proved statements summarized by Section 20; no ERROR; three
  MINOR; status line and 20.6 out of date, annotated in place. No status changed.
- A later pass should look at: Sections 13 to 19 (start at 19, backwards). R697 (ii) is still unaudited. The
  abstract of arXiv 1212.3849 (human).

## Pass 16 (Section 19), 2026-12-14 (second AI audit, run 216, second unit; checklist row 26c-43c-r216b)

- Audited blob of the proof file: 5fd1d0b0ce (HEAD 3cc5632), Section 19, lines 439 to 460.
- Scope: Section 19 read completely against the registry rows R675 to R684 and the checklist verdicts of runs
  126 to 135. NOT reread: milestone Sections 499 to 508, C1458_PROOF_CLAUDE.md, SGEN_MULTIPARTITE_CLAUDE.md,
  DET_FORM_CLAUDE.md; 19.1 was compared with checklist rows only. External theorems not opened.
- Findings by subsection:
  - 19.1: OK as a summary. MINOR: wording 'passed'; run 131 point R4 closed in run 132; the request of run 133
    (SGEN Section 12 at p < 1/2) is not mentioned.
  - 19.2: OK. alpha = log2(1/(1 - q/6)) is the case k = 3 of 20.1 (rederived in Pass 15).
  - 19.3: OK. Checked the logic of each row: null large rank (R680 with R623 (i), exponent alpha^3/4); bounded
    arank (U3^8 = bias(T) because the third derivative of a cubic is the constant T; Samorodnitsky; Kaufman-Lovett;
    then LOW-R3); planted reduction (R679 on U_K, Jensen over K since alpha^3 <= 1); kernel (subtensor of high
    slice rank on a bounded coordinate set R; if E(K) misses R then bias(T; U_K^3) <= bias(T; R^3) by
    monotonicity; P(E(K) meets R) <= abs(R) C(k,2)/C(n,2)). MINOR: Lampert's bound has additive terms (run 135).
    Audit column out of date (run 135 audited R683, R684).
  - 19.4: OK. 19.5: one item out of date.
- Test: python3 audits/scripts/audit_writeup19_pass1.py (1 s). Output:

```
K_4 (N = 6), k = 2, 3: {'chain': 198, 'fail': 0, 'kern': 240, 'kfail': 0, 'u3': 6, 'u3fail': 0}
K_5 (N = 10), k = 2: {'chain': 44, 'fail': 0, 'kern': 0, 'kfail': 0, 'u3': 0, 'u3fail': 0}
```

  (chain: null and per-K planted inequalities; kern: kernel inequality for every 3-set R and the monotonicity
  step; u3: U3^8 = bias(T) with one random base point per (h, g, k), exact because the derivative is constant.)
- Verdict: second AI audit: no gap found in the proved statements summarized by Section 19; no ERROR; two MINOR;
  out-of-date audit column annotated. No status changed.
- A later pass should look at: Sections 13 to 18 (start at 18, backwards). R697 (ii) is still unaudited.


## Pass 17 (Sections 18 and 17), 2026-12-14 (second AI audit, run 217; checklist row 26c-43c-r217)

- Audited blob of the proof file: 1f7970270c (HEAD 4e21366), Sections 17 and 18, lines 410 to 436.
- Scope: both sections read completely against the registry rows R656 to R674, SGEN_MULTIPARTITE_CLAUDE.md
  Section 18 with its run 133 revision (R9 to R11), and the checklist verdicts of runs 131 to 133, 204, 205.
  NOT reread: milestone Sections 479 to 498, SGEN Sections 12 to 17, SPARSE_VDC_CLAUDE.md; 17.1, 17.2, 18.1 were
  compared with checklist rows only. External theorems (Adiprasito-Kazhdan-Ziegler, Cohen-Moshkovitz, Lampert)
  not opened. Author tables of R669, R672 to R674 not rerun.
- Findings by subsection:
  - 17.1: OK as history; at that state OPEN GAP for s >= 7 (run 131), closed later (run 132). Masked small ball
    is immediate. The run 133 request (SGEN Section 12 at p < 1/2, one end-to-end pass) has no checklist row.
  - 17.2: OK as history; 'no gap is known' out of date.
  - 17.3: OK. Rederived: pencil formula (Fourier over z); single slice B(S) = 1/2 + 2^(-r-1); R659 (d_v in
    {0,1,2}, a <= r, a + b <= 2r - a, loss <= a g(2) + (2r - 2a) g(1), linear in a, endpoints r g(1) <= f(r) and
    r g(2) <= 2 f(r)); (I2) in W-form: sum_g (a - a(S - g)) <= a iff prod_g P(W_(-g) = 0) <= P(W = 0)^(k-1); k = 2:
    P(W1 = 0) P(W2 = 0) = (1 + b1)(1 + b2)/4 <= (1 + b1 + b2 + b12)/4 iff b12 >= b1 b2 iff rank(M1 + M2) <=
    rank M1 + rank M2; disjoint supermultiplicativity by the same subadditivity inside the pencil average.
  - 17.4: out of date (SGEN audited; C1471 implied by R679).
  - 18.1: OK as a summary of rows 26c-47, 26c-47b. MINOR: R4 is the gap, not a constant repair. Dependency list
    out of date (R622, R640, R646 audited before round 1625; DET-FORM in run 133).
  - 18.2: carried ERROR (wording; run 133 R11): the bound is for x_1, not c_s, and is exp(-Theta(s^2 log s)), not
    quasi-polynomial; R9 exponent not carried. Arithmetic of the recursion and of the closed bound: OK (ratio
    at most 0.3483 for s = 6..24). New: the optimal recursion itself has log2(1/x_1) >= s^2 log2 s from s = 16.
  - 18.3: carried ERROR in data (run 205 G1): min chat at N = 4 is at most 0.4456 (cyclic form), not 0.6 to 0.7.
    Equivalence C1458 / C1480 rederived (both directions; Jensen for the exponent 1/C; additive terms of Lampert
    give a constant factor, MINOR). Greedy witness lemma, F349: OK.
  - 18.4: out of date.
- Test: python3 audits/scripts/audit_writeup17_18_pass1.py (2 s). Output:

```
T1 pencil formula, all S: cases 672 fail 0
T2a single-slice closed form: cases 768 fail 0
T2b n = 3: nonzero M 511, d_v outside [0,2]: 0, coloop counts violated: 0, C1478 violations: 0, max ratio 3.000000
T2b n = 4: nonzero M 65535, d_v outside [0,2]: 0, coloop counts violated: 0, C1478 violations: 0, max ratio 3.000000
T2c endpoint inequalities r = 1..400: violations 0 equality at [('g1', 1), ('g2', 2)]
T3 k = 2, n = 2, families 256: (I2) violations 0 (max ratio 1.0), identity failures 0, disjoint supermult. violations 0, overlapping log-supermod. violations 0
T3 k = 2, n = 3, families 400: (I2) violations 0 (max ratio 1.0), identity failures 0, disjoint supermult. violations 0, overlapping log-supermod. violations 0
T3 k = 3, n = 3, families 400: (I2) violations 0 (max ratio 1.0), identity failures 0, disjoint supermult. violations 0, overlapping log-supermod. violations 90
T3 k = 4, n = 3, families 200: (I2) violations 0 (max ratio 0.9375), identity failures 0, disjoint supermult. violations 0, overlapping log-supermod. violations 238
T3 k = 3, n = 4, families 100: (I2) violations 0 (max ratio 0.9203798392987582), identity failures 0, disjoint supermult. violations 0, overlapping log-supermod. violations 6
T4 recursion vs bound, s = 6..24, q in {1, 1/2, 1/10, 1/100}: max ratio log2(1/x_1)/bound = 0.3483
   (s, log2(1/x_1), bound, log2(1/x_1)/(s^2 log2 s)) at q = 1: [(6, 4.0, 39.5, 0.043), (7, 33.9, 116.9, 0.246), (8, 79.4, 245.2, 0.413), (10, 220.5, 679.5, 0.664), (12, 433.6, 1380.8, 0.84), (14, 724.1, 2376.3, 0.97), (16, 1096.4, 3687.2, 1.071), (20, 2100.9, 7321.8, 1.215), (24, 3472.0, 12394.5, 1.315)]
T5 subspace counts of F2^n, n = 1..4: [2, 5, 16, 67] (expected 2, 5, 16, 67)
   srk(diagonal, N = 3, 4) = 3 4 ; srk(all-ones, N = 4) = 1 , nw(all-ones, N = 5) = 5
   cyclic form x0 y1 z2 + x1 y2 z0 + x2 y0 z1: srk = 3 , srk of proper restrictions: [0] , chat(1/2) = 0.4456, chat(1/3) = 0.4278
   N = 3, 289 nonzero random forms: deletion/monotonicity violations 0, ark <= srk violations 0, greedy violations 0, min chat(1/2) in sample 0.7449 (srk 1)
   N = 4, 30 nonzero random forms: deletion/monotonicity violations 0, ark <= srk violations 0, greedy violations 0, min chat(1/2) in sample 0.7449 (srk 1)
```

  (T1: B(S) by enumeration of x, y, z against the pencil average, all S. T2: closed form; all n x n matrices for
  n = 3, 4; endpoint inequalities. T3: exact pi(A) for all A; k = 2, n = 2 exhaustive, the rest random; the
  overlapping log-supermodularity failures reproduce F344. T4: log-domain recursion with the largest admissible
  c_j. T5: exact slice rank as min over subspaces X, Y of codim X + codim Y + rank of the functionals T(x, y, .);
  the sample minimum 0.7449 is the monomial, the cyclic form is entered by hand.)
- Verdict: second AI audit: no gap found in the proved statements summarized by Sections 17 and 18; two carried
  ERRORs (18.2 wording of the constant, 18.3 sample constant), annotated in place; no status changed.
- A later pass should look at: Sections 13 to 16 (start at 16, backwards). SGEN Section 12 at p < 1/2 end to end
  (asked by run 133, never done). R697 (ii) is still unaudited.


## Pass 18 (Section 16), 2026-12-14 (second AI audit, run 217, second unit; checklist row 26c-43c-r217b)

- Audited blob of the proof file: 9fb7b5130d (HEAD 47c754c), Section 16, lines 392 to 406.
- Scope: Section 16 read completely against the registry rows R647 to R655 and the checklist verdicts of runs 131
  and 204. NOT reread: milestone Sections 469 to 478, SGEN_MULTIPARTITE_CLAUDE.md. NOT rederived in this pass: the
  peeling proofs R648, R650, R651 (16.3, 16.4) and F335, F336 (16.1); they were compared with rows 26c-42-r131 and
  26c-47 only. Author searches (R649, R655) not rerun.
- Findings by subsection:
  - 16.1: not checked beyond the registry (history).
  - 16.2: OK. Top degree only on transversals (C(s,2) - sum C(n_i,2)); the quadratic part of D-2 derivatives of a
    degree-D polynomial comes from degree-D monomials only, each contributing the permanent = determinant over F2.
  - 16.3: OK as a summary. 16.4: OK as a summary; Laplace along the last row; chi != 0 because j0 lies in Delta and
    outside {i, l, k}. 'Every s': OPEN GAP for s >= 7 at that state (run 131), closed later (run 132).
  - 16.5: OK, conditional on C1478. Supermartingale step rederived (convexity on [0, 3]).
  - 16.6: out of date.
- Test: python3 audits/scripts/audit_writeup16_pass1.py (105 s, almost all in U4). Output:

```
U1 s = 4, m = 2: coefficients 72 (nonzero 20), failures 0
U1 s = 4, m = 3: coefficients 24 (nonzero 9), failures 0
U1 s = 5, m = 2: coefficients 24 (nonzero 8), failures 0
U2 occupancy patterns 8774, top degree off transversals: 0
U3 Laplace identity over F2: cases 3000 failures 0
U3 NONDEGENERACY s = 5: Delta sets 255, forms never nonzero in 400 random evaluations: 0, least frequency 0.240
U4 N = 10000, q = 0.50: largest lambda_N with lambda_(qN) <= 1 is 5.566e-02 = q^4.167
U4 N = 10000, q = 0.20: largest lambda_N with lambda_(qN) <= 1 is 3.370e-03 = q^3.537
U4 N = 10000, q = 0.05: largest lambda_N with lambda_(qN) <= 1 is 5.202e-05 = q^3.293
U4 N = 100000, q = 0.50: largest lambda_N with lambda_(qN) <= 1 is 5.570e-02 = q^4.166
U4 N = 100000, q = 0.20: largest lambda_N with lambda_(qN) <= 1 is 3.377e-03 = q^3.536
U4 N = 100000, q = 0.05: largest lambda_N with lambda_(qN) <= 1 is 5.254e-05 = q^3.289
```

- Verdict: second AI audit: no gap found in the statements summarized by Section 16 within the scope above; no
  ERROR; out-of-date sentences annotated. No status changed.
- A later pass should look at: Sections 13 to 15 (start at 15, backwards); a from-scratch rederivation of the
  s = 4 peeling (R648) as write-up text has not been done by any pass.

## Pass 19 (Section 15), 2026-12-14 (second AI audit, run 218; checklist row 26c-43c-r218)

- Audited file: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md, blob b30f525fd6 (before this pass), HEAD 83115f9.
- Scope: Section 15 (15.1 to 15.5), read completely, compared with proofs/S6_CHAIN_CLAUDE.md Sections 7, 9, 10, 11
  and its Auditor revision (run 130), milestone Sections 466 (R644) and 467 (R645), registry rows R642 to R646, and
  checklist rows 26c-42-r129, 26c-46, 26c-42-r130b, 26c-5zzg. NOT reread: S6 Sections 1 to 6 and 8, milestone
  Sections 459 to 465 and 468; the chain of 15.2 was not rederived (rows of runs 129, 130 only). Author scripts not
  rerun.
- Findings by subsection:
  - 15.1: OK. Agrees with R645 (null, p in (0.08, 1/2]) and R646 (planted, k <= (1 - eps) n). Conditional on R574
    (degree 9), R575, R622, R633, R643 as registered; later status noted.
  - 15.2: OK as a summary. MINOR (a): 'four nested processes' lists five steps (7.1 to 7.5). MINOR (b): 'typical
    types fail' wording. MINOR (c): the range p > 0.08 is not forced by the 31 types. S6 Section 10 item 3 uses
    beta_gamma = 0.08 with classes of at most 1.1 |C1|/31 = 0.0355 |C1|; a Delta in C1 with
    |Delta| > 1.1 |C1|/31 + 30 gamma m meets two classes in gamma m points each, and R643 needs only beta_gamma < p,
    so any beta_gamma in (0.036, p) serves and the argument as written covers p > 0.036. The value 0.08 > 0.071 =
    2 (1.1)/31 carries the factor 2 of F334, which comes from the halved set 'D1 and delta' of 7.4 (run 130 note
    (3) already said that 0.04 suffices there when type counts are controlled inside delta). Checked at the level
    of this arithmetic only. No consequence after R657 (17.1).
    TYPE lemma (R642 (2)) rechecked exhaustively: det[e_i, e_k1, e_j, e_0, v, w] = 2 x 2 minor of (v, w) on the two
    remaining coordinates of S5; nonzero for some (i, j, k1) iff v|S5, w|S5 are nonzero and distinct.
  - 15.3: OK. Hostile points checked: (1) the top degree is counted in free cross edges after conditioning the
    edges inside the parts, so 'top degree' is D = floor(s/2) ceil(s/2) in the bipartite route and C(s,2) in the
    multipartite one; both counts drop strictly when one vertex is lost. (2) The edges inside V - K are untouched
    by the planting, so the conditioned problem has the null law there. (3) The bound must depend only on the
    degree-D part: true for SPARSE-VDC (quadratic part of D - 2 derivatives). Tested (T4).
  - 15.4: OK. DELETION rederived: restricting x to S costs 2^(-(N - |S|)), and an N x N slice has rank at most the
    rank of its S x S block plus 2 (N - |S|); total 3 per coordinate. BOOTSTRAP: Jensen for t -> t^(c0^k) needs
    c0 <= 1 (true by MONOTONE) and uses the hypothesis only for restrictions of T; monotonicity of f_T in q covers
    the rates between powers of q0. Tested (T3).
  - 15.5: out of date; annotated.
- Test: python3 audits/scripts/audit_writeup15_pass1.py (1.2 s). Output:

```
T1 TYPE lemma: 4096 pairs (v,w), failures 0 | det != 2x2 minor on the two remaining coordinates: 0 | pairs with a nonzero cofactor: 3720 (= 64*64*(31*30)/(32*32) = 3720 )
T2 thresholds: largest type class fraction 1.1/31 = 0.0355; a set Delta of fraction beta has a second class with at least (beta - 1.1/31)/30 of C1: beta = 0.08 -> 0.00148, beta = 0.04 -> 0.00015
   p = 0.500  beta=0.08: D(beta,p)=0.41438; beta=0.04: D(beta,p)=0.52520
   p = 0.200  beta=0.08: D(beta,p)=0.05528; beta=0.04: D(beta,p)=0.11065
   p = 0.100  beta=0.08: D(beta,p)=0.00237; beta=0.04: D(beta,p)=0.02531
   p = 0.081  beta=0.08: D(beta,p)=0.00001; beta=0.04: D(beta,p)=0.01368
   p = 0.050  beta=0.08: not < p; beta=0.04: D(beta,p)=0.00113
   p = 0.040  beta=0.08: not < p; beta=0.04: not < p
   quantitative TWO-TYPES (intersection profiles, t = 3, 4, class size <= 4): 1053 cases, failures 0
T3 R644: {'forms': 100, 'mono': 0, 'dele': 0, 'tower': 0, 'boot': 0, 'boot_cases': 99, 'del_sharp': 0} | min of arank^(q0^2)/(c0^2 arank) = 1.0019 (must be >= 1)
   monomial at q=0.9: 0.6994 (registry 0.699); diagonal: 0.8860 (registry 0.886)
T4 PLANTED-REDUCTION: 32 instances (s = 4, 5, 6), failures 0
   s=4 |L|=2 |R|=2 |K|=1 D=4: top parts equal True; max degree of the difference 2 < D; derivative check True
   s=4 |L|=2 |R|=3 |K|=2 D=4: top parts equal True; max degree of the difference 1 < D; derivative check True
   s=4 |L|=3 |R|=3 |K|=2 D=4: top parts equal True; max degree of the difference 1 < D; derivative check True
   s=5 |L|=2 |R|=3 |K|=2 D=6: top parts equal True; max degree of the difference 2 < D; derivative check True
   s=5 |L|=3 |R|=3 |K|=1 D=6: top parts equal True; max degree of the difference 4 < D; derivative check True
   s=6 |L|=3 |R|=3 |K|=2 D=9: top parts equal True; max degree of the difference 4 < D; derivative check True
   s=6 |L|=3 |R|=4 |K|=2 D=9: top parts equal True; max degree of the difference 4 < D; derivative check None
   s=6 |L|=3 |R|=3 |K|=3 D=9: top parts equal True; max degree of the difference 6 < D; derivative check True
   bound of R646: floor((s-1)/2) ceil((s-1)/2) < floor(s/2) ceil(s/2) for s = 2..40: True | multipartite: C(s-1,2) < C(s,2): True
```

- Verdict: second AI audit: no gap found in the statements summarized by Section 15 within the scope above; no
  ERROR; three MINOR; 15.5 out of date, annotated. No status changed.
- A later pass should look at: Sections 13 and 14 (14 next); whether the S6 chain really runs for p in
  (0.036, 0.08] with beta_gamma just above 1.1/31 (only the threshold arithmetic was checked; moot after R657).

## Pass 20 (Section 14), 2026-12-14 (second AI audit, run 218, second unit; checklist row 26c-43c-r218b)

- Audited file: proofs/WRITEUP_LOWDEG_PLANTED_CLAUDE.md, blob 1c9c2aa32c (before this pass), HEAD 93c04c5.
- Scope: Section 14 (14.1 to 14.5), read completely, compared with registry rows R626 to R635, milestone Section 449
  and its run 127 note, the planted statements of S4_CHAIN_CLAUDE.md (Step 9) and S5_CHAIN_CLAUDE.md (Section 9),
  checklist rows 26c-42-r127, r127b, r128, r128b, 26c-44, 26c-45. NOT reread: milestone Sections 450 to 458, the S4
  and S5 documents. 14.3 not rederived. F325 to F332 not checked. Author scripts not rerun.
- Findings by subsection:
  - 14.1 BLOCK-ARANK: OK. Rederived: for u_z = 1 the matrix M_u is the bordered [[0, A], [A^T, 0]] of rank 2 rho
    (probability 1/2, value 4^(-rho)); for u_z = 0 it is a border of rank 2 or 0, zero iff A u_Y = 0 and
    A^T u_X = 0 (probability 4^(-rho)); total 1/8 + (7/8) 4^(-rho). Restricted: z in S with probability q, so
    E_S = 1 - (7/8) q (1 - E 4^(-rank A[X_S, Y_S])), and 1 - E 4^(-rank) >= (3/4) P(some matching edge survives).
    Hostile point: a nonsingular rho x rho submatrix has a permutation of ones, but the surviving edges of it need
    not give rank equal to their number (example [[1,1,0],[1,1,1],[0,1,1]], edges 1, 2 give the all-ones 2 x 2
    block); the proof uses only rank >= 1, which is correct.
    Interface: two conventions of analytic rank are in use (cubic polynomial via its symmetric form; trilinear
    form with three slots on one index set). They agree when T is the symmetric form of the cubic; the monomial
    values differ (1 - 21 q^3/32 against 1 - q^3/4). Annotated.
  - 14.1 BIASED-ARANK: OK. Posterior theta = (q/4)/(1 - 3q/4) rederived; the identity holds for every trilinear
    form (the remark that w_v does not involve x1_v, y1_v is not needed).
  - 14.2: MINOR, planted range |K| <= n/8 not stated.
  - 14.3: OK as a summary at the level of rows 26c-42-r128, 26c-45.
  - 14.4: OK; DET-FORM s = 6 retested.
  - 14.5: out of date; carries the open gap of run 127 on 'C1458 settles the cubic case'.
- Test: python3 audits/scripts/audit_writeup14_pass1.py (0.4 s). Output:

```
U1 BLOCK-ARANK (i): blocks 30 failures 0
U2 BLOCK-ARANK (ii): cases 60 identity failures 0 | bound failures 0
   two disjoint blocks: E_S factorizes: True
U3 C1459 on blocks: min over q in 0.001..0.700, rho in 2..400 and rho = infinity of g(rho)/(kappa(q) arank) = 1.0132 at rho = 2, q = 0.700 (registry 1.0132)
   q = 0.70: min ratio 1.0132 (rho = 2)
   q = 0.71: min ratio 1.0058 (rho = 2)
   q = 0.72: min ratio 0.9982 (rho = 2)
   q = 0.73: min ratio 0.9904 (rho = 2)
   q = 0.75: min ratio 0.9739 (rho = 2)
   q = 0.80: min ratio 0.9163 (rho = 3)
   q = 0.90: min ratio 0.7047 (rho = -1)
U4 BIASED-ARANK: cases 36 (symmetric zero-diagonal and general trilinear forms, N = 3, 4), identity failures 0 | upper-bound failures 0
   monomial x1 y2 z3 as a cubic: E_S 2^(-arank_S) = 1 - 21 q^3/32: True
U5 DET-FORM s = 6 (R633): coefficients 424 (nonzero 96) failures 0
```

- Verdict: second AI audit: no gap found in the statements summarized by Section 14 within the scope above; no new
  ERROR; one MINOR; 14.5 out of date, annotated. No status changed.
- A later pass should look at: Section 13 (last unaudited section of the write-up; 13.3 carries the open gap of
  run 127); a from-scratch rederivation of the S5 row-span argument as write-up text has not been done.

## Pass 21 (Section 13), 2026-12-14 (second AI audit, run 219; checklist row 26c-43c-r219)

- Audited blob: d26b8702f6 (before the auditor notes of this pass), HEAD 15854ec.
- Scope: Section 13 (13.1 to 13.4), read completely, compared with registry rows R617 to R625, F314 to F322
  (titles), OPEN_PROBLEMS rounds 1579 to 1584 and 1638, checklist rows 26c-42-r126, 26c-42-r127, 26c-50,
  26c-42-r135. NOT reread: milestone Sections 439 to 448. FIVE-FLAT, CROSS-SUPPORT, R618 (ii) compared with the
  verdicts only. Monte Carlo of R617, R621 and the search of R625 not rerun.
- Findings by subsection:
  - 13.1 R618: OK (summary matches the row). Bound (i) retested exactly on all 3 x 3 patterns.
  - 13.1 R619: MINOR / carried correction: 'an echelon count proves C1452 for p > 0.293'; the echelon step was
    false as written and repaired in run 126 (pivot columns). Threshold: 2 log2(1/(1-p)) > 1 iff p > 1 - 2^(-1/2). OK.
  - 13.1 R620: OK. Column bound rederived: for a fixed target v, P(Xk = v) <= P(X' k = v') with X' r independent
    rows; given the non-pivot coordinates of k the r pivot coordinates are determined, probability <= (1-beta)^r
    for beta <= 1/2; union over the ball. Tested on all X up to 3 x 4.
  - 13.1 Conclusion: OK as a statement of what the chain gives; AI audits only. Annotated.
  - 13.1 R621: 0.23 at m = 24 matches the row (0.232 and 0.228).
  - 13.2: OK at the level of run 126. AFFINE-EXP-MOMENT identity and bound retested.
  - 13.3 RESTRICTED-ARANK: OK. Exponent 4 rederived from SPARSE-VDC (d = 3) and Cauchy-Schwarz; identity
    E_h 2^(-rank M_h[S,S]) = 2^(-arank_S) and the inequality tested exactly. MINOR: q = 2p and the convention
    not stated. Planted case tested on K_4 with K a triangle (max ratio 0.92, so the inequality is not slack).
  - 13.3 DIAGONAL-EXACT: OK; 2^(-a1) = 22/64 (pairs x, y in F2^3 linearly dependent); exact for m = 1, 2.
  - 13.3 C1458 sentence: OPEN GAP of run 127 stands for this route (already annotated); superseded by R683.
  - 13.4: out of date. Annotated.
- Test: python3 audits/scripts/audit_writeup13_pass1.py (0.4 s). Output:

```
T1 identity E_h 2^-rank M_h[S,S] = 2^-arank_S: 40 cases, no exception
T3 DIAGONAL-EXACT m = 1, 2 exact; a1 = 1.5406; (21/32)/ln 2 = 0.9468; /a1 = 0.6146; ratio at q = 1/2: 0.0802
T6 AFFINE-EXP-MOMENT identity and bound: 40 families, no exception
T4 BILINEAR-LIGHT column bound: 43500 cases (all X up to 3 x 4), no exception
T5 MASKED-RANDOM-RANK (i): 15360 cases (all 3 x 3 patterns), 1852 with bound < 1, no exception
T2 |bias_p P|^4 <= E_S 2^-arank_S: 180 (P, p) pairs, N = 5, 6, max lhs/rhs = 0.4061
T2b planted (K_4, K a triangle): 180 pairs, max lhs/rhs = 0.9205
```

- Verdict: second AI audit: no gap found in the statements summarized by Section 13 within the scope above; no new
  ERROR; one MINOR; one carried correction and 13.4 out of date, annotated. No status changed.
- A later pass should look at: nothing specific in Section 13; row 26c-43c is closed (every section has one pass).
  A from-scratch test of FIVE-FLAT by finite differences has not been repeated by the auditor since run 126.

