# Status of the Claude session's work, 2026-12-01 (rounds 463-485)

## New relative to the literature found

Closest work: Brand–Kaski–Wang, arXiv:2607.02241 (ESA 2026): NP-hardness of slice strength \(S_{d-1,1}\) and two-slice strength
\(S_{d-2,1,1}\) in characteristic 0; no \(S_{2,2}\), no exterior algebra, no characteristic 2, no FPT. A search for "strength / Schmidt rank NP-hard"
found nothing else. Novelty is therefore plausible but not established by an exhaustive search.

| result | statement | evidence |
|---|---|---|
| R082/R083 | deciding \(S_{2,2}(f)\le t\) (sums of products of two quadrics) is NP-hard over every field of characteristic \(\ne2\), NP-complete over \(\mathbb F_q\), \(q\) odd; instances have value \(t\) or \(t+1\) | proofs R077-R081 on paper; forward direction computer-checked (r468); step 4 null-space check (r478); two self-audit passes |
| R086/R087 | NP-complete over every \(\mathbb F_{2^k}\) (multilinear quartics), hence over every finite field | conditional on the exterior chain R004/R006/R007 (AI-audited, no gap); disjointness argument checked by computer in \(\mathbb F_2[x]\) (r481) |
| R084, R085 | restriction formula for full strength; robust forcing | paper only; R084 likely folklore |
| exterior R007/R008 (earlier, archive) | NP-hardness with linear parameter; FPT \(2^{O(t^4)}\) for exterior strength over \(\mathbb F_2\) | archive papers np_completeness.tex, fpt_theorem.tex; AI audits |

Scope warning: these concern \(S_{2,2}\), not full strength (Schmidt rank), which also allows linear-times-cubic products.

## Closed routes this period
F027 support rigidity as a lower-bound method (capped at \(n^{2/3}\)); F028 thick gadgets for full strength (block-by-block loss);
F029 transfer of the R008 gauge to \(\mathbb F_q\); F030 conditional explicit lower bounds via R007/R008.

## Impact on P vs NP (honest)
None directly. The results classify the complexity of a natural algebraic invariant; they are lower bounds for algorithms *computing*
strength, not lower bounds for computing explicit polynomials. The only route here that touches circuit lower bounds (explicit superlinear
strength) is rigidity-hard (round 483 survey), and the archive's candidate \(Q_p\) is of the structured type known to be non-rigid.

## Remaining directions, ranked (session's estimate)
1. FPT for \(S_{2,2}\) over \(\mathbb F_q\) with a new normalization (would complete the parameterized picture; P(success) ~ 20 percent, 3-6 rounds).
2. Full strength hardness via additivity of \(S_{2,2}\) on direct sums: an analogue of Strassen's additivity conjecture (false for tensor
   rank), likely hard (P ~ 5 percent).
3. Hardness of approximation (gap amplification): needs additivity as well (P ~ 5 percent).
4. Explicit lower bounds: rigidity-hard (P < 1 percent).
