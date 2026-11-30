# R008: status of the five steps after the second-party audit (rounds 314–317)

| Step | Content | Second-party proof | Deviation from the archive |
|---|---|---|---|
| 1 | Greedy centers, at most \(2^{2t}\); factor basis within rank \(12t\) | [FPT_STEP1_CLUSTERING.md](FPT_STEP1_CLUSTERING.md) | none |
| 2 | Skeleton enumeration \(2^{O(t^2)}\); residual problem | same file | none |
| 3 | Gauge normalization: \(J\) injective for a minimal legal solution | [FPT_STEP3_GAUGE.md](FPT_STEP3_GAUGE.md) | definitions of legal solution, domain of \(\ell\), choice of \(y\) supplied |
| 4 | Universal projection | [FPT_STEP4_PROJECTION.md](FPT_STEP4_PROJECTION.md) | explicit family into dimension \(O(t^2\log t)\) (plus a \(\log\log n\) term absorbed in the running time), not \(O(t^2)\); construction is new |
| 5 | Enumeration and extension equations | [FPT_STEP5_EXTENSION.md](FPT_STEP5_EXTENSION.md) | equations derived explicitly |

Result: deterministic time \(2^{O(t^4\log t)}\operatorname{poly}(n)\) for
deciding \(\sigma(Q)\le t\) with reconstruction. Dependencies: R001 only
(plus elementary linear algebra). The claimed \(2^{O(t^4)}\) is not
confirmed.

All five proofs were written and checked by one author (the Claude
session) and have had no independent review. The original proofs remain
unrecovered, and checkpoint 10 lists the general algorithm as unresolved;
that assessment refers to the original material, not to these notes.

## Update, 2026-11-29 (alternative step 4)

A three-point evaluation construction supplied from the originating
conversation gives universal projections into dimension \(O(t^2)\) with a
family of size \(2^{O(t^2)}\operatorname{poly}(n)\). It was checked line by
line in [FPT_STEP4_ALTERNATIVE.md](FPT_STEP4_ALTERNATIVE.md). With it,
steps 1, 2, 3, 4 (alternative) and 5 give
\(2^{O(t^4)}\operatorname{poly}(n)\), the archived claim. The
Vandermonde-type construction of FPT_STEP4_PROJECTION.md is kept as a
second route with the weaker exponent. Review so far: each party has read
the other's step 4 and step 5; this is cross-checking between two
assistants, not an external independent audit. Novelty unassessed.

## Numerical self-audit (round 318)

Small-case tests of step 5 (Lemmas X2, X3), of both step 4 constructions
and of the gauge identity of step 3 (round 315) all pass; scope and
outputs are listed in AUDIT.md. No end-to-end run exists.

## Referee pass (round 319)

See [FPT_REFEREE_NOTES.md](FPT_REFEREE_NOTES.md): nine points, no gap,
three clarifications (empty skeleton, choice of projection family in
step 5, dimension budget \(48t^2\)).
