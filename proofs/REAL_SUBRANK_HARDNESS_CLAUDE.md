# Queue item 33 (from round 974): order-3 subrank over the reals, a real-algebraic route to hardness

## Why a new mechanism
Every support parameter fails on the gadgets Z(phi) in every characteristic (F129, extended round 973), closed bounds
fail (F116), and over a fixed finite field any proof of (H_F) must avoid short refutation certificates (F126). Over R
the situation is different: Q_R(T) >= k is a statement of the existential theory of the reals, and a reduction may use
sign conditions (real roots, positivity), which are neither closed in the Zariski sense nor certified by short NP
witnesses. Tensor rank is ER-complete over R and its hardness comes from algebraic encodings of polynomial systems
(Schaefer-Stefankovic, arXiv:1612.04338), not from support combinatorics. Target: NP-hardness (ideally ER-hardness) of
deciding Q_R(T) >= k for order-3 tensors, possibly for a FIXED k. Over a fixed finite field a fixed target is polynomial
(R141, n^{O(q r^3)}), so a fixed-k hardness result over R would be a genuinely real phenomenon.

## Step 1 (round 974): the threshold k = 2
Characterisation (any field F; elementary, not registered). Q_F(T) >= 2 iff there are x_1, x_2 in F^{n_1},
y_1, y_2 in F^{n_2} such that T(x_1, y_1, .) and T(x_2, y_2, .) are linearly independent modulo
W = span{T(x_1, y_2, .), T(x_2, y_1, .)}. (A restriction to <2> is (A, B, C) with rows x_i of A, y_j of B; C exists iff
C T(x_i, y_j, .) = delta_ij e_i is solvable, i.e. iff the diagonal values are independent modulo W.) Hence, with
r = dim W in {0, 1, 2}, the condition needs n_3 >= r + 2:
- n_3 >= 4: the case r = 2 is a nonempty Zariski-open condition as soon as it holds for one complex point, and real points
  are Zariski dense, so for such formats the real and complex answers agree on the open stratum; hardness cannot come from
  it.
- n_3 = 2 (matrix pencils): only r = 0 is possible: Q >= 2 iff there are x_1, x_2, y_1, y_2 with T(x_1, y_2) = T(x_2,
  y_1) = 0 and T(x_1, y_1), T(x_2, y_2) independent in F^2. Expected to be decided by the real Kronecker canonical form
  (polynomial time); to be checked, not claimed.
- n_3 = 3 (nets of matrices): r in {0, 1}; no canonical form exists (wild), so this is the first format where real
  hardness at k = 2 is plausible.
Real versus complex already differs at 2 x 2 x 2: the structure tensor of C as an R-algebra has Q_C = 2 but Q_R = 1
(x_1 y_2 = 0 forces x_1 = 0 or y_2 = 0 in a field); in general Q_R(T) >= 2 for 2 x 2 x 2 iff Cayley's hyperdeterminant is
positive (the GL-orbit of <2> over R).

## Plan (budget 974-983)
1. n_3 = 2: confirm polynomial-time decidability of Q_R >= k for real pencils via the Kronecker form (literature).
2. n_3 = 3, k = 2: look for an encoding of an NP-hard real feasibility problem (Hillar-Lim: real bilinear system
   feasibility; or nonnegativity of quartic forms, which is NP-hard) into the r = 0 / r = 1 conditions, controlling the
   escape routes through the other stratum.
3. General k: an encoding of a real polynomial system into Q_R(T) >= k in the style of Schaefer-Stefankovic, or a
   conditional theorem.
Literature (round 974): Biaggi-Draisma-Eggleston, Real subrank of order-three tensors (arXiv:2503.17273) study typical real
subranks of small formats and give no complexity results; no hardness result for real subrank was found.

## Round 975: threshold 2 is linear algebra over R (R231); C974 has a negative answer
Theorem (R231). Let T be a real n_1 x n_2 x n_3 tensor, M(c) = sum_k c_k T[:, :, k], and let L(T) be the linear span of
the 2 x 2 minors det M(c)[{i, i'}, {j, j'}], viewed as quadratic forms in c in R^{n_3}. Then Q_R(T) >= 2 if and only if
dim L(T) >= 2, or L(T) is spanned by one indefinite form. In particular Q_R(T) >= 2 is decidable in polynomial time
(exact rank and inertia computations over Q for rational T). Over C (and any algebraically closed field of
characteristic != 2) the same holds with "indefinite" replaced by "of rank >= 2".
Proof.
(a) Q_R(T) >= 2 iff some restriction S = (A x B x C)T, A in R^{2 x n_1}, B in R^{2 x n_2}, C in R^{2 x n_3}, has positive
Cayley hyperdeterminant: the real GL_2^3-orbit of <2> is {Delta > 0} (real 2 x 2 x 2 tensors with Delta > 0 have real
rank two with independent factors; Delta < 0 gives the C-over-R type, Delta = 0 the degenerate types, de Silva-Lim 2008),
and Delta changes by the positive factor (det g_1 det g_2 det g_3)^2 under GL_2^3.
Self-contained argument (review round 975, P1): if Delta(S) > 0 the slice pencil has two distinct real roots; the slice
at each root is nonzero (else S_1, S_2 are proportional and Delta = 0), hence of rank 1; the two left vectors are
independent and so are the two right vectors (else the whole pencil has rank <= 1 and Delta = 0); so S ~ <2>.
(b) Delta(S) is the discriminant of the binary quadratic (s, t) -> det(s S_1 + t S_2) of the two third-factor slices.
For S = (A x B x C)T this binary form is the restriction of f_{A,B}(c) = det(A M(c) B^T) to the row space of C. A real
quadratic form has a plane on which it is indefinite (positive discriminant) iff it is indefinite. So Q_R(T) >= 2 iff
some f_{A,B} is indefinite.
(c) Write A, B with rows a_1, a_2 and b_1, b_2. Then F(a_1, a_2, b_1, b_2) := f_{A,B} =
sum a_{1i} a_{2i'} b_{1j} b_{2j'} (M_{ij} M_{i'j'} - M_{ij'} M_{i'j}) is a multilinear map into quadratic forms whose
image spans L(T) (by Cauchy-Binet every f_{A,B} lies in L(T), and coordinate choices of the rows give each minor; P2). If Q_R(T) <= 1, every value of F is semidefinite. Fixing three arguments, the values form a linear
space of semidefinite forms; such a space has dimension <= 1 (if K is the cone of positive semidefinite forms in a plane
P, then P = K u (-K), so the closed convex cone K is at least a half-plane and contains a line {tu}, whence u = 0).
A multilinear map all of whose one-variable partial maps have rank <= 1 has image in a line (if F = 0 trivially; otherwise the arguments
for which all intermediate values are nonzero form a nonempty Zariski-open set, on which changing one argument at a time
keeps the value on the line of the first; 'F(y) in the line' is closed, so Zariski density finishes; P3).
So L(T) is spanned by one semidefinite form (or is 0). Conversely, if L(T) = R S with S semidefinite (or L = 0), every
f_{A,B} is semidefinite and Q_R(T) <= 1 by (b).
Over C, (a) becomes "Delta != 0" and (b) "the restriction to some plane has nonzero discriminant", which fails for all
planes iff the form is a square of a linear form; a linear space of squares has dimension <= 1.
Checks (experiments/s25/r975_q2.py): <2>, the even cube: Q_R >= 2; W, C over R: Q_R = 1; quaternion multiplication
tensor: dim L = 10, Q_R >= 2 (agrees with Biaggi-Draisma-Eggleston: Q = 2); 200 random sparse +-1 tensors of formats up to
3 x 3 x 3: criterion versus numerical search for a restriction with Delta > 0: 0 mismatches (126 with Q >= 2, 74 with
Q = 1).
Literature: Christandl-Gesmundo-Zuiddam (arXiv:2212.01668, Theorem 1.10) classify Q(T) = 1 over algebraically closed
fields (a rank-one flattening, or T equivalent to W in both directions: the tangential variety); they do not treat R and
give no criterion of this linear-algebra type. Seigal-Sturmfels (Real rank two geometry, arXiv:1609.09245) characterise
real border rank <= 2 by nonnegative 2 x 2 x 2 sub-hyperdeterminants.
Consequence for item 33: real hardness cannot come from the threshold 2 (C974 answered negatively). The real-algebraic
phenomenon at k = 2 is exactly semidefiniteness of one quadratic form. Next: threshold 3 (does the analogous statement
"Q_R(T) >= k iff some restriction to k x k x k has a positive-type invariant" reduce to a semidefinite or polynomial
condition, or can it encode an NP-hard sign condition?), or general k with k growing.
What real hardness would and would not imply: NP-hardness over R would settle the complexity of order-3 subrank over R
(open), but not over finite fields, so it would give no information on (H_F); conversely (H_F) over F_p says nothing about
R. Over a fixed finite field every fixed threshold is polynomial (R141), so real fixed-threshold hardness would be a
genuinely real phenomenon.

Independent review of R231 (round 975, proofs/REVIEW_R231_AGENT.md): correct in both directions, over R and over
algebraically closed fields of characteristic != 2; editorial fixes P1-P3 applied above. Reviewer checks
(experiments/s25/review_r231): Delta > 0 => <2> on 1571 random tensors; the C-over-R tensor embedded in five formats
under random GL (dim L = 1, PSD rank 2) gives Q_R = 1; explicit (A, B, C) from the proof give Delta > 0 for all 276
criterion-True tensors of 400; criterion-False tensors have max normalised Delta 1.7e-17. Literature: not found
(Biaggi-Draisma-Eggleston Lemma 4.7 is only necessary; CGZ Theorem 1.10 is over algebraically closed fields); new but
elementary.

## Round 976: fixed threshold with one fixed dimension is polynomial over R (R232)
Theorem (R232). For fixed k and fixed n_3, deciding Q_R(T) >= k for rational n_1 x n_2 x n_3 tensors takes polynomial time
(by symmetry, any one of the three dimensions may be the fixed one).
Proof. Q_R(T) >= k iff there are x_1, ..., x_k in R^{n_1} and y_1, ..., y_k in R^{n_2} such that, with v_ij =
T(x_i, y_j, .) in R^{n_3}, the diagonal vectors v_ii are linearly independent modulo W = span{v_ij : i != j} (then a
k x n_3 matrix C with C v_ij = delta_ij e_i exists; conversely the rows of A, B of a restriction to <k> give such x, y).
The map Phi: (x, y) -> (v_ij) is a quadratic (bilinear) map R^N -> R^m with N = k(n_1 + n_2) and m = k^2 n_3 fixed.
The witness condition is "Phi(x, y) lies in S", where S subset R^m is defined by sign conditions on a fixed family of
minors of the n_3 x k^2 matrix (v_ij) (rank of all columns minus rank of the off-diagonal columns equals k); the family
has a size and degrees (<= n_3) bounded in terms of k and n_3 only. Grigoriev-Pasechnik (Comput. Complexity 14 (2005)
20-52) compute, for a quadratic map Q: K^N -> K^m over a real closed field and a polynomial p of degree d, sampling points
meeting every connected component of Z(p(Q(X))) in (dN)^{O(m)} operations; they work over any real closed field, so the
standard reduction from realizable sign conditions of a fixed family P_1, ..., P_s (in Y) to algebraic sets defined by
sums of squares of polynomials P_j +- eps (infinitesimal eps; Basu-Pollack-Roy, Algorithms in Real Algebraic Geometry,
Ch. 13) yields points meeting every realizable sign condition of (P_j o Phi), with s fixed. Testing the finitely many
sample points decides the existence of a witness. Time (N)^{O(k^2 n_3)} times a function of k and n_3.
Corrected proof (independent review round 976, proofs/REVIEW_R232_AGENT.md; replaces the infinitesimal / BPR step,
which Grigoriev-Pasechnik do not state and whose bit complexity was not covered). Scale T to integer entries. Since
rank(all columns) <= rank(off-diagonal columns) + k, the witness condition is the disjunction over r = 0, ..., n_3 - k of:
all (r+1)-minors of the off-diagonal block vanish and some (r+k)-minor of the full n_3 x k^2 matrix is nonzero. Let F_r and
G_r be the sums of squares of these two families of minors, Q' = (Phi(x, y), t^2) (m + 1 quadratic components) and
p_r(Y, s) = F_r(Y) + (s G_r(Y) - 1)^2, of degree <= 4 n_3 + 2. As G_r >= 0, G_r != 0 iff s G_r = 1 has a solution s = t^2.
So Q_R(T) >= k iff Z(p_r(Q')) is nonempty for some r. Grigoriev-Pasechnik (Comput. Complexity 14 (2005) 20-52),
Theorem 1.2 with its bitsize clause for D = Z and Corollary 1.6 (emptiness), decide this in (dN)^{O(k^2 n_3)} operations on
integers of bitsize (dN)^{O(k^2 n_3)} L (L the input bitsize): polynomial bit complexity for fixed k and n_3. Novelty is
modest (a routine application); no complexity result for real subrank was found in the literature.
Consequences for item 33: real fixed-threshold hardness, if it exists, needs all three dimensions unbounded (the
condition then involves unboundedly many quadratic forms). Nets (n_3 = 3) are polynomial for every fixed k, so C974's
format restriction was misguided. Natural remaining targets: (a) fixed k, all dimensions growing (no polynomial algorithm
known: the restriction equations C T(x_i, y_j) are cubic, and a generic projection of the third factor to dimension k^2
need not preserve witnesses uniformly); (b) growing k (the analogue of the finite-field question, where F126 does not
apply over R).
Finite-field analogue of R231 (remark, odd q; proved round 977): a 2 x 2 x 2 tensor S over F_q is equivalent to <2> iff
Delta(S) is a nonzero square. (If Delta is a nonzero square, the slice pencil det(s S_1 + t S_2) has two distinct roots in
P^1(F_q), and the P1 argument of the R231 review applies verbatim; conversely Delta(<2>) = 1 and Delta changes by the
square (det g_1 det g_2 det g_3)^2.) As in R231 (b), Q_{F_q}(T) >= 2 iff some f_{A,B} has a restriction to a plane that is
a binary form with nonzero square discriminant, i.e. a product of two independent linear forms over F_q. Unlike R, this
is not a linear-algebra condition on L(T) alone (the semidefinite-space lemma has no F_q analogue); fixed thresholds over
F_q are polynomial anyway (R141). Not registered.

## Round 977: numerical (H_R) test on the 26-cell gadget (inconclusive)
Levenberg-Marquardt over R for (A x B x C) T = <q> on the 26-cell conflict gadget (x x x)(-x -x -x) (dims 14 x 15 x 19,
t = 12, nu_ind = 11; experiments/s25/r977_lm26.py): q = 11 best residual 1.260e-04 after 2 starts (121 s), q = 12 best
residual 4.888e-04 after 4 starts (373 s). The control q = 11 (attainable exactly via an induced matching) did not converge
either, so the run says nothing about q = 12; random-start LM is too slow at q >= 11. A meaningful test would start from
the exact q = 11 restriction and search for a one-dimensional extension, or use a homotopy from the satisfiable variant.

## Round 978: every fixed threshold is polynomial over R, for all formats (R233)
Lemma (coordinate projection; any field). Let m = min(k^2, n_3). Then Q_F(T) >= k iff Q_F(T[:, :, S]) >= k for some
S subset [n_3] with |S| = m.
Proof. "If": T[:, :, S] is a restriction of T. "Only if": take a witness x_i, y_j (diagonal vectors v_ii independent
modulo W = span of the off-diagonal v_ij) and U = span{v_ij}, dim U <= m. A basis of U forms an n_3 x dim U matrix of full
column rank, so some dim U of its rows are independent; extend to a set S of m rows. The coordinate projection to S is
injective on U, hence preserves linear independence modulo W, and x, y is a witness for T[:, :, S].
Theorem (R233). For every fixed k, deciding Q_R(T) >= k for rational 3-tensors of arbitrary format takes polynomial bit
time: run R232 (n_3 replaced by m <= k^2) on the at most C(n_3, k^2) <= n_3^{k^2} coordinate projections.
The lemma holds over every field, so for fixed k the threshold question reduces to the case n_3 <= k^2 over any field
(over finite fields R141 already gives polynomial time). Numerical sanity check of the row-selection step is trivial
(full column rank), so no experiment was needed; a check that random subspaces admit injective coordinate or Vandermonde
projections (60 subspaces, 0 failures) was run inline in round 978.
Consequence for item 33: over R there is no fixed-threshold hardness at all; any hardness of real order-3 subrank must use
a growing threshold, i.e. it is the real version (H_R) of the original problem (implied by (H_C), as open as (H_F)).

## Auditor revision (2026-12-05, second AI audit, run 49)
No statement changed. Notes: (1) the multilinear lemma used in R231 (c) ("one-variable partial maps of rank <= 1 imply
image in a line") needs an infinite field (Zariski density); both uses (R, algebraically closed fields) are covered.
(2) The proof of R232 to read is the paragraph "Corrected proof"; the audit confirmed its rank encoding and the
degree and component counts, but did not check the cited Grigoriev-Pasechnik statements (theorem numbers, bit-size
clause) against the source, so R232 and R233 are, as far as this audit goes, conditional on that citation. Verdict:
second AI audit: no gap found. Details and tests: audits/AUDIT_REAL_SUBRANK_HARDNESS_CLAUDE.md.

Auditor note (2026-12-19, second AI audit, run 306, pass 2): no gap found; no statement changed. The cited
statements of Grigoriev-Pasechnik were compared with Section 1 of the arXiv version (cs/0403008): Theorem 1.2
(maps of degree <= 2 over a real closed field, (dn)^{O(k)} operations, bit-size clause for D = Z) and
Corollary 1.6 (emptiness) exist with these numbers and say what the corrected proof of R232 uses; note (2) above
is lifted to that extent (the proof of the cited theorem was not read). See
audits/AUDIT_REAL_SUBRANK_HARDNESS_CLAUDE.md, Pass 2.
