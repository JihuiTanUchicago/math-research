# Audit of proofs/CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md

## Pass 1 (2026-12-14, run 222, second AI audit)
Audited file: blob 18df3f5d48, repository HEAD 3363728. Scope: Sections 1, 2, 4 completely; Section 3 union bound and parameters only; Section 5 not audited (no proof there).

Findings:
- Section 1 lemma: OK. Case A: at least (k/2)(d - floor(d/2)) >= kd/4 lines, distinct by the intersection with span(e_1..e_l) and by the highest coordinate index. Case B: for a layer i > l, h = i-1 >= floor(d/2) >= log k, lines through e_j and S_i counted by |pi_j(S_i)|, Loomis-Whitney and AM-GM give h a_i^(1-1/h) >= h a_i/2; h >= d/3; total >= dk/12.
- Section 2: OK. W contains 1, x, y; a dependency among v_i, v_j, v_l is fixed up to scale by its values on 1 and x, hence is the collinearity equation; line counts agree; at most k^(3(k-d)) subspaces W of dimension d.
- Section 3: union bound exponent k log R + 3k log k + dL - J(d) - (k(k-1)/(alpha-1)) log R <= -12 k log R + o(k log R): OK. Everything after it (round 5 lemma, BM Corollary 13 and Lemmas 22 to 25, round 3 forward theorem) NOT checked.
- Section 4 (Theorem 2): OK conditional on Stevens-de Zeeuw Corollary 14. Rich-line part needs C > 9/(2 c0). High dimension: exponent <= 5k log k - lambda k d/24 <= -7.5 k log k for d >= B log k, B >= 300/lambda. Low dimension: dL <= B lambda k log k/24, dominated by lambda c1 k^(8/7). MINOR recorded.

Tests: python3 audits/scripts/audit_affine_dimension_count_pass1.py (1.3 s). Output:
T1 lemma 1: 8 configurations, min lines/(kd/12) = 5.75 at (p,d,k,mode,lines)=(2, 24, 24, 1, 276)
T1b Loomis-Whitney, AM-GM and the halving step: 1800 random sets OK
T2 p=5 xs=[0, 1, 2, 3, 4]: all 3125 y OK; configurations by dim {2: 25, 3: 2000, 4: 1000, 5: 100}; number of W by dim {2: 1, 3: 20, 4: 10, 5: 1}
T2 p=5 xs=[0, 1, 2, 4]: all 625 y OK; T2 p=3 xs=[0, 1, 2]: all 27 y OK
T3 Section 3 exponent / (k log R), worst d, for L = 2^10, 2^20, 2^40: -12.86, -13.18, -13.36
T3 Section 4 high-dimension exponent <= -7 k log k: OK on samples
Caveat: T1 is weak (the hypothesis forces d >= 22, so only 8 structured or random configurations with d = 24 over F_2 and F_3 were tried, none near the bound); the lemma rests on the hand check.

Verdict: second AI audit: no gap found in Sections 1, 2, 4 (Section 4 conditional on the cited theorem). Section 3 is open for a later pass, together with CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md.
