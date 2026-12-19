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

## Round 956: C598 holds in characteristic 2 (R226)

For a q x q x q tensor S over a field of characteristic 2 put
  P(S) = sum_{sigma, tau in S_q} prod_{i=1}^q S[i, sigma(i), tau(i)]
(Cayley's first hyperdeterminant reduced mod 2; signs disappear). P(<q>) = 1 (only sigma = tau = id contributes).

Lemma (char-2 Cauchy-Binet). Let X be an n1 x q x q tensor and A a q x n1 matrix over a field of characteristic 2. Then
P((A x I x I) X) = sum_{J subset [n1], |J| = q} det(A[:, J]) P(X[J, :, :]); the same holds in the second and third
factors. Hence for T of format n1 x n2 x n3 and q x n_f matrices A, B, C:
  P((A x B x C) T) = sum_{J1, J2, J3} det A[:, J1] det B[:, J2] det C[:, J3] P(T[J1, J2, J3]).
Proof (first factor). Expanding, P((A x I x I)X) = sum over maps phi: [q] -> [n1] of prod_i A[i, phi(i)] N(phi) with
N(phi) = sum_{sigma, tau} prod_i X[phi(i), sigma(i), tau(i)]. If phi(i) = phi(i') for some i != i', the map
(sigma, tau) -> (sigma o (i i'), tau o (i i')) is a fixed-point-free involution preserving the product (rows i and i'
use the same slice phi(i)), so N(phi) = 0 in characteristic 2. For injective phi with image J, N(phi) = P(X[J]) (P is
invariant under reordering the first index: substitute sigma -> sigma o pi), and summing prod_i A[i, phi(i)] over the
bijections [q] -> J gives per A[:, J] = det A[:, J]. (The transposition (i i') is chosen canonically from phi, e.g. the
lexicographically first repeated pair.) Second factor: prod_i sum_j B[sigma(i), j] X[i, j, tau(i)]; summing over sigma
gives per of the q x q matrix with columns B[:, j_i], which equals its determinant in characteristic 2: it is 0 if the j_i
repeat, and for distinct j_i it is det B[:, J] (a column permutation changes the sign only); grouping by J = {j_i}
gives the claim; the third factor is identical. (Checked on 200 random F2
instances, r956_cb.py.)

Theorem (R226). Over every field of characteristic 2, Q(T) <= nu(supp T) for every 3-tensor T, where nu is the largest
number of support cells pairwise distinct in all three coordinates.
Proof. If <q> = (A x B x C) T, then 1 = P(<q>) = sum det A[:,J1] det B[:,J2] det C[:,J3] P(T[J1, J2, J3]), so some
P(T[J1, J2, J3]) != 0; hence some sigma, tau make T[j1_i, j2_{sigma(i)}, j3_{tau(i)}] != 0 for all i, and these q
support cells are pairwise distinct in every coordinate.

Remarks. (1) This settles C598 over F2 (and over every field of characteristic 2), and contains R224(b) (nu = 1 in
characteristic 2; R224(a) for other fields is not contained). (2) In
characteristic != 2 the involution pairs terms of equal sign (sgn(sigma)sgn(tau) is unchanged), so they add instead of
cancelling, and per != det: this is exactly why F045 (F[Z/2], nu = 1, Q = 2) exists. (3) Full case: T in the
GL-orbit of <n> has P(T) = det A det B det C != 0 (checked on 1200 random F2 instances, r956_full.py), so its support
has a full transversal. (4) Literature (full-text check in the round-957 review): Amanov-Yeliussizov (arXiv:2107.08864) prove invariance of
Cayley's first hyperdeterminant for even order only (Prop. 3.6) and note in Remark 3.4 that for odd order it is symmetric,
not alternating, in direction 1, which is exactly the defect that disappears in characteristic 2; their Thm 1.2 at p = 2,
d = 3 (P(T) != 0 implies full slice rank) is the closest published result and should be cited. Neither the rectangular
characteristic-2 Cauchy-Binet identity nor Q <= nu(supp) was found in the literature checked.

## Round 957: order d and consequences (R227)
Order d. For S of format q x ... x q (d factors) put P_d(S) = sum_{sigma_2,...,sigma_d in S_q} prod_i
S[i, sigma_2(i), ..., sigma_d(i)]. In characteristic 2 the same proof gives Cauchy-Binet in every factor: in the first
factor, compose all sigma_k with the transposition (i i') (a fixed-point-free involution preserving the product when rows
i, i' use the same slice); in factor k >= 2, summing over sigma_k produces the permanent (= determinant) of the columns
of the k-th map, which vanishes unless they are distinct. With P_d(<q>) = 1 this gives Q(T) <= nu(supp T) for every
d-tensor over a field of characteristic 2 (nu = largest set of support cells pairwise distinct in all d coordinates).

Consequences in characteristic 2 (all assuming R226; status PENDING AUDIT):
(a) C572 holds: for the R100 graph tensors T_G (a 3-coloured graph, one cell per edge with the two endpoints in their
    colour parts and a private index in the third part) two cells are coordinate-disjoint iff the edges are disjoint, so
    nu(supp T_G) = nu(G) and nu(G) <= Q(T_G) <= nu(G): Q(T_G) = nu(G), computable in polynomial time. So graph tensors
    cannot give hardness of order-3 subrank in characteristic 2 (they could only in characteristic != 2, where C572 is
    open); the lower bound nu(G) <= Q(T_G) holds over every field and for all nonzero coefficients.
(b) Q(W^{(+)k}) = k in characteristic 2 in one line (supp W is intersecting, nu(supp W^{(+)k}) = k); C584 itself was
    already settled over every field by R142 (round 660), so this is only an alternative proof.
(c) For order 3, nu(supp T) is a 3-dimensional matching number, NP-hard to compute in general; R226 bounds Q by it,
    with equality on the R100 graph tensors and the R119 hypergraph tensors.
(d) The order-3 hardness question in characteristic 2 therefore needs supports where Q < nu(supp) strictly and the gap is
    controlled (the R136 gadgets have nu(supp) = alpha(cell graph) > t).

Independent review of R226 (round 957, proofs/REVIEW_R226_AGENT.md): correct over every field of characteristic 2;
wording fixes applied above. Own checks of the reviewer: identity on 899 random instances per field per seed over F2 and
F4 (0 mismatches; F3 control about 50% mismatches); Q >= nu + 1 tested by SAT on 281 random tensors with nu in {1, 2}:
155 over F2 (up to 5x5x5) and 93 over F4 decided, 0 violations, 33 F4 cases timed out.
Strengthenings noted by the review (part of R227): Q <= pq(T) <= nu(supp T), where pq(T) is the largest q such that
P(T[J1, J2, J3]) != 0 for some q x q x q subtensor (over F2: the number of transversals of that sub-box is odd); and border
subrank <= pq (run the identity over F[[eps]]: if (A x B x C)T = eps^h <q> + O(eps^{h+1}), then P of it is
eps^{hq} + O(eps^{hq+1}) != 0, so some P(T[J]) != 0).

Independent review of R227 (round 960, proofs/REVIEW_R227_AGENT.md): all four claims correct; fixes applied (R142 cited
for C584, 'odd number of transversals' only over F2, border definition stated in the paper, items (a), (c) reworded).

## Auditor revision (2026-12-05, audit run 39)

Second AI audit (audits/AUDIT_TERM_RANK_F2_CLAUDE.md): no gap found in R224, R226, R227; R225 no gap found,
conditional on R220 (not audited by the audit session). Nothing above was changed. Remarks:
1. R224, sharpening: the parenthesis "slice pencil determinant lambda mu^2 - nu^2" should read: the first-coordinate
   slices of the cube are diag(alpha, beta) and antidiag(gamma, delta), with pencil determinant
   alpha beta s^2 - gamma delta t^2; Q = 2 iff this form has two distinct roots in P^1(F). In characteristic 2 the
   equation (s/t)^2 = gamma delta / (alpha beta) has at most one solution in F, also over non-perfect fields.
2. Round 957 (a): the lower bound nu(G) <= Q(T_G) needs the private indices: every cell of T_G has an index used by no
   other cell, so the sub-box spanned by a matching contains the matched cells only. (For general tensors
   nu(supp T) <= Q(T) is false: the all-ones 2 x 2 x 2 tensor has rank 1 and nu = 2.)
3. Round 957 (c): the R119 hypergraph tensors have order >= 4, and Q = nu for them is R119 itself (every field); the
   sentence "For order 3 ..." applies to the R100 graph tensors only.
4. Lemma A: the case |Z| <= 1 is trivial and not mentioned.
5. Independent checks (audits/scripts/audit_term_rank.py, standard library only): Lemma A on all maximal intersecting
   families in ten box formats up to 5 x 5 x 5; the even-cube criterion exhaustively over F_2, F_3, F_4, F_5; all 5949
   intersecting supports in [3]^3 have Q <= 1 over F_2 (complete search, no SAT); the Cauchy-Binet identity on random
   instances over F_2 and F_4 for orders 3 and 4; all 790272 tensors of the orbit of <3> over F_2 have P = 1.

## Auditor note (2026-12-19, audit run 300, pass 2)

Second AI audit, pass 2 (audits/AUDIT_TERM_RANK_F2_CLAUDE.md): no gap found in R224, R225, R226, R227. Nothing
above was changed. The characteristic-2 Cauchy-Binet lemma was verified as an identity of polynomials over F_2
(independent indeterminates for all entries) in formats up to q = 3 in 4 x 4 x 4 with maps in all three legs,
q = 4 in 5 x 4 x 4 for each single leg, and orders 4 and 5 at q = 2 (audits/scripts/audit_term_rank_pass2.py).
The literature statements of Remark (4) are still not verified by the audit session.
