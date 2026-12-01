# R034 direct decision checkpoint: exact simplification of coefficient equations

Write each quadratic factor as its pure projection (set the two row generators
to zero) plus the remaining terms. The prior exact rank model kills the pure
A factors in the first 14-rho pairs. In the rho=8 case this leaves one pair.
Here the existing LB47 parametrization explicitly imposes the pure factors
P=u wedge v and S=u wedge c + v wedge d. Hence

    P wedge S = u wedge v wedge u wedge c + u wedge v wedge v wedge d = 0.

Every summand contains a repeated vector. Thus all C(21,4)=5,985 pure
coefficients of the seven-product sum already vanish under the constraints
that the solver **still enforces**. Their target coefficients are zero.
Removing exactly these assertions at rho=8 preserves the set of models of
the old encoding. This simplification neither eliminates a rank nor posits
a new classification. For any rank, every explicitly forbidden Boolean factor
coefficient remains asserted false. An AND containing such a coefficient
can be omitted from its partition sum. A zero right-hand-side equation with
no remaining terms is tautological; a required one with no terms is false.
The first two pairing sums are computed separately before forming the total,
so the cube and all symmetry inequalities retain their original meanings.

There were 8,855 quartic equations with 42 bilinear terms each (371,910
occurrences). In an unrestricted rank-eight run the new total is 2,870
equations and 71,400 occurrences. Indeed there are 2*C(21,3)=2,660
one-row-symbol quartets with 24 terms each (three per killed pair and six
for the final pair). There are C(21,2)=210 two-row-symbol quartets, with
36 terms each (five per killed pair and six for the final pair). Counts
refer to the quartic coefficient equations, excluding symmetry and rank
constraints. The savings in input size do not imply a runtime ratio.

## Verification and the controls

check_compact.py explicitly multiplies exterior bitmask monomials for all
16^4 choices of u,v,c,d on four coordinates. Checking a fixed quartet
only requires the projections onto its four coordinates. The exhaustive
test is a finite check of the cancellation used above.

For each calibrated control support the checker constructs every possible
pair of factor slots contributing to each target quartet. A required target
with a single source forces both of that source's bits to one. There are
28 forced bits for each parameter. At lambda three, seven off-target
quartets have an odd number of sources and every source consists entirely
of forced bits. For example the quartet with zero-based generator indices
[0,1,2,19] must have coefficient one, while its target coefficient is zero.
The contradiction certifies infeasibility of that support, even without the
symmetry inequalities. At lambda two the full support multiplied with all
bits one realizes precisely the target. Independently, verify.py expands the
actual solver witness and checks pure rank fourteen.

Run from this directory:

    python check_compact.py
    python decide.py 2 14 --template --full-word --seconds 45 > control.log
    python verify.py control.log 2 14
    python decide.py 3 14 --template --full-word --seconds 45
    python decide.py 3 8 --gauge --full-word --cube 00 --seconds 45
    python audit_frontier.py

The unrestricted solver has all quadratic slots except those fixed by the
previously justified basis normalization. Only the template comparison uses
the calibrated support. See the leaf log and frontier for the actual
unrestricted outcome. No assertion about exact nonharmonic strength follows
from the template contradiction.
