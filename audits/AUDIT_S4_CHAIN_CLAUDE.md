# Audit of proofs/S4_CHAIN_CLAUDE.md (R627: the 4-clique parity has bias exp(-c n^2))

## Audit pass 2026-12-08 (run 127)

Audited file: proofs/S4_CHAIN_CLAUDE.md at commit 331ce72 (102 lines). Scope: whole file, line by line; each step
rederived by hand; compared with the auditor notes of runs 124 to 126 on the source sections. Not checked: R574
(SPARSE-VDC, degree 4, planted form) and R575 (RANDOM-RANK), used as registered; the author's ten scripts were not
rerun in this pass.
Findings by step.
- Step 1: OK given R574 (conditioning, |bias P| <= E |bias Q|, Jensen for the fourth power). Unused vertices: their
  edges must be among the conditioned variables (the text says so); they create no degree-4 monomial.
- Step 2: OK. Coefficient of z_e z_f in D_h1 D_h2 of a quartic monomial; the only 4-set containing ac and bd is
  {a,b,c,d}; 4-sets with both left vertices in A do not meet rows A x C and columns B x D together.
- Step 3: OK. F is affine in U on S_AD; V on S_BC enters only the W_ad; the count of Lambda equals 2^(-rank) of the
  system of linear forms. Test C1 (exact, 150 configurations).
- Step 4: OK. Test C2 (exact, 150 configurations).
- Step 5: OK. MASKED-RANDOM-RANK needs t <= r + 1 and p <= 1/2, both satisfied; the Markov step and
  E phi^m <= P(Y > 2^(-t)) + (3 2^(-t))^m + exp(-c1 m^2) rederived.
- Step 6: OK. MINOR: unused upper bound on |u|; t1 of order m requires c0 < (1 - eps) q.
- Step 7: OK. MINOR: tau <= 1/2; prefactor 2^(t1) of RANDOM-RANK; c = c0 m/s <= c0/((1 - eps) q) < tau/2.
- Step 8: OK (order of constants consistent: tau, then c0, then eps1, eps, then gamma).
- Step 9: OK. MINOR: equal-size sub-parts of size m - k (note of run 125 not carried into the document).
Tests.
$ python3 audits/scripts/audit_s4_chain_step3.py
C1 Step 3 inequality: 150 outer configurations, exact, no violation; max lhs/rhs = 1.000
C2 Step 4 column formula: 150 configurations, exact equality in all

Verdict: second AI audit: no gap found (conditional on R574 and R575 as registered).
A later pass should: audit R574 in degree 4 from scratch (statement and proof in Section 396 / write-up 7.2, with
q = 2p and the planted form S1 = S - E(K)) or ask a human expert for exactly that; compute c(p) numerically for
p = 1/2 through Steps 5 to 8; rerun the author's scripts of the appendix with other seeds.
