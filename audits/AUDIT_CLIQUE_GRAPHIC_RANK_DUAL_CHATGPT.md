# Audit of proofs/CLIQUE_GRAPHIC_RANK_DUAL_CHATGPT.md

## Pass 1 (2026-12-14, run 223, second AI audit)
Audited file: blob d584626960, last modified by commit 77793d1, repository HEAD b6fb0ea. Scope: Sections 1 to 5 completely; Section 6 and the literature paragraph not audited. Inputs not re-proved: Fischer's inverter, nested-cut lemma (round 1; audited in run 219).

Findings:
- Section 1: OK. rho = sum_i OR_{j<i} R_ij (first vertex of each component contributes 0). On rho = r, NOT R_ij = [rho(G+ij) >= r+1] for i != j. General statement: m rank fibers, m - 1 monotone boundaries A_i = [rho(Y(x)) >= i], hence ceil(log2 m) NOT gates; alternating sum f = sum_{i=0}^{m-1} B_i - sum_{i=1}^{m-1} A_i with B_i = A_{i+1} OR (A_i AND H_i), valid for every Boolean f = H (monotone or not).
- Section 2: OK. Core bits monotone, m rounds suffice, k-cliques survive. Representatives of a component form a clique, so F_pi <= CLIQUE everywhere. Complete multipartite component: representatives = first vertex of each part. Blocker argument: OK. Number of orders sum_{i<=b} C(m,i) <= (b+1) m^b.
- Section 3: OK. (1): (E_P - E_N) sum B_i <= m alpha, (E_N - E_P) r <= (m-1) beta. Bound on <mu, F_b> and <mu, CLIQUE>: OK. Mixed labels and chain consequence: rederived, OK.
- Section 4: OK.
- Section 5: reproduced.
- MINOR: F_b is not monotone in general (see output). No consequence.

Tests: python3 audits/scripts/audit_graphic_rank_dual_pass1.py (20 s). Output:
```
m=5 k=3: [graphs, positives, F_0 positives, multipartite-core positives] = [1024, 636, 534, 441]
   b=0: H_i (NOT R_ij replaced by [rho(Y+ij) >= i+1]) monotone on all graphs, agrees with F_b on fiber i, sum B_i = r + F_b: OK; F_b itself has 336 decreasing edge flips (is NOT monotone); F_b accepts 534
   b=1: H_i (NOT R_ij replaced by [rho(Y+ij) >= i+1]) monotone on all graphs, agrees with F_b on fiber i, sum B_i = r + F_b: OK; F_b itself has 84 decreasing edge flips (is NOT monotone); F_b accepts 608
   b=2: H_i (NOT R_ij replaced by [rho(Y+ij) >= i+1]) monotone on all graphs, agrees with F_b on fiber i, sum B_i = r + F_b: OK; F_b itself has 0 decreasing edge flips (is monotone); F_b accepts 636
m=5 k=4: [graphs, positives, F_0 positives, multipartite-core positives] = [1024, 66, 66, 66]
   b=0: H_i (NOT R_ij replaced by [rho(Y+ij) >= i+1]) monotone on all graphs, agrees with F_b on fiber i, sum B_i = r + F_b: OK; F_b itself has 0 decreasing edge flips (is monotone); F_b accepts 66
   b=1: H_i (NOT R_ij replaced by [rho(Y+ij) >= i+1]) monotone on all graphs, agrees with F_b on fiber i, sum B_i = r + F_b: OK; F_b itself has 0 decreasing edge flips (is monotone); F_b accepts 66
   b=2: H_i (NOT R_ij replaced by [rho(Y+ij) >= i+1]) monotone on all graphs, agrees with F_b on fiber i, sum B_i = r + F_b: OK; F_b itself has 0 decreasing edge flips (is monotone); F_b accepts 66
m=6 k=3: [graphs, positives, F_0 positives, multipartite-core positives] = [32768, 26979, 16566, 8607]
m=6 k=4: [graphs, positives, F_0 positives, multipartite-core positives] = [32768, 5142, 4540, 4227]
m=6 k=5: [graphs, positives, F_0 positives, multipartite-core positives] = [32768, 172, 172, 172]
```
Not tested: m >= 7; the size bounds of the circuits (hand check only); b >= 1 for m = 6.

Verdict: second AI audit: no gap found.
