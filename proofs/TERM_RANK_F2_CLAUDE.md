# Term-rank inequality for subrank over F2 (queue item 27, from round 952)

C598 (round 598): is Q(T) <= nu(supp T) for every 3-tensor T, nu = largest set of support cells pairwise distinct in all
three coordinates (the analogue of rank <= term rank for matrices)? False in characteristic != 2 (F045: the structure
tensor of F[Z/2], cells (0,0,0), (0,1,1), (1,0,1), (1,1,0), is intersecting, nu = 1, but F[Z/2] = F x F gives Q = 2 when
2 is invertible). Over F2 every tensor is a 0/1 support, F2[Z/2] = F2[x]/(x+1)^2 is local and Q = 1.

## Round 952 data
Threshold 2 (C952: intersecting support => Q_F2 <= 1). r952_c598.py enumerates the maximal intersecting families
(maximal cliques of the "share a coordinate" graph) in [m]^3, skips families inside one slice (slice rank 1), and tests
Q >= 2 over F2 by SAT on every subset not inside a slice:
- m = 2: 16 maximal families (all of size 4), 18 supports tested, none with Q >= 2.
- m = 3: 90 maximal families (sizes 4, 7, 9), 1512 supports tested, none.
- m = 4: 508 maximal families (sizes 4, 10, 16; the 16 are slices), 44336 supports tested, none (48 s).

## Round 953: C952 proved (R224)

Lemma A (intersecting families in [m]^3). Let Z be a family of cells in X1 x X2 x X3 in which every two cells share a
coordinate. Then Z is contained in (i) a star {c : c_f = a} for some f and a, or (ii) a majority family
M(p) = {c : c agrees with p in at least two coordinates} for some cell p, or (iii) an even cube
E = {(a,b,c), (a,b',c'), (d,b,c'), (d,b',c)} with a != d, b != b', c != c'.
Proof. If every two distinct cells share at least two coordinates, take distinct u = (a,b,c), v = (a,b,c') (after
renaming coordinates). A cell w with (w1, w2) != (a, b) shares two coordinates with u only if w3 = c, and with v only if
w3 = c', which is impossible; so Z lies in the star {(a,b,.)} (in particular in {c_1 = a}).
Otherwise some u = (a,b,c), v = (a,b',c') share exactly coordinate 1. A cell w with w1 != a must meet u in coordinate 2
or 3 and v in coordinate 2 or 3, so (w2, w3) is (b, c') or (b', c). Two off-a cells (x, b, c') and (y, b', c) share a
coordinate only if x = y. Hence either
 - there is no off-a cell: Z is in the star {c_1 = a};
 - all off-a cells are of one type, say (x, b, c'): an on-a cell (a, y, z) must meet them, so y = b or z = c', and Z lies
   in M((a, b, c')); the other type gives M((a, b', c));
 - both types occur: then all off-a cells have the same first coordinate d, and an on-a cell (a, y, z) must satisfy
   (y = b or z = c') and (y = b' or z = c), i.e. (y, z) in {(b, c), (b', c')}; so Z lies in the even cube on
   {a, d} x {b, b'} x {c, c'}.

Theorem (R224). (a) Over every field, a 3-tensor whose support is intersecting (nu(supp T) = 1) and does not contain
a full even cube has subrank Q(T) <= 1. (b) Over F2 every 3-tensor with intersecting support has Q(T) <= 1. (c) This is
sharp in characteristic != 2: the full even cube with all coefficients 1 is the structure tensor of F[Z/2], Q = 2 (F045).
Proof. By Lemma A the support lies in a star, in some M(p), or in an even cube.
 - Star: slice rank 1, so Q <= 1.
 - Inside M(p), p = (a, b, c'): T = x (x) e_b (x) e_c' + e_a (x) y (x) e_c' + e_a (x) e_b (x) z, where x, y, z collect the
   cells off p in each coordinate together with the coefficient of p (put into z). This is the image of
   W = e1 e0 e0 + e0 e1 e0 + e0 e0 e1 under e0 -> e_a, e1 -> x; e0 -> e_b, e1 -> y; e0 -> e_c', e1 -> z, so T <= W and
   Q(T) <= Q(W) = 1.
 - Inside an even cube with at most three cells: if two cells are missing, the remaining two share exactly one
   coordinate and lie in a slice; three cells, e.g. (a,b,c), (a,b',c'), (d,b,c'), all agree with p = (a, b, c') in two
   coordinates, so they lie in M(p) (each triple of an even cube does, by symmetry).
 - Over F2 the full even cube (coefficients 1) is the structure tensor of F2[Z/2] = F2[e]/(e^2), e = 1 + g; in the basis
   1, e its cells are (0,0,0), (0,1,1), (1,0,1), which agree with (0,0,1) in two coordinates, so it is W up to relabeling
   and Q = 1.
Remarks. The classification is elementary and very likely folklore (intersecting families in products are a classical
topic); it was checked on all maximal intersecting families in [m]^3, m <= 5 (r953_classify.py: only stars, majority
families and even cubes occur). It explains the F2/char-0 difference of F045: the even cube is the only intersecting
configuration whose tensor is not dominated by W. Sharpening (independent review, round 954): for a full even cube with
coefficients alpha, beta, gamma, delta, Q = 2 iff char F != 2 and alpha beta gamma delta is a nonzero square (slice pencil
determinant lambda mu^2 - nu^2; checked by brute force over F3); hence (b) holds over every field of characteristic 2.

Independent review (round 954, proofs/REVIEW_R224_AGENT.md): correct, no required fixes; sharpening above adopted.

## Round 954: search for nu = 2 supports with Q >= 3 over F2
r954_nu2.py: unions of two maximal intersecting families (stars, majority families, even cubes; each cell kept with
probability 0.8) and random supports, filtered by nu = 2, SAT test of Q >= 3 (20 s limit): m = 4: 3950 supports
(3949 unions, 1 random), all Q <= 2; m = 5: 451 unions, all Q <= 2. No unknowns.

## Round 955: reduction to vertex-critical supports; nu = 2 data
Lemma (R225). Let F be any field and k >= 1. Suppose Q(T') <= nu(supp T') for all tensors T' over F with
nu(supp T') <= k - 1. If T has nu(supp T) = k and some value v (in some coordinate) meets every maximum matching, i.e.
deleting the cells through v lowers nu, then Q(T) <= k. Hence a minimal counterexample to Q <= nu over F is
vertex-critical: for every value v, the support without the cells through v still has nu = k.
Proof. Deleting the slice of v is the restriction to the complement of v in that coordinate; T is that restriction plus
a slice-rank-one tensor, so Q(T) <= Q(T') + 1 by R220 (Q(B + C) <= Q(B) + sr(C)), and nu(supp T') <= k - 1.
(For k = 1 the vertex-critical intersecting supports are exactly the non-star ones, handled by R224.)
Data (r955_crit.py; unions of 2-3 random R224-type families with random thinning, filtered by nu = 2 and vertex-
criticality, SAT test of Q >= 3 over F2, 20 s limit): m = 4: 4118 vertex-critical nu = 2 supports (7 to 18+ cells), all
Q <= 2; m = 5: 798, all Q <= 2; no unknowns. (Non-critical: 6479 and 941; these are covered by R225 and R224.)
