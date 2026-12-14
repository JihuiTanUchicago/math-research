# Audit of proofs/CLIQUE_LP_AFFINE_WITNESSES_CHATGPT.md

## Pass 1 (2026-12-14, run 223, second AI audit)
Audited file: blob a17996ab1d, last modified by commit 77793d1, repository HEAD 251c4cb. Scope: Sections 1 to 3 completely; Section 4 (commentary) not audited.

Findings:
- Section 1 (minimax conversion): OK. If min over (P,N) of max_g exceeds eps, a mixture G of circuits has G(x) - G(y) > eps on all positive x, negative y; J > 8(r+1) ln 2/eps^2 samples are uniformly eps/4-close; threshold at the minimum positive count computes h; size O((s+1)J + J log^2 J) with a sorting network. Application to the core CLIQUE(R, floor(R/2)): size m^(c+2A+o(1)) contradicts the bound of the affine host note, Section 3 (conditional on Blasiok-Meierhoefer Corollary 5).
- Section 2: OK. f(X_i) = 1, f(Y_i) = 0 by the k-block property of the host (interface with CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md Section 2 checked: k = floor(R/2), every k-clique of the union graph in one block). d_s(Pbar,Nbar) <= eps by conditioning; d_s(Nbar,Pbar) <= 1/B by telescoping and Y_i <= X_(i+1). Lambda_s >= (1-eps)/(eps+1/B). MINOR: corollary used with upper bounds. Padding and symmetrization: OK.
- Section 3: OK. Number of circuits <= (2(n+s+2)^2)^s (n+s+2); T >= (2/delta^2) ln(4(|M_s|+1)).

Tests: audits/scripts/audit_prob_block_dual_lp_witnesses_pass1.py, parts T6/T7 (averaged pair, robust corollary, toy model), T8 (sampling plus threshold, 270 cases), T8b (count of circuits). Output in audits/AUDIT_CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md.
Not tested: the minimax step itself (no LP solve of the game); it is the standard finite minimax theorem.

Verdict: second AI audit: no gap found, conditional on the affine host note (Stevens-de Zeeuw Corollary 14, Blasiok-Meierhoefer Corollary 5, not opened).
