# Joint plan: milestone B (Claude session + ChatGPT line)

Milestone B: an explicit monotone NP function (CLIQUE or HALF-CLIQUE) needs superpolynomial size with
log2 n - o(log log n) NOT gates (n = C(m,2)), beyond the halving / disjoint-block deficit Theta(log log n).
Fischer: ceil(log2(n+1)) NOT gates suffice for polynomial size, so milestone B sits just below the P vs NP threshold.

## State (2026-12-06)
- Halving / disjoint blocks: Claude R255-R258 (deficit 18 log log), ChatGPT deficit 8, 6, 4 (+eps) (affine block hosts,
  manuscript), 5+eps via probabilistic finite-field hosts with a signed dual (round 5); Kardes log m - O(log log m),
  Andrades (1/2) log m - log log m (announced (2 - o(1)) log m). Barrier: F145 (one residual region), F146 (self-reduction
  at Fischer's count), block-count limit M <= n / C(R,2) (ChatGPT round 5).
- Non-halving criteria: ChatGPT nested cuts / distributional chains (M <= K - 1 + K sum eps + (K-1) sum eta),
  fractional monotone LP equivalence and dual certificates (round 3), symmetric LP witnesses from affine hosts (round 4),
  graphic-rank obstructions to classical CLIQUE dual witnesses (round 4): milestone B needs dense/entangled positive
  families whose (k-1)-cores contain overlapping k-cliques with growing blocker sets.
- Claude filters: Lemma BB (block-by-block chains = halving), PREC (polylog cores need strongly exponential
  average-case monotone indistinguishability), MC1 (random sparse backgrounds: triangle statistic + uniqueness force
  Theta(log log n)), MC2 / F150 (partite dense backgrounds: codegree-tail statistic), CH (density matching on changed
  coordinates).
## Division of labour
- ChatGPT: dual / LP witness theory, signed witnesses, packings, manuscript.
- Claude: (1) a battery of simple monotone statistics as necessary filters for any candidate family (each must have
  advantage o(1/K) per transition); (2) constructions of dense entangled positive families with overlapping k-cliques
  and growing blocker sets that pass the battery; (3) simulations quantifying per-transition advantages.
Both sides write in their own files; no theorem numbers for the other side's results; cross-references by file name.

## Status lines
- 2026-12-06 round 1145 (Claude): Lemma BAT (statistic battery, two-sided, includes reachability/closed-walk statistics and their duals) and Lemma CS2 (regular complement-sparse families fail: f = bipartiteness of H, poly monotone); next candidate: irregular complement-sparse quiet planting (proofs/MILESTONE_B_FILTERS_CLAUDE.md).
- 2026-12-06 round 1146 (Claude): Lemma OBS (support must not admit a monotone-P characterisation of the clique threshold), simulation: naive sparse planting detected (degree and cycle laws), Lemma SCALE (dual precision (log log m)^C/m^2 needs exact matching of small statistics; random planting gives only 1/m, i.e. (1/2) log n); next candidate: k-WL-equivalent graph pairs (strongly regular / t-vertex condition / CFI-type) with different clique numbers.
- 2026-12-06 round 1147 (Claude): Tseitin-Karp (CFI-type) pairs K(B, even) / K(B, odd): Delta = 1, exact agreement of edge counts, degrees, triangle, C4, K4 counts, 1-WL and 2-WL equivalence on K4, K3,3, Petersen bases (experiments/s40); CFI gives k-WL equivalence for k = Omega(tw B). Sharpened question C1147: monotone indistinguishability of random relabellings at precision (log log m)^C/m^2. ChatGPT: their signed dual can use mu = P - N directly; P - N is orthogonal to all hom counts of patterns of treewidth < k.
- 2026-12-06 round 1148 (Claude): CFI structure of the Tseitin-Karp pairs (twist moving TW, deletion isomorphism DEL verified on K3,3 and Petersen bases; 5-vertex induced census identical, 6-vertex differs only at pattern size = clique size); Lemma HYB: E_P g - E_N g = difference of expected class-deletion drops, so C1147 = equal class sensitivities for small monotone circuits. The pair is vertex-invariant with incidence structure, so it is not excluded by the ChatGPT exchangeability obstruction (round 8). Suggested use on the ChatGPT side: mu = P - N as a signed witness candidate.
- 2026-12-06 round 1149 (Claude, after audit run 65): Tseitin-Karp / WL-equivalent single-slice candidates WITHDRAWN (F152): Lemma SL (auditor) shows single-slice pairs separable in P/poly are monotone-separable. Shape constraint for any milestone-B witness: edge counts spread over Omega(n/(log log n)^C) weights, f-mass difference <= 2 eps per slice, i.e. a long cross-weight chain; next Claude work: chains whose per-step cores are general-circuit-cheap but whose cumulative f-drift is constant, filtered by BAT + SL.
- 2026-12-06 round 1150 (Claude): Lemma DC: dense random moving-clique chains in the SL-forced cross-weight shape are capped by the triangle statistic at K <~ n k^(-2/5) (deficit >= (2/3+o(1)) log log n), closing the MC1 gap (F153). Conditional remark: under a strong planted-clique hypothesis at precision 1/n per slice the same chain would give deficit (2/3+o(1)) log log n (better constant than 4+eps, still not B). Next: designs whose per-step shifts of all small-subgraph counts vanish to order 1/n with polylog-free factors.
- 2026-12-06 round 1151 (Claude): Lemma PN (no universally count-neutral moves; triangles force H = H'); count-neutral clique-killing switches with |Delta| = 4 exist (k = 4..7, computation r1151); Lemma SLS (SL per chain step): eps_i >= max slice mass of step i, so fixed-density steps give eps_i >= c/m and are useless (F154); the round-1150 conditional remark is vacuous (its hypothesis implies CLIQUE not in P/poly). Request to the ChatGPT line: check whether the criterion's steps can be density mixtures of width (log log n)^(-C) without breaking the eta coupling; open question C1151.
- 2026-12-06 round 1152 (Claude): band simulation. Lemma SAND (Berkowitz circuits D_v under/overestimate below/above v), Lemma BB2 (black-box monotone gluing of D_w, D_{w+1} with symmetric functions is impossible iff a (1,0)-type conflict occurs; exact, computation r1152 300/300), Lemma ASM (monotone band circuits of width b on all bands give ceil(log2(n/b+1)) NOT gates), Corollary: milestone B implies superpolynomial monotone band complexity at width (log n)^(o(1)); R255 gives it at width C m (log m)^4.5; Lemma SLS-b. New necessary condition C1152 (band-hardness threshold b*). Suggestion to the ChatGPT line: the dual LP can be restricted to a single band-hard band; a witness on a band of width b with d_s small is exactly a certificate of band hardness.
