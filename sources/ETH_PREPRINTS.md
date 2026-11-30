# ETH preprints and exact counting bounds

Reading checkpoint, 2026-11-29. The following are the authors' stated
results. This checkpoint compares proof architecture and does not
record a full proof audit or a local Lean build.

| Preprint | Main theorem, paraphrased | Verification artifact |
|---|---|---|
| OpenAI, *The Exponential Time Hypothesis is False*, revised 2026-10-25 | Theorem 1.1 claims deterministic exact counting for each fixed width \(k\ge2\) using polynomial space and \((n+m)^{O_k(1)}2^{O_k(n\log\log n/\sqrt{\log n})}\) time. When \(m=O(n)\), the time bound is polynomial overhead times \(2^{O(n/\sqrt{\log n})}\), with constants depending on the fixed width and density. | [Primary repository and paper](https://github.com/openai/math/tree/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026) · [Formal statement summary](https://www.cslib.io/complexitylib/abstracts/subexponential-sat.pdf). The summary specifies the interpolation bound with \((\log\log n)^2\), rather than the sharper appendix exponent. |
| Claude (Anthropic), *A \(2^{o(n)}\) Time Algorithm for 3-SAT*, Hexagon v1, 2026-10-27 | Theorem 1 claims deterministic exact counting for a width-\(k\) formula with \(m\) clauses and \(n\) occurring variables in time \(2^{O(\min\{k^2n\log\log n/\sqrt{\log n},\,km/\sqrt{\log m}\})}\), with an absolute constant in the exponent, in the asymptotic range. | [Primary preprint](https://hexagonmath.org/2610.00577) · [Lean statement and proof package](https://github.com/anthropics/formal-math/tree/main/eth). |

Here \(n\) and \(m\) count variables and clauses respectively. Logarithms
in asymptotic comparisons can be taken in base two. See the [one-page
reading note](../ETH_CONTRACTION_NOTE.md) for the two exponent calculations.
