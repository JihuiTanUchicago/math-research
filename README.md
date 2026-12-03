# Math research

Start with [MASTER.md](MASTER.md). The [Git bundle](math-research.bundle) preserves all original commits and the v0.1 tag.

**Main paper (PDF):** [papers/partition_rank_hardness.pdf](papers/partition_rank_hardness.pdf), "Hardness of rank measures of tensors: slice rank, partition rank, geometric and analytic rank, strength and subrank" (21 pages, LaTeX source in the same folder). Other compiled papers are in [papers/](papers/).

All results below are **PENDING AUDIT**: proofs are written, and many claims are machine-checked on small cases, but none has been independently reviewed. Identifiers (R..., F..., C...) refer to [THEOREM_REGISTRY.md](THEOREM_REGISTRY.md), [FAILED_APPROACHES.md](FAILED_APPROACHES.md) and [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md).

## What the literature already knows (checked 2026-12-03)

| Quantity | Known result | Source |
|---|---|---|
| Tensor rank | NP-hard over Q, NP-complete over finite fields; as hard as the existential theory of the field; NP-hard to approximate within 1 + 1/1852 | Håstad 1990; Hillar–Lim (arXiv:0911.1393); Shitov (arXiv:1611.01559); Schaefer–Štefankovič (arXiv:1612.04338); Swernofsky, APPROX 2018 |
| Slice rank, order 3 | NP-hard (exact) | Bläser–Ikenmeyer–Lysikov–Pandey–Schreyer, SODA 2021 (arXiv:1911.02534) |
| Symmetric slice rank; slice strength S_{d-1,1} (d ≥ 3); two-slice strength (d ≥ 4) | NP-hard in characteristic zero | Brand–Kaski–Wang, ESA 2026 (arXiv:2607.02241) |
| Geometric rank | Introduced; Q ≤ GR ≤ slice rank; the authors know of no hardness results for computing it | Kopparty–Moshkovitz–Zuiddam, CCC 2020 (arXiv:2002.09472) |
| Analytic rank, partition rank, strength | Hardness of exact or approximate computation stated as open | e.g. "Notions of Tensor Rank" (arXiv:2210.01183) |
| Subrank | Little is known about the complexity of computing subrank or asymptotic subrank | Christandl–Vrana–Zuiddam line, e.g. arXiv:1905.03148 |
| Hyperdeterminant | Deciding whether it vanishes is NP-hard (randomised reductions), format 2x2x2x2 and up | Narayanan, ECCC TR25-131 |

## New results not found in the literature

| # | Result (all fields unless stated) | IDs | Status |
|---|---|---|---|
| 1 | Partition rank of d-tensors (d ≥ 4) is NP-hard over every field (copy tensor: prk(C_k(T)) = sr(T)) | R094, R097 | PENDING AUDIT |
| 2 | Slice rank of 3-tensors, partition rank, cubic strength and slice strength are NP-hard to approximate within 100/99 − ε and Unique-Games-hard within 4/3 − ε | R100 | PENDING AUDIT |
| 3 | For order d: UG-hard within 2(d−1)/d − ε; NP-hard within 1.36 − ε for large d; for order k+1, NP-hard within k/2 − 1 + 1/(2k) − ε (factor linear in the order) | R101, R102, R114 | PENDING AUDIT |
| 4 | Cubic strength (Schmidt rank) and slice strength are NP-hard in every characteristic (Brand–Kaski–Wang: characteristic zero only) | R098, R099 | PENDING AUDIT |
| 5 | Strength of degree-D forms is NP-hard to approximate within (k/2 − 1 + 1/(2k))/2 − ε, D = k+1 | R116 | PENDING AUDIT |
| 6 | Geometric rank is NP-hard to compute and to approximate (same factors as slice rank); first hardness result for GR | R103, R106, R107, R109 | PENDING AUDIT |
| 7 | Analytic rank over every fixed finite field F_q is NP-hard to approximate within any c < 100/99 (UG: c < 4/3) | R104, R105 | PENDING AUDIT |
| 8 | Border slice rank, border partition rank and border strength inherit all the above factors | R117 | PENDING AUDIT |
| 9 | Subrank of order ≥ 4 tensors is NP-hard and APX-hard, with inapproximability Ω(k/ln k) at order k+1 | R119 | PENDING AUDIT |
| 10 | On the same families the asymptotic versions (asymptotic slice rank, geometric rank, subrank) are polynomial-time computable: one-shot hard, asymptotic easy | R110, R111 | PENDING AUDIT |
| 11 | Deciding Q = GR, and Q = asymptotic subrank, is NP-hard (order 4); deciding sr = asymptotic sr and GR = asymptotic GR is coNP-hard (order 3) | R126–R129 | PENDING AUDIT |
| 12 | "sr, prk, GR, AR ≥ (1−ε)n" are large properties that are coNP-hard to decide: a natural-proofs style obstruction for these measures | R130–R134 | PENDING AUDIT |
| 13 | Order-3 subrank on tight supports: Q ≥ 2 is decidable in polynomial time (iff an induced 2-matching exists) | R135 | PENDING AUDIT |
| 14 | Order-3 subrank: NP-hard on tight degree-2 supports **if** conjecture C642 (Q = induced matching number) holds | R136, R145 | CONDITIONAL on C642 |
| 15 | Lemma F: Q(T) = d (full) on a tight support implies a perfect induced matching (one half of C642) | R164–R173 | PENDING AUDIT |
| 16 | Lemma K tools: circuit propagation, binomial lattice rule, linear substitution propagator and reduced exact check decide every hard d = 4 pattern found so far; independence of the diagonals is necessary (two relaxed-feasible patterns, F098) | R174–R182 | PENDING AUDIT (computational; d = 4 certificate in progress) |

## What is still open

The main open problem is NP-hardness of **order-3 subrank** (the case closest to matrix multiplication). By results 14 and 15 it reduces to Lemma K (C698): if Q < d, one value of the first coordinate can be deleted without lowering Q. Our current work is a complete computer-assisted certificate of the d = 4 case (see [proofs/STATUS_ROUTE_B_CLAUDE.md](proofs/STATUS_ROUTE_B_CLAUDE.md)).

None of these results proves a circuit lower bound or separates complexity classes; they concern the complexity of evaluating tensor measures that are used as tools in lower-bound arguments.
