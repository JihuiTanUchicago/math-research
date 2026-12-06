# Slice functions as a route to NP not in P/poly (queue item 52)

## 1. Setting and known facts (round 1127)
A k-slice function on n variables is 0 below Hamming weight k, 1 above weight k, arbitrary on weight k; for any f the
slice f^[k] = (T_k AND f) OR T_{k+1}. Known (abstracts via web search):
- Berkowitz (Valiant, SIAM J. Comput. 15, 1986, "Negation is powerless for Boolean slice functions"): for slice
  functions, monotone circuit size <= O(general size) + O(n (log n)^2).
- Wegener: monotone circuits for slice functions are "set circuits"; all known monotone lower-bound methods fail in
  their present form for slice functions; the canonical slices of Boolean convolution, Nechiporuk sums and CLIQUE have
  linear monotone complexity.
- For every f there is k with C(f)/n - O(1) <= C(f^[k]) <= C(f) + O(n) (Savage's lecture notes).
Hence a superpolynomial monotone lower bound for some slice of an NP function is equivalent to NP not in P/poly
(up to the factor n). Bearing: direct.

## 2. Computation: negation gives nothing on small slices (round 1127)
experiments/s34/r1127_slicemin.py computes exact minimum circuit size by SAT (pysat CaDiCaL), monotone {AND2, OR2}
versus general {AND2, OR2, NOT} with NOT counted, for 2-slice functions on 4 variables up to variable permutation.
Output (experiments/s34/r1127_out.txt): 11 classes, all solved, L_mon = L in every class (max gap 0; mean 4.91 for both;
largest 7). The run for 5 variables (2-slices, 40 sampled classes) did not finish in 540 s and gave no output.
So at this size the additive O(n log^2 n) of Berkowitz is not even needed: negation is exactly useless on these slices.

## 3. Plan
(a) Locate the exact failure of each monotone technique on slices: approximation method (the test distributions of
Razborov / Alon-Boppana live on different weights: minterms k-cliques with C(k,2) edges vs maxterms complete
(k-1)-partite graphs with many edges; on one slice both sides must have the same weight); KW games (on a slice the
monotone KW game restricted to equal-weight pairs is the general KW game, so a monotone depth bound on a slice is a
general depth bound); Lemma D0 (restrictions keep slices but OR-compositions are not slices).
(b) Look for a slice-compatible measure: e.g. a weighted approximation method where the positive and negative test
inputs both lie on weight k (balanced test pairs), and quantify for which functions such pairs can have the
sunflower/robustness properties the method needs.
