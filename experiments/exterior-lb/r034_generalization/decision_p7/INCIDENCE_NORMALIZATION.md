# R034 direct decision checkpoint: incidence symmetries of the parity word

Work over the exterior algebra on 23 generators over F2. Write the target quartets as
q(r,b) = {x_r, y_b, z_(r+b), w_(r+lambda*b)} for r=0,1 and b modulo seven.
A solution is a sum of seven products of quadratic factors. Its pure rank rho is
the dimension of the span of their projections after setting x_0=x_1=0.

## Coordinate group

Remove x_r from each quartet to obtain two partitions of the 21 moving symbols
into triples. Form a bipartite graph on the seven triples in each row. A moving
symbol is the edge between its two containing triples. Each left-right
intersection has size at most one: its three possible index differences are
0, 1 and the inverse of lambda, which are distinct for both parameters here.
All seven right neighborhoods are distinct (checked directly in incidence.py).

Every permutation preserving the target permutes the two x's among themselves:
they occur seven times and every other variable occurs twice. It therefore
induces a graph automorphism preserving or swapping the sides. Conversely such
an automorphism maps edge variables by their endpoint pairs and row variables
by its side action. This recovers the entire coordinate permutation, and it
preserves the target coefficient by coefficient.

Enumerate all 7! left permutations. A left permutation extends exactly when
it permutes the right neighborhoods, and then the right permutation is forced.
Compose each extension with the explicit side swap from first_digit.actions
to obtain the reversing coset. The reproducible counts are 28 and 336 for
lambda two and three respectively.

## Action on the exact model

For each target quartet let a,b,c be the coefficient contributions from
the three pair partitions xy|zw, xz|yw, xw|yz, in that order. Each includes both
orders of the two factors and sums over all seven products. Since the target
coefficient is one, c=1+a+b over F2. Thus the digit a+2b (integer encoding)
determines the entire triple. A coordinate permutation permutes these three
entries at each quartet according to its actual incident edge images. This
local permutation can depend on the quartet. Sort quartets by (row,index).
For each group element g the implementation stores a source index s_j and a
four-entry digit permutation h_j at every destination j. Then
(gw)_j=h_j(w_(s_j)).

Every exact solution has a coordinate image with lexicographically least word
in its orbit. Coordinate permutations preserve the pure projection and its rank.
Reapplying the factor gauge preserves every pairing contribution: each is the
symplectic pairing of the two corresponding 14-component coefficient columns.
This proves compatibility with the existing gauge and exact rank constraints.
The unrestricted model can therefore impose w <= gw for every element.
For the restricted control the explicit support is transported to a minimizing
image of its all-one factors. The restricted negative run has no bearing on the
unrestricted decision.

For a position cycle of s, substitute its digit equations until returning to
the starting position. The number of choices is the fixed-point count of the
composed local digit permutations. Multiply across cycles and average over g
(Burnside's lemma). This counts precisely the orbits of the formal word space;
it imposes no realizability claim. The nonharmonic count falls from 6,394,144
to 804,460. The harmonic count is 9,595,762.

## Certified prefix pruning

If a known prefix determines the transformed digits up to a first strict
decrease with all preceding digits equal, every completion has a strictly
smaller image. Store the group index with each skipped prefix. For instance,
element 2 at lambda three fixes the first two positions, acts identically on
the first digit and swaps digits 0 and 1 at the second. Thus every 01 prefix
has an image starting 00, independently of the remaining twelve digits.
audit_frontier.py replays the improvements and verifies disjoint raw coverage
at each rank. Such a skip identifies equivalent searches and supplies no
infeasibility certificate for a rank.

## Reproduction

Run from this directory using Python and libz3:
```
python incidence.py
python check_incidence.py
python decide.py 2 14 --template --full-word --seconds 45 > control.log
python verify.py control.log 2 14
python decide.py 3 14 --template --full-word --seconds 45
python audit_frontier.py
```
resume.py processes the next unrestricted leaf, with the full incidence
normalization. The committed leaf logs record the exact parameters and
outcomes. Timeout leaves remain covered by children or by a scheduled retry.
