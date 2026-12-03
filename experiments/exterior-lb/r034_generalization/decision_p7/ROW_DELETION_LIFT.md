# R034. Exact second-row lifting at a fixed first-row factorization

The unrestricted seven-product decision at slope 3 remains open. This checkpoint
supplies seven products for the full first row and second-row indices 4,5,6
(pure rank 13), and a direct search which can recognize a full witness. The
experiment does not exhaust first-row factorizations. No ETH assumption enters.

## Linear lifting and independent certificate

Work in the exterior algebra over F2 on x0,x1 and the 21 group variables.
Write t(r,b)=y_b z_(b+r) w_(3b+r) with indices modulo seven. Put
U=span(x0,Y,Z,W). Delete x1 from fourteen quadratic factors, obtaining
C_0,...,C_13 in exterior degree two on U. Suppose their paired products
sum to x0 times the sum of t(0,b). Every lift is uniquely of the form
C_j+x1 L_j with L_j linear on U (so x0*x1 coefficients are included).
Expansion cancels the quadratic-in-L term because x1 squared vanishes.
Multiplication by x1 embeds exterior degree three on U in the full algebra.
Hence the exact condition for the second-row subset S is

    sum_j C_(j xor 1) L_j = sum_(b in S) t(1,b).

The matrix has 308 columns and 1540 cubic coordinates, including all
coordinates involving x0. Reduce each of the seven right-hand monomials
by the same echelon basis, retaining the source coefficients. XORs of these
normal forms vanish precisely for the liftable subsets, and their source
labels reconstruct the lift. Thus all 128 masks at a given base are decided.
In particular the full-target search via deletion loses no solution if all
bases are considered. The walks below only sample bases.

The explicit ten-term identity is the mask 112 entry in row-lift-align.log.
check_row_lift_partial.py independently expands the recorded products as
tuples of distinct variable indices, counts coefficients modulo two, checks
exact equality on every coordinate and computes the pure rank. The output
is ten nonzero quartics and rank 13. Projection to x1=0 takes any product
expression for this ten-term target to an expression of at most the same
length for the first row. The recorded single-row lower bound of seven
therefore gives exact strength seven for this partial target. There are four
additional prescribed terms in the original problem.

## Construction and finite searches

The seed at slope lambda uses c=w_(lambda*b), a=y_b, z=z_b and
u=z_(b+1-1/lambda). Each pair is (ca+x0*u, cu+x0*z); its product is
x0*caz since the other three terms have repeated variables. Moving the seven
factors on one side while fixing their partners is a linear operation on
the product sum. A kernel vector preserves the whole polynomial.
Alternating such steps gives exact first-row bases. At slope 3 none of 423
distinct bases from the initial walk admitted any nonempty target subset.

To choose better bases, partition the variables into the seven first-row
triples. Each second-row triple meets three distinct blocks. Permute the
harmonic blocks and match second edges with identical block sets at slope 3.
For a matched edge, the variables are uniquely paired by block. Different
matched edges are disjoint at the variable level, so the partial coordinate
bijection extends separately in each block. It preserves the first row.
The 5040 block permutations have respectively 0,1,2 matches in 336,2352,2352
cases. The harmonic seed has all seven right-hand monomials individually
liftable, as verified by elimination. Thus matched edges lift individually
in a transported base.

For an additional finite check row_lift_pack.py enumerates every individually
liftable harmonic monomial on three different blocks (21), then for each block
permutation chooses a largest set of pairwise variable-disjoint monomials
matching prescribed second edges. The recursion includes every allowed edge
or skips it and prunes only when picking every remaining edge cannot improve
the incumbent. The maximum is two for this individual-monomial packing test.

Starting at alignments with two hits, reconstruct a lift, change one side
along a random exact kernel vector of the full 23-variable product map with
partners fixed, delete x1, and repeat the subset test. Because the move
preserves the current partial target, the prior mask always lifts at the
new base. Restart every eight steps. In 1024 iterations there were 1018
distinct bases. At 1013 the largest subset had size two; at five it had
size three. No full lift was found. The seed and random-number seed are
given in the programs. Distinct means distinct ordered factor lists, not
inequivalent orbits. No sampling distribution on all bases is claimed.

Finally, at each of the two partial records allow arbitrary quadratic changes
on one selected side of every pair. For each of the 128 side choices this is
again linear: solve for the difference from the recorded target. All subsets
larger than the incumbent are tested or ruled out by linearity as in the
code. Neither record improves. This calculation applies only to those
affine spaces through those two records.

## Unrestricted checkpoint and controls

resume.py restored the rank-14 prefix 02 leaf, including 8 + 154 earlier
cuts, and activated the full first cubic row. After 90.40 seconds Z3 returned
UNKNOWN (timeout). No leaf was split or closed. The coverage checker verified
the seven prefix partitions and counted 54 pending, zero pending UNSAT proofs.
Both slope controls used identical template flags, with independent LB39
factor comparison and the existing restricted negative propagation check.

Run from this directory (resume writes frontier.json; use a fresh checkout at
the parent revision for reproducing that update):

    python row_lift_walk.py 2
    python row_lift_walk.py 3 --steps 512
    python row_lift_align.py --steps 1024 > row-lift-align.log
    python check_row_lift_partial.py
    python row_lift_pack.py
    python row_lift_sides.py
    python resume.py --checkpoint staged47063107401/16/solve.log --first-cubic --seconds 90 --checkpoint-models 2
    python audit_frontier.py

For the SMT controls run the following for L=2 and L=3, followed by
check_lb39_span.py on the positive log and audit_template.py:

    python decide.py L 14 --template --full-word --cube 11111112222222 --learn-image joint-staged --refinement-batch 4 --exact-duals --dual-seed uf-seven.json --seconds 60

The concrete next search is a simultaneous multi-pair change through the
rank-13 partial witness that retains a three-term lift and makes a fourth
target available. The full mask is tested automatically at every first-row
base. Partial-target ranks and failed lifts do not remove any unrestricted
rank or prefix from the frontier.
