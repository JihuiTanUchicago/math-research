# LB42. Single-row block localization fails at every pure projection dimension

Baseline: main at round 364. Work over F2. Let W be the direct sum of
p >= 2 three-dimensional spaces W_i with bases u_i,v_i,w_i. Set
T = sum_i u_i v_i w_i and take x outside W. By Theorem M (as used in
LB40), the strength of xT is p. All products below are exterior products.

For a decomposition, let P be the span of all its factors after deleting
x. Any symplectic change of factor basis preserves P, since the whole
factor list is transformed by an invertible linear map. If a decomposition
is supported blockwise on the spaces span(x) + W_i, then the coordinate
projections pi_i from Lambda^2 W to Lambda^2 W_i all preserve P. This is
necessary for block locality regardless of the allowed block types.

Fix a nonzero linear form ell in the direct sum of W_i for i > 1. Two
possible products for block 1 are

    (x u_1)(v_1 w_1 + u_1 ell),
    (u_1 v_1 + x v_1)(u_1 w_1 + v_1 ell).

Both are exactly x u_1 v_1 w_1. In the first product, the cross-block
correction squares u_1. In the second it squares v_1, and the remaining
pure product squares u_1. Complete the list with either of the two
original LB40 local types independently for each i > 1. This is a
minimum length decomposition because it has p products.

The first product gives one independent pure generator, the second two.
Every generator except the corrected second factor is block-local, and
the corrected factor has a nonzero cross-block component. Its projection
under pi_1 is v_1 w_1 in the first case and u_1 w_1 in the second.
Neither projected vector belongs to P. Indeed, a combination yielding it
must use the corrected factor to obtain its block-1 coefficient; then
its nonzero cross-block component cannot cancel. Thus pi_1 fails to
preserve P in both cases. Each choice of j second-type blocks gives
rho=p+j, since the uncorrected block-local generators are independent
and the corrected generator has a unique cross-block component. This
refutes the fixed-lift conjecture at every rho=p,...,2p, including
rho=p. Permuting blocks or changing bases inside blocks preserves the
obstruction.

LB40's zero-pure-lift classification remains valid. It localizes the
linear cover, and its linear equation allows precisely this kind of
correction to a pure quadratic factor. Undoing a correction replaces the
lift by a different lift of the same quartic; it is not a symplectic
basis change of the given lift. Also, the single-row operation of
adding an annihilated quadratic to a factor is not automatically legal
simultaneously on two rows. For example replacing a factor B by B+D
when its partner is A+x_1 b, with D pure, changes the full product by
AD+x_1 bD; the single-row calculation controls AD only.

## Exact checks and two-row decision model

The script enumerates every ell (including zero as a control) for the
two displayed first-block families with all other blocks of the first
type. It multiplies back the quartic and enumerates each pure factor span
to check its dimension and the coordinate-projection obstruction. This
is exhaustive in the displayed families. The analytic counterexample
makes exhaustive classification of all minimal decompositions unnecessary
for deciding the conjecture.

The same script models the full two-row form on 23 variables for p=7,
lambda=3, with row indices 0 and 1. There is a Boolean variable for
each of the two factors of each of seven products and each quadratic
monomial. In the equation for j<k<l<m, the 42 terms consist of the
three pairings of the quartet and both orientations for each product.
Their parity is the target coefficient. This accounts for every
exterior product contribution and every quartic coordinate, so SAT is
equivalent to strength at most seven. The ambient restriction to these
23 variables is lossless by projection. Row deletion supplies the lower
bound seven. No factor support, monomiality or cancellation constraints
are imposed. LB22 is a three-product condition; the LB37 identities at
t=7 have vanishing divided powers on 23 variables. The LB30 vanishing
condition begins at ten factors since the divided-power height is two
(see R034_GENERALIZATION_03.md); it is omitted in this baseline.

Reproduce with Python 3 and the Z3 shared library:

    python experiments/exterior-lb/r034_generalization/block_decomposition/check.py

See the actual output in the same directory. A timeout gives UNKNOWN.
The unrestricted interval [7,8] remains open.

## Auditor revision (2026-12-05, second AI audit, run 48)

No statement changed. Second AI audit: no gap found. Three notes; details and tests in
audits/AUDIT_R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md.

1. The "fixed-lift conjecture" is not stated anywhere in the repository. What is refuted is: every minimal lift of
   xT is carried by a symplectic change of its factor basis to a lift whose products are supported on the spaces
   span(x) + W_i. The registry row of LB42 states only the invariance failure of P, which is what is proved.
2. The archived script covers the two families with all other blocks of the first type, that is rho = p and
   rho = p + 1 only. The other values of rho rest on the hand argument (the cross-block monomials of the corrected
   factor occur in no other generator). The auditor script audits/scripts/audit_equality_obstruction_lb42.py
   (mode lb42) checks both families with every ell and every choice of types in the other blocks for p = 2, 3, 4:
   rho = p + j in all cases, and P is preserved by all block projections exactly when ell = 0.
3. The Z3 model of the two-row form was read but not run (no solver in the audit environment). Its recorded
   outcome is UNKNOWN, so nothing depends on it. The remarks on LB22, LB37 and LB30 only explain why no redundant
   constraint was added; they were not checked and are not used.

## Auditor revision (2026-12-19, second AI audit, run 305)

No statement changed. Second AI audit, pass 2: no gap found. One clarification of the sentence "Permuting blocks
or changing bases inside blocks preserves the obstruction": for p >= 2 these maps, together with the shears
w -> w + c(w) x, are ALL linear automorphisms of xT, so the obstruction does not depend on any choice.
Reason: x is the only linear form dividing xT, so an automorphism fixes x and induces an automorphism of T on
W; for a functional phi on W the contraction of phi into T has rank 2 times the number of blocks on which phi
is not zero, so the functionals supported on one block, hence the blocks W_i, are determined by T up to
order; inside a block any invertible map preserves u_i v_i w_i over F2. Shears do not change P (P is defined after
deleting x). Details and tests: audits/AUDIT_R034_BLOCK_DECOMPOSITION_COUNTEREXAMPLE.md, pass 2.
