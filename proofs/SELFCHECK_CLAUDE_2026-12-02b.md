# Self-check of R097 and labelling-lemma uses (round 635, 2026-12-02)

Scope: every use of R097 (injective antichain projection to three coordinates) and of the labelling lemma (every edge has a private vertex or lies in a matching M; no two private edges share all their other k-1 vertices) in R100-R132 and papers/partition_rank_hardness.tex. Program: experiments/s22/r635_selfcheck.py (tightness = injective constant-sum labelling, checked at generic points of the solution space; tight implies antichain).

| Result | Hypotheses | Status after check |
|---|---|---|
| R100 graph tensors (3 parts, private in third class) | every edge private; simple graph | holds; tight 30/30 |
| R101 d-coloured graphs, d >= 4, prk via R097 on parts 1-3 | each edge has a private vertex among parts 1-3; other two projected vertices determine the edge (simple graph) | holds; projection injective and tight 30/30 (d = 4, 5) |
| R114 slice rank (full support with private index) | simple H, private index per edge | holds; tight 30/30 (k = 3, 4) |
| R114 / R120 partition rank via R097 on parts {1,2,D} | projection must be an antichain | FAILS in general (two edges with equal part-1 and part-2 vertices are comparable; tight only 5/30 for k = 3, 0/30 for k = 4). Corrected in round 634: prk = VC(H) from GR_D <= prk <= sr and GR_D = VC(H). Statement unchanged. |
| R119, R126, R127 (subrank via Det bound) | private index per edge; no antichain needed for the Det bound | not affected |
| R117 border versions | GR_D <= border prk; closedness | not affected (uses GR_D, not R097) |
| R128 hub copies and stars (order 4) | every hub copy has its own private vertex p_{i,uv}; star edges all-fresh | holds; tight 30/30 |
| R129 subdivided join plus stars (order 3) | graph tensor of a simple graph; stars are graph edges with private vertices | holds; tight 30/30 (one numerical near-tie at the first random point, resolved by redrawing) |
| R130 padding with diagonal cells | diagonal cells form a matching M | holds; tight 30/30. Citation fixed: GR of the padded tensor uses R107 (private-vertex/matching class), not only R103. |
| R131 analytic rank | point-count bounds | citation fixed: the bounds are R104, not R105 |
| R132 padded R114 tensors | GR_D argument (monomial zero sets) | holds; tight 30/30 |

R099 and R102 rely on R101-type graph constructions (two real vertices per edge), so the R097 issue does not arise there.

Conclusion: one genuine proof gap (R114/R120 partition rank via R097), already repaired in round 634 without changing any statement; two citation fixes (R130 GR: add R107; R131: R104). No statement changes, no status changes.
