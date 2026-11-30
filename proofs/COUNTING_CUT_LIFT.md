# A sharp cut-rank bound for lifting parity to exact counts

## Statement

Let \(M\) be the zero-one lift of a matrix of rank \(r\) over
\(\mathbb F_2\). There is an explicit signed integer separable expansion
of \(M\) with at most \(2^r-1\) terms. This bound is attained by the
inner-product parity matrix indexed by \(x,y\in\mathbb F_2^r\), even
if coefficients and factors are allowed to be rational.

Modulo \(2^p\), only \(\sum_{j=1}^{\min(p,r)}\binom rj\) terms of the
expansion need to be kept. The precision \(p\) must be justified by
the surrounding counting algorithm.

## Proof

Factor \(M\) over \(\mathbb F_2\) as
\(M(x,y)=\bigoplus_{i=1}^r a_i(x)b_i(y)\), with all factors bits.
Set \(z_i=a_i(x)b_i(y)\). The integer lift of their parity is
\[
\frac{1-\prod_{i=1}^r(1-2z_i)}2
=\sum_{\emptyset\ne S\subseteq[r]}
 (-2)^{|S|-1}\Big(\prod_{i\in S}a_i(x)\Big)
                 \Big(\prod_{i\in S}b_i(y)\Big).
\]
Every summand is separable across the cut. Its coefficient is
divisible by \(2^{|S|-1}\), proving the truncation claim.
If at each entry at most \(w\) products \(a_i(x)b_i(y)\) are nonzero,
terms with \(|S|>w\) vanish even over the integers. This gives a
sufficient exact truncation condition without a precision assumption.

For sharpness take \(a_i(x)=x_i\) and \(b_i(y)=y_i\). The binary rank is
exactly \(r\): the unit-vector rows and columns give an identity
submatrix, and the factorization gives the upper bound. Identify bit
vectors with subsets. Over the rationals the matrix is \(Z D Z^\top\),
where \(Z_{X,S}=[S\subseteq X]\) and \(D\) is diagonal with
\(D_{\emptyset,\emptyset}=0\) and
\(D_{S,S}=(-2)^{|S|-1}\) for \(S\ne\emptyset\). The subset incidence
matrix \(Z\) is unit triangular in a containment-compatible order.
The rational rank is therefore \(2^r-1\), and a sum of \(q\) separable
terms has rank at most \(q\).

## Consequence for the research direction

A small binary cut rank by itself permits exponential growth in the
number of exact separable terms. Two concrete ways to exploit the
expansion are to bound overlaps in the binary factorization or to show
that a contraction only needs low local precision. Directly recovering
a general \(n\)-variable count from its residue would require
\(n+1\) bits of precision, so a constant-precision local argument needs
additional structure.

The signed expansion and subset-incidence proof use elementary tools.
Originality is unassessed. This is a cut-level statement, with no
improved worst-case SAT running time claimed. The immediate open
question is whether a precisely defined family of CNF cuts has a
constructible binary factorization with bounded overlaps, and whether
the resulting local savings survive across the full contraction.

## Reproducibility

The algebraic proof is self-contained. See the exact-rank check below
for a finite sanity check of the sharp example.

## Auditor revision (2026-11-30, second AI audit)

No mathematical change. The sentence "See the exact-rank check below"
in the Reproducibility section points to nothing in this file; the check
it refers to is `experiments/check_counting_cut_lift.py` (output in
`experiments/check_counting_cut_lift.txt`, reproduced by the auditor).
An independent test of the signed expansion, of both truncation claims
and of the rank of the sharp example is `audits/scripts/audit_counting_notes.py`.
Details: `audits/AUDIT_COUNTING_CUT_LIFT.md`.
