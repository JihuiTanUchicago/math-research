# Exact CNF cut expansion and the limitation of raw-clause truncation

Split variables into \(X\) and \(Y\). Let \(C_1,\ldots,C_m\) be the
clauses crossing the split, with no tautologies or repeated literals
within a clause. Write the falsification indicator of \(C_i\) as
\(a_i(x)b_i(y)\), by separating its literals on the two sides.
The crossing compatibility matrix is
\[
M(x,y)=\prod_{i=1}^m(1-a_i(x)b_i(y)).
\]
Call a subset \(S\) compatible when the clauses in \(S\) can all be
false simultaneously. Expanding the product gives the integer identity
\[
M(x,y)=\sum_{S\ {\rm compatible}}(-1)^{|S|}
    \Big(\prod_{i\in S}a_i(x)\Big)\Big(\prod_{i\in S}b_i(y)\Big).
\]
An incompatible subset has identically zero product. If clauses are
adjacent in a conflict graph whenever they contain opposite literals
of the same variable, compatible subsets are exactly the independent
sets. Indeed, each clause imposes a fixed value on each of its
variables when false. Consistency of these prescriptions is equivalent
to the absence of a conflicting pair.

If \(\mathcal I\) is the independent-set family, the matrix is a sum
of at most \(|\mathcal I|\) separable terms. For arbitrary local
weights \(f\) and \(g\), the contraction is a signed sum, over
\(S\in\mathcal I\), of the product of one local weighted sum on each
side with the falsifying values prescribed by \(S\). Hence this gives
an algorithm whenever the local weighted sums are efficient and
\(\mathcal I\) can be enumerated cheaply. The independent sets can be
enumerated with polynomial overhead per output by branching in
increasing vertex order and pruning extensions once they conflict.

## Why direct truncation does not give a subexponential cut cost

If every clause has width at most \(k\), a uniform assignment falsifies
each clause with probability at least \(2^{-k}\). Thus the maximum
number \(w\) simultaneously false satisfies \(w\ge\lceil m/2^k\rceil\).
A compatible set of size \(w\) contributes all its \(2^w\) subsets
to \(\mathcal I\). For fixed \(k\), this expansion therefore has
exponentially many indexed terms in \(m\), even after every incompatible
subset is removed. This concerns expansion by original clauses.
Combining equal terms or choosing different factors can change the
cost.

There are cuts where exact separation itself needs \(2^m\) terms.
Take the width-two clauses \(x_i\lor y_i\) on disjoint pairs, and put
all \(x_i\) on the left. Each local compatibility matrix is
\[
A=\begin{pmatrix}0&1\\1&1\end{pmatrix}.
\]
Then \(M=A^{\otimes m}\). Since \(A\) is invertible over the rationals,
\(M\) has rank \(2^m\). Every exact rational separable representation
across this particular split needs at least \(2^m\) terms.
The formula itself is a product of independent components. Contracting
each pair before taking the product is cheap. This isolates the
dependence on the choice of split.

## Research consequence

Bounded active overlap of raw falsification terms cannot yield
subexponential work in the number of crossing clauses at fixed width.
The remaining question is whether a different grouping or signed
identity can reduce exact cut cost on connected hard instances, and
whether that reduction improves a full contraction recurrence.
This argument is a self-contained diagnostic for this approach.
Originality is unassessed.
