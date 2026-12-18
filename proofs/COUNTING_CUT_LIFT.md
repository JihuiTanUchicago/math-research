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

## Auditor revision (2026-12-18, second AI audit, pass 2)

No change to the statements above. One complement, answering the question
left by pass 1 (is the truncated count modulo \(2^p\) sharp?). It is, on
the same example.

**Proposition (auditor).** Let \(M\) be the inner-product parity matrix on
\(\mathbb F_2^r\), \(p\ge1\), and suppose
\(M\equiv\sum_{k=1}^q u_kv_k^\top\pmod{2^p}\) with integer vectors
\(u_k,v_k\) (arbitrary entries, not only bits). Then
\(q\ge\sum_{j=1}^{\min(p,r)}\binom rj\). So the number of terms kept by the
truncation of the Statement cannot be lowered for this matrix, whatever
the factors.

*Proof.* Write \(M=N+2^pW\) with \(N=\sum_ku_kv_k^\top\), of rational rank
at most \(q\), and \(W\) an integer matrix. With \(Z\), \(D\) as in the
sharpness paragraph, \(Z\) is unit triangular, so \(Z^{-1}\) is an integer
matrix and \(D=N'+2^pW'\) with \(N'=Z^{-1}NZ^{-\top}\) of rank at most \(q\)
and \(W'=Z^{-1}WZ^{-\top}\) an integer matrix. Let \(T\) be the set of
subsets \(S\) with \(1\le|S|\le\min(p,r)\) and restrict to the rows and
columns indexed by \(T\): \(N'_T=D_T-2^pW'_T=D_T\,(I-2^pD_T^{-1}W'_T)\).
The diagonal matrix \(2^pD_T^{-1}\) has entries \(\pm2^{\,p-|S|+1}\), all
even integers, so \(I-2^pD_T^{-1}W'_T\) is an integer matrix congruent to
\(I\) modulo 2 and has odd determinant. Hence \(\det N'_T\ne0\), and
\(q\ge\operatorname{rank}N'\ge|T|\). ∎

The same proof allows rational factors with odd denominators. For
\(p\ge r\) it gives \(2^r-1\) again. Checked by
`audits/scripts/audit_counting_notes_pass2.py`: Smith normal form of \(M\)
over \(\mathbb Z\) for \(r\le5\) (it has \(\binom rj\) invariant factors
\(2^{j-1}\)), and an exhaustive search at \(r=2\), \(p=2\) (no two-term
expansion modulo 4 with arbitrary factors in \(\mathbb Z/4\)).
Details: `audits/AUDIT_COUNTING_CUT_LIFT.md`, pass 2.
