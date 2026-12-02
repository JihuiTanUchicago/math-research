# R034. Common cubic functionals for archived pure spans

Let U be the span of the 21 non-row generators. For a quadratic F write
P(F) for its pure component in exterior degree two on U and l_r(F) for its
linear coefficient of the row generator x_r. If seven pairs multiply to the
target, comparison of terms containing exactly x_r gives

    T_r = sum_i (P(A_i) l_r(B_i) + P(B_i) l_r(A_i)).

Let W be the span of the fourteen pure components. Both T_0 and T_1 belong
to W wedge U. In particular, for any cubic functional f nonzero on at least
one T_r, at least one entry f(P(F) wedge v) must equal one, for some factor
F and some generator v of U. This is a disjunction of linear parities only
in the pure coefficients. Any factorization with W contained in the kernel
of all these contractions fails the cut. This argument uses no local
support assumption, pivot condition or value of the pure rank. The two-row
coefficient, pure quartic and mixed lifts are still checked by decide.py;
the disjunction is only necessary. The ETH working assumptions are unused.

For a collection of archived models, use W equal to the sum of their pure
spans. Seek f by row elimination in the matrix with columns P(F) wedge v
in the 1330-dimensional cubic space. An XOR of zero rows on the column side
which evaluates to one on a target row supplies f, with its support recovered
from the elimination trace. Equivalently one reduces the augmented rows, with
the two target evaluations stored as two bits. A dependent row with a nonzero
target evaluation supplies the required functional. If the columns span the
whole cubic space, the annihilator is zero.

In archive order the cumulative image ranks are 294, 588, 882, 1176, 1330.
The 529-term functional kills the first four complete pure spans and is odd
on both target rows for lambda 3 and lambda 2. All five spans together admit
no common nonzero annihilator, by the last rank. The fifth span has its own
12-term certificate. Thus two functionals suffice and one is impossible for
this specific covering task: a list is covered when one individual
target-visible functional annihilates its entire wedge image. This is an
exact statement about five lists and this class of tests only.

Thirty computed subset certificates give an alternative cover using five
functionals and total support 99. The dynamic program minimizes total support
over the computed supports with their designated subsets; it makes no claim
of a global minimum over functionals. The separate audit computes image rank
by column elimination, verifies target evaluation and annihilation by dot
products, and parses the emitted linear parities for direct comparison with
disjoint-pair multiplication.

## Reproduction

Run shared_cubic.py, shared_portfolio.py and shared_audit.py. shared-four.json
is a list containing the last nonempty support from shared-cubic.json.
shared-common.json contains that same support and works on both targets.

    python decide.py 3 14 --gauge --full-word --cube 33333333333333 --refinement-seed core-next.json --refinement-batch 7 --cubic-seed shared-four.json --samples new-models.jsonl --seconds 90
    python decide.py 3 10 --gauge --full-word --cube 02 --cubic-seed shared-portfolio.json --refinement-batch 1 --seconds 90

For each lambda use decide.py LAMBDA 14 --template --full-word --cube
11111112222222 --cubic-seed shared-common.json --refinement-batch 1 --seconds
60. Verify the positive log using check_lb39_span.py and the local template
contradiction using audit_template.py. Run audit_frontier.py for the previously
established disjoint cover. shared-leaf10.log starts without a coefficient
seed and tests transfer to the current rank-ten leaf. It is not a matched
speed comparison with rank fourteen. No independent human audit is claimed.

Both unrestricted runs ended UNKNOWN on timeout. Rank 14 rejected one model
with 4355 discrepancies. Rank 10 rejected 202 relaxed models. Save their
respective accumulated coordinate seeds separately. Zero leaves closed and
54 remain. The negative control is restricted to its template.
