# Exact counting by conditioning before contraction

Let \(F\) be a CNF formula on \(n\) declared variables and \(m\)
clauses. Given a set \(S\) of \(s\) variables, suppose that after
any assignment to \(S\), every component of the residual primal graph
has at most \(b\) variables. The primal graph joins variables occurring
in the same clause. Keep free unassigned variables as singleton
components. Then \(\#F\) can be computed deterministically in
\[
(n+m)^{O(1)}2^{s+b}
\]
bit operations for fixed clause width.

For each assignment to \(S\), discard satisfied clauses, shorten
others, and skip the branch if an empty clause results. Find
components by scanning the residual formula. Enumerate the
assignments to each component independently and multiply the local
counts. Add these products across branches. The individual
enumerations cost at most \(n2^b\) times a polynomial overhead.
Counts and partial products have at most \(n+1\) bits. Branches use
disjoint assignments to \(S\), and no residual clause spans
components. These observations establish both exactness and runtime.
The bound treats \(S\) as given. A family-specific bound must include
the cost of obtaining it.

## An explicit connected width-three family

Use a \(q\)-by-\(q\) grid of variables \(x_{ij}\) and a selector \(z\).
For each row choose a 2-CNF \(R_i\) on that row, and for each column
choose a 2-CNF \(C_j\) on that column. Use nonempty clauses. Guard
each clause of \(R_i\) by \(z\), and each clause of \(C_j\) by
\(\neg z\). For each row and column require the chosen 2-CNF to
contain a clause on each neighboring pair along its grid path.
Signs and additional clauses remain arbitrary subject to those
constraints. The residual formulas on the unselected side disappear.
The exact answer is
\[
\prod_{i=1}^q\#R_i+\prod_{j=1}^q\#C_j,
\]
where every local count is over its \(q\) declared variables.
The selector can be furnished by the representation or found by
testing each variable and measuring component sizes in its two
residual formulas. Thus recognizing a variable with this property
adds only polynomial overhead. With \(n=q^2+1\), the resulting
time bound is \(2^{O(\sqrt n)}(n+m)^{O(1)}\).

The original primal graph is connected and contains the \(q\)-by-\(q\)
grid as a subgraph. In particular it has treewidth at least \(q-1\).
For a quick certificate, the collection of row-column crosses is
a bramble: each cross is connected and each pair intersects. Any
set of size below \(q\) misses a row and a column, so it misses
their cross. The treewidth lower bound follows by bramble duality.

For comparison restrict each row and column formula to at most
\(O(q)\) clauses, including its required neighboring pairs. Then
\(m=\Theta(n)\). Additional clauses can connect nonneighbors, so
we do not rely on the local formulas being paths. The fixed-density bounds quoted in the two
ETH preprints have exponent \(O(n/\sqrt{\log n})\), while this
recognizable family has an upper bound with exponent \(O(\sqrt n)\).
This compares certified upper bounds on the same family, with
no claim about the preprint implementations' actual performance.
The example uses standard conditioning and decomposition. It
establishes a restricted-family benchmark, with no originality
or unrestricted SAT improvement claimed.

## Next test

A route toward a general bound would need to find and exploit
assignment-dependent component splits on a much broader input
class. A small supplied selector is a strong promise. The single
selector in this family intentionally encodes two decompositions.
A useful next test is to quantify when finding several conditionally
useful selectors costs less than the savings they provide.

## Auditor revision (2026-12-18, second AI audit, pass 2)

No mathematical change. Two clarifications; details in
`audits/AUDIT_CONDITIONED_CONTRACTION.md`, pass 2.

1. Comparison paragraph. The sentence "the fixed-density bounds quoted in
   the two ETH preprints have exponent \(O(n/\sqrt{\log n})\)" is supported
   inside this repository for one preprint only:
   `ETH_CONTRACTION_NOTE.md` derives \(O(s/\sqrt{\log s})\) with \(s=O(n)\)
   when \(m=O(n)\) for the first, and records for the second only the
   exponent \(O_k(n\log\log n/\sqrt{\log n})\), without a separate
   fixed-density statement. The comparison made here is not affected: both
   exponents are \(n^{1-o(1)}\), against \(O(\sqrt n)\) for the family of
   this note. The preprints themselves were not opened by the auditor.
2. Treewidth. The bound "at least \(q-1\)" is correct and not sharp: the
   crosses form a bramble of order exactly \(q\), and the exact treewidth
   (subset dynamic programming, \(q=2,3,4\), path-only row and column
   formulas) is \(q\) for the grid and \(q+1\) for the primal graph with the
   selector. Nothing in the note needs more than a bound growing with \(q\).
