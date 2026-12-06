# Threshold degree of Clique (queue item 47, from round 1108)

Route link. The threshold degree (sign degree) of a Boolean function is the least degree of a real polynomial whose sign
equals the function; lower bounds on it give lower bounds for LTF o AND circuits (threshold of conjunctions: a degree-d
lower bound forbids any such circuit with bottom fan-in < d), for perceptrons, and, through pattern-matrix methods, for
PP / unbounded-error communication and depth-two threshold circuits with small bottom weights. Depth-two and depth-three
threshold circuits for Clique were pursued in items 45-46 (R241-R251) and reached the limits F138, F139; threshold degree
is a different measure in the same family where the exponent for Clique is not known (web search, round 1108: no
statement found for the threshold degree of K-Clique).

## 1. Round 1108: first bounds (R252)

Lower bound. parity_L is a projection of (L+1)-Clique on 2L vertices (walk gadget: classes {v(0,0)}, {v(j,0), v(j,1)} for
1 <= j < L, {v(L,1)}; consecutive layers joined by the literal [t = s xor a_j], all other cross-class pairs constant 1).
Check: exhaustive for L = 1..10 (experiments/s31/r1108_parity_clique.py, r1108_out.txt: 0 mismatches). Substituting
literals and constants does not increase the degree of a sign-representing polynomial, and parity_L has threshold degree
L (Minsky-Papert). Padding with isolated vertices: for every N >= 2L, thrdeg((L+1)-Clique on N vertices) >= L. In
particular thrdeg(K-Clique on N vertices) >= min(K - 1, N/2).

Upper bounds. (i) K-Clique is an OR of C(N,K) conjunctions of width C(K,2), so sum of the term indicators minus 1/2 is a
sign representation of degree C(K,2). (ii) Klivans-Servedio: every s-term DNF on n variables has threshold degree
O(n^(1/3) log s); with n = C(N,2), s = C(N,K) <= 2^N: thrdeg(K-Clique) = O(N^(5/3)).
So for K = Theta(N):  Omega(N) <= thrdeg(K-Clique on N vertices) <= O(N^(5/3)).

Open (C1108): close the gap. A lower bound beyond N needs a function with threshold degree >> N whose DNF and CNF have
<= 2^N terms (R241 Lemma 2), e.g. compositions such as OR_a o AND_b o parity-type functions stored on edges (the edge
storage of R244 lets truth tables have N^2 bits); the Klivans-Servedio bound shows the exponent cannot exceed 5/3.
Bearing on P vs NP: indirect (threshold degree is a lower-bound measure for weak threshold models); calibration of the
Clique function in that measure.
