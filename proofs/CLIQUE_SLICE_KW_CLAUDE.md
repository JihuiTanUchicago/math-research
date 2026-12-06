# The equal-weight KW game of CLIQUE slices (queue item 53)

## 1. Setting (round 1131)
For m, k, e let X = graphs on [m] with e edges containing a k-clique, Y = k-free graphs with e edges, and
KWS(m, k, e): Alice gets x in X, Bob y in Y, they output an edge in x \ y. By Lemma LW1 (proofs/SLICE_FUNCTIONS_CLAUDE.md
Section 5) the formula depth (and monotone formula depth) of the e-slice of CLIQUE_k equals CC(KWS(m, k, e)) up to
O(log^2 n), n = C(m,2); by Lemma CS the interesting range is C(k,2) + omega(k) <= e < t(m, k-1).

## 2. Computation: fooling sets (round 1131)
experiments/s35/r1131_kwfool.py, output r1131_out.txt (greedy search; a pair set is accepted when the crossed pairs
have no common valid answer, a sufficient fooling condition):
| m | k | e | n | |X| | |Y| | fooling set found | depth bound |
| 5 | 3 | 4 | 10 | 70 | 140 | 7 | >= 3 |
| 5 | 3 | 5 | 10 | 180 | 72 | 8 | >= 3 |
| 6 | 3 | 6 | 15 | 3445 | 1560 (sampled 600 x 600) | 7 | >= 3 |
| 6 | 3 | 7 | 15 | 5775 | 660 (sampled 600 x 600) | 7 | >= 3 |
The fooling sets stay at about n^(0.8) or below and give only about log2 n, the trivial bound for a function of n
variables. Calibration: fooling sets for KW relations are known to be weak (they cannot exceed the number of answers
squared in this form); stronger measures are needed (rank / Karchmer-Kushilevitz-Nisan LP, information complexity).
Bearing: calibration only.
