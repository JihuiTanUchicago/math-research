# Next targets after R092-R093 (round 534)

## Literature snapshot (web, round 534)
- Tensor rank: NP-complete over finite fields (Håstad); equivalent to the existential theory of the field (Schaefer-Stefankovic,
  arXiv:1612.04338). Rank-\(\le4\) decompositions of 3-tensors over a fixed finite field are polynomial (J. Yang, arXiv:2401.06857).
- Symmetric (Waring-type) rank: NP-hard (Shitov, arXiv:1611.01559), via a symmetrization with \(\mathrm{rank}(T)+4.5(n^2+n)=\) symmetric rank of \(T_{\rm sym}\)
  (as summarized in arXiv:2105.01751); further remarks in Shitov, Pacific J. Math. 334 (2025).
- Slice rank of 3-tensors: NP-hard (Bläser-Ikenmeyer-Lysikov-Pandey-Schreyer, SODA 2021); symmetric slice strength: Brand-Kaski-Wang
  (arXiv:2607.02241, char 0), extended to all fields here (R092, R093). Brand-Kaski-Wang remark that a further quantity is "likely hard" but a
  proof would need Håstad/Shitov-type arguments.

## Candidates
| target | why open / why plausible | tools | estimate |
|---|---|---|---|
| (A) Partition rank of 4-tensors (splits (1,3) and (2,2)) over finite fields | combines slice-type terms (handled by the substitution lemma on antichain supports) with (2,2) terms (handled by forcing, R079-R081); I found no NP-hardness result for partition rank with \(d\ge4\) | substitution lemma for the (1,3) part; need a lower bound that also controls (2,2) products on antichain supports | 10 percent |
| (B) Chow rank of cubics via a Shitov-type symmetrization (\(\mathrm{rank}(T)+c=\mathrm{pr}(T')\)) | avoids the open pr = tr question by gadgets | Shitov's construction, own SAT checks | 5 percent |
| (C) Full strength (Schmidt rank) | block-free forcing needed (F028, round 519) | forcing | 5 percent |

## Choice and first step
Target (A). First step: decide whether, for a multilinear 4-tensor with a Gale-antichain support, a (2,2) product \(g(x_1,x_2)h(x_3,x_4)\) can lower the
hitting-type bound, i.e. whether \(\mathrm{prk}(f)\ge\mathrm{hs}(\mathrm{supp}f)\) can fail; test the R092/R093 instances (hitting set, vertex cover) by computing
partition rank exactly on tiny cases (SAT over \(\mathbb F_2\), set-multilinear 4-tensors) and compare with the hitting value.


## Round 580 assessment
(a) asymptotic subrank / spectrum of graph tensors: highest value now, because the labelling lemma is a tightness certificate and Strassen's formula applies directly. Chosen; result R110.
(b) border slice / partition rank hardness: border slice rank of tight antichain supports may drop below VC (degenerations); needs a new lower-bound tool. Later.
(c) older archive targets: no item reachable with stratification in one round.
(d) C576 general: combinatorial; lower priority than (a).
Next: C580 (asymptotic GR), exact Q(T(x)T) for the path tensor, closed form of h*(G) for paths and cycles.

## Round 584 assessment (subrank)
Graph tensors: evidence for Q = nu (C572), which would make Q easy there. Hypergraph tensors: Q strictly between induced matching and cover, no formula. Key sub-question C584 (Q of direct sums of W). Next: border subrank / quantum functional upper bounds on W^{(+)k}, or switch to a different family where GR or a spectral point pins Q (for tight supports Q~ is known exactly, R110).

## Round 610 assessment (step back)
(a) Barrier-type synthesis: most valuable for the P vs NP narrative but mostly expository unless sharpened into a statement about natural-proof-style lower-bound methods; keep as the writing goal of the paper's discussion section.
(b) Quantum functionals / moment polytopes for non-tight tensors: deep (moment polytope membership has polynomial-time scaling algorithms in some regimes); low chance of a clean hardness result now.
(c) Deciding tightness / freeness / obliqueness: freeness of a support is trivially polynomial; tightness of a support turns out polynomial (R122 below); tightness or obliqueness of a TENSOR (existence of a basis) is a genuinely different, possibly hard question. Chosen this round (quick, concrete).
(d) Analytic rank over F2 for order 3: R105 already gives constant-factor hardness over every fixed field via restriction of scalars; exact complexity over F2 is a #P-type counting question; lower priority.
