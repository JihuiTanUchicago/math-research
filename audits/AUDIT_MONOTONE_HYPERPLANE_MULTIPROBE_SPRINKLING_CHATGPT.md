# Audit of proofs/MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md (ChatGPT round 24; R267 and R269 rest on it)

## Audit pass 2026-12-06 (run 78)
Audited text: whole file (93 lines) as of commit 993399d. Author: ChatGPT session; auditor: Claude session. Scope: Sections 1
to 4 line by line, every inequality rederived; Section 5 not checked; NOT checked: that the round-22 (Toeplitz) and
round-23 (minor-preserving) candidates satisfy the hypotheses of Section 1 (column independence up to rho r, spanning
with probability 1 - exp(-Omega(r))). Verdict: second AI audit: no gap found; one MINOR wording point (hypothesis on the
columns), noted in the proof file ('Auditor revision').
Findings.
- Section 1: density of u is |O_u| / r * 2 / 2^k <= twice uniform (needs M_e != 0 for all e); given u, e uniform on O_u,
  independent of (X, p). OK. Hypothesis 'every t >= rho r columns are linearly independent': MINOR, must mean every set
  of at most t columns for one t >= rho r.
- 2a: on S_j (independent columns) the indicators [i in H_u - X] are independent with probability (1 - p)/2 >= 1/4;
  Hoeffding exp(-2 (L0/8)^2 / L0) = exp(-L0/32). OK. Transfer to the actual law of u costs a factor 2. OK.
- 2b: the selection of the certificate depends on (u, p, X, e) only; the sprinkling is independent of all of it and of
  e, and Z does not contain e. Saturation: |X cap B_j| >= a_j - 1, plus w + 1 new coordinates gives > b_j. OK (also checked
  as a deterministic statement on random instances). Chernoff: Pr[Bin <= mean/K] <= exp(-(1 - 1/K)^2 mean / 2) <= 1/(2C)
  for K large (on a grid already for K = 2). Union bound over the certificate only. Inequality (2): OK.
- 2c: Z given (u, p) is a (p + (1 - p) q)-thinning of H_u; 4 int_{1/4}^{1/2} (F(min(1, p + q)) - F(p)) dp <= 4 q for
  nondecreasing F in [0, 1]. OK. Total: 8 q + Pr[not Good], divided by 1 - delta.
- Remark on raw coordinates in a fixed set D: OK (e outside D; raw bits of a certificate are true at Y, hence at X and Z).
- Section 3: ranges B_j cap A have measure >= alpha in A (|A| <= r); uniform convergence at accuracy alpha/2; collision
  bound; coupling of the Bernoulli sprinkling with a uniform L-subset; 9/16. OK. Large-L regime: d <= log_2 J, so
  w = Omega(sqrt r) and (1) with C = J gives (3). OK.
- Section 4: product formula, each factor >= 1/3, union bound r^d0 exp(-r^2 3^(-d0)) = o(1). OK.
Tests (python3 audits/scripts/audit_multiprobe_sprinkling.py, 1 s):
  (a) critical pairs 4886, saturated 1347, g(Z) = 1 in all saturated cases
  (b) max of [4 int (F(p') - F(p)) dp] / (4 q) over 160 cases: 0.2750 (must be <= 1)
  (c) max density of u relative to uniform: 1.6667 (<= 2); e | u uniform on O_u: True; mask bits on 5 independent
      columns: 32 patterns, all counts equal: True
  (d) K = 2, 3, 4, 5, 6, 8: 0 violations of Pr[Bin(m, q) <= w] <= 1/(2C) on the grid
  (e) r = 2^8 ... 2^40: Pr[miss] >= 3^-d0 True; ln(union bound) <= -3.978e+03 ... -1.153e+18
  (f) K' = 2: min Pr[Bin(m, K' L / m) >= L] = 0.8674 (needs >= 3/4)
A later pass should look at: the hypotheses of Section 1 for the round-22 and round-23 candidates (in those notes); the
statement of R267 / R269 against the three properties (i) to (iii) listed in the Auditor revision; whether inequality
(1) is tight (a composed test with discrepancy of order log J / r), which Section 4 leaves open.
