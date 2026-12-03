# R034. Simultaneous two-sided repairs of the rank-13 ten-term witness

The positive starting point is the independently multiplied mask 112 from
ROW_DELETION_LIFT.md. The unrestricted decision is open. This note concerns
the support of changes to that specific ordered factor list. No rank branch
is excluded. No ETH assumption is used.

## Exact elimination outside a chosen coordinate space

Write F_0,...,F_13 for the factors in the archived order and V for the
23-variable space over F2. Let Q be the complete two-row target at slope 3
and D its difference from the recorded product sum. Its four monomials are
x1*y_b*z_(1+b)*w_(1+3b) for b=0,1,2,3. Their union spans a coordinate space
C of dimension 13. The variables are numbered x0,x1,Y,Z,W, zero based.

For any coordinate space K containing C, allow all fourteen increments E_j
to vary independently in exterior degree two on K. Set

    L(E) = sum_j E_j F_(j xor 1)
    B(E) = sum_i E_(2i) E_(2i+1).

Expansion gives the exact equation L(E)+B(E)=D. Project onto all quartet
coordinates outside exterior degree four on K. Both D and B(E) project to
zero, so all admissible E belong to H=ker(L_outside). Conversely every
E in H satisfying the remaining inside equations is a valid repair.
Projection imposes no further support restriction beyond the definition of K.

For a basis e_i of H, the span of the possible inside outputs is generated
by L(e_i)+B(e_i) and B(e_i+e_j)+B(e_i)+B(e_j) for i<j. Indeed, expanding at
an arbitrary binary sum of basis vectors gives only those singleton and pair
coefficients. Conversely each generator is a sum of actual outputs. A linear
functional annihilating these generators and evaluating to one on D certifies
infeasibility of this local repair. Span membership alone is insufficient.

At K=C the 1092 input coefficients reduce to 19 free coordinates. The inside
span has rank 40. The certificate is a single missing quartet coordinate.
A separate row-wise implementation assembles outside equations from pairs
directly, solves for the pivot variables, and forms the Boolean polynomial
for each of the four missing coefficients. Each of those four quartets has
all six of its pair coordinates zero in every starting factor. Its linear
variation is therefore zero, leaving a homogeneous quadratic expression in
the free coordinates. In characteristic two it vanishes as a Boolean
function precisely when the diagonal of its coefficient matrix vanishes and
the off-diagonal entries agree in transposed pairs.

For K=C and its ten one-variable extensions this independent calculation
checks every saved singleton certificate. For two added variables it directly
certifies 40 of 45 choices. The other five are (0,8), (0,15), (0,21), (8,14)
and (8,21). For three and four added variables this coordinate screen leaves
51 of 120 and 161 of 210 choices respectively undecided. These counts are
diagnostic; the latter spaces were not all solved.

## Direct Boolean checks on the five surviving pairs

patch_smt.py expresses each unfrozen coefficient as an affine function of
the outside-kernel parameters. For an inside quartet it enumerates all six
ordered choices of the first quadratic monomial in each product. Their
parity is constrained to equal the original target coefficient. The computed
free dimensions in the five spaces are 313,215,261,143,208 respectively.
All four missing-coordinate equations together were satisfiable in each
space. On adding the other inside equations all five returned restricted
UNSAT. A positive model, if obtained, goes through the original multiplier.

patch_refute.py implements an additional, solver-independent refutation
procedure. It expands the quartet equations in Boolean algebraic normal form,
where t^2=t, eliminates equal leading monomials by row addition, and
substitutes every resulting affine constraint. If an equation is exactly
uv+1=0 for affine u,v, both u=1 and v=1 follow. The factor test verifies
that polynomial identity explicitly. A binary split covers both values of a
free variable. A terminal 1=0 proves a contradiction; a resource limit is
inconclusive. Refuting any subset of the original equations suffices. The
checker agrees with exhaustive enumeration on 500 small systems including
132 satisfiable controls.

## Other diagnostics and the unrestricted queue

The single-quartet patch script checks simultaneous changes in all 14 factors
on the six local quadratic monomials. The fixed-side experiment allows one
targeted coefficient flip on any selected fixed side and arbitrary changes
on its partner and on one side of each other product. The six monomials per
missing quartet are disjoint across the four quartets. For the 128 choices
of sides, 7 marked pairs and 24 flips, the 21504 linear solves gave no
improved mask. These searches only helped select the larger two-sided model.

The pending rho=13 prefix 03 continued from the long trace with its full
first cubic row (90.21 seconds, UNKNOWN) and then from that record with 216
additional exact zero coefficients (75.18 seconds, UNKNOWN). Each new
equation is x1 times a cubic monomial on the twelve group variables of C
other than a target cubic. This necessary test is valid on unrestricted
factors. The second continuation retained all prior constraints; it does
not reuse solver-internal CDCL state. Neither run closes or splits a leaf.
audit_frontier.py rechecks all seven ranks, with 54 leaves pending and zero
unrestricted UNSAT results awaiting certification.

## Reproduction

Run from this directory in the following order:

    python tangent_delta.py
    python tangent_bridge.py
    python quartet_patch.py
    python patch_space.py
    python patch_full.py
    python patch_coordinate_check.py 4
    python patch_smt.py
    python patch_smt.py --cores
    python patch_refute_test.py
    python patch_slice_seed.py
    python audit_frontier.py

From the parent checkpoint resume first with
`--checkpoint staged47063107401/14/solve.log --first-cubic --seconds 90 --checkpoint-models 2`
and then with
`--checkpoint leaf-13-03-90.log --exact-seed patch-slice.json --seconds 75 --checkpoint-models 2`.
The shared slope-control flags and LB39 comparison are those in
ROW_DELETION_LIFT.md. Both actual control logs and the independent comparison
are archived here. Local refutations do not constrain the rank of a putative
global witness.

## Checked UNSAT traces for the five exceptional spaces

Z3 supplied subsets of the inside quartet equations of sizes 389, 17, 14,
3 and 14, in the order listed above. patch_trace.py reconstructs these
equations from the witness, the outside-kernel coordinates and the original
target. Its Tseitin encoding uses a fresh output variable for each distinct
AND or XOR gate. The three clauses for AND and four for XOR express the full
gate truth table. Each output parity is a unit obligation. Thus any repair
would give a satisfying assignment to this CNF by evaluating the gates.
A contradictory subset suffices even if the core is not minimal.

PicoSAT produced an extended clause trace for each CNF. A separate Python
checker compares every used original clause with the regenerated encoding.
For each derived clause it assumes its negation, unit-propagates only its
listed earlier parents, and requires a conflict. The empty clause certifies
unsatisfiability by induction. The checker needs only Python to replay the
archived traces:

    for f in patch-proofs/*.trace.xz; do
        k=$(basename "$f" .trace.xz)
        python patch_trace.py "$k" "$f"
    done

For regeneration, build picosat.c with gcc -O3 -DTRACE -fPIC -shared;
picosat.c and picosat.h come from conda/pycosat revision
d74cfb4443b588561620bd0391dced6aece649c5. Pass the shared library to
patch_trace.py via --library, with a plain .trace output. An additional
Boolean ANF check can be run with python patch_refute.py 15; a timeout in
that diagnostic has no effect on the clause proof.

Together with the 40 single-coordinate obstructions, these five traces
cover all 45 choices of two additional variables. Every smaller support is
contained in one of them. Therefore any repair of the ten-term reference
to the complete target must use at least three distinct variables outside C
among its changed monomials. This is a necessary condition relative to that
ordered reference over these coordinates, independent of a putative
solution's pure rank. Nothing here rules out a repair using three or more.
The next open support sizes are three and above. A direct solver on those
spaces should first reuse the certified failure of every contained
two-variable repair, checking the full product on a positive assignment.

The exploratory oriented-incidence seed generator from the preceding local
continuation is archived as anchor_search.cpp and anchor-scan.log. It found
no new slope-three seed by its matching and error-cover heuristic. Its
negative output has no role in any certificate above.
