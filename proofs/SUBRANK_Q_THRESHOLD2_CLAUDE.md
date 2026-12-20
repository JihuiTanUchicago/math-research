# Subrank over Q at threshold 2 (queue item 43, C991)

Opened round 1086. For a rational tensor T, Q_Q(T) >= 2 iff some rational restriction T' = (A, B, C) . T of format
2 x 2 x 2 has hyperdeterminant Det(T') a nonzero rational square (C991; a square discriminant gives two distinct rational
roots of the slice pencil). Let Sigma(T) be the set of square classes of nonzero Det((A, B, C) . T). Then
Q_Q(T) >= 2 iff 1 in Sigma(T).

Invariance in format 2 x 2 x 2: Det((A, B, C) . T) = det(A)^2 det(B)^2 det(C)^2 Det(T), so Sigma(T) is a single class and
Q_Q(T) >= 2 iff Det(T) is a nonzero square (example Q(sqrt 2): class 2, Q_Q = 1).

Round 1086 data (experiments/s29/r1086_c991.py, 4000 random integer restrictions with entries in [-2, 2]):

| algebra (3 x 3 x 3 multiplication tensor) | classes seen | class 1 hits |
|---|---|---|
| Q(cbrt 2) | 817 | 721 |
| cyclic cubic x^3 - 3x + 1 | 1090 | 601 |
| Q[x]/(x^3 - 2x) = Q(sqrt 2) x Q | 559 | 1439 |

So these have Q_Q >= 2. Conjecture C43: if T is concise, Q_C(T) >= 2 and some factor has dimension >= 3, then
Q_Q(T) >= 2. Proof idea: vary one row of A along a line; Det becomes a quadratic q(t) in t, and s^2 = q(t) is a conic with
the rational point at infinity when the leading coefficient is a square; one needs a choice of line whose leading
coefficient is a square, using the extra dimension.

## 2. Round 1087: witness identity and span criterion (R237)

Notation: for x in F^{n_a}, T(x) is the n_b x n_c slice matrix. A 2 x 2 x 2 restriction with rows x, y (factor a),
b_1, b_2 (factor b) and c_1, c_2 (factor c) has slices M_x = B T(x) C^T and M_y = B T(y) C^T, and its hyperdeterminant is
the discriminant of the binary form f(s, t) = det(s M_x + t M_y).

Lemma 1 (witness identity). If B T(x) c_2 = 0, then M_x = [u, 0] with u = B T(x) c_1, det M_x = 0, and
f(s, t) = t (s P + t det M_y) with P = tr(adj(M_x) M_y) = (b_1 T(x) c_1)(b_2 T(y) c_2) - (b_2 T(x) c_1)(b_1 T(y) c_2).
Hence Det = P^2. Conversely, if Q_F(T) >= 2 there is a restriction whose pencil has two distinct F-rational roots; a root
gives a rank-one slice M_x, and a GL_2 change on factor c makes its second column zero (B T(x) c_2 = 0) while P stays
nonzero (P^2 is the discriminant, scaled by a nonzero square). So Q_F(T) >= 2 iff data with B T(x) c_2 = 0 and P != 0 exist.

Lemma 2. P = <b_1 ^ b_2, p ^ q> with p = T(x) c_1, q = T(y) c_2. For fixed v = T(x) c_2 != 0, the pairs b_1, b_2 in v^perp
give P = 0 identically iff p ^ q lies in the annihilator of Lambda^2(v^perp), which is v ^ F^{n_b}, i.e. iff p, q, v are
linearly dependent (for n_b >= 3; for n_b = 2, v^perp has dimension 1 and P = 0 always).

Theorem (span criterion, F infinite, char F != 2). If for generic x in F^{n_a}, c in F^{n_c} the subspace
T(x) F^{n_c} + T(F^{n_a}) c of F^{n_b} has dimension >= 3, then Q_F(T) >= 2.
Proof. The conditions "v = T(x) c_2, p = T(x) c_1, q = T(y) c_2 are linearly independent" define a Zariski-open subset of
the affine space of (x, y, c_1, c_2); it is nonempty because the span hypothesis gives generic x, c_2 with
dim(T(x) F^{n_c} + T(F^{n_a}) c_2) >= 3, so c_1 and y can be chosen with p, q, v independent. F is infinite, so the open set
has F-points. Then choose b_1, b_2 in v^perp over F with <b_1 ^ b_2, p ^ q> != 0 (Lemma 2; again a nonempty open
condition on a vector space over F). Lemma 1 gives a restriction with hyperdeterminant P^2 != 0, a nonzero square, so
Q_F(T) >= 2. QED.

Checks (experiments/s29/r1087_witness.py): explicit integer witnesses with Det = P^2 for Q(cbrt 2), the cyclic cubic
field, Q(sqrt 2) x Q (all 3 x 3 x 3, span dimension 3) and two 3 x 2 x 2 tensors (one built from the Q(sqrt 2) slices plus
an extra slice); for Q(sqrt 2) in format 2 x 2 x 2 the span dimension is 2 in every role and no witness exists (Q_Q = 1).

Corollary. If T is the multiplication tensor of a field extension K / F of degree >= 3 (or any T with an invertible slice
and n_b >= 3), then Q_F(T) >= 2. The threshold-2 gap between F and its algebraic closure can only occur when every role
assignment fails the span condition; in particular C43 holds whenever some role assignment satisfies it.
Remaining (C43'): characterise concise T with a factor of dimension >= 3 for which the span dimension is <= 2 in every
role, and decide Q_F there (the witness must then come from the special locus T(x) c_2 = 0 or other non-generic points).

## 3. Round 1088: complete criterion (R238)

Theorem. F infinite, char F != 2, T a 3-tensor over F, T_0 its concise core of format r_1 x r_2 x r_3 (restriction of T
to the images of its flattenings; defined over F; Q_F(T) = Q_F(T_0)). Then Q_F(T) >= 2 iff all r_i >= 2 and either some
r_i >= 3 or (2, 2, 2) with Det(T_0) a nonzero square in F.
Proof. If some r_i <= 1, every restriction to 2 x 2 x 2 has a factor of rank <= 1, so Q <= 1. Format (2,2,2): C991.
Otherwise put a side of size >= 3 in role b (n_b >= 3, n_a, n_c >= 2). Let r be the generic rank of the slices T(x)
(n_b x n_c) over the algebraic closure. If r <= 1, the slice space is a space of matrices of rank <= 1, hence all slices
share a column vector (then the b-flattening has rank 1 < n_b) or a row vector (then the c-flattening has rank 1 < n_c),
contradicting conciseness. If r >= 3, Im T(x) alone has dimension >= 3, so the span condition of R237 holds. If r = 2 and
the span condition failed, then T(y) c lies in the 2-dimensional space Im T(x) for generic x, c and all y; this is a
closed condition in (y, c) holding on a dense set, so for one generic x the whole image of the b-flattening lies in
Im T(x), giving b-flattening rank <= 2 < n_b, again a contradiction. So R237 applies and gives Q_F(T) >= 2. QED.

Check: all 2580 concise 0/1 tensors of format 2 x 3 x 2 (side 3 in role b) have span dimension 3 and an explicit integer
witness with Det = P^2 != 0 (experiments/s29/r1088_concise.py). Over R the theorem recovers R231 in concise-core form
(a 2 x 2 x 2 core needs Det > 0). Decision over Q: flattening ranks, and in the (2,2,2) case one hyperdeterminant and one
squareness test of a rational number; polynomial time. C991 answered.
Literature caveat: Christandl-Gesmundo-Zuiddam (complex threshold-2 criterion, CGZ Theorem 1.10) and the real-subrank paper
arXiv 2503.17273 may contain overlapping statements; the full texts were not read (fetch blocked), so the result is
registered as PENDING AUDIT with this caveat.

## 4. Round 1089: density steps of R238 made explicit; threshold 3 starts

Step (a) of R237/R238. "v = T(x)c_2, p = T(x)c_1, q = T(y)c_2 are independent" means that some 3 x 3 minor of the
n_b x 3 matrix [v | p | q] is nonzero. Each minor is a polynomial in (x, y, c_1, c_2) with coefficients in F; the span
hypothesis says one of them is not the zero polynomial; a nonzero polynomial over an infinite field has an F-point where
it does not vanish. Likewise <b_1 ^ b_2, p ^ q> is a polynomial in (b_1, b_2) restricted to the F-vector space
(v^perp)^2, nonzero by Lemma 2, so it has an F-point where it does not vanish.
Step (b) of R238 (generic slice rank 2). Fix x_0 over F with rank T(x_0) = 2 (exists: the 2 x 2 minors of T(x) are not all
the zero polynomial). If the span condition fails, then for every 3 x 3 minor m of [T(x) | T(y)c] (columns: the n_c
columns of T(x) and the vector T(y)c), m(x, y, c) is the zero polynomial; specialising x = x_0 gives T(y)c in
Im T(x_0) for all y, c, i.e. the image of the b-flattening lies in the 2-dimensional Im T(x_0), contradicting n_b >= 3.

Threshold 3, first lemma (folklore in substance). Let K / F be a field extension of degree n >= 2 and Mult_K its
multiplication tensor over F (format n x n x n, concise). Then Q_F(Mult_K) <= n - 1.
Proof. If (A, B, C) . Mult_K = <n>, then A, B, C are invertible (flattening ranks). The A-slices satisfy
det(B M_{A^T x} C^T) = det B det C N_{K/F}(A^T x) up to a fixed nonzero constant, while for <n> the A-slice at x is
diag(x) with determinant x_1 ... x_n. So the norm form N_{K/F} would be a product of n linear forms over F, but the norm
form of a field extension of degree >= 2 has no linear factor over F (its linear factors over the normal closure are the
conjugates sigma(x), permuted transitively by the Galois group, none fixed). QED.
Consequence with R238: for every cubic field K / Q, Q_Q(Mult_K) = 2 while Q_C(Mult_K) = 3. So at threshold 3 the format
3 x 3 x 3 carries a Q-versus-C gap, exactly as 2 x 2 x 2 does at threshold 2 (Q(sqrt 2)). Next: is every concise core with
all sides >= 3, one side >= 4 and Q_C >= 3 also of Q_Q >= 3, or does the gap persist in larger formats (e.g. quartic
fields, where Q_C = 4 and the question is Q_Q >= 3)?

## Auditor revision (second AI audit, run 56, 2026-12-06)

Full record: audits/AUDIT_SUBRANK_Q_THRESHOLD2_CLAUDE.md. Original text above is unchanged.

1. ERROR in the Theorem of Section 2 (span criterion, R237 (ii)) as stated, and in the clause "or any T with an
   invertible slice and n_b >= 3" of its Corollary. Counterexample: T = e_1 (x) I_3 of format 1 x 3 x 3, or the
   2 x 3 x 3 tensor with slices I_3 and 0, or with slices I_3 and I_3 (T(x) = (x_1 + x_2) I_3). For generic x, c the
   space T(x) F^{n_c} + T(F^{n_a}) c contains Im T(x) = F^3, so the span hypothesis holds and a slice is invertible, but
   the a-flattening has rank 1, hence Q_F(T) = 1. The step that fails is "so c_1 and y can be chosen with p, q, v
   independent": with U = T(x) F^{n_c}, W = T(F^{n_a}) c_2 and v = T(x) c_2 in U cap W, one needs p in U and q in W, and
   dim(U + W) >= 3 does not give this when W = F v (here W = F c_2) or U = F v (symmetric example
   sum_i e_i (x) e_i (x) e_1 of format 3 x 3 x 2: span dimension 3, c-flattening rank 1, Q = 1).

   Corrected statement (R237 (ii)'). F infinite. If for generic x, c the space U + W has dimension >= 3 AND the
   a-flattening and the c-flattening of T have rank >= 2, then Q_F(T) >= 2.
   Proof of the missing step. Elementary fact: if v != 0 lies in U cap W, then there are p in U, q in W with v, p, q
   independent iff dim(U + W) >= 3, dim U >= 2 and dim W >= 2. (Only if: clear. If: when dim W >= 3 take q, q' in W
   independent modulo v; U is not contained in both <v, q> and <v, q'>, whose intersection is F v, since dim U >= 2.
   When dim W = 2, W = <v, q>, and U is not contained in W because dim(U + W) >= 3.) Now dim U is the generic rank r
   of the slices T(x), and dim W is the generic rank r' of the n_b x n_a matrices T(.)c. If r <= 1, the slice space
   consists of matrices of rank <= 1, so all slices have a common column space of dimension <= 1 (then U + W has
   dimension <= 1, excluded) or a common row space of dimension <= 1 (c-flattening rank <= 1, excluded). If r' <= 1,
   the same fact for the space {T(.)c} of n_b x n_a matrices gives b-flattening rank <= 1 (excluded) or a-flattening
   rank <= 1 (excluded). So r, r' >= 2, and for generic (x, c_2) also v != 0; the independence of (v, p, q) is then a
   nonempty open condition on (x, y, c_1, c_2), and the rest of the original proof (choice of b_1, b_2, Lemma 1) goes
   through unchanged. The two flattening hypotheses are necessary for Q_F(T) >= 2 in any case.
   Corrected Corollary clause: "any T with an invertible slice, n_b >= 3, and a-flattening rank >= 2" (an invertible
   slice gives c-flattening rank n_c = n_b >= 3). The field-extension case is unaffected (W = K c = K, U = x K).

2. GAP in the proof of the Theorem of Section 3 (R238), repaired; the statement of R238 is not affected. The cases
   "r >= 3" and "r = 2" conclude with "so R237 applies", i.e. from the span condition alone, which by item 1 is not
   enough. Under the hypotheses of that proof (concise core, n_a, n_c >= 2, n_b >= 3) the a- and c-flattenings have
   ranks n_a, n_c >= 2, so the corrected criterion (ii)' applies and the proof is complete. (The proof already shows
   r >= 2; the point that was not addressed is r' >= 2, which needs n_a >= 2 and conciseness in the a-direction.)

3. MINOR, Lemma 1, converse. Shorter: if (A, B, C) . T = <2>, then M_x = diag(1, 0), M_y = diag(0, 1) with
   x, y the rows of A, so B T(x) c_2 = 0 and P = 1; no change of basis is needed. Also the direction "P != 0 gives
   Q_F >= 2" holds in every characteristic: f = t (s P + t det M_y) has the two distinct roots (1 : 0) and
   (- det M_y : P), the slices at the roots are a b^T and c d^T with det(s a b^T + t c d^T) = s t det[a c] det[b d] != 0.
   Characteristic != 2 is needed only for the (2, 2, 2) case of R238 (hyperdeterminant = discriminant, square test).

4. MINOR, threshold-3 lemma (Section 4). The Galois argument assumes K / F separable. An argument valid for every
   finite field extension: a linear factor l over F of the norm form has a nonzero F-rational zero z (n >= 2), and
   N_{K/F}(z) != 0 for z != 0. The slice determinant is exactly det B det C N(A^T x) when the slice at x is taken as
   the matrix of multiplication by x (tensor in K^* (x) K^* (x) K); with the trace form convention the constant is
   the discriminant, which vanishes for inseparable K / F, so the first convention should be used.

Tests: audits/scripts/audit_r1087_r1088_subrank2.py (modes cex, random, norm).

## 5. Round 1090: exact subrank of field multiplication (R239)

Criterion (any F-algebra A, any field F). Mult_A is the bilinear map A x A -> A. A restriction to <r> is the same as
x_1, ..., x_r, y_1, ..., y_r in A and functionals phi_1, ..., phi_r on A with phi_k(x_i y_j) = delta_{ijk}. Put
W = common kernel of the phi_k (codimension r). Then x_i y_j in W for i != j and the x_i y_i are a basis of A modulo W.
Conversely, if the x_i y_i are independent modulo U = span{x_i y_j : i != j}, extend U to W of codimension r with
W cap (U + span{x_i y_i}) = U and take the dual functionals. So:
  Q_F(Mult_A) >= r  iff  some x, y in A^r have {x_i y_i} independent modulo span{x_i y_j : i != j}.
Note the y_j are independent (apply phi_i to x_i y_j).

Theorem (R239). Let K / F be a field extension of degree n.
(i) Q_F(Mult_K) <= ceil(n/2).
Proof. All x_i are nonzero, hence units. Fix i; for every j != i, y_j lies in x_i^{-1} W, a space of dimension n - r.
These r - 1 vectors are independent, so r - 1 <= n - r, r <= (n + 1)/2. QED. (No separability used.)
(ii) If K = F(theta) and F has r = ceil(n/2) distinct elements a_1, ..., a_r, then Q_F(Mult_K) = r.
Proof. L_i = prod_{k != i} (theta - a_k), x_i = y_i = L_i. All products L_i L_j are polynomials in theta of degree
2r - 2 <= n - 1, so the map polynomials of degree <= n - 1 -> K is injective on them and we may compute in the
polynomial space P_{n-1}. For i != j, L_i L_j is divisible by g = prod_k (theta - a_k); evaluation at a_1, ..., a_r kills
U and sends L_i^2 to L_i(a_i)^2 e_i with L_i(a_i) != 0. So the L_i^2 are independent modulo U. QED.
(iii) Two quadratic fields: A = K_1 x K_2 over F (dim 4), r = 3 is impossible, so Q_F = 2 (lower bound 1 + 1 by
direct sum). Proof: dim W = 1, W = F w. If some x_i is a unit, the two y_j (j != i) lie in F w x_i^{-1}, so are
proportional, y_k = c y_j with c != 0; then x_j y_j = c^{-1} x_j y_k in W, contradiction. Same for the y_j. So each
x_i, y_i is supported on one factor, the same one (x_i y_i != 0). If pairs 1, 2 sit on K_1, then x_1 y_2 != 0 lies in
W, so w lies in K_1; x_1 y_1 and x_2 y_2 lie in K_1, whose quotient by F w has dimension 1: dependent modulo W. So at
most one pair per factor, r <= 2. QED.

Checks (experiments/s29/r1090_fieldsub.py, output r1090_out.txt): exhaustive over F_{2^2}, F_{2^3}, F_{2^4},
F_{3^2}, F_{3^3}, F_{5^2}: Q = 1, 2, 2, 1, 2, 1 = ceil(n/2); Lagrange witness verified in Q(2^{1/n}) for n = 2, ..., 9.

Answers to the round-1090 test list: Q_Q of Q(2^{1/4}) = 2; Q(sqrt 2) x Q(sqrt 3) = 2; Q(sqrt 2) x Q x Q = 3 (lower
bound 1 + 1 + 1, upper bound by the norm-form lemma, the norm has the irreducible quadratic factor); cubic field x Q = 3
(2 + 1; norm-form lemma). All values equal sum over factors of ceil(n_i / 2).
Conjecture (C1090). For every etale F-algebra A = K_1 x ... x K_m with F infinite, Q_F(Mult_A) = sum_i ceil([K_i : F] / 2).
Bearing on P vs NP: calibration only (shows subrank over Q can be half of subrank over C on the simplest algebras).

## 6. Round 1091: computational test of C1090 over F_2; literature

Tool: the restriction criterion of Section 5 plus the unit lemma (if r > (n + 1)/2 no x_i, y_j is a unit, proof of
R239 (i) verbatim for any algebra) reduce a size-r search to pairs of zero divisors; sub-families of witnesses are
witnesses, so backtracking with pruning is exhaustive (experiments/s30/r1091_etale.py, r1091_refute.py; outputs
r1091_out.txt, r1091_refute_out.txt).
Exact values Q_{F_2}(Mult_A) obtained (lower bound = explicit witness found, upper bound = exhaustive refutation or
the norm-form lemma / R239 (i)):
  F_4 x F_4: 2 (R239 (iii)); F_4 x F_8: 3 and F_2 x F_4 x F_4: 3 (complete backtracking runs of r1091_etale.py that
  finished without timeout; first pair canonical under the unit-group action, so the search is exhaustive); F_8 x F_8: 4 (size 5 refuted exhaustively, 98 zero-divisor pairs); F_4 x F_16: 3 (size 4 refuted
  exhaustively, 234 pairs); F_32: 3; F_64: 3.
All agree with C1090 (sum of ceil(n_i / 2)). Unresolved within the time limit: F_4 x F_4 x F_4 (size 4 not refuted),
F_2 x F_2 x F_4 x F_4 (size 5), F_2 x F_8 x F_8 (size 6), F_4 x F_32 (size 5).
Side result: F_32 and F_64 reach ceil(n/2) = 3 over F_2 although |F_2| = 2 < 3, so the hypothesis |F| >= ceil(n/2) of
R239 (ii) is not necessary for n = 5, 6 (witnesses use non-polynomial x_i, e.g. (1,1), (2,2), (29,29) in F_32).
Literature (web search only, full text not read): Chen-Ye, "Stability of ranks under field extensions" (Discrete
Analysis 2025:27), Section 3 "Rank and subrank of a field extension", Proposition 3.1 bounds R and Q of the
multiplication tensor of a finite extension of an infinite perfect field via interpolation at points of K, and Theorem
3.7 gives Q_{F_q}(T_{d,F_{q^n}}) >= n / (48 d^2 q). The interpolation lower bound of R239 (ii) very likely overlaps
Proposition 3.1; whether the upper bound ceil(n/2) appears there could not be checked. R239 is to be read as
"lower bound probably known (Chen-Ye Prop. 3.1), upper bound novelty unverified".

## 7. Round 1092: C1090 for two factors (R240)

Unit lemma (any finite-dimensional commutative F-algebra A of dimension n). If (x_i, y_i)_{i <= r} is a witness
(Section 5 criterion) and some x_i or some y_j is a unit of A, then r <= (n + 1)/2.
Proof: as R239 (i): for j != i, y_j lies in x_i^{-1} W, dimension n - r, and the y_j are independent. QED.

Restriction-to-a-factor lemma. Let A = K_1 x ... x K_m and suppose every x_i and every y_i of a witness is supported on a
single factor. Let I_t be the pairs with x_i, y_i in K_t (x_i y_i != 0 forces both on the same factor). Then for each
t the pairs in I_t form a witness in the field K_t: the off-diagonal products x_i y_j (i != j in I_t) lie in W cap K_t,
and the diagonal products are independent modulo W, hence modulo W cap K_t. By R239 (i), |I_t| <= ceil(n_t / 2), so
r <= sum_t ceil(n_t / 2).

Theorem (R240). For fields K_1, K_2 over F (any F, any degrees n_1, n_2),
  Q_F(Mult_{K_1 x K_2}) <= ceil(n_1/2) + ceil(n_2/2),
with equality whenever both R239 (ii) lower bounds apply (direct sum), e.g. F infinite and K_t / F simple.
Proof. If a witness contains a unit, r <= floor((n + 1)/2) <= ceil(n_1/2) + ceil(n_2/2) (n = n_1 + n_2; check the
parities). Otherwise every x_i, y_i is a nonzero non-unit of K_1 x K_2, i.e. supported on exactly one factor, and
the restriction-to-a-factor lemma applies. QED.
This generalises R239 (iii) and agrees with all exact F_2 values of round 1091 for two factors (F_4 x F_8 = 3,
F_8 x F_8 = 4, F_4 x F_16 = 3).

Where the general case (m >= 3) is blocked: a non-unit can be supported on several factors (e.g. x_i on {1, 2}, y_i on
{2, 3}), so neither lemma applies; products x_i y_j then mix factors and W need not split along the factors. A proof
needs a relative unit lemma for the idempotent e_S of the support of x_i: e_S y_j lies in (e_S x_i)^{-1} e_S W, but
dim e_S W is not controlled by r. F_4^3 (where m = 3) remains the smallest unsettled case.
Bearing on P vs NP: calibration only.

## 8. Round 1093: F_4^3 settled; item 44 closed

Orbit-pruned exhaustive search (group: unit scaling of x and of y, permutations of equal factors, Frobenius on each
factor; size R > (n + 1)/2 forces zero-divisor pairs; after an orbit representative p is processed its orbit is removed
from the pool): F_4 x F_4 x F_4 over F_2 has no size-4 witness (5 orbits, 52594 nodes, 65.6 s), so with the size-3 witness
of round 1091 Q_{F_2}(Mult_{F_4^3}) = 3, as C1090 predicts. Timeouts at 125 s: F_2^2 x F_4^2 (size 5), F_4^2 x F_8
(size 5), F_2 x F_8^2 (size 6), F_2 x F_4^3 (size 5). Support-poset induction for m >= 3 was not found: the obstacle of
Section 7 (non-units with support on several factors, W not split) remains. Decision on the general threshold-3 question:
not reachable within the item budget; FAILED_APPROACHES F137. Item 44 closed.

## Auditor revision (second AI audit, run 57, 2026-12-06): Sections 5 to 7

No statement of Sections 5 to 7 is changed. Three notes (MINOR) and one datum.

1. (Section 5, test list.) The upper bounds "Q(sqrt 2) x Q x Q = 3" and "cubic field x Q = 3" quote the norm-form
   lemma of Section 4, which is stated there for a field K only. The version used is:
   Lemma (norm form, algebras). Let A be a commutative unital F-algebra of dimension n. If Q_F(Mult_A) = n, then the
   norm form N_{A/F}(x) = det(multiplication by x) is a product of n linear forms over F.
   Proof. Mult_A is concise (x . 1 = x, so the two argument flattenings are injective and the products span A). If
   (alpha, beta, gamma) . Mult_A = <n>, the three maps are invertible, and the slice of the restricted tensor at x is
   gamma M_{alpha^T x} beta^T with determinant det(beta) det(gamma) N_{A/F}(alpha^T x); for <n> it is x_1 ... x_n.
   Substituting x -> alpha^{-T} x gives the factorisation. QED.
   For A = K x F^j, N_{A/F} = N_{K/F}(x') x_{n-j+1} ... x_n, and F[x] is a unique factorisation domain, so
   N_{K/F} would be a product of linear forms over F; by Section 4 (and its auditor revision, which is
   characteristic-free) it has no linear factor when [K : F] >= 2. Hence Q_F(Mult_{K x F^j}) <= n - 1, which is what
   the test list uses (both examples have sum of ceil(n_i / 2) = n - 1).
2. (R239, R240, unit lemma.) All extensions and algebras are of finite degree / dimension over F (the count
   r - 1 <= n - r needs it). In the unit lemma for a unit y_j one uses that the x_i are independent as well
   (multiply sum c_i x_i = 0 by y_j and apply phi_j); this is the mirror of the note on the y_j in Section 5.
3. (Section 6.) After R240 the values F_4 x F_8 = 3, F_8 x F_8 = 4, F_4 x F_16 = 3 over F_2 no longer depend on
   the computer search: upper bound R240, lower bound R239 (ii) on each factor (|F_2| = 2 >= ceil(n_t / 2) for
   n_t <= 4) and superadditivity. The search is still needed for F_2 x F_4 x F_4 (m = 3) and for the lower bounds
   F_32, F_64 (ceil(n/2) = 3 > |F_2|).
4. Auditor datum (independent C program, audits/scripts/audit_r1090_r1092_etale.c, no code shared with
   experiments/s30): Q_{F_2}(Mult_{F_4 x F_4 x F_4}) = 3. A witness of size 4 would contain no unit (unit lemma,
   4 > 7/2); the search over all 1080 pairs of non-units with nonzero product, first pair normalised to an
   idempotent pair by the unit-group action (x, y) -> (ux, vy), other pairs in increasing order, is exhaustive and
   finds none (28 s). So the "smallest unsettled case" of C1090 agrees with the conjectured value sum ceil(n_i / 2)
   = 3 over F_2. This is data, not a proof of the m = 3 case; C1090 itself is stated for infinite F.
   (Section 8, round 1093, was pushed by the research session while this audit ran and reports the same value
   from an orbit-pruned search; the two computations are independent and agree.)
   The same program reproduces: F_4, F_8, F_16, F_32 (1, 2, 2, 3), F_4 x F_4 = 2, F_2 x F_4 = 2, F_2 x F_2 x F_4 = 3,
   F_4 x F_8 = 3, F_2 x F_4 x F_4 = 3 by plain backtracking with no unit pruning and no normalisation (which also
   confirms the unit lemma: no witness of size > (n + 1)/2 contains a unit), and the refutations F_8 x F_8 (size 5),
   F_4 x F_16 (size 4), F_4 x F_32 (size 5).

Verdict for Sections 5 to 7 (R239, R240): second AI audit: no gap found. Not PROVEN (no independent human review).
The literature statements of Section 6 (Chen-Ye) were not checked.

## Auditor revision (second AI audit, run 316, 2026-12-20): Sections 5 to 8, pass 2

No statement is changed. Two notes.

1. (Section 6, literature.) Chen-Ye, arXiv 2409.04034v4, Section 3 was read this run through a fetch agent (machine
   report with verbatim quotations, not by the auditor directly). Proposition 3.1: for K infinite perfect, F / K of
   degree l and d >= 2, R_K(T_{d,F}) <= (d-1)(l-1) + 1 and Q_K(T_{d,F}) >= ceil((l-1)/(d-1)); the proof
   interpolates at m + 1 points of K with m = floor((l-1)/(d-1)) and so gives Q >= m + 1. For d = 3 (the bilinear
   multiplication) this is floor((l-1)/2) + 1 = ceil(l/2): the lower bound of R239 (ii) IS the Chen-Ye bound
   (same Lagrange argument). According to the report, no upper bound on the subrank (no ceil(n/2)) and nothing
   on products of fields or on additivity of subrank appears in that paper; Theorem 3.7 is as quoted in Section 6.
   So the reading "lower bound known (Chen-Ye), upper bound R239 (i) and R240 not found there" stands; novelty
   of the upper bound against the rest of the literature remains unverified.
2. (Data, other ground fields; audits/scripts/audit_r1090_r1093_fp_pass2.c.) R239 (i), the unit lemma, R240 and
   the two "norm-form" values of the Section 5 test list were confirmed exhaustively over F_3 and F_5 on small
   algebras, and C1090 holds in two new cases with m = 3: Q_{F_3}(F_3 x F_9 x F_9) = 3 and
   Q_{F_5}(F_5 x F_5 x F_25) = 3 (the second also follows from the norm-form lemma). F_9^3 over F_3 (size 4) and
   F_3^3 x F_9 (size 5) were not decided in 300 s. Details in audits/AUDIT_SUBRANK_Q_THRESHOLD2_CLAUDE.md.
