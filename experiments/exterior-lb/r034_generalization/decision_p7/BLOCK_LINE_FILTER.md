# R034. A mixed-column line filter for the unrestricted two-row solver

For one row let V be the 21-dimensional pure coordinate space and write
its cubic as T = sum_B vol_B, with seven disjoint coordinate triples B.
Deleting both row variables from the factors gives pure quadratics.
Comparing the coefficient of the chosen row variable gives
T = sum_i l_i F_i where the F_i are the active pure quadratics and the
l_i are the mixed linear parts of their mates. For each pure coordinate
j let c_j in F2^rho collect its coefficients in the l_i in that order.
Here rho is the dimension of the span of the pure factors, with the
inactive pure factors normalized to zero as in the checkpoint. The
argument needs no independence among the l_i.

## Justification of the solver assertion

Set L = span(l_i) and W = ann(L) in the dual of V. The identity above
implies T(x,y,z)=0 for x,y,z in W, since each summand contains an l_i.
A block B cannot have three zero columns: the three coordinate covectors
of B would lie in W, where their evaluation on T is one.

Suppose the nonzero columns of B all equal c. On this block the mixed
coefficient matrix is c times a nonzero row vector u. The plane of
block-supported covectors annihilating u therefore lies in W. Take a
basis x,y of that plane. Contracting T by x and y kills every summand
outside B. On B it gives a nonzero linear form with kernel the plane
spanned by x,y (use the determinant of the three covectors). Over F2
this form is precisely u, extended by zero outside B. It vanishes on
W, hence is in L by double annihilation. Writing it as a linear
combination of the l_i produces a coefficient vector t with t.c=1
and t.c_j=0 for every j outside B. Equivalently c lies outside the
span of those outside columns. This applies separately to both rows
of any actual decomposition and to all pure ranks in the frontier.

The encoder picks the first nonzero column of B, forbids an all-zero
block, and conditionally requests the separating vector t whenever
all nonzero columns equal the selected one. Higher-dimensional block
images incur no separator condition. The auxiliary vectors can be
chosen separately for each block, so their introduction preserves
every true witness. The proof uses no locality of the factors.

## Reproduction

Run from this directory:

    python audit_block_lines.py
    python decide.py 2 14 --template --full-word --cube 11111112222222 --learn-image joint-staged --refinement-batch 4 --exact-duals --dual-seed triple-seed.json --block-lines --seconds 60 > control2.log.tmp
    python check_lb39_span.py control2.log.tmp

Repeat the solver invocation with slope 3 for the template comparison.
On the parent frontier run:

    python resume.py --checkpoint leaf-11-00-50.log --block-lines --seconds 120 --checkpoint-models 2
    python audit_frontier.py

The small audit enumerates all subspaces W in six dimensions by reduced
row echelon bases. It evaluates T directly on all triples of basis
vectors and compares with a separate rank-based filter on the columns
of ann(W). The archive measurement counts models, including repetitions
if present, without assigning them statistical independence. Of 2825
subspaces, 1471 annihilate the cubic. All 1471 pass; 472 subspaces
are rejected. Of 6960 archived relaxation models, 219 fail the new
rank-one implication, and none have an all-zero block. The comparison
does not measure solver speedup. See the retained logs for control
witness multiplication, unrestricted run, and frontier coverage.
