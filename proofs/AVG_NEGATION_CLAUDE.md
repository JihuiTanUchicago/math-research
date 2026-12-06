# Average-case negation-limited lower bounds (queue item 54)

## 1. Lemma AV (round 1134): exponential-loss transfers stop at (1/2) log n
Setting. A transfer theorem of loss c^t (c > 1) says: if a monotone f is (1/2 + delta)-hard for monotone circuits of
size s and depth d under a distribution D (no such circuit agrees with f on more than a 1/2 + delta fraction), then f is
(1/2 + c^t delta)-hard for circuits of the same size and depth with t NOT gates. Rossman's transfer (Holley coupling,
product distributions, balanced f) has c^t replaced by 2^(t+1) - 1.
Lemma AV. Under the uniform distribution no transfer of loss c^t can certify hardness (agreement < 1) for
t >= (1/2 + o(1)) log2 n / log2 c, for any monotone f.
Proof. By O'Donnell-Wimmer (FOCS 2009, as cited by Rossman) every monotone f has agreement 1/2 + Omega(log n / sqrt n)
with some function in mNC1, so the best possible delta for size poly(n) and depth O(log n) is Omega(log n / sqrt n); the
transferred bound 1/2 + c^t delta is >= 1 as soon as c^t >= sqrt n / O(log n), i.e. t >= (1/2) log2 n / log2 c - O(log log n / log c). []
So Rossman's (1/2 - eps) log n is the limit of exponential-loss transfers (c = 2), and going beyond needs a transfer with
loss c^t for c -> 1, i.e. subexponential in t, or a non-transfer argument. Lemma D0 (worst case) has no loss at all, which
motivates looking for an average-case analogue.
## 2. Obstacle for an average-case Lemma D0 (round 1134)
Lemma D0 case A uses B(h, 0) = 1 and monotonicity to get B(h, y) = 1 for ALL y; under a product distribution the zero
assignment of the other half has exponentially small probability, and replacing 0 by a typical zero-of-g assignment z
loses monotonicity (B(h, y) >= B(h, z) only for y >= z). Case B fixes the other half to 0, again an exponentially
unlikely event, so errors measured under D cannot be controlled after conditioning. Any average-case version must
replace the all-zero point by a distributional statement (e.g. a p-biased random restriction that keeps g's hardness on
the free half and sends the other half to "0 with high probability" for g), which is the task of the next rounds.
Bearing: direct (route definition and a barrier for the existing method).
