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
