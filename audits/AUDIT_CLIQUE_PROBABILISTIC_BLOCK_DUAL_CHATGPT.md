# Audit of proofs/CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md

## Pass 1 (2026-12-14, run 223, second AI audit)
Audited file: blob 3b1fd48a33, last modified by commit 77793d1, repository HEAD 251c4cb. Scope: Sections 1 to 4 completely, every step rederived; Section 5 (commentary) not audited. External source NOT opened: Blasiok-Meierhoefer, CCC 2025 (Corollary 13, Fact 21, Lemmas 22 to 25, approximation construction).

Conditional inputs (not checked):
- (A1) Corollary 13: RCB(l,p,xi)^(1/l) <= C p^(-l)(log(1/xi) + log l), 2 <= l <= 2c.
- (A2) approximator = constant or OR of clique indicators on 2..c vertices, fewer than RCB(l,p,xi) terms on l vertices.
- (A3) Pr_P[g=1,h=0] = O(s gamma^c), Pr_N[g=0,h=1] <= s R^(2c) xi, for P = uniform k-clique, N = G(R,p), p = R^(-2/(alpha-1)), c = floor(delta(alpha-1)/8), xi = R^(-4c).
(A2), (A3) are extracted by the author from the proof of the paper, not quoted statements. Plausibility only (auditor's reconstruction of the standard argument: union of vertex sets at AND gates is exact on isolated cliques; trimming terms on more than c vertices costs sum_{l>c} RCB(l)(k/R)^l <= 2 gamma^(c+1) on P; at most R^(2c) pluckings per gate, each of error xi on N). This is NOT a verification.

Findings by step:
- Section 1 parameters: OK. alpha k log R = L^(5/2+2eta) Theta(log L); R^(1-2delta) = L^((5/2+3eta)(1-2delta)) and delta(5/2+3eta) < eta/2, so the exponent gap is a positive constant. p^(-2c) = R^(4c/(alpha-1)) <= R^(delta/2). (k/R) RCB^(1/l) <= C' R^(-3delta/2) <= gamma.
- One-sided domination lemma: OK. E_P h <= sum_{l>=l0} gamma^l <= 2 gamma^l0 (uses Pr <= (k/R)^l, test T4); E_N h >= p^binom(l0,2) = R^(-l0(l0-1)/(alpha-1)) >= R^(-delta l0/8); R^(3 delta l0/8) >= 2 eventually.
- E_P g - E_N g <= e_s: OK (E_P g <= E_P h + err_P <= E_N h + err_P <= E_N g + err_N + err_P). e_s <= R^(-delta c/4)(1+o(1)) = m^(-omega(1)) at s = R^(delta c/4).
- Section 2 design: OK (T1). Lemma: OK (T2, T3); log2 of the bound <= log k + (L+1/2)^2/2 + k log(k^2 R) - k(k-1) log R/(alpha-1), last term Theta(L^(2+eta) log L). Chernoff and Markov step: OK.
- Section 3: OK (T6/T7). Feasibility of mu uses g(1^n) = 1, g(0^n) = 0 for nonconstant monotone g and zero total mass. MINOR: weak duality only.
- Section 4: OK. MINOR: binary logarithms; odd w.
- MINOR: size of 'sufficiently large' (T5).

Tests: python3 audits/scripts/audit_prob_block_dual_lp_witnesses_pass1.py (11 s). Output:
```
T1 design: q^2 blocks of R points, every pair in distinct columns in exactly one block, same column in none: OK for (q,R) = (4,3),(4,4),(8,5),(8,8),(16,6)
T2 greedy witness J (no three in a block, C(j,2) distinct blocks, K minus J covered): 1600 sets OK
T3 tiny case q=4, R=k=3: 64 candidate triangles, first-moment bound sum 2^-b(K) p^3 = 7/4 (each term <= 2^-C(j,2) p^C(k,2) with j = 2 or 3)
T4 Pr[fixed l-set inside a uniform k-subset of R] <= (k/R)^l: exact, R <= 25: OK
T5 (eta = 0.05, delta = half of its upper limit; L = log2 m = 2^E; all quantities in natural logs)
  E=   10: alpha k log R <= R^(1-2delta): False; c >= 1: False; domination: False; union-bound exponent/L^2 = -34.4; e_s <= m^-12 at s = R^(delta c/4): False
  E=   20: alpha k log R <= R^(1-2delta): False; c >= 1: True; domination: False; union-bound exponent/L^2 = -105; e_s <= m^-12 at s = R^(delta c/4): False
  E=   40: alpha k log R <= R^(1-2delta): False; c >= 1: True; domination: False; union-bound exponent/L^2 = -423; e_s <= m^-12 at s = R^(delta c/4): False
  E=  100: alpha k log R <= R^(1-2delta): False; c >= 1: True; domination: False; union-bound exponent/L^2 = -8.48e+03; e_s <= m^-12 at s = R^(delta c/4): False
  E=  400: alpha k log R <= R^(1-2delta): False; c >= 1: True; domination: True; union-bound exponent/L^2 = -1.11e+09; e_s <= m^-12 at s = R^(delta c/4): True
  E= 1000: alpha k log R <= R^(1-2delta): True; c >= 1: True; domination: True; union-bound exponent/L^2 = -2.98e+18; e_s <= m^-12 at s = R^(delta c/4): True
  E= 4000: alpha k log R <= R^(1-2delta): True; c >= 1: True; domination: True; union-bound exponent/L^2 = -1.7e+64; e_s <= m^-12 at s = R^(delta c/4): True
T6/T7 toy chain M=2, eps0=1/16: 1099 tests pass the core hypothesis; <mu0,g> ranges in [-1, 0] within [-1, M eps]; corrected mu in [-1,0]; averaged pair and robust corollary OK; certified value 5/3
T6/T7 toy chain M=3, eps0=1/16: 1116 tests pass the core hypothesis; <mu0,g> ranges in [-1, 0] within [-1, M eps]; corrected mu in [-1,0]; averaged pair and robust corollary OK; certified value 45/19
T6/T7 toy chain M=3, eps0=1/8: 1122 tests pass the core hypothesis; <mu0,g> ranges in [-1, 3/32] within [-1, M eps]; corrected mu in [-1,0]; averaged pair and robust corollary OK; certified value 21/11
T6/T7 toy chain M=3, eps0=0: 1082 tests pass the core hypothesis; <mu0,g> ranges in [-1, 0] within [-1, M eps]; corrected mu in [-1,0]; averaged pair and robust corollary OK; certified value 3
T8 sampling + cardinality threshold recovers h whenever the sample is eps/4-uniformly close: 270 cases OK
T8b functions of 2 inputs with at most 2 gates: 6 <= syntactic bound 31104
T8b functions of 3 inputs with at most 2 gates: 19 <= syntactic bound 67228
T8b functions of 3 inputs with at most 3 gates: 19 <= syntactic bound 16777216
```
Caveats: T6/T7 is a toy model (blocks of 4 bits, a filtered sample of monotone tests); it checks the deduction 'core hypothesis implies dual feasibility', not the hypothesis. T5 shows the parameter inequalities fail for every m of practical size; they hold asymptotically.

Verdict: second AI audit: no gap found, conditional on (A1) to (A3). A later pass should: open the cited paper and check (A2), (A3) at p -> 1; then finish Section 3 of CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md, which reuses this note.
