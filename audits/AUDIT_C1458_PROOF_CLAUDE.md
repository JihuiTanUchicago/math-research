# Audit of proofs/C1458_PROOF_CLAUDE.md (R679, R680)

## Pass 1: 2026-12-09, audit run 134

Audited commit of the file: af51258 (round 1639). Scope: whole file, 86 lines, Sections 1 to 9, read line by line and
rederived; registry rows R679, R680; MILESTONE_B_FILTERS_CLAUDE.md Sections 503, 504. Interface checked: R623 (i)
(Section 446.1, audited in run 126) and the definition of rho_3 (Section 396.4).

Findings by statement.
- Section 1 (bias, arank): OK. bias = E_x 2^(-rank M_x[Z', Y']) = E (-1)^T (T0, exact).
- Section 2 ONE-MODE LEMMA: OK. rank M_x[W, .] >= abs(W meet R_x); E_W 2^(-Bin(r, q1)) = (1 - q1/2)^r; a <= 1 because
  1 - q1/2 >= 1/2; Jensen in the right direction (concave). Valid for arbitrary domains, hence also when the other
  modes are already restricted (T1: 1392 exact cases over the three modes, adversarial forms included).
- Section 3 MONOTONICITY and factor 2: OK (T2: 621 cases). 'at most 3 per coordinate' follows.
- Section 4 Theorem: OK. Chain (i) checked term by term (t -> t^a increasing and concave); coupling (ii): p0 <= q by
  the union bound, marginal of S is q-random, independence across coordinates; (iii) direction correct (smaller
  domain, larger bias). T3 (183 cases, exact E_S), T3b (intermediate quantity, N = 3), T3c (constants).
- Section 5: OK. MINOR C1: the constant 2 in the rho_3 form needs Cauchy-Schwarz with rho_3 = E 2^(-rank/2);
  added. T4, T4b (45 cases each, cubics with lower-degree parts).
- Section 6 planted: OK. The trilinear form of P with the coordinates of E(K) set to 1 is T restricted to the
  complement (monomials meeting E(K) drop in degree). T4c (135 cases).
- Section 7 (a): GAP in a citation (C2). The 'external linear equivalence' of analytic and partition/slice rank
  over F2 is not covered by Cohen-Moshkovitz, whose Theorem 1 has GR <= C AR only for F != F2 (quote obtained from
  the ar5iv copy of arXiv 2102.04657 in this run). AKZ and Lampert not checked. Affects only the C1480 corollary
  (Sections 493, 503.4), not R679, R680, R681.
- Section 8: author's scripts r1638_onemode.py, r1639_cubicbias.py re-run: 0 failures (0.6 s, 0.4 s).

Tests.
$ python3 audits/scripts/audit_c1458_r679_r682.py
T0 bias = E(-1)^T = E_x 2^(-rank M_x[Z,Y])                 cases     20  failures 0
T1 one-mode lemma, 3 modes, other modes full/restricted    cases   1392  failures 0
T2 bias <= bias after removal <= 2 bias                    cases    621  failures 0
T3 theorem E_S bias_S <= bias^(alpha^3)                    cases    183  failures 0
T3b E_S bias_S <= E bias(X1,Y1,Z1) <= bias^(a^3), N = 3    cases    102  failures 0
T3c coupling: p0 <= q, marginal q, alpha >= q/(6 ln 2)     cases   1000  failures 0
T4 null: |bias_p P|^4 <= E_S bias_S <= bias(T)^(alpha^3)   cases     45  failures 0
T4b |bias_p P|^2 <= rho_3, rho_3^2 <= E_S bias_S           cases     45  failures 0
T4c planted (coordinates E set to 1), loss 3|E|            cases    135  failures 0
T5 U3^8 = bias(T) = 2^(-arank T), cubics N = 4             cases      6  failures 0
T6 R682 (i): E_(K,S) <= (E_K bias(T; U_K^3))^(alpha^3)     cases     32  failures 0
T6b R682 (ii): E_K1 bias(N,N,U_K1) <= bias^(1/2) + 2 rho^2 cases     32  failures 0
total failures: 0

Verdict: R679, R680: second AI audit: no gap found. Citation of srk <= C ark over F2: second AI audit: OPEN GAP
(source covering F2 to be confirmed). Not an independent human review.

## Pass of 2026-12-09, audit run 135: Section 10 (planted argument, R684)

Audited text: proofs/C1458_PROOF_CLAUDE.md as of commit aae9a47, Section 10 only (Sections 1 to 9: run 134).
Findings: 10.1 OK (accepts run 134). 10.2 (i) OK (run 134, T6). 10.2 (ii), (iii) OK: see the pass of run 135 in
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (K1a to K1c, K4). 10.3 OK as a dichotomy with A(eps) independent of n.
10.4: author's script re-run, 0 failures of 12.
MINOR: explicit form arank(T_R) >= (r0 - 29)/9 (Auditor revision 2 in the proof file).
Citation gap C2 of run 134: the author quotes Lampert, Discrete Analysis 2025:25, for every F_q; the auditor could
not open the source in this run (web fetch refused). Status: answered by quotation; to be confirmed by a reader.
Verdict: second AI audit: no gap found, conditional on Samorodnitsky, Kaufman-Lovett, Draisma-Karam, Lampert.
