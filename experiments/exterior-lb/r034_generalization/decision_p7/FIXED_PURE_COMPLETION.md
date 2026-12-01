# R034 checkpoint: exact completion after fixing the pure factors

Use W for the 21-dimensional moving space. Number the fourteen factors by
j=0,...,13, with mate m(j)=j xor 1. Write factor j uniquely as

    P_j + x_0 L_0j + x_1 L_1j + x_0 x_1 d_j.

The degree-zero-in-x test is sum over even j of P_j P_m(j)=0. For the
two pure lists used here it holds term by term. For fixed pure input,
the one-row-symbol coefficients are the pair of linear systems

    D_P(L_r) = T_r,     D_P(L)=sum_j L_j P_m(j).

Both right sides have the same 1330 by 294 coefficient matrix. Carry both
right sides during binary Gaussian elimination. A zero residual row with a
nonzero right side precludes completion. Otherwise, back substitution yields
the affine forms for every mixed coefficient in two independent copies of
ker D_P. Every completion occurs once before applying the final equations,
because the unpivoted coordinates give independent free bits.

For each moving pair u<v the remaining required zero coefficient equals

    sum_j [ L_0j[u] L_1m(j)[v] + L_0j[v] L_1m(j)[u] ]
      + sum_j d_j P_m(j)[uv].

This follows by collecting x_0*x_1 in the seven products and includes both
ways of distributing row variables across a pair. Substitute the affine
solutions in this formula and collect over F2. The resulting bilinear system
in two kernel vectors and the d's is equivalent to completion of the fixed
pure list. One may reconstruct every original coefficient from any solution.
This auxiliary completion routine uses no prefix restriction. To use it at
a particular parity-prefix leaf, one must also substitute the affine forms
into the required pairing sums and retain the leaf's canonical inequalities.

## Paired experiment

Take h=1/lambda modulo seven. For product b fix the pure pair to
(y_b w_(lambda*b), w_(lambda*b) z_(b+1-h)). Leave all 588 mixed and all
14 double-row coefficients free. Each pure factor is a distinct monomial
and the span has dimension 14. For both choices of lambda the linear system
has rank 259 and nullity 35 per row. Consequently only 2*35+14=84 scalar
unknowns remain. For lambda two the residual solver finds a completion.
verify.py independently expands the recovered seven pairs and computes rank.

For lambda three the coefficient of x_0 x_1 y_0 z_5 is identically one.
This contradiction admits a check independent of elimination: each row
coefficient multiplying a pure monomial contributes to at most one cubic
equation. A triple with exactly one source fixes its bit to the target bit.
In the coefficient at the moving pair (0,12) in y,z,w order, the only
surviving term is L_0,11[12] L_1,10[0], both factors forced to one by such
singleton triples. All other terms have a singleton-forced zero factor.
No pure factor has moving pair (0,12), so the d terms cannot change it.
check_fiber3.py recomputes every source directly and checks all seven
translated contradictions without importing the solver or elimination code.
This is a fixed-input calibration, not an exclusion from the rank frontier.

## Unrestricted encoding

When P_j=0 in the rank normalization, d_m(j) multiplies only P_j: every
other term of factor j contains a row generator already present in x_0*x_1.
Setting d_m(j)=0 preserves the entire product. Target-word digits come only
from quartets with a single row generator, and all rank/gauge constraints
involve pure coefficients, so the same representative stays in its leaf.
This removes 14-rho redundant scalars in every unrestricted normalized rank.
The 03 leaf at rank eight was run before this change and the 00 leaf at
rank nine after it. Both original solver logs and frontier audits are included.

## Replay

    python fixed_fiber.py 2 > harmonic.log
    python verify.py harmonic.log 2 14
    python fixed_fiber.py 3
    python check_fiber3.py
    python audit_frontier.py

For solver SAT the external verify.py run is required. The supplied pure
lists are the only ones tested in this experiment.
