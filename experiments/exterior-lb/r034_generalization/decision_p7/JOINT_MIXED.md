# R034. Joint completion in the pure coefficients and a limit of translation reduction

Write each quadratic factor as P_j + x_0 l_(0,j) + x_1 l_(1,j) + x_0 x_1 d_j,
with P_j a pure quadratic and each l a pure linear form. Let j* be its
partner. After fixing the mixed linear forms, define the map D from the
active pure quadratics to two copies of the cubic space by

    D(P)_r = sum_j l_(r,j*) wedge P_j.

Extracting the coefficient of exactly one row symbol proves that simultaneous
row completion is equivalent to D(P)=(T_0,T_1). Both directions follow
because every coordinate of every active P_j is an independent unknown in
this linear subproblem. Pure rank, gauge, other asserted zeros, parity-word
conditions and the remaining quartic equations can still restrict P. The
subproblem has 2660 equations and 210*rho unknowns in the gauge. Consistency
gives a particular solution by back substitution and all solutions by adding
the kernel. It does not imply consistency of the rest of the problem.

Row reduction with provenance yields an inconsistent combination f precisely
when the target is outside the image. The stored list indexes the two cubic
coordinate lists, row zero first, each in lexicographic order on triples
of vertices 2 through 22. Its target parity is one and its product with
every column of D is zero. At any solution the same f must be nonzero on
at least one column of its new D, since otherwise it would vanish on the
target. This gives a disjunction of XORs in the *mixed* coefficients only.
It is valid before fixing any values of those coefficients. All previous
full-product and leaf conditions remain in the solver. A passing assignment
still undergoes the pure-span test and the original multiplication. The
standalone completion and orbit tests can construct pure assignments. The
unrestricted lazy solver uses the consistency predicate and does not replace
a model with the particular solution (which could violate its gauge or leaf).

Separate image tests on all three nonzero binary combinations of the rows
do not suffice. Use the seven y coordinates and choose coefficient pairs
(y_i, y_(i+1)) with the last second component y_0+y_1 instead of y_7.
Repeat these seven pairs. Both sets and their componentwise sums span the
whole y-space: the second map is multiplication by X modulo X^7+X+1,
and neither X nor X+1 divides that polynomial. Each of the three target
combinations is in the y-generated cubic ideal. jm_check.py constructs and
multiplies three preimages. For lambda three the joint system instead has
the explicit two-coordinate contradiction printed in jm-check.log. The
checker evaluates it on each column and on the target.

## Constructing candidates before the pure-quartic test

Use h=1/lambda modulo seven. For b=0,...,6 fix the mixed portions of the
factors to x_0 z_(b+1-h)+x_1 y_(b-h) on the left and x_0 z_b+x_1 y_b on
the right. A scalar mask d in 0..3 adds x_0 x_1 on the left for bit zero
and on the right for bit one. First allow arbitrary pure seed forms on
both sides, then translate them by (b,b,lambda*b) on (y,z,w) to generate
the seven pairs. This is an auxiliary restricted family. This translation
assumption on the factors is stronger than the word symmetry in the main
solver.

The pure seed has 420 independent coefficients. In a product only a
pure-pure term can contribute to a quartet without a row variable.
Consequently every coefficient with a row variable is affine in the
420 bits once the mixed parts and scalars are fixed. Eliminate these
equations together; an inconsistent row rules out that scalar mask.
Otherwise substituting the affine solutions parametrizes the complete
row-compatible seed space bijectively, by its free bits. At lambda three
masks zero and three are inconsistent, and masks one and two both have
117 free bits. The latter two therefore generate 2^117 row-compatible
pure seeds each. All quartets with one or two row variables already have
their required coefficients.

For the remaining quartets substitute those affine expressions in the
pure-pure product sum. Each resulting Boolean polynomial has degree at most
two after reduction by u^2=u for coefficient bits u. The exterior generators
themselves still square to zero. Translation fixes the output, so one
representative of each orbit of pure quartets suffices. Eliminate the
coefficient vectors in the basis of constant, linear, and squarefree
quadratic monomials. In each case the constant-one polynomial occurs in
the row span. The archived 67- and 97-quartet lists have XOR identically
one for masks one and two respectively. A true completion requires every
one of these quartets to be zero and hence their XOR to be zero. This
proves infeasibility of this entire specified orbit family for lambda three.
The independent checker rebuilds the affine system from quartets using a
different pivot order and verifies every nonconstant coefficient vanishes
and the constant is one. At lambda two mask zero admits the literal LB39
seed. The unconstrained Boolean residual solver timed out on this positive
instance at 60 seconds; direct affine reconstruction and the calibrated
decision solver separately recover the witness.

## What fails without equivariance

Retain the same mixed coefficients and constant scalar masks but free all
2940 pure coefficients across the fourteen factors. Both masks one and two
now give affine nullity 819. jm_unfold.py saves an explicit point in each
space where the corresponding quartet-list parity equals zero. Independent
expansion verifies all row-containing equations, leaving 2717 and 2732
incorrect pure quartets, respectively. The previously verified contradiction
therefore does not transfer to either enlarged fiber. The two examples are
partial completions, not seven-product witnesses. No external human audit
is claimed. Neither working ETH hypothesis is used.

## Reproduction

    python jm_fiber.py
    python jm_residual.py 3 1
    python jm_residual.py 3 2
    python jm_unfold.py
    python jm_check.py
    python check_lb39_span.py jm-control2.log
    python audit_frontier.py

The direct rho-ten run used decide.py 3 10 --gauge --full-word --cube 02
--refinement-seed joint-next10.json --refinement-batch 1 --learn-image
joint-mixed --cubic-seed learn-common.json --replay-run mixed compare-mixed.log
--replay-run mixed compare-continue.log --samples jm10.jsonl --seconds 150.
Use a new sample filename on rerun. The rho-fourteen job used resume.py
--joint-mixed --checkpoint leaf-14-33333333333333-130.log --seconds 135.
The restart records the mode used for each prior log when switching learning
modes. The positive and negative template controls used decide.py with
arguments LAMBDA 14 --template --full-word --cube 11111112222222
--refinement-batch 1 --learn-image joint-mixed --seconds 75.
