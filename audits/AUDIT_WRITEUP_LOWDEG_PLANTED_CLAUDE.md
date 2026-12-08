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
