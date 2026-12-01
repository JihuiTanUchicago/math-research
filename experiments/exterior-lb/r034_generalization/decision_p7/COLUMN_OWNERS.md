# R034 computational checkpoint: compiling known pairing digits

Let C_uv be the vector of the pure coefficients at the moving pair uv
in the rho active factor rows, in their existing encoder order.
For a target x y z w, write a,b,c for the parities contributed by
xy|zw, xz|yw, xw|yz. Since a+b+c=1 over F2, a fixed digit a+2b
determines all three. If a=1, at least one summand contains zw in
a pure factor. Hence C_zw is nonzero. The identical argument gives
C_yw nonzero when b=1 and C_yz nonzero when c=1. The implementation
asserts these necessary conditions and retains the coefficient equations.

For the complete all-threes word all three bits are one at every target.
Two different target triples cannot share a pair, so this forces 42
different nonzero columns. Each earlier projection box includes a singleton
pair from its defining target triple. Its OR clause therefore already has
a true literal. This accounts for all 2660 old clauses without evaluating
any nonsingleton projected columns. For shorter prefixes only clauses
containing an explicitly forced singleton pair are removed. The all-threes
word is invariant under coordinate permutations: they permute the three
ones and permute target positions. Its full-word comparisons are tautologies.

Sort the 42 pairs lexicographically. In each nonzero column there is exactly
one least nonzero active-row index i in 0,...,rho-1. Branch i asserts zeros
before i and one at i, leaving all later coordinates free. Thus branching
partitions normalized solutions disjointly and exhaustively, even when
some children turn out empty. No permutation or additional normalization
is applied after choosing i. A path of such indices addresses successive
columns. The frontier auditor checks prefix-freeness and the exact sum of
rho^(-depth) over these paths before counting their parent parity word once.
This replaces repeated doubling of the timeout on the identical all-threes
leaf whenever an unbranched column remains.

Reproduction from the decision directory:
    python check_prefix_columns.py
    python decide.py 2 14 --template --full-word --cube 11111112222222 --seconds 25
    python verify.py columns-control2.log 2 14
    python decide.py 3 14 --template --full-word --cube 11111112222222 --seconds 25
    python decide.py 3 9 --gauge --full-word --cube 33333333333333 --seconds 120
    python audit_frontier.py

The harmonic prefix is computed from the previously multiplied witness.
The nonharmonic template also fails the independent fixed-support criterion
in check_compact.py. Neither template result closes any unrestricted rank.
